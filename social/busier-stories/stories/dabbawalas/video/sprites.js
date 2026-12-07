// sprites.js: characters, props and UI for "The lunch relay" as a pixel relay and sorting game. The joint-built figure,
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
  } else if (hat === 'topi') { // a plain white cap, pointed front and back
    for (let j = -11; j <= -5; j++) for (let i = -8; i <= 8; i++) { const w = j <= -10 ? 5 : j === -9 ? 7 : 8; if (Math.abs(i) > w) continue; px(hx + i, hy + j, R.PAPER, j === -5 ? 2 : (i * f < -4 ? 3 : 4)); }
    px(hx + f * 9, hy - 6, R.PAPER, 3); px(hx - f * 9, hy - 6, R.PAPER, 2);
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
// a tiffin (the stacked steel lunch box), side view: cx centre, by bottom, w width, n tiers, th tier height.
// o.tag: ramp of the painted mark on the top tier, o.dark: level offset, o.r: ramp
export function tiffin(cx, by, w, n = 3, th = 5, o = {}) {
  cx = Math.round(cx); by = Math.round(by); const x0 = cx - (w >> 1), hh = n * th, r = o.r ?? R.TIN, dk = o.dark || 0, lv = (l) => clamp(l - dk, 0, 4);
  for (let k = 0; k < n; k++) { const y = by - (k + 1) * th;
    for (let j = 0; j < th; j++) for (let i = 0; i < w; i++) {
      const u = w > 1 ? i / (w - 1) : 0.4; let l = u < 0.1 ? 2 : u < 0.28 ? 4 : u < 0.6 ? 3 : u < 0.86 ? 2 : 1;
      if (j === th - 1 && th > 2) l -= 1; if (j === 0 && th > 3) l += 1;
      if (w > 20) { if (j >= th - 2) l -= 1; if (j === 1) l = Math.max(l, 3); if (j === th - 1) l = 0; }
      if (w > 6 && (i === 0 || i === w - 1) && (j === 0 || j === th - 1)) continue;
      px(x0 + i, y + j, r, lv(l)); } }
  const lh = Math.max(1, th >> 1), ly = by - hh - lh; rect(x0 + (w > 6 ? 1 : 0), ly, w - (w > 6 ? 2 : 0), lh, r, lv(4)); if (lh > 2) rect(x0 + 1, ly + lh - 1, w - 2, 1, r, lv(2));
  if (w > 20) { rect(x0 + 3, ly - 2, w - 6, 2, r, lv(3)); rect(x0 + 5, ly - 2, Math.round(w * 0.3), 1, r, lv(4)); for (let k = 1; k <= n; k++) { rect(x0 - 1, by - k * th, 1, 3, r, lv(3)); rect(x0 + w, by - k * th, 1, 3, r, lv(1)); } rect(cx - 3, ly - 5, 7, 3, r, lv(2)); rect(cx - 2, ly - 5, 2, 1, r, lv(4)); }
  let top = ly;
  if (w >= 7) { const hy = ly - Math.max(2, Math.round(w * 0.3)), hw = Math.max(1, (w >> 1) - 2);
    for (const s of [-1, 1]) { const xx = s < 0 ? x0 - 1 : x0 + w; for (let y = ly + 1; y < by - 1; y++) px(xx, y, r, lv(s < 0 ? 3 : 1)); line(xx, ly, cx + s * hw, hy, r, lv(2)); if (w > 20) line(xx + s, ly, cx + s * hw + s, hy, r, lv(s < 0 ? 4 : 1)); }
    rect(cx - hw, hy, hw * 2 + 1, w > 20 ? 2 : 1, r, lv(3)); top = hy;
  } else { px(cx, ly - 1, r, lv(2)); px(cx, ly - 2, r, lv(3)); top = ly - 2; }
  if (o.tag !== undefined) withEm(() => { const tw = Math.max(2, w >> 2), tth = Math.max(1, th >> 1); rect(cx - (tw >> 1), by - hh + Math.max(0, (th - tth) >> 1), tw, tth, o.tag, 3); });
  return { top, lid: ly };
}
// the lid from above, for the code
export function lidTop(cx, cy, r) {
  shEll(cx, cy, r, r, R.TIN, 3, { hi: 0.5, lo: -0.25 });
  for (let a = 0; a < 360; a++) { const an = (a / 360) * TAU, c = Math.cos(an), s = Math.sin(an); px(cx + c * r, cy + s * r, R.TIN, s > 0.2 ? 1 : 2); px(cx + c * (r - 1), cy + s * (r - 1), R.TIN, s > 0.2 ? 1 : 2); px(cx + c * (r - 5), cy + s * (r - 5), R.TIN, Math.sin(an + 0.7) > 0 ? 2 : 4); }
}
export function wheel(cx, cy, r, a) {
  for (let k = 0; k < 4; k++) { const an = a + (k * TAU) / 8; line(cx - Math.cos(an) * (r - 1), cy - Math.sin(an) * (r - 1), cx + Math.cos(an) * (r - 1), cy + Math.sin(an) * (r - 1), R.STEEL, 2); }
  for (let k = 0; k < 72; k++) { const an = (k / 72) * TAU; px(cx + Math.cos(an) * r, cy + Math.sin(an) * r, R.INK, 1); }
  px(cx, cy, R.STEEL, 4);
}
// a bicycle facing right, x = between the wheels; returns the points a rider needs
export function bicycle(x, gy, a) {
  x = Math.round(x); const r = 7, wb = 12, ay = gy - r; wheel(x - wb, ay, r, a); wheel(x + wb, ay, r, a);
  const bb = [x - 1, ay], seat = [x - 5, ay - 11], head = [x + 8, ay - 12];
  line(x - wb, ay, bb[0], bb[1], R.BRICK, 2); line(x - wb, ay, seat[0], seat[1] + 2, R.BRICK, 2); line(bb[0], bb[1], seat[0], seat[1], R.BRICK, 3);
  line(seat[0], seat[1] + 2, head[0], head[1] + 2, R.BRICK, 3); line(bb[0], bb[1], head[0], head[1] + 3, R.BRICK, 2); line(head[0], head[1] - 2, x + wb, ay, R.STEEL, 3);
  rect(seat[0] - 3, seat[1] - 1, 6, 2, R.INK, 2); rect(head[0] - 1, head[1] - 4, 5, 1, R.INK, 2); rect(x - wb - 7, ay - 9, 10, 1, R.STEEL, 2); px(x - wb - 7, ay - 10, R.STEEL, 2);
  const ped = [[bb[0] + Math.cos(a) * 3, bb[1] + Math.sin(a) * 3 + 2], [bb[0] - Math.cos(a) * 3, bb[1] - Math.sin(a) * 3 + 2]];
  return { seat, ped, bar: [head[0] + 2, head[1] - 4], rack: [x - wb - 2, ay - 9], hang: [head[0] + 3, head[1] - 3] };
}
// a suburban train coach, side view: teal body, cream roof, marigold skirt; o.doorX: a luggage door (o.door 0..1 open)
export function coach(x, gy, w, o = {}) {
  x = Math.round(x); const h = o.h ?? 36, y = gy - h - 4, wy = Math.round(h * 0.2), wh = Math.round(h * 0.32), sk = Math.round(h * 0.24);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { let r = R.TEAL, l = 2; if (j < 3) { r = R.CREAM; l = j === 0 ? 4 : 3; } else if (j > h - sk) { r = R.MARI; l = j === h - sk + 1 ? 3 : j > h - 3 ? 1 : 2; } else if (j < 6) l = 3; if (i === 0 || i === w - 1) l = Math.max(0, l - 1); px(x + i, y + j, r, l); }
  for (let i = 6; i + 9 < w; i += 13) { if (o.doorX !== undefined && Math.abs(i + 4 - o.doorX) < 16) continue; box(x + i, y + wy, 9, wh, R.INK, 1); for (let j = 1; j < wh - 1; j++) for (let b = 1; b < 8; b++) px(x + i + b, y + wy + j, b % 2 ? R.SKY : R.INK, b % 2 ? (j < wh / 3 ? 3 : 2) : 1); }
  if (o.doorX !== undefined) { const dx = x + o.doorX - 10, op = o.door || 0, half = Math.round(10 * (1 - op)), dh = h - 7; rect(dx, y + 5, 20, dh, R.INK, 0); rect(dx, y + 5, half, dh, R.TEAL, 3); rect(dx + 20 - half, y + 5, half, dh, R.TEAL, 3); if (half > 1) { rect(dx + half - 1, y + 5, 1, dh, R.TEAL, 1); rect(dx + 20 - half, y + 5, 1, dh, R.TEAL, 4); } rect(dx - 1, y + 4, 22, 1, R.CREAM, 3); }
  rect(x + 2, gy - 4, w - 4, 2, R.INK, 1); const st = Math.max(20, Math.round((w - 16) / 3)); for (let i = 9; i < w - 6; i += st) { shEll(x + i, gy - 2, 3, 3, R.STEEL, 2); px(x + i, gy - 2, R.INK, 1); }
  return { y, h };
}
// a long wooden tray of tiffins seen from the side, y = bottom of the tray; o.tags: ramps of the marks; o.n: how many are in it
export function crate(cx, y, w, o = {}) {
  cx = Math.round(cx); y = Math.round(y); const x0 = cx - (w >> 1), n = Math.floor((w - 2) / 5), off = (w - n * 5) >> 1, cnt = o.n ?? n;
  for (let k = 0; k < Math.min(n, cnt); k++) tiffin(x0 + off + 2 + k * 5, y - 3, 4, 2, 3, { tag: o.tags ? o.tags[(k + (o.seed || 0)) % o.tags.length] : undefined, dark: o.dark });
  box(x0, y - 3, w, 4, R.WOOD, 3); for (let i = 3; i < w; i += 6) px(x0 + i, y - 2, R.WOOD, 2);
}
// an apartment block with windows and a doorway; o.lit 0..1 share of lit windows, o.doorLit, o.doorW, o.doorH
export function flats(x, gy, w, h, col, o = {}) {
  x = Math.round(x); const dw = o.doorW ?? 12, dh = o.doorH ?? 16, dx = x + (o.doorX ?? (w >> 1) - (dw >> 1));
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, gy - h + j, col, i < 2 ? 3 : i >= w - 2 ? 1 : (j % 9 === 8 ? 1 : 2));
  rect(x - 1, gy - h - 2, w + 2, 2, col, 4); rect(x - 1, gy - h, w + 2, 1, col, 1);
  for (let fy = gy - h + 6; fy + 12 < gy; fy += 16) for (let fx = x + 6; fx + 10 <= x + w - 4; fx += 16) {
    if (fy + 12 > gy - dh - 4 && fx + 11 > dx - 3 && fx < dx + dw + 3) continue;
    const lit = (o.lit || 0) > hash2(fx - x, fy - gy); box(fx, fy, 10, 10, R.INK, 1);
    if (lit) withEm(() => { rect(fx + 1, fy + 1, 8, 8, R.AMB, 3); rect(fx + 1, fy + 1, 8, 2, R.AMB, 4); }); else for (let j = 1; j < 9; j++) for (let i = 1; i < 9; i++) px(fx + i, fy + j, R.SKY, i + j < 7 ? 3 : 2);
    rect(fx + 5, fy + 1, 1, 8, R.INK, 1); rect(fx - 1, fy + 10, 12, 2, col, 1); }
  box(dx - 2, gy - dh - 2, dw + 4, dh + 2, col, 1); rect(dx - 3, gy - dh - 3, dw + 6, 1, col, 4);
  if (o.doorLit) withEm(() => { rect(dx, gy - dh, dw, dh, R.AMB, 2); rect(dx + 2, gy - dh + 2, dw - 4, dh - 2, R.AMB, 3); });
  else { rect(dx, gy - dh, dw, dh, R.WOOD, 1); rect(dx + 1, gy - dh + 1, (dw >> 1) - 1, dh - 1, R.WOOD, 2); rect(dx + (dw >> 1) + 1, gy - dh + 1, (dw >> 1) - 2, dh - 1, R.WOOD, 2); px(dx + dw - 3, gy - (dh >> 1), R.YEL, 3); }
  rect(dx - 3, gy - 1, dw + 6, 1, R.STEEL, 3);
  return { door: [dx + (dw >> 1), gy], dx, dw, dh };
}
export function palm(x, gy, h, t = 0, k = 1) {
  x = Math.round(x); for (let j = 0; j < h; j++) { const xx = x + Math.round(Math.sin((j / h) * 1.6) * 3); px(xx, gy - j, R.WOOD, j % 3 ? 2 : 1); px(xx + 1, gy - j, R.WOOD, 3); }
  const tx = x + Math.round(Math.sin(1.6) * 3), ty = gy - h;
  for (let f = 0; f < 7; f++) { const a = -Math.PI + (f / 6) * Math.PI + Math.sin(t * 1.3 + f) * 0.07, L = 12 * k; for (let s = 0; s < L; s++) { const u = s / L, xx = tx + Math.cos(a) * s, yy = ty + Math.sin(a) * s * 0.6 + u * u * 8; px(xx, yy, R.PALM, f % 2 ? 2 : 3); px(xx, yy + 1, R.PALM, 1); } }
}
// a row of flat building shapes in screen space (cam scrolls it)
export function skyline(gy, cam, seed, col, lv, hmin = 12, hmax = 44, step = 15, win = 0) {
  const i0 = Math.floor(cam / step) - 1;
  for (let i = i0; i < i0 + 180 / step + 3; i++) { const h = Math.round(hmin + hash(i * 13 + seed) * (hmax - hmin)), w = step - 1 - Math.round(hash(i * 7 + seed) * 4), x = Math.round(i * step - cam);
    rect(x, gy - h, w, h, col, lv); if (hash(i * 3 + seed) < 0.3) rect(x + 2, gy - h - 3, 3, 3, col, lv);
    if (win) for (let yy = gy - h + 3; yy < gy - 2; yy += 4) for (let xx = x + 2; xx < x + w - 1; xx += 3) if (hash2(xx + i * 31, yy + seed) < win) px(xx, yy, col, Math.min(4, lv + 1)); }
}
// a small carrier seen from far: white cap, white shirt; (x, y) = feet; ph walk phase; o.box: ramp of the mark on the box he carries on his head
export function mini(x, y, ph = 0, o = {}) {
  x = Math.round(x); y = Math.round(y); const st = ph ? Math.floor(ph * 2) % 2 : -1, top = o.top ?? R.PAPER, f = o.f ?? 1, dk = o.dark || 0;
  rect(x - 2, y - 12, 5, 2, R.PAPER, 4 - dk); px(x - 3, y - 11, R.PAPER, 3 - dk); px(x + 3, y - 11, R.PAPER, 3 - dk);
  rect(x - 2, y - 10, 5, 3, o.skin ?? R.SKB, 3 - dk); px(x + f, y - 9, R.INK, 0);
  rect(x - 2, y - 7, 5, 4, top, 3 - dk); rect(x - 2, y - 7, 1, 4, top, 4 - dk); rect(x + 2, y - 7, 1, 4, top, 2 - dk);
  rect(x - 2, y - 3, 2, st === 0 ? 2 : 3, R.INK, 2); rect(x + 1, y - 3, 2, st === 1 ? 2 : 3, R.INK, 2);
  if (o.box !== undefined) { tiffin(x, y - 13, 5, 2, 3, { tag: o.box }); px(x - 3, y - 8, top, 3 - dk); px(x - 3, y - 12, o.skin ?? R.SKB, 3); px(x + 3, y - 8, top, 2 - dk); px(x + 3, y - 12, o.skin ?? R.SKB, 2); }
}
export function phone(x, y, sl = 3, content, w = 9, h = 15) {
  x = Math.round(x); y = Math.round(y);
  box(x, y, w, h, R.INK, 2); withEm(() => { for (let j = 0; j < h - 4; j++) for (let i = 0; i < w - 2; i++) px(x + 1 + i, y + 2 + j, R.TVC, clamp(Math.round(sl - j * 0.08 + (bay(i, j) < 0.2 ? 0.4 : 0)), 0, 4)); if (content) content(x + 1, y + 2); });
}
export function checkMark(x, y, c = R.MINT) { const pts = [[0, 3], [1, 4], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1], [7, 0]]; withEm(() => { for (const [i, j] of pts) { px(x + i, y + j, c, 4); px(x + i, y + j + 1, c, 3); } }); }
// a telephone handset, about 13 x 7
export function handset(x, y, col = R.PAPER, lv = 4) { withEm(() => { rect(x, y, 4, 4, col, lv); rect(x + 9, y, 4, 4, col, lv); rect(x + 1, y - 2, 11, 2, col, lv); px(x, y - 1, col, lv); px(x + 12, y - 1, col, lv); rect(x + 1, y + 4, 2, 1, col, lv - 1); rect(x + 10, y + 4, 2, 1, col, lv - 1); }); }
// a speech bubble; tail -1 left, 1 right, 0 none
export function bubble(x, y, w, h, col, lv = 3, tail = -1) { withEm(() => { rect(x + 1, y, w - 2, h, col, lv); rect(x, y + 1, w, h - 2, col, lv); rect(x + 1, y, w - 2, 1, col, Math.min(4, lv + 1)); if (tail) { const tx = tail < 0 ? x + 2 : x + w - 4; rect(tx, y + h, 2, 1, col, lv); px(tail < 0 ? tx : tx + 1, y + h + 1, col, lv); } }); }
// a calendar page: binder rings, a header band, a grid; o.mark: cell index lit
export function calendar(x, y, w, h, o = {}) {
  withEm(() => { rect(x, y, w, h, R.PAPER, 4); rect(x, y, w, 5, o.head ?? R.BLUE, 3); rect(x, y + 4, w, 1, o.head ?? R.BLUE, 2); for (let i = 3; i < w - 2; i += 6) { rect(x + i, y - 2, 2, 4, R.STEEL, 3); }
    const cols = o.cols || 4, rows = o.rows || 3, cw = Math.floor((w - 2) / cols), ch = Math.floor((h - 7) / rows);
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const k = r * cols + c, on = o.mark === k; rect(x + 1 + c * cw + 1, y + 6 + r * ch + 1, cw - 1, ch - 1, on ? (o.col ?? R.MINT) : R.PAPER, on ? 3 : 3); }
    rect(x, y + h - 1, w, 1, R.PAPER, 2); });
}
// a browser window frame; returns the page area
export function browser(x, y, w, h) {
  withEm(() => { rect(x, y, w, h, R.PAPER, 4); rect(x, y, w, 6, R.STEEL, 3); px(x + 2, y + 2, R.RED, 3); px(x + 5, y + 2, R.YEL, 3); px(x + 8, y + 2, R.MINT, 3); rect(x + 12, y + 2, w - 15, 2, R.PAPER, 4); rect(x, y + h - 1, w, 1, R.PAPER, 2); });
  return [x + 1, y + 7, w - 2, h - 8];
}
