// cards.js: the words and the Busier lockup. The film has no title cards: its words are painted on things in the world
// (signposts, the shop boards, the billboard, the chalk menu board) and each one lands on the word the narrator says.
// landWord, fitFont and lockup are copied from stories/dollar-shave/video/cards.js; the lockup is drawn after the film
// pass, so it stays crisp and modern-clean.
import { S, TAU, clamp, lerp, P, INK, WHITE } from './ink.js';
import { rgba } from './sets.js';
const PI = Math.PI;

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
