// cards.js: the lesson card (period stationery on velvet, painted once), the word landing and the Busier lockup (copied
// from stories/dollar-shave/video/cards.js; the card is new). Words are set live, in real fonts, each one landing on the
// word the narrator says. The lockup is drawn after the film pass, so it stays crisp and modern-clean.
import { S, TAU, clamp, lerp, P, INK, WHITE, rrect, poly, seg, ell, line, shape } from './ink.js';
import { paperTexture, rgba } from './sets.js';

export const CARD = { cx: 480, x0: 120, x1: 840, y0: 270, y1: 1250 };
const PI = Math.PI;

// the card: period stationery (a cream card, a fine black rule, corner flourishes) on a velvet ground, painted once
export function makeCard(k, ground = '#3a1612', rule = true) {
  const cv = new OffscreenCanvas(Math.ceil(1080 * k), Math.ceil(1920 * k)); const c = cv.getContext('2d'); c.scale(k, k);
  const { x0, x1, y0, y1 } = CARD;
  // velvet: vertical folds
  c.fillStyle = ground; c.fillRect(0, 0, 1080, 1920);
  for (let x = -40; x < 1120; x += 90) { const g = c.createLinearGradient(x, 0, x + 90, 0); g.addColorStop(0, 'rgba(0,0,0,0.28)'); g.addColorStop(0.45, 'rgba(255,230,200,0.10)'); g.addColorStop(1, 'rgba(0,0,0,0.28)'); c.fillStyle = g; c.fillRect(x, 0, 90, 1920); }
  // the table edge under the card (fills the caption band with wood grain)
  c.fillStyle = P.woodD; c.fillRect(0, 1320, 1080, 600); c.fillStyle = P.wood; c.fillRect(0, 1320, 1080, 26);
  for (let y = 1360; y < 1920; y += 22) { c.strokeStyle = 'rgba(0,0,0,0.12)'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(300, y + 8, 700, y - 8, 1080, y + 4); c.stroke(); }
  // the card and its shadow
  c.fillStyle = 'rgba(0,0,0,0.45)'; c.fillRect(x0 + 14, y0 + 18, x1 - x0, y1 - y0);
  c.fillStyle = P.cream; c.fillRect(x0, y0, x1 - x0, y1 - y0);
  const g = c.createRadialGradient((x0 + x1) / 2, (y0 + y1) / 2, 60, (x0 + x1) / 2, (y0 + y1) / 2, 640); g.addColorStop(0, 'rgba(255,252,240,0.5)'); g.addColorStop(1, 'rgba(120,80,40,0.2)'); c.fillStyle = g; c.fillRect(x0, y0, x1 - x0, y1 - y0);
  c.strokeStyle = INK; c.lineWidth = 3; c.strokeRect(x0 + 26, y0 + 26, x1 - x0 - 52, y1 - y0 - 52); c.lineWidth = 1.2; c.strokeRect(x0 + 36, y0 + 36, x1 - x0 - 72, y1 - y0 - 72);
  // corner flourishes: a small scroll in each corner
  for (const [cx, cy, sx, sy] of [[x0 + 36, y0 + 36, 1, 1], [x1 - 36, y0 + 36, -1, 1], [x0 + 36, y1 - 36, 1, -1], [x1 - 36, y1 - 36, -1, -1]]) {
    c.save(); c.translate(cx, cy); c.scale(sx, sy); c.strokeStyle = INK; c.lineWidth = 2.4;
    c.beginPath(); c.moveTo(0, 70); c.bezierCurveTo(0, 20, 20, 0, 70, 0); c.stroke(); c.beginPath(); c.arc(24, 24, 10, 0, TAU); c.stroke();
    c.beginPath(); c.moveTo(10, 50); c.quadraticCurveTo(30, 30, 50, 10); c.stroke(); c.restore();
  }
  // a fine rule under the heading
  if (rule) { c.strokeStyle = INK; c.lineWidth = 1.6; c.beginPath(); c.moveTo(CARD.cx - 120, 420); c.lineTo(CARD.cx + 120, 420); c.stroke(); c.fillStyle = INK; c.beginPath(); c.arc(CARD.cx, 420, 5, 0, TAU); c.fill(); }
  const tx = new OffscreenCanvas(cv.width, cv.height), tc = tx.getContext('2d'); tc.drawImage(cv, 0, 0); paperTexture(tc, cv.width, cv.height, 0.5);
  return { cv: tx, k };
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
