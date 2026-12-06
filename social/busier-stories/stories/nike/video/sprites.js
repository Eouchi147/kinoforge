// sprites.js: characters, props and UI for "Out of the trunk". The joint-built figure, coin, sparkles, RPG window and
// sky ramp are copied from stories/shopify/video/sprites.js; everything else (cars, van, runners, firs, rain, ship,
// rosette, shoes) is new for this story. Every function draws into the current layer in world coordinates.
import { R, S, px, rect, line, ell, shEll, box, fillPoly, limb, clamp, lerp, hash, hash2, bay, bay2, text, textW, withEm, shade } from './engine.js';

const TAU = Math.PI * 2;

// ---------------------------------------------------------------- people (generic stylised figures, no likeness)
// p: x, gy (ground under the feet), f facing (1 right, -1 left), crouch 0..1, lean px, walk phase (null = stand),
// feet [[x,y],[x,y]] override, hands {b:[x,y], fr:[x,y]} override, skin, hair, hairR, top, pants, look ('open','blink','happy','wide'),
// mouth ('flat','smile','open','o','grin'), hat ('beanie','chef','cap','none'), apron ramp, scarf ramp, hold fn(hx, hy) on the front hand
export function person(p) {
  const f = p.f || 1, cr = p.crouch || 0, gy = p.gy;
  let bob = p.bob || 0, ph = p.walk;
  let feet = p.feet;
  if (!feet) {
    if (ph !== null && ph !== undefined) {
      const a = Math.sin(ph * TAU), c = Math.cos(ph * TAU);
      const st = p.stride || 4, lift = p.lift || 2.2; feet = [[p.x + f * st * a, gy - Math.max(0, lift * c)], [p.x - f * st * a, gy - Math.max(0, -lift * c)]];
      bob += Math.abs(a) > 0.7 ? 0 : -1;
    } else feet = [[p.x - 3, gy], [p.x + 3, gy]];
  }
  const hipX = p.x + (p.hipDx || 0), hipY = gy - 17 + cr * 6 + bob;
  const shX = hipX + (p.lean || 0), shY = hipY - 13;
  const hx = shX + (p.lean || 0) * 0.35 + f * 1 + (p.headDx || 0), hy = shY - 8 + (p.headDy || 0);
  const top = p.top ?? R.HOOD, pants = p.pants ?? R.INK, skin = p.skin ?? R.SKA;
  const swing = ph !== null && ph !== undefined ? Math.sin(ph * TAU) * (p.armSwing || 3) : 0;
  const hands = Object.assign({ b: [shX - f * 5 - f * swing, shY + 13], fr: [shX + f * 6 + f * swing, shY + 13] }, p.hands || {});
  const shB = [shX - f * 5, shY + 2], shF = [shX + f * 5, shY + 2];

  // back arm (behind the body)
  arm(shB, hands.b, top, skin, 1, f, p.holdB);
  // legs: the back leg is one step darker
  const legOrder = f > 0 ? [0, 1] : [1, 0];
  for (const k of legOrder) {
    const ft = feet[k], hs = [hipX + (k ? 2 : -2), hipY], kneeBend = f * (1.5 + cr * 4);
    const knee = [(hs[0] + ft[0]) / 2 + kneeBend, (hs[1] + ft[1]) / 2 - cr * 1.5];
    const lv = k === legOrder[0] ? 1 : 2;
    limb(hs[0], hs[1], knee[0], knee[1], pants, lv, 4); limb(knee[0], knee[1], ft[0], ft[1] - 2, p.shorts ? skin : pants, p.shorts ? lv + 1 : lv, p.shorts ? 3 : 4);
    if (p.shorts) { const sk = p.sock ?? R.PAPER; rect(Math.round(ft[0]) - 1, Math.round(ft[1]) - 4, 3, 2, sk, 4 - lv + 1); }
    // shoe pointing the facing way
    const sx = Math.round(ft[0]) - 2 + f, sy = Math.round(ft[1]) - 2;
    rect(sx, sy, 5, 2, p.shoes ?? R.INK, 2); px(f > 0 ? sx + 4 : sx, sy, p.shoes ?? R.INK, 3);
  }
  // torso
  const tl = (x) => { const u = (x - shX) / 6; return u < -0.5 ? 3 : u > 0.45 ? 1 : 2; };
  fillPoly([[shX - 6, shY], [shX + 6, shY], [hipX + 5, hipY + 2], [hipX - 5, hipY + 2]], top, 2, (x, y) => px(x, y, top, y >= hipY ? 1 : y <= shY ? 3 : tl(x)));
  if (p.zip !== false) line(shX + f * 1, shY + 2, hipX + f * 1, hipY, top, 1);
  if (p.apron !== undefined) {
    const ar = p.apron; fillPoly([[shX - 4, shY + 4], [shX + 4, shY + 4], [hipX + 5, hipY + 7], [hipX - 5, hipY + 7]], ar, 3, (x, y) => px(x, y, ar, y > hipY + 5 ? 2 : (x - shX) / 4 > 0.5 ? 2 : 3));
    line(shX - 4, shY + 4, shX - 3, shY, ar, 2); line(shX + 4, shY + 4, shX + 3, shY, ar, 2); rect(hipX - 2, hipY - 3, 4, 2, ar, 2);
  }
  if (p.scarf !== undefined) {
    const sr = p.scarf; rect(shX - 5, shY - 1, 11, 3, sr, 3); rect(shX - 5, shY + 1, 11, 1, sr, 2);
    const wv = p.scarfT || 0; for (let i = 0; i < 9; i++) { const xx = shX - f * (5 + i), yy = shY + 1 + Math.round(Math.sin(wv * 9 + i * 0.8) * (i / 4)) + (p.scarfDrop ? i * 0.6 : 0); px(xx, yy, sr, 3); px(xx, yy + 1, sr, 2); }
  }
  // neck shadow and head
  rect(hx - 2, hy + 7, 5, 2, skin, 1);
  shEll(hx, hy, 7, 8, skin, 2, { lx: -0.55, ly: -0.6 });
  px(hx + f * 8, hy + 1, skin, 2); px(hx + f * 8, hy + 2, skin, 1); // nose in 3/4
  px(hx - f * 7, hy + 1, skin, 1); px(hx - f * 7, hy + 2, skin, 1); // ear
  face(hx, hy, f, p, skin);
  hair(hx, hy, f, p);
  // front arm, outlined against the torso
  arm(shF, hands.fr, top, skin, 2, f, p.hold, true);
  return { hx, hy, shX, shY, hipX, hipY, hands };
}
function ik(sh, hand, f, up = 7) {
  const dx = hand[0] - sh[0], dy = hand[1] - sh[1], d = Math.hypot(dx, dy) || 1, mx = (sh[0] + hand[0]) / 2, my = (sh[1] + hand[1]) / 2;
  if (d >= up * 2) return [mx, my];
  const h = Math.sqrt(up * up - (d / 2) * (d / 2)); let nx = -dy / d, ny = dx / d; if (ny < 0 || (Math.abs(ny) < 0.2 && nx * f > 0)) { nx = -nx; ny = -ny; }
  return [mx + nx * h, my + ny * h];
}
function arm(sh, hand, top, skin, lv, f, hold, contour) {
  const el = ik(sh, hand, f);
  if (contour) { limb(sh[0], sh[1] + 1, el[0], el[1], R.INK, 1, 5); limb(el[0], el[1], hand[0], hand[1], R.INK, 1, 5); }
  limb(sh[0], sh[1], el[0], el[1], top, lv, 3); limb(el[0], el[1], hand[0], hand[1], top, lv, 3);
  rect(Math.round(hand[0]) - 1, Math.round(hand[1]) - 1, 3, 3, skin, 2); px(Math.round(hand[0]) - 1, Math.round(hand[1]) - 1, skin, 3);
  if (hold) hold(Math.round(hand[0]), Math.round(hand[1]));
}
function face(hx, hy, f, p, skin) {
  const look = p.look || 'open', ex = [hx + f * 2 - 3, hx + f * 2 + 2], ey = hy;
  const hr = p.hairR ?? R.HAIRA;
  for (const x of ex) {
    if (look === 'blink') { rect(x, ey + 1, 2, 1, skin, 0); continue; }
    if (look === 'happy') { px(x, ey + 1, R.INK, 1); px(x + 1, ey, R.INK, 1); px(x + 2 > x + 1 ? x + 1 : x, ey, R.INK, 1); continue; }
    if (look === 'shut') { rect(x, ey, 2, 1, R.INK, 1); continue; }
    const big = look === 'wide';
    rect(x, ey - (big ? 1 : 0), 2, big ? 3 : 2, R.PAPER, 4);
    const pxx = f > 0 ? x + 1 : x; rect(pxx, ey, 1, 2, R.INK, 0); if (big) px(pxx, ey - 1, R.INK, 0);
  }
  // brows
  const by = ey - 2 - (p.brow || 0);
  for (const x of ex) { px(x, by + (p.angry ? (x === ex[0] ? (f > 0 ? 0 : 1) : (f > 0 ? 1 : 0)) : 0), hr, 1); px(x + 1, by + (p.angry ? (x === ex[0] ? (f > 0 ? 1 : 0) : (f > 0 ? 0 : 1)) : 0), hr, 1); }
  px(ex[0] - 1, ey + 2, R.ROSE, 3); px(ex[1] + 2, ey + 2, R.ROSE, 3); // cheeks
  const mx = hx + f * 2, my = hy + 4, m = p.mouth || 'flat';
  if (m === 'flat') rect(mx - 1, my, 2, 1, skin, 0);
  else if (m === 'smile') { rect(mx - 1, my, 3, 1, skin, 0); px(mx - 2, my - 1, skin, 0); px(mx + 2, my - 1, skin, 0); }
  else if (m === 'grin') { rect(mx - 2, my - 1, 5, 2, R.RED, 0); rect(mx - 2, my - 1, 5, 1, R.PAPER, 4); px(mx - 3, my - 2, skin, 0); px(mx + 3, my - 2, skin, 0); }
  else if (m === 'open') { rect(mx - 1, my - 1, 3, 3, R.RED, 0); px(mx, my, R.RED, 2); }
  else if (m === 'o') { rect(mx - 1, my - 1, 2, 2, R.RED, 0); }
  else if (m === 'frown') { rect(mx - 1, my, 3, 1, skin, 0); px(mx - 2, my + 1, skin, 0); px(mx + 2, my + 1, skin, 0); }
}
function hair(hx, hy, f, p) {
  const hr = p.hairR ?? R.HAIRA, hat = p.hat || 'none';
  // hair cap: rows above the eyes, plus the back of the head
  for (let j = -9; j <= 3; j++) for (let i = -8; i <= 8; i++) {
    const u = i / 7.5, v = j / 8.5; if (u * u + v * v > 1) continue;
    const back = i * f < -2;
    const fringe = j <= -4 + ((((i + 20) * 3) % 4) < 2 ? 1 : 0) - (i * f > 3 ? 1 : 0);
    if (fringe || (back && j <= (p.long ? 3 : 0))) px(hx + i, hy + j, hr, j < -6 ? 3 : (i * f < -4 ? 1 : 2));
  }
  if (p.long) for (let j = 2; j < 10; j++) { px(hx - f * 6, hy + j, hr, 1); px(hx - f * 5, hy + j, hr, 2); px(hx - f * 7, hy + j - 1, hr, 1); }
  if (hat === 'beanie') {
    const hc = p.hatR ?? R.RED;
    for (let j = -10; j <= -3; j++) for (let i = -8; i <= 8; i++) { const u = i / 7.6, v = (j + 1) / 9.5; if (u * u + v * v > 1) continue; px(hx + i, hy + j, hc, j >= -4 ? 4 : (i < -3 ? 3 : i > 4 ? 1 : 2)); }
    for (let i = -7; i <= 7; i += 2) px(hx + i, hy - 4, hc, 3);
    shEll(hx - f * 1, hy - 11, 2.2, 2.2, R.PAPER, 3);
  } else if (hat === 'chef') {
    rect(hx - 6, hy - 9, 13, 4, R.PAPER, 3); rect(hx - 6, hy - 6, 13, 1, R.PAPER, 2);
    shEll(hx - 3, hy - 12, 4, 3, R.PAPER, 3); shEll(hx + 3, hy - 12, 4, 3, R.PAPER, 3); shEll(hx, hy - 14, 4, 3, R.PAPER, 4);
  } else if (hat === 'cap') {
    const hc = p.hatR ?? R.BLUE;
    for (let j = -10; j <= -4; j++) for (let i = -8; i <= 8; i++) { const u = i / 7.6, v = (j + 2) / 8.5; if (u * u + v * v > 1) continue; px(hx + i, hy + j, hc, i < -3 ? 3 : 2); }
    for (let i = 0; i < 6; i++) px(hx + f * (4 + i), hy - 4, hc, 1); for (let i = 0; i < 5; i++) px(hx + f * (4 + i), hy - 5, hc, 2);
  } else if (hat === 'bun') { shEll(hx - f * 3, hy - 10, 3.5, 3, hr, 2); }
  else if (hat === 'flower') { shEll(hx - f * 5, hy - 6, 2, 2, R.ROSE, 3); px(hx - f * 5, hy - 6, R.YEL, 4); }
}

export function coin(x, y, t, l = 3) {
  const w = [5, 4, 2, 1, 2, 4][Math.floor(t * 12) % 6]; withEm(() => { for (let j = -2; j <= 2; j++) for (let i = 0; i < w; i++) { const xx = x - Math.floor(w / 2) + i; if (Math.abs(j) === 2 && (i === 0 || i === w - 1) && w > 2) continue; px(xx, y + j, R.YEL, i === 0 ? l + 1 : i === w - 1 ? l - 1 : l); } if (w > 2) px(x, y, R.YEL, l - 1); });
}
export function sparkle(x, y, ph, col = R.AMB) {
  // ph 0..1 life: grows to a 5 px star and shrinks
  const s = ph < 0.5 ? ph * 2 : (1 - ph) * 2; if (s <= 0) return; const n = Math.round(s * 3);
  withEm(() => { px(x, y, R.PAPER, 4); for (let k = 1; k <= n; k++) { const l = k === n ? 3 : 4; px(x - k, y, col, l); px(x + k, y, col, l); px(x, y - k, col, l); px(x, y + k, col, l); } if (n >= 2) { px(x - 1, y - 1, col, 3); px(x + 1, y + 1, col, 3); px(x + 1, y - 1, col, 3); px(x - 1, y + 1, col, 3); } });
}
export function sparkleRing(cx, cy, t, r, k = 1, n = 5, col = R.AMB) {
  for (let i = 0; i < n; i++) { const ph = (t * 1.6 + i / n) % 1, a = i * 2.4 + Math.floor(t * 1.6 + i / n) * 1.7; if (hash(i * 31 + Math.floor(t * 1.6 + i / n)) > k) continue; sparkle(cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.9, ph, col); }
}
export function heart(x, y, full = true) {
  const rows = ['0110110', '1111111', '1111111', '0111110', '0011100', '0001000'];
  withEm(() => rows.forEach((r, j) => { for (let i = 0; i < 7; i++) if (r[i] === '1') px(x + i, y + j, full ? R.RED : R.INK, full ? (j === 1 && i === 1 ? 4 : j > 3 ? 2 : 3) : 2); }));
}

export function uiBox(x, y, w, h, o = {}) {
  x = Math.round(x); y = Math.round(y);
  withEm(() => {
    const fillR = o.r ?? R.BLUE;
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      const corner = (i < 2 || i >= w - 2) && (j < 2 || j >= h - 2) && !((i === 1 || i === w - 2) && (j === 1 || j === h - 2));
      if ((i === 0 || i === w - 1) && (j === 0 || j === h - 1)) continue;
      if (corner) continue;
      let r = fillR, l; const g = j / h;
      if (i === 0 || j === 0 || i === w - 1 || j === h - 1) { r = R.INK; l = 0; }
      else if (i === 1 || j === 1 || i === w - 2 || j === h - 2) { r = R.PAPER; l = (i === w - 2 || j === h - 2) ? 2 : 4; }
      else if (i === 2 || j === 2 || i === w - 3 || j === h - 3) { r = R.INK; l = 1; }
      else l = (o.flat ? 1 : (bay(i, j) < 0.7 - g * 0.8 ? 2 : 1));
      px(x + i, y + j, r, l);
    }
  });
}
// typed lines: n = visible characters; caret blinks at the end while typing
export function typed(lines, x, y, n, t, o = {}) {
  let left = n, yy = y; const lh = o.lh || 10;
  for (const ln of lines) { const k = Math.max(0, Math.min(ln.length, left)); if (k > 0) text(ln.slice(0, k), x, yy, { r: o.r ?? R.PAPER, l: o.l ?? 4, sh: [R.INK, 0], grad: false }); left -= ln.length; if (left < 0) { break; } yy += lh; }
  const done = n >= lines.reduce((a, s) => a + s.length, 0);
  if (o.prompt && done && Math.floor(t * 3) % 2 === 0) withEm(() => { const tx = x + (o.pw || 108), ty = y + lines.length * lh - 4; for (let j = 0; j < 3; j++) for (let i = j; i < 5 - j; i++) px(tx + i, ty + j, R.AMB, 3); });
}

export function skyGrad(y0, y1, r, l0, l1) { // dithered vertical ramp from level l0 at y0 to l1 at y1 (screen space)
  for (let y = y0; y < y1; y++) { const g = (y - y0) / (y1 - y0), v = lerp(l0, l1, g); for (let x = 0; x < 180; x++) { const fl = Math.floor(v), fr = v - fl; S.cur[y * 180 + x] = (r * 8 + clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4) + 1) | (S.em ? 1024 : 0); } }
}
export function stars(t, n, y1, seed = 3) { withEm(() => { for (let i = 0; i < n; i++) { const x = hash(i * 17 + seed) * 180, y = hash(i * 23 + seed) * y1, tw = hash(i * 5 + Math.floor(t * 4 + i)) ; if (tw < 0.15) continue; px(x + S.cx, y + S.cy, R.SNOW, tw > 0.85 ? 4 : 3); } }); }

// ---------------------------------------------------------------- cast (generic figures, no likeness)
export const KNIGHT = { skin: R.SKA, hairR: R.HAIRA, top: R.BLUE, pants: R.WOOD, hat: 'none', shoes: R.CREAM };          // young salesman: navy jacket
export const COACH = { skin: R.SKB, hairR: R.HAIRG, top: R.GRASS, pants: R.INK, hat: 'cap', hatR: R.YEL, shoes: R.CREAM }; // the old coach: green windbreaker, cap
export const RUNNERS = [
  { skin: R.SKB, hairR: R.HAIRA, top: R.RED, pants: R.INK, shorts: true, zip: false, shoes: R.CREAM },
  { skin: R.SKA, hairR: R.HAIRB, top: R.YEL, pants: R.BLUE, shorts: true, zip: false, long: true, hat: 'bun', shoes: R.CREAM },
  { skin: R.SKB, hairR: R.HAIRA, top: R.PAPER, pants: R.RED, shorts: true, zip: false, shoes: R.CREAM },
  { skin: R.SKA, hairR: R.HAIRA, top: R.CAR, pants: R.INK, shorts: true, zip: false, shoes: R.CREAM },
];
export const TRADE = { skin: R.SKB, hairR: R.HAIRA, top: R.BLUE, pants: R.BLUE, hat: 'cap', hatR: R.AMB, zip: false, apron: R.AMB, shoes: R.INK };

// ---------------------------------------------------------------- shoes and boxes (plain: no stripes, no marks)
// a running shoe in profile, f = toe direction; 9 x 5
export function shoe(x, y, f = 1, col = R.CREAM) {
  x = Math.round(x); y = Math.round(y);
  const rows = ['000111000', '001111100', '011111110', '111111111', '222222222'];
  for (let j = 0; j < 5; j++) for (let i = 0; i < 9; i++) { const c = rows[j][f > 0 ? i : 8 - i]; if (c === '0') continue;
    if (c === '2') px(x + i, y + j, R.RED, i % 3 === 0 ? 2 : 3); else px(x + i, y + j, col, j === 0 || (j === 1 && i < 6) ? 4 : (f > 0 ? i > 6 : i < 2) ? 2 : 3); }
  px(x + (f > 0 ? 4 : 4), y + 1, R.INK, 1); px(x + (f > 0 ? 5 : 3), y + 2, R.INK, 1); // lace gap
}
export function shoebox(x, y, w = 9, h = 5, lv = 3) { box(x, y, w, h, R.AMB, lv); rect(x, y + 1, w, 1, R.CREAM, lv); px(x + w - 1, y + 1, R.CREAM, lv - 1); }

// ---------------------------------------------------------------- the car: a generic early-sixties compact, no badge
// side view. x0 = left end, gy = ground, f = 1 front to the right. o.lid 0..1 trunk open, o.lights 0..1, o.bounce px
export function carSide(x0, gy, f = 1, o = {}) {
  const L = 68, U = (u) => (f > 0 ? x0 + u : x0 + L - u), b = Math.round(o.bounce || 0), gb = gy + b;
  // shadow
  withEm(() => { for (let i = -2; i < L + 2; i++) for (let j = 0; j < 2; j++) if (bay(i, j) < 0.7 - Math.abs(i - L / 2) / L) px(x0 + i, gy + j, R.INK, 0); });
  // body lower: sill to beltline, with a tapered rear deck and nose
  for (let u = 0; u < L; u++) {
    const top = u < 4 ? gb - 20 + (4 - u) * 0.5 : u > 62 ? gb - 18 + (u - 62) * 0.5 : u > 48 ? gb - 19 + (u - 48) / 14 : gb - 21;
    const bot = gb - 6 - (u < 3 || u > 64 ? 1 : 0);
    for (let y = Math.round(top); y <= bot; y++) { const d = y - top; let l = d < 1 ? 4 : d < 3 ? 3 : y > bot - 2 ? 1 : 2; px(U(u), y, R.CAR, l); }
    px(U(u), gb - 14, R.STEEL, u % 7 === 0 ? 3 : 4); // chrome side trim
  }
  // cabin: rear window base at u 18, roof u 24..42, windscreen to u 50
  const roofY = gb - 31;
  fillPoly([[U(18), gb - 21], [U(25), roofY], [U(42), roofY], [U(50), gb - 20]], R.CAR, 3, (x, y) => px(x, y, R.CAR, y <= roofY ? 4 : 3));
  withEm(() => fillPoly([[U(20), gb - 21], [U(26), roofY + 2], [U(41), roofY + 2], [U(48), gb - 21]], R.TVC, 2, (x, y) => {
    const s = (x + y * 0.6) % 14; px(x, y, R.TVC, (s > 3 && s < 5) || (s > 6 && s < 7) ? 4 : y < roofY + 5 ? 2 : 1); }));
  line(U(33), roofY + 2, U(33), gb - 21, R.CAR, 2); // pillar
  // fin, tail light, bumper, headlight, grille
  for (let u = 0; u < 7; u++) px(U(u), gb - 21 - (u < 3 ? 1 : 0), R.CAR, 4);
  withEm(() => { rect(f > 0 ? U(0) : U(2), gb - 19, 3, 3, R.RED, o.brake ? 4 : 3); });
  for (let u = -1; u < 4; u++) { px(U(u), gb - 8, R.STEEL, 4); px(U(u), gb - 7, R.STEEL, 3); }
  for (let u = L - 4; u <= L; u++) { px(U(u), gb - 9, R.STEEL, 4); px(U(u), gb - 8, R.STEEL, 3); }
  withEm(() => { const hl = o.lights || 0; ell(U(L - 2), gb - 14, 1.5, 1.5, R.CREAM, hl > 0.5 ? 4 : 3); if (hl > 0.5) for (let k = 1; k < 10; k++) for (let j = -k / 3; j <= k / 3; j++) if (bay(k, j + 8) < 0.5 * hl * (1 - k / 10)) px(U(L + k), gb - 14 + j, R.CREAM, 4); });
  // door line and handle
  line(U(30), gb - 20, U(30), gb - 8, R.CAR, 1); px(U(33), gb - 17, R.STEEL, 4); px(U(34), gb - 17, R.STEEL, 4);
  // wheels with whitewalls and turning hubcaps
  for (const wu of [14, 54]) {
    const cx = U(wu), cy = gy - 5;
    for (let j = -6; j <= 6; j++) for (let i = -6; i <= 6; i++) { const d = Math.hypot(i, j); if (d > 6) continue; px(cx + i, cy + j, d > 4.6 ? R.INK : d > 3.4 ? R.PAPER : R.STEEL, d > 4.6 ? 1 : d > 3.4 ? 3 : (i + j < 0 ? 4 : 3)); }
    const a = (o.spin || 0); px(cx + Math.round(Math.cos(a) * 2), cy + Math.round(Math.sin(a) * 2), R.STEEL, 1);
    for (let i = -7; i <= 7; i++) px(cx + i, cy - 7 + b, R.CAR, 1); // wheel arch shadow
  }
  // trunk: lid hinged at the rear window base (u 18), lies along the deck when shut
  const lid = clamp(o.lid || 0);
  if (lid > 0) {
    withEm(() => { rect(Math.min(U(2), U(17)), gb - 21, 15, 7, R.INK, 0); for (let i = 0; i < 15; i++) px(Math.min(U(2), U(17)) + i, gb - 15, R.WOOD, 1); });
    // stacked shoe boxes, the top row peeks over the deck
    const bx = Math.min(U(3), U(16));
    shoebox(bx, gb - 19, 7, 4, 3); shoebox(bx + 7, gb - 19, 7, 4, 2); shoebox(bx + 2, gb - 23, 7, 4, 3); shoebox(bx + 8, gb - 22, 5, 3, 3);
    const a = lid * 1.95, hx = U(18), hy = gb - 21, len = 18;
    const ex = hx - f * Math.cos(a) * len, ey = hy - Math.sin(a) * len;
    limb(hx, hy, ex, ey, R.CAR, 3, 4); line(hx + f, hy, ex + f, ey, R.CAR, 1);
    withEm(() => px(ex, ey, R.RED, 3));
  } else for (let u = 2; u < 18; u++) px(U(u), gb - 21, R.CAR, 4);
}

// rear view for the chase camera. cx centre, by bottom of the tyres. o.dx body sway, o.brake
export function carRear(cx, by, o = {}) {
  const dx = Math.round(o.dx || 0), b = Math.round(o.bounce || 0); cx = Math.round(cx);
  withEm(() => { for (let i = -30; i <= 30; i++) for (let j = 0; j < 3; j++) if (bay(i, j) < 0.8 - Math.abs(i) / 40) px(cx + i, by + j, R.INK, 0); });
  for (const s of [-1, 1]) rect(cx + s * 21 - 4, by - 9, 9, 9, R.INK, 1 + (s > 0 ? 0 : 1));
  const y0 = by - 9 + b;
  // bumper
  for (let i = -27; i <= 27; i++) { px(cx + dx + i, y0 - 1, R.STEEL, 4); px(cx + dx + i, y0, R.STEEL, 3); px(cx + dx + i, y0 + 1, R.STEEL, 2); }
  // body with tail fins
  for (let j = 0; j < 13; j++) for (let i = -26; i <= 26; i++) px(cx + dx + i, y0 - 2 - j, R.CAR, j === 12 ? 4 : j > 9 ? 3 : Math.abs(i) > 23 ? 1 : 2);
  for (const s of [-1, 1]) { for (let j = 0; j < 3; j++) px(cx + dx + s * 25, y0 - 15 - j, R.CAR, 3); withEm(() => { rect(cx + dx + s * 24 - 1, y0 - 13, 3, 8, R.RED, o.brake ? 4 : 3); px(cx + dx + s * 24, y0 - 12, R.RED, 4); }); }
  line(cx + dx - 22, y0 - 11, cx + dx + 22, y0 - 11, R.CAR, 1); // trunk lid seam
  box(cx + dx - 7, y0 - 8, 14, 6, R.CREAM, 3); // blank plate
  // rear window and roof, swaying a little more (body roll)
  const rd = Math.round((o.dx || 0) * 1.6);
  fillPoly([[cx + rd - 19, y0 - 15], [cx + rd + 19, y0 - 15], [cx + rd + 15, y0 - 25], [cx + rd - 15, y0 - 25]], R.CAR, 3, (x, y) => px(x, y, R.CAR, 3));
  withEm(() => fillPoly([[cx + rd - 16, y0 - 16], [cx + rd + 16, y0 - 16], [cx + rd + 13, y0 - 24], [cx + rd - 13, y0 - 24]], R.TVC, 1, (x, y) => { const s = (x - y * 0.8 + 400) % 17; px(x, y, R.TVC, s < 2 ? 3 : y < y0 - 21 ? 2 : 1); }));
  for (let i = -14; i <= 14; i++) px(cx + rd + i, y0 - 26, R.CAR, 4);
  return { y0 };
}

// trades van, side view, generic: white body, blue stripe, a painted wrench (no words)
export function van(x0, gy, f = 1, o = {}) {
  const L = 78, U = (u) => (f > 0 ? x0 + u : x0 + L - u);
  withEm(() => { for (let i = -2; i < L + 2; i++) if (bay(i, 0) < 0.75) px(x0 + i, gy, R.INK, 0); });
  for (let u = 0; u < L; u++) {
    const top = u < 56 ? gy - 40 : u < 66 ? gy - 40 + (u - 56) * 1.3 : gy - 27 + (u - 66) * 0.3;
    for (let y = Math.round(top); y <= gy - 6; y++) px(U(u), y, R.PAPER, y < top + 1.5 ? 4 : y > gy - 9 ? 2 : u < 2 ? 2 : 3);
  }
  for (let u = 1; u < L - 2; u++) { px(U(u), gy - 18, R.BLUE, 3); px(U(u), gy - 17, R.BLUE, 2); }
  withEm(() => fillPoly([[U(57), gy - 37], [U(64), gy - 28], [U(64), gy - 24], [U(57), gy - 24]], R.TVC, 2, (x, y) => px(x, y, R.TVC, (x + y) % 9 < 2 ? 4 : 2)));
  line(U(55), gy - 38, U(55), gy - 8, R.PAPER, 1); line(U(30), gy - 38, U(30), gy - 8, R.PAPER, 2);
  // painted wrench
  const wx = U(16), wy = gy - 30; for (let k = 0; k < 9; k++) { px(wx + f * k, wy + k * 0.6, R.STEEL, 2); px(wx + f * k, wy + 1 + k * 0.6, R.STEEL, 2); }
  ell(wx, wy, 2.5, 2.5, R.STEEL, 2); px(wx - f, wy - 1, R.PAPER, 3); px(wx - f * 2, wy - 1, R.PAPER, 3);
  // roof ladder
  for (let u = 6; u < 50; u++) px(U(u), gy - 43, R.STEEL, 3); for (let u = 8; u < 50; u += 5) { px(U(u), gy - 42, R.STEEL, 2); px(U(u), gy - 41, R.STEEL, 2); }
  withEm(() => { rect(f > 0 ? U(L - 2) : U(L), gy - 16, 2, 3, R.CREAM, (o.lights || 0) > 0.5 ? 4 : 3); rect(f > 0 ? U(0) : U(1), gy - 22, 2, 4, R.RED, 3); });
  if ((o.lights || 0) > 0.5) withEm(() => { for (let k = 1; k < 16; k++) for (let j = -k / 3; j <= k / 3; j++) if (bay(k, j + 8) < 0.45 * (1 - k / 16)) px(U(L + k), gy - 15 + j, R.CREAM, 4); });
  for (let u = -1; u < 3; u++) px(U(u), gy - 7, R.STEEL, 3); for (let u = L - 3; u <= L; u++) px(U(u), gy - 8, R.STEEL, 4);
  for (const wu of [16, 62]) { const cx = U(wu), cy = gy - 5; for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) { const d = Math.hypot(i, j); if (d > 5.4) continue; px(cx + i, cy + j, d > 3.4 ? R.INK : R.STEEL, d > 3.4 ? 1 : 3); } }
}

// ---------------------------------------------------------------- small runners for the far track and the cross country course (10 px)
export function miniRunner(x, gy, ph, col, f = 1, skin = R.SKA) {
  x = Math.round(x); gy = Math.round(gy);
  const a = Math.sin(ph * TAU), up = Math.abs(Math.cos(ph * TAU)) > 0.6 ? -1 : 0;
  const hy = gy - 9 + up;
  rect(x, hy, 2, 2, skin, 3); px(x + (f > 0 ? 1 : 0), hy, R.HAIRA, 1);
  rect(x, hy + 2, 2, 3, col, 3); px(x + (f > 0 ? 0 : 1), hy + 3, col, 2);
  px(x + f + Math.round(a), hy + 3, skin, 2); px(x - f * 1 - Math.round(a), hy + 3, skin, 2);
  const l1 = Math.round(a * 2), l2 = -l1;
  line(x, hy + 5, x + l1, gy, skin, 2); line(x + 1, hy + 5, x + 1 + l2, gy, skin, 3);
  px(x + l1 + f, gy, R.PAPER, 4); px(x + 1 + l2 + f, gy, R.PAPER, 4);
}

// ---------------------------------------------------------------- Pacific Northwest scenery
// a Douglas fir: narrow, ragged, dark. lvl base level, ramp col
export function fir(x, gy, h, lvl = 1, col = R.PINE) {
  x = Math.round(x); gy = Math.round(gy);
  rect(x, gy - 3, 1, 3, R.WOOD, 1);
  for (let j = 0; j < h; j++) {
    const v = j / h, hw = (0.6 + v * h * 0.2) * (0.8 + 0.35 * ((j * 7 + x) % 5 === 0 ? 1 : 0)) + (j % 3 === 0 ? 1 : 0);
    for (let i = -Math.round(hw); i <= Math.round(hw); i++) px(x + i, gy - 3 - h + j, col, clamp(lvl + (i < -hw * 0.3 && j % 3 !== 2 ? 1 : 0) - (i > hw * 0.5 ? 1 : 0), 0, 4));
  }
}
// diagonal rain streaks; splashes on the line gy
export function rain(t, n, seed, lv = 3, gy = 320, r = R.RAIN, len = 4) {
  withEm(() => { for (let i = 0; i < n; i++) {
    const a = hash(i * 13 + seed), b = hash(i * 29 + seed * 3), sp = 260 + hash(i * 7 + seed) * 120;
    const y = (b * 360 + t * sp) % 360 - 20, x = (a * 220 + y * 0.25 - 20) % 200 - 10;
    if (y > gy) { if (y < gy + 6) { const s = (y - gy) / 6; px(x - 1 - s * 2 + S.cx, gy + S.cy, r, lv); px(x + 1 + s * 2 + S.cx, gy + S.cy, r, lv); } continue; }
    for (let k = 0; k < len; k++) px(x - k * 0.25 + S.cx, y - k + S.cy, r, k === 0 ? lv + 1 > 4 ? 4 : lv + 1 : lv);
  } });
}

// ---------------------------------------------------------------- the blue ribbon rosette (an award ribbon, no mark); s scale 1 or 2
export function rosette(cx, cy, t, s = 1) {
  cx = Math.round(cx); cy = Math.round(cy);
  // tails
  for (const k of [-1, 1]) for (let j = 0; j < 14 * s; j++) for (let i = 0; i < 5 * s; i++) { const xx = cx + k * (2 * s + j * 0.25) + (k < 0 ? -i : i) - (k < 0 ? 0 : 0); const notch = j > 14 * s - 3 * s && Math.abs(i - 2.5 * s) < (j - (14 * s - 3 * s)); if (!notch) px(xx, cy + 6 * s + j, R.BLUE, i === 0 ? 3 : 2); }
  // pleated ring
  for (let j = -11 * s; j <= 11 * s; j++) for (let i = -11 * s; i <= 11 * s; i++) { const d = Math.hypot(i, j) / s; if (d > 11) continue; const a = Math.atan2(j, i), pleat = Math.cos(a * 14 + t * 0.6);
    let r = R.BLUE, l = d > 7 ? (pleat > 0.3 ? 4 : pleat > -0.4 ? 3 : 2) : d > 5.6 ? 1 : 3; if (d <= 5.6) { r = R.BLUE; l = (i + j < 0) ? 4 : 3; } px(cx + i, cy + j, r, l); }
  withEm(() => { ell(cx, cy, 3.5 * s, 3.5 * s, R.PAPER, 4); ell(cx, cy, 2.4 * s, 2.4 * s, R.BLUE, 3); px(cx - s, cy - s, R.PAPER, 4); });
}
