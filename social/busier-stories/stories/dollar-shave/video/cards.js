// cards.js: the period title cards (an Art Deco frame: stepped crest, sunburst, corner fans, fluted pilasters, a scalloped
// fan floor) and the Busier lockup. The frame is painted once; the words are set live, in real fonts, each one landing on
// the word the narrator says. The lockup is drawn after the film pass, so it stays crisp and modern-clean.
import { S, TAU, clamp, lerp, P, INK, WHITE, rrect, poly, seg, ell, line, shape } from './ink.js';
import { paperTexture, rgba } from './sets.js';

export const CARD = { cx: 480, x0: 132, x1: 828, y0: 420, y1: 1220 };
const PI = Math.PI;

function stepped(c, x0, y0, x1, y1, st) { // a rectangle with stepped (ziggurat) corners
  const p = new Path2D(); p.moveTo(x0 + st * 2, y0); p.lineTo(x1 - st * 2, y0); p.lineTo(x1 - st * 2, y0 + st); p.lineTo(x1 - st, y0 + st); p.lineTo(x1 - st, y0 + st * 2); p.lineTo(x1, y0 + st * 2);
  p.lineTo(x1, y1 - st * 2); p.lineTo(x1 - st, y1 - st * 2); p.lineTo(x1 - st, y1 - st); p.lineTo(x1 - st * 2, y1 - st); p.lineTo(x1 - st * 2, y1);
  p.lineTo(x0 + st * 2, y1); p.lineTo(x0 + st * 2, y1 - st); p.lineTo(x0 + st, y1 - st); p.lineTo(x0 + st, y1 - st * 2); p.lineTo(x0, y1 - st * 2);
  p.lineTo(x0, y0 + st * 2); p.lineTo(x0 + st, y0 + st * 2); p.lineTo(x0 + st, y0 + st); p.lineTo(x0 + st * 2, y0 + st); p.closePath(); return p;
}
function fan(c, x, y, r, a0, a1, n, col, col2) { for (let k = 0; k < n; k++) { const a = a0 + (a1 - a0) * k / n, b = a0 + (a1 - a0) * (k + 0.5) / n; c.fillStyle = k % 2 ? col2 : col; c.beginPath(); c.moveTo(x, y); c.arc(x, y, r, a, b + (a1 - a0) / n * 0.5); c.closePath(); c.fill(); } }

// the frame, painted once into a transparent layer the size of the world (1080 x 1920); panel: 'cream' or 'night'
export function makeCard(k, panel = 'cream') {
  const cv = new OffscreenCanvas(Math.ceil(1080 * k), Math.ceil(1920 * k)); const c = cv.getContext('2d'); c.scale(k, k);
  const { cx, x0, x1, y0, y1 } = CARD; const gold = P.gold, goldL = P.ochreL;
  // fluted pilasters at both edges
  for (const [px, pw] of [[0, 92], [868, 212]]) { c.fillStyle = P.tealD; c.fillRect(px, 0, pw, 1320); for (let x = px + 14; x < px + pw - 8; x += 22) { c.fillStyle = rgba(gold, 0.55); c.fillRect(x, 60, 6, 1200); } c.fillStyle = gold; c.fillRect(px, 1250, pw, 14); }
  // the floor: rows of scalloped fans (fills everything under the card, the caption band included)
  c.fillStyle = P.tealK; c.fillRect(0, 1300, 1080, 620);
  for (let row = 0, y = 1330; y < 2000; row++, y += 70) for (let x = (row % 2) * 70 - 70; x < 1160; x += 140) { c.fillStyle = row % 2 ? P.tealD : '#1a3633'; c.beginPath(); c.arc(x, y + 70, 70, PI, 0); c.closePath(); c.fill(); c.strokeStyle = rgba(gold, 0.7); c.lineWidth = 3; for (const r of [70, 50, 30]) { c.beginPath(); c.arc(x, y + 70, r, PI, 0); c.stroke(); } }
  // the plinth under the panel
  c.fillStyle = gold; c.fillRect(x0 - 40, y1 + 20, x1 - x0 + 80, 26); c.fillStyle = P.tealD; c.fillRect(x0 - 70, y1 + 46, x1 - x0 + 140, 40); c.fillStyle = gold; c.fillRect(x0 - 70, y1 + 86, x1 - x0 + 140, 10);
  c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(x0 - 40, y1 + 20, x1 - x0 + 80, 26); c.strokeRect(x0 - 70, y1 + 46, x1 - x0 + 140, 50);
  // the crest: a stepped ziggurat with a half sunburst
  const crest = new Path2D(); crest.moveTo(cx - 230, y0 + 4); crest.lineTo(cx - 230, y0 - 30); crest.lineTo(cx - 170, y0 - 30); crest.lineTo(cx - 170, y0 - 66); crest.lineTo(cx + 170, y0 - 66); crest.lineTo(cx + 170, y0 - 30); crest.lineTo(cx + 230, y0 - 30); crest.lineTo(cx + 230, y0 + 4); crest.closePath();
  c.fillStyle = P.tealD; c.fill(crest); c.strokeStyle = INK; c.lineWidth = 5; c.stroke(crest);
  c.save(); c.beginPath(); c.arc(cx, y0 - 60, 150, PI, 0); c.closePath(); c.fillStyle = P.tealD; c.fill(); c.clip(); fan(c, cx, y0 - 60, 150, PI, TAU, 18, gold, goldL); c.restore();
  c.beginPath(); c.arc(cx, y0 - 60, 150, PI, 0); c.closePath(); c.strokeStyle = INK; c.lineWidth = 5; c.stroke();
  c.beginPath(); c.arc(cx, y0 - 60, 44, PI, 0); c.closePath(); c.fillStyle = P.coral; c.fill(); c.stroke();
  // the panel
  const pnl = stepped(c, x0, y0, x1, y1, 22);
  c.fillStyle = INK; c.save(); c.translate(10, 14); c.fill(pnl); c.restore();
  c.fillStyle = panel === 'night' ? P.tealK : P.cream; c.fill(pnl);
  c.save(); c.clip(pnl); const g = c.createRadialGradient(cx, (y0 + y1) / 2, 50, cx, (y0 + y1) / 2, 560); g.addColorStop(0, 'rgba(255,250,235,0.5)'); g.addColorStop(1, 'rgba(120,80,40,0.18)'); c.fillStyle = g; c.fillRect(x0, y0, x1 - x0, y1 - y0); c.restore();
  c.strokeStyle = INK; c.lineWidth = 6; c.stroke(pnl);
  c.strokeStyle = gold; c.lineWidth = 6; c.stroke(stepped(c, x0 + 22, y0 + 22, x1 - 22, y1 - 22, 18));
  c.lineWidth = 2.5; c.stroke(stepped(c, x0 + 36, y0 + 36, x1 - 36, y1 - 36, 14));
  // corner fans inside the rules
  for (const [fx, fy, a0] of [[x0 + 36, y0 + 36, 0], [x1 - 36, y0 + 36, PI / 2], [x1 - 36, y1 - 36, PI], [x0 + 36, y1 - 36, PI * 1.5]]) { c.save(); fan(c, fx, fy, 70, a0, a0 + PI / 2, 6, rgba(gold, 0.85), rgba(goldL, 0.85)); c.strokeStyle = INK; c.lineWidth = 3; c.beginPath(); c.arc(fx, fy, 70, a0, a0 + PI / 2); c.stroke(); c.restore(); }
  // chevrons at the middle of each side
  for (const sx of [x0 + 20, x1 - 20]) for (let k = 0; k < 3; k++) { const yy = (y0 + y1) / 2 - 30 + k * 30; c.strokeStyle = gold; c.lineWidth = 5; c.beginPath(); c.moveTo(sx - 10 * Math.sign(cx - sx), yy - 12); c.lineTo(sx + 6 * Math.sign(cx - sx), yy); c.lineTo(sx - 10 * Math.sign(cx - sx), yy + 12); c.stroke(); }
  // paper tooth on the painted parts only (multiply would also fill the transparent ones)
  const tx = new OffscreenCanvas(cv.width, cv.height), tc = tx.getContext('2d'); tc.drawImage(cv, 0, 0); paperTexture(tc, cv.width, cv.height, 0.6);
  tc.globalCompositeOperation = 'destination-in'; tc.drawImage(cv, 0, 0);
  return { cv: tx, k };
}
// the rays behind the frame, turning slowly (drawn live; the frame layer covers the middle)
export function rays(c, t, cx = 480, cy = 820, a = 1) {
  c.save(); c.fillStyle = P.tealK; c.fillRect(-40, -40, 1160, 2000); c.translate(cx, cy); c.rotate(t * 0.05);
  for (let k = 0; k < 32; k++) { c.fillStyle = k % 2 ? rgba(P.tealD, a) : rgba('#2b5a52', a); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 2400, k * TAU / 32, (k + 1) * TAU / 32); c.closePath(); c.fill(); }
  c.restore();
}
export function drawCard(c, L, dx = 0, dy = 0) { c.drawImage(L.cv, dx, dy, 1080, 1920); }

// set one word or line, landing: u = time since its word (s); it drops in from above, squashes on the panel, settles
export function landWord(c, text, x, y, font, col, u, o = {}) {
  if (u < -0.08) return 0;
  const k = clamp((u + 0.08) / 0.16); const e = 1 - Math.pow(1 - k, 3);
  let sy = 1, sx = 1, dy = (1 - e) * -60;
  const d = u - 0.08; if (d > 0 && d < 0.2) { const w = Math.sin(d / 0.2 * PI) * Math.exp(-d * 8); sy = 1 - 0.18 * w; sx = 1 + 0.12 * w; }
  c.save(); c.translate(x, y + dy); c.rotate(o.rot || 0); c.scale(sx * (o.s || 1), sy * (o.s || 1)); c.globalAlpha = clamp(k * 1.6);
  c.font = font; c.textAlign = o.align || 'center'; c.textBaseline = 'alphabetic';
  if (o.shadow !== false) { c.fillStyle = rgba(P.ink, 0.22); c.fillText(text, 5, 6); }
  if (o.stroke) { c.lineJoin = 'round'; c.strokeStyle = o.stroke; c.lineWidth = o.sw || 8; c.strokeText(text, 0, 0); }
  c.fillStyle = col; c.fillText(text, 0, 0);
  c.restore(); return 1;
}
export function fitFont(c, text, weight, family, size, maxW) { c.font = `${weight} ${size}px "${family}"`; const w = c.measureText(text).width; if (w > maxW) size = Math.floor(size * maxW / w); return `${weight} ${size}px "${family}"`; }

// ---------------------------------------------------------------- the Busier lockup (vector, crisp, after the film pass)
// x, y: centre of the lockup group (world units). s: overall scale. life: seconds since it landed.
export function lockup(c, x, y, s, life) {
  const D = 132, sw = D * 0.18, r = (D - sw) / 2; // ring: outer diameter D, stroke 18% of it
  c.save(); c.translate(x, y); c.scale(s, s);
  c.font = '600 132px "Instrument Sans"'; const ww = c.measureText('Busier').width; const gap = 34; const totalW = D + gap + ww; const left = -totalW / 2;
  const mx = left + D / 2, my = -48;
  c.lineWidth = sw; c.strokeStyle = '#2f7df6'; c.beginPath(); c.arc(mx, my, r, 0, TAU); c.stroke();
  const na = -PI / 4 + 0.0 * life; const nr = sw * 0.78 + 1.2 * Math.sin(life * 3.2);
  c.fillStyle = '#79b4ff'; c.beginPath(); c.arc(mx + Math.cos(na) * r, my + Math.sin(na) * r, nr, 0, TAU); c.fill();
  c.fillStyle = '#16120f'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('Busier', left + D + gap, my + 6);
  c.textAlign = 'center'; c.font = '500 50px "Instrument Sans"'; c.fillStyle = '#3a332c'; c.fillText('More booked customers.', 0, 92);
  c.font = '600 54px "Instrument Sans"'; c.fillStyle = '#2f7df6'; c.fillText('busier.ca', 0, 178);
  c.restore();
}
