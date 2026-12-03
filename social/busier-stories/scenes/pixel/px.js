// px.js: the pixel engine. An indexed frame buffer (material + level, never RGB), integer primitives,
// form shading on masks, a sprite outline pass, banded lighting with a checker transition, and three pixel fonts.
// Every colour on screen is one of the 32 palette entries: light moves a pixel along its material ramp, it never blends.
// Pure JS, no DOM: runs in the browser (main.js) and in node (still.mjs).

export const W = 216, H = 384; // art canvas; 5x nearest neighbour gives 1080x1920

// ---- palette: 32 colours. Ramps are hue shifted: shadows fall toward navy and plum, lights climb toward cream.
const HEX = {
  ink: '141021', navy: '1f1d3a', indigo: '2d2b55', slate: '454478', steel: '6269a8', peri: '8f9bd9', ice: 'c4d4f2', white: 'f6f3e6',
  plum: '3b2140', maroon: '5e2a3f', brick: '8c3b3c', red: 'c7453a', coral: 'e8744a', peach: 'f5a37a',
  umber: '4a3035', brown: '6e4638', wood: '9a6240', tan: 'c48a52', sand: 'e0b574', cream: 'f3dfa2',
  gold: 'f2b838', yellow: 'ffe37a', skinsh: '9c5a4c', skin: 'd68f67', skinlt: 'f0bb8d',
  mauve: '6d5384', rose: 'b0687c', blue: '2f5fc4', sky: '4f95e8', tealdk: '1f4a55', teal: '2f7a78', mint: '6cc2a0',
};
export const NAMES = Object.keys(HEX);
export const C = {}; NAMES.forEach((n, i) => { C[n] = i; });
export const RGB = new Uint8Array(NAMES.length * 3);
NAMES.forEach((n, i) => { const v = parseInt(HEX[n], 16); RGB[i * 3] = v >> 16; RGB[i * 3 + 1] = (v >> 8) & 255; RGB[i * 3 + 2] = v & 255; });

// ---- materials: a 7 step ramp each (level 0 darkest .. 6 lightest). `co` shifts where the cool (TV) ramp is entered.
const RAMPS = {
  raw: null, // level = palette index, never lit
  wall: 'navy indigo slate mauve rose sand cream',
  wood: 'ink plum umber brown wood tan sand',
  skin: 'plum maroon skinsh skin skinlt cream white',
  red: 'ink plum maroon brick red coral peach',
  shirt: 'navy indigo slate steel peri ice white',
  dark: 'ink ink navy indigo slate steel peri',
  blond: 'plum umber brown wood tan sand cream',
  paper: 'navy indigo slate steel peri cream white',
  gold: 'plum umber wood tan gold yellow cream',
  blue: 'ink navy indigo blue sky ice white',
  teal: 'ink navy tealdk teal mint cream white',
  tile: 'navy indigo slate steel mauve rose sand',
};
const COOL = 'navy indigo slate steel peri ice white'.split(' ').map((n) => C[n]);
const COOL_OFF = { wall: 0, wood: -1, skin: 0, red: -1, shirt: 0, dark: -1, blond: -1, paper: 0, gold: -1, blue: 0, teal: -1, tile: 0 };
export const M = {}; export const RAMP = [null]; const COFF = [0];
Object.keys(RAMPS).forEach((k, i) => { M[k] = i + 1; RAMP[i + 1] = RAMPS[k] ? RAMPS[k].split(' ').map((n) => C[n]) : null; COFF[i + 1] = COOL_OFF[k] || 0; });

// ---- tags (who a pixel belongs to: lighting and rim light are chosen per tag)
export const T = { WALL: 0, BG: 1, A: 2, B: 3, TABLE: 4, PROP: 5, FG: 6, UNLIT: 7, GLOW: 8 };

export const clamp = (v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);
export const lerp = (a, b, t) => a + (b - a) * t;
export const R = Math.round;
export function hash(n) { let x = Math.imul((n | 0) ^ 0x9e3779b9, 0x85ebca6b); x ^= x >>> 13; x = Math.imul(x, 0xc2b2ae35); x ^= x >>> 16; return (x >>> 0) / 4294967296; }
export const hash2 = (a, b) => hash(Math.imul(a | 0, 73856093) ^ Math.imul(b | 0, 19349663));

export class Buf {
  constructor(w = W, h = H) { this.w = w; this.h = h; this.m = new Uint8Array(w * h); this.l = new Int8Array(w * h); this.t = new Uint8Array(w * h); this.ox = 0; this.oy = 0; this.tag = 0; this.clip = null; this.resetBox(); }
  resetBox() { this.x0 = this.w; this.y0 = this.h; this.x1 = -1; this.y1 = -1; }
  clear() { if (this.x1 >= this.x0) { for (let y = this.y0; y <= this.y1; y++) { const a = y * this.w + this.x0, b = y * this.w + this.x1 + 1; this.m.fill(0, a, b); } } else this.m.fill(0); this.resetBox(); this.ox = this.oy = 0; this.clip = null; }
  set(x, y, m, l) {
    x = (x + this.ox) | 0; y = (y + this.oy) | 0; if (x < 0 || y < 0 || x >= this.w || y >= this.h) return;
    const c = this.clip; if (c && (x < c[0] || y < c[1] || x >= c[2] || y >= c[3])) return;
    const i = y * this.w + x; this.m[i] = m; this.l[i] = l; this.t[i] = this.tag;
    if (x < this.x0) this.x0 = x; if (x > this.x1) this.x1 = x; if (y < this.y0) this.y0 = y; if (y > this.y1) this.y1 = y;
  }
  has(x, y) { x += this.ox; y += this.oy; return x >= 0 && y >= 0 && x < this.w && y < this.h && this.m[y * this.w + x] !== 0; }
  // shift the level of pixels already there (contact shadows, grain, highlights); only = material filter
  add(x, y, d, only = 0) { x = (x + this.ox) | 0; y = (y + this.oy) | 0; if (x < 0 || y < 0 || x >= this.w || y >= this.h) return; const c = this.clip; if (c && (x < c[0] || y < c[1] || x >= c[2] || y >= c[3])) return; const i = y * this.w + x; if (!this.m[i] || RAMP[this.m[i]] === null) return; if (only && this.m[i] !== only) return; this.l[i] = clamp(this.l[i] + d, 0, 6); }
  addRect(x, y, w, h, d, only = 0) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.add(x + i, y + j, d, only); }
  rect(x, y, w, h, m, l) { x = R(x); y = R(y); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(x + i, y + j, m, l); }
  raw(x, y, w, h, c) { this.rect(x, y, w, h, M.raw, c); }
  dot(x, y, c) { this.set(R(x), R(y), M.raw, c); }
  line(x0, y0, x1, y1, m, l) { x0 = R(x0); y0 = R(y0); x1 = R(x1); y1 = R(y1); const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1; let e = dx + dy; for (;;) { this.set(x0, y0, m, l); if (x0 === x1 && y0 === y1) break; const e2 = 2 * e; if (e2 >= dy) { e += dy; x0 += sx; } if (e2 <= dx) { e += dx; y0 += sy; } } }
  ell(cx, cy, rx, ry, m, l) { for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) { const u = (x + 0.5 - cx) / rx, v = (y + 0.5 - cy) / ry; if (u * u + v * v <= 1) this.set(x, y, m, l); } }
  poly(pts, m, l) { fillPoly(pts, (x, y) => this.set(x, y, m, l)); }
  // copy another buffer in (keeps its own tags unless tag is given)
  blit(src, dx = 0, dy = 0, tag = -1) { if (src.x1 < src.x0) return; for (let y = src.y0; y <= src.y1; y++) for (let x = src.x0; x <= src.x1; x++) { const i = y * src.w + x; if (!src.m[i]) continue; const keep = this.tag; this.tag = tag < 0 ? src.t[i] : tag; this.set(x + dx, y + dy, src.m[i], src.l[i]); this.tag = keep; } }
}

export function fillPoly(pts, put) { // even-odd scanline fill on pixel centres
  let y0 = Infinity, y1 = -Infinity; for (const p of pts) { if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
  for (let y = Math.floor(y0); y <= Math.ceil(y1); y++) { const yc = y + 0.5, xs = [];
    for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length]; if ((a[1] <= yc && b[1] > yc) || (b[1] <= yc && a[1] > yc)) xs.push(a[0] + (yc - a[1]) / (b[1] - a[1]) * (b[0] - a[0])); }
    xs.sort((p, q) => p - q); for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.ceil(xs[k] - 0.5); x <= Math.floor(xs[k + 1] - 0.5); x++) put(x, y); }
}

// ---- masks: a part is first a silhouette, then shaded as one form
export class Mask {
  constructor(w = W, h = H) { this.w = w; this.h = h; this.d = new Uint8Array(w * h); this.x0 = w; this.y0 = h; this.x1 = -1; this.y1 = -1; }
  clear() { if (this.x1 >= this.x0) for (let y = this.y0; y <= this.y1; y++) this.d.fill(0, y * this.w + this.x0, y * this.w + this.x1 + 1); this.x0 = this.w; this.y0 = this.h; this.x1 = -1; this.y1 = -1; return this; }
  put(x, y, v = 1) { x |= 0; y |= 0; if (x < 0 || y < 0 || x >= this.w || y >= this.h) return; this.d[y * this.w + x] = v; if (v) { if (x < this.x0) this.x0 = x; if (x > this.x1) this.x1 = x; if (y < this.y0) this.y0 = y; if (y > this.y1) this.y1 = y; } }
  at(x, y) { return x >= 0 && y >= 0 && x < this.w && y < this.h ? this.d[y * this.w + x] : 0; }
  rect(x, y, w, h) { x = R(x); y = R(y); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.put(x + i, y + j); return this; }
  ell(cx, cy, rx, ry, n = 2) { for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) { const u = Math.abs((x + 0.5 - cx) / rx), v = Math.abs((y + 0.5 - cy) / ry); if (Math.pow(u, n) + Math.pow(v, n) <= 1) this.put(x, y); } return this; }
  poly(pts) { fillPoly(pts, (x, y) => this.put(x, y)); return this; }
  disc(cx, cy, d) { // pixel disc of diameter d centred on a pixel (odd d) or a corner (even d)
    const r = d / 2, o = d % 2 ? 0.5 : 0; for (let y = Math.floor(cy - r); y <= Math.ceil(cy + r); y++) for (let x = Math.floor(cx - r); x <= Math.ceil(cx + r); x++) { const u = x + 0.5 - (cx + o), v = y + 0.5 - (cy + o); if (u * u + v * v <= r * r + 0.3) this.put(x, y); } return this; }
  tube(x0, y0, x1, y1, d0, d1 = d0) { const n = Math.max(1, Math.ceil(Math.hypot(x1 - x0, y1 - y0))); for (let i = 0; i <= n; i++) { const t = i / n; this.disc(R(lerp(x0, x1, t)), R(lerp(y0, y1, t)), R(lerp(d0, d1, t))); } return this; }
  cut(x, y, w, h) { x = R(x); y = R(y); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const X = x + i, Y = y + j; if (X >= 0 && Y >= 0 && X < this.w && Y < this.h) this.d[Y * this.w + X] = 0; } return this; }
}
const _mask = new Mask();
export function mask() { return _mask.clear(); }

// Paint a mask into a buffer as one shaded form.
//  o.mat, o.base         material and its mid level
//  o.light [lx, ly]      unit vector pointing at the light (screen space, y down)
//  o.ball {cx,cy,rx,ry}  shade as a ball: hi where the normal faces the light, sh / deep where it turns away
//  o.hi, o.sh, o.deep    thresholds on the ball term (defaults .42, -.35, -.8); set to null to switch a band off
//  o.rimHi n             n pixel highlight band hugging the lit edge; o.rimSh n: shadow band on the far edge
//  o.edge d              pixels on the far edge go to base+d (a soft self outline that separates overlapping parts)
export function paint(buf, mk, o) {
  const { mat, base } = o, L = o.light || [0.6, -0.8], lx = L[0], ly = L[1];
  const sx = Math.abs(lx) > 0.38 ? Math.sign(lx) : 0, sy = Math.abs(ly) > 0.38 ? Math.sign(ly) : 0;
  const hiT = o.hi === undefined ? 0.42 : o.hi, shT = o.sh === undefined ? -0.35 : o.sh, dpT = o.deep === undefined ? -0.8 : o.deep;
  for (let y = mk.y0; y <= mk.y1; y++) for (let x = mk.x0; x <= mk.x1; x++) {
    if (!mk.d[y * mk.w + x]) continue; let lv = base;
    if (o.ball) { const b = o.ball, t = (x + 0.5 - b.cx) / b.rx * lx + (y + 0.5 - b.cy) / b.ry * ly; if (hiT !== null && t > hiT) lv++; if (shT !== null && t < shT) lv--; if (dpT !== null && t < dpT) lv--; }
    if (o.rimHi) { let k = 1; for (; k <= o.rimHi; k++) if (!mk.at(x + sx * k, y + sy * k)) break; if (k <= o.rimHi) lv = Math.max(lv, base + 1); }
    if (o.rimSh) { let k = 1; for (; k <= o.rimSh; k++) if (!mk.at(x - sx * k, y - sy * k)) break; if (k <= o.rimSh) lv = Math.min(lv, base - 1); }
    if (o.edge && (!mk.at(x - sx, y) || !mk.at(x, y - sy) || (o.edgeAll && (!mk.at(x + sx, y) || !mk.at(x, y + sy))))) lv = base + o.edge;
    buf.set(x - buf.ox, y - buf.oy, mat, clamp(lv, 0, 6));
  }
}

// Outline a sprite buffer: every empty pixel that touches the sprite gets the darkest step of the neighbour's ramp
// (ink on the shadow side, one step up where the edge faces the light: a selective, coloured outline).
export function outline(buf, light = [0.6, -0.8], lit = 1) {
  if (buf.x1 < buf.x0) return; const w = buf.w, x0 = Math.max(0, buf.x0 - 1), x1 = Math.min(w - 1, buf.x1 + 1), y0 = Math.max(0, buf.y0 - 1), y1 = Math.min(buf.h - 1, buf.y1 + 1); const out = [];
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const i = y * w + x; if (buf.m[i]) continue; let n = 0, facing = 0;
    if (x > 0 && buf.m[i - 1]) { n = buf.m[i - 1]; facing += -light[0]; } if (x < w - 1 && buf.m[i + 1]) { n = n || buf.m[i + 1]; facing += light[0]; }
    if (y > 0 && buf.m[i - w]) { n = n || buf.m[i - w]; facing += -light[1]; } if (y < buf.h - 1 && buf.m[i + w]) { n = n || buf.m[i + w]; facing += light[1]; }
    if (n) out.push(i, n, facing < -0.3 ? lit : 0); }
  for (let k = 0; k < out.length; k += 3) { const i = out[k]; let m = out[k + 1], l = out[k + 2]; if (RAMP[m] === null) { m = M.dark; l = 0; } buf.m[i] = m; buf.l[i] = l; buf.t[i] = buf.tag; const x = i % w, y = (i / w) | 0; if (x < buf.x0) buf.x0 = x; if (x > buf.x1) buf.x1 = x; if (y < buf.y0) buf.y0 = y; if (y > buf.y1) buf.y1 = y; }
}

// ---- resolve: indexed buffer + light -> RGBA. Light is whole ramp steps; the only blend is a checker at a band edge.
//  light.warm, light.cool   Float32Array per pixel (or null): steps to add, fractional part decides the dither band
//  light.shift[tag]         uniform steps for a tag;  light.field[tag]: 1 if the per pixel fields apply to that tag
//  light.rim {dx,dy,c,c2,tags,w}  TV rim light: sprite pixels whose neighbour toward the light is not sprite
//  light.dither             half width of the checker band in steps (default .25)
export function resolve(buf, rgba, light, glow) {
  const { w, h, m, l, t } = buf, shift = light.shift || [], field = light.field || [], dz = light.dither === undefined ? 0.25 : light.dither;
  const rim = light.rim, warm = light.warm, cool = light.cool, bgc = light.bg === undefined ? C.ink : light.bg;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x, mi = m[i], tg = t[i]; let c;
    if (!mi) c = bgc;
    else if (RAMP[mi] === null) c = l[i];
    else { const ck = ((x + y) & 1) ? dz : -dz; let lv = l[i] + (shift[tg] || 0), cl = 0;
      if (field[tg]) { if (warm) lv += Math.round(warm[i] + ck); if (cool) cl = Math.round(cool[i] + ck); }
      if (cl > 0) c = COOL[clamp(Math.min(lv, l[i] + (shift[tg] || 0)) + cl + COFF[mi], 0, 6)]; else c = RAMP[mi][clamp(lv, 0, 6)];
      if (rim && rim.on[tg] && rim.lvl > 0) { const xx = x + rim.dx, yy = y + rim.dy; const o1 = xx < 0 || yy < 0 || xx >= w || yy >= h || t[yy * w + xx] !== tg || !m[yy * w + xx];
        if (o1) { // one pixel in from the outline: the outline itself stays dark
          const xi = x - rim.dx, yi = y - rim.dy; if (xi >= 0 && yi >= 0 && xi < w && yi < h && t[yi * w + xi] === tg && m[yi * w + xi]) { /* this is the outline pixel: leave */ } }
        else { const x2 = x + rim.dx * 2, y2 = y + rim.dy * 2; const o2 = x2 < 0 || y2 < 0 || x2 >= w || y2 >= h || t[y2 * w + x2] !== tg || !m[y2 * w + x2];
          if (o2) c = rim.lvl > 1 ? rim.c2 : rim.c;
          else if (rim.lvl > 2) { const x3 = x + rim.dx * 3, y3 = y + rim.dy * 3; if (x3 < 0 || y3 < 0 || x3 >= w || y3 >= h || t[y3 * w + x3] !== tg || !m[y3 * w + x3]) c = rim.c; } } }
    }
    const o = i * 4, p = c * 3; rgba[o] = RGB[p]; rgba[o + 1] = RGB[p + 1]; rgba[o + 2] = RGB[p + 2]; rgba[o + 3] = 255;
    if (glow) { if (tg === T.GLOW && mi) { glow[o] = RGB[p]; glow[o + 1] = RGB[p + 1]; glow[o + 2] = RGB[p + 2]; glow[o + 3] = 255; } else { glow[o] = glow[o + 1] = glow[o + 2] = 0; glow[o + 3] = 255; } }
  }
}

// ---- fonts, drawn here pixel by pixel. sm: 5 tall. md: 7 tall. lg: 10 tall with 2 px stems.
const G = (...rows) => rows;
export const FONT = {
  sm: { h: 5, sp: 1, g: {
    E: G('###', '#  ', '## ', '#  ', '###'), L: G('#  ', '#  ', '#  ', '#  ', '###'), C: G('###', '#  ', '#  ', '#  ', '###'), T: G('###', ' # ', ' # ', ' # ', ' # '),
    I: G('#', '#', '#', '#', '#'), O: G('###', '# #', '# #', '# #', '###'), N: G('#  #', '## #', '# ##', '#  #', '#  #'),
    2: G('###', '  #', '###', '#  ', '###'), 0: G('###', '# #', '# #', '# #', '###'), 8: G('###', '# #', '###', '# #', '###'), ' ': G('  ', '  ', '  ', '  ', '  ') } },
  md: { h: 7, sp: 1, g: {
    A: G(' ### ', '#   #', '#   #', '#####', '#   #', '#   #', '#   #'), B: G('#### ', '#   #', '#   #', '#### ', '#   #', '#   #', '#### '),
    C: G(' ### ', '#   #', '#    ', '#    ', '#    ', '#   #', ' ### '), E: G('#####', '#    ', '#    ', '#### ', '#    ', '#    ', '#####'),
    I: G('###', ' # ', ' # ', ' # ', ' # ', ' # ', '###'), L: G('#   ', '#   ', '#   ', '#   ', '#   ', '#   ', '####'),
    M: G('#   #', '## ##', '# # #', '# # #', '#   #', '#   #', '#   #'), N: G('#   #', '##  #', '# # #', '# # #', '#  ##', '#   #', '#   #'),
    O: G(' ### ', '#   #', '#   #', '#   #', '#   #', '#   #', ' ### '), P: G('#### ', '#   #', '#   #', '#### ', '#    ', '#    ', '#    '),
    S: G(' ####', '#    ', '#    ', ' ### ', '    #', '    #', '#### '), T: G('#####', '  #  ', '  #  ', '  #  ', '  #  ', '  #  ', '  #  '),
    0: G(' ### ', '#   #', '#  ##', '# # #', '##  #', '#   #', ' ### '), 2: G(' ### ', '#   #', '    #', '   # ', '  #  ', ' #   ', '#####'),
    4: G('   # ', '  ## ', ' # # ', '#  # ', '#####', '   # ', '   # '), 8: G(' ### ', '#   #', '#   #', ' ### ', '#   #', '#   #', ' ### '),
    $: G('  #  ', ' ####', '# #  ', ' ### ', '  # #', '#### ', '  #  '), "'": G('#', '#', ' ', ' ', ' ', ' ', ' '),
    s: G('    ', '    ', ' ###', '#   ', ' ## ', '   #', '### '), c: G('    ', '    ', ' ###', '#   ', '#   ', '#   ', ' ###'), ' ': G('   ', '   ', '   ', '   ', '   ', '   ', '   ') } },
  lg: { h: 10, sp: 1, g: {
    O: G(' ##### ', '#######', '##   ##', '##   ##', '##   ##', '##   ##', '##   ##', '##   ##', '#######', ' ##### '),
    N: G('##   ##', '###  ##', '###  ##', '#### ##', '## # ##', '## ####', '##  ###', '##  ###', '##   ##', '##   ##'),
    B: G('###### ', '#######', '##   ##', '##   ##', '###### ', '###### ', '##   ##', '##   ##', '#######', '###### '),
    A: G('  ###  ', ' ##### ', '### ###', '##   ##', '##   ##', '#######', '#######', '##   ##', '##   ##', '##   ##'),
    M: G('##     ##', '###   ###', '#### ####', '#########', '## ### ##', '##  #  ##', '##     ##', '##     ##', '##     ##', '##     ##'),
    s: G('      ', '      ', '      ', ' #####', '######', '##    ', '##### ', ' #####', '    ##', '##### '),
    "'": G('##', '##', ' #', '# ', '  ', '  ', '  ', '  ', '  ', '  '),
    $: G('   #   ', ' ######', '#######', '## #   ', '###### ', ' ######', '   # ##', '#######', '###### ', '   #   '),
    4: G('    ###', '   ####', '  ## ##', ' ##  ##', '##   ##', '#######', '#######', '     ##', '     ##', '     ##'),
    0: G(' ##### ', '#######', '##   ##', '##  ###', '## # ##', '###  ##', '##   ##', '##   ##', '#######', ' ##### '),
    2: G(' ##### ', '#######', '##   ##', '     ##', '    ###', '  #### ', ' ####  ', '###    ', '#######', '#######'),
    8: G(' ##### ', '#######', '##   ##', '##   ##', ' ##### ', ' ##### ', '##   ##', '##   ##', '#######', ' ##### '),
    ' ': G('   ', '   ', '   ', '   ', '   ', '   ', '   ', '   ', '   ', '   ') } },
};
export function textW(str, f, sp) { const F = FONT[f]; sp = sp === undefined ? F.sp : sp; let w = 0; for (const ch of str) w += F.g[ch][0].length + sp; return w - sp; }
// draws with put(x, y) so the caller picks material, shadow, bold
export function glyphs(str, x, y, f, put, sp) { const F = FONT[f]; sp = sp === undefined ? F.sp : sp; let cx = R(x); y = R(y); for (const ch of str) { const g = F.g[ch]; if (!g) throw new Error('no glyph ' + ch + ' in ' + f); for (let j = 0; j < g.length; j++) for (let i = 0; i < g[j].length; i++) if (g[j][i] === '#') put(cx + i, y + j); cx += g[0].length + sp; } return cx - sp - R(x); }
export function text(buf, str, x, y, f, c, o = {}) { // raw palette colour c; o.shadow = palette colour of a 1 px drop; o.bold doubles stems; o.center
  if (o.center) x -= Math.floor((textW(str, f, o.sp) + (o.bold ? 1 : 0)) / 2);
  if (o.shadow !== undefined) glyphs(str, x, y, f, (px, py) => { buf.set(px + 1, py + 1, M.raw, o.shadow); if (o.bold) buf.set(px + 2, py + 1, M.raw, o.shadow); }, o.sp);
  return glyphs(str, x, y, f, (px, py) => { buf.set(px, py, M.raw, c); if (o.bold) buf.set(px + 1, py, M.raw, c); }, o.sp);
}

// ---- timing helpers
export const ease = { io: (t) => t * t * (3 - 2 * t), o: (t) => 1 - (1 - t) * (1 - t), o3: (t) => 1 - Math.pow(1 - t, 3), i: (t) => t * t, lin: (t) => t,
  back: (t) => { const s = 1.9; const u = t - 1; return 1 + u * u * ((s + 1) * u + s); } };
export const seg = (t, a, b, e = ease.io) => e(clamp((t - a) / (b - a)));
// keyed track: keys [[time, value, easeIntoThisKey]], value number or array; holds before first and after last
export function track(keys, t) {
  if (t <= keys[0][0]) return keys[0][1]; const n = keys.length; if (t >= keys[n - 1][0]) return keys[n - 1][1];
  for (let i = 0; i < n - 1; i++) { const a = keys[i], b = keys[i + 1]; if (t >= a[0] && t < b[0]) { const e = b[2] || ease.io; if (e === 'step') return a[1]; const u = e((t - a[0]) / (b[0] - a[0])); return Array.isArray(a[1]) ? a[1].map((v, k) => v + (b[1][k] - v) * u) : a[1] + (b[1] - a[1]) * u; } }
}
export const step = (keys, t) => { let v = keys[0][1]; for (const k of keys) if (t >= k[0]) v = k[1]; return v; }; // discrete value track
