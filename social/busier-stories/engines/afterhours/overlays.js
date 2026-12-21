// overlays.js: the series furniture drawn in screen space over the world: the Example tag, the clock stamp, the
// feature label, the lesson card, and the Busier lockup (BRIEF section 4: ring with node, wordmark, two lines).
import { c, TAU, clamp, lerp, mix, rgba, shade, rr, fillRR, poly, circle, ellipse, line, glow, text, tw, wob, spring, E, FONT, checkText, L } from './core.js';
import { icon } from './screens.js';

export const SAFE = { x0: 119, x1: 842, y0: 288, y1: 1250 };

// "Example": these are invented examples. Small, calm, always legible (dark glass pill)
export function exampleTag(a, t) {
  if (a <= 0) return;
  c.save(); c.globalAlpha = a;
  const label = L('Example'), w = tw(label, 26, 600, FONT.ui, 1) + 62, x = SAFE.x0 + 6, y = SAFE.y0 + 8;
  fillRR(x, y, w, 50, 25, rgba('#0b1024', 0.62));
  c.strokeStyle = rgba('#ffffff', 0.22); c.lineWidth = 2; rr(x, y, w, 50, 25); c.stroke();
  circle(x + 26, y + 25, 7, '#ffcf4a');
  text(label, x + 42, y + 34, { size: 26, weight: 600, color: '#ffffff', ls: 1 });
  c.restore();
}

// the clock stamp: big digits, a small moon or sun; o.roll (0..1) blurs the digits as they spin (rewind)
export function clockStamp(o, t) {
  if (o.a <= 0) return;
  const x = SAFE.x0 + 6, y = SAFE.y0 + 74;
  c.save(); c.globalAlpha = o.a;
  const s = lerp(0.8, 1, E.outBack(clamp(o.pop)));
  c.translate(x, y); c.scale(s, s);
  const digits = o.text, size = 92;
  checkText(digits);
  const w = tw(digits, size, 600, FONT.display) + 120;
  fillRR(0, 0, w, 124, 30, rgba(o.dark ? '#0b1024' : '#fffaf0', o.dark ? 0.66 : 0.86));
  c.strokeStyle = rgba(o.dark ? '#ffffff' : '#000000', 0.14); c.lineWidth = 2; rr(0, 0, w, 124, 30); c.stroke();
  icon(o.icon || 'moon', 46, 62, 38, o.iconCol || (o.dark ? '#ffd98a' : '#e39b2f'));
  const col = o.dark ? '#ffffff' : '#1b2033';
  if (o.roll > 0) {
    // spinning digits: vertical smear, nothing legible
    c.save(); rr(80, 10, w - 96, 104, 20); c.clip();
    for (let k = 0; k < 6; k++) {
      const off = ((t * 900 + k * 60) % 360) - 180;
      text(digits, 84, 94 + off, { size, weight: 600, fam: FONT.display, color: rgba(col === '#ffffff' ? '#ffffff' : '#1b2033', 0.16) });
    }
    c.restore();
    if (o.roll < 0.35) text(digits, 84, 94, { size, weight: 600, fam: FONT.display, color: col, alpha: 1 - o.roll / 0.35 });
  } else text(digits, 84, 94, { size, weight: 600, fam: FONT.display, color: col });
  c.restore();
}

// the feature label above the phone in the last beat: the narration's own words
export function featureLabel(s, T, o = {}) {
  if (T < 0 || !s) return;
  const a = E.out(clamp(T / 0.25)), out = o.out != null && o.out >= 0 ? 1 - E.in(clamp(o.out / 0.2)) : 1;
  if (a * out <= 0) return;
  let size = o.size || 54; const cx = o.x || 480, y = o.y || 330;
  let w = tw(s, size, 600, FONT.display) + 70, lines = [s];
  if (w > 700) {
    // a long label breaks into two lines near its middle, then shrinks only as far as the safe width asks
    const ws = s.split(' '); let best = 0, bd = 1e9;
    for (let i = 1; i < ws.length; i++) { const d = Math.abs(ws.slice(0, i).join(' ').length - s.length / 2); if (d < bd) { bd = d; best = i; } }
    if (best) lines = [ws.slice(0, best).join(' '), ws.slice(best).join(' ')];
    const mw = Math.max(...lines.map((l) => tw(l, size, 600, FONT.display)));
    if (mw > 630) size = Math.floor(size * 630 / mw);
    w = Math.max(...lines.map((l) => tw(l, size, 600, FONT.display))) + 70;
  }
  const lh = size * 1.14, h = size * 1.6 + (lines.length - 1) * lh;
  c.save(); c.globalAlpha = a * out; c.translate(cx, y + (1 - a) * 24);
  fillRR(-w / 2, -size * 0.9, w, h, Math.min(size * 0.8, h / 2), o.bg || '#fffaf0');
  lines.forEach((l, i) => text(l, 0, size * 0.18 + i * lh, { size, weight: 600, fam: FONT.display, color: o.color || '#141a33', align: 'center' }));
  c.restore();
}

// the lesson card: kicker, then each word lands on its spoken word; o.words [{w, t}], o.accent, o.key (words to tint)
export function lessonCard(o, t) {
  const T = t - o.t0;
  if (T < 0) return;
  const a = E.out(clamp(T / 0.4));
  const x = SAFE.x0 + 10, w = SAFE.x1 - SAFE.x0 - 20, y = SAFE.y0 + 20;
  const size = o.size || 66, lh = size * 1.12;
  // layout words into lines
  c.save();
  const lines = []; let cur = [], cw = 0;
  const words = o.words.map((wd, i) => Object.assign({}, wd, { s: (i === 0 ? wd.w[0].toUpperCase() + wd.w.slice(1) : wd.w) }));
  for (const wd of words) {
    const ww = tw(wd.s + ' ', size, 600, FONT.display);
    if (cw + ww > w - 80 && cur.length) { lines.push(cur); cur = []; cw = 0; }
    if (wd.br && cur.length) { lines.push(cur); cur = []; cw = 0; }
    wd.ww = ww; cur.push(wd); cw += ww;
  }
  if (cur.length) lines.push(cur);
  const h = 130 + lines.length * lh + 30;
  c.globalAlpha = a;
  c.translate(0, (1 - a) * 40);
  // card with a long soft shadow
  c.save(); c.globalAlpha = a * 0.25; fillRR(x + 18, y + 26, w, h, 36, '#05070f'); c.restore();
  fillRR(x, y, w, h, 36, o.bg || '#fffaf0');
  fillRR(x + 40, y + 46, 14, 14, 7, o.accent || '#d9624a');
  text(L('The lesson'), x + 66, y + 62, { size: 30, weight: 600, color: o.kicker || '#6b6f80', ls: 1 });
  lines.forEach((ln, li) => {
    let lx = x + 40;
    const ly = y + 130 + li * lh + size * 0.5;
    for (const wd of ln) {
      const k = E.out(clamp((t - wd.t + 0.08) / 0.28));
      if (k > 0) {
        const key = o.key && o.key.includes(wd.w.toLowerCase().replace(/[^a-z']/g, ''));
        text(wd.s, lx, ly + (1 - k) * 22, { size, weight: 600, fam: FONT.display, color: key ? (o.accent || '#d9624a') : (o.ink || '#141a33'), alpha: k });
      }
      lx += wd.ww;
    }
  });
  c.restore();
  return y + h;
}

// the Busier mark: ring (stroke 18% of the diameter) in #2f7df6, node #79b4ff on the ring at 45 degrees upper right
export function busierMark(cx, cy, D, draw = 1, node = 1) {
  const sw = D * 0.18, r = D / 2 - sw / 2;
  c.save();
  c.strokeStyle = '#2f7df6'; c.lineWidth = sw; c.lineCap = 'round';
  c.beginPath();
  // a full sweep written as start..start+TAU can collapse to nothing in Chrome: draw the closed ring explicitly
  if (draw >= 0.999) c.arc(cx, cy, r, 0, TAU); else if (draw > 0) c.arc(cx, cy, r, -Math.PI / 4 - TAU * clamp(draw), -Math.PI / 4);
  c.stroke();
  if (node > 0) {
    const nx = cx + Math.cos(-Math.PI / 4) * r, ny = cy + Math.sin(-Math.PI / 4) * r;
    circle(nx, ny, sw * 0.82 * node, '#79b4ff');
  }
  c.restore();
}

// the lockup: lands on busier.ca, builds in about 0.8 s, then holds with life (glow breathing, node pulse)
export function lockup(T, t, o = {}) {
  if (T < 0) return;
  const cx = o.x || 480, cy = o.y || 720;
  const D = 170, gap = 34, ws = 150;
  const wordW = tw('Busier', ws, 600, FONT.display);
  const total = D + gap + wordW, x0 = cx - total / 2;
  const mcx = x0 + D / 2, mcy = cy;
  // soft dark plate so it reads crisp on any world
  const pa = E.out(clamp(T / 0.5));
  c.save(); c.globalAlpha = pa;
  const g = c.createRadialGradient(cx, cy + 60, 0, cx, cy + 60, 620);
  g.addColorStop(0, rgba('#081026', 0.7)); g.addColorStop(1, rgba('#081026', 0));
  c.fillStyle = g; c.fillRect(cx - 700, cy - 640, 1400, 1300);
  c.restore();
  const breathe = 0.5 + 0.5 * Math.sin(t * 1.6);
  glow(mcx, mcy, 260, '#2f7df6', (0.22 + 0.1 * breathe) * pa);
  const draw = E.inOutQuint(clamp(T / 0.6));
  busierMark(mcx, mcy, D, draw, spring(T - 0.45, 2.4, 0.45) * (1 + 0.05 * Math.sin(t * 2.4)));
  // wordmark rises through a mask
  const wk = E.out(clamp((T - 0.2) / 0.5));
  c.save(); c.beginPath(); c.rect(x0 + D + gap - 10, cy - 130, wordW + 40, 190); c.clip();
  text('Busier', x0 + D + gap, cy + ws * 0.35 + (1 - wk) * 160, { size: ws, weight: 600, fam: FONT.display, color: '#ffffff' });
  c.restore();
  const k2 = E.out(clamp((T - 0.5) / 0.45)), k3 = E.out(clamp((T - 0.7) / 0.45));
  text(L('More booked customers.'), cx, cy + 170 + (1 - k2) * 20, { size: 52, weight: 500, fam: FONT.display, color: '#ffffff', align: 'center', alpha: k2 });
  const uw = tw('busier.ca', 46, 600, FONT.display) + 70;
  c.save(); c.globalAlpha = k3;
  fillRR(cx - uw / 2, cy + 222 + (1 - k3) * 20, uw, 76, 38, rgba('#2f7df6', 0.22));
  c.restore();
  text('busier.ca', cx, cy + 276 + (1 - k3) * 20, { size: 46, weight: 600, fam: FONT.display, color: '#9cc8ff', align: 'center', alpha: k3 });
}

// rewind VFX over the frame: tracking bands, a cool tint, two back triangles
export function rewindFx(k, t, W, H, S0) {
  if (k <= 0) return;
  c.save(); c.setTransform(S0, 0, 0, S0, 0, 0);
  c.globalAlpha = 0.18 * k; c.fillStyle = '#7fb8ff'; c.globalCompositeOperation = 'multiply'; c.fillRect(0, 0, 1080, 1920);
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  for (let i = 0; i < 5; i++) {
    const y = ((t * 900 + i * 410) % 2100) - 90;
    c.fillStyle = rgba('#ffffff', 0.08 * k); c.fillRect(0, y, 1080, 18 + (i % 2) * 30);
  }
  c.fillStyle = rgba('#000000', 0.08 * k);
  for (let y = 0; y < 1920; y += 8) c.fillRect(0, y, 1080, 2);
  // back triangles, top right inside the safe area
  const bx = 760, by = 340, a = (0.6 + 0.4 * Math.sin(t * 12)) * k;
  poly([bx, by, bx + 40, by - 30, bx + 40, by + 30], rgba('#ffffff', a));
  poly([bx - 44, by, bx - 4, by - 30, bx - 4, by + 30], rgba('#ffffff', a));
  c.restore();
}

// a stamp that springs onto the picture (for example "Booked" over the scene): o.text, o.x, o.y, o.color
export function stamp(o, T, t) {
  if (T < 0) return;
  const k = spring(T, 2.4, 0.5), a = clamp(T / 0.12);
  const ic = o.icon !== false, size = o.size || 58, w = tw(o.text, size, 600, FONT.display) + (ic ? 130 : 84);
  c.save(); c.globalAlpha = a; c.translate(o.x || 480, o.y || 560); c.rotate((o.rot ?? -0.05) * (1 - k * 0.3)); c.scale(lerp(1.6, 1, k), lerp(1.6, 1, k));
  c.save(); c.globalAlpha = a * 0.25; fillRR(-w / 2 + 12, -size * 0.9 + 18, w, size * 1.8, size * 0.9, '#05070f'); c.restore();
  fillRR(-w / 2, -size * 0.9, w, size * 1.8, size * 0.9, o.color || '#23a26b');
  if (ic) icon('check', -w / 2 + 62, 0, size * 0.7, '#ffffff');
  text(o.text, ic ? 30 : 0, size * 0.36, { size, weight: 600, fam: FONT.display, color: '#ffffff', align: 'center' });
  c.restore();
}
