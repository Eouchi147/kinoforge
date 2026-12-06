// Paper world toolkit: tileable paper textures, torn and cut paper pieces with baked soft shadows,
// halftone printing, generic silhouettes, hand drawn marker shapes. Every random value is seeded.
import { rng, TAU, clamp, lerp } from './lib.js';

export const C = {
  ink: '#1c1718', inkSoft: '#3b3133', hot: '#d3203f', hotDeep: '#9e1530', hi: '#ff8fbf', hiEdge: '#e0558f',
  news: '#efe6d6', white: '#f8f3ea', card: '#f4ead9', kraft: '#b68858', kraftDark: '#8c6440',
  rose: '#f2c4c0', blush: '#e9a9a6', sheer: '#d9a48a', sheerDeep: '#a8664e', gold: '#c9a04a', fringe: '#fbf7ef', night: '#1d1a24',
  fabric: '#5e1e2c', brand: '#2f7df6', node: '#79b4ff',
};

let R = 1; // sprite pixels per world unit
export const setR = (r) => { R = r; };
export const getR = () => R;

export function mk(w, h) {
  const c = document.createElement('canvas');
  c.width = Math.max(1, Math.ceil(w)); c.height = Math.max(1, Math.ceil(h));
  return c;
}

// ------------------------------------------------------------------ tileable textures
const TILE = 512;
function tileNoise(size, seed, periods, weights) {
  const out = new Float32Array(size * size);
  let norm = 0;
  periods.forEach((p, o) => {
    const r = rng(seed * 31 + o * 101 + 7);
    const g = new Float32Array(p * p);
    for (let i = 0; i < g.length; i++) g[i] = r();
    const a = weights[o]; norm += a;
    for (let y = 0; y < size; y++) {
      const fy = y / size * p, iy = Math.floor(fy); let ty = fy - iy; ty = ty * ty * (3 - 2 * ty);
      const y0 = iy % p, y1 = (iy + 1) % p;
      for (let x = 0; x < size; x++) {
        const fx = x / size * p, ix = Math.floor(fx); let tx = fx - ix; tx = tx * tx * (3 - 2 * tx);
        const x0 = ix % p, x1 = (ix + 1) % p;
        const v = lerp(lerp(g[y0 * p + x0], g[y0 * p + x1], tx), lerp(g[y1 * p + x0], g[y1 * p + x1], tx), ty);
        out[y * size + x] += a * v;
      }
    }
  });
  for (let i = 0; i < out.length; i++) out[i] /= norm;
  return out;
}
const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];

function makeTile(base, seed, { mottle = 16, grain = 9, fibres = 500, light = 'rgba(255,250,235,0.16)', dark = 'rgba(60,40,20,0.10)', flecks = 0, fleck = 'rgba(40,28,16,0.5)' } = {}) {
  const c = mk(TILE, TILE), x = c.getContext('2d');
  const id = x.createImageData(TILE, TILE), d = id.data;
  const n1 = tileNoise(TILE, seed, [4, 8, 16, 32], [1, 0.6, 0.35, 0.2]);
  const n2 = tileNoise(TILE, seed + 7, [96, 192], [1, 0.8]);
  const r = rng(seed + 3);
  const [br, bg, bb] = hex(base);
  for (let i = 0; i < TILE * TILE; i++) {
    const v = (n1[i] - 0.5) * mottle * 2 + (n2[i] - 0.5) * grain * 1.4 + (r() - 0.5) * grain;
    d[i * 4] = clamp(br + v * 1.02, 0, 255); d[i * 4 + 1] = clamp(bg + v, 0, 255); d[i * 4 + 2] = clamp(bb + v * 0.92, 0, 255); d[i * 4 + 3] = 255;
  }
  x.putImageData(id, 0, 0);
  x.lineCap = 'round';
  for (let k = 0; k < fibres; k++) {
    const px = r() * TILE, py = r() * TILE, len = 5 + r() * 26, a = r() * TAU, bend = (r() - 0.5) * 8;
    x.strokeStyle = r() < 0.55 ? light : dark; x.lineWidth = 0.5 + r() * 1.1;
    for (const ox of [-TILE, 0, TILE]) for (const oy of [-TILE, 0, TILE]) {
      const sx = px + ox, sy = py + oy;
      if (sx < -40 || sx > TILE + 40 || sy < -40 || sy > TILE + 40) continue;
      x.beginPath(); x.moveTo(sx, sy);
      x.quadraticCurveTo(sx + Math.cos(a) * len / 2 - Math.sin(a) * bend, sy + Math.sin(a) * len / 2 + Math.cos(a) * bend, sx + Math.cos(a) * len, sy + Math.sin(a) * len);
      x.stroke();
    }
  }
  x.fillStyle = fleck;
  for (let k = 0; k < flecks; k++) {
    const px = r() * TILE, py = r() * TILE, s = 0.5 + r() * 1.4;
    x.beginPath(); x.arc(px, py, s, 0, TAU); x.fill();
  }
  return c;
}

export const TILES = {};
export function buildTiles() {
  TILES.kraft = makeTile(C.kraft, 11, { mottle: 20, grain: 12, fibres: 900, light: 'rgba(235,200,150,0.22)', dark: 'rgba(70,45,20,0.20)', flecks: 160 });
  TILES.board = makeTile('#9f7449', 12, { mottle: 22, grain: 12, fibres: 1100, light: 'rgba(220,180,125,0.20)', dark: 'rgba(55,35,15,0.22)', flecks: 220 });
  TILES.news = makeTile(C.news, 13, { mottle: 9, grain: 7, fibres: 420, light: 'rgba(255,255,250,0.22)', dark: 'rgba(90,80,60,0.08)', flecks: 40, fleck: 'rgba(60,50,40,0.25)' });
  TILES.white = makeTile(C.white, 14, { mottle: 5, grain: 5, fibres: 260, light: 'rgba(255,255,255,0.3)', dark: 'rgba(90,80,60,0.05)' });
  TILES.card = makeTile(C.card, 15, { mottle: 7, grain: 6, fibres: 300, dark: 'rgba(110,90,60,0.07)' });
  TILES.black = makeTile('#24211e', 16, { mottle: 7, grain: 8, fibres: 500, light: 'rgba(120,110,95,0.16)', dark: 'rgba(0,0,0,0.2)' });
  TILES.yellow = makeTile('#f9d63c', 17, { mottle: 8, grain: 7, fibres: 300, light: 'rgba(255,250,200,0.25)', dark: 'rgba(120,90,10,0.08)' });
  TILES.hot = makeTile(C.hot, 18, { mottle: 10, grain: 8, fibres: 300, light: 'rgba(255,190,150,0.2)', dark: 'rgba(80,10,0,0.12)' });
  TILES.rose = makeTile(C.rose, 19, { mottle: 8, grain: 6, fibres: 320, light: 'rgba(255,240,240,0.28)', dark: 'rgba(120,40,50,0.08)' });
  TILES.blush = makeTile(C.blush, 20, { mottle: 10, grain: 7, fibres: 300, light: 'rgba(255,230,230,0.25)', dark: 'rgba(110,30,40,0.10)' });
  TILES.sheer = makeTile(C.sheer, 21, { mottle: 9, grain: 6, fibres: 160, light: 'rgba(255,230,210,0.25)', dark: 'rgba(90,40,20,0.10)' });
  TILES.gold = makeTile(C.gold, 22, { mottle: 16, grain: 10, fibres: 200, light: 'rgba(255,240,190,0.35)', dark: 'rgba(90,60,10,0.18)' });
  TILES.tissue = makeTile('#eadcc0', 23, { mottle: 6, grain: 5, fibres: 500, light: 'rgba(255,250,235,0.3)', dark: 'rgba(120,100,60,0.08)' });
  TILES.navy = makeTile('#262a3e', 24, { mottle: 7, grain: 8, fibres: 400, light: 'rgba(140,150,190,0.12)', dark: 'rgba(0,0,0,0.2)' });
  // the table: an oxblood woven fabric (department store display cloth)
  const f = makeTile(C.fabric, 25, { mottle: 14, grain: 10, fibres: 700, light: 'rgba(230,150,160,0.10)', dark: 'rgba(20,0,5,0.22)' });
  const fx = f.getContext('2d');
  for (let k = 0; k < TILE; k += 3) {
    fx.fillStyle = k % 6 ? 'rgba(255,190,200,0.05)' : 'rgba(0,0,0,0.10)'; fx.fillRect(0, k, TILE, 1.2);
    fx.fillStyle = k % 6 ? 'rgba(0,0,0,0.07)' : 'rgba(255,190,200,0.04)'; fx.fillRect(k, 0, 1.2, TILE);
  }
  TILES.fabric = f;
}

// fill the current path region (already clipped or as fillStyle) with a tile at pixel scale
export function tilePattern(x, key, seed = 0) {
  const p = x.createPattern(TILES[key], 'repeat');
  const r = rng(seed + 99);
  p.setTransform(new DOMMatrix().scale(1 / R).translate(r() * TILE, r() * TILE));
  return p;
}

// ------------------------------------------------------------------ paths
// rectangle with chosen torn sides ('t','r','b','l'); returns points and the torn runs
export function tornRect(w, h, seed, torn = 'trbl', amp = 5) {
  const r = rng(seed);
  const corners = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]];
  const sides = ['t', 'r', 'b', 'l'];
  const pts = [], runs = [];
  for (let s = 0; s < 4; s++) {
    const [ax, ay] = corners[s], [bx, by] = corners[(s + 1) % 4];
    const len = Math.hypot(bx - ax, by - ay), n = Math.max(2, Math.ceil(len / 4.5));
    const nx = (by - ay) / len, ny = -(bx - ax) / len; // outward normal (clockwise in y down)
    const isTorn = torn.includes(sides[s]);
    let d = 0, drift = 0;
    const run = [];
    for (let i = 0; i < n; i++) {
      const u = i / n;
      let off;
      if (isTorn) {
        drift += (r() - 0.5) * amp * 0.55; drift *= 0.9;
        d = drift + (r() - 0.5) * amp * 0.7 + Math.sin(u * 9 + seed) * amp * 0.35;
        off = d - amp * 0.4;
      } else off = (r() - 0.5) * 0.35;
      const p = [lerp(ax, bx, u) + nx * off, lerp(ay, by, u) + ny * off];
      pts.push(p); if (isTorn) run.push(p);
    }
    if (isTorn) { run.push([bx, by]); runs.push({ pts: run, nx, ny }); }
  }
  return { pts, runs };
}

export function polyPath(pts) {
  const p = new Path2D();
  p.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) p.lineTo(pts[i][0], pts[i][1]);
  p.closePath();
  return p;
}

// the white paper core and loose fibres that show along a torn edge (drawn behind the face)
export function fringe(x, runs, seed, col = C.fringe, width = 1) {
  const r = rng(seed + 5);
  x.save();
  x.globalCompositeOperation = 'destination-over';
  x.strokeStyle = col; x.fillStyle = col; x.lineCap = 'round'; x.lineJoin = 'round';
  for (const run of runs) {
    const { pts, nx, ny } = run;
    for (let i = 0; i < pts.length - 1; i++) {
      const [ax, ay] = pts[i], [bx, by] = pts[i + 1];
      x.lineWidth = (2.2 + r() * 5.5) * width;
      x.beginPath(); x.moveTo(ax + nx * 1.2, ay + ny * 1.2); x.lineTo(bx + nx * 1.2, by + ny * 1.2); x.stroke();
      if (r() < 0.45) {
        const l = 2 + r() * 6, a = Math.atan2(ny, nx) + (r() - 0.5) * 1.6;
        x.lineWidth = 0.5 + r() * 0.5;
        x.beginPath(); x.moveTo(ax + nx * 2, ay + ny * 2); x.lineTo(ax + nx * 2 + Math.cos(a) * l, ay + ny * 2 + Math.sin(a) * l); x.stroke();
      }
    }
  }
  x.restore();
}

// ------------------------------------------------------------------ piece builder
// paint(x) draws the whole piece in local units around (0,0); the builder bakes a soft shadow from its alpha.
export function piece({ w, h, pad = 36, paint, blur = 5, meta = {} }) {
  const cw = (w + 2 * pad) * R, ch = (h + 2 * pad) * R;
  const c = mk(cw, ch), x = c.getContext('2d');
  x.setTransform(R, 0, 0, R, c.width / 2, c.height / 2);
  paint(x);
  const s = mk(cw, ch), sx = s.getContext('2d');
  sx.filter = `blur(${(blur * R).toFixed(2)}px)`;
  sx.drawImage(c, 0, 0);
  sx.filter = 'none';
  sx.globalCompositeOperation = 'source-in';
  sx.fillStyle = '#24170b'; sx.fillRect(0, 0, s.width, s.height);
  return { img: c, sh: s, w, h, pad, meta };
}

// a sheet of paper: tile fill, optional torn sides with fringe, content drawn atop (kept inside the sheet)
export function sheet({ w, h, tile = 'news', seed = 1, torn = '', amp = 5, pad = 36, blur = 5, draw, meta = {}, edge = true, fringeCol }) {
  return piece({
    w, h, pad, blur, meta, paint: (x) => {
      const { pts, runs } = tornRect(w, h, seed, torn, amp);
      const path = polyPath(pts);
      x.fillStyle = tilePattern(x, tile, seed); x.fill(path);
      if (draw) { x.save(); x.clip(path); draw(x); x.restore(); }
      if (edge) {
        x.save(); x.clip(path);
        x.strokeStyle = 'rgba(40,25,10,0.18)'; x.lineWidth = 2; x.stroke(path);
        x.restore();
      }
      fringe(x, runs, seed, fringeCol || (tile === 'black' ? '#4a4540' : tile === 'kraft' || tile === 'board' ? '#d9bf98' : C.fringe));
    },
  });
}

// ------------------------------------------------------------------ halftone
export function halftone(x, bbox, shade, { step = 7, ang = 0.62, col = C.ink, k = 0.74 } = {}) {
  const [x0, y0, x1, y1] = bbox;
  const ca = Math.cos(ang), sa = Math.sin(ang), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  const rad = Math.hypot(x1 - x0, y1 - y0) / 2 + step;
  x.fillStyle = col; x.beginPath();
  for (let v = -rad; v <= rad; v += step) for (let u = -rad; u <= rad; u += step) {
    const px = cx + u * ca - v * sa, py = cy + u * sa + v * ca;
    if (px < x0 - step || px > x1 + step || py < y0 - step || py > y1 + step) continue;
    const s = shade(px, py);
    if (s <= 0.03) continue;
    const r = Math.sqrt(Math.min(1, s)) * step * k;
    x.moveTo(px + r, py); x.arc(px, py, r, 0, TAU);
  }
  x.fill();
}

// generic bust silhouettes, local units, about 400 tall (head top -190, base 200)
export function bustParts(kind = 'plain') {
  const head = new Path2D(); head.ellipse(0, -118, 50, 60, 0, 0, TAU);
  const body = new Path2D();
  body.moveTo(24, -72); body.lineTo(22, -44);
  body.bezierCurveTo(90, -38, 150, -22, 162, 40); body.lineTo(176, 200); body.lineTo(-176, 200); body.lineTo(-162, 40);
  body.bezierCurveTo(-150, -22, -90, -38, -22, -44); body.lineTo(-24, -72); body.closePath();
  const parts = [head, body];
  if (kind === 'chef') {
    const hat = new Path2D();
    hat.ellipse(-30, -198, 38, 32, 0, 0, TAU); hat.ellipse(30, -198, 38, 32, 0, 0, TAU); hat.ellipse(0, -218, 40, 34, 0, 0, TAU);
    hat.rect(-46, -192, 92, 30);
    parts.push(hat); parts.hat = hat;
  }
  if (kind === 'phone') {
    const hand = new Path2D(); hand.ellipse(64, -88, 26, 32, -0.3, 0, TAU);
    const ph = new Path2D(); ph.roundRect(40, -176, 34, 86, 8);
    parts.push(hand, ph); parts.phone = ph; parts.hand = hand;
  }
  parts.head = head; parts.body = body;
  return parts;
}

// paint a halftone paper cut-out of a figure: cream margin, ink dots, optional details
export function paintBust(x, kind, { margin = 11, light = [-0.6, -0.8], seed = 1, tile = 'news', ink = C.ink, step = 6.2 } = {}) {
  const parts = bustParts(kind);
  x.save();
  x.fillStyle = tilePattern(x, tile, seed); x.strokeStyle = x.fillStyle; x.lineJoin = 'round'; x.lineWidth = Math.max(0.01, margin * 2);
  for (const p of parts) { x.fill(p); if (margin > 0) x.stroke(p); }
  x.restore();
  const shade = (px, py) => 0.62 + 0.38 * clamp(((px - light[0] * 200) * 0.6 + (py - light[1] * 200) * 0.8) / 380 + 0.15);
  const inked = [parts.head, parts.hand].filter(Boolean);
  if (kind !== 'chef') inked.push(parts.body);
  x.save();
  const clip = new Path2D(); inked.forEach((p) => clip.addPath(p));
  x.clip(clip);
  halftone(x, [-190, -200, 190, 210], shade, { step, col: ink });
  x.restore();
  const whites = (p, s2) => { // outline first (doubled, half hidden by the fill) so overlapping sub-shapes show one clean edge
    x.save(); x.strokeStyle = ink; x.lineWidth = Math.max(4, step * 0.9); x.lineJoin = 'round'; x.stroke(p); x.restore();
    x.save(); x.fillStyle = tilePattern(x, 'white', seed + s2); x.fill(p); x.clip(p);
    halftone(x, [-190, -280, 190, 210], (px, py) => 0.06 + 0.32 * clamp((px + 120) / 300) * clamp((py + 280) / 420 + 0.3), { step: step * 0.9, col: ink });
    x.restore();
  };
  if (kind === 'chef') {
    whites(parts.body, 5);
    x.save(); x.clip(parts.body);
    x.strokeStyle = ink; x.lineWidth = Math.max(2, step * 0.4);
    x.beginPath(); x.moveTo(-22, -44); x.quadraticCurveTo(0, 10, 40, 30); x.lineTo(40, 200); x.stroke();
    x.fillStyle = ink;
    for (const by of [60, 105, 150]) for (const bx of [10, 70]) { x.beginPath(); x.arc(bx, by, step * 0.95, 0, TAU); x.fill(); }
    x.fillStyle = tilePattern(x, 'hot', seed + 2); x.beginPath(); x.moveTo(-30, -46); x.lineTo(30, -46); x.lineTo(0, -6); x.closePath(); x.fill();
    x.restore();
    whites(parts.hat, 3);
    x.save(); x.clip(parts.hat); x.strokeStyle = ink; x.lineWidth = Math.max(2, step * 0.45); x.beginPath(); x.moveTo(-46, -170); x.lineTo(46, -170); x.stroke(); x.restore();
  }
  if (kind === 'boss') { // white shirt V and a tie
    x.save(); x.clip(parts.body);
    const v = new Path2D(); v.moveTo(-34, -44); v.lineTo(34, -44); v.lineTo(0, 70); v.closePath();
    x.fillStyle = tilePattern(x, 'white', seed + 7); x.fill(v);
    const tie = new Path2D(); tie.moveTo(-11, -38); tie.lineTo(11, -38); tie.lineTo(7, -22); tie.lineTo(16, 60); tie.lineTo(0, 80); tie.lineTo(-16, 60); tie.lineTo(-7, -22); tie.closePath();
    x.fillStyle = tilePattern(x, 'hot', seed + 2); x.fill(tie);
    x.save(); x.clip(tie); halftone(x, [-20, -40, 20, 82], (px) => 0.15 + 0.3 * clamp((px + 16) / 32), { step: 4.5, col: C.hotDeep }); x.restore();
    x.restore();
  }
  if (kind === 'phone' && parts.phone) {
    x.fillStyle = tilePattern(x, 'white', seed + 9); x.fill(parts.phone);
    x.strokeStyle = ink; x.lineWidth = 5; x.stroke(parts.phone);
    x.fillStyle = ink; x.fillRect(46, -156, 18, 46);
    x.save(); x.clip(parts.hand); halftone(x, [30, -125, 85, -60], shade, { step, col: ink }); x.restore();
  }
  return parts;
}

// ------------------------------------------------------------------ marker shapes (polylines in local units)
export function loop(cx, cy, rx, ry, seed, { turns = 1.12, start, tilt = 0 } = {}) {
  const r = rng(seed);
  const a0 = start ?? (-2.4 + r() * 0.6), n = Math.ceil(70 * turns), ph = r() * TAU, ph2 = r() * TAU;
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const u = i / n, a = a0 + TAU * turns * u;
    const f = 1 + 0.045 * Math.sin(3 * a + ph) + 0.03 * Math.sin(5 * a + ph2) + (u - 0.5) * 0.09;
    const ex = Math.cos(a) * rx * f, ey = Math.sin(a) * ry * f;
    pts.push([cx + ex * Math.cos(tilt) - ey * Math.sin(tilt), cy + ex * Math.sin(tilt) + ey * Math.cos(tilt)]);
  }
  return [pts];
}

export function wobLine(x0, y0, x1, y1, seed, wob = 2.2, n = 24) {
  const r = rng(seed), ph = r() * TAU, len = Math.hypot(x1 - x0, y1 - y0);
  const nx = -(y1 - y0) / len, ny = (x1 - x0) / len;
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const u = i / n, d = Math.sin(u * Math.PI * 1.3 + ph) * wob + Math.sin(u * 11 + ph) * wob * 0.25;
    pts.push([lerp(x0, x1, u) + nx * d, lerp(y0, y1, u) + ny * d]);
  }
  return pts;
}

export function arrow(x0, y0, x1, y1, seed, { bend = 0.18, head = 30 } = {}) {
  const len = Math.hypot(x1 - x0, y1 - y0), nx = -(y1 - y0) / len, ny = (x1 - x0) / len;
  const cx = (x0 + x1) / 2 + nx * bend * len, cy = (y0 + y1) / 2 + ny * bend * len;
  const r = rng(seed), shaft = [];
  for (let i = 0; i <= 30; i++) {
    const u = i / 30;
    const px = (1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * cx + u * u * x1;
    const py = (1 - u) * (1 - u) * y0 + 2 * (1 - u) * u * cy + u * u * y1;
    shaft.push([px + Math.sin(u * 7 + seed) * 1.2, py + Math.cos(u * 6 + seed) * 1.2]);
  }
  const [ax, ay] = shaft[shaft.length - 4];
  const dir = Math.atan2(y1 - ay, x1 - ax);
  const hl = head * (0.9 + r() * 0.2);
  const h1 = [[x1 + Math.cos(dir + Math.PI - 0.5) * hl, y1 + Math.sin(dir + Math.PI - 0.5) * hl], [x1, y1]];
  const h2 = [[x1, y1], [x1 + Math.cos(dir + Math.PI + 0.48) * hl * 0.95, y1 + Math.sin(dir + Math.PI + 0.48) * hl * 0.95]];
  return [shaft, h1, h2];
}

export function polyLen(pts) {
  let L = 0; for (let i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
  return L;
}

// draw marker strokes up to progress p (0..1) across all strokes in order
export function drawMarker(x, strokes, p, { w = 9, col = C.hot, alpha = 0.95 } = {}) {
  if (p <= 0) return;
  const lens = strokes.map(polyLen), total = lens.reduce((a, b) => a + b, 0);
  let budget = p * total;
  x.save();
  x.lineCap = 'round'; x.lineJoin = 'round';
  for (let s = 0; s < strokes.length && budget > 0; s++) {
    const pts = strokes[s];
    const path = new Path2D(); path.moveTo(pts[0][0], pts[0][1]);
    let acc = 0;
    for (let i = 1; i < pts.length; i++) {
      const seg = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (acc + seg >= budget) { const u = (budget - acc) / seg; path.lineTo(lerp(pts[i - 1][0], pts[i][0], u), lerp(pts[i - 1][1], pts[i][1], u)); acc = budget; break; }
      acc += seg; path.lineTo(pts[i][0], pts[i][1]);
    }
    budget -= lens[s];
    x.globalAlpha = alpha; x.strokeStyle = col; x.lineWidth = w; x.stroke(path);
    x.globalAlpha = alpha * 0.28; x.strokeStyle = '#ffffff'; x.lineWidth = w * 0.22;
    x.save(); x.translate(w * 0.16, -w * 0.12); x.stroke(path); x.restore();
  }
  x.restore();
}

// highlighter swipe from x0 to x1 (progress p) centred on y, multiplied over the page
export function drawHighlight(x, x0, x1, y, h, p, seed, col = C.hi) {
  if (p <= 0) return;
  const r = rng(seed), xe = lerp(x0, x1, clamp(p));
  const n = 14;
  x.save();
  x.globalCompositeOperation = 'multiply';
  x.globalAlpha = 0.82; x.fillStyle = col;
  x.beginPath();
  x.moveTo(x0 + r() * 4, y - h / 2 + r() * 3);
  for (let i = 1; i <= n; i++) x.lineTo(lerp(x0, xe, i / n), y - h / 2 + (r() - 0.5) * 2.5 - i * 0.15);
  x.lineTo(xe + 3, y - h / 2 + h * 0.3); x.lineTo(xe + 1, y + h / 2 - 2);
  for (let i = n; i >= 0; i--) x.lineTo(lerp(x0, xe, i / n), y + h / 2 + (r() - 0.5) * 2.5 - i * 0.15);
  x.closePath(); x.fill();
  x.globalAlpha = 0.2; x.fillStyle = C.hiEdge;
  x.fillRect(x0, y + h / 2 - 5, xe - x0, 3);
  x.restore();
}

// handwritten marker words revealed left to right
export function drawScript(x, text, px, py, size, p, { col = C.hot, rot = 0, font = 'KMarker', align = 'left' } = {}) {
  if (p <= 0) return;
  x.save();
  x.translate(px, py); x.rotate(rot);
  x.font = `${size}px ${font}`; x.textBaseline = 'alphabetic'; x.textAlign = 'left';
  const tw = x.measureText(text).width;
  const ox = align === 'center' ? -tw / 2 : 0;
  x.beginPath(); x.rect(ox - 10, -size * 1.2, (tw + 20) * clamp(p), size * 1.8); x.clip();
  x.globalAlpha = 0.95; x.fillStyle = col; x.fillText(text, ox, 0);
  x.restore();
}

// fake column text: ink bars that read as print from a distance and contain no words
export function textBars(x, x0, y0, w, lines, { lh = 12, th = 5, col = 'rgba(40,34,28,0.55)', seed = 1, ragged = true } = {}) {
  const r = rng(seed);
  x.fillStyle = col;
  for (let l = 0; l < lines; l++) {
    let cx = x0; const end = x0 + w * (ragged && l % 7 === 6 ? 0.45 + r() * 0.3 : 1);
    while (cx < end - 6) {
      const ww = Math.min(end - cx, 8 + r() * 34);
      x.fillRect(cx, y0 + l * lh, ww, th);
      cx += ww + 4 + r() * 2;
    }
  }
}

// ------------------------------------------------------------------ generic women figures (no likeness, no faces)
// kinds: 'seller' (bob, red blazer), 'buyer' (bun, glasses, black jacket, pearls), 'cover' (bob, black blazer)
export function paintFigure(x, kind, { seed = 1, step = 6.2, ink = C.ink } = {}) {
  const head = new Path2D(); head.ellipse(0, -122, 44, 56, 0, 0, TAU);
  const neck = new Path2D(); neck.rect(-17, -82, 34, 44);
  const body = new Path2D();
  body.moveTo(-18, -46); body.bezierCurveTo(-70, -40, -128, -30, -138, 30); body.lineTo(-150, 200); body.lineTo(150, 200); body.lineTo(138, 30);
  body.bezierCurveTo(128, -30, 70, -40, 18, -46); body.closePath();
  const hair = new Path2D();
  if (kind === 'buyer') {
    hair.ellipse(0, -136, 48, 46, 0, Math.PI, TAU); hair.lineTo(48, -120); hair.lineTo(-48, -120); hair.closePath();
    hair.moveTo(30, -190); hair.ellipse(0, -190, 30, 26, 0, 0, TAU);
  } else {
    hair.moveTo(-58, -64); hair.bezierCurveTo(-66, -120, -60, -184, 0, -186); hair.bezierCurveTo(60, -184, 66, -120, 58, -64);
    hair.bezierCurveTo(46, -60, 40, -70, 38, -86); hair.bezierCurveTo(40, -118, 30, -140, -6, -140); hair.bezierCurveTo(-30, -128, -38, -110, -38, -86);
    hair.bezierCurveTo(-40, -70, -46, -60, -58, -64); hair.closePath();
  }
  // cream cut margin
  x.save(); x.fillStyle = tilePattern(x, 'news', seed); x.strokeStyle = x.fillStyle; x.lineJoin = 'round'; x.lineWidth = 22;
  for (const p of [head, neck, body, hair]) { x.fill(p); x.stroke(p); }
  x.restore();
  const shade = (px, py) => 0.55 + 0.4 * clamp(((px + 120) * 0.6 + (py + 160) * 0.8) / 380);
  x.save(); const sk = new Path2D(); sk.addPath(head); sk.addPath(neck); x.clip(sk);
  x.fillStyle = tilePattern(x, 'sheer', seed + 1); x.fillRect(-60, -190, 120, 160);
  halftone(x, [-60, -190, 60, -30], (px, py) => 0.12 + 0.35 * clamp((px + 40) / 90), { step: step * 0.85, col: C.sheerDeep });
  x.restore();
  x.save(); x.clip(hair); x.fillStyle = ink; x.fillRect(-80, -230, 160, 180);
  halftone(x, [-80, -230, 80, -50], (px, py) => 0.18 * clamp((-px + 40) / 90), { step: step * 0.8, col: '#5a4a4c' });
  x.restore();
  const jacket = kind === 'seller' ? 'hot' : 'black';
  x.save(); x.clip(body); x.fillStyle = tilePattern(x, jacket, seed + 2); x.fillRect(-160, -60, 320, 270);
  halftone(x, [-160, -60, 160, 210], (px, py) => (shade(px, py) - 0.55) * 0.9, { step, col: kind === 'seller' ? C.hotDeep : '#000' });
  const v = new Path2D(); v.moveTo(-30, -46); v.lineTo(30, -46); v.lineTo(0, 64); v.closePath();
  x.fillStyle = tilePattern(x, 'white', seed + 3); x.fill(v);
  x.strokeStyle = 'rgba(0,0,0,0.35)'; x.lineWidth = 3;
  x.beginPath(); x.moveTo(-30, -46); x.lineTo(-58, 40); x.lineTo(-20, 30); x.lineTo(0, 64); x.lineTo(20, 30); x.lineTo(58, 40); x.lineTo(30, -46); x.stroke();
  x.restore();
  if (kind === 'buyer') { // pearls and glasses
    x.fillStyle = tilePattern(x, 'white', seed + 4);
    for (let k = 0; k < 9; k++) { const a = Math.PI * (0.15 + 0.7 * k / 8); x.beginPath(); x.arc(Math.cos(a) * 30, -54 + Math.sin(a) * 26, 5.5, 0, TAU); x.fill(); }
    x.strokeStyle = ink; x.lineWidth = 5;
    x.beginPath(); x.arc(-18, -120, 14, 0, TAU); x.moveTo(32, -120); x.arc(18, -120, 14, 0, TAU); x.moveTo(-4, -122); x.lineTo(4, -122); x.stroke();
  }
  return { head, body, hair };
}
