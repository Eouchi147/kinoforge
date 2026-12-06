// cards.js: the silent-era intertitles (a black card, a fine white double rule, curling corner flourishes, a faint
// hand-printed texture) and the Busier lockup. The card is painted once; the words are set live in real fonts, each one
// landing on the word the narrator says. The lockup is drawn after the film pass, crisp. landWord, fitFont and lockup
// are copied from stories/dollar-shave/video/cards.js.
import { S, TAU, clamp, lerp, P, INK, WHITE, rrect, poly, seg, ell, line, shape } from './ink.js';
import { paperTexture, rgba } from './sets.js';

export const CARD = { cx: 480, x0: 104, x1: 856, y0: 300, y1: 1290 };
const PI = Math.PI;

function curl(c, x, y, sx, sy, s) { // a corner flourish: a scroll that curls in on itself, and a leaf
  c.save(); c.translate(x, y); c.scale(sx * s, sy * s); c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(60, 0, 110, 20, 120, 70); c.bezierCurveTo(126, 104, 96, 120, 78, 104); c.bezierCurveTo(64, 92, 74, 72, 92, 78); c.stroke();
  c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(0, 60, 20, 110, 70, 120); c.bezierCurveTo(104, 126, 120, 96, 104, 78); c.stroke();
  c.beginPath(); c.moveTo(18, 18); c.quadraticCurveTo(52, 30, 40, 54); c.quadraticCurveTo(28, 40, 18, 18); c.fill(); c.restore();
}
// the card, painted once into a world-sized layer (1080 x 1920). tone: 'black' (white words) or 'silver' (a light panel)
export function makeCard(k, tone = 'black') {
  const cv = new OffscreenCanvas(Math.ceil(1080 * k), Math.ceil(1920 * k)); const c = cv.getContext('2d'); c.scale(k, k);
  const { x0, x1, y0, y1 } = CARD; const silver = tone === 'silver';
  const g = c.createRadialGradient(480, 800, 100, 480, 900, 1300); g.addColorStop(0, silver ? '#2a2a29' : '#1c1c1b'); g.addColorStop(1, '#060606'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  if (silver) { const pg = c.createRadialGradient(480, 760, 60, 480, 800, 620); pg.addColorStop(0, '#f4f2ec'); pg.addColorStop(1, '#cfccc4'); c.fillStyle = pg; c.fillRect(x0 + 24, y0 + 24, x1 - x0 - 48, y1 - y0 - 48); }
  const rule = silver ? '#2a2927' : 'rgba(236,233,224,0.92)';
  c.strokeStyle = 'rgba(236,233,224,0.92)'; c.lineWidth = 6; c.strokeRect(x0, y0, x1 - x0, y1 - y0); c.lineWidth = 2; c.strokeRect(x0 + 14, y0 + 14, x1 - x0 - 28, y1 - y0 - 28);
  c.strokeStyle = rule; c.fillStyle = rule; c.lineWidth = 3;
  if (silver) { c.lineWidth = 2; c.strokeRect(x0 + 40, y0 + 40, x1 - x0 - 80, y1 - y0 - 80); }
  for (const [x, y, sx, sy] of [[x0 + 30, y0 + 30, 1, 1], [x1 - 30, y0 + 30, -1, 1], [x1 - 30, y1 - 30, -1, -1], [x0 + 30, y1 - 30, 1, -1]]) { c.lineWidth = 3; curl(c, x, y, sx, sy, 0.9); }
  // a small diamond and dash ornament at the top and bottom centre
  for (const y of [y0 + 70, y1 - 70]) { c.save(); c.translate(480, y); c.rotate(PI / 4); c.fillRect(-9, -9, 18, 18); c.restore(); c.lineWidth = 2; c.beginPath(); c.moveTo(380, y); c.lineTo(456, y); c.moveTo(504, y); c.lineTo(580, y); c.stroke(); }
  // below the card (under the captions): the cinema's velvet curtain, folds and a fringe, nothing to read
  { const y0c = y1 + 46; for (let x = -20, k = 0; x < 1100; x += 70, k++) { const g2 = c.createLinearGradient(x, 0, x + 70, 0); g2.addColorStop(0, '#0c0c0c'); g2.addColorStop(0.45, '#3a3936'); g2.addColorStop(0.6, '#2c2b29'); g2.addColorStop(1, '#0c0c0c'); c.fillStyle = g2; c.beginPath(); c.moveTo(x, y0c); c.lineTo(x + 70, y0c); c.lineTo(x + 72 + (k % 2) * 6, 1920); c.lineTo(x - 2, 1920); c.closePath(); c.fill(); }
    c.fillStyle = '#4a4844'; c.fillRect(0, y0c - 14, 1080, 18); for (let x = 0; x < 1080; x += 16) { c.fillStyle = x % 32 ? '#6f6d68' : '#57554f'; c.fillRect(x, y0c + 4, 9, 24); }
    const sh = c.createLinearGradient(0, y0c, 0, 1920); sh.addColorStop(0, 'rgba(0,0,0,0)'); sh.addColorStop(1, 'rgba(0,0,0,0.55)'); c.fillStyle = sh; c.fillRect(0, y0c, 1080, 1920 - y0c); }
  const tx = new OffscreenCanvas(cv.width, cv.height), tc = tx.getContext('2d'); tc.drawImage(cv, 0, 0); paperTexture(tc, cv.width, cv.height, 0.35);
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
