// sprites.js: characters, props and UI for "Fifty million, no thanks" as a pixel strategy game. The joint-built figure,
// sparkles, RPG window, banner, sky ramp and stars are copied from stories/shopify/video/sprites.js; everything after
// "new for this story" is drawn for this film. Every function draws into the current layer (S.cur) in world coordinates.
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
      feet = [[p.x + f * 4 * a, gy - Math.max(0, 2.2 * c)], [p.x - f * 4 * a, gy - Math.max(0, -2.2 * c)]];
      bob += Math.abs(a) > 0.7 ? 0 : -1;
    } else feet = [[p.x - 3, gy], [p.x + 3, gy]];
  }
  const hipX = p.x + (p.hipDx || 0), hipY = gy - 17 + cr * 6 + bob;
  const shX = hipX + (p.lean || 0), shY = hipY - 13;
  const hx = shX + (p.lean || 0) * 0.35 + f * 1 + (p.headDx || 0), hy = shY - 8 + (p.headDy || 0);
  const top = p.top ?? R.HOOD, pants = p.pants ?? R.INK, skin = p.skin ?? R.SKA;
  const swing = ph !== null && ph !== undefined ? Math.sin(ph * TAU) * 3 : 0;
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
    limb(hs[0], hs[1], knee[0], knee[1], pants, lv, 4); limb(knee[0], knee[1], ft[0], ft[1] - 2, pants, lv, 4);
    // shoe pointing the facing way
    const sx = Math.round(ft[0]) - 2 + f, sy = Math.round(ft[1]) - 2;
    rect(sx, sy, 5, 2, p.shoes ?? R.INK, 2); px(f > 0 ? sx + 4 : sx, sy, p.shoes ?? R.INK, 3);
  }
  // torso
  const tl = (x) => { const u = (x - shX) / 6; return u < -0.5 ? 3 : u > 0.45 ? 1 : 2; };
  fillPoly([[shX - 6, shY], [shX + 6, shY], [hipX + 5, hipY + 2], [hipX - 5, hipY + 2]], top, 2, (x, y) => px(x, y, top, y >= hipY ? 1 : y <= shY ? 3 : tl(x)));
  if (p.zip !== false) line(shX + f * 1, shY + 2, hipX + f * 1, hipY, top, 1);
  if (p.tie !== undefined) { // open collar and a tie (the executive)
    rect(shX - 2, shY, 5, 2, R.PAPER, 4); px(shX - 2, shY + 2, R.PAPER, 3); px(shX + 2, shY + 2, R.PAPER, 3);
    rect(shX, shY + 2, 1, 1, p.tie, 4); for (let j = 3; j < 11; j++) { px(shX, shY + j, p.tie, 3); if (j > 3 && j < 10) px(shX + (j % 2 ? 1 : -1) * 0, shY + j, p.tie, j < 6 ? 4 : 3); px(shX + 1, shY + j, p.tie, 2); }
  }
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
  if (p.glasses) for (const x of ex) { rect(x - 1, ey - 1, 4, 1, R.INK, 0); rect(x - 1, ey + 2, 4, 1, R.INK, 0); px(x - 1, ey, R.INK, 0); px(x - 1, ey + 1, R.INK, 0); px(x + 2, ey, R.INK, 0); px(x + 2, ey + 1, R.INK, 0); }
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

export function sparkle(x, y, ph, col = R.AMB) {
  // ph 0..1 life: grows to a 5 px star and shrinks
  const s = ph < 0.5 ? ph * 2 : (1 - ph) * 2; if (s <= 0) return; const n = Math.round(s * 3);
  withEm(() => { px(x, y, R.PAPER, 4); for (let k = 1; k <= n; k++) { const l = k === n ? 3 : 4; px(x - k, y, col, l); px(x + k, y, col, l); px(x, y - k, col, l); px(x, y + k, col, l); } if (n >= 2) { px(x - 1, y - 1, col, 3); px(x + 1, y + 1, col, 3); px(x + 1, y - 1, col, 3); px(x - 1, y + 1, col, 3); } });
}
export function sparkleRing(cx, cy, t, r, k = 1, n = 5, col = R.AMB) {
  for (let i = 0; i < n; i++) { const ph = (t * 1.6 + i / n) % 1, a = i * 2.4 + Math.floor(t * 1.6 + i / n) * 1.7; if (hash(i * 31 + Math.floor(t * 1.6 + i / n)) > k) continue; sparkle(cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.9, ph, col); }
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
export function banner(cx, y, w, h, col = R.RED) {
  // ribbon banner with folded tails
  const x = Math.round(cx - w / 2);
  withEm(() => {
    for (const s of [-1, 1]) { const ex = s < 0 ? x - 8 : x + w; for (let j = 0; j < h; j++) for (let i = 0; i < 9; i++) { const notch = s < 0 ? i < Math.abs(j - h / 2) * 0.9 : 8 - i < Math.abs(j - h / 2) * 0.9; if (!notch) px(ex + i, y + 3 + j, col, 1); } }
    rect(x - 1, y + 3 + h - 1, 2, 2, col, 0); rect(x + w - 1, y + 3 + h - 1, 2, 2, col, 0);
    box(x, y, w, h, col, 3); rect(x, y + 1, w, 1, col, 4); for (let i = 0; i < w; i += 2) px(x + i, y + h - 2, col, 2);
  });
}


export function skyGrad(y0, y1, r, l0, l1) { // dithered vertical ramp from level l0 at y0 to l1 at y1 (screen space)
  for (let y = y0; y < y1; y++) { const g = (y - y0) / (y1 - y0), v = lerp(l0, l1, g); for (let x = 0; x < 180; x++) { const fl = Math.floor(v), fr = v - fl; S.cur[y * 180 + x] = (r * 8 + clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4) + 1) | (S.em ? 1024 : 0); } }
}
export function stars(t, n, y1, seed = 3) { withEm(() => { for (let i = 0; i < n; i++) { const x = hash(i * 17 + seed) * 180, y = hash(i * 23 + seed) * y1, tw = hash(i * 5 + Math.floor(t * 4 + i)) ; if (tw < 0.15) continue; px(x + S.cx, y + S.cy, R.SNOW, tw > 0.85 ? 4 : 3); } }); }


// ================================================================ new for this story
// cast: generic figures, no likeness. The two founders, the executive, customers.
export const REED = { skin: R.SKA, hairR: R.HAIRA, top: R.MINT, pants: R.INK, hat: 'none' };
export const MARC = { skin: R.SKB, hairR: R.HAIRB, top: R.CREAM, pants: R.SEA, hat: 'none', glasses: true };
export const EXEC = { skin: R.SKA, hairR: R.STEEL, top: R.INK, pants: R.INK, hat: 'none', zip: false, tie: R.VIO };
export const CUST = [
  { skin: R.SKB, hairR: R.HAIRA, top: R.RUST, pants: R.INK, hat: 'none' },
  { skin: R.SKA, hairR: R.HAIRB, top: R.SEA, pants: R.WOOD, hat: 'bun' },
  { skin: R.SKB, hairR: R.HAIRA, top: R.ROSE, pants: R.INK, hat: 'none', long: true },
];

// one tape case seen on its spine: coloured box, a cream label band, a dark edge
const TAPE_COLS = [R.VIO, R.RUST, R.SEA, R.VIO, R.OCH, R.ROSE];
export function tapeCase(x, y, w, h, col, lv = 2, dark = 0) {
  const b = clamp(lv - dark, 0, 4);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    let l = b; if (j === 0) l = b + 1; if (i === w - 1 || j === h - 1) l = b - 1;
    px(x + i, y + j, col, clamp(l, 0, 4));
  }
  if (w > 4 && h > 4) { const ly = y + Math.floor(h / 2) - 1; for (let i = 2; i < w - 2; i++) px(x + i, ly, R.CREAM, clamp(3 - dark, 0, 4)); if (w > 7) px(x + 2, ly + 2, R.CREAM, clamp(2 - dark, 0, 4)); }
}

// ---------------------------------------------------------------- the boss: a giant video store made of stacked tape cases
// cx centre, gy ground. o: laugh 0..1 (bounce + open mouth), mouth 0..1, reach 0..1 (left arm reaches down-left),
// dark 0..1 (lights going out), slump 0..1 (sags and tilts), shake px, eyes ('angry' | 'smug' | 'dead'), hurt (flash)
export function tapeKing(cx, gy, t, o = {}) {
  const dark = o.dark || 0, slump = o.slump || 0, f12 = Math.floor(t * 12);
  const bounce = o.laugh ? Math.round(Math.abs(Math.sin(t * 15)) * 3 * o.laugh) : 0;
  const breathe = Math.round(Math.sin(t * 1.7) * 1.2);
  const X = Math.round(cx) + Math.round(o.shake || 0), sag = Math.round(slump * 10);
  const dl = Math.round(dark * 2);
  // legs: pillars of stacked cases
  for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const lx = X + s * 21 - 9, ly = gy - 7 - k * 7; tapeCase(lx, ly, 18, 7, TAPE_COLS[(k * 2 + (s > 0 ? 1 : 0)) % 6], 2, dl); }
  const torsoB = gy - 28 + bounce + sag, torsoT = torsoB - 56 + breathe;
  // torso rows of cases, broad at the shoulders
  for (let r = 0; r < 8; r++) {
    const y = torsoB - (r + 1) * 7 + Math.round((r / 8) * breathe), half = 42 + r * 1.5 - (r === 7 ? 6 : 0), tilt = Math.round(slump * r * 0.8);
    let x = X - half + tilt, k = 0;
    while (x < X + half + tilt - 2) { const w = 9 + Math.floor(hash(r * 31 + k * 7) * 6); const ww = Math.min(w, X + half + tilt - x); tapeCase(x, y, ww, 7, TAPE_COLS[Math.floor(hash(r * 13 + k * 5) * 6)], 2, dl + (o.hurt ? -2 : 0)); x += ww; k++; }
  }
  // the store window in its belly: lit shelves inside (the aisles go dark as it dies)
  const wx = X - 20 + Math.round(slump * 3), wy = torsoB - 34;
  box(wx - 2, wy - 2, 44, 28, R.WALL, 2);
  withEm(() => {
    for (let j = 0; j < 24; j++) for (let i = 0; i < 40; i++) {
      const shelf = j % 8 === 7, glow = clamp(3 - dark * 3.5 - j * 0.04 + (bay(i, j) < 0.2 ? 0.5 : 0), 0, 4);
      if (shelf) px(wx + i, wy + j, R.WOOD, clamp(Math.round(2 - dark * 2), 0, 4));
      else { const tape = (j % 8) >= 2 && i % 3 !== 2 && hash2(i + Math.floor(j / 8) * 50, 7) < (o.stock ?? 1); px(wx + i, wy + j, tape ? TAPE_COLS[Math.floor(hash2(Math.floor(i / 3), Math.floor(j / 8)) * 6)] : R.AMB, tape ? clamp(Math.round(glow) - 1, 0, 4) : clamp(Math.round(glow), 0, 4)); }
    }
  });
  // shoulders and arms: chains of cases ending in a big fist
  const sh = [[X - 46, torsoT + 6], [X + 46, torsoT + 6]];
  for (const s of [-1, 1]) {
    const [sx, sy] = sh[s < 0 ? 0 : 1];
    const sway = Math.sin(t * 2.1 + (s > 0 ? 1.4 : 0)) * 3;
    let hx = sx + s * 10, hy = sy + 44 + sway;
    if (s < 0 && o.reach) { hx = lerp(hx, sx - 20, o.reach); hy = lerp(hy, sy + 58, o.reach); }
    if (o.laugh) { hy -= 10 * o.laugh * (0.6 + 0.4 * Math.abs(Math.sin(t * 15 + s))); hx += s * 4 * o.laugh; }
    if (slump) { hy += slump * 12; hx += s * slump * 4; }
    for (let k = 0; k < 4; k++) { const u = k / 4, x = lerp(sx, hx, u), y = lerp(sy, hy, u) - Math.sin(u * Math.PI) * 4; tapeCase(Math.round(x) - 6, Math.round(y) - 4, 12, 8, TAPE_COLS[(k + (s > 0 ? 3 : 0)) % 6], 2, dl); }
    tapeCase(Math.round(hx) - 8, Math.round(hy) - 6, 16, 13, R.VIO, 3, dl); // fist
    for (let k = 0; k < 3; k++) px(Math.round(hx) - 6 + k * 5, Math.round(hy) - 6, R.VIO, clamp(4 - dl, 0, 4));
  }
  // head: a store front. Cornice with chasing marquee bulbs, striped awning brow, window eyes, shutter mouth
  const hx0 = X - 28 + Math.round(slump * 8), hy0 = torsoT - 38 + Math.round(breathe * 0.5) + Math.round(slump * 6);
  box(hx0, hy0, 56, 38, R.WALL, 3, { right: 2 });
  for (let j = 4; j < 36; j += 5) for (let i = 1; i < 55; i++) if ((i + (Math.floor(j / 5) % 2) * 4) % 8 === 0) px(hx0 + i, hy0 + j, R.WALL, 1);
  rect(hx0 - 3, hy0 - 4, 62, 5, R.VIO, 2); rect(hx0 - 3, hy0 - 4, 62, 1, R.VIO, 4);
  withEm(() => { for (let i = 0; i < 15; i++) { const on = dark < 0.9 && (i + Math.floor(t * 8)) % 3 !== 0 && !(dark > 0.4 && hash(i * 7 + f12) < dark); px(hx0 - 1 + i * 4, hy0 - 2, on ? R.AMB : R.STEEL, on ? 4 : 1); } });
  // crown: three gables with a bulb on each tip
  for (const [gx, gh] of [[hx0 + 8, 10], [hx0 + 28, 15], [hx0 + 48, 10]]) {
    for (let j = 0; j < gh; j++) for (let i = -Math.floor((gh - j) * 0.6); i <= Math.floor((gh - j) * 0.6); i++) px(gx + i, hy0 - 5 - j, R.VIO, i < 0 ? 3 : 2);
    withEm(() => { const on = dark < 0.7 && Math.floor(t * 3 + gx) % 2 === 0; rect(gx - 1, hy0 - 7 - gh, 3, 3, on ? R.AMB : R.STEEL, on ? 4 : 2); });
  }
  // awning brow
  const ay = hy0 + 3;
  for (let j = 0; j < 6; j++) for (let i = -2; i < 58; i++) { const st = Math.floor((i + 2) / 4) % 2; px(hx0 + i, ay + j, st ? R.CREAM : R.VIO, j === 0 ? 4 : j > 4 ? 1 : (st ? 3 : 2)); }
  for (let i = -2; i < 58; i += 4) px(hx0 + i + 1, ay + 6, R.VIO, 1);
  // eyes: two shop windows, glowing; angry slant drawn as the awning's shadow cutting the top
  const eyes = o.eyes || 'angry';
  withEm(() => {
    for (const [ex, d] of [[hx0 + 8, 1], [hx0 + 34, -1]]) {
      const blink = f12 % 43 === 0 && eyes !== 'dead';
      box(ex - 1, ay + 8, 16, 11, R.WALL, 1);
      for (let j = 0; j < 9; j++) for (let i = 0; i < 14; i++) {
        let cut = 0; if (eyes === 'angry') cut = d > 0 ? Math.floor(i / 3) : Math.floor((13 - i) / 3);
        if (eyes === 'smug') cut = 4; if (blink) cut = 8;
        const on = j >= cut && eyes !== 'dead';
        const lv = clamp(Math.round(3.6 - dark * 3.4 - j * 0.12 + (bay(i, j) < 0.2 ? 0.4 : 0)), 0, 4);
        px(ex + i, ay + 9 + j, on ? (o.hurt ? R.PAPER : R.AMB) : R.WALL, on ? lv : 0);
      }
      if (eyes !== 'dead' && !blink) { const pxp = ex + 6 + (o.look || 0); rect(pxp, ay + 13, 3, 3, R.INK, 0); }
      if (eyes === 'dead') { line(ex + 3, ay + 10, ex + 10, ay + 17, R.STEEL, 3); line(ex + 10, ay + 10, ex + 3, ay + 17, R.STEEL, 3); }
    }
  });
  // mouth: a roll-up shutter that opens into a dark store with tape teeth
  const m = clamp(Math.max(o.mouth || 0, o.laugh ? 0.55 + 0.45 * Math.abs(Math.sin(t * 15)) : 0)), mx = hx0 + 16, my = ay + 22, mh = 3 + Math.round(m * 8);
  box(mx - 1, my - 1, 26, mh + 2, R.WALL, 1);
  for (let j = 0; j < mh; j++) for (let i = 0; i < 24; i++) px(mx + i, my + j, j < mh - Math.round(m * 7) ? R.STEEL : R.INK, j < mh - Math.round(m * 7) ? (j % 2 ? 2 : 3) : 0);
  if (m > 0.2) for (let i = 1; i < 24; i += 4) { rect(mx + i, my + mh - 2, 2, 2, R.CREAM, 3); }
  // drop shadow under the feet
  return { X, hx0, hy0, torsoT, torsoB, belly: [wx + 20, wy + 12], fistL: [sh[0][0] - 10, sh[0][1] + 44] };
}

// a little store icon for the strategy map (5x5 with a violet roof); lit 0..1
export function mapStore(x, y, lit = 1, col = R.VIO) {
  x = Math.round(x); y = Math.round(y);
  px(x, y, col, 3); px(x + 1, y, col, 4); px(x + 2, y, col, 3); px(x - 1, y + 1, col, 2); rect(x, y + 1, 3, 1, col, 3); px(x + 3, y + 1, col, 2);
  rect(x, y + 2, 3, 2, R.WALL, 2); withEm(() => px(x + 1, y + 3, R.AMB, clamp(Math.round(1 + lit * 3), 0, 4)));
}
// a little challenger depot for the map (mint)
export function mapDepot(x, y) { x = Math.round(x); y = Math.round(y); rect(x - 1, y, 5, 1, R.MINT, 4); rect(x - 1, y + 1, 5, 3, R.MINT, 2); withEm(() => px(x + 1, y + 2, R.CREAM, 4)); }

// an envelope with a disc peeking out of it. x, y top-left; 11x7
export function envelope(x, y, o = {}) {
  x = Math.round(x); y = Math.round(y);
  if (o.disc !== false) { shEll(x + 6, y - 1, 3, 3, R.DISC, 3); withEm(() => { px(x + 5, y - 2, R.PAPER, 4); px(x + 6, y - 1, R.INK, 1); }); }
  rect(x, y, 11, 7, R.CREAM, 3); rect(x, y + 6, 11, 1, R.CREAM, 2); rect(x, y, 11, 1, R.CREAM, 4);
  for (let i = 0; i < 5; i++) { px(x + i, y + 1 + Math.floor(i * 0.6), R.CREAM, 2); px(x + 10 - i, y + 1 + Math.floor(i * 0.6), R.CREAM, 2); }
  rect(x, y + 4, 11, 1, R.MINT, 3);
}
// a house seen from the front: x left, gy ground, w, h; col wall ramp; lit 0..1 (a warm TV glow in the window)
export function house(x, gy, w, h, col, lit, t, o = {}) {
  x = Math.round(x);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, gy - h + j, col, i < 2 ? 3 : (j % 4 === 3 ? 1 : 2));
  for (let j = 0; j < 8; j++) for (let i = -2; i < w + 2; i++) if (Math.abs(i - w / 2) < w / 2 + 2 - j * 0.9) px(x + i, gy - h - 8 + j, o.roof ?? R.RUST, j === 7 ? 1 : (i < w / 2 ? 3 : 2));
  const wx = x + 3, wy = gy - h + 4, ww = Math.max(5, Math.round(w * 0.42));
  box(wx - 1, wy - 1, ww + 2, 8, R.WALL, 1);
  withEm(() => { for (let j = 0; j < 6; j++) for (let i = 0; i < ww; i++) { const flick = lit > 0 ? Math.sin(t * 9 + x) * 0.3 : 0; px(wx + i, wy + j, lit > 0.3 ? R.TVC : R.SKY, clamp(Math.round(0.6 + lit * 2.6 + flick - j * 0.1 + (bay(i, j) < 0.25 ? 0.5 : 0)), 0, 4)); } });
  box(x + w - 7, gy - 10, 5, 10, R.WOOD, 2);
  // mailbox at the kerb
  const mx = x + w + 3; rect(mx, gy - 7, 1, 7, R.STEEL, 2); box(mx - 2, gy - 10, 6, 4, o.box ?? R.SEA, 3);
  return { mail: [mx + 1, gy - 10] };
}
// a phone held in the hand: x, y top-left, 9x15; screen level sl, content fn(x, y) on the screen
export function phone(x, y, sl = 3, content) {
  x = Math.round(x); y = Math.round(y);
  box(x, y, 9, 15, R.INK, 2); withEm(() => { for (let j = 0; j < 11; j++) for (let i = 0; i < 7; i++) px(x + 1 + i, y + 2 + j, R.TVC, clamp(Math.round(sl - j * 0.08 + (bay(i, j) < 0.2 ? 0.4 : 0)), 0, 4)); if (content) content(x + 1, y + 2); });
}
export function checkMark(x, y, c = R.MINT) { const pts = [[0, 3], [1, 4], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1], [7, 0]]; withEm(() => { for (const [i, j] of pts) { px(x + i, y + j, c, 4); px(x + i, y + j + 1, c, 3); } }); }
// a coin, spinning
export function coin(x, y, t, l = 3) {
  const w = [5, 4, 2, 1, 2, 4][Math.floor(t * 12) % 6]; withEm(() => { for (let j = -2; j <= 2; j++) for (let i = 0; i < w; i++) { const xx = x - Math.floor(w / 2) + i; if (Math.abs(j) === 2 && (i === 0 || i === w - 1) && w > 2) continue; px(xx, y + j, R.YEL, i === 0 ? l + 1 : i === w - 1 ? l - 1 : l); } if (w > 2) px(x, y, R.YEL, l - 1); });
}
// the RTS selection bracket: four corners around a box, animated dash
export function selBox(x0, y0, x1, y1, t, col = R.MINT) {
  withEm(() => {
    const L = 4; x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1);
    for (const [cx, cy, sx, sy] of [[x0, y0, 1, 1], [x1, y0, -1, 1], [x0, y1, 1, -1], [x1, y1, -1, -1]]) for (let k = 0; k < L; k++) { px(cx + sx * k, cy, col, 4); px(cx, cy + sy * k, col, 4); }
    const ph = Math.floor(t * 10);
    for (let x = x0 + L + 1; x < x1 - L; x++) if ((x + ph) % 4 < 2) { px(x, y0, col, 3); px(x, y1, col, 3); }
    for (let y = y0 + L + 1; y < y1 - L; y++) if ((y + ph) % 4 < 2) { px(x0, y, col, 3); px(x1, y, col, 3); }
  });
}
// a health bar with segments; v 0..1, ghost = the recent value (drains behind it)
export function hpBar(x, y, w, v, ghost, t, col = R.VIO) {
  x = Math.round(x); y = Math.round(y);
  withEm(() => {
    rect(x - 1, y - 1, w + 2, 8, R.INK, 0); rect(x, y, w, 6, R.INK, 1);
    const gv = Math.round(w * clamp(ghost)), vv = Math.round(w * clamp(v));
    for (let i = 0; i < gv; i++) for (let j = 0; j < 6; j++) px(x + i, y + j, R.PAPER, j < 2 ? 4 : 3);
    const low = v < 0.25, c = low ? R.RED : col, blink = low && Math.floor(t * 8) % 2 === 0;
    for (let i = 0; i < vv; i++) for (let j = 0; j < 6; j++) px(x + i, y + j, c, j === 0 ? 4 : j < 3 ? (blink ? 4 : 3) : 2);
    for (let i = 6; i < w; i += 7) for (let j = 0; j < 6; j++) px(x + i, y + j, R.INK, 1);
  });
}
// a pointing-hand cursor (classic menu cursor)
export function handCursor(x, y) {
  const rows = ['0011000000', '0122100000', '0122111110', '1122222221', '1222222221', '1222222221', '0122222210', '0011111100'];
  withEm(() => rows.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (r[i] !== '0') px(x + i, y + j, r[i] === '1' ? R.INK : R.PAPER, r[i] === '1' ? 0 : 4); }));
}
// a handshake icon (the deal the giant could take): two hands, no words
export function shakeIcon(x, y, lv = 3) {
  withEm(() => {
    rect(x, y + 3, 4, 4, R.CREAM, lv); rect(x + 12, y + 3, 4, 4, R.MINT, lv);
    rect(x + 4, y + 2, 4, 4, R.SKA, lv); rect(x + 8, y + 3, 4, 4, R.SKB, lv);
    for (let i = 0; i < 4; i++) px(x + 5 + i, y + 2, R.SKA, Math.min(4, lv + 1)); px(x + 7, y + 6, R.SKB, lv - 1);
  });
}
export function moon(x, y, r = 6) { shEll(x, y, r, r, R.PAPER, 3, { lx: 0.6, ly: -0.5 }); withEm(() => { px(x - 2, y - 2, R.PAPER, 4); px(x + 1, y + 2, R.PAPER, 2); px(x - 1, y + 1, R.PAPER, 2); }); }
