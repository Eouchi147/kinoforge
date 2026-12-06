// sprites.js: shared characters, props and UI (copied from stories/shopify/video). Every function draws into the current layer (S.cur)
// in world coordinates; callers wrap characters in sprite(layer, fn) to get the outline pass.
import { R, S, px, rect, line, ell, shEll, box, fillPoly, limb, clamp, lerp, hash, bay, bay2, text, textW, withEm, shade } from './engine.js';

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

// the founder's look (generic: red beanie, teal jacket, dark hair) and other cast
export const HERO = { skin: R.SKA, hairR: R.HAIRA, top: R.HOOD, pants: R.INK, hat: 'beanie', hatR: R.RED, scarf: R.YEL };
export const PARTNER = { skin: R.SKB, hairR: R.HAIRB, top: R.SHIRT, pants: R.BLUE, hat: 'none' };
export const KEEPERS = [
  { skin: R.SKB, hairR: R.HAIRA, top: R.BLUE, pants: R.INK, hat: 'chef', apron: R.PAPER, zip: false },         // baker
  { skin: R.SKA, hairR: R.HAIRB, top: R.ROSE, pants: R.WOOD, hat: 'flower', apron: R.HOOD, long: true, zip: false }, // florist
  { skin: R.SKB, hairR: R.HAIRA, top: R.YEL, pants: R.BLUE, hat: 'cap', hatR: R.RED, apron: R.SHIRT, zip: false },   // grocer
  { skin: R.SKA, hairR: R.HAIRA, top: R.WALL, pants: R.INK, hat: 'bun', apron: R.WOOD, zip: false },              // tailor
];
export const BARBER = { skin: R.SKB, hairR: R.HAIRA, top: R.PAPER, pants: R.INK, hat: 'none', zip: false, apron: R.BLUE };

// ---------------------------------------------------------------- snowboard and the snowboarder
export function board(cx, cy, a, len = 22, col = R.RED) {
  const c = Math.cos(a), s = Math.sin(a), h = len / 2;
  for (let k = -h; k <= h; k += 0.5) {
    const tip = Math.abs(k) > h - 2 ? -1 : 0; const x = cx + c * k, y = cy + s * k + (Math.abs(k) > h - 2 ? -(Math.abs(k) - (h - 2)) * 0.8 : 0);
    px(x, y, col, 3); px(x, y + 1, col, 2); px(x, y + 2, R.INK, 1 + tip + 1);
  }
  for (let k = -h + 3; k <= h - 3; k += 4) px(cx + c * k, cy + s * k, R.PAPER, 4); // stripe ticks
}
// the hero riding: board centre (bx, by), board angle a, crouch, arms spread
export function rider(bx, by, a, o = {}) {
  const c = Math.cos(a), s = Math.sin(a), f = o.f || 1;
  board(bx, by, a, 24, o.boardR ?? R.RED);
  const fA = [bx - c * 5, by - s * 5 - 1], fB = [bx + c * 5, by + s * 5 - 1];
  const gy = (fA[1] + fB[1]) / 2;
  return person(Object.assign({}, HERO, {
    x: bx, gy, f, crouch: o.crouch ?? 0.7, lean: o.lean ?? 1, feet: [fA, fB], look: o.look || 'open', mouth: o.mouth || 'grin', brow: o.brow || 0,
    hands: o.hands || { b: [bx - f * 16, gy - 23 + (o.armWave || 0)], fr: [bx + f * 13, gy - 19 - (o.armWave || 0)] }, scarfT: o.t || 0,
  }));
}

// ---------------------------------------------------------------- items
export function toolItem(cx, cy, t, glow = 1) {
  // the founder's own tool: a gold-framed screen with a small storefront inside (awning, window, door). No logo.
  const x = Math.round(cx) - 9, y = Math.round(cy) - 8;
  withEm(() => {
    box(x, y, 18, 15, R.YEL, 3); rect(x + 2, y + 2, 14, 11, R.TVC, 1);
    for (let i = 0; i < 14; i++) px(x + 2 + i, y + 4, i % 4 < 2 ? R.RED : R.PAPER, i % 4 < 2 ? 3 : 4);
    for (let i = 0; i < 14; i++) if (i % 2 === 0) px(x + 2 + i, y + 5, i % 4 < 2 ? R.RED : R.PAPER, i % 4 < 2 ? 3 : 4);
    rect(x + 3, y + 3, 12, 1, R.WOOD, 3);
    rect(x + 4, y + 7, 4, 4, R.TVC, 4); px(x + 4, y + 7, R.PAPER, 4); rect(x + 10, y + 7, 3, 6, R.WOOD, 3); px(x + 12, y + 10, R.YEL, 4);
    rect(x + 2, y + 12, 14, 1, R.TVC, 2);
    rect(x + 7, y + 15, 4, 2, R.YEL, 2); rect(x + 5, y + 16, 8, 1, R.YEL, 1);
  });
  if (glow > 0) sparkleRing(cx, cy, t, 13, glow);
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
export function snowflakeIcon(x, y) { withEm(() => { for (let k = -3; k <= 3; k++) { px(x + k, y, R.SNOW, 4); px(x, y + k, R.SNOW, 4); } px(x - 2, y - 2, R.SNOW, 3); px(x + 2, y + 2, R.SNOW, 3); px(x + 2, y - 2, R.SNOW, 3); px(x - 2, y + 2, R.SNOW, 3); }); }
export function boardIcon(cx, cy, k = 1) { withEm(() => { for (let i = -5; i <= 5; i++) { const y = cy - Math.round(i * 0.5 * k); px(cx + i, y, R.RED, 3); px(cx + i, y + 1, R.RED, 2); } px(cx - 2, cy + 1, R.PAPER, 4); px(cx + 2, cy - 1, R.PAPER, 4); }); }

// ---------------------------------------------------------------- UI: RPG window, dialogue box with typing, banners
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
export function banner(cx, y, w, h, col = R.RED) {
  // ribbon banner with folded tails
  const x = Math.round(cx - w / 2);
  withEm(() => {
    for (const s of [-1, 1]) { const ex = s < 0 ? x - 8 : x + w; for (let j = 0; j < h; j++) for (let i = 0; i < 9; i++) { const notch = s < 0 ? i < Math.abs(j - h / 2) * 0.9 : 8 - i < Math.abs(j - h / 2) * 0.9; if (!notch) px(ex + i, y + 3 + j, col, 1); } }
    rect(x - 1, y + 3 + h - 1, 2, 2, col, 0); rect(x + w - 1, y + 3 + h - 1, 2, 2, col, 0);
    box(x, y, w, h, col, 3); rect(x, y + 1, w, 1, col, 4); for (let i = 0; i < w; i += 2) px(x + i, y + h - 2, col, 2);
  });
}

// ---------------------------------------------------------------- scenery
export function skyGrad(y0, y1, r, l0, l1) { // dithered vertical ramp from level l0 at y0 to l1 at y1 (screen space)
  for (let y = y0; y < y1; y++) { const g = (y - y0) / (y1 - y0), v = lerp(l0, l1, g); for (let x = 0; x < 180; x++) { const fl = Math.floor(v), fr = v - fl; S.cur[y * 180 + x] = (r * 8 + clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4) + 1) | (S.em ? 1024 : 0); } }
}
export function pine(x, gy, h, snowy = 1, lvl = 2) {
  const w = h * 0.42; rect(x - 1, gy - 4, 3, 4, R.WOOD, 1);
  for (let k = 0; k < 4; k++) {
    const ty = gy - 3 - k * h * 0.22, tw = w * (1 - k * 0.2), th = h * 0.36;
    for (let j = 0; j < th; j++) { const hw = tw * (j / th); for (let i = -hw; i <= hw; i++) { const edge = j < 2 || Math.abs(i) > hw - 1.2; const lit = i < -hw * 0.3; px(x + i, ty - th + j, R.PINE, clamp(lvl + (lit ? 1 : 0) - (i > hw * 0.4 ? 1 : 0), 0, 4)); if (snowy && j < th * 0.45 && edge && (j + Math.round(i)) % 3 !== 0) px(x + i, ty - th + j, R.SNOW, j < 2 ? 4 : 3); } }
    if (snowy) for (let i = -tw; i <= tw; i += 1) if (hash(Math.round(i) * 7 + k * 13 + x) > 0.45) px(x + i, ty - 1, R.SNOW, 3);
  }
}
export function snowfall(t, n, sp, size, seed, wind = 8, lv = 4, area = [0, 0, 180, 320]) {
  withEm(() => { for (let i = 0; i < n; i++) {
    const a = hash(i * 13 + seed), b = hash(i * 29 + seed * 3), c = hash(i * 7 + seed * 5);
    const y = area[1] + ((b * area[3] + t * sp * (0.7 + c * 0.6)) % area[3]);
    const x = area[0] + ((((a * area[2] + t * wind + Math.sin(t * 1.3 + i) * 3) % area[2]) + area[2]) % area[2]);
    px(x + S.cx, y + S.cy, R.SNOW, lv); if (size > 1) { px(x + 1 + S.cx, y + S.cy, R.SNOW, lv - 1); px(x + S.cx, y + 1 + S.cy, R.SNOW, lv - 1); }
  } });
}
export function stars(t, n, y1, seed = 3) { withEm(() => { for (let i = 0; i < n; i++) { const x = hash(i * 17 + seed) * 180, y = hash(i * 23 + seed) * y1, tw = hash(i * 5 + Math.floor(t * 4 + i)) ; if (tw < 0.15) continue; px(x + S.cx, y + S.cy, R.SNOW, tw > 0.85 ? 4 : 3); } }); }

// storefront: x left, gy ground, w width, kind; lit 0..1 (sign and windows)
export function shopFront(x, gy, w, kind, lit, t, o = {}) {
  const h = o.h || 64, wallR = o.wall ?? R.WOOD, top = gy - h;
  // wall with brick courses
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const brick = (j % 5 === 4) || ((i + (Math.floor(j / 5) % 2) * 4) % 8 === 7); px(x + i, top + j, wallR, brick ? 1 : (i < 2 ? 3 : 2)); }
  rect(x - 1, top - 3, w + 2, 3, R.STEEL, 3); rect(x - 1, top - 1, w + 2, 1, R.STEEL, 1);
  for (let i = 0; i < w + 2; i++) if (hash(i + x * 3) > 0.3) px(x - 1 + i, top - 4, R.SNOW, 4);
  // awning
  const ay = top + 22, aw = o.awn ?? R.RED;
  for (let j = 0; j < 6; j++) for (let i = -2; i < w + 2; i++) px(x + i, ay + j, Math.floor((i + 2) / 4) % 2 ? R.PAPER : aw, j < 1 ? 4 : j > 4 ? 2 : 3);
  for (let i = -2; i < w + 2; i += 4) { px(x + i + 1, ay + 6, aw, 2); px(x + i + 2, ay + 6, aw, 2); }
  for (let i = -2; i < w + 2; i++) if (hash(i * 3 + x) > 0.25) px(x + i, ay - 1, R.SNOW, 4);
  // sign board above the awning
  const sy = top + 5, sw = w - 8;
  box(x + 4, sy, sw, 13, R.INK, 2);
  if (o.sign) o.sign(x + 4, sy, sw, lit);
  // window and door
  const wy = ay + 9, ww = Math.round(w * 0.55);
  box(x + 3, wy, ww, h - 22 - 9 - 6, R.WOOD, 1);
  const glass = (i, j) => px(x + 5 + i, wy + 2 + j, R.AMB, clamp(Math.round(1 + lit * 2.5 - j * 0.08 + (bay(i, j) < 0.3 ? 0.4 : 0)), 0, 4));
  withEm(() => { for (let j = 0; j < h - 22 - 9 - 10; j++) for (let i = 0; i < ww - 4; i++) glass(i, j); });
  if (o.display) o.display(x + 5, wy + 2, ww - 4, h - 22 - 9 - 10, lit);
  const dx = x + ww + 6, dw = w - ww - 9;
  box(dx, wy - 2, dw, gy - wy + 2, R.WOOD, 2); withEm(() => rect(dx + 2, wy + 1, dw - 4, 8, R.AMB, clamp(Math.round(1 + lit * 2), 0, 4))); px(dx + 2, wy + 18, R.YEL, 4);
  // snow drift at the base
  for (let i = -3; i < w + 3; i++) { const hh = 1 + Math.round(hash(i * 5 + x) * 2); for (let j = 0; j < hh; j++) px(x + i, gy - 1 - j, R.SNOW, j === hh - 1 ? 4 : 3); }
}

// the boss: clunky store software as a hulking grey machine. cx centre, gy ground, hp 0..1, rage 0..1 (shake, sparks)
export function bossMachine(cx, gy, t, o = {}) {
  const f12 = Math.floor(t * 12), rat = o.rattle ? (f12 % 2 ? 1 : -1) * o.rattle : 0;
  const x = Math.round(cx) - 30, by = gy - 62;
  // legs
  for (const lx of [x + 8, x + 40]) { box(lx, gy - 16, 12, 14, R.STEEL, 2); box(lx - 3, gy - 4, 18, 4, R.STEEL, 1); for (let i = 0; i < 3; i++) px(lx + 2 + i * 4, gy - 12, R.STEEL, 4); }
  // body
  box(x, by + rat, 60, 46, R.STEEL, 2, { right: 3, bottom: 2 });
  for (let i = 4; i < 60; i += 13) line(x + i, by + 3 + rat, x + i, by + 43 + rat, R.STEEL, 1);
  for (let i = 3; i < 58; i += 6) { px(x + i, by + 2 + rat, R.STEEL, 4); px(x + i, by + 43 + rat, R.STEEL, 3); }
  for (let k = 0; k < 7; k++) { const rx = x + 5 + Math.floor(hash(k * 9) * 50), ry = by + 8 + Math.floor(hash(k * 11) * 32) + rat; px(rx, ry, R.WOOD, 2); px(rx + 1, ry, R.WOOD, 1); px(rx, ry + 1, R.WOOD, 1); }
  // gauges with wobbling needles
  for (const [gx, gyy] of [[x + 10, by + 12], [x + 50, by + 12]]) { shEll(gx, gyy + rat, 4, 4, R.PAPER, 3); const a = Math.sin(t * 7 + gx) * 1.2 + (o.rage || 0) * 1.5; line(gx, gyy + rat, gx + Math.round(Math.sin(a) * 3), gyy + rat - Math.round(Math.cos(a) * 3), R.RED, 1); }
  // coin slot mouth
  box(x + 18, by + 28 + rat, 24, 8, R.INK, 1); withEm(() => { rect(x + 20, by + 31 + rat, 20, 2, R.INK, 0); for (let i = 0; i < 20; i++) px(x + 20 + i, by + 30 + rat, R.YEL, (o.slotGlow || 0) > 0.5 ? 4 : 1 + Math.round((o.slotGlow || 0) * 2)); });
  // warning plate (icon, no text)
  withEm(() => { for (let j = 0; j < 7; j++) for (let i = -j; i <= j; i++) px(x + 30 + i, by + 14 + j + rat, R.YEL, 3); rect(x + 30, by + 16 + rat, 1, 3, R.INK, 0); px(x + 30, by + 20 + rat, R.INK, 0); });
  // arms: pistons and claws
  const sw = Math.sin(t * 3.1) * 3 + (o.armUp || 0) * -14;
  for (const s of [-1, 1]) {
    const ax = s < 0 ? x - 2 : x + 62, ay0 = by + 10 + rat;
    box(ax - (s < 0 ? 8 : 0), ay0 - 2, 8, 8, R.STEEL, 3);
    const hx = ax + s * 10, hy = ay0 + 24 + sw * (s < 0 ? 1 : -0.6);
    limb(ax + s * 3, ay0 + 3, hx, hy, R.STEEL, 2, 5);
    box(hx - 5, hy, 10, 6, R.STEEL, 2); rect(hx - 5, hy + 6, 3, 5, R.STEEL, 1); rect(hx + 2, hy + 6, 3, 5, R.STEEL, 1);
  }
  // head: an old CRT monitor with an angry glitching face
  const hx0 = x + 10, hy0 = by - 30 + rat + Math.round(Math.sin(t * 2.3) * 1);
  box(hx0, hy0, 40, 30, R.STEEL, 3, { right: 3 }); rect(hx0 + 6, hy0 + 30, 28, 2, R.STEEL, 1);
  withEm(() => {
    rect(hx0 + 4, hy0 + 4, 30, 21, R.TVC, 0);
    for (let j = 0; j < 21; j += 2) for (let i = 0; i < 30; i++) if (bay(i, j + f12) < 0.12) px(hx0 + 4 + i, hy0 + 4 + j, R.TVC, 1);
    const blink = f12 % 37 === 0; const ey = hy0 + 10;
    for (const [ex, dir] of [[hx0 + 9, 1], [hx0 + 23, -1]]) { if (blink) { rect(ex, ey + 2, 7, 1, R.RED, 3); continue; } for (let i = 0; i < 7; i++) { const d = dir > 0 ? Math.floor(i / 2.5) : Math.floor((6 - i) / 2.5); rect(ex + i, ey + d, 1, 4 - d, R.RED, i === 3 ? 4 : 3); } }
    for (let i = 0; i < 16; i++) px(hx0 + 11 + i, hy0 + 19 + ((i + f12) % 4 < 2 ? 0 : 1), R.RED, 3);
    if (o.glitch && f12 % 5 < 2) { const gy2 = hy0 + 4 + Math.floor(hash(f12) * 18); for (let i = 0; i < 30; i++) px(hx0 + 4 + ((i + f12 * 3) % 30), gy2, R.TVC, 4); }
  });
  // smoke stack with a red beacon
  box(hx0 + 30, hy0 - 10, 6, 10, R.STEEL, 1);
  withEm(() => { const on = f12 % 8 < 4; rect(hx0 + 4, hy0 - 4, 5, 4, R.RED, on ? 4 : 1); if (on) { px(hx0 + 3, hy0 - 3, R.RED, 3); px(hx0 + 9, hy0 - 3, R.RED, 3); } });
  for (let k = 0; k < 4; k++) { const a = (t * 0.9 + k * 0.25) % 1; shEll(hx0 + 33 + a * 8 + Math.sin(a * 6 + k) * 2, hy0 - 12 - a * 26, 1.5 + a * 4, 1.2 + a * 3.5, R.STEEL, a < 0.5 ? 3 : 2); }
  // error sparks
  if (o.rage) withEm(() => { for (let k = 0; k < 4; k++) { const ph = (t * 3 + k * 0.37) % 1; if (ph > 0.35 * o.rage + 0.1) continue; const sx = x + Math.floor(hash(k * 5 + Math.floor(t * 3 + k * 0.37) * 17) * 70) - 5, sy = by - 20 + Math.floor(hash(k * 7 + Math.floor(t * 3 + k * 0.37) * 13) * 60); let cx2 = sx, cy2 = sy; for (let s = 0; s < 5; s++) { const nx = cx2 + (s % 2 ? 2 : -1), ny = cy2 + 2; line(cx2, cy2, nx, ny, s % 2 ? R.YEL : R.PAPER, 4); cx2 = nx; cy2 = ny; } } });
  return { x, by, hx0, hy0, slot: [x + 30, by + 31 + rat] };
}

// the phone NPC: a friendly smartphone that answers
export function phoneNPC(cx, gy, t, o = {}) {
  const x = Math.round(cx) - 14, y = gy - 58 + Math.round(o.hop || 0);
  // legs and arms
  rect(x + 7, y + 48, 3, 8 - Math.round(o.hop || 0) * 0, R.INK, 2); rect(x + 18, y + 48, 3, 8, R.INK, 2); rect(x + 5, y + 55, 6, 2, R.INK, 3); rect(x + 17, y + 55, 6, 2, R.INK, 3);
  const wave = o.wave || 0;
  limb(x, y + 22, x - 6, y + 30 - wave * 12, R.INK, 2, 3); limb(x + 28, y + 22, x + 34, y + 30, R.INK, 2, 3);
  box(x, y, 28, 50, R.INK, 2, { right: 2 }); rect(x + 10, y + 2, 8, 1, R.INK, 0);
  withEm(() => {
    const sl = o.screen ?? 1; for (let j = 0; j < 40; j++) for (let i = 0; i < 22; i++) px(x + 3 + i, y + 5 + j, R.TVC, clamp(Math.round(sl * 2 + 1 - j * 0.03 + (bay(i, j) < 0.25 ? 0.5 : 0)), 0, 4));
    // face
    const ey = y + 16, blink = Math.floor(t * 12) % 41 === 0;
    for (const ex of [x + 9, x + 17]) { if (blink || o.happy) { px(ex, ey + 1, R.INK, 1); px(ex + 1, ey, R.INK, 1); px(ex + 2, ey + 1, R.INK, 1); } else rect(ex, ey - 1, 2, 3, R.INK, 1); }
    if (o.talk) { rect(x + 11, y + 23, 6, 3, R.INK, 1); rect(x + 12, y + 24, 4, 1, R.RED, 3); } else { rect(x + 11, y + 24, 6, 1, R.INK, 1); px(x + 10, y + 23, R.INK, 1); px(x + 17, y + 23, R.INK, 1); }
    px(x + 7, y + 21, R.ROSE, 4); px(x + 20, y + 21, R.ROSE, 4);
    // calendar grid at the bottom of the screen; one cell fills when booked
    for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) { const cxp = x + 5 + c * 4, cyp = y + 30 + r * 4; const on = o.booked && r === 1 && c === 2; rect(cxp, cyp, 3, 3, on ? R.YEL : R.TVC, on ? 4 : 2); }
  });
  if (o.ring) { const f12 = Math.floor(t * 12) % 2; withEm(() => { for (const s of [-1, 1]) for (let k = 0; k < 2; k++) { const lx = s < 0 ? x - 4 - k * 3 : x + 31 + k * 3; line(lx, y + 6 + f12, lx + s, y + 12 + f12, R.PAPER, 4 - k); } }); }
  return { x, y };
}
