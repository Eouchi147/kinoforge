// props.js: the props of "Saved by cereal". Every function draws into the current layer in world coordinates.
// Cereal boxes carry abstract patterns only (no faces, no party marks, no brand marks); names are set in main.js as plain words.
import { R, S, px, rect, line, ell, shEll, box, limb, clamp, lerp, hash, bay, withEm } from './engine.js';

const TAU = Math.PI * 2;

// a cereal box in 3/4 view: (x, y) top left of the front face, w x h front size; kind 'A' (blue, rings) or 'B' (orange, squares)
export function cerealBox(x, y, w, h, kind, t = 0, o = {}) {
  x = Math.round(x); y = Math.round(y); w = Math.round(w); h = Math.round(h);
  const A = kind === 'A', m = A ? R.BLUE : R.AMB, acc = A ? R.YEL : R.HOOD;
  const d = o.depth ?? Math.max(1, Math.round(w * 0.2)), th = Math.max(1, Math.round(d * 0.5));
  const run = () => {
    // top flap and right side
    for (let j = 1; j <= th; j++) { const off = Math.round((j * d) / th); for (let i = 0; i < w; i++) px(x + i + off, y - j, m, j === th ? 3 : 4); }
    for (let i = 1; i <= d; i++) { const yo = Math.round((i * th) / d); for (let j = 0; j < h; j++) px(x + w - 1 + i, y + j - yo, m, j > h - 3 ? 0 : (bay(i, j) < 0.3 ? 2 : 1)); }
    const bh = Math.max(2, Math.round(h * 0.24)), cx = w / 2, cy = h * 0.58;
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      let r = m, l;
      if (j < bh) { r = R.PAPER; l = 4; if (j === bh - 1) { r = m; l = 2; } else if (w >= 14 && j === Math.floor(bh / 2)) { if (A ? i % 4 === 1 : (i + j) % 4 < 2 && i % 2 === 0) { r = m; l = 3; } } }
      else {
        l = 3;
        if (w >= 12) {
          if (A) { const rr = Math.hypot(i - cx, (j - cy) * 1.1); if (Math.floor(rr / 3) % 2 === 0 && bay(i, j) < 0.6) l = 2; }
          else if ((i + j) % 6 < 3 && bay(i, j) < 0.6) l = 2;
        }
        if (i === 0) l = 4; if (i === w - 1 || j === h - 1) l = 1;
      }
      px(x + i, y + j, r, l);
    }
    if (w < 12) { px(x + Math.floor(w / 2), y + Math.round(h * 0.65), acc, 4); return; }
    // the bowl and the cereal (rings for A, squares for B), a few pieces floating above it
    const bx = x + cx, by = y + Math.round(h * 0.8), rx = Math.round(w * 0.32), ry = Math.max(2, Math.round(h * 0.1));
    for (let j = 0; j <= ry; j++) for (let i = -rx; i <= rx; i++) if ((i * i) / (rx * rx) + (j * j) / (ry * ry) <= 1) px(bx + i, by + j, R.PAPER, j === ry || i > rx * 0.5 ? 2 : 3);
    rect(bx - rx, by, rx * 2 + 1, 1, R.PAPER, 4);
    const piece = (px0, py0) => { if (A) { px(px0, py0, acc, 4); px(px0 + 1, py0, acc, 3); px(px0, py0 + 1, acc, 3); px(px0 + 1, py0 + 1, acc, 2); } else { rect(px0, py0, 2, 2, R.WOOD, 4); px(px0 + 1, py0 + 1, R.WOOD, 3); } };
    for (let k = 0; k < Math.max(3, Math.round(w / 5)); k++) piece(bx - rx + 1 + Math.round(((k + 0.5) / Math.max(3, Math.round(w / 5))) * (rx * 2 - 3)), by - 1 - (k % 2));
    for (let k = 0; k < 3; k++) { const fy = Math.round(Math.sin(t * 2.2 + k * 2) * 1.5); piece(bx - rx + 2 + k * Math.round(rx * 0.8), by - 5 - (k % 2) * 3 - Math.round(h * 0.08) + fy); }
  };
  if (o.em) withEm(run); else run();
}

// an air mattress lying on the floor: inflate 0 (flat) .. 1
export function mattress(x, gy, w, inf, col = R.TVC) {
  const h = Math.round(1 + inf * 5); x = Math.round(x);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    if ((i === 0 || i === w - 1) && (j === 0 || j === h - 1) && h > 2) continue;
    const ridge = inf > 0.4 && i % 6 === 3 && j > 0 && j < h - 1;
    px(x + i, gy - h + j, col, j === 0 ? 4 : j === h - 1 ? 1 : ridge ? 2 : 3);
  }
  if (inf > 0.5) { for (let i = 2; i < 10; i++) px(x + i, gy - h - 1, R.PAPER, i === 2 || i === 9 ? 3 : 4); rect(x + 2, gy - h, 8, 1, R.PAPER, 3); }
}

// a plain bank card (no network marks): chip, a stripe and a few dashes that state nothing
export function card(x, y, w, h, col) {
  x = Math.round(x); y = Math.round(y);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { if ((i === 0 || i === w - 1) && (j === 0 || j === h - 1)) continue; px(x + i, y + j, col, j === 0 || i === 0 ? 4 : (j === h - 1 || i === w - 1) ? 1 : (bay(i, j) < 0.25 + (i / w) * 0.4 ? 2 : 3)); }
  rect(x + 4, y + Math.round(h * 0.35), 7, 5, R.YEL, 3); px(x + 4, y + Math.round(h * 0.35), R.YEL, 4); rect(x + 6, y + Math.round(h * 0.35) + 2, 3, 1, R.YEL, 1);
  for (let k = 0; k < 4; k++) rect(x + 4 + k * Math.round((w - 8) / 4), y + h - 6, Math.round((w - 8) / 4) - 2, 1, R.PAPER, 4);
}

// a door: back (frame and the room behind) and slab (hinged left, open 0..1)
export function doorBack(x, gy, w, h, o = {}) {
  box(x - 3, gy - h - 3, w + 6, h + 3, o.frame ?? R.WOOD, 2, { right: 2 });
  if (o.light) withEm(() => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, gy - h + j, R.AMB, clamp(Math.round(4 - j / h * 1.5 - (bay(i, j) < 0.3 ? 1 : 0)), 2, 4)); });
  else for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, gy - h + j, R.INK, j > h - 4 ? 1 : 0);
}
export function doorSlab(x, gy, w, h, open, o = {}) {
  const sw = Math.max(2, Math.round(w * (1 - open * 0.86))), r = o.slab ?? R.WOOD, dark = open > 0.5 ? 1 : 0;
  for (let j = 0; j < h; j++) for (let i = 0; i < sw; i++) {
    const inset = sw > 8 && ((j > 4 && j < h * 0.45) || (j > h * 0.55 && j < h - 4)) && i > 2 && i < sw - 3;
    const edge = inset && (i === 3 || j === 5 || j === Math.ceil(h * 0.55) + 1);
    px(x + i, gy - h + j, r, clamp((i === 0 ? 3 : i === sw - 1 ? 1 : inset ? (edge ? 1 : 3) : 2) - dark, 0, 4));
  }
  if (sw > 6) withEm(() => { px(x + sw - 4, gy - Math.round(h * 0.48), R.YEL, 4); px(x + sw - 4, gy - Math.round(h * 0.48) + 1, R.YEL, 2); });
}
// a red X stamped over something: k 0..1 scale (overshoot allowed)
export function xStamp(cx, cy, s, k = 1) {
  if (k <= 0) return; const a = s * k;
  withEm(() => { limb(cx - a, cy - a, cx + a, cy + a, R.RED, 3, 4); limb(cx - a, cy + a, cx + a, cy - a, R.RED, 3, 4); px(cx - a + 1, cy - a + 1, R.RED, 4); });
}

// a ballot box with a paper that drops into the slot on a loop, and small generic stars around it
export function ballotBox(cx, gy, t) {
  const x = Math.round(cx) - 16, y = gy - 22;
  box(x, y, 32, 22, R.PAPER, 3, { right: 2 }); rect(x - 2, y - 3, 36, 3, R.STEEL, 3); rect(x - 2, y - 1, 36, 1, R.STEEL, 1);
  rect(x + 10, y - 2, 12, 1, R.INK, 0);
  withEm(() => { for (let j = 0; j < 4; j++) for (let i = -j; i <= j; i++) { px(cx + i, y + 8 + j, R.YEL, 4); } for (let j = 0; j < 3; j++) for (let i = -2 + j; i <= 2 - j; i++) px(cx + i, y + 12 + j, R.YEL, 3); px(cx - 3, y + 15, R.YEL, 3); px(cx + 3, y + 15, R.YEL, 3); });
  const ph = (t * 0.8) % 1, py = lerp(y - 22, y + 2, Math.min(1, ph * 1.4));
  S.clip = [0, 0, 180, Math.round(y - 2 - S.cy)];
  if (ph < 0.8) { box(cx - 5, py, 10, 13, R.PAPER, 4); line(cx - 2, py + 6, cx, py + 8, R.HOOD, 3); line(cx, py + 8, cx + 3, py + 3, R.HOOD, 3); }
  S.clip = null;
}

// a treasure chest: open 0..1
export function chest(cx, gy, open, t) {
  const x = Math.round(cx) - 14, y = gy - 14;
  if (open > 0) withEm(() => { for (let k = 0; k < 9; k++) { const a = -Math.PI / 2 + (k - 4) * 0.22, L = 18 + 10 * open + Math.sin(t * 6 + k) * 2; line(cx + Math.cos(a) * 6, y - 1 + Math.sin(a) * 2, cx + Math.cos(a) * L, y - 1 + Math.sin(a) * L, R.AMB, k % 2 ? 3 : 4); } });
  if (open > 0) { const lh = 9; box(x, y - lh - Math.round(open * 3), 28, lh, R.WOOD, 2); rect(x, y - lh - Math.round(open * 3), 28, 2, R.YEL, 3); withEm(() => rect(x + 2, y - 2, 24, 3, R.AMB, 4)); }
  box(x, y, 28, 14, R.WOOD, 3, { right: 2 }); for (let j = 0; j < 14; j++) { px(x + 4, y + j, R.YEL, 3); px(x + 23, y + j, R.YEL, 2); }
  rect(x, y, 28, 1, R.YEL, 4);
  if (open <= 0) { for (let j = 0; j < 8; j++) for (let i = 0; i < 28; i++) px(x + i, y - 8 + j, R.WOOD, j < 2 ? 4 : j > 6 ? 1 : 3); rect(x, y - 2, 28, 2, R.YEL, 3); px(x + 4, y - 8, R.YEL, 4); }
  withEm(() => { rect(x + 12, y - 2, 4, 5, R.YEL, 4); px(x + 13, y + 1, R.INK, 0); });
}

// an hourglass: top and bottom sand 0..1, a stream when flowing
export function hourglass(cx, cy, top, bot, flow, t) {
  cx = Math.round(cx); cy = Math.round(cy); const H2 = 28;
  const hw = (dy) => 2 + 14 * Math.pow(Math.abs(dy) / H2, 0.8);
  // glass
  for (let dy = -H2; dy <= H2; dy++) { const w = Math.round(hw(dy)); for (let i = -w; i <= w; i++) { const edge = Math.abs(i) >= w - 1; if (edge) px(cx + i, cy + dy, R.PAPER, i < 0 ? 4 : 2); else if (bay(i, dy) < 0.16) px(cx + i, cy + dy, R.TVC, 1); } }
  withEm(() => {
    // top sand fills down to the neck
    const tl = Math.round(top * (H2 - 3));
    for (let dy = -tl; dy < 0; dy++) { const w = Math.round(hw(dy)) - 2; for (let i = -w; i <= w; i++) px(cx + i, cy + dy, R.YEL, dy === -tl ? 4 : (i < -w / 2 ? 4 : 3)); }
    const bl = Math.round(bot * (H2 - 4));
    for (let dy = H2 - 1; dy > H2 - 1 - bl; dy--) { const w = Math.round(hw(dy)) - 2, cap = H2 - 1 - bl; const mound = Math.round((1 - Math.abs(0) / w) * 2); for (let i = -w; i <= w; i++) { if (dy < cap + 3 && Math.abs(i) > w * (1 - (cap + 3 - dy) / 4)) continue; px(cx + i, cy + dy, R.YEL, dy < cap + 2 ? 4 : 3); } void mound; }
    if (flow) for (let dy = 0; dy < H2 - bl; dy++) if ((dy + Math.floor(t * 30)) % 3) px(cx, cy + dy, R.YEL, 4);
  });
  // caps and posts
  for (const s of [-1, 1]) { box(cx - 19, cy + s * (H2 + 2) - (s < 0 ? 3 : 0), 39, 4, R.WOOD, 3); }
  for (const s of [-1, 1]) rect(cx + s * 17, cy - H2, 2, H2 * 2 + 1, R.WOOD, s < 0 ? 3 : 1);
}

// a house (the thing the air mattresses became): s scale; lit 0..1; sil = flat white silhouette
export function house(cx, gy, s, lit, t, o = {}) {
  const w = Math.round(40 * s), h = Math.round(26 * s), x = Math.round(cx - w / 2), top = gy - h;
  const P = (xx, yy, r, l) => (o.sil ? withEm(() => px(xx, yy, R.PAPER, 4)) : px(xx, yy, r, l));
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) P(x + i, top + j, R.SHIRT, i < 2 ? 3 : j % 4 === 3 ? 1 : 2);
  const rh = Math.round(18 * s);
  for (let j = 0; j < rh; j++) { const hw = (w / 2 + 4 * s) * (j / rh); for (let i = -hw; i <= hw; i++) P(cx + i, top - rh + j, R.WALL, j === rh - 1 ? 1 : i < 0 ? 3 : 2); }
  for (let j = 0; j < Math.round(10 * s); j++) for (let i = 0; i < Math.round(5 * s); i++) P(x + w - Math.round(12 * s) + i, top - rh + Math.round(4 * s) + j - Math.round(4 * s), R.WALL, 2);
  if (o.sil) return;
  const ww = Math.round(9 * s), wh = Math.round(8 * s);
  withEm(() => { for (const wx of [x + Math.round(5 * s), x + w - Math.round(5 * s) - ww]) for (let j = 0; j < wh; j++) for (let i = 0; i < ww; i++) px(wx + i, top + Math.round(6 * s) + j, R.AMB, clamp(Math.round(1 + lit * 3 - (bay(i, j) < 0.3 ? 1 : 0)), 0, 4)); });
  for (const wx of [x + Math.round(5 * s), x + w - Math.round(5 * s) - ww]) { rect(wx + Math.floor(ww / 2), top + Math.round(6 * s), 1, wh, R.WOOD, 1); rect(wx - 1, top + Math.round(6 * s) + wh, ww + 2, 1, R.PAPER, 3); }
  const dw = Math.round(8 * s); box(cx - dw / 2, gy - Math.round(14 * s), dw, Math.round(14 * s), R.WOOD, 2); withEm(() => px(cx + dw / 2 - 2, gy - Math.round(7 * s), R.YEL, 4));
  // a little glow under the door
  if (lit > 0.5) withEm(() => { for (let i = -dw; i <= dw; i++) if (bay(i, 0) < 0.6) px(cx + i, gy, R.AMB, 2); });
}

// a pencil, tip at (x, y), pointing down-left
export function pencil(x, y) {
  withEm(() => { for (let k = 0; k < 11; k++) { const xx = x + 2 + k, yy = y - 2 - k; px(xx, yy, R.YEL, 4); px(xx + 1, yy, R.YEL, 3); px(xx, yy + 1, R.YEL, 2); }
    px(x, y, R.INK, 0); px(x + 1, y - 1, R.WOOD, 4); px(x + 2, y - 1, R.WOOD, 3); px(x + 1, y - 2, R.WOOD, 3);
    rect(x + 13, y - 15, 3, 3, R.ROSE, 3); px(x + 13, y - 15, R.ROSE, 4); });
}

// an idea bulb with rays: k 0..1 (pop)
export function bulb(cx, cy, k, t) {
  if (k <= 0) return; const s = k;
  withEm(() => {
    for (let a = 0; a < 8; a++) { const ang = (a / 8) * TAU + 0.2, r0 = 8 * s, r1 = (11 + (Math.floor(t * 8 + a) % 2)) * s; line(cx + Math.cos(ang) * r0, cy + Math.sin(ang) * r0, cx + Math.cos(ang) * r1, cy + Math.sin(ang) * r1, R.AMB, 4); }
    shEll(cx, cy, 5 * s, 5 * s, R.YEL, 3); px(cx - 2, cy - 2, R.PAPER, 4);
    rect(cx - 2, cy + Math.round(5 * s), 5, 3, R.STEEL, 3); rect(cx - 2, cy + Math.round(5 * s) + 1, 5, 1, R.STEEL, 1);
  });
}
