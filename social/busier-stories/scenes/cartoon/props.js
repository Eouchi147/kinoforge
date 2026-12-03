// props.js: everything the founders touch or look at, inked like they are (so it boils with them):
// cereal boxes, bowl, mug, wallet, rejection letters, pencil, the sketch, the price tag, the TV and the lamp.
// Every word on screen is set here in code: 2008, ELECTION 2008, NO, OBAMA O's, CAP'N McCAIN'S, $40.
import { TAU, clamp, lerp, smooth, n1, n2, hash, rng, spline, ell, quad, poly, line, rrect, capsule, W, trace, fillPts, inkLine, crescent, group, clipPts, INK, mixc, alpha } from './ink.js';

// lettering: centred on x, baseline y. Lower-case letters are set as small capitals, so "O's" and "McCAIN'S" read as written.
export function label(ctx, str, x, y, size, o = {}) {
  const font = o.font || 'Bangers', wt = o.weight || 400, sc = o.small ?? 0.7; const runs = []; let total = 0;
  for (const ch of str) { const low = ch >= 'a' && ch <= 'z'; const fs = size * (low ? sc : 1); ctx.font = `${wt} ${fs}px "${font}"`; const g = low ? ch.toUpperCase() : ch; const w = ctx.measureText(g).width + (o.track || 0); runs.push([g, fs, w]); total += w; }
  const k = o.maxW ? Math.min(1, o.maxW / total) : 1;
  ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.scale(k, k); ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.lineJoin = 'round';
  for (const pass of [0, 1]) { let cx = -total / 2; for (const [g, fs, w] of runs) { ctx.font = `${wt} ${fs}px "${font}"`; if (pass === 0) { if (o.stroke) { ctx.lineWidth = o.sw || 6; ctx.strokeStyle = o.stroke; ctx.strokeText(g, cx, 0); } } else { ctx.fillStyle = o.fill || '#fff'; ctx.fillText(g, cx, 0); } cx += w; } }
  ctx.restore(); return total * k;
}

export function loop(ctx, x, y, r, rot = 0, col = '#eba63c', sq = 0.72) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1, sq);
  ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.arc(0, 0, r * 0.42, 0, TAU, true); ctx.fillStyle = col; ctx.fill('evenodd');
  ctx.lineWidth = Math.max(1.2, r * 0.2); ctx.strokeStyle = INK.color; ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.stroke(); ctx.lineWidth = Math.max(1, r * 0.14); ctx.beginPath(); ctx.arc(0, 0, r * 0.42, 0, TAU); ctx.stroke();
  ctx.strokeStyle = 'rgba(255,240,190,0.7)'; ctx.lineWidth = Math.max(1, r * 0.13); ctx.beginPath(); ctx.arc(0, 0, r * 0.72, Math.PI * 1.1, Math.PI * 1.6); ctx.stroke();
  ctx.restore();
}
function star(ctx, x, y, r, fill, rot = -Math.PI / 2) { ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = rot + i * Math.PI / 5, rr = i % 2 ? r * 0.44 : r; ctx.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); }
function bowlArt(ctx, x, y, w, loopCol, stripe) {
  const r = rng(Math.round(w * 7 + x)); for (let i = 0; i < 9; i++) loop(ctx, x + (r() - 0.5) * w * 0.74, y - 6 - r() * w * 0.16, w * 0.085, r() * 3, loopCol, 0.8);
  ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.quadraticCurveTo(x - w * 0.42, y + w * 0.4, x - w * 0.16, y + w * 0.4); ctx.lineTo(x + w * 0.16, y + w * 0.4); ctx.quadraticCurveTo(x + w * 0.42, y + w * 0.4, x + w / 2, y); ctx.closePath();
  ctx.fillStyle = '#fbf6ea'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = INK.color; ctx.lineJoin = 'round'; ctx.stroke();
  ctx.save(); ctx.clip(); ctx.fillStyle = stripe; ctx.fillRect(x - w / 2, y + w * 0.1, w, w * 0.09); ctx.fillStyle = 'rgba(40,40,90,0.16)'; ctx.fillRect(x + w * 0.16, y, w, w); ctx.restore();
}

// a cereal box in three-quarter view. Origin: bottom centre of the front face. art(ctx, w, h) paints the front.
export function box3(ctx, w, h, d, cols, art) {
  const k = 0.32; const front = poly([[-w / 2, -h], [w / 2, -h], [w / 2, 0], [-w / 2, 0]], 12);
  const sidef = poly([[w / 2, -h], [w / 2 + d, -h - d * k], [w / 2 + d, -d * k], [w / 2, 0]], 12);
  const top = poly([[-w / 2, -h], [-w / 2 + d, -h - d * k], [w / 2 + d, -h - d * k], [w / 2, -h]], 12);
  const F = W(front), S = W(sidef), T = W(top);
  group(ctx, [{ pts: T, fill: cols.top }, { pts: S, fill: cols.side }, { pts: F, fill: cols.front }], { w: 4.2 });
  ctx.save(); clipPts(ctx, F); art(ctx, w, h); ctx.restore();
  inkLine(ctx, W(line(w / 2, -h, w / 2, 0)), { w: 3.4, t0: 1, t1: 1 }); inkLine(ctx, W(line(-w / 2, -h, w / 2, -h)), { w: 3, t0: 1, t1: 1 });
}
export function plainBoxArt(ctx, w, h) { // the shop-bought box on the table: no words, no brand
  ctx.fillStyle = '#d9643d'; ctx.beginPath(); ctx.moveTo(-w / 2, -h * 0.62); ctx.quadraticCurveTo(-w * 0.1, -h * 0.78, w / 2, -h * 0.56); ctx.lineTo(w / 2, -h * 0.4); ctx.quadraticCurveTo(-w * 0.1, -h * 0.62, -w / 2, -h * 0.44); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#f6efd8'; ctx.beginPath(); ctx.ellipse(0, -h * 0.8, w * 0.28, h * 0.075, 0, 0, TAU); ctx.fill();
  bowlArt(ctx, 0, -h * 0.25, w * 0.62, '#eba63c', '#3d6fb5');
}
export function plainBox(ctx, x, y, s = 1, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); box3(ctx, 124, 184, 34, { front: '#ecdfb9', side: '#b9a482', top: '#f6edd0' }, plainBoxArt); ctx.restore();
}
function burst(ctx, cx, cy, R, n, col) { ctx.fillStyle = col; for (let i = 0; i < n; i++) { const a = i / n * TAU; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); ctx.lineTo(cx + Math.cos(a + TAU / n / 2) * R, cy + Math.sin(a + TAU / n / 2) * R); ctx.closePath(); ctx.fill(); } }
export function obamaArt(ctx, w, h) {
  burst(ctx, 0, -h * 0.5, h, 14, '#3f76d6');
  ctx.fillStyle = '#c8312c'; ctx.fillRect(-w / 2, -h * 0.085, w, h * 0.085); ctx.fillStyle = '#fbf6ea'; ctx.fillRect(-w / 2, -h * 0.1, w, h * 0.022);
  for (let i = -1; i <= 1; i++) star(ctx, i * w * 0.24, -h * 0.915 + Math.abs(i) * 6, w * 0.062, '#fbf6ea');
  label(ctx, 'OBAMA', 0, -h * 0.66, h * 0.215, { fill: '#fbf6ea', stroke: INK.color, sw: 9, maxW: w * 0.86 });
  label(ctx, "O's", 0, -h * 0.375, h * 0.3, { fill: '#ffd23c', stroke: INK.color, sw: 10, maxW: w * 0.8 });
  bowlArt(ctx, 0, -h * 0.255, w * 0.56, '#eba63c', '#c8312c');
}
export function mccainArt(ctx, w, h) {
  burst(ctx, 0, -h * 0.5, h, 14, '#dc5147');
  ctx.fillStyle = '#243f86'; ctx.fillRect(-w / 2, -h * 0.085, w, h * 0.085); ctx.fillStyle = '#fbf6ea'; ctx.fillRect(-w / 2, -h * 0.1, w, h * 0.022);
  // a captain's cap, no face under it
  const cy = -h * 0.87; ctx.fillStyle = '#fbf6ea'; ctx.beginPath(); ctx.ellipse(0, cy - 4, w * 0.2, h * 0.05, 0, Math.PI, TAU); ctx.lineTo(w * 0.17, cy + 6); ctx.lineTo(-w * 0.17, cy + 6); ctx.closePath(); ctx.fill(); ctx.lineWidth = 2.6; ctx.strokeStyle = INK.color; ctx.stroke();
  ctx.fillStyle = '#243f86'; ctx.beginPath(); ctx.moveTo(-w * 0.17, cy + 5); ctx.lineTo(w * 0.17, cy + 5); ctx.lineTo(w * 0.2, cy + 15); ctx.quadraticCurveTo(0, cy + 24, -w * 0.2, cy + 15); ctx.closePath(); ctx.fill(); ctx.stroke(); star(ctx, 0, cy - 4, w * 0.04, '#ffd23c');
  label(ctx, "CAP'N", 0, -h * 0.615, h * 0.17, { fill: '#fbf6ea', stroke: INK.color, sw: 8, maxW: w * 0.7 });
  label(ctx, "McCAIN'S", 0, -h * 0.4, h * 0.2, { fill: '#ffd23c', stroke: INK.color, sw: 8, maxW: w * 0.9 });
  bowlArt(ctx, 0, -h * 0.265, w * 0.56, '#c9793a', '#243f86');
}
export function heroBox(ctx, kind, x, y, s = 1, rot = 0, sx = 1, sy = 1) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * sx, s * sy);
  if (kind === 'obama') box3(ctx, 196, 268, 40, { front: '#2a5ec4', side: '#1c3d8a', top: '#6f9be8' }, obamaArt);
  else box3(ctx, 178, 240, 38, { front: '#cc3a30', side: '#8f2630', top: '#ec7a66' }, mccainArt);
  ctx.restore();
}

export function bowl(ctx, x, y, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // spoon behind
  const sp = W(capsule(26, -22, 78, -64, 4.5, 3.5)); group(ctx, [{ pts: sp, fill: '#cfd6dd' }], { w: 2.6 });
  const body = W(spline([[-52, -24], [-44, 10], [-22, 24], [22, 24], [44, 10], [52, -24], [0, -15]], true, 6));
  group(ctx, [{ pts: body, fill: '#f7f2e6', sh: '#b9c2d2' }], { w: 3.8, dx: -8, dy: -6 });
  const rim = W(ell(0, -24, 52, 13)); group(ctx, [{ pts: rim, fill: '#e8e0cf' }], { w: 3.2 });
  ctx.save(); clipPts(ctx, rim); ctx.fillStyle = '#fbf8ef'; ctx.fillRect(-60, -24, 120, 20); ctx.restore();
  ctx.save(); clipPts(ctx, body); ctx.fillStyle = '#3d6fb5'; ctx.fillRect(-60, -2, 120, 7); ctx.restore();
  ctx.restore();
}
export function mug(ctx, x, y, s = 1, col = '#3f8f88', sh = '#2b6470') {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const handle = W(ell(28, -30, 17, 20)); inkLine(ctx, handle, { closed: true, w: 11 }); inkLine(ctx, handle, { closed: true, w: 5, color: col, lightW: 0 });
  const body = W(spline([[-27, -60], [27, -60], [26, -8], [18, 0], [-18, 0], [-26, -8]], true, 6));
  group(ctx, [{ pts: body, fill: col, sh }], { w: 3.8, dx: -7, dy: -5 });
  group(ctx, [{ pts: W(ell(0, -60, 27, 8)), fill: '#2a1d28' }], { w: 3 });
  ctx.restore();
}
export function steam(ctx, x, y, t, s = 1, a = 0.3) {
  ctx.save(); ctx.lineCap = 'round';
  for (let k = 0; k < 3; k++) {
    const ph = (t * 0.28 + k / 3) % 1; const h = 120 * s * ph; const pts = [];
    for (let i = 0; i <= 10; i++) { const u = i / 10; pts.push([x + (k - 1) * 9 * s + Math.sin(u * 5 + t * 1.4 + k * 2.1) * 9 * s * (0.4 + u) + n1(t * 0.5 + k, 3) * 6, y - h - u * 46 * s]); }
    ctx.globalAlpha = a * Math.sin(ph * Math.PI); inkLine(ctx, pts, { w: 9 * s, color: '#f4efe6', t0: 0.1, t1: 0.1, vary: 0.2 });
  }
  ctx.restore(); ctx.globalAlpha = 1;
}

// rejection letter. Local centre origin. `flat` squashes it onto the table plane.
export function letter(ctx, x, y, rot, s = 1, sy = 1, seed = 1, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(1, sy); ctx.rotate(rot); ctx.scale(s, s);
  const w = 176, h = 124; const pts = W(poly([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], 12));
  group(ctx, [{ pts, fill: '#f6efdf', sh: '#cfc6c2' }], { w: 3.6, dx: 5, dy: -5 });
  ctx.save(); clipPts(ctx, pts);
  ctx.fillStyle = '#51618f'; ctx.fillRect(-w / 2 + 14, -h / 2 + 12, 46, 9);
  ctx.strokeStyle = 'rgba(70,72,110,0.5)'; ctx.lineWidth = 3; ctx.lineCap = 'round';
  for (let i = 0; i < 5; i++) { const yy = -h / 2 + 36 + i * 15; ctx.beginPath(); ctx.moveTo(-w / 2 + 14, yy); ctx.lineTo(w / 2 - 16 - hash(seed * 9 + i) * 50, yy); ctx.stroke(); }
  ctx.restore();
  if (!o.blank) {
    // the stamp
    ctx.save(); ctx.translate(18, 8); ctx.rotate(-0.2 + (hash(seed) - 0.5) * 0.2); ctx.globalAlpha = 0.93;
    ctx.strokeStyle = '#d2332b'; ctx.lineWidth = 6; ctx.lineJoin = 'round'; trace(ctx, rrect(-58, -37, 116, 74, 9)); ctx.stroke();
    label(ctx, 'NO', 0, 27, 76, { fill: '#d2332b' }); ctx.restore();
  }
  ctx.restore();
}

export function wallet(ctx, x, y, rot, a, s = 1, mode = 'tent') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  const C1 = '#8a5234', C2 = '#5f3528', IN = '#d6b07a';
  if (mode === 'book') { // held open like a book, seen from the back: plain leather, one fold
    const pts = W(spline([[-70, -40], [0, -44], [70, -40], [74, 38], [0, 42], [-74, 38]], true, 7));
    group(ctx, [{ pts, fill: C1, sh: C2 }], { w: 4, dx: 7, dy: -7 }); inkLine(ctx, W(line(0, -42, 0, 40)), { w: 3 });
    ctx.setLineDash([6, 6]); ctx.strokeStyle = 'rgba(240,200,150,0.55)'; ctx.lineWidth = 2; trace(ctx, spline([[-62, -32], [0, -36], [62, -32], [65, 30], [0, 34], [-65, 30]], true, 7)); ctx.stroke(); ctx.setLineDash([]);
  } else { // upside down, open like a tent: empty lining, nothing inside
    const L = 78; const lx = -Math.sin(a) * L, ly = Math.cos(a) * L;
    const inner = W(poly([[0, 0], [lx + 6, ly - 2], [-lx - 6, ly - 2]], 10)); group(ctx, [{ pts: inner, fill: IN }], { w: 3 });
    ctx.save(); clipPts(ctx, inner); ctx.strokeStyle = 'rgba(120,80,50,0.7)'; ctx.lineWidth = 2.4; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.moveTo(lx * i / 4, ly * i / 4 + 4); ctx.lineTo(-lx * i / 4, ly * i / 4 + 4); ctx.stroke(); } ctx.fillStyle = 'rgba(60,30,40,0.3)'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(lx * 0.6, ly * 0.6); ctx.lineTo(-lx * 0.6, ly * 0.6); ctx.fill(); ctx.restore();
    const fl = (sg) => W(capsule(0, 0, sg * lx, ly, 9, 8));
    group(ctx, [{ pts: fl(1), fill: C1, sh: C2 }, { pts: fl(-1), fill: C1, sh: C2 }, { pts: W(ell(0, -2, 13, 10)), fill: C1 }], { w: 3.8, dx: 5, dy: -5 });
  }
  ctx.restore();
}
export function pencil(ctx, x, y, ang, s = 1) { // tip at (x, y), body extends along ang
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s);
  const body = W(poly([[16, -6.5], [104, -6.5], [104, 6.5], [16, 6.5]], 12)), tip = W(poly([[0, 0], [16, -6.5], [16, 6.5]], 6)), er = W(rrect(104, -6.5, 20, 13, 4));
  group(ctx, [{ pts: tip, fill: '#f0d2a0' }, { pts: er, fill: '#ef8f8f' }, { pts: body, fill: '#f3c22f', sh: '#c98f25' }], { w: 2.8, dx: 0, dy: -4 });
  fillPts(ctx, poly([[0, 0], [6, -2.4], [6, 2.4]]), INK.color); ctx.fillStyle = '#b9bfc8'; ctx.fillRect(100, -6.5, 6, 13);
  ctx.restore();
}

// the sketch: a cereal box in pencil, drawn stroke by stroke as prog goes 0..1. Local centre origin, 230 x 300.
const SKETCH = [
  () => poly([[-58, -96], [42, -96], [42, 88], [-58, 88]], 9).concat([[-58, -96]]),
  () => [[42, -96], [72, -112], [72, 70], [42, 88]],
  () => [[-58, -96], [-28, -112], [72, -112]],
  () => ell(-8, -24, 34, 38, 0, -1.4, TAU - 1.2),
  () => quad(-44, 34, -8, 76, 28, 34).concat([[-44, 34]]),
  () => ell(-22, 28, 9, 6).concat(ell(-2, 24, 9, 6), ell(12, 30, 9, 6)),
  () => [[-84, -120], [-100, -138]], () => [[-96, -84], [-116, -90]], () => [[98, -126], [112, -144]], () => [[104, -78], [124, -84]],
];
export function sketchPaper(ctx, x, y, rot, s, sy, prog, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(1, sy); ctx.rotate(rot); ctx.scale(s, s);
  const w = 250, h = 310; const pts = W(poly([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], 14));
  group(ctx, [{ pts, fill: '#f8f1e0', sh: '#d6ccc4' }], { w: 3.8, dx: 6, dy: -6 });
  const n = SKETCH.length; const lw = o.lw || 4;
  for (let i = 0; i < n; i++) {
    const u = clamp(prog * n - i); if (u <= 0) break; let p = SKETCH[i](); if (p.length < 6) p = line(p[0][0], p[0][1], p[1][0], p[1][1], 6); else p = spline(p, false, 6);
    const m = Math.max(2, Math.round(p.length * u)); inkLine(ctx, W(p.slice(0, m), 2.2), { w: lw, color: '#39345a', vary: 0.45, t0: 0.5, t1: 0.3, seed: i });
  }
  ctx.restore();
}

// price tag on a string. (ax, ay) is where the string is tied off, far above the frame.
export function tag(ctx, ax, ay, len, a1, a2, s = 1) {
  const hx = ax + Math.sin(a1) * len, hy = ay + Math.cos(a1) * len;
  inkLine(ctx, line(ax, ay, hx, hy, 30), { w: 3.2, t0: 1, t1: 1, vary: 0.1, color: '#3a2c36' });
  ctx.save(); ctx.translate(hx, hy); ctx.rotate(-a1 - a2); ctx.scale(s, s);
  const w = 168, h = 196; const pts = W(poly([[-w / 2 + 34, -20], [w / 2 - 34, -20], [w / 2, 22], [w / 2, h - 20], [-w / 2, h - 20], [-w / 2, 22]], 12));
  group(ctx, [{ pts, fill: '#f6e7c1', sh: '#d9b98a' }], { w: 4.6, dx: -7, dy: -7 });
  group(ctx, [{ pts: W(ell(0, 4, 11, 11)), fill: '#3a2c36' }], { w: 3.4, ink: '#b9643c' });
  ctx.strokeStyle = 'rgba(190,100,60,0.55)'; ctx.lineWidth = 2.4; ctx.setLineDash([7, 6]); trace(ctx, poly([[-w / 2 + 38, -9], [w / 2 - 38, -9], [w / 2 - 11, 26], [w / 2 - 11, h - 31], [-w / 2 + 11, h - 31], [-w / 2 + 11, 26]])); ctx.stroke(); ctx.setLineDash([]);
  label(ctx, '$40', 0, 136, 108, { fill: '#d2332b', stroke: INK.color, sw: 9, maxW: w * 0.82 });
  ctx.restore();
}

export function chair(ctx, x, y, w, h, col = '#4a3348', sh = '#2f2238') { // back rest, seen from the front. (x, y): centre of the top rail
  const posts = [W(rrect(x - w / 2, y - 6, 16, h, 6)), W(rrect(x + w / 2 - 16, y - 6, 16, h, 6))];
  const rail = W(spline([[x - w / 2 - 4, y + 6], [x - w / 2 + 6, y - 14], [x, y - 20], [x + w / 2 - 6, y - 14], [x + w / 2 + 4, y + 6], [x + w / 2 - 4, y + 26], [x, y + 20], [x - w / 2 + 4, y + 26]], true, 8));
  const sl = []; for (let i = -1; i <= 1; i++) sl.push({ pts: W(rrect(x + i * w * 0.24 - 7, y + 10, 14, h - 20, 4)), fill: sh });
  group(ctx, [...sl, { pts: posts[0], fill: col }, { pts: posts[1], fill: col }, { pts: rail, fill: col, sh }], { w: 3.6, dx: 5, dy: -5, ink: '#1a1430' });
}

// ---------------------------------------------------------------- the TV: an election night broadcast, no people shown
export function tvFlicker(t) { const k = Math.floor(t * 30 / 3); const a = hash(k * 1.7), b = hash(Math.floor(t * 30 / 11) * 3.1); return 0.62 + 0.26 * a + 0.12 * b + (hash(k * 5.3) > 0.9 ? 0.2 : 0); }
export function broadcast(ctx, w, h, t, o = {}) { // paints into (0,0)-(w,h)
  const g = ctx.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#2046a0'); g.addColorStop(1, '#5f93ea'); ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
  ctx.save(); ctx.globalAlpha = 0.16; ctx.fillStyle = '#ffffff'; for (let i = 0; i < 7; i++) { const a = -1.2 + i * 0.4 + Math.sin(t * 0.5 + i) * 0.03; ctx.beginPath(); ctx.moveTo(w / 2, h * 0.5); ctx.lineTo(w / 2 + Math.cos(a) * w, h * 0.5 + Math.sin(a) * w); ctx.lineTo(w / 2 + Math.cos(a + 0.16) * w, h * 0.5 + Math.sin(a + 0.16) * w); ctx.fill(); } ctx.restore();
  // bunting
  const nb = 5, bw = w / nb; for (let i = 0; i < nb; i++) { const cx = bw * (i + 0.5); for (const [r, c] of [[1, '#d2362e'], [0.7, '#fbf6ea'], [0.4, '#2848a4']]) { ctx.fillStyle = c; ctx.beginPath(); ctx.ellipse(cx, 0, bw * 0.5 * r, h * 0.2 * r, 0, 0, Math.PI); ctx.fill(); } }
  // flags, waving on ones
  for (const sg of [-1, 1]) {
    const px = w / 2 + sg * w * 0.31, py = h * 0.24; ctx.fillStyle = '#e8d48a'; ctx.fillRect(px - 1.5, py, 3, h * 0.5);
    const fw = w * 0.17, fh = h * 0.2; ctx.save(); ctx.translate(px, py + 2);
    for (let s = 0; s < 5; s++) { ctx.fillStyle = s % 2 ? '#fbf6ea' : '#d2362e'; ctx.beginPath(); for (let i = 0; i <= 8; i++) { const u = i / 8; ctx.lineTo(sg * u * fw, s * fh / 5 + Math.sin(u * 5 - t * 5 + sg) * 2.4 * u + u * 3); } for (let i = 8; i >= 0; i--) { const u = i / 8; ctx.lineTo(sg * u * fw, (s + 1) * fh / 5 + Math.sin(u * 5 - t * 5 + sg) * 2.4 * u + u * 3); } ctx.fill(); }
    ctx.fillStyle = '#2848a4'; ctx.fillRect(sg > 0 ? 0 : -fw * 0.45, 0, fw * 0.45, fh * 0.52); ctx.restore();
  }
  // podium with two microphones, nobody behind it
  const px = w / 2, pb = h * 0.84; ctx.fillStyle = '#6e4630'; ctx.beginPath(); ctx.moveTo(px - w * 0.1, h * 0.5); ctx.lineTo(px + w * 0.1, h * 0.5); ctx.lineTo(px + w * 0.08, pb); ctx.lineTo(px - w * 0.08, pb); ctx.fill();
  ctx.fillStyle = '#8f5f3e'; ctx.fillRect(px - w * 0.12, h * 0.47, w * 0.24, h * 0.05); star(ctx, px, h * 0.66, w * 0.035, '#fbf6ea');
  ctx.strokeStyle = '#1c1533'; ctx.lineWidth = Math.max(1.5, w * 0.008); ctx.lineCap = 'round'; for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(px + sg * w * 0.03, h * 0.47); ctx.lineTo(px + sg * w * 0.045, h * 0.37); ctx.stroke(); ctx.fillStyle = '#1c1533'; ctx.beginPath(); ctx.ellipse(px + sg * w * 0.047, h * 0.355, w * 0.014, w * 0.02, sg * 0.2, 0, TAU); ctx.fill(); }
  // crowd: heads and blank signs, bobbing; camera flashes
  ctx.fillStyle = '#16204e'; ctx.beginPath(); ctx.moveTo(0, h); for (let i = 0; i <= 24; i++) { const x = i / 24 * w; const bob = Math.sin(t * 3 + i * 1.9) * 1.5; ctx.lineTo(x - w / 48, h * 0.86 + bob + hash(i) * h * 0.04); ctx.arc(x, h * 0.86 + bob + hash(i) * h * 0.04, w / 52, Math.PI, 0); } ctx.lineTo(w, h); ctx.fill();
  for (let i = 0; i < 4; i++) { const x = w * (0.1 + i * 0.27), y = h * 0.74 + Math.sin(t * 2.4 + i * 2) * 3; ctx.fillStyle = '#16204e'; ctx.fillRect(x + w * 0.028, y, 2, h * 0.14); ctx.fillStyle = i % 2 ? '#d2362e' : '#fbf6ea'; ctx.fillRect(x, y - h * 0.05, w * 0.06, h * 0.07); }
  const fk = Math.floor(t * 30 / 2); for (let i = 0; i < 2; i++) if (hash(fk * 3.3 + i) > 0.72) { const x = hash(fk + i * 7) * w, y = h * (0.84 + hash(fk * 2 + i) * 0.1); ctx.fillStyle = 'rgba(255,255,255,0.95)'; star(ctx, x, y, w * 0.03, 'rgba(255,255,255,0.95)', hash(fk) * 3); }
  // lower third: slides in on its cue
  const k = o.banner ?? 1; if (k > 0) { const bh = h * 0.17, by = h * 0.8; const bx = -w * (1 - k); ctx.fillStyle = '#c62f2a'; ctx.fillRect(bx, by, w * 0.86, bh); ctx.fillStyle = '#fbf6ea'; ctx.fillRect(bx, by - h * 0.018, w * 0.86, h * 0.018); ctx.fillStyle = '#16204e'; ctx.fillRect(bx + w * 0.86, by, w * 0.14, bh);
    ctx.save(); ctx.beginPath(); ctx.rect(0, by, w, bh); ctx.clip(); label(ctx, 'ELECTION 2008', bx + w * 0.43, by + bh * 0.78, bh * 0.78, { font: 'Oswald', weight: 700, fill: '#fbf6ea', maxW: w * 0.78 }); ctx.restore(); }
  // tube: scanlines, roll bar, glass
  ctx.fillStyle = 'rgba(10,14,40,0.2)'; const sl = Math.max(2, h / 46); for (let y = 0; y < h; y += sl * 2) ctx.fillRect(0, y, w, sl * 0.8);
  const ry = ((t * 0.21) % 1) * h * 1.4 - h * 0.2; const rg = ctx.createLinearGradient(0, ry, 0, ry + h * 0.2); rg.addColorStop(0, 'rgba(255,255,255,0)'); rg.addColorStop(0.5, 'rgba(255,255,255,0.1)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = rg; ctx.fillRect(0, ry, w, h * 0.2);
  const fl = tvFlicker(t); ctx.fillStyle = fl > 0.86 ? `rgba(255,255,255,${(fl - 0.86) * 0.9})` : `rgba(8,10,40,${(0.86 - fl) * 0.5})`; ctx.fillRect(0, 0, w, h);
}
export function tv(ctx, x, y, w, t, o = {}) { // (x, y): top left of the set; w wide
  const h = w * 0.8; ctx.save(); ctx.translate(x, y);
  // rabbit ears
  inkLine(ctx, W(line(w * 0.46, 4, w * 0.2, -h * 0.34)), { w: 4.4, t0: 1, t1: 0.6 }); inkLine(ctx, W(line(w * 0.54, 4, w * 0.84, -h * 0.4)), { w: 4.4, t0: 1, t1: 0.6 });
  const body = W(rrect(0, 0, w, h, w * 0.07)); group(ctx, [{ pts: W(ell(w * 0.5, 2, w * 0.09, h * 0.05)), fill: '#55495c' }, { pts: body, fill: '#6a5a66', sh: '#42384c' }], { w: 4.4, dx: -8, dy: -8 });
  const sx = w * 0.07, sy = h * 0.09, sw = w * 0.68, sh = h * 0.76; const scr = rrect(sx, sy, sw, sh, w * 0.06);
  inkLine(ctx, W(scr), { closed: true, w: 7, lightW: 0 });
  ctx.save(); clipPts(ctx, scr); ctx.translate(sx, sy); broadcast(ctx, sw, sh, t, o);
  const vg = ctx.createRadialGradient(sw / 2, sh / 2, sh * 0.3, sw / 2, sh / 2, sw * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(6,8,30,0.55)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, sw, sh);
  ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.beginPath(); ctx.ellipse(sw * 0.24, sh * 0.16, sw * 0.2, sh * 0.07, -0.3, 0, TAU); ctx.fill(); ctx.restore();
  // knobs and speaker
  for (let i = 0; i < 2; i++) group(ctx, [{ pts: W(ell(w * 0.875, h * (0.22 + i * 0.2), w * 0.045, w * 0.045)), fill: '#c9b89a', sh: '#8f7f7a' }], { w: 2.8, dx: -3, dy: -3 });
  ctx.strokeStyle = '#2a2236'; ctx.lineWidth = 2.4; ctx.lineCap = 'round'; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(w * 0.83, h * (0.62 + i * 0.06)); ctx.lineTo(w * 0.92, h * (0.62 + i * 0.06)); ctx.stroke(); }
  ctx.restore();
  return { sx: x + sx + sw / 2, sy: y + sy + sh / 2 };
}

// ---------------------------------------------------------------- the hanging lamp
export function lamp(ctx, x, y0, len, ang, s = 1, on = 1) { // pivot (x, y0), swings by ang
  ctx.save(); ctx.translate(x, y0); ctx.rotate(ang);
  inkLine(ctx, line(0, 0, 0, len - 40 * s, 40), { w: 4 * s, t0: 1, t1: 1, vary: 0.05 });
  ctx.translate(0, len); ctx.scale(s, s);
  // bulb glow under the shade
  ctx.fillStyle = mixc('#fff3c4', '#b9b3a0', 1 - on); ctx.beginPath(); ctx.ellipse(0, 46, 22, 20, 0, 0, TAU); ctx.fill();
  const shade = W(spline([[-22, -44], [22, -44], [50, -8], [96, 40], [92, 52], [-92, 52], [-96, 40], [-50, -8]], true, 7));
  const cap = W(rrect(-15, -62, 30, 22, 6));
  group(ctx, [{ pts: cap, fill: '#3a2c36' }, { pts: shade, fill: '#dc5a3e', sh: '#a23a3c' }], { w: 4.4, dx: -9, dy: -6 });
  ctx.save(); clipPts(ctx, shade); ctx.fillStyle = 'rgba(255,232,170,0.5)'; ctx.beginPath(); ctx.ellipse(-30, 6, 9, 40, 0.55, 0, TAU); ctx.fill(); ctx.fillStyle = '#f3e2b4'; ctx.fillRect(-100, 43, 200, 12); ctx.restore();
  inkLine(ctx, W(line(-93, 43, 93, 43)), { w: 2.6, t0: 1, t1: 1 });
  ctx.restore();
}
