// props.js: everything the players handle or that reacts to them. Words on props are set here in code, spelled exactly:
// NO, OBAMA O's, CAP'N McCAIN'S, $40. No logos, no likeness: the boxes are typographic.
import { S, TAU, clamp, lerp, hash, rot, INK, WHITE, grey, jit, ell, spline, poly, rrect, seg, qcurve, star, group, shape, hose, line, fill, use } from './ink.js';

// ---------------------------------------------------------------- cereal boxes (drawn once as sprites so they can bend)
const BW = 180, BH = 250, SD = 30, TP = 14, PD = 18, SS = 2.6;
function fit(c, text, font, size, maxW) { c.font = `${font} ${size}px "Playfair Display"`; const w = c.measureText(text).width; if (w > maxW) { size *= maxW / w; c.font = `${font} ${size}px "Playfair Display"`; } return size; }
function star5(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? r * 0.42 : r, a = -Math.PI / 2 + i * Math.PI / 5; c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.closePath(); c.fill(); }
function bowl(c, x, y, w, kind) { // a bowl heaped with cereal
  const h = w * 0.42; c.save(); c.translate(x, y); c.lineJoin = 'round';
  c.fillStyle = grey(0.82); c.strokeStyle = INK; c.lineWidth = 3.4;
  for (let i = 0; i < 16; i++) { const a = Math.PI + (i + 0.5) / 16 * Math.PI, r = w * (0.12 + 0.3 * hash(i * 7 + 3)), px = Math.cos(a) * r * 1.2, py = -4 + Math.sin(a) * r * 0.75; c.beginPath(); if (kind === 'o') { c.arc(px, py, 8.5, 0, TAU); c.fillStyle = WHITE; c.fill(); c.stroke(); c.beginPath(); c.arc(px, py, 2.6, 0, TAU); c.fillStyle = INK; c.fill(); } else { c.fillStyle = grey(0.8); c.moveTo(px - 10, py + 4); c.quadraticCurveTo(px, py - 12, px + 11, py + 2); c.quadraticCurveTo(px + 2, py + 9, px - 10, py + 4); c.fill(); c.stroke(); } }
  c.fillStyle = WHITE; c.beginPath(); c.moveTo(-w / 2, 0); c.lineTo(w / 2, 0); c.quadraticCurveTo(w * 0.42, h, w * 0.16, h); c.lineTo(-w * 0.16, h); c.quadraticCurveTo(-w * 0.42, h, -w / 2, 0); c.closePath(); c.fill(); c.stroke();
  c.lineWidth = 2.2; c.beginPath(); c.moveTo(-w * 0.34, h * 0.36); c.quadraticCurveTo(0, h * 0.56, w * 0.34, h * 0.36); c.stroke();
  c.restore();
}
function boxSprite(kind) {
  const cv = new OffscreenCanvas(Math.ceil((BW + SD + 2 * PD) * SS), Math.ceil((BH + TP + 2 * PD) * SS)); const c = cv.getContext('2d');
  c.scale(SS, SS); c.translate(PD, PD + TP); const prev = S.ctx, ink0 = S.ink, b0 = S.boil; use(c); S.ink = 6.2; S.boil = 0.5; S.seed = 5; S.n = 0;
  const front = poly([[0, 0], [BW, 0], [BW, BH], [0, BH]]);
  group([[poly([[BW, 0], [BW + SD, -TP], [BW + SD, BH - TP], [BW, BH]]), grey(0.34)], [poly([[0, 0], [BW, 0], [BW + SD, -TP], [SD, -TP]]), grey(0.9)], [front, grey(0.93)]]);
  c.save(); c.clip(front); c.textAlign = 'center'; c.textBaseline = 'middle';
  if (kind === 'obama') {
    for (let i = 0; i < 10; i++) { c.fillStyle = i % 2 ? grey(0.93) : grey(0.56); c.fillRect(i * 18, 150, 18, 100); }
    c.fillStyle = grey(0.1); c.fillRect(0, 0, BW, 62); c.fillStyle = WHITE; c.fillRect(0, 62, BW, 4); c.fillStyle = grey(0.1); c.fillRect(0, 68, BW, 3);
    c.fillStyle = WHITE; fit(c, 'OBAMA', '900', 47, 152); c.fillText('OBAMA', BW / 2, 29);
    for (let i = 0; i < 7; i++) star5(c, 18 + i * 24, 53, 4.6, WHITE);
    // sunburst behind the big word
    c.save(); c.translate(BW / 2, 112); for (let i = 0; i < 14; i++) { c.fillStyle = 'rgba(18,16,13,0.09)'; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 150, i * TAU / 14, (i + 0.5) * TAU / 14); c.closePath(); c.fill(); } c.restore();
    c.fillStyle = INK; c.strokeStyle = WHITE; c.lineWidth = 7; c.lineJoin = 'round'; const s = fit(c, "O's", 'italic 900', 98, 160); c.strokeText("O's", BW / 2 - 2, 116); c.fillText("O's", BW / 2 - 2, 116);
    bowl(c, BW / 2, 190, 128, 'o');
  } else if (kind === 'mccain') {
    c.save(); c.beginPath(); c.rect(0, 118, BW, 140); c.clip(); c.translate(BW / 2, 190); c.rotate(-0.5); for (let i = -9; i < 9; i++) { c.fillStyle = i % 2 ? grey(0.93) : grey(0.5); c.fillRect(i * 20, -200, 20, 400); } c.restore();
    c.fillStyle = INK; fit(c, "CAP'N", '900', 52, 150); c.fillText("CAP'N", BW / 2, 33);
    star5(c, 16, 14, 7, INK); star5(c, BW - 16, 14, 7, INK);
    c.fillStyle = grey(0.1); c.beginPath(); c.moveTo(-4, 62); c.lineTo(BW + 4, 56); c.lineTo(BW + 4, 112); c.lineTo(-4, 118); c.closePath(); c.fill();
    c.strokeStyle = WHITE; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 68); c.lineTo(BW, 62); c.moveTo(0, 112); c.lineTo(BW, 106); c.stroke();
    c.save(); c.translate(BW / 2, 87); c.rotate(-0.033); c.fillStyle = WHITE; fit(c, "McCAIN'S", '900', 40, 162); c.fillText("McCAIN'S", 0, 1); c.restore();
    c.fillStyle = WHITE; c.strokeStyle = INK; c.lineWidth = 3.4; c.beginPath(); c.arc(BW / 2, 172, 43, 0, TAU); c.fill(); c.stroke();
    bowl(c, BW / 2, 166, 62, 'flake');
    bowl(c, BW / 2, 214, 120, 'flake');
  } else { // the plain box on the table: no name, no brand
    c.fillStyle = grey(0.5); c.fillRect(0, 0, BW, 54); c.fillStyle = grey(0.5); c.fillRect(0, 222, BW, 8); c.fillRect(0, 236, BW, 14);
    c.fillStyle = WHITE; c.fillRect(0, 54, BW, 4);
    c.fillStyle = grey(0.72); c.beginPath(); c.arc(BW / 2, 138, 62, 0, TAU); c.fill(); c.strokeStyle = INK; c.lineWidth = 3; c.stroke();
    bowl(c, BW / 2, 132, 96, 'flake');
    for (let i = 0; i < 3; i++) { c.fillStyle = WHITE; c.fillRect(24 + i * 50, 18, 34, 18); }
  }
  c.restore(); line(front, S.ink);
  line(seg(BW + 9, 22, BW + 20, 16), 3, grey(0.6)); line(seg(BW + 9, 40, BW + 20, 34), 3, grey(0.6));
  use(prev); S.ink = ink0; S.boil = b0; return cv;
}
const SPR = {};
export function initProps() { for (const k of ['plain', 'obama', 'mccain']) SPR[k] = boxSprite(k); }
// x, y: bottom centre of the front face. o: s (size), sq (squash), bend (bow, radians at the top), rot, lean
export function drawBox(c, kind, x, y, o = {}) {
  const sp = SPR[kind]; const s = o.s || 1, sq = o.sq || 0, bend = o.bend || 0; const w = sp.width / SS, h = sp.height / SS; const ox = PD + BW / 2, oy = PD + TP + BH;
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s * (1 + sq * 0.55), s * (1 - sq)); if (o.lean) c.transform(1, 0, -o.lean, 1, 0, 0);
  c.imageSmoothingQuality = 'high';
  if (Math.abs(bend) < 0.004) c.drawImage(sp, -ox, -oy, w, h);
  else {
    const N = 26, hs = (oy + 2) / N; let px = 0, py = PD; // start below the base so the outline is included
    for (let i = 0; i < N; i++) { const u = Math.max(0, (i - 2) / (N - 3)); const th = bend * Math.pow(u, 1.5); c.save(); c.translate(px, py); c.rotate(th); const sy = (oy + PD) - (i + 1) * hs; c.drawImage(sp, 0, Math.max(0, sy * SS - 1), sp.width, hs * SS + 2, -ox, -hs - 1 / SS, w, hs + 2 / SS); c.restore(); px += Math.sin(th) * hs; py -= Math.cos(th) * hs; }
  }
  c.restore();
}
export const BOX = { w: BW, h: BH };

// ---------------------------------------------------------------- the letters marked NO (they fly in like birds)
// o: rot, flap (wing angle, radians; 0 = flat), sy (flattening when lying on the table), s
export function drawLetter(c, x, y, o = {}) {
  const f = o.flap || 0, s = o.s || 1; c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s * (1 + (o.sq || 0) * 0.5), s * (o.sy || 1) * (1 - (o.sq || 0)));
  const hw = 78, hh = 54; const cf = Math.cos(f), sf = Math.sin(f) * 0.55;
  const half = (sgn, ch) => {
    c.save(); c.transform(cf, -sgn * sf, 0, 1, 0, 0);
    const p = poly(sgn > 0 ? [[0, -hh], [hw, -hh], [hw, hh], [0, hh]] : [[-hw, -hh], [0, -hh], [0, hh], [-hw, hh]], true, 0.6);
    shape(p, sgn * f > 0 ? grey(0.86) : WHITE);
    c.fillStyle = INK; c.font = '400 92px "Bangers"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(ch, sgn * hw * 0.5 + (sgn > 0 ? -3 : 5), 8);
    c.fillStyle = grey(0.55); c.fillRect(sgn > 0 ? 8 : -hw + 10, -hh + 9, hw - 20, 3.5);
    c.restore();
  };
  half(-1, 'N'); half(1, 'O');
  c.restore();
}

// ---------------------------------------------------------------- wallet, moth, cards
export function drawWallet(c, x, y, r, flex = 0, open = 1) {
  c.save(); c.translate(x, y); c.rotate(r);
  const w = 66 * open + 8, h = 84; const k = flex * 10;
  const L = poly([[-w, -h / 2 + k], [0, -h / 2], [0, h / 2], [-w, h / 2 + k]]), R = poly([[0, -h / 2], [w, -h / 2 + k], [w, h / 2 + k], [0, h / 2]]);
  group([[L, grey(0.2)], [R, grey(0.24)]]);
  // the bill pocket lining at the edge that faces down: empty
  line(seg(-w + 8, -h / 2 + k + 9, -8, -h / 2 + 9), 5, grey(0.7)); line(seg(8, -h / 2 + 9, w - 8, -h / 2 + k + 9), 5, grey(0.7));
  for (let i = 0; i < 3; i++) { line(seg(-w + 10, -6 + i * 15 + k, -10, -6 + i * 15), 2.4, grey(0.5)); line(seg(10, -6 + i * 15, w - 10, -6 + i * 15 + k), 2.4, grey(0.5)); }
  c.restore();
}
export function drawMoth(c, x, y, up, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 * 0.7;
  const wy = up ? -1 : 0.55;
  group([[spline([[-3, 0], [-26, -22 * wy - 6], [-34, 4 * wy], [-16, 12 * (up ? 0.6 : 1.4)]]), WHITE], [spline([[3, 0], [26, -22 * wy - 6], [34, 4 * wy], [16, 12 * (up ? 0.6 : 1.4)]]), WHITE], [ell(0, 2, 6.5, 13), grey(0.45)]]);
  line(qcurve(-2, -10, -8, -20, -12, -22), ink0 * 0.45); line(qcurve(2, -10, 8, -20, 12, -22), ink0 * 0.45);
  S.ink = ink0; c.restore();
}
export function drawCards(c, x, y) { // maxed-out cards: blank, no network marks
  const ink0 = S.ink; S.ink = ink0 * 0.75;
  for (const [dx, dy, r, v] of [[-34, 6, -0.5, 0.72], [18, 10, 0.34, 0.55], [-4, -6, -0.08, 0.9]]) { c.save(); c.translate(x + dx, y + dy); c.scale(1, 0.56); c.rotate(r); shape(rrect(-40, -26, 80, 52, 7), grey(v)); fill(new Path2D('M -40 -14 h 80 v 11 h -80 Z'), grey(0.2)); for (let i = 0; i < 4; i++) fill(new Path2D(`M ${-30 + i * 15} 8 h 10 v 5 h -10 Z`), grey(0.35)); c.restore(); }
  S.ink = ink0;
}
export function drawBowl(c, x, y, hop = 0, rattle = 0) {
  c.save(); c.translate(x, y - hop);
  line(seg(26, -22, 70 + rattle * 6, -56 - rattle * 8), S.ink * 2.3); line(seg(26, -22, 70 + rattle * 6, -56 - rattle * 8), S.ink * 0.9, grey(0.85)); shape(ell(74 + rattle * 6, -60 - rattle * 8, 9, 7, -0.6), grey(0.85));
  const b = new Path2D(); b.moveTo(-48, -28); b.lineTo(48, -28); b.quadraticCurveTo(42, 8, 18, 8); b.lineTo(-18, 8); b.quadraticCurveTo(-42, 8, -48, -28); b.closePath();
  group([[b, WHITE], [ell(0, -28, 48, 11), grey(0.8)]]);
  line(qcurve(-34, -12, 0, -2, 34, -12), S.ink * 0.6);
  c.restore();
}

// ---------------------------------------------------------------- pad and pencil
const SK = [ // the design, stroke by stroke: a box, its flaps, a big O, little O's, a star
  [[-30, -42], [30, -42], [30, 46], [-30, 46], [-30, -42]], [[30, -42], [42, -50], [42, 38], [30, 46]], [[-30, -42], [-18, -50], [42, -50]],
  'O', [[-22, -30], [22, -30]], 'o1', 'o2', 'o3', 'star',
];
export function drawPad(c, x, y, r, prog, face = 1, s = 1) {
  c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s);
  const back = face < 0;
  group([[rrect(-62, -80, 124, 164, 8), grey(0.3)]]);
  if (!back) {
    shape(rrect(-54, -70, 108, 148, 3), WHITE); shape(rrect(-22, -90, 44, 22, 5), grey(0.7));
    const n = SK.length, lw = 3.6; c.save(); c.translate(0, 8); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = grey(0.18); c.lineWidth = lw;
    SK.forEach((st, i) => {
      const u = clamp(prog * n - i); if (u <= 0) return;
      c.beginPath();
      if (st === 'O') c.ellipse(0, 4, 17, 20, 0, -1.6, -1.6 + TAU * u);
      else if (st === 'o1') c.arc(-14, 34, 5, 0, TAU * u); else if (st === 'o2') c.arc(1, 37, 5, 0, TAU * u); else if (st === 'o3') c.arc(15, 33, 5, 0, TAU * u);
      else if (st === 'star') { for (let j = 0; j <= Math.floor(5 * u); j++) { const a = -Math.PI / 2 + j * TAU * 2 / 5; c.lineTo(37 + Math.cos(a) * 9, -62 + Math.sin(a) * 9); } }
      else { let L = 0; const ds = []; for (let j = 1; j < st.length; j++) { const d = Math.hypot(st[j][0] - st[j - 1][0], st[j][1] - st[j - 1][1]); ds.push(d); L += d; } let rem = L * u; c.moveTo(st[0][0], st[0][1]); for (let j = 1; j < st.length && rem > 0; j++) { const k = Math.min(1, rem / ds[j - 1]); c.lineTo(lerp(st[j - 1][0], st[j][0], k), lerp(st[j - 1][1], st[j][1], k)); rem -= ds[j - 1]; } }
      c.stroke();
    });
    c.restore();
  } else { line(seg(-40, -40, 40, 50), 3, grey(0.45)); }
  c.restore();
}
export function drawPencil(c, x, y, a) { // x, y: the point; the pencil runs back along angle a
  c.save(); c.translate(x, y); c.rotate(a); const ink0 = S.ink; S.ink = ink0 * 0.75;
  group([[poly([[16, -7], [92, -7], [92, 7], [16, 7], [0, 0]]), grey(0.8)], [poly([[92, -7], [106, -7], [106, 7], [92, 7]]), grey(0.3)]]); fill(poly([[0, 0], [9, -4], [9, 4]]), INK);
  S.ink = ink0; c.restore();
}

// ---------------------------------------------------------------- the price tag
export function drawTag(c, px, py, L, a) {
  const hx = px + Math.sin(a) * L, hy = py + Math.cos(a) * L;
  line(seg(px, py, hx, hy), 3.4);
  c.save(); c.translate(hx, hy); c.rotate(-a * 1.25);
  const p = poly([[-64, 12], [-40, -14], [40, -14], [64, 12], [64, 112], [-64, 112]], true, 0.6);
  shape(p, WHITE);
  shape(ell(0, 6, 9, 9), grey(0.5)); fill(ell(0, 6, 3.5, 3.5), INK);
  c.fillStyle = INK; c.font = '900 64px "Playfair Display"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$40', 0, 66);
  c.restore();
}

// ---------------------------------------------------------------- drawn effects
export function impact(c, x, y, u, s = 1) { // a hit: star and spokes, three drawings long
  if (u <= 0 || u >= 1) return; c.save(); c.translate(x, y); c.scale(s, s);
  const r0 = 26 + u * 46; for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + 0.3, r1 = r0 + (34 + (i % 2) * 16) * (1 - u * 0.6); line(seg(Math.cos(a) * r0, Math.sin(a) * r0 * 0.7, Math.cos(a) * r1, Math.sin(a) * r1 * 0.7), S.ink * (1 - u * 0.4)); }
  if (u < 0.6) shape(star(0, 0, 30 + u * 20, 13 + u * 8, 6, u * 2), WHITE);
  c.restore();
}
export function puff(c, x, y, u, s = 1) {
  if (u <= 0 || u >= 1) return; const ink0 = S.ink; S.ink = ink0 * 0.75;
  for (const [dx, dy, r] of [[-1, -0.2, 16], [1, -0.3, 14], [0.2, -1, 12]]) { const d = 18 + u * 46; const rr = r * (1 - u * 0.75) * s; shape(spline([[x + dx * d - rr, y + dy * d], [x + dx * d, y + dy * d - rr], [x + dx * d + rr, y + dy * d], [x + dx * d, y + dy * d + rr * 0.8]], true, 1.5), WHITE); }
  S.ink = ink0;
}
export function sweat(c, x, y, a, u) {
  if (u <= 0 || u >= 1) return; const d = 20 + u * 60, px = x + Math.cos(a) * d, py = y + Math.sin(a) * d + u * u * 30;
  c.save(); c.translate(px, py); c.rotate(a + Math.PI / 2); const ink0 = S.ink; S.ink = ink0 * 0.75; const k = 1 - u * 0.5;
  shape(spline([[0, -14 * k], [7 * k, 2], [0, 9 * k], [-7 * k, 2]]), WHITE); S.ink = ink0; c.restore();
}
export function takeLines(c, x, y, r, u, n = 11) {
  if (u <= 0 || u >= 1) return; for (let i = 0; i < n; i++) { const a = Math.PI + (i + 0.5) / n * Math.PI * 1.0 + (i % 2) * 0.03, r0 = r + u * 30 + (i % 2) * 10, r1 = r0 + (40 + (i % 3) * 14) * (1 - u * 0.5); line(seg(x + Math.cos(a) * r0, y + Math.sin(a) * r0, x + Math.cos(a) * r1, y + Math.sin(a) * r1), S.ink * 0.9); }
}
export function dashes(c, x0, y0, x1, y1, prog, march) { // the dotted look-line of silent cartoons
  const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L; const step = 30, len = 15;
  for (let d = 26 + (march % step); d < L * prog - 8; d += step) line(seg(x0 + ux * d, y0 + uy * d, x0 + ux * Math.min(L, d + len), y0 + uy * Math.min(L, d + len)), S.ink * 0.8);
}
export function sparkle(c, x, y, r, u) {
  if (u <= 0 || u >= 1) return; const k = Math.sin(u * Math.PI); const R = r * (0.4 + 0.6 * k), q = R * 0.24; const ink0 = S.ink; S.ink = ink0 * 0.7;
  shape(poly([[x, y - R], [x + q, y - q], [x + R, y], [x + q, y + q], [x, y + R], [x - q, y + q], [x - R, y], [x - q, y - q]], true, 0.4), WHITE); S.ink = ink0;
}
export function sunburst(c, x, y, a, alpha, n = 14) {
  if (alpha <= 0.003) return; c.save(); c.globalCompositeOperation = 'screen'; c.translate(x, y); c.rotate(a);
  const g = c.createRadialGradient(0, 0, 60, 0, 0, 1500); g.addColorStop(0, `rgba(255,255,255,${alpha})`); g.addColorStop(0.5, `rgba(255,255,255,${alpha * 0.7})`); g.addColorStop(1, `rgba(255,255,255,${alpha * 0.35})`); c.fillStyle = g;
  for (let i = 0; i < n; i++) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1700, i * TAU / n, (i + 0.5) * TAU / n); c.closePath(); c.fill(); }
  c.restore();
}
export function speedArcs(c, x, y, r, a0, u) { for (let i = 0; i < 3; i++) { const p = new Path2D(); p.arc(x, y, r + i * 13, a0 + i * 0.12 + u, a0 + 0.8 + i * 0.1 + u); line(p, S.ink * 0.6); } }
