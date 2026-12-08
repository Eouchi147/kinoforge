// kinds.js: the five series themes and every scene kind the Explain engine can draw.
// Coordinates are 1080x1920 design units. The picture lives in the safe column x 125..835 (centre x 480),
// y 290..1320: platform buttons sit to the right of x 842 and captions are burned in at y 1335..1490.
// Every word drawn goes through checkText: it must be a word of the narration or an allowed label.
import { c, TAU, clamp, lerp, E, spring, wob, rgba, mix, shade, rr, fillRR, circle, line, poly, glow, checkText, noise1, rng } from '../afterhours/core.js';
import { lockup as brandLockup } from '../afterhours/overlays.js';

let TL = null;
export function setTL(tl) { TL = tl; }
const CX = 480, X0 = 125, X1 = 835;

// ------------------------------------------------------------------ text
function fnt(size, weight, fam, italic) { c.font = `${italic ? 'italic ' : ''}${weight} ${Math.round(size * 10) / 10}px ${fam}`; }
export function T(s, x, y, o = {}) {
  checkText(s);
  fnt(o.size || 40, o.weight || 600, o.fam || 'InterUI', o.italic);
  c.textAlign = o.align || 'left'; c.textBaseline = o.base || 'alphabetic';
  c.letterSpacing = (o.ls || 0) + 'px';
  c.fillStyle = o.color || '#111';
  const a = c.globalAlpha; if (o.alpha != null) c.globalAlpha = a * clamp(o.alpha);
  c.fillText(s, x, y);
  c.globalAlpha = a; c.letterSpacing = '0px';
}
export function TW(s, size, weight = 600, fam = 'InterUI', italic = false, ls = 0) {
  fnt(size, weight, fam, italic); c.letterSpacing = ls + 'px'; const w = c.measureText(s).width; c.letterSpacing = '0px'; return w;
}
// the words of the narration between two times (the start of the first word and the start of the last)
function words(range) {
  if (!range) return [];
  const [a, b] = range;
  return TL.words.filter((w) => w.start >= a - 0.001 && w.start <= b + 0.001);
}
const plain = (w) => w.toLowerCase().replace(/[^a-z0-9%']/g, '');
// lay words out in lines no wider than maxW; returns [{ws:[{w,s,t,ww}], w}]
function layout(ws, size, weight, fam, maxW, italic, cap, bare) {
  const lines = []; let cur = [], cw = 0;
  const sp = TW(' ', size, weight, fam, italic);
  ws.forEach((wd, i) => {
    let s = cap && i === 0 ? wd.w[0].toUpperCase() + wd.w.slice(1) : wd.w;
    if (bare && i === ws.length - 1) s = s.replace(/[,.;:]+$/, '');   // a label does not end on the sentence's comma
    const ww = TW(s, size, weight, fam, italic);
    if (cur.length && cw + sp + ww > maxW) { lines.push({ ws: cur, w: cw }); cur = []; cw = 0; }
    cw += (cur.length ? sp : 0) + ww; cur.push({ w: wd.w, s, t: wd.start, ww });
  });
  if (cur.length) lines.push({ ws: cur, w: cw });
  lines.sp = sp;
  return lines;
}
// kinetic type: each word lands on its spoken word. o: x (centre or left), y (first baseline), size, fam, weight,
// color, key [words], keyColor, align 'center'|'left', maxW, lh, style 'rise'|'drop'|'slam'|'none', italic, under
function kinetic(ws, t, o) {
  const size = o.size || 80, weight = o.weight || 700, fam = o.fam || 'Inst';
  const lines = o.lines || layout(ws, size, weight, fam, o.maxW || 700, o.italic, o.cap, o.bare);
  const lh = o.lh || size * 1.1;
  lines.forEach((ln, li) => {
    let x = o.align === 'left' ? o.x : o.x - ln.w / 2;
    const y = o.y + li * lh;
    for (const wd of ln.ws) {
      const T0 = o.zero && wd.t < 1.0 ? 1 : t - wd.t + (o.early ?? 0.06);
      const k = o.style === 'none' ? 1 : E.out(clamp(T0 / 0.32));
      if (k > 0) {
        const key = o.key && o.key.includes(plain(wd.w));
        const col = key ? (o.keyColor || '#e8643b') : (o.color || '#111');
        c.save();
        let dy = 0, sc = 1;
        if (o.style === 'drop') dy = -(1 - k) * 40;
        else if (o.style === 'slam') sc = lerp(1.5, 1, E.outBack(clamp(T0 / 0.3)));
        else dy = (1 - k) * 26;
        c.translate(x + wd.ww / 2, y + dy - size * 0.35); c.scale(sc, sc); c.translate(-(x + wd.ww / 2), -(y - size * 0.35));
        if (key && o.under) {
          const u = E.inOut(clamp((T0 - 0.15) / 0.35));
          c.strokeStyle = rgba(o.keyColor || '#e8643b', 0.35); c.lineWidth = size * 0.16; c.lineCap = 'round';
          c.beginPath(); c.moveTo(x, y + size * 0.14); c.lineTo(x + wd.ww * u, y + size * 0.1 + Math.sin(x) * 3); c.stroke();
        }
        T(wd.s, x, y, { size, weight, fam, color: col, alpha: k, italic: o.italic });
        c.restore();
      }
      x += wd.ww + lines.sp;
    }
  });
  return lines.length * lh;
}

// ------------------------------------------------------------------ line icons
export function ic(name, x, y, s, col, lw = 0.09) {
  c.save(); c.translate(x, y); c.scale(s / 100, s / 100);
  c.strokeStyle = col; c.fillStyle = col; c.lineWidth = lw * 100; c.lineCap = 'round'; c.lineJoin = 'round';
  const P = (pts, close) => { c.beginPath(); c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]); if (close) c.closePath(); c.stroke(); };
  switch (name) {
    case 'check': P([-30, 2, -8, 24, 34, -22]); break;
    case 'x': P([-24, -24, 24, 24]); P([24, -24, -24, 24]); break;
    case 'search': c.beginPath(); c.arc(-8, -8, 26, 0, TAU); c.stroke(); P([12, 12, 34, 34]); break;
    case 'phone':
      c.beginPath(); c.moveTo(-30, -36); c.quadraticCurveTo(-40, -20, -30, 0); c.quadraticCurveTo(-8, 30, 26, 38); c.quadraticCurveTo(38, 40, 40, 28); c.lineTo(38, 18); c.lineTo(20, 10); c.lineTo(10, 18); c.quadraticCurveTo(-10, 8, -18, -10); c.lineTo(-10, -20); c.lineTo(-16, -38); c.closePath(); c.stroke(); break;
    case 'missed': P([-30, -20, 0, 10, 30, -20]); P([14, -20, 30, -20, 30, -4]); break;
    case 'moon': c.beginPath(); c.arc(0, 0, 34, 0.9, TAU - 0.9 + 0.0001, false); c.arc(20, -14, 26, TAU - 1.6, 1.6 + 0.6, true); c.closePath(); c.fill(); break;
    case 'house': P([-36, 0, 0, -32, 36, 0], false); P([-26, -8, -26, 34, 26, 34, 26, -8]); break;
    case 'eyeoff': c.beginPath(); c.moveTo(-40, 0); c.quadraticCurveTo(0, -38, 40, 0); c.quadraticCurveTo(0, 38, -40, 0); c.stroke(); c.beginPath(); c.arc(0, 0, 12, 0, TAU); c.stroke(); P([-34, 30, 34, -30]); break;
    case 'star': { c.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 16 : 38, a = -Math.PI / 2 + i * Math.PI / 5; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.fill(); break; }
    case 'starO': { c.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 16 : 38, a = -Math.PI / 2 + i * Math.PI / 5; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.stroke(); break; }
    case 'sofa': P([-44, 6, -44, 30, 44, 30, 44, 6]); P([-34, 6, -34, -18, 34, -18, 34, 6]); P([-44, 6, 44, 6]); P([-38, 30, -38, 40]); P([38, 30, 38, 40]); break;
    case 'bus': c.beginPath(); rr(-36, -40, 72, 72, 12); c.stroke(); P([-36, -6, 36, -6]); P([-20, 32, -20, 42]); P([20, 32, 20, 42]); circle(-20, 16, 5, col); circle(20, 16, 5, col); break;
    case 'mobile': c.beginPath(); rr(-24, -42, 48, 84, 10); c.stroke(); P([-6, 30, 6, 30]); break;
    case 'clock': c.beginPath(); c.arc(0, 0, 36, 0, TAU); c.stroke(); P([0, -20, 0, 0, 14, 10]); break;
    case 'person': c.beginPath(); c.arc(0, -16, 16, 0, TAU); c.stroke(); c.beginPath(); c.arc(0, 40, 34, Math.PI, TAU); c.stroke(); break;
    case 'store': P([-38, -10, -30, -36, 30, -36, 38, -10, -38, -10]); P([-32, -10, -32, 34, 32, 34, 32, -10]); P([-10, 34, -10, 10, 10, 10, 10, 34]); break;
    case 'back': P([10, -26, -16, 0, 10, 26]); break;
    case 'arrowdown': P([0, -36, 0, 34]); P([-22, 12, 0, 34, 22, 12]); break;
    case 'play': poly([-14, -22, 24, 0, -14, 22], col); break;
    case 'sun': c.beginPath(); c.arc(0, 0, 16, 0, TAU); c.stroke(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; P([Math.cos(a) * 26, Math.sin(a) * 26, Math.cos(a) * 38, Math.sin(a) * 38]); } break;
    case 'warn': P([0, -36, 38, 32, -38, 32], true); P([0, -10, 0, 10]); circle(0, 22, 4, col); break;
    case 'shield': c.beginPath(); c.moveTo(0, -40); c.lineTo(34, -26); c.quadraticCurveTo(34, 22, 0, 40); c.quadraticCurveTo(-34, 22, -34, -26); c.closePath(); c.stroke(); P([-14, 0, -2, 12, 16, -10]); break;
    case 'pin': c.beginPath(); c.moveTo(0, 40); c.quadraticCurveTo(-34, 0, -30, -14); c.arc(0, -14, 30, Math.PI, 0); c.quadraticCurveTo(34, 0, 0, 40); c.closePath(); c.stroke(); c.beginPath(); c.arc(0, -14, 10, 0, TAU); c.stroke(); break;
    case 'car': P([-42, 14, -42, -2, -28, -6, -16, -26, 18, -26, 30, -6, 42, -2, 42, 14, -42, 14]); circle(-24, 18, 9, col); circle(24, 18, 9, col); break;
    case 'cart': P([-44, -30, -30, -30, -18, 14, 30, 14, 40, -16, -24, -16]); circle(-12, 30, 7, col); circle(24, 30, 7, col); break;
    case 'calendar': c.beginPath(); rr(-36, -30, 72, 68, 10); c.stroke(); P([-36, -10, 36, -10]); P([-18, -42, -18, -22]); P([18, -42, 18, -22]); circle(-14, 10, 5, col); circle(4, 10, 5, col); circle(22, 10, 5, col); circle(-14, 26, 5, col); break;
    case 'card': c.beginPath(); rr(-42, -28, 84, 56, 10); c.stroke(); P([-42, -10, 42, -10]); P([-28, 14, -6, 14]); break;
    case 'shirt': P([-16, -36, -42, -22, -32, 0, -22, -6, -22, 38, 22, 38, 22, -6, 32, 0, 42, -22, 16, -36, 0, -26, -16, -36]); break;
    case 'wrench': c.beginPath(); c.arc(-20, -20, 18, 0.6, TAU - 0.9); c.stroke(); P([-8, -8, 34, 34]); break;
    case 'van': P([-44, 22, -44, -26, 18, -26, 34, -6, 44, 0, 44, 22, -44, 22]); P([18, -26, 18, -4, 40, -4]); circle(-24, 26, 9, col); circle(26, 26, 9, col); break;
    case 'pot': P([-36, -10, 36, -10]); P([-30, -10, -26, 30, 26, 30, 30, -10]); P([-44, -6, -36, -6]); P([36, -6, 44, -6]); P([-8, -24, 8, -24]); break;
    case 'bag': P([-32, -14, -36, 38, 36, 38, 32, -14, -32, -14]); c.beginPath(); c.arc(0, -14, 16, Math.PI, 0); c.stroke(); break;
    case 'mail': c.beginPath(); rr(-40, -28, 80, 56, 8); c.stroke(); P([-40, -22, 0, 8, 40, -22]); break;
    case 'chat': c.beginPath(); rr(-40, -34, 80, 58, 16); c.stroke(); P([-18, 24, -24, 40, -2, 24]); circle(-18, -5, 5, col); circle(0, -5, 5, col); circle(18, -5, 5, col); break;
    case 'camera': c.beginPath(); rr(-40, -22, 80, 56, 10); c.stroke(); P([-16, -22, -10, -34, 10, -34, 16, -22]); c.beginPath(); c.arc(0, 6, 15, 0, TAU); c.stroke(); break;
    case 'scissors': c.beginPath(); c.arc(-18, 26, 12, 0, TAU); c.stroke(); c.beginPath(); c.arc(18, 26, 12, 0, TAU); c.stroke(); P([-11, 16, 22, -40]); P([11, 16, -22, -40]); break;
    case 'zip': P([-16, -40, -16, -4, 0, 12]); P([16, -40, 16, -4, 0, 12]); P([-16, -30, -6, -30]); P([16, -22, 6, -22]); P([-16, -14, -6, -14]); c.beginPath(); rr(-8, 12, 16, 28, 6); c.stroke(); break;
    case 'bolt': poly([10, -44, -24, 6, -3, 6, -12, 44, 24, -10, 3, -10], col); break;
    case 'pencil': P([-34, 34, -28, 12, 12, -28, 28, -12, -12, 28], true); P([-28, 12, -12, 28]); P([2, -18, 18, -2]); break;
    case 'calc': c.beginPath(); rr(-28, -40, 56, 80, 9); c.stroke(); P([-14, -22, 14, -22]); for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-14 + (i % 3) * 14, 0 + Math.floor(i / 3) * 18, 3.5, 0, TAU); c.fill(); } break;
    case 'gear': c.beginPath(); c.arc(0, 0, 13, 0, TAU); c.stroke(); c.beginPath(); c.arc(0, 0, 27, 0, TAU); c.stroke(); for (let i = 0; i < 8; i++) { const a = i * TAU / 8; P([Math.cos(a) * 27, Math.sin(a) * 27, Math.cos(a) * 39, Math.sin(a) * 39]); } break;
    case 'plank': P([-40, -14, 40, -14, 40, 14, -40, 14], true); P([-24, -4, 4, -4]); P([0, 5, 26, 5]); break;
    case 'brush': P([-9, -42, 9, -42, 9, -10, -9, -10], true); P([-22, -10, 22, -10, 22, 8, -22, 8], true); P([-22, 8, -18, 38]); P([-8, 8, -8, 40]); P([8, 8, 8, 40]); P([22, 8, 18, 38]); break;
    default: throw new Error(`unknown icon "${name}"`);
  }
  c.restore();
}

// ------------------------------------------------------------------ themes
function dotsBg(base, dot, step, a) {
  c.fillStyle = base; c.fillRect(0, 0, 1080, 1920);
  c.fillStyle = rgba(dot, a);
  for (let y = step / 2; y < 1920; y += step) for (let x = step / 2; x < 1080; x += step) c.fillRect(x - 1.5, y - 1.5, 3, 3);
}
export const THEMES = {
  // Zero to found: a warm notebook, ink and one orange, Playfair headlines; scenes turn like pages
  found: {
    chip: 'Zero to found', fg: '#1f1b16', fgSub: '#857a6c', dark: false, ink: '#1f1b16', sub: '#857a6c', paper: '#fffdf8', accent: '#e8643b', ok: '#2f9e6b', display: 'Play',
    trans: { type: 'slide', dur: 0.55 }, vig: 0.1, grain: 0.55, chipBg: '#1f1b16', chipInk: '#fffdf8',
    bg() { dotsBg('#f5eee2', '#c9b9a0', 44, 0.5); const g = c.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, rgba('#ffffff', 0.35)); g.addColorStop(1, rgba('#e9d9bf', 0.35)); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920); },
  },
  // Fix this website: a blueprint table, a red marker for problems and green for fixes; scenes rise
  fix: {
    chip: 'Fix this website', fg: '#ffffff', fgSub: '#9fb6d6', dark: true, ink: '#ffffff', sub: '#9fb6d6', paper: '#ffffff', accent: '#ff4d4d', ok: '#3ddc84', display: 'Oswald',
    trans: { type: 'rise', dur: 0.5 }, vig: 0.35, grain: 0.7, chipBg: '#ffffff', chipInk: '#10294a',
    bg(t) {
      c.fillStyle = '#10294a'; c.fillRect(0, 0, 1080, 1920);
      c.strokeStyle = rgba('#ffffff', 0.05); c.lineWidth = 2;
      for (let x = 0; x <= 1080; x += 40) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 1920); c.stroke(); }
      for (let y = 0; y <= 1920; y += 40) { c.beginPath(); c.moveTo(0, y); c.lineTo(1080, y); c.stroke(); }
      c.strokeStyle = rgba('#ffffff', 0.1);
      for (let x = 0; x <= 1080; x += 200) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 1920); c.stroke(); }
      for (let y = 0; y <= 1920; y += 200) { c.beginPath(); c.moveTo(0, y); c.lineTo(1080, y); c.stroke(); }
      glow(300, 500, 700, '#2b6cb8', 0.25, 'source-over');
    },
  },
  // Myth or fact: deep teal with a halftone, cream paper cards, Bebas verdicts; scenes flip like a card
  myth: {
    chip: 'Myth or fact', fg: '#f4ead8', fgSub: '#9cc3bd', dark: true, ink: '#13201f', sub: '#5f6f6c', paper: '#f4ead8', accent: '#ff5a3c', ok: '#ffd04a', display: 'Bebas',
    trans: { type: 'squash', dur: 0.42 }, vig: 0.4, grain: 0.8, chipBg: '#ffd04a', chipInk: '#13201f',
    bg(t) {
      c.fillStyle = '#0f3b3c'; c.fillRect(0, 0, 1080, 1920);
      c.fillStyle = rgba('#0a2a2b', 1);
      for (let y = 0; y < 1920; y += 30) for (let x = (y / 30) % 2 ? 15 : 0; x < 1080; x += 30) {
        const r = 2 + 9 * clamp(Math.hypot(x - 900, y - 1700) / 1700); c.beginPath(); c.arc(x, y, r * 0.55, 0, TAU); c.fill();
      }
      glow(480, 760, 620, '#2a8b84', 0.22, 'source-over');
    },
  },
  // By the numbers: charcoal, lime figures in Bebas, mono labels; scenes rise
  numbers: {
    chip: 'By the numbers', fg: '#f3f3ee', fgSub: '#8d939c', dark: true, ink: '#f3f3ee', sub: '#8d939c', paper: '#1d2026', accent: '#c6f432', ok: '#c6f432', bad: '#ff6b4a', display: 'Bebas',
    trans: { type: 'rise', dur: 0.45 }, vig: 0.45, grain: 0.9, chipBg: '#c6f432', chipInk: '#121418',
    bg(t) {
      c.fillStyle = '#121418'; c.fillRect(0, 0, 1080, 1920);
      c.strokeStyle = rgba('#ffffff', 0.035); c.lineWidth = 2;
      for (let x = 60; x < 1080; x += 120) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 1920); c.stroke(); }
      glow(480 + Math.sin(t * 0.3) * 60, 700, 650, '#3a4a12', 0.3, 'source-over');
    },
  },
  // Owner asks: a calm messaging app, violet replies, Instrument Sans; one thread that scrolls
  asks: {
    chip: 'Owner asks', fg: '#151823', fgSub: '#7b8094', dark: false, ink: '#151823', sub: '#7b8094', paper: '#ffffff', accent: '#5b4cf0', ok: '#1fa971', bad: '#e5484d', display: 'Inst',
    trans: { type: 'fade', dur: 0.4 }, vig: 0.08, grain: 0.4, chipBg: '#5b4cf0', chipInk: '#ffffff',
    bg() { const g = c.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#f4f2ff'); g.addColorStop(1, '#e6e9f3'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920); },
  },
};

// series chip and the Example tag, top left of the safe column
export function chips(name, example, t, th) {
  const y = 296, h = 50;
  const w = TW(name, 26, 700, 'InterUI', false, 1.5) + 44;
  fillRR(X0, y, w, h, 25, th.chipBg);
  T(name, X0 + 22, y + 34, { size: 26, weight: 700, color: th.chipInk, ls: 1.5 });
  if (example) {
    const x = X0 + w + 12, w2 = TW('Example', 24, 600, 'InterUI', false, 1) + 56;
    fillRR(x, y, w2, h, 25, rgba('#0b1024', 0.55));
    circle(x + 24, y + 25, 7, '#ffcf4a');
    T('Example', x + 40, y + 33, { size: 24, weight: 600, color: '#ffffff', ls: 1 });
  }
}

// ------------------------------------------------------------------ shared scene kinds
const fadeIn = (T0, d = 0.35) => E.out(clamp(T0 / d));
function card(x, y, w, h, r, col, sh = 0.18, rot = 0) {
  c.save(); if (rot) { c.translate(x + w / 2, y + h / 2); c.rotate(rot); c.translate(-(x + w / 2), -(y + h / 2)); }
  c.save(); c.globalAlpha *= sh; fillRR(x + 14, y + 22, w, h, r, '#05070f'); c.restore();
  fillRR(x, y, w, h, r, col); c.restore();
}

const K = {};
// big kinetic type. s: from, to (or say [a,b]), size, y, key, kicker, big (a time: words from it are bigger)
K.type = (s, T0, t, th) => {
  // a last word the recogniser timed at the very end of the beat still lands before the scene leaves
  const ws = words([s.from, s.to]).map((w) => (s.t1 != null && w.start > s.t1 - 0.45 ? Object.assign({}, w, { start: s.t1 - 0.45 }) : w));
  const size = s.size || 92, fam = s.fam || th.display, weight = s.weight || (fam === 'Bebas' || fam === 'Marker' ? 400 : 800);
  let y = s.y || 640;
  if (s.kicker) {
    const ka = fadeIn(T0);
    fillRR(X0 + 4, y - size - 70, 16, 16, 8, th.accent);
    T(s.kicker, X0 + 34, y - size - 55, { size: 32, weight: 700, color: th.fgSub, ls: 2, alpha: ka });
  }
  const small = s.big ? ws.filter((w) => w.start < s.big - 0.02) : ws, big = s.big ? ws.filter((w) => w.start >= s.big - 0.02) : [];
  const style = s.style || (th.display === 'Bebas' ? 'slam' : 'rise');
  const align = s.align || 'left', x = align === 'left' ? X0 + 4 : CX;
  const ko = { x, size, fam, weight, color: s.color || th.fg, key: s.key, keyColor: s.keyColor || th.accent, align, maxW: 700, style, under: s.under, italic: s.italic, cap: s.cap, zero: s.zero };
  // split: every sentence starts its own line (a short list reads as a list)
  if (s.split) { let grp = []; small.forEach((w, i) => { grp.push(w); if (/[.?!]$/.test(w.w) || i === small.length - 1) { y += kinetic(grp, t, Object.assign({ y }, ko)) + size * 0.18; grp = []; } }); }
  else y += kinetic(small, t, Object.assign({ y }, ko));
  if (big.length) {
    const bs = s.bigSize || size * 2;
    kinetic(big, t, { x, y: y + bs * 0.75, size: bs, fam, weight, color: s.keyColor || th.accent, align, maxW: 710, style: 'slam', lh: bs * 0.95 });
  }
};
// the last beat: the question, "For a <trade>, Busier is one system:", then each feature on its word
K.features = (s, T0, t, th) => {
  const dark = th.dark;
  const out = 1 - clamp((t - (s.t1 - 0.35)) / 0.3);
  c.globalAlpha *= out;
  let y = 420;
  const qa = s.head ? 1 - E.inOut(clamp((t - s.head[0] + 0.1) / 0.4)) : 1;
  if (qa > 0) { c.save(); c.globalAlpha *= qa; kinetic(words(s.q), t, { x: X0 + 4, y: 560, size: 76, fam: th.display, weight: th.display === 'Bebas' ? 400 : th.display === 'Oswald' ? 700 : 800, color: th.fg, align: 'left', maxW: 700 }); c.restore(); }
  if (s.head && t > s.head[0] - 0.2) {
    const hw = words(s.head);
    const ha = fadeIn(t - s.head[0] + 0.1);
    c.save(); c.globalAlpha *= ha;
    const lines = layout(hw, 46, 700, 'InterUI', 700);
    kinetic(hw, t, { lines, x: X0 + 4, y, size: 46, weight: 700, fam: 'InterUI', color: th.fgSub, align: 'left', style: 'none' });
    c.restore();
    y += lines.length * 52 + 40;
  }
  for (const it of s.items || []) {
    const ws = words([it.from, it.to]);
    if (!ws.length) continue;
    const Tk = t - it.from + 0.12;
    const lines = layout(ws, 42, 600, 'InterUI', 560, false, false, true);
    const h = lines.length * 50 + 44;
    if (Tk > 0) {
      const k = spring(Tk, 2.2, 0.62);
      c.save(); c.translate((1 - k) * 60, 0); c.globalAlpha *= clamp(Tk / 0.2);
      card(X0, y, 710, h, 26, dark ? rgba('#ffffff', 0.1) : th.paper, dark ? 0 : 0.12);
      circle(X0 + 52, y + h / 2, 26, th.ok);
      ic('check', X0 + 52, y + h / 2, 30, dark ? '#10141c' : '#ffffff', 0.16);
      kinetic(ws, t, { lines, x: X0 + 100, y: y + 52, size: 42, weight: 600, fam: 'InterUI', color: dark ? th.fg : th.ink, align: 'left', lh: 50, early: 0.1 });
      c.restore();
    }
    y += h + 22;
  }
};
// the Busier lockup on its own brand background
K.lockup = (s, T0, t) => {
  const a = fadeIn(T0, 0.4);
  c.save(); c.globalAlpha *= a;
  const g = c.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#0b1430'); g.addColorStop(1, '#060a1a');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  c.restore();
  brandLockup(T0 - 0.1, t, { x: CX, y: 760 });
};

// ------------------------------------------------------------------ Zero to found
function cake(x, y, s, t, hue = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const sponge = ['#f2c48d', '#f0b6c8', '#e9d7a8'][hue % 3], frost = ['#fff6ec', '#ffe3ee', '#fff8e1'][hue % 3];
  c.save(); c.globalAlpha *= 0.25; c.beginPath(); c.ellipse(10, 170, 260, 40, 0, 0, TAU); c.fillStyle = '#5a3d1e'; c.fill(); c.restore();
  // stand
  fillRR(-250, 150, 500, 22, 11, '#e9e2d6'); fillRR(-40, 170, 80, 40, 8, '#d9d0c1');
  // two layers
  fillRR(-210, 10, 420, 140, 26, sponge); fillRR(-210, 70, 420, 12, 6, shade(sponge, -0.12));
  fillRR(-180, -110, 360, 130, 24, sponge); fillRR(-180, -50, 360, 12, 6, shade(sponge, -0.12));
  // frosting with drips
  c.fillStyle = frost;
  c.beginPath(); c.moveTo(-190, -110);
  for (let i = 0; i <= 12; i++) { const xx = -190 + i * 380 / 12, d = 20 + (i % 3) * 18 + Math.sin(i * 1.7) * 8; c.lineTo(xx, -110 + d); }
  c.lineTo(190, -130); c.quadraticCurveTo(0, -150, -190, -130); c.closePath(); c.fill();
  fillRR(-190, -142, 380, 36, 18, frost);
  // berries
  for (let i = 0; i < 5; i++) { const bx = -120 + i * 60, by = -150 + Math.sin(i) * 4; circle(bx, by, 20, '#d8344a'); circle(bx - 6, by - 7, 5, rgba('#ffffff', 0.6)); }
  c.restore();
}
function bike(x, y, s, t, ink = '#1d2733') {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.save(); c.globalAlpha *= 0.22; c.beginPath(); c.ellipse(0, 190, 300, 26, 0, 0, TAU); c.fillStyle = '#3a2a14'; c.fill(); c.restore();
  const wheel = (wx) => {
    c.strokeStyle = ink; c.lineWidth = 16; c.beginPath(); c.arc(wx, 80, 110, 0, TAU); c.stroke();
    c.strokeStyle = rgba(ink, 0.35); c.lineWidth = 3;
    for (let i = 0; i < 12; i++) { const a = i * TAU / 12 + t * 0.15; c.beginPath(); c.moveTo(wx, 80); c.lineTo(wx + Math.cos(a) * 100, 80 + Math.sin(a) * 100); c.stroke(); }
    circle(wx, 80, 12, ink);
  };
  wheel(-170); wheel(170);
  c.strokeStyle = '#e8643b'; c.lineWidth = 18; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(-170, 80); c.lineTo(-30, 80); c.lineTo(110, -60); c.lineTo(-70, -60); c.lineTo(-30, 80); c.stroke();
  c.beginPath(); c.moveTo(-170, 80); c.lineTo(-70, -60); c.stroke();
  c.beginPath(); c.moveTo(170, 80); c.lineTo(120, -90); c.stroke();
  c.strokeStyle = ink; c.lineWidth = 12; c.beginPath(); c.moveTo(-70, -60); c.lineTo(-86, -100); c.stroke();
  fillRR(-130, -116, 96, 24, 12, ink);
  c.beginPath(); c.moveTo(120, -90); c.lineTo(100, -130); c.lineTo(150, -134); c.stroke();
  circle(-30, 80, 26, rgba(ink, 0.85)); circle(-30, 80, 10, '#c9ced6');
  c.restore();
}
// a chest of drawers: worn (dull, scratched, a knob missing, a drawer askew) or refinished
function dresser(x, y, s, fresh) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const body = fresh ? '#2f7f7a' : '#9a7b5c', top = fresh ? '#c98d4f' : '#86694c', knob = fresh ? '#e9bd55' : '#5e4a36';
  c.save(); c.globalAlpha *= 0.22; c.beginPath(); c.ellipse(6, 188, 250, 24, 0, 0, TAU); c.fillStyle = '#3a2a14'; c.fill(); c.restore();
  [-176, 150].forEach((lx) => poly([lx, 140, lx + 26, 140, lx + 19, 188, lx + 7, 188], shade(body, -0.3)));
  fillRR(-200, -110, 400, 256, 14, body);
  fillRR(-214, -134, 428, 34, 10, top);
  for (let i = 0; i < 3; i++) {
    c.save(); c.translate(0, -53 + i * 76); c.rotate(!fresh && i === 1 ? 0.028 : 0);
    fillRR(-178, -31, 356, 62, 8, shade(body, fresh ? 0.1 : -0.08));
    c.strokeStyle = rgba('#000000', 0.14); c.lineWidth = 3; rr(-178, -31, 356, 62, 8); c.stroke();
    [-90, 90].forEach((kx, j) => {
      if (!fresh && i === 2 && j === 1) { circle(kx, 0, 5, rgba('#000000', 0.35)); return; }
      circle(kx, 0, 13, knob); if (fresh) circle(kx - 4, -4, 4, rgba('#ffffff', 0.6));
    });
    c.restore();
  }
  if (fresh) fillRR(-190, -102, 14, 236, 7, rgba('#ffffff', 0.14));
  else {
    c.strokeStyle = rgba('#3a2a14', 0.4); c.lineWidth = 3; c.lineCap = 'round';
    [[-150, -66, -112, -30], [60, 14, 132, 40], [-40, 92, 12, 116], [118, -92, 152, -70], [-170, 60, -150, 100]].forEach(([a, b, d, e]) => { c.beginPath(); c.moveTo(a, b); c.lineTo(d, e); c.stroke(); });
  }
  c.restore();
}
// b0 of "One sentence": a sewing machine at home in the evening; someone asks, and the answer says nothing
K.sewing = (s, T0, t, th) => {
  const ak = s.ask != null ? E.inOut(clamp((t - s.ask + 0.15) / 0.5)) : 0;
  const TY = 1180;
  const g = c.createLinearGradient(0, TY, 0, 1920); g.addColorStop(0, '#d9b98f'); g.addColorStop(1, '#b8915f');
  c.fillStyle = g; c.fillRect(0, TY, 1080, 840); c.fillStyle = rgba('#000000', 0.08); c.fillRect(0, TY, 1080, 10);
  // the evening: a window with a moon, top right; it steps back when the question comes
  if (s.eve != null && t > s.eve - 0.15) {
    const k = spring(t - s.eve + 0.15, 2, 0.6);
    c.save(); c.globalAlpha *= clamp((t - s.eve + 0.15) / 0.25) * (1 - ak); c.translate(680, 570); c.scale(k, k);
    card(-120, -150, 240, 300, 26, '#22314f', 0.16);
    c.strokeStyle = '#fffdf8'; c.lineWidth = 12; rr(-120, -150, 240, 300, 26); c.stroke(); line(0, -150, 0, 150, '#fffdf8', 8); line(-120, 0, 120, 0, '#fffdf8', 8);
    ic('moon', 54, -74, 70, '#f3e9b0');
    for (let i = 0; i < 5; i++) circle(-80 + (i * 67) % 170, -110 + (i * 91) % 230, 3 + (i % 2) * 1.5, rgba('#ffffff', 0.5 + 0.4 * Math.sin(t * 2 + i)));
    c.restore();
  }
  // the machine on the table
  const ek = spring(T0, 1.7, 0.7), body = '#2f5266', dark = '#1b2a36';
  c.save(); c.translate(390 + (1 - ek) * -600, TY + 2); c.scale(1.3, 1.3);
  c.fillStyle = rgba('#000000', 0.12); c.beginPath(); c.ellipse(10, 4, 260, 18, 0, 0, TAU); c.fill();
  // the cloth under the needle, running off the table edge
  const run = ak > 0 ? 0 : Math.sin(t * 13) * 7;
  c.fillStyle = '#9db9d6'; c.beginPath(); c.moveTo(-330, -34); c.lineTo(-60, -52); c.lineTo(40, -52); c.lineTo(40, -40); c.lineTo(-60, -40); c.lineTo(-300, 30); c.lineTo(-360, 40); c.closePath(); c.fill();
  c.strokeStyle = rgba('#ffffff', 0.75); c.lineWidth = 3; c.setLineDash([10, 8]); c.lineDashOffset = -t * 30 * (ak > 0 ? 0 : 1); c.beginPath(); c.moveTo(-318, -22); c.lineTo(-62, -44); c.lineTo(36, -44); c.stroke(); c.setLineDash([]); c.lineDashOffset = 0;
  fillRR(-210, -40, 420, 40, 14, body); fillRR(-210, -14, 420, 14, 7, shade(body, -0.12));
  fillRR(110, -250, 96, 220, 22, body);
  fillRR(-190, -268, 396, 92, 34, body);
  fillRR(-200, -268, 104, 170, 26, body);
  fillRR(-40, -246, 170, 46, 12, '#f1e7d6'); circle(-12, -223, 9, th.accent); fillRR(14, -229, 96, 12, 6, rgba(dark, 0.35)); fillRR(-180, -160, 64, 8, 4, '#e9bd55'); fillRR(124, -60, 68, 8, 4, '#e9bd55');
  line(-148, -98, -148, -58 + run, '#aab1bb', 6); fillRR(-166, -58, 38, 8, 4, '#aab1bb');
  circle(214, -206, 46, dark); circle(214, -206, 20, '#e9bd55');
  fillRR(-8, -322, 54, 54, 8, th.accent); fillRR(-14, -328, 66, 10, 5, dark); fillRR(-14, -274, 66, 10, 5, dark);
  c.strokeStyle = th.accent; c.lineWidth = 3; c.beginPath(); c.moveTo(-8, -296); c.quadraticCurveTo(-110, -330, -148, -268); c.stroke();
  c.restore();
  // folded work waiting, and the scissors
  c.save(); c.translate(800 + (1 - ek) * 500, TY + 2); c.scale(0.85, 0.85);
  [['#c97b63', 0], ['#e9d9bf', -38], ['#5f7fa3', -76]].forEach(([col, dy], i) => { fillRR(-110 + i * 8, dy - 38, 220 - i * 16, 38, 16, col); fillRR(-110 + i * 8, dy - 14, 220 - i * 16, 8, 4, shade(col, -0.14)); });
  c.restore();
  // the room steps back behind a veil when the question comes (one veil, so overlapping parts stay solid)
  if (ak > 0) { c.fillStyle = rgba('#f5eee2', 0.42 * ak); c.fillRect(0, 360, 1080, 1560); }
  // the question, then the answer that says nothing
  if (s.ask != null && t > s.ask - 0.15) {
    const k = spring(t - s.ask + 0.15, 2.2, 0.6);
    c.save(); c.translate(X0, 470); c.scale(k, k); c.globalAlpha *= clamp((t - s.ask + 0.15) / 0.2);
    circle(48, 60, 48, rgba(th.ink, 0.12)); ic('person', 48, 66, 54, rgba(th.ink, 0.6), 0.09);
    card(116, 0, 470, 124, 40, '#ffffff', 0.14);
    kinetic(words(s.askWords), t, { x: 152, y: 80, size: 54, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none', cap: true, bare: true });
    T('?', 152 + TW('What you do', 54, 700) + 6, 80, { size: 54, weight: 700, color: th.accent });
    c.restore();
  }
  if (s.say != null && t > s.say - 0.15) {
    const Tk = t - s.say + 0.15, k = spring(Tk, 2.2, 0.6);
    const ws = words(s.sayWords), lines = layout(ws, 54, 700, 'InterUI', 560, false, true, true), bw = lines[0].w + 80;
    const fade = s.fade != null ? E.inOut(clamp((t - s.fade) / 0.8)) : 0;
    c.save(); c.translate(X1, 624); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2);
    c.save(); c.globalAlpha *= 1 - fade * 0.75; card(-bw, 0, bw, 124, 40, th.accent, 0.14); c.restore();
    if (fade > 0) { c.save(); c.globalAlpha *= fade; c.setLineDash([14, 12]); c.strokeStyle = rgba(th.ink, 0.35); c.lineWidth = 4; rr(-bw, 0, bw, 124, 40); c.stroke(); c.setLineDash([]); c.restore(); }
    kinetic(ws, t, { lines, x: -bw + 40, y: 80, size: 54, weight: 700, fam: 'InterUI', color: mix('#ffffff', th.sub, fade), align: 'left', early: 0.1 });
    c.restore();
  }
};
// a block of squares that reads as a code to scan; it is a drawing, not a working code
function scanCode(cx, cy, sz, col) {
  const n = 9, u = sz / n, x0 = cx - sz / 2, y0 = cy - sz / 2;
  fillRR(x0 - 9, y0 - 9, sz + 18, sz + 18, 9, '#ffffff');
  c.fillStyle = col;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const corner = (i < 3 && j < 3) || (i < 3 && j > 5) || (i > 5 && j < 3);
    if (corner) continue;
    if ((i * 7 + j * 13 + i * j) % 3 === 0 || (i + j) % 5 === 0) c.fillRect(x0 + j * u + 0.5, y0 + i * u + 0.5, u - 1, u - 1);
  }
  [[0, 0], [0, 6], [6, 0]].forEach(([i, j]) => { const fx = x0 + j * u, fy = y0 + i * u; c.fillStyle = col; c.fillRect(fx, fy, 3 * u, 3 * u); c.fillStyle = '#ffffff'; c.fillRect(fx + u * 0.6, fy + u * 0.6, u * 1.8, u * 1.8); c.fillStyle = col; c.fillRect(fx + u, fy + u, u, u); });
}
// a dark pill with the spoken words in it
function pillWords(ws, t, cx, cy, th, k = 1, size = 42) {
  if (!ws.length) return;
  const lines = layout(ws, size, 700, 'InterUI', 580, false, true, true), bw = lines[0].w + 76;
  c.save(); c.translate(cx, cy); c.scale(k, k); card(-bw / 2, -44, bw, 88, 44, th.ink, 0.2);
  kinetic(ws, t, { lines, x: 0, y: 14, size, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
  c.restore();
}
// b0 of "The driveway sign": a driveway half washed, a neighbour who stops and asks for a card, and no card to give
K.driveway = (s, T0, t, th) => {
  const ak = s.ask != null ? E.inOut(clamp((t - s.ask + 0.15) / 0.5)) : 0;
  const ek = spring(T0, 1.7, 0.7);
  // the house front and its garage door
  fillRR(170, 470, 740, 340, 18, rgba(th.ink, 0.06));
  for (let i = 1; i < 3; i++) fillRR(170, 470 + i * 110, 740, 6, 3, rgba(th.ink, 0.08));
  for (let i = 0; i < 4; i++) fillRR(250 + i * 180, 506, 100, 50, 10, rgba('#ffffff', 0.55));
  // the lawn, and the driveway that runs down to the sidewalk
  c.fillStyle = '#a9c98a'; c.fillRect(0, 800, 1080, 1120); c.fillStyle = rgba('#000000', 0.06); c.fillRect(0, 800, 1080, 8);
  const drive = () => { c.beginPath(); c.moveTo(250, 800); c.lineTo(830, 800); c.lineTo(1010, 1920); c.lineTo(40, 1920); c.closePath(); };
  drive(); c.fillStyle = '#9d968a'; c.fill();
  c.save(); drive(); c.clip();
  for (let i = 0; i < 26; i++) { c.beginPath(); c.ellipse(80 + (i * 173) % 900, 830 + (i * 97) % 480, 50 + (i % 4) * 22, 22 + (i % 3) * 10, (i % 5) * 0.3, 0, TAU); c.fillStyle = rgba('#5e584e', 0.16); c.fill(); }
  // the washed part: a clean band that grows from the left while the washer runs
  const run = clamp(Math.min(T0, s.ask != null ? s.ask - (t - T0) : 99) / 6);
  const edge = lerp(330, 560, run);
  c.fillStyle = '#e6e1d6'; c.beginPath(); c.moveTo(0, 800); c.lineTo(edge - 40, 800);
  for (let i = 0; i <= 13; i++) c.lineTo(edge + (i % 2 ? 22 : -12) + i * 5, 808 + i * 40);
  c.lineTo(0, 1340); c.closePath(); c.fill();
  c.restore();
  // the sidewalk and the road
  c.fillStyle = '#d8d2c6'; c.fillRect(0, 1236, 1080, 96); c.fillStyle = rgba('#000000', 0.07); c.fillRect(0, 1236, 1080, 6);
  for (let i = 0; i < 7; i++) c.fillRect(60 + i * 170, 1236, 4, 96);
  c.fillStyle = '#8d9097'; c.fillRect(0, 1332, 1080, 600); for (let i = 0; i < 6; i++) fillRR(40 + i * 190, 1610, 110, 12, 6, rgba('#ffffff', 0.5));
  // the washer: an arm from the right, the lance, and the fan of water
  const still = ak > 0, sw = still ? 0 : Math.sin(t * 3.1), tx = edge + 70 + sw * 16, ty = 1010 + sw * 70;
  c.save(); c.translate((1 - ek) * 500, 0);
  if (!still) {
    c.save(); c.globalAlpha *= 0.55; c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(tx, ty); c.lineTo(tx - 150, ty + 40 + Math.sin(t * 17) * 6); c.lineTo(tx - 110, ty + 120); c.closePath(); c.fill(); c.restore();
    for (let i = 0; i < 7; i++) { const a = (t * 2.4 + i / 7) % 1; circle(tx - 120 - a * 60 + (i % 3) * 14, ty + 60 + (i * 31) % 70 - a * 40, 5 + (i % 2) * 3, rgba('#ffffff', 0.7 * (1 - a))); }
  }
  c.lineCap = 'round';
  c.strokeStyle = '#e0a58a'; c.lineWidth = 70; c.beginPath(); c.moveTo(900, 1158); c.lineTo(1120, 1250); c.stroke();
  c.strokeStyle = th.accent; c.lineWidth = 88; c.beginPath(); c.moveTo(1010, 1205); c.lineTo(1140, 1262); c.stroke();
  c.strokeStyle = '#2b3138'; c.lineWidth = 16; c.beginPath(); c.moveTo(tx + 14, ty + 4); c.lineTo(880, 1150); c.stroke();
  c.strokeStyle = '#f2b01e'; c.lineWidth = 22; c.beginPath(); c.moveTo(tx, ty); c.lineTo(tx + 26, ty + 6); c.stroke();
  circle(876, 1150, 44, '#e0a58a');
  c.restore();
  // the neighbour, who stops on the sidewalk to watch
  if (s.watch != null && t > s.watch - 0.3) {
    const wk = E.out(clamp((t - s.watch + 0.3) / 0.7)), nx = lerp(-140, 215, wk), bob = wk < 1 ? Math.abs(Math.sin(t * 9)) * 8 : 0;
    c.save(); c.translate(nx, 1300 - bob);
    c.fillStyle = rgba('#000000', 0.14); c.beginPath(); c.ellipse(0, bob + 2, 70, 12, 0, 0, TAU); c.fill();
    fillRR(-40, -70, 32, 70, 12, '#2f3b4d'); fillRR(8, -70, 32, 70, 12, '#2f3b4d');
    fillRR(-60, -250, 120, 196, 44, '#5f7fa3');
    circle(0, -292, 46, '#d9a184'); c.beginPath(); c.arc(0, -300, 47, Math.PI * 1.05, Math.PI * 1.95); c.lineTo(0, -318); c.closePath(); c.fillStyle = '#4a3528'; c.fill();
    c.restore();
  }
  if (ak > 0) { c.fillStyle = rgba('#f5eee2', 0.4 * ak); c.fillRect(0, 360, 1080, 1560); }
  // the question, in a bubble over the neighbour; then the card that is not there
  if (s.ask != null && t > s.ask - 0.15) {
    const k = spring(t - s.ask + 0.15, 2.2, 0.6);
    const ws = words(s.askWords), lines = layout(ws, 50, 700, 'InterUI', 600, false, true), bw = lines[0].w + 76;
    c.save(); c.translate(150, 850); c.scale(k, k); c.globalAlpha *= clamp((t - s.ask + 0.15) / 0.2);
    poly([70, -8, 130, -8, 78, 62], '#ffffff');
    card(0, -124, bw, 124, 40, '#ffffff', 0.14);
    kinetic(ws, t, { lines, x: 38, y: -44, size: 50, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none' });
    c.restore();
  }
  if (s.say != null && t > s.say - 0.15) {
    const Tk = t - s.say + 0.15, k = spring(Tk, 2.2, 0.6);
    c.save(); c.translate(600, 570); c.scale(k, k); c.rotate(-0.05); c.globalAlpha *= clamp(Tk / 0.2);
    fillRR(-190, -100, 380, 200, 22, rgba('#ffffff', 0.7));
    c.setLineDash([16, 12]); c.strokeStyle = rgba(th.ink, 0.45); c.lineWidth = 5; rr(-190, -100, 380, 200, 22); c.stroke(); c.setLineDash([]);
    kinetic(words(s.sayWords), t, { x: 0, y: 20, size: 58, weight: 800, fam: th.display, color: th.accent, align: 'center', maxW: 340, cap: true });
    c.restore();
  }
};
// b0 of "The first list": nine lawns, a question over each, and the whole list held in one head
K.lawns = (s, T0, t, th) => {
  const hk = s.head != null ? E.inOut(clamp((t - s.head + 0.15) / 0.5)) : 0;
  const gx = 175, gy = 470, cw = 190, gap = 20;
  for (let i = 0; i < 9; i++) {
    const k = spring(T0 - 0.15 - i * 0.12, 2, 0.62); if (k <= 0) continue;
    const x = gx + (i % 3) * (cw + gap), y = gy + Math.floor(i / 3) * (cw + gap);
    c.save(); c.globalAlpha *= lerp(1, 0.28, hk); c.translate(x + cw / 2, y + cw / 2); c.scale(k, k); c.translate(-cw / 2, -cw / 2);
    card(0, 0, cw, cw, 22, '#a9c98a', 0.12);
    c.save(); rr(0, 0, cw, cw, 22); c.clip();
    for (let j = 0; j < 5; j++) { c.fillStyle = j % 2 ? rgba('#ffffff', 0.12) : rgba('#000000', 0.05); c.fillRect(j * cw / 5, 0, cw / 5, cw); }
    c.restore();
    const hc = ['#f1e7d6', '#e3ecd5', '#ead9de'][i % 3], rc = ['#b0584a', '#5f7fa3', '#7a6a58'][(i * 2 + Math.floor(i / 3)) % 3];
    fillRR(54, 70, 82, 62, 8, hc); poly([40, 74, 95, 28, 150, 74], rc); fillRR(86, 98, 20, 34, 4, shade(hc, -0.3));
    c.restore();
    if (s.who != null && hk < 1) {
      const q = spring(t - s.who + 0.1 - i * 0.05, 2.4, 0.5);
      if (q > 0) { c.save(); c.globalAlpha *= 1 - hk; c.translate(x + cw - 34, y + 36); c.scale(q, q); circle(0, 0, 27, th.accent); T('?', 0, 15, { size: 42, weight: 800, color: '#ffffff', align: 'center' }); c.restore(); }
    }
  }
  const my = gy + (3 * cw + 2 * gap) / 2;
  if (hk > 0) {
    const k = spring(t - s.head + 0.15, 2, 0.6);
    c.save(); c.translate(CX, my); c.scale(k, k);
    card(-150, -150, 300, 300, 150, th.paper, 0.2); ic('person', 0, 12, 170, th.ink, 0.07);
    c.restore();
    for (let i = 0; i < 9; i++) {
      const a = i * TAU / 9 + t * 0.45, r = 215 + Math.sin(t * 1.7 + i) * 10, dk = spring(t - s.head - i * 0.05, 2.4, 0.5);
      c.save(); c.translate(CX + Math.cos(a) * r, my + Math.sin(a) * r * 0.92); c.scale(dk, dk); circle(0, 0, 22, '#7fae5c'); ic('house', 0, -1, 22, '#ffffff', 0.13); c.restore();
    }
  }
  if (s.who != null && t > s.who - 0.15) {
    const head = s.head != null && t > s.head - 0.15;
    c.save(); c.globalAlpha *= lerp(1, 0.55, hk); pillWords(words(s.whoWords), t, CX, 1138, th, spring(t - s.who + 0.15, 2.2, 0.6), 44); c.restore();
    if (head) pillWords(words(s.headWords), t, CX, 1240, th, spring(t - s.head + 0.15, 2.2, 0.6), 44);
  }
};
// a planter box of wooden slats with green growing out of it; (x, y) is the middle of its base
function planter(x, y, w, h, t, seed = 0) {
  c.save(); c.translate(x, y);
  for (let i = 0; i < 5; i++) { const px = -w / 2 + (i + 0.5) * w / 5, r = h * (0.3 + ((i + seed) % 3) * 0.07); circle(px, -h - r * 0.4 + Math.sin(t * 1.2 + i + seed) * 2, r, ['#7fae5c', '#6b9c4d', '#8fbf6a'][(i + seed) % 3]); }
  fillRR(-w / 2, -h, w, h, 8, '#c89a6a');
  const n = Math.max(2, Math.round(h / 34));
  for (let i = 1; i < n; i++) { c.fillStyle = rgba('#5a3d22', 0.28); c.fillRect(-w / 2, -h + i * h / n - 2, w, 4); }
  fillRR(-w / 2 - 6, -h - 6, w + 12, 16, 6, '#a97c50');
  c.restore();
}
function priceTag(wBar, th) {
  c.beginPath(); c.moveTo(-150, 0); c.lineTo(-100, -70); c.lineTo(150, -70); c.lineTo(150, 70); c.lineTo(-100, 70); c.closePath();
  c.fillStyle = '#ffffff'; c.fill(); c.strokeStyle = rgba(th.ink, 0.25); c.lineWidth = 4; c.stroke();
  circle(-104, 0, 12, rgba(th.ink, 0.25));
  T('$', -70, 28, { size: 84, weight: 800, color: th.accent });
  fillRR(-8, -22, wBar, 44, 12, rgba(th.ink, 0.8));
}
// b0 of "The price you make up": a workbench with three planter boxes, someone asks the price, and the price changes every time
K.bench = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7);
  fillRR(150, 520, 780, 12, 6, rgba(th.ink, 0.12));
  [['wrench', 230], ['pencil', 340], ['plank', 470]].forEach(([n, x]) => ic(n, x, 462, 66, rgba(th.ink, 0.2), 0.08));
  c.fillStyle = rgba(th.ink, 0.06); c.fillRect(0, 1364, 1080, 600);
  c.save(); c.translate(0, (1 - ek) * 500);
  fillRR(120, 1130, 840, 34, 10, '#8a623c'); fillRR(160, 1164, 30, 200, 6, '#6f4d2e'); fillRR(880, 1164, 30, 200, 6, '#6f4d2e'); fillRR(160, 1240, 750, 18, 6, rgba('#6f4d2e', 0.7));
  [[250, 130, 96], [445, 180, 132], [690, 250, 176]].forEach(([x, w, h], i) => { const k = spring(T0 - 0.2 - i * 0.15, 2, 0.6); c.save(); c.translate(x, 1130); c.scale(k, k); planter(0, 0, w, h, t, i); c.restore(); });
  c.restore();
  if (s.ask != null && t > s.ask - 0.15) {
    const k = spring(t - s.ask + 0.15, 2.2, 0.6);
    const ws = words(s.askWords), lines = layout(ws, 54, 700, 'InterUI', 600, false, true), bw = lines[0].w + 76;
    c.save(); c.translate(150, 700); c.scale(k, k); c.globalAlpha *= clamp((t - s.ask + 0.15) / 0.2);
    poly([70, -8, 130, -8, 78, 58], '#ffffff');
    card(0, -128, bw, 128, 40, '#ffffff', 0.14);
    kinetic(ws, t, { lines, x: 38, y: -44, size: 54, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none' });
    c.restore();
  }
  if (s.say != null && t > s.say - 0.15) {
    const Tk = t - s.say + 0.15, k = spring(Tk, 2.2, 0.6), flip = Math.floor(Math.max(0, Tk) / 0.5);
    c.save(); c.translate(668, 646); c.scale(k * 0.92, k * 0.92); c.rotate(0.06 + Math.sin(t * 2) * 0.02); c.globalAlpha *= clamp(Tk / 0.2);
    priceTag(54 + (flip * 47) % 78, th);
    c.restore();
    pillWords(words(s.sayWords), t, 570, 772, th, spring(Tk - 0.2, 2.2, 0.6), 40);
  }
};
function sparkle(x, y, r, col) { const q = r * 0.26; poly([x, y - r, x + q, y - q, x + r, y, x + q, y + q, x, y + r, x - q, y + q, x - r, y, x - q, y - q], col); }
// b0 of "The awkward part": a car that shines, the job done, and the owner who has to ask to be paid
K.shine = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7), dk = s.done != null ? E.out(clamp((t - s.done) / 0.6)) : 0;
  fillRR(220, 470, 740, 330, 18, rgba(th.ink, 0.06)); for (let i = 1; i < 3; i++) fillRR(220, 470 + i * 108, 740, 6, 3, rgba(th.ink, 0.08));
  for (let i = 0; i < 4; i++) fillRR(300 + i * 180, 506, 100, 50, 10, rgba('#ffffff', 0.55));
  c.fillStyle = '#d3ccbe'; c.fillRect(0, 1060, 1080, 860); c.fillStyle = rgba('#000000', 0.06); c.fillRect(0, 1060, 1080, 8);
  c.save(); c.translate(CX + 50 + (1 - ek) * 800, 1090);
  c.fillStyle = rgba('#000000', 0.16); c.beginPath(); c.ellipse(0, 8, 340, 22, 0, 0, TAU); c.fill();
  const body = mix('#5b7391', '#6f97c6', dk);
  c.fillStyle = body; c.beginPath(); c.moveTo(-330, -40); c.lineTo(-324, -118); c.quadraticCurveTo(-300, -150, -232, -156); c.lineTo(-152, -250); c.quadraticCurveTo(-132, -268, -92, -270); c.lineTo(108, -270); c.quadraticCurveTo(150, -268, 180, -240); c.lineTo(250, -160); c.quadraticCurveTo(320, -150, 334, -110); c.lineTo(338, -40); c.closePath(); c.fill();
  c.fillStyle = mix('#c9d6e0', '#e6f2fa', dk);
  c.beginPath(); c.moveTo(-205, -160); c.lineTo(-140, -238); c.lineTo(-10, -240); c.lineTo(-10, -160); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(14, -160); c.lineTo(14, -240); c.lineTo(104, -240); c.quadraticCurveTo(134, -238, 156, -214); c.lineTo(204, -160); c.closePath(); c.fill();
  fillRR(-336, -72, 676, 22, 8, shade(body, -0.25)); fillRR(-64, -132, 46, 10, 5, shade(body, -0.3));
  fillRR(318, -122, 22, 26, 8, '#f6e7a8'); fillRR(-334, -124, 16, 30, 6, '#d9534a');
  [-200, 200].forEach((wx) => { circle(wx, -30, 66, '#1d2126'); circle(wx, -30, 34, '#c9ced6'); circle(wx, -30, 10, '#1d2126'); });
  if (dk < 1) {
    // the cloth, still working, and the suds it leaves
    const wx = Math.sin(t * 2.6) * 150 - 20, wy = -205 + Math.cos(t * 5.2) * 18;
    for (let i = 0; i < 7; i++) circle(-230 + (i * 71) % 460, -110 - (i * 37) % 110 + Math.sin(t * 1.5 + i) * 4, 12 + (i % 3) * 6, rgba('#ffffff', 0.55 * (1 - dk)));
    c.save(); c.globalAlpha *= 1 - dk; c.lineCap = 'round';
    c.strokeStyle = rgba('#ffffff', 0.7); c.lineWidth = 6; [-1, 1].forEach((d) => { c.beginPath(); c.arc(wx + d * 70, wy, 22, d > 0 ? -0.7 : Math.PI - 0.7, d > 0 ? 0.7 : Math.PI + 0.7); c.stroke(); });
    fillRR(wx - 48, wy - 32, 96, 64, 18, '#f2b01e'); fillRR(wx - 48, wy + 8, 96, 24, 12, '#d9960f'); c.restore();
  } else {
    [[-250, -190, 30], [-60, -292, 38], [150, -206, 26], [286, -128, 30], [-150, -96, 22]].forEach(([sx, sy, r], i) => { const a = 0.6 + 0.4 * Math.sin(t * 3 + i * 1.7); sparkle(sx, sy, r * a, rgba('#ffffff', 0.95)); });
  }
  c.restore();
  // the car's owner comes out to look
  if (s.owner != null && t > s.owner - 0.3) {
    const wk = E.out(clamp((t - s.owner + 0.3) / 0.7)), nx = lerp(-140, 150, wk), bob = wk < 1 ? Math.abs(Math.sin(t * 9)) * 8 : 0;
    c.save(); c.translate(nx, 1310 - bob);
    c.fillStyle = rgba('#000000', 0.14); c.beginPath(); c.ellipse(0, bob + 2, 70, 12, 0, 0, TAU); c.fill();
    fillRR(-40, -70, 32, 70, 12, '#3b3340'); fillRR(8, -70, 32, 70, 12, '#3b3340');
    fillRR(-60, -250, 120, 196, 44, '#b86a4b');
    circle(0, -292, 46, '#c9906e'); c.beginPath(); c.arc(0, -300, 47, Math.PI * 1.05, Math.PI * 1.95); c.lineTo(0, -318); c.closePath(); c.fillStyle = '#2a211c'; c.fill();
    c.restore();
  }
  if (s.part != null && t > s.part - 0.15) pillWords(words(s.partWords), t, CX, 600, th, spring(t - s.part + 0.15, 2.2, 0.6), 46);
  if (s.ask != null && t > s.ask - 0.15) {
    const Tk = t - s.ask + 0.15, k = spring(Tk, 2.2, 0.6);
    c.save(); c.translate(CX, 716); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2);
    kinetic(words(s.askWords), t, { x: 0, y: 0, size: 64, weight: 800, fam: th.display, color: th.accent, align: 'center', maxW: 680, cap: true, bare: true });
    c.restore();
  }
};
// a small van from the side, a flat pack strapped to its roof
function vanSide(x, y, s, col, t, moving) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const bob = moving ? Math.sin(t * 14) * 2 : 0;
  c.fillStyle = rgba('#000000', 0.16); c.beginPath(); c.ellipse(10, 8, 210, 14, 0, 0, TAU); c.fill();
  c.translate(0, bob);
  fillRR(-150, -226, 220, 32, 6, '#c89a6a'); fillRR(-150, -214, 220, 5, 2, rgba('#5a3d22', 0.3));
  line(-96, -228, -96, -190, '#3b3340', 6); line(16, -228, 16, -190, '#3b3340', 6);
  fillRR(-184, -192, 300, 152, 18, col);
  c.fillStyle = col; c.beginPath(); c.moveTo(108, -152); c.lineTo(150, -152); c.quadraticCurveTo(188, -148, 198, -98); c.lineTo(204, -40); c.lineTo(108, -40); c.closePath(); c.fill();
  c.fillStyle = '#dcebf3'; c.beginPath(); c.moveTo(124, -138); c.lineTo(150, -138); c.quadraticCurveTo(172, -134, 181, -98); c.lineTo(124, -98); c.closePath(); c.fill();
  fillRR(-188, -64, 396, 24, 8, shade(col, -0.25)); fillRR(190, -88, 14, 20, 5, '#f6e7a8');
  for (let i = 0; i < 3; i++) fillRR(-150 + i * 20, -150, 8, 60, 4, rgba('#ffffff', 0.16));
  c.translate(0, -bob);
  [-112, 132].forEach((wx) => { circle(wx, -30, 40, '#1d2126'); circle(wx, -30, 19, '#c9ced6'); const a = moving ? t * 12 : 0.6; line(wx - Math.cos(a) * 16, -30 - Math.sin(a) * 16, wx + Math.cos(a) * 16, -30 + Math.sin(a) * 16, '#1d2126', 4); });
  c.restore();
}
// b0 of "Ninety minutes away": a job far down the road, a yes, and the Saturday that leaves with it
K.road = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7), go = s.say != null ? Math.max(0, t - s.say - 0.25) : 0, d = 520 * Math.pow(go, 1.35);
  // how far it is: home, a long dashed way, the job
  const sy = 520, jk = s.job != null ? E.inOut(clamp((t - s.job + 0.1) / 0.9)) : 0;
  circle(178, sy, 40, th.paper); ic('house', 178, sy, 44, th.ink, 0.1);
  if (jk > 0) {
    c.strokeStyle = rgba(th.ink, 0.55); c.lineWidth = 7; c.lineCap = 'round'; c.setLineDash([4, 22]); c.beginPath(); c.moveTo(236, sy); c.lineTo(236 + 494 * jk, sy); c.stroke(); c.setLineDash([]);
    const pk = spring(t - s.job - 0.55, 2.3, 0.5);
    if (pk > 0) { c.save(); c.translate(778, sy); c.scale(pk, pk); circle(0, 0, 44, th.accent); ic('pin', 0, 0, 46, '#ffffff', 0.11); c.restore(); }
    const bk = spring(t - s.job - 0.1, 2.2, 0.6), ws = words(s.jobWords), lines = layout(ws, 54, 700, 'InterUI', 600, false, true, true), bw = lines[0].w + 76;
    c.save(); c.translate(808, 716); c.scale(bk, bk); c.globalAlpha *= clamp((t - s.job + 0.1) / 0.2);
    poly([-90, -126, -30, -126, -44, -186], '#ffffff'); card(-bw, -128, bw, 128, 40, '#ffffff', 0.14);
    kinetic(ws, t, { lines, x: -bw + 38, y: -44, size: 54, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none' });
    c.restore();
  }
  // the ground, the road and what slides past
  c.fillStyle = '#d9cfbb'; c.fillRect(0, 1150, 1080, 800);
  c.fillStyle = '#6a655e'; c.fillRect(0, 1196, 1080, 120);
  for (let i = 0; i < 9; i++) { const dx = ((i * 170 - d) % 1530 + 1530) % 1530 - 220; fillRR(dx, 1250, 90, 10, 5, rgba('#fff7dd', 0.7)); }
  c.fillStyle = rgba('#000000', 0.07); c.fillRect(0, 1150, 1080, 8);
  for (let i = 0; i < 10; i++) { const tx = 1180 + i * 520 - d * 0.8; if (tx > -120 && tx < 1200) { fillRR(tx - 8, 1060, 16, 92, 6, '#7a5a3c'); circle(tx, 1030, 56, '#86b06a'); circle(tx - 34, 1060, 36, '#74a058'); circle(tx + 36, 1064, 34, '#93bd78'); } }
  c.save(); c.translate(0, (1 - ek) * 500);
  // home: the house and one finished wardrobe, left behind when the van goes
  const hx = 250 - d;
  if (hx > -400) {
    fillRR(hx - 130, 960, 260, 192, 6, '#f2e6d2'); poly([hx - 160, 966, hx, 856, hx + 160, 966], '#b5523a'); fillRR(hx - 26, 1052, 52, 100, 6, '#8a623c'); fillRR(hx + 50, 1010, 54, 50, 6, '#bcd7ea'); fillRR(hx - 104, 1010, 54, 50, 6, '#bcd7ea');
    const wx = 800 - d; fillRR(wx - 70, 936, 140, 216, 8, '#c89a6a'); line(wx, 944, wx, 1144, rgba('#5a3d22', 0.4), 4); circle(wx - 12, 1046, 6, '#5a3d22'); circle(wx + 12, 1046, 6, '#5a3d22'); fillRR(wx - 76, 928, 152, 14, 6, '#a97c50');
  }
  vanSide(500, 1240, 0.9, '#3f6f8f', t, go > 0);
  c.restore();
  if (s.say != null && t > s.say - 0.15) pillWords(words(s.sayWords), t, 330, 852, th, spring(t - s.say + 0.15, 2.2, 0.6), 46);
  // the calendar leaf that leaves
  if (s.gone != null && t > s.gone - 0.15) {
    const Tk = t - s.gone + 0.15, k = spring(Tk, 2.2, 0.6), fl = s.fly != null ? E.in(clamp((t - s.fly - 0.3) / 0.9)) : 0;
    c.save(); c.translate(680 + fl * 420, 916 - fl * 520); c.rotate(-0.05 + fl * 1.1); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2) * (1 - fl * fl);
    card(-140, -100, 280, 200, 18, '#ffffff', 0.18); fillRR(-140, -100, 280, 56, 18, th.accent); c.fillStyle = th.accent; c.fillRect(-140, -70, 280, 26);
    circle(-70, -72, 9, '#ffffff'); circle(70, -72, 9, '#ffffff');
    kinetic(words(s.goneWords), t, { x: 0, y: 44, size: 50, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', bare: true });
    c.restore();
  }
};
function guitar(x, y, s, rot = 0) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  fillRR(-12, -330, 24, 200, 4, '#5a3d22'); fillRR(-19, -384, 38, 62, 9, '#3b2a1a');
  [-27, 27].forEach((dx) => [0, 1, 2].forEach((i) => circle(dx, -370 + i * 18, 6, '#d8c9a8')));
  circle(0, -92, 56, '#c98a3c'); circle(0, 0, 78, '#c98a3c'); fillRR(-40, -92, 80, 60, 20, '#c98a3c');
  circle(0, -52, 24, '#3b2a1a'); c.strokeStyle = '#e9c98c'; c.lineWidth = 4; c.beginPath(); c.arc(0, -52, 30, 0, TAU); c.stroke();
  fillRR(-30, 22, 60, 12, 4, '#3b2a1a');
  for (let i = 0; i < 6; i++) line(-7.5 + i * 3, -330, -15 + i * 6, 26, rgba('#fff5dc', 0.85), 1.6);
  c.restore();
}
function chairSide(x, y, col, flip = 1) {
  c.save(); c.translate(x, y); c.scale(flip, 1);
  fillRR(-70, -150, 140, 22, 8, col); fillRR(-70, -150, 18, 150, 6, col); fillRR(52, -150, 18, 150, 6, col); fillRR(-70, -330, 18, 190, 6, col); fillRR(-70, -330, 140, 60, 12, col);
  c.restore();
}
// b0 of "Ten minutes before": the lesson room in the evening, one chair waiting, and the text that empties it
K.lesson = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7), tk = s.text != null ? t - s.text + 0.15 : -1;
  // the evening window (it gives way to the text) and the clock at ten to
  const wk = tk > 0 ? 1 - clamp(tk / 0.25) : 1;
  if (wk > 0) {
    c.save(); c.globalAlpha *= wk;
    fillRR(560, 470, 270, 250, 16, '#243049'); circle(760, 540, 34, '#f6e9b8'); circle(774, 532, 30, '#243049');
    [[610, 520], [660, 590], [730, 650], [600, 670]].forEach(([sx, sy2], i) => sparkle(sx, sy2, 8 + 3 * Math.sin(t * 2 + i), rgba('#ffffff', 0.8)));
    c.strokeStyle = '#fffdf8'; c.lineWidth = 10; rr(560, 470, 270, 250, 16); c.stroke(); line(695, 470, 695, 720, '#fffdf8', 8); line(560, 595, 830, 595, '#fffdf8', 8);
    c.restore();
  }
  const ck = s.ten != null ? clamp((t - s.ten + 0.2) / 0.3) : 0, qx = 250, qy = 596, qr = 100;
  circle(qx, qy, qr, '#ffffff'); c.strokeStyle = th.ink; c.lineWidth = 8; c.beginPath(); c.arc(qx, qy, qr, 0, TAU); c.stroke();
  for (let i = 0; i < 12; i++) { const a = i * TAU / 12; line(qx + Math.cos(a) * (qr - 22), qy + Math.sin(a) * (qr - 22), qx + Math.cos(a) * (qr - 11), qy + Math.sin(a) * (qr - 11), rgba(th.ink, 0.45), 4); }
  if (ck > 0) { c.fillStyle = rgba(th.accent, 0.3 * ck); c.beginPath(); c.moveTo(qx, qy); c.arc(qx, qy, qr - 12, -Math.PI / 2 - TAU / 6, -Math.PI / 2); c.closePath(); c.fill(); }
  { const am = -Math.PI / 2 - TAU / 6, ah = -Math.PI / 2 - TAU / 12 * 0.17; line(qx, qy, qx + Math.cos(ah) * 48, qy + Math.sin(ah) * 48, th.ink, 9); line(qx, qy, qx + Math.cos(am) * 74, qy + Math.sin(am) * 74, ck > 0 ? th.accent : th.ink, 7); circle(qx, qy, 8, th.ink); }
  if (s.ten != null && t > s.ten - 0.15) pillWords(words(s.tenWords), t, CX, 786, th, spring(t - s.ten + 0.15, 2.2, 0.6), 38);
  // the floor, the rug, two chairs, the stand and the guitar
  c.fillStyle = '#e4d6bd'; c.fillRect(0, 1250, 1080, 700); c.fillStyle = rgba('#000000', 0.06); c.fillRect(0, 1250, 1080, 8);
  c.fillStyle = rgba(th.accent, 0.2); c.beginPath(); c.ellipse(CX, 1282, 360, 30, 0, 0, TAU); c.fill();
  c.save(); c.translate(0, (1 - ek) * 500);
  chairSide(350, 1262, '#7a5a3c'); chairSide(700, 1262, '#7a5a3c', -1);
  guitar(214, 1166, 0.66, 0.1);
  line(524, 1262, 524, 1010, '#3b3340', 8); line(484, 1262, 524, 1200, '#3b3340', 6); line(564, 1262, 524, 1200, '#3b3340', 6);
  c.save(); c.translate(524, 990); c.rotate(-0.08); fillRR(-62, -52, 124, 86, 8, '#fffdf8'); for (let i = 0; i < 4; i++) line(-48, -34 + i * 16, 48, -34 + i * 16, rgba(th.ink, 0.3), 2); note(-20, -14, 0.5, th.ink); note(18, -6, 0.5, th.ink); c.restore();
  // the student who was coming: an outline that fades when the text arrives
  const gk = tk > 0 ? 1 - E.out(clamp(tk / 0.6)) : 1;
  if (gk > 0) { c.save(); c.globalAlpha *= gk * 0.6; c.setLineDash([12, 10]); c.strokeStyle = th.ink; c.lineWidth = 5; c.beginPath(); c.arc(700, 884, 44, 0, TAU); c.stroke(); rr(646, 940, 108, 172, 40); c.stroke(); c.setLineDash([]); c.restore(); }
  c.restore();
  // the text
  if (tk > 0) {
    const k = spring(tk, 2.3, 0.5), buzz = Math.sin(tk * 60) * 7 * Math.max(0, 1 - tk / 0.5);
    const ws = words(s.textWords), lines = layout(ws, 48, 700, 'InterUI', 330, false, true, true), bw = Math.max(...lines.map((l) => l.w)) + 150, bh = 70 + lines.length * 56;
    c.save(); c.translate(832 - bw / 2 + buzz, 470 + bh / 2); c.scale(k, k); c.globalAlpha *= clamp(tk / 0.2);
    card(-bw / 2, -bh / 2, bw, bh, 34, '#ffffff', 0.22); circle(-bw / 2 + 58, 0, 34, th.accent); ic('chat', -bw / 2 + 58, 2, 38, '#ffffff', 0.11);
    kinetic(ws, t, { lines, x: -bw / 2 + 112, y: -bh / 2 + 76, size: 48, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none', lh: 56 });
    c.restore();
  }
};
function mower(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  line(118, -78, 262, -300, '#6b7078', 12); line(236, -306, 290, -292, '#2a2d33', 16);
  fillRR(-170, -92, 330, 74, 26, '#c9442e'); fillRR(-170, -40, 330, 22, 10, '#a53420');
  fillRR(-70, -160, 140, 76, 14, '#3b3f46'); fillRR(-46, -182, 60, 26, 8, '#2a2d33'); circle(40, -122, 18, '#e9e6df'); circle(40, -122, 7, '#c9442e');
  [-118, 112].forEach((wx) => { circle(wx, -8, 44, '#2a2d33'); circle(wx, -8, 17, '#aab0b8'); });
  c.restore();
}
// b0 of "Sorry, I am full": a mower on the shed floor, May on the wall, every phone ringing at once, and the answer that sends them away
K.shed = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7), sayK = s.say != null ? t - s.say + 0.15 : -1;
  // the shed: plank wall, a shelf, the floor
  for (let i = 0; i < 8; i++) fillRR(i * 140 - 20, 300, 132, 860, 0, i % 2 ? '#e7d9c2' : '#e2d3ba');
  fillRR(96, 838, 300, 16, 6, '#8a623c'); [[130, '#c9442e'], [190, '#3f6f8f'], [252, '#e0a020'], [318, '#5c8f4e']].forEach(([bx, col]) => { fillRR(bx, 782, 44, 56, 8, col); fillRR(bx + 12, 768, 20, 16, 4, '#2a2d33'); });
  c.fillStyle = '#cdbfa6'; c.fillRect(0, 1150, 1080, 800); c.fillStyle = rgba('#000000', 0.07); c.fillRect(0, 1150, 1080, 8);
  c.save(); c.translate(0, (1 - ek) * 500);
  mower(410, 1196, 1.05);
  ic('wrench', 716, 1168, 76, '#5b5f66', 0.1);
  c.restore();
  // May, on the wall
  if (s.may != null && t > s.may - 0.15) {
    const Tk = t - s.may + 0.15, k = spring(Tk, 2.2, 0.6);
    c.save(); c.translate(230, 548); c.rotate(-0.04); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2);
    card(-104, -92, 208, 184, 16, '#ffffff', 0.16); fillRR(-104, -92, 208, 52, 16, th.accent); c.fillStyle = th.accent; c.fillRect(-104, -64, 208, 24);
    circle(-52, -66, 8, '#ffffff'); circle(52, -66, 8, '#ffffff');
    kinetic(words(s.mayWords), t, { x: 0, y: 46, size: 62, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', bare: true });
    c.restore();
  }
  // everyone calls at once: six phones, ringing, until the answer turns them away
  if (s.calls != null) {
    [[452, 470], [600, 560], [742, 462], [520, 690], [690, 700], [790, 600]].forEach(([px, py], i) => {
      const Tk = t - s.calls + 0.1 - i * 0.13; if (Tk <= 0) return;
      const k = spring(Tk, 2.3, 0.5), off = sayK > 0 ? E.out(clamp((sayK - 0.5 - i * 0.12) / 0.4)) : 0, ring = off > 0 ? 0 : Math.sin(t * 34 + i * 2) * 0.12;
      c.save(); c.translate(px, py + off * 14); c.rotate(ring); c.scale(k * (1 - 0.14 * off), k * (1 - 0.14 * off)); c.globalAlpha *= 1 - 0.55 * off;
      circle(0, 0, 50, off > 0 ? mix(th.accent, '#b9b1a4', off) : th.accent); ic('phone', 0, 0, 50, '#ffffff', 0.11);
      if (off <= 0) { c.strokeStyle = rgba(th.accent, 0.5); c.lineWidth = 5; const rp = (t * 1.6 + i * 0.3) % 1; c.globalAlpha *= 1 - rp; c.beginPath(); c.arc(0, 0, 54 + rp * 26, 0, TAU); c.stroke(); }
      c.restore();
    });
  }
  // the answer
  if (sayK > 0) {
    const k = spring(sayK, 2.2, 0.6), ws = words(s.sayWords), lines = layout(ws, 58, 700, 'InterUI', 560, false, true, true), bw = Math.max(...lines.map((l) => l.w)) + 84, bh = 64 + lines.length * 66;
    c.save(); c.translate(150, 1010); c.scale(k, k); c.globalAlpha *= clamp(sayK / 0.2);
    poly([40, -4, 110, -4, 30, 56], '#ffffff'); card(0, -bh, bw, bh, 40, '#ffffff', 0.18);
    kinetic(ws, t, { lines, x: 42, y: -bh + 82, size: 58, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none', lh: 66 });
    c.restore();
  }
};
function sauceBottle(x, y, s, col, lab = '#fff3d6') {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-26, -104, 52, 104, 12, col); fillRR(-11, -146, 22, 48, 6, col); fillRR(-15, -160, 30, 20, 5, '#2b2620');
  fillRR(-19, -76, 38, 44, 7, lab); poly([0, -70, 9, -52, 0, -40, -9, -52], '#e0592b');
  c.fillStyle = rgba('#ffffff', 0.25); c.fillRect(-20, -100, 7, 92);
  c.restore();
}
// b0 of "Where do I pick it up?": a counter of bottles, people who love it, and the messages that all ask the same thing
K.sauce = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7);
  // the kitchen wall: tiles, a shelf with a pot, the counter
  for (let i = 0; i < 8; i++) for (let j = 0; j < 5; j++) fillRR(i * 136 - 4 + (j % 2) * 68 - 68, 880 + j * 54, 130, 48, 6, rgba('#ffffff', 0.4));
  // a shelf with the pot it is made in, steam rising, chillies and a jar
  fillRR(150, 640, 560, 16, 6, '#8a623c');
  for (let i = 0; i < 3; i++) { const ph = (t * 0.5 + i / 3) % 1; c.save(); c.globalAlpha *= Math.sin(Math.PI * ph) * 0.55; c.strokeStyle = '#b9a58a'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); const bx = 238 + i * 38, by = 520 - ph * 120; c.moveTo(bx, by + 40); c.bezierCurveTo(bx - 16, by + 26, bx + 16, by + 14, bx, by); c.stroke(); c.restore(); }
  fillRR(200, 548, 150, 92, 18, '#3b3f46'); fillRR(186, 536, 178, 18, 9, '#2a2d33'); fillRR(168, 566, 34, 12, 6, '#2a2d33'); fillRR(348, 566, 34, 12, 6, '#2a2d33');
  [[430, 618, -0.5], [480, 624, -0.2], [530, 616, -0.7]].forEach(([x, y, r]) => { c.save(); c.translate(x, y); c.rotate(r); c.fillStyle = '#c9342b'; c.beginPath(); c.ellipse(0, 0, 34, 11, 0, 0, TAU); c.fill(); fillRR(-46, -4, 16, 8, 4, '#4f8a3a'); c.restore(); });
  fillRR(588, 566, 76, 74, 12, rgba('#ffffff', 0.7)); fillRR(594, 590, 64, 44, 8, '#d2552b'); fillRR(584, 556, 84, 14, 5, '#8a623c');
  c.fillStyle = '#b98a5e'; c.fillRect(0, 1150, 1080, 30); c.fillStyle = '#d9c7a8'; c.fillRect(0, 1180, 1080, 800); c.fillStyle = rgba('#000000', 0.08); c.fillRect(0, 1180, 1080, 8);
  c.save(); c.translate(0, (1 - ek) * 500);
  ['#c9342b', '#d2552b', '#c9342b', '#e0902b', '#c9342b', '#d2552b', '#c9342b'].forEach((col, i) => { const k = spring(T0 - 0.2 - i * 0.07, 2.2, 0.6); c.save(); c.translate(196 + i * 96, 1150); c.scale(k, k); sauceBottle(0, 0, 1.12, col); c.restore(); });
  c.restore();
  // people love it
  if (s.love != null) [[250, 850], [470, 800], [690, 846], [360, 760], [590, 742]].forEach(([hx, hy], i) => {
    const Tk = t - s.love + 0.1 - i * 0.12; if (Tk <= 0) return;
    const fade = s.msgs != null ? 1 - clamp((t - s.msgs + 0.1) / 0.3) : 1; if (fade <= 0) return;
    const k = spring(Tk, 2.3, 0.5);
    c.save(); c.globalAlpha *= fade; c.translate(hx, hy - Math.min(Tk, 3) * 22); c.scale(k, k); heart(0, 0, 46 + (i % 2) * 14, th.accent); c.restore();
  });
  // then the messages: a pile of small ones, and the one they all are
  if (s.msgs != null && t > s.msgs - 0.1) {
    const M = [[196, 470, 190, -0.05], [600, 452, 230, 0.04], [404, 520, 170, 0.02], [690, 560, 150, -0.03], [150, 600, 210, 0.05], [520, 630, 240, -0.04], [300, 690, 180, 0.03], [640, 720, 190, 0.05], [170, 770, 200, -0.02], [470, 800, 220, 0.03], [690, 850, 150, -0.05], [250, 880, 190, 0.04]];
    const qk = s.q != null ? t - s.q + 0.15 : -1;
    M.forEach(([mx, my, mw, rot], i) => {
      const Tk = t - s.msgs + 0.1 - i * 0.11; if (Tk <= 0) return;
      const k = spring(Tk, 2.4, 0.5), dim = qk > 0 ? clamp(qk / 0.3) : 0;
      c.save(); c.translate(mx, my); c.rotate(rot); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.15) * (1 - 0.45 * dim);
      card(0, 0, mw, 76, 30, '#ffffff', 0.12); circle(38, 38, 20, ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'][i % 5]); fillRR(70, 22, mw - 100, 12, 6, rgba(th.ink, 0.55)); fillRR(70, 44, (mw - 100) * 0.6, 10, 5, rgba(th.ink, 0.25));
      c.restore();
    });
    if (qk > 0) {
      const k = spring(qk, 2.2, 0.55), ws = words(s.qWords), lines = layout(ws, 64, 700, 'InterUI', 520, false, true, true), bw = Math.max(...lines.map((l) => l.w)) + 150, bh = 70 + lines.length * 74;
      c.save(); c.translate(CX, 660); c.scale(k, k); c.globalAlpha *= clamp(qk / 0.2);
      card(-bw / 2, -bh / 2, bw, bh, 44, '#ffffff', 0.24); circle(-bw / 2 + 64, 0, 38, th.accent); ic('chat', -bw / 2 + 64, 2, 42, '#ffffff', 0.11);
      kinetic(ws, t, { lines, x: -bw / 2 + 122, y: -bh / 2 + 96, size: 64, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none', lh: 74 });
      c.restore();
    }
  }
};
function catSit(x, y, s, col, t = 0, calm = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const sw = Math.sin(t * 2.1) * 16;
  c.strokeStyle = col; c.lineWidth = 17; c.lineCap = 'round'; c.beginPath(); c.moveTo(44, -22); c.bezierCurveTo(112, -14, 116 + sw, -92, 78 + sw, -132); c.stroke();
  c.fillStyle = col; c.beginPath(); c.ellipse(0, -62, 62, 72, 0, 0, TAU); c.fill();
  c.beginPath(); c.ellipse(0, -12, 76, 26, 0, 0, TAU); c.fill();
  c.fillStyle = rgba('#ffffff', 0.85); c.beginPath(); c.ellipse(0, -56, 26, 40, 0, 0, TAU); c.fill();
  const hy = -152;
  poly([-50, hy - 14, -42, hy - 76, -8, hy - 44], col); poly([50, hy - 14, 42, hy - 76, 8, hy - 44], col);
  poly([-40, hy - 26, -37, hy - 60, -17, hy - 42], '#f0b3a3'); poly([40, hy - 26, 37, hy - 60, 17, hy - 42], '#f0b3a3');
  circle(0, hy, 52, col);
  const blink = calm > 0.5 || (t * 0.6) % 1 > 0.94;
  if (blink) { c.strokeStyle = '#2a2d33'; c.lineWidth = 5; [-20, 20].forEach((ex) => { c.beginPath(); c.arc(ex, hy - 8, 10, 0.2 * Math.PI, 0.8 * Math.PI); c.stroke(); }); }
  else [-20, 20].forEach((ex) => { c.fillStyle = '#e9c46a'; c.beginPath(); c.ellipse(ex, hy - 4, 10, 12, 0, 0, TAU); c.fill(); c.fillStyle = '#2a2d33'; c.beginPath(); c.ellipse(ex, hy - 4, 3.5, 10, 0, 0, TAU); c.fill(); });
  poly([-7, hy + 14, 7, hy + 14, 0, hy + 22], '#d98a7a');
  [-1, 1].forEach((sx) => { line(sx * 18, hy + 20, sx * 64, hy + 12, rgba('#ffffff', 0.75), 2.5); line(sx * 18, hy + 26, sx * 64, hy + 32, rgba('#ffffff', 0.75), 2.5); });
  c.restore();
}
function keyRing(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.strokeStyle = '#8f959d'; c.lineWidth = 7; c.beginPath(); c.arc(0, 0, 24, 0, TAU); c.stroke();
  [[-0.45, '#e0a020'], [0.45, '#aab0b8']].forEach(([a, kc]) => {
    c.save(); c.rotate(a); c.translate(0, 26);
    circle(0, 20, 18, kc); circle(0, 20, 6, '#efe4d3'); fillRR(-6, 34, 12, 62, 4, kc); fillRR(5, 70, 14, 8, 2, kc); fillRR(5, 84, 10, 8, 2, kc);
    c.restore();
  });
  c.restore();
}
// b0 of "Keys to a stranger": a hallway, a suitcase by the door, the keys handed to the sitter, and the cat who stays
K.cat = (s, T0, t, th) => {
  c.fillStyle = '#efe4d3'; c.fillRect(0, 300, 1080, 860);
  for (let i = 0; i < 9; i++) line(i * 130 + 40, 300, i * 130 + 40, 1140, rgba('#8a623c', 0.05), 4);
  fillRR(640, 500, 290, 640, 10, '#8a5a3a'); fillRR(664, 528, 242, 270, 8, rgba('#ffffff', 0.08)); fillRR(664, 830, 242, 270, 8, rgba('#ffffff', 0.08)); circle(884, 836, 14, '#e9c46a');
  fillRR(560, 452, 40, 16, 6, '#5b5f66');
  fillRR(0, 1128, 1080, 24, 0, '#d8c7ad');
  c.fillStyle = '#cbb79a'; c.fillRect(0, 1150, 1080, 800); c.fillStyle = rgba('#000000', 0.07); c.fillRect(0, 1150, 1080, 8);
  fillRR(616, 1158, 340, 34, 14, '#5c8f4e'); for (let i = 0; i < 9; i++) line(640 + i * 36, 1164, 640 + i * 36, 1186, rgba('#ffffff', 0.22), 3);
  // they travel: a suitcase rolls up to the door
  if (s.travel != null && t > s.travel - 0.2) {
    const Tk = t - s.travel + 0.2, k = spring(Tk, 2.2, 0.6);
    c.save(); c.translate(lerp(1240, 470, E.out(clamp(Tk / 0.9))), 1150); c.scale(k, k);
    c.strokeStyle = '#2a2d33'; c.lineWidth = 12; rr(-32, -278, 64, 54, 14); c.stroke();
    fillRR(-84, -236, 168, 226, 24, '#3f6f8f'); fillRR(-84, -156, 168, 18, 0, '#335c77'); fillRR(-60, -214, 14, 180, 6, rgba('#ffffff', 0.12));
    circle(-52, -4, 14, '#2a2d33'); circle(52, -4, 14, '#2a2d33');
    c.restore();
  }
  // the sitter, a stranger to them
  const pk = s.keys != null ? spring(t - s.keys + 0.4, 2.2, 0.6) : 0;
  if (pk > 0) { c.save(); c.translate(250, 700); c.scale(pk, pk); circle(0, 0, 92, '#ffffff'); circle(0, 0, 92, rgba(th.accent, 0.1)); ic('person', 0, 8, 110, th.ink, 0.08); c.restore(); }
  // the keys leave their hook and go to the sitter
  const kk = s.keys != null ? E.inOut(clamp((t - s.keys - 0.1) / 0.9)) : 0;
  const kx = lerp(580, 360, kk), ky = lerp(486, 610, kk) - Math.sin(Math.PI * kk) * 90;
  c.save(); c.translate(kx, ky); c.rotate(Math.sin(t * 2.4) * 0.12 * (1 - kk) - 0.3 * kk); keyRing(0, 0, 1.15); c.restore();
  if (s.keys != null && s.keysWords && t > s.keys - 0.1) {
    const k = spring(t - s.keys + 0.1, 2.2, 0.55);
    pillWords(words(s.keysWords), t, 250, 860, th, k, 48);
  }
  // and the cat
  if (s.cat != null && t > s.cat - 0.2) {
    const Tk = t - s.cat + 0.2, k = spring(Tk, 2.2, 0.55);
    c.save(); c.translate(786, 1168); c.scale(k, k); catSit(0, 0, 1.25, '#e08a3c', t); c.restore();
  }
};
function wreath(x, y, r) {
  c.save(); c.translate(x, y);
  for (let i = 0; i < 18; i++) { c.save(); c.rotate(i * TAU / 18); c.fillStyle = i % 2 ? '#2f6b3f' : '#3f8a50'; c.beginPath(); c.ellipse(r, 0, r * 0.34, r * 0.17, 0.6, 0, TAU); c.fill(); c.restore(); }
  for (let i = 0; i < 18; i++) { c.save(); c.rotate(i * TAU / 18 + 0.17); c.fillStyle = '#56a063'; c.beginPath(); c.ellipse(r * 0.84, 0, r * 0.26, r * 0.12, -0.5, 0, TAU); c.fill(); c.restore(); }
  [0.4, 1.3, 2.5, 3.6, 4.4, 5.5].forEach((a) => circle(Math.cos(a) * r * 0.96, Math.sin(a) * r * 0.96, r * 0.085, '#c9342b'));
  const by = r * 0.94;
  poly([0, by, -r * 0.36, by - r * 0.2, -r * 0.36, by + r * 0.2], '#c9342b'); poly([0, by, r * 0.36, by - r * 0.2, r * 0.36, by + r * 0.2], '#c9342b');
  poly([-4, by, -r * 0.2, by + r * 0.42, -r * 0.06, by + r * 0.38], '#a52a22'); poly([4, by, r * 0.2, by + r * 0.42, r * 0.06, by + r * 0.38], '#a52a22');
  circle(0, by, r * 0.1, '#a52a22');
  c.restore();
}
// b0 of "Can I still get one?": a garage wall of wreaths, a bench with one half made, the date, and twenty messages that ask the same thing
K.wreath = (s, T0, t, th) => {
  const ek = spring(T0, 1.7, 0.7);
  c.fillStyle = '#dde2e5'; c.fillRect(0, 300, 1080, 860);
  for (let i = 0; i < 28; i++) line(i * 40, 300, i * 40, 1150, rgba('#8a9299', 0.12), 3);
  // pegs and the wreaths hanging on them
  [[230, 520, 92], [470, 470, 80], [700, 530, 88]].forEach(([wx, wy, r], i) => {
    const k = spring(T0 - 0.15 - i * 0.1, 2.2, 0.6);
    fillRR(wx - 8, wy - r - 30, 16, 26, 5, '#6b7078');
    c.save(); c.translate(wx, wy); c.rotate(Math.sin(t * 1.2 + i) * 0.03); c.scale(k, k); wreath(0, 0, r); c.restore();
  });
  // the bench and a wreath being made
  c.fillStyle = '#9a7048'; c.fillRect(0, 1060, 1080, 34); c.fillStyle = '#c9b08a'; c.fillRect(0, 1094, 1080, 60);
  c.fillStyle = '#b9bfc4'; c.fillRect(0, 1150, 1080, 800); c.fillStyle = rgba('#000000', 0.07); c.fillRect(0, 1150, 1080, 8);
  c.save(); c.translate(0, (1 - ek) * 400);
  c.save(); c.translate(420, 1046); c.scale(1, 0.32); wreath(0, 0, 120); c.restore();
  [[650, 1040, -0.3], [700, 1048, 0.2], [610, 1052, 0.6]].forEach(([bx, by, r]) => { c.save(); c.translate(bx, by); c.rotate(r); c.fillStyle = '#3f8a50'; c.beginPath(); c.ellipse(0, 0, 44, 12, 0, 0, TAU); c.fill(); c.restore(); });
  c.save(); c.translate(820, 1044); c.rotate(-0.4); fillRR(-60, -8, 80, 16, 6, '#c9342b'); fillRR(14, -6, 50, 12, 4, '#6b7078'); c.restore();
  c.restore();
  // the date on the wall
  const qk = s.q != null ? t - s.q + 0.15 : -1;
  if (s.date != null && t > s.date - 0.15) {
    const Tk = t - s.date + 0.15, k = spring(Tk, 2.2, 0.6), dim = s.msgs != null ? clamp((t - s.msgs) / 0.4) * 0.5 : 0;
    c.save(); c.translate(880, 770); c.rotate(0.04); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2) * (1 - dim);
    card(-130, -120, 260, 240, 18, '#ffffff', 0.16); fillRR(-130, -120, 260, 58, 18, th.accent); c.fillStyle = th.accent; c.fillRect(-130, -90, 260, 28);
    circle(-66, -92, 9, '#ffffff'); circle(66, -92, 9, '#ffffff');
    kinetic(words(s.dateWords), t, { x: 0, y: 2, size: 46, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', bare: true, maxW: 220, lh: 52 });
    c.restore();
  }
  // twenty messages, then the one they all are
  if (s.msgs != null && t > s.msgs - 0.1) {
    const M = [[120, 410, 200, -0.05], [560, 380, 230, 0.04], [350, 470, 170, 0.02], [640, 520, 160, -0.03], [110, 560, 210, 0.05], [430, 600, 240, -0.04], [250, 680, 180, 0.03], [600, 690, 190, 0.05], [140, 770, 200, -0.02], [420, 800, 220, 0.03], [650, 850, 150, -0.05], [230, 890, 190, 0.04], [520, 930, 170, -0.02]];
    M.forEach(([mx, my, mw, rot], i) => {
      const Tk = t - s.msgs + 0.1 - i * 0.1; if (Tk <= 0) return;
      const k = spring(Tk, 2.4, 0.5), dim = qk > 0 ? clamp(qk / 0.3) : 0;
      c.save(); c.translate(mx, my); c.rotate(rot); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.15) * (1 - 0.5 * dim);
      card(0, 0, mw, 76, 30, '#ffffff', 0.12); circle(38, 38, 20, ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'][i % 5]); fillRR(70, 22, mw - 100, 12, 6, rgba(th.ink, 0.55)); fillRR(70, 44, (mw - 100) * 0.6, 10, 5, rgba(th.ink, 0.25));
      c.restore();
    });
    if (qk > 0) {
      const k = spring(qk, 2.2, 0.55), ws = words(s.qWords), lines = layout(ws, 64, 700, 'InterUI', 520, false, true, true), bw = Math.max(...lines.map((l) => l.w)) + 150, bh = 70 + lines.length * 74;
      c.save(); c.translate(CX, 660); c.scale(k, k); c.globalAlpha *= clamp(qk / 0.2);
      card(-bw / 2, -bh / 2, bw, bh, 44, '#ffffff', 0.24); circle(-bw / 2 + 64, 0, 38, th.accent); ic('chat', -bw / 2 + 64, 2, 42, '#ffffff', 0.11);
      kinetic(ws, t, { lines, x: -bw / 2 + 122, y: -bh / 2 + 96, size: 64, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none', lh: 74 });
      c.restore();
    }
  }
};
function houseAt(x, y, s, col, roof) {
  c.save(); c.translate(x, y); c.scale(s, s);
  poly([-70, -40, 0, -100, 70, -40], roof); fillRR(-58, -42, 116, 92, 6, col); fillRR(-16, 4, 32, 46, 4, '#8a5a3a'); fillRR(-46, -24, 26, 22, 3, '#cfe6f2'); fillRR(20, -24, 26, 22, 3, '#cfe6f2');
  c.restore();
}
// b0 of "Send me a photo": a weekend handy person drives across town just to look, then the same job priced from a photo at home
K.repair = (s, T0, t, th) => {
  c.fillStyle = '#ece6da'; c.fillRect(0, 300, 1080, 1100);
  for (let i = 0; i < 6; i++) fillRR(-40 + i * 210, 330 + (i % 2) * 40, 150, 90, 20, rgba('#c9bfae', 0.25));
  const P = (m) => [lerp(lerp(250, 300, m), lerp(300, 800, m), m), lerp(lerp(1000, 560, m), lerp(560, 600, m), m)];
  const hk = s.home != null ? clamp((t - s.home) / 0.5) : 0;
  c.save(); c.globalAlpha *= 1 - 0.65 * hk;
  c.strokeStyle = '#d8cfbf'; c.lineWidth = 46; c.lineCap = 'round'; c.beginPath(); c.moveTo(250, 1000); c.quadraticCurveTo(300, 560, 800, 600); c.stroke();
  c.setLineDash([22, 22]); c.strokeStyle = '#ffffff'; c.lineWidth = 5; c.beginPath(); c.moveTo(250, 1000); c.quadraticCurveTo(300, 560, 800, 600); c.stroke(); c.setLineDash([]);
  houseAt(200, 1090, 1.2, '#f6efe3', '#c9744a');
  [[850, 560, 0.95], [700, 430, 0.8], [930, 760, 0.85]].forEach(([hx, hy, sc], i) => { const k = spring(T0 - 0.2 - i * 0.1, 2.2, 0.6); c.save(); c.translate(hx, hy); c.scale(k, k); houseAt(0, 0, sc, '#ffffff', ['#6f8fa8', '#8aa86f', '#a87f6f'][i]); c.restore(); });
  const dm = s.drive != null ? E.inOut(clamp((t - s.drive) / 2.4)) : 0, [vx, vy] = P(dm);
  c.save(); c.translate(vx, vy - 30); circle(0, 0, 56, '#ffffff'); ic('van', 0, 0, 62, th.ink, 0.08); c.restore();
  if (s.look != null && t > s.look - 0.1) { const k = spring(t - s.look + 0.1, 2.3, 0.55); c.save(); c.translate(880, 470); c.scale(k, k); circle(0, 0, 50, th.accent); ic('search', 0, 0, 50, '#ffffff', 0.12); c.restore(); }
  c.restore();
  // priced from home: a photo arrives on the phone, and the answer goes back
  if (hk > 0) {
    const k = spring(t - s.home, 2.1, 0.6);
    c.save(); c.translate(540, 760); c.scale(k, k);
    fillRR(-130, -230, 260, 420, 36, '#1d2126'); fillRR(-118, -216, 236, 392, 26, '#f4f5f7');
    fillRR(-100, -190, 200, 140, 16, '#ffffff'); c.save(); rr(-92, -182, 184, 124, 12); c.clip(); c.fillStyle = '#e9e1d4'; c.fillRect(-92, -182, 184, 124);
    fillRR(-40, -170, 80, 100, 4, '#b48a5e'); c.save(); c.translate(-40, -170); c.rotate(0.14); fillRR(0, 0, 40, 100, 3, '#c79c6c'); c.restore(); c.restore();
    const ak = clamp((t - s.home - 0.6) / 0.3);
    c.save(); c.globalAlpha *= ak; fillRR(-40, -30, 140, 56, 20, th.accent); line(-16, -2, 76, -2, rgba('#ffffff', 0.5), 7); line(4, -2, 56, -2, '#ffffff', 7); circle(4, -2, 9, '#ffffff'); circle(56, -2, 9, '#ffffff'); c.restore();
    c.restore();
  }
  if (s.home != null && s.homeWords && t > s.home - 0.1) pillWords(words(s.homeWords), t, CX, 1060, th, spring(t - s.home + 0.1, 2.2, 0.55), 46);
};
// b0 of "Tell a friend": a tutor's table, and new students who arrive because one parent told another
K.tutor = (s, T0, t, th) => {
  c.fillStyle = '#e8eef3'; c.fillRect(0, 300, 1080, 1100);
  c.fillStyle = '#b9895c'; c.fillRect(0, 930, 1080, 40); c.fillStyle = '#c99a6b'; c.fillRect(0, 970, 1080, 500);
  const nk = spring(T0 - 0.1, 2.0, 0.65);
  c.save(); c.translate(540, 1010 + (1 - nk) * 300); c.rotate(-0.04);
  fillRR(-250, -150, 500, 300, 14, '#ffffff'); line(0, -146, 0, 146, rgba('#7a8a99', 0.35), 4);
  for (let i = 0; i < 8; i++) { line(-236, -110 + i * 32, -16, -110 + i * 32, rgba('#7fa7d6', 0.35), 2); line(16, -110 + i * 32, 236, -110 + i * 32, rgba('#7fa7d6', 0.35), 2); }
  c.strokeStyle = '#2f4a6b'; c.lineWidth = 5; c.lineCap = 'round';
  const wk = s.math != null ? clamp((t - s.math) / 1.2) : 0;
  [[-210, -118, 120], [-210, -54, 160], [-210, 10, 100], [40, -118, 150], [40, -54, 110]].forEach(([lx, ly, lw], i) => {
    const m = clamp(wk * 5 - i); if (m <= 0) return;
    c.beginPath(); for (let x = 0; x <= lw * m; x += 5) { const yy = ly + Math.sin(x * 0.22 + i) * 7; x ? c.lineTo(lx + x, yy) : c.moveTo(lx + x, yy); } c.stroke();
  });
  c.restore();
  // one parent tells another, and another
  const pos = [[220, 600], [540, 520], [860, 600]];
  pos.forEach(([px, py], i) => {
    const k = s.told != null ? spring(t - s.told + 0.3 - i * 0.45, 2.2, 0.6) : (i === 0 ? spring(T0 - 0.4, 2.2, 0.6) : 0);
    if (k <= 0) return;
    c.save(); c.translate(px, py); c.scale(k, k); circle(0, 0, 84, '#ffffff'); circle(0, 0, 84, rgba(th.accent, 0.1 + i * 0.05)); ic('person', 0, 8, 100, th.ink, 0.08); c.restore();
    if (i > 0) {
      const [qx, qy] = pos[i - 1], m = E.inOut(clamp((t - s.told + 0.3 - i * 0.45) / 0.5));
      c.save(); c.setLineDash([14, 14]); c.strokeStyle = rgba(th.ink, 0.35); c.lineWidth = 6; c.beginPath(); c.moveTo(qx + 70, qy - 30); c.quadraticCurveTo((qx + px) / 2, Math.min(qy, py) - 120, lerp(qx + 70, px - 70, m), lerp(qy - 30, py - 30, m)); c.stroke(); c.setLineDash([]); c.restore();
      const bk = spring(t - s.told - i * 0.45, 2.4, 0.5);
      if (bk > 0) { c.save(); c.translate((qx + px) / 2, Math.min(qy, py) - 110); c.scale(bk, bk); fillRR(-40, -28, 80, 56, 20, th.accent); ic('chat', 0, 0, 28, '#ffffff', 0.12); c.restore(); }
    }
  });
  if (s.never != null && s.neverWords && t > s.never - 0.1) pillWords(words(s.neverWords), t, CX, 800, th, spring(t - s.never + 0.1, 2.2, 0.55), 48);
};
function heart(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s / 40, s / 40); c.fillStyle = col;
  c.beginPath(); c.moveTo(0, 14); c.bezierCurveTo(-30, -6, -16, -32, 0, -16); c.bezierCurveTo(16, -32, 30, -6, 0, 14); c.fill(); c.restore();
}
function searchBar(x, y, w, q, k, th, h = 96) {
  card(x, y, w, h, h / 2, '#ffffff', 0.12);
  ic('search', x + 54, y + h / 2, 40, th.sub, 0.1);
  if (q) {
    const n = Math.floor(q.length * clamp(k));
    const shown = q.slice(0, n);
    const lastSpace = shown.lastIndexOf(' ');
    // only whole words go through the checked text; a half-typed word is drawn as its finished part plus a caret
    const whole = n >= q.length ? q : shown.slice(0, Math.max(0, lastSpace));
    if (whole) T(whole, x + 96, y + h / 2 + 14, { size: 40, weight: 500, color: th.ink });
    const cw = whole ? TW(whole + (n < q.length ? ' ' : ''), 40, 500) : 0;
    const partial = n < q.length ? shown.slice(lastSpace + 1) : '';
    if (partial) { c.save(); rr(x + 96 + cw, y + 10, TW(partial, 40, 500), h - 20, 0); c.clip(); T(q.slice(lastSpace + 1).split(' ')[0], x + 96 + cw, y + h / 2 + 14, { size: 40, weight: 500, color: th.ink }); c.restore(); }
    const caretX = x + 96 + cw + (partial ? TW(partial, 40, 500) : 0) + 4;
    if (k < 1.4 && Math.floor(k * 6) % 2 === 0) c.fillRect(caretX, y + 26, 3, h - 52);
  }
}
// b0: the cake, the love at work, then the search that finds nothing
K.kitchen = (s, T0, t, th) => {
  const sk = s.search ? E.inOut(clamp((t - s.search) / 0.6)) : 0;
  const garage = s.subject === 'dresser';
  if (garage) {
    // the garage: a panelled door behind, a concrete floor, a drop cloth
    c.save(); c.globalAlpha *= 1 - sk;
    fillRR(170, 470, 740, 620, 18, rgba(th.ink, 0.06));
    for (let i = 1; i < 5; i++) fillRR(170, 470 + i * 124, 740, 6, 3, rgba(th.ink, 0.08));
    for (let i = 0; i < 4; i++) fillRR(250 + i * 180, 510, 100, 54, 10, rgba('#ffffff', 0.55));
    c.restore();
    const g = c.createLinearGradient(0, 1050, 0, 1920); g.addColorStop(0, '#cfc8bb'); g.addColorStop(1, '#aaa294');
    c.save(); c.globalAlpha *= 1 - sk * 0.4; c.fillStyle = g; c.fillRect(0, 1090 - sk * 80, 1080, 900); c.fillStyle = rgba('#000000', 0.07); c.fillRect(0, 1090 - sk * 80, 1080, 8); c.restore();
    c.save(); c.globalAlpha *= 0.9 * (1 - sk * 0.5); c.beginPath(); c.ellipse(CX, lerp(1112, 1200, sk), lerp(400, 250, sk), lerp(46, 28, sk), 0, 0, TAU); c.fillStyle = '#efe6d3'; c.fill(); c.restore();
  } else {
  // counter
  const g = c.createLinearGradient(0, 1000, 0, 1920); g.addColorStop(0, '#d9b98f'); g.addColorStop(1, '#b8915f');
  c.save(); c.globalAlpha *= 1 - sk * 0.4; c.fillStyle = g; c.fillRect(0, 1050 - sk * 80, 1080, 900); c.restore();
  for (let i = 0; i < 6; i++) { c.strokeStyle = rgba('#8a6435', 0.15); c.lineWidth = 3; c.beginPath(); c.moveTo(0, 1100 + i * 40 - sk * 80); c.lineTo(1080, 1090 + i * 40 - sk * 80 + Math.sin(i) * 10); c.stroke(); }
  }
  const cy = lerp(880, 1060, sk), cs = lerp(1.2, 0.72, sk) * (1 + Math.sin(t * 1.2) * 0.005);
  if (garage) dresser(CX, cy, cs, true); else if (s.subject === 'bike') bike(CX, cy, cs, t); else cake(CX, cy, cs, t);
  // the work shines: small stars that twinkle around it
  if (garage && s.shine != null) for (let i = 0; i < 6; i++) {
    const Tk = t - s.shine - i * 0.1; if (Tk < 0) continue;
    const k = spring(Tk, 2.4, 0.5) * (0.75 + 0.25 * Math.sin(t * 4 + i * 2)) * (1 - sk);
    c.save(); c.translate(CX + [-300, 290, -250, 250, -60, 120][i], cy + [-190, -210, 60, 10, -300, -290][i]); c.scale(k, k); ic('star', 0, 0, 44 + (i % 3) * 14, '#f5b83d', 0.07); c.restore();
  }
  // hearts rise from the cake on "loves"
  if (s.loves) for (let i = 0; i < 7; i++) {
    const Tk = t - s.loves - i * 0.12;
    if (Tk < 0 || Tk > 2.2) continue;
    const a = Tk < 0.3 ? Tk / 0.3 : 1 - clamp((Tk - 1.4) / 0.8);
    c.save(); c.globalAlpha *= a * (1 - sk);
    heart(CX - 220 + i * 75 + Math.sin(Tk * 3 + i) * 14, cy - 260 - Tk * 160 - (i % 2) * 40, 34 + (i % 3) * 8, i % 2 ? th.accent : '#d8344a');
    c.restore();
  }
  if (s.search && t > s.search - 0.2) {
    const k = spring(t - s.search, 1.8, 0.7);
    c.save(); c.translate(0, (1 - k) * -300); c.globalAlpha *= clamp((t - s.search) / 0.25);
    searchBar(X0, 420, 710, s.query, (t - s.search - 0.3) / 0.7, th);
    c.restore();
  }
  if (s.nothing && t > s.nothing - 0.1) {
    const Tk = t - s.nothing + 0.1, k = E.out(clamp(Tk / 0.4));
    const sh = wob(Tk - 0.5, 30, 6) * 14;
    c.save(); c.globalAlpha *= k; c.translate(sh, 0);
    c.setLineDash([16, 12]); c.strokeStyle = th.sub; c.lineWidth = 4; rr(X0, 560, 710, 230, 30); c.stroke(); c.setLineDash([]);
    ic('search', CX, 640, 54, rgba(th.sub, 0.7), 0.08);
    const ws = words(s.nothingWords);
    kinetic(ws, t, { x: CX, y: 735, size: 44, weight: 600, fam: 'InterUI', color: th.sub, align: 'center', style: 'none' });
    c.restore();
  }
};
// b1..b6: the Google Business Profile, filled in one step at a time
// b0 of "Answer first": three candles on a market table; orders arrive from three places, then a clock: you answer when you can
K.candles = (s, T0, t, th) => {
  const g = c.createLinearGradient(0, 1080, 0, 1920); g.addColorStop(0, '#d9b98f'); g.addColorStop(1, '#b8915f');
  c.fillStyle = g; c.fillRect(0, 1080, 1080, 840); c.fillStyle = rgba('#000000', 0.08); c.fillRect(0, 1080, 1080, 10);
  const wk = s.wait != null ? E.inOut(clamp((t - s.wait) / 0.6)) : 0;
  [['#e9d9c3', '#c98d5b'], ['#dfe7dc', '#7fa88a'], ['#ead9de', '#b9788d']].forEach(([jar, wax], i) => {
    const cx = 260 + i * 220, by = 1090, ek = spring(T0 - i * 0.12, 1.8, 0.65);
    c.save(); c.translate(cx, by + (1 - ek) * 300);
    c.fillStyle = rgba('#000000', 0.12); c.beginPath(); c.ellipse(0, 4, 90, 16, 0, 0, TAU); c.fill();
    fillRR(-74, -190, 148, 190, 22, jar); fillRR(-74, -120, 148, 120, 22, wax); c.fillStyle = wax; c.fillRect(-74, -120, 148, 40);
    fillRR(-50, -86, 100, 44, 8, rgba('#ffffff', 0.85)); fillRR(-34, -70, 68, 10, 5, rgba('#3a2a1c', 0.5));
    c.strokeStyle = '#3a2a1c'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, -190); c.lineTo(0, -214); c.stroke();
    const fl = 1 + 0.12 * Math.sin(t * 9 + i * 2.1), sway = 4 * Math.sin(t * 5 + i);
    c.fillStyle = '#ffb347'; c.beginPath(); c.moveTo(-16, -214); c.quadraticCurveTo(-20 + sway, -250 * 1, sway, -214 - 56 * fl); c.quadraticCurveTo(20 + sway, -250, 16, -214); c.quadraticCurveTo(0, -200, -16, -214); c.fill();
    c.fillStyle = '#fff3c4'; c.beginPath(); c.ellipse(0, -224, 7, 12 * fl, 0, 0, TAU); c.fill();
    c.restore();
    // the order that arrives above this candle
    const at = [s.text, s.insta, s.email][i];
    if (at != null && t > at - 0.1) {
      const k = spring(t - at + 0.1, 2.3, 0.5), bob = Math.sin(t * 2.2 + i) * 6;
      c.save(); c.translate(cx, 700 + bob - i * 40); c.scale(k, k); c.globalAlpha *= 1 - wk * 0.45;
      card(-86, -86, 172, 172, 44, '#ffffff', 0.16); ic(['mobile', 'chat', 'mail'][i], 0, 0, 92, th.ink, 0.085);
      circle(66, -66, 26, th.accent); c.restore();
    }
  });
  if (s.wait != null && t > s.wait - 0.05) {
    const k = spring(t - s.wait + 0.05, 2.2, 0.55);
    c.save(); c.translate(CX, 470); c.scale(k, k); circle(0, 0, 84, th.ink);
    c.strokeStyle = '#ffffff'; c.lineWidth = 9; c.lineCap = 'round'; const a = t * 1.4;
    c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * 50, Math.sin(a) * 50); c.stroke(); c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a / 12 - 1) * 32, Math.sin(a / 12 - 1) * 32); c.stroke();
    c.restore();
  }
};
// "One name, everywhere": three profiles that do not match (the third is empty), then each row is made the same
function dogFace(x, y, r, col) {
  c.save(); c.translate(x, y); c.scale(r / 50, r / 50);
  c.fillStyle = '#7a5236'; c.beginPath(); c.ellipse(-34, -18, 16, 30, 0.5, 0, TAU); c.fill(); c.beginPath(); c.ellipse(34, -18, 16, 30, -0.5, 0, TAU); c.fill();
  circle(0, 0, 36, col); c.beginPath(); c.ellipse(0, 14, 18, 14, 0, 0, TAU); c.fillStyle = '#fff4e6'; c.fill();
  circle(-13, -8, 4.5, '#2a1c12'); circle(13, -8, 4.5, '#2a1c12'); c.beginPath(); c.ellipse(0, 8, 6, 4.5, 0, 0, TAU); c.fillStyle = '#2a1c12'; c.fill();
  c.restore();
}
K.match = (s, T0, t, th) => {
  const fx = {}; (s.steps || []).forEach((st) => { fx[st.row] = E.inOut(clamp((t - st.at - 0.15) / 0.6)); });
  const cur = (s.steps || []).filter((st) => t >= st.at - 0.15).pop();
  if (cur) kinetic(words([cur.at, cur.to]), t, { x: X0 + 4, y: 430, size: 54, lh: 62, weight: 800, fam: th.display, color: th.ink, align: 'left', maxW: 700, key: cur.key, keyColor: th.accent, cap: true });
  else if (s.say && t >= s.say[0] - 0.1) kinetic(words(s.say), t, { x: X0 + 4, y: 430, size: 50, lh: 60, weight: 800, fam: th.display, color: th.ink, align: 'left', maxW: 700 });
  const any = Math.max(0, ...Object.values(fx));
  const names = [s.a, s.b, s.c];
  [0, 1, 2].forEach((i) => {
    const x = X0, y = 610 + i * 236, w = 710, h = 216, ek = spring(T0 - i * 0.14, 1.8, 0.68);
    const at = names[i]; const lk = at != null ? clamp((t - at + 0.1) / 0.25) : 1;
    c.save(); c.translate((1 - ek) * (i % 2 ? 500 : -500), 0);
    const empty = i === 2 ? 1 - any : 0;
    card(x, y, w, h, 30, th.paper, 0.14);
    T(['Instagram', 'Facebook', 'Google'][i], x + 34, y + 52, { size: 30, weight: 700, color: th.sub, alpha: lk });
    if (empty > 0.02) {
      c.save(); c.globalAlpha *= empty; c.setLineDash([14, 12]); c.strokeStyle = rgba(th.ink, 0.22); c.lineWidth = 3; rr(x + 30, y + 74, w - 60, h - 100, 20); c.stroke(); c.setLineDash([]);
      if (s.none != null && t > s.none - 0.1) T('Nothing', x + w / 2, y + 150, { size: 44, weight: 700, color: rgba(th.ink, 0.45), align: 'center', alpha: clamp((t - s.none + 0.1) / 0.25) });
      c.restore();
    }
    c.save(); c.globalAlpha *= 1 - empty;
    // photo
    const pk = fx.photo || 0, pc = ['#d98f6a', '#8aa9c4', '#d6a85c'][i];
    if (pk < 1) { c.save(); c.globalAlpha *= 1 - pk; circle(x + 96, y + 142, 58, [rgba('#d98f6a', 0.35), rgba('#8aa9c4', 0.4), rgba(th.ink, 0.1)][i]); ic(['store', 'person', 'person'][i], x + 96, y + 146, 60, [pc, pc, rgba(th.ink, 0.35)][i], 0.09); c.restore(); }
    if (pk > 0) { c.save(); c.globalAlpha *= pk; circle(x + 96, y + 142, 58, '#f3dcc4'); dogFace(x + 96, y + 146, 52, '#b9814f'); c.restore(); }
    // rows: name, contact, hours and area. Each is different until its fix, then the same on all three
    const row = (key, ry, icon, w0, w1) => {
      const k = fx[key] || 0, ww = lerp(w0, w1, k);
      if (icon) ic(icon, x + 196, ry + 9, 34, k > 0.5 ? th.accent : rgba(th.ink, 0.4), 0.11);
      fillRR(x + (icon ? 226 : 180), ry, ww, key === 'name' ? 26 : 18, 9, rgba(th.ink, key === 'name' ? 0.8 : 0.4));
      if (key === 'name' && k < 1 && i === 1) fillRR(x + 180 + ww + 14, ry, 90 * (1 - k), 26, 9, rgba(th.ink, 0.8 * (1 - k)));
      if (k > 0.6) { const ck = spring((k - 0.6) * 4, 2.2, 0.5); c.save(); c.translate(x + w - 60, ry + 10); c.scale(ck, ck); circle(0, 0, 20, th.ok); ic('check', 0, 0, 20, '#ffffff', 0.16); c.restore(); }
    };
    row('name', y + 84, null, [300, 150, 220][i], 260);
    row('contact', y + 136, 'phone', [240, 120, 180][i], 220);
    row('hours', y + 180, 'clock', [150, 280, 200][i], 250);
    c.restore();
    c.restore();
  });
};
function miniCake(x, y, s, hue) { c.save(); c.translate(x, y); c.scale(s, s); cake(0, 0, 1, 0, hue); c.restore(); }
function giftBox(x, y, s, col, rib) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-30, -12, 60, 44, 5, col); fillRR(-35, -24, 70, 16, 4, mix(col, '#ffffff', 0.18));
  c.fillStyle = rib; c.fillRect(-5, -24, 10, 56);
  c.strokeStyle = rib; c.lineWidth = 6; c.lineCap = 'round';
  c.beginPath(); c.ellipse(-11, -31, 11, 7, -0.5, 0, TAU); c.stroke(); c.beginPath(); c.ellipse(11, -31, 11, 7, 0.5, 0, TAU); c.stroke();
  c.restore();
}
function potShape(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col;
  c.beginPath(); c.moveTo(-16, -60); c.lineTo(16, -60); c.quadraticCurveTo(12, -48, 22, -34); c.quadraticCurveTo(38, -10, 22, 0); c.lineTo(-22, 0); c.quadraticCurveTo(-38, -10, -22, -34); c.quadraticCurveTo(-12, -48, -16, -60); c.closePath(); c.fill();
  fillRR(-19, -64, 38, 8, 4, mix(col, '#000000', 0.18));
  c.restore();
}
// b0 of "Can I give it as a gift?": a basement pottery studio, the wheel turning, and the same message arriving again and again
K.pottery = (s, T0, t, th) => {
  c.fillStyle = '#efe6dc'; c.fillRect(0, 300, 1080, 1100);
  c.fillStyle = '#ddd0bf'; c.fillRect(0, 1110, 1080, 300);
  // a shelf of finished pots
  const sk = spring(T0 - 0.05, 2.0, 0.65);
  c.save(); c.translate(0, (1 - sk) * -60); c.globalAlpha *= clamp(T0 / 0.3);
  fillRR(140, 480, 680, 16, 6, '#a77b55'); line(180, 496, 180, 540, '#a77b55', 8); line(780, 496, 780, 540, '#a77b55', 8);
  [[210, '#b8a48c', 1], [320, '#6f8fa8', 0.8], [430, '#c9744a', 1.15], [560, '#8aa86f', 0.9], [690, '#d8c3a0', 1.05]].forEach(([px, col, sc]) => potShape(px, 480, sc, col));
  c.restore();
  // the wheel: a turning disc and a bowl rising on it
  const wx = 290, wy = 1000, ek = spring(T0 - 0.15, 1.9, 0.7);
  c.save(); c.translate(0, (1 - ek) * 300);
  fillRR(wx - 120, wy + 10, 240, 110, 26, '#5b6470');
  c.fillStyle = '#7d8794'; c.beginPath(); c.ellipse(wx, wy, 160, 40, 0, 0, TAU); c.fill();
  c.fillStyle = '#9aa3ad'; c.beginPath(); c.ellipse(wx, wy - 6, 144, 33, 0, 0, TAU); c.fill();
  for (let i = 0; i < 3; i++) { const a = t * 5 + i * 2.1; if (Math.sin(a) > 0) fillRR(wx + Math.cos(a) * 118 - 12, wy - 6 + Math.sin(a) * 25 - 3, 24, 6, 3, rgba('#ffffff', 0.55)); }
  const bk = E.out(clamp((T0 - 0.4) / 1.4)), bh = lerp(26, 96, bk), by = wy - 10;
  c.fillStyle = '#b88a64'; c.beginPath(); c.moveTo(wx - 70, by); c.quadraticCurveTo(wx - 96, by - bh * 0.7, wx - 60, by - bh); c.lineTo(wx + 60, by - bh); c.quadraticCurveTo(wx + 96, by - bh * 0.7, wx + 70, by); c.closePath(); c.fill();
  c.fillStyle = '#9c7350'; c.beginPath(); c.ellipse(wx, by - bh, 60, 12, 0, 0, TAU); c.fill();
  for (let i = 0; i < 3; i++) { const ly = by - bh * (0.25 + i * 0.22), sh = Math.sin(t * 5 + i) * 6; line(wx - 66 + i * 4 + sh, ly, wx + 66 - i * 4 + sh, ly, rgba('#7a5638', 0.35), 3); }
  c.restore();
  // messages: the same question, again and again
  const m0 = s.msg != null ? t - s.msg : -1;
  for (let i = 0; i < 4; i++) {
    const k = spring(m0 - i * 0.42, 2.4, 0.55); if (k <= 0) continue;
    c.save(); c.translate(610 + (i % 2) * 24, 600 + i * 100); c.scale(k, k);
    card(-150, -40, 300, 80, 26, '#ffffff', 0.12);
    circle(-104, 0, 26, rgba(th.accent, 0.15)); giftBox(-104, 6, 0.55, th.accent, '#ffffff');
    fillRR(-66, -14, 170, 11, 5, rgba(th.ink, 0.45)); fillRR(-66, 6, 120, 9, 4, rgba(th.ink, 0.25));
    c.restore();
  }
  if (s.gift != null && s.giftWords && t > s.gift - 0.1) pillWords(words(s.giftWords), t, CX, 1230, th, spring(t - s.gift + 0.1, 2.2, 0.55), 46);
};
function bikeAt(x, y, s, col, spin) {
  c.save(); c.translate(x, y); c.scale(s, s);
  [-70, 70].forEach((wx) => {
    c.strokeStyle = '#2b2f36'; c.lineWidth = 8; c.beginPath(); c.arc(wx, 0, 48, 0, TAU); c.stroke();
    for (let i = 0; i < 4; i++) { const a = spin + i * Math.PI / 4; line(wx - Math.cos(a) * 44, -Math.sin(a) * 44, wx + Math.cos(a) * 44, Math.sin(a) * 44, rgba('#2b2f36', 0.45), 2); }
    circle(wx, 0, 6, '#2b2f36');
  });
  c.strokeStyle = col; c.lineWidth = 9; c.lineJoin = 'round'; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-70, 0); c.lineTo(-18, -60); c.lineTo(40, -60); c.lineTo(70, 0); c.moveTo(-70, 0); c.lineTo(0, 0); c.lineTo(-18, -60); c.moveTo(0, 0); c.lineTo(40, -60); c.stroke();
  line(-18, -60, -26, -80, '#2b2f36', 8); fillRR(-46, -88, 38, 10, 5, '#2b2f36'); line(40, -60, 46, -86, '#2b2f36', 7); line(34, -88, 60, -92, '#2b2f36', 7);
  c.restore();
}
// b0 of "How did you find me?": a bike repair garage, customers arriving from every side, and nobody knows from where
K.bikeshop = (s, T0, t, th) => {
  c.fillStyle = '#e9edf1'; c.fillRect(0, 300, 1080, 1100);
  c.fillStyle = '#d5dbe2'; c.fillRect(0, 1040, 1080, 400);
  const gk = spring(T0 - 0.05, 1.9, 0.68);
  c.save(); c.translate(0, (1 - gk) * 120); c.globalAlpha *= clamp(T0 / 0.3);
  poly([180, 560, 480, 400, 780, 560], '#8a96a3');
  fillRR(210, 540, 540, 500, 6, '#c8cfd7');
  fillRR(262, 610, 436, 430, 6, '#3b424c');
  for (let i = 0; i < 4; i++) fillRR(262, 582 + i * 14, 436, 10, 3, i % 2 ? '#a9b3bd' : '#b8c0c9');
  fillRR(262, 1000, 436, 40, 0, '#4a525d');
  // the bike on its stand, wheels turning while the work goes on
  line(480, 960, 480, 1030, '#6b7480', 8); line(440, 1030, 520, 1030, '#6b7480', 8);
  const wk = s.fix != null ? clamp((t - s.fix) / 0.4) : 0;
  bikeAt(480, 930, 1.25, '#e8643b', t * 2.5 * wk);
  if (s.fix != null && t > s.fix - 0.1) { const k = spring(t - s.fix + 0.1, 2.3, 0.55); c.save(); c.translate(640, 760); c.scale(k, k); circle(0, 0, 44, '#ffffff'); ic('wrench', 0, 0, 44, th.ink, 0.1); c.restore(); }
  c.restore();
  // customers arrive from every side; then a question mark where each one came from
  const from = [[150, 760], [810, 820], [170, 1200]], to = [[340, 1110], [620, 1110], [480, 1180]];
  const a0 = s.come != null ? t - s.come : -1;
  from.forEach(([fx, fy], i) => {
    const m = E.inOut(clamp((a0 - i * 0.45) / 1.0)); if (m <= 0) return;
    const [tx, ty] = to[i], mx = (fx + tx) / 2, my = Math.min(fy, ty) - 40;
    c.save(); c.setLineDash([12, 14]); c.strokeStyle = rgba(th.ink, 0.3); c.lineWidth = 5; c.beginPath(); c.moveTo(fx, fy);
    for (let u = 0.05; u <= m + 0.001; u += 0.05) { const qx = lerp(lerp(fx, mx, u), lerp(mx, tx, u), u), qy = lerp(lerp(fy, my, u), lerp(my, ty, u), u); c.lineTo(qx, qy); }
    c.stroke(); c.setLineDash([]); c.restore();
    const px = lerp(lerp(fx, mx, m), lerp(mx, tx, m), m), py = lerp(lerp(fy, my, m), lerp(my, ty, m), m);
    c.save(); c.translate(px, py); circle(0, 0, 52, '#ffffff'); ic('person', 0, 6, 64, th.ink, 0.09); c.restore();
    if (s.where != null && t > s.where - 0.1 + i * 0.25) {
      const k = spring(t - s.where + 0.1 - i * 0.25, 2.4, 0.5);
      c.save(); c.translate(fx, fy); c.scale(k, k); circle(0, 0, 40, th.accent); T('?', -10, 15, { size: 46, weight: 800, color: '#ffffff' }); c.restore();
    }
  });
  if (s.where != null && s.whereWords && t > s.where - 0.1) pillWords(words(s.whereWords), t, CX, 1262, th, spring(t - s.where + 0.1, 2.2, 0.55), 44);
};
function panel(name, T0, t, st, th, x, y, w, h) {
  const at = (k) => (st[k] != null ? t - st[k] : -1);
  if (name === 'category') {
    const fk = fadeIn(T0);
    card(x, y, w, 110, 22, '#ffffff', 0.1);
    T(st.value, x + 30, y + 72, { size: 46, weight: 600, color: th.ink, alpha: fk });
    ic('check', x + w - 56, y + 55, 40, th.ok, 0.13);
    const rows = 4;
    for (let i = 0; i < rows; i++) {
      const k = E.out(clamp((T0 - 0.2 - i * 0.08) / 0.3));
      const ry = y + 140 + i * 92;
      c.save(); c.globalAlpha *= k * (at('exact') > 0 && i > 0 ? 0.35 : 1);
      fillRR(x, ry, w, 76, 18, i === 0 ? rgba(th.accent, 0.12) : rgba(th.ink, 0.05));
      if (i === 0) { T(st.value, x + 30, ry + 50, { size: 36, weight: 600, color: th.accent }); }
      else fillRR(x + 30, ry + 30, 160 + i * 50, 16, 8, rgba(th.ink, 0.18));
      c.restore();
    }
    if (at('exact') > 0) { const k = spring(at('exact'), 2.4, 0.5); c.save(); c.translate(x + w - 60, y + 140 + 38); c.scale(k, k); circle(0, 0, 30, th.accent); ic('check', 0, 0, 30, '#fff', 0.16); c.restore(); }
  } else if (name === 'area') {
    card(x, y, w, h - 20, 26, '#eef1e8', 0.1);
    c.save(); rr(x, y, w, h - 20, 26); c.clip();
    c.strokeStyle = '#ffffff'; c.lineWidth = 18;
    for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(x - 40, y + 60 + i * 120); c.lineTo(x + w + 40, y + 20 + i * 120 + 50); c.stroke(); }
    for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(x + 40 + i * 150, y - 20); c.lineTo(x + 80 + i * 150, y + h); c.stroke(); }
    fillRR(x + w - 200, y + 60, 150, 110, 20, '#cfe5c4');
    const mx = x + w / 2, my = y + (h - 20) / 2;
    const rk = E.out(clamp(T0 / 0.8));
    const pulse = 1 + Math.sin(t * 2.4) * 0.02;
    circle(mx, my, 230 * rk * pulse, rgba(th.accent, 0.14));
    c.strokeStyle = rgba(th.accent, 0.7); c.lineWidth = 5; c.setLineDash([14, 10]); c.beginPath(); c.arc(mx, my, 230 * rk * pulse, 0, TAU); c.stroke(); c.setLineDash([]);
    const hid = at('hidden') > 0 ? E.out(clamp(at('hidden') / 0.4)) : 0;
    circle(mx, my, 54, '#ffffff'); circle(mx, my, 54 - 0, rgba(th.ink, 0));
    c.save(); c.globalAlpha *= 1 - hid; ic('house', mx, my + 2, 54, th.ink, 0.1); c.restore();
    c.save(); c.globalAlpha *= hid; ic('eyeoff', mx, my, 56, th.accent, 0.1); c.restore();
    c.restore();
    if (hid > 0) {
      const ws = words(st.hiddenWords);
      const lines = layout(ws, 40, 700, 'InterUI', 600);
      const bw = lines[0].w + 60;
      c.save(); c.globalAlpha *= hid; card(mx - bw / 2, y + h - 150, bw, 76, 38, th.ink, 0.2);
      kinetic(ws, t, { lines, x: mx, y: y + h - 98, size: 40, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
      c.restore();
    }
  } else if (name === 'hours') {
    const cols = 7, cw = (w - 6 * 16) / cols;
    for (let i = 0; i < cols; i++) {
      const k = E.out(clamp((T0 - i * 0.06) / 0.4));
      const wk = i >= 5;
      const bx = x + i * (cw + 16);
      fillRR(bx, y + 40, cw, h - 140, 18, rgba(th.ink, 0.05));
      const top = wk ? 0.12 : 0.55, bot = wk ? 0.86 : 0.75;
      c.save(); c.globalAlpha *= k;
      fillRR(bx + 8, y + 40 + (h - 140) * top, cw - 16, (h - 140) * (bot - top) * k, 12, wk ? th.accent : rgba(th.accent, 0.35));
      c.restore();
      circle(bx + cw / 2, y + h - 60, 9, wk ? th.accent : rgba(th.ink, 0.25));
    }
  } else if (name === 'photos') {
    const gw = (w - 20) / 2, gh = (h - 40) / 2;
    for (let i = 0; i < 4; i++) {
      const cue = st.cues ? st.cues[Math.min(i, st.cues.length - 1)] + i * 0.15 : st.at + i * 0.2;
      const Tk = t - cue + 0.1;
      if (Tk <= 0) { c.setLineDash([12, 10]); c.strokeStyle = rgba(th.ink, 0.2); c.lineWidth = 3; rr(x + (i % 2) * (gw + 20), y + Math.floor(i / 2) * (gh + 20), gw, gh, 22); c.stroke(); c.setLineDash([]); continue; }
      const k = spring(Tk, 2, 0.6), bx = x + (i % 2) * (gw + 20), by = y + Math.floor(i / 2) * (gh + 20);
      c.save(); c.translate(bx + gw / 2, by + gh / 2); c.scale(k, k); c.rotate((1 - k) * 0.2); c.translate(-gw / 2, -gh / 2);
      card(0, 0, gw, gh, 22, ['#f6d6c8', '#e3ecd5', '#f3e4c4', '#e4dcf3'][i], 0.15);
      c.save(); rr(0, 0, gw, gh, 22); c.clip(); miniCake(gw / 2, gh / 2 + 20, 0.62, i);
      if (st.light != null && t > st.light) { const lk = clamp((t - st.light - i * 0.1) / 0.7); const lx = lerp(-200, gw + 200, lk); const gg = c.createLinearGradient(lx - 80, 0, lx + 80, 0); gg.addColorStop(0, rgba('#ffffff', 0)); gg.addColorStop(0.5, rgba('#ffffff', 0.55)); gg.addColorStop(1, rgba('#ffffff', 0)); c.fillStyle = gg; c.fillRect(0, 0, gw, gh); }
      c.restore(); c.restore();
    }
  } else if (name === 'describe') {
    card(x, y, w, 300, 24, '#ffffff', 0.1);
    const q = st.value, k = clamp((T0 - 0.3) / 1.4);
    const ws = q.split(' '), n = Math.floor(ws.length * k + 0.0001);
    const shown = ws.slice(0, n).join(' ');
    if (shown) T(shown, x + 34, y + 90, { size: 48, weight: 600, color: th.ink });
    if (Math.floor(t * 3) % 2 === 0 || k < 1) fillRR(x + 38 + (shown ? TW(shown + ' ', 48, 600) : 0), y + 50, 4, 54, 2, th.accent);
    bars(x + 34, y + 140, [w - 160, w - 260, w - 340], th);
    if (at('search') > 0) {
      const sk = spring(at('search'), 1.8, 0.7);
      c.save(); c.translate(0, (1 - sk) * 80); c.globalAlpha *= clamp(at('search') / 0.25);
      searchBar(x, y + 360, w, q, 2, th, 96);
      const mk = spring(at('search') - 0.5, 2.2, 0.5);
      c.save(); c.translate(x + w - 50, y + 408); c.scale(mk, mk); circle(0, 0, 32, th.ok); ic('check', 0, 0, 32, '#fff', 0.16); c.restore();
      c.restore();
    }
  } else if (name === 'moment') {
    // the job is done: a clean room, a check, and a happy client
    const mx = x + w / 2, k = spring(T0 - 0.2, 2, 0.6);
    fillRR(x, y + 20, w, 300, 30, '#eef6f3');
    ic('house', mx - 150, y + 170, 150, rgba(th.ink, 0.35), 0.07);
    for (let i = 0; i < 6; i++) { const a = t * 2 + i; const sk = 0.5 + 0.5 * Math.sin(a * 1.7); c.save(); c.globalAlpha *= sk; ic('star', mx - 230 + (i * 97) % 300, y + 70 + (i * 53) % 200, 22, '#f5c542', 0.07); c.restore(); }
    c.save(); c.translate(mx + 120, y + 170); c.scale(k, k);
    circle(0, 0, 96, '#ffd45c'); circle(-32, -22, 11, '#3a2a10'); circle(32, -22, 11, '#3a2a10');
    c.strokeStyle = '#3a2a10'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.arc(0, 4, 50, 0.25, Math.PI - 0.25); c.stroke();
    c.restore();
    const ck = spring(T0 - 0.6, 2.4, 0.5);
    c.save(); c.translate(x + 90, y + 380); c.scale(ck, ck); circle(0, 0, 50, th.ok); ic('check', 0, 0, 54, '#ffffff', 0.15); c.restore();
    bars(x + 170, y + 360, [w - 260, w - 340], th);
  } else if (name === 'link') {
    // a text message with the review link, then one tap
    const px = x + w / 2 - 170, py = y + 10, pw = 340, ph = 450;
    fillRR(px, py, pw, ph, 44, '#14181f'); fillRR(px + 14, py + 14, pw - 28, ph - 28, 32, '#f4f5f7');
    const bk = spring(T0 - 0.25, 2.2, 0.55);
    c.save(); c.translate(px + pw - 40, py + 80); c.scale(bk, bk); c.translate(-(px + pw - 40), -(py + 80));
    fillRR(px + 40, py + 70, pw - 80, 210, 26, th.accent);
    fillRR(px + 64, py + 98, pw - 160, 14, 7, rgba('#ffffff', 0.85)); fillRR(px + 64, py + 124, pw - 200, 14, 7, rgba('#ffffff', 0.85));
    fillRR(px + 64, py + 160, pw - 128, 96, 18, '#ffffff');
    for (let i = 0; i < 5; i++) ic('star', px + 100 + i * 36, py + 190, 26, '#f5a623', 0.07);
    fillRR(px + 84, py + 220, pw - 200, 12, 6, rgba(th.ink, 0.3));
    c.restore();
    if (at('tap') > 0) { const Tk = at('tap'); circle(px + pw / 2, py + 208, 20 + Tk * 80, rgba(th.accent, 0.3 * (1 - clamp(Tk / 0.7)))); circle(px + pw / 2 + 20, py + 230 + 30 * (1 - clamp(Tk / 0.3)), 34, rgba('#e0a58a', 0.9)); }
  } else if (name === 'five') {
    // five happy clients, each review arriving as a star
    for (let i = 0; i < 5; i++) {
      const cx = x + 70 + i * (w - 140) / 4, cy = y + 150;
      const Tk = T0 - 0.3 - i * 0.45, k = spring(Tk, 2.2, 0.55);
      circle(cx, cy, 52, ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'][i]);
      ic('person', cx, cy + 8, 60, rgba('#ffffff', 0.8), 0.08);
      if (Tk > 0) { c.save(); c.translate(cx, cy - 92); c.scale(k, k); ic('star', 0, 0, 56, '#f5a623', 0.07); c.restore(); }
    }
    const n = Math.max(0, Math.min(5, Math.floor((T0 - 0.3) / 0.45) + 1));
    for (let i = 0; i < 5; i++) ic(i < n ? 'star' : 'starO', x + w / 2 - 140 + i * 70, y + 330, 54, i < n ? '#f5a623' : rgba(th.ink, 0.25), 0.07);
  } else if (name === 'reply') {
    // a short review, and the owner's reply under it
    fillRR(x, y + 20, w, 150, 24, rgba(th.ink, 0.06)); circle(x + 60, y + 95, 32, '#8fb3c9');
    for (let j = 0; j < 5; j++) ic('star', x + 120 + j * 32, y + 70, 24, '#f5a623', 0.07);
    fillRR(x + 112, y + 104, w - 260, 14, 7, rgba(th.ink, 0.3));
    const rk = at('reply') > 0 ? spring(at('reply'), 2, 0.6) : 0;
    if (rk > 0) {
      c.save(); c.globalAlpha *= clamp(at('reply') / 0.2); c.translate((1 - rk) * 120, 0);
      line(x + 60, y + 170, x + 60, y + 250, rgba(th.ink, 0.2), 6);
      fillRR(x + 90, y + 200, w - 90, 150, 24, rgba(th.accent, 0.14)); circle(x + 146, y + 275, 30, th.accent); ic('store', x + 146, y + 275, 34, '#ffffff', 0.1);
      fillRR(x + 196, y + 250, w - 300, 14, 7, rgba(th.ink, 0.55)); fillRR(x + 196, y + 280, w - 360, 14, 7, rgba(th.ink, 0.3));
      c.restore();
    }
  } else if (name === 'never') {
    // a paid review and a review you wrote yourself, both struck out
    fillRR(x + 20, y + 30, w / 2 - 40, 220, 22, '#e5f1e1'); circle(x + w / 4, y + 140, 54, '#5a9a4a');
    T('$', x + w / 4, y + 166, { size: 70, weight: 800, color: '#ffffff', align: 'center' });
    fillRR(x + w / 2 + 20, y + 30, w / 2 - 40, 220, 22, rgba(th.ink, 0.06));
    for (let j = 0; j < 5; j++) ic('star', x + w / 2 + 60 + j * 40, y + 100, 30, '#f5a623', 0.07);
    fillRR(x + w / 2 + 50, y + 150, w / 2 - 110, 14, 7, rgba(th.ink, 0.3)); fillRR(x + w / 2 + 50, y + 180, w / 2 - 150, 14, 7, rgba(th.ink, 0.3));
    marker('x', [x + 50, y + 60, w / 2 - 100, 160], at('x1') / 0.5, th.bad || '#e5484d');
    marker('x', [x + w / 2 + 50, y + 60, w / 2 - 100, 160], at('x2') / 0.5, th.bad || '#e5484d');
  } else if (name === 'same') {
    // one phone number and one email, the same on three places
    card(x, y + 10, w, 96, 48, '#ffffff', 0.1); ic('phone', x + 60, y + 58, 44, th.accent, 0.11);
    for (let j = 0; j < 10; j++) fillRR(x + 110 + j * 30 + (j > 2 ? 16 : 0) + (j > 5 ? 16 : 0), y + 44, 20, 28, 6, rgba(th.ink, 0.75));
    card(x, y + 126, w, 96, 48, '#ffffff', 0.1); ic('mail', x + 60, y + 174, 44, th.accent, 0.11);
    fillRR(x + 110, y + 164, 300, 20, 10, rgba(th.ink, 0.75));
    ['mobile', 'chat', 'store'].forEach((n, j) => {
      const cx = x + w / 6 + j * w / 3, cy = y + 340, k = spring(T0 - 0.5 - j * 0.35, 2.2, 0.55);
      circle(cx, cy, 64, rgba(th.ink, 0.07)); ic(n, cx, cy, 64, th.ink, 0.09);
      if (k > 0) { c.save(); c.translate(cx + 46, cy - 46); c.scale(k, k); circle(0, 0, 26, th.ok); ic('check', 0, 0, 26, '#ffffff', 0.16); c.restore(); }
    });
  } else if (name === 'answers') {
    // three answers written once: each appears on its word
    [['a1', 'card'], ['a2', 'bag'], ['a3', 'calendar']].forEach(([key, ic0], j) => {
      const icon = (st.icons && st.icons[j]) || ic0;
      const Tk = at(key); if (Tk < 0) { c.setLineDash([12, 10]); c.strokeStyle = rgba(th.ink, 0.18); c.lineWidth = 3; rr(x + j * 30, y + 14 + j * 138, w - 60, 112, 28); c.stroke(); c.setLineDash([]); return; }
      const k = spring(Tk, 2.2, 0.6);
      c.save(); c.translate((1 - k) * 90, 0); c.globalAlpha *= clamp(Tk / 0.2);
      card(x + j * 30, y + 14 + j * 138, w - 60, 112, 28, j === 2 ? th.accent : '#ffffff', 0.12);
      ic(icon, x + j * 30 + 62, y + 70 + j * 138, 50, j === 2 ? '#ffffff' : th.accent, 0.1);
      kinetic(words(st[key + 'w']), t, { x: x + j * 30 + 120, y: y + 88 + j * 138, size: 50, weight: 700, fam: 'InterUI', color: j === 2 ? '#ffffff' : th.ink, align: 'left', style: 'none', cap: true, bare: true });
      c.restore();
    });
  } else if (name === 'times') {
    // three set times: a clock for each, its hands at that hour
    [['a1', 8], ['a2', 12], ['a3', 18]].forEach(([key, hr], j) => {
      const cx = x + w / 6 + j * w / 3, cy = y + 150, Tk = at(key), k = Tk < 0 ? 0 : spring(Tk, 2.2, 0.55);
      circle(cx, cy, 86, rgba(th.ink, Tk < 0 ? 0.05 : 0.0)); if (Tk < 0) return;
      c.save(); c.translate(cx, cy); c.scale(k, k);
      circle(0, 0, 86, '#ffffff'); c.strokeStyle = j === 2 ? th.accent : th.ink; c.lineWidth = 9; c.beginPath(); c.arc(0, 0, 86, 0, TAU); c.stroke();
      const ha = (hr % 12) / 12 * TAU - Math.PI / 2; c.lineCap = 'round';
      c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(ha) * 44, Math.sin(ha) * 44); c.stroke();
      c.lineWidth = 6; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -64); c.stroke(); circle(0, 0, 8, j === 2 ? th.accent : th.ink);
      c.restore();
      kinetic(words(st[key + 'w']), t, { x: cx, y: cy + 160, size: 42, weight: 700, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', cap: true, bare: true });
    });
  } else if (name === 'when') {
    // the customer's question, then a short reply that says when: the waiting dots become a clock and a check
    card(x, y + 20, w - 150, 110, 30, '#ffffff', 0.1); fillRR(x + 34, y + 54, w - 300, 16, 8, rgba(th.ink, 0.5)); fillRR(x + 34, y + 84, w - 400, 16, 8, rgba(th.ink, 0.25));
    const Tk = at('say'), k = Tk < 0 ? 0 : spring(Tk, 2.2, 0.6);
    if (Tk < 0) { for (let j = 0; j < 3; j++) circle(x + w - 150 + j * 36, y + 220, 10, rgba(th.ink, 0.2 + 0.4 * (Math.floor(t * 3) % 3 === j))); }
    else {
      c.save(); c.translate(x + w, y + 230); c.scale(k, k);
      card(-w + 190, -64, w - 190, 128, 30, th.accent, 0.14); ic('clock', -w + 256, 0, 60, '#ffffff', 0.1);
      fillRR(-w + 310, -22, 190, 18, 9, rgba('#ffffff', 0.95)); fillRR(-w + 310, 10, 120, 14, 7, rgba('#ffffff', 0.6));
      c.restore();
      const hk = spring(Tk - 0.7, 2.2, 0.55);
      if (hk > 0) { c.save(); c.translate(x + 70, y + 380); c.scale(hk, hk); circle(0, 0, 54, rgba(th.ok, 0.16)); ic('person', 0, 4, 56, th.ok, 0.09); circle(44, -40, 24, th.ok); ic('check', 44, -40, 24, '#ffffff', 0.16); c.restore(); }
    }
  } else if (name === 'town') {
    // where: a map, a pin that drops, and the town named
    const mh = h - 20, mx = x + w / 2, my = y + 150;
    card(x, y, w, mh, 26, '#eef1e8', 0.1);
    c.save(); rr(x, y, w, mh, 26); c.clip();
    c.strokeStyle = '#ffffff'; c.lineWidth = 18;
    for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(x - 40, y + 60 + i * 120); c.lineTo(x + w + 40, y + 20 + i * 120 + 50); c.stroke(); }
    for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(x + 40 + i * 150, y - 20); c.lineTo(x + 80 + i * 150, y + h); c.stroke(); }
    fillRR(x + 50, y + 240, 170, 110, 20, '#cfe5c4'); fillRR(x + w - 190, y + 40, 140, 90, 20, '#cfe5c4');
    c.restore();
    const Tk = at('pin');
    if (Tk > -0.1) {
      const k = spring(Tk + 0.1, 2.2, 0.5);
      circle(mx, my + 64, 34 * E.out(clamp((Tk - 0.2) / 0.3)), rgba(th.accent, 0.22));
      c.save(); c.translate(mx, my + 62); c.scale(k, k); c.translate(0, -62 - (1 - clamp((Tk + 0.1) / 0.25)) * 160);
      c.fillStyle = th.accent; c.beginPath(); c.moveTo(0, 62); c.quadraticCurveTo(-54, 2, -48, -22); c.arc(0, -22, 48, Math.PI, 0); c.quadraticCurveTo(54, 2, 0, 62); c.closePath(); c.fill(); circle(0, -22, 18, '#ffffff');
      c.restore();
      const ws = words(st.pinWords), lines = layout(ws, 46, 700, 'InterUI', 560, false, true, true), bw = lines[0].w + 76;
      const lk = spring(Tk - 0.2, 2.2, 0.55);
      c.save(); c.translate(mx, y + mh - 96); c.scale(lk, lk); card(-bw / 2, -48, bw, 96, 48, th.ink, 0.2);
      kinetic(ws, t, { lines, x: 0, y: 16, size: 46, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
      c.restore();
    }
  } else if (name === 'week') {
    // when: five evenings and one whole Saturday
    const cols = 7, gap = 14, cw = (w - 6 * gap) / cols, ch = h - 170;
    for (let i = 0; i < cols; i++) {
      const bx = x + i * (cw + gap);
      fillRR(bx, y + 10, cw, ch, 16, rgba(th.ink, 0.05));
      if (i < 5) {
        const k = E.out(clamp((at('eve') + 0.1 - i * 0.07) / 0.4));
        if (k > 0) { fillRR(bx + 7, y + 3 + ch - ch * 0.36 * k, cw - 14, ch * 0.36 * k, 11, '#22314f'); c.save(); c.globalAlpha *= k; ic('moon', bx + cw / 2 - 2, y + 3 + ch - ch * 0.18, 30, '#f3e9b0'); c.restore(); }
      } else if (i === 5) {
        const k = E.out(clamp((at('sat') + 0.1) / 0.45));
        if (k > 0) { fillRR(bx + 7, y + 3 + ch - (ch - 14) * k, cw - 14, (ch - 14) * k, 11, th.accent); c.save(); c.globalAlpha *= k; ic('sun', bx + cw / 2, y + 10 + ch * 0.5, 44, '#ffffff', 0.1); c.restore(); }
      }
      circle(bx + cw / 2, y + ch + 38, 8, i === 5 && at('sat') > 0 ? th.accent : i < 5 && at('eve') > 0 ? '#22314f' : rgba(th.ink, 0.2));
    }
    if (at('eve') > -0.15) kinetic(words(st.words), t, { x: x + w / 2, y: y + h - 34, size: 52, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', cap: true, bare: true, maxW: w });
  } else if (name === 'top') {
    // the one sentence as a strip, then the same strip at the top of a profile, a page and a card
    card(x, y + 6, w, 92, 46, th.accent, 0.12);
    [['scissors', 150], ['pin', 120], ['clock', 160]].forEach(([n, bw], j) => { const ix = x + 58 + j * 200; ic(n, ix, y + 52, 42, '#ffffff', 0.1); fillRR(ix + 34, y + 44, bw - 50, 16, 8, rgba('#ffffff', 0.9)); });
    const gw = (w - 2 * 24) / 3, by = y + 138, bh = 226;
    [['a1'], ['a2'], ['a3']].forEach(([key], j) => {
      const bx = x + j * (gw + 24), Tk = at(key);
      card(bx, by, gw, bh, 22, '#ffffff', 0.1);
      if (j === 0) { circle(bx + 48, by + 112, 28, rgba(th.ink, 0.1)); ic('person', bx + 48, by + 116, 32, rgba(th.ink, 0.45), 0.1); fillRR(bx + 88, by + 98, gw - 110, 14, 7, rgba(th.ink, 0.3)); fillRR(bx + 88, by + 122, gw - 130, 12, 6, rgba(th.ink, 0.15)); fillRR(bx + 18, by + 168, gw - 36, 12, 6, rgba(th.ink, 0.12)); fillRR(bx + 18, by + 190, gw - 70, 12, 6, rgba(th.ink, 0.12)); }
      else if (j === 1) { fillRR(bx + 18, by + 66, gw - 36, 84, 12, rgba(th.accent, 0.16)); ic('shirt', bx + gw / 2, by + 108, 44, rgba(th.accent, 0.7), 0.09); fillRR(bx + 18, by + 166, gw - 36, 12, 6, rgba(th.ink, 0.12)); fillRR(bx + 18, by + 188, gw - 80, 12, 6, rgba(th.ink, 0.12)); }
      else { fillRR(bx + 18, by + 66, gw - 36, 138, 12, rgba(th.ink, 0.05)); circle(bx + 50, by + 112, 18, rgba(th.accent, 0.5)); fillRR(bx + 78, by + 104, gw - 110, 14, 7, rgba(th.ink, 0.3)); fillRR(bx + 34, by + 150, gw - 80, 10, 5, rgba(th.ink, 0.15)); fillRR(bx + 34, by + 170, gw - 110, 10, 5, rgba(th.ink, 0.15)); }
      if (Tk < -0.1) { c.setLineDash([10, 8]); c.strokeStyle = rgba(th.ink, 0.22); c.lineWidth = 3; rr(bx + 16, by + 18, gw - 32, 28, 14); c.stroke(); c.setLineDash([]); return; }
      fillRR(bx + 16, by + 18, (gw - 32) * E.out(clamp((Tk + 0.1) / 0.35)), 28, 14, th.accent);
      const k = spring(Tk - 0.15, 2.4, 0.5);
      c.save(); c.translate(bx + gw - 14, by + 14); c.scale(k, k); circle(0, 0, 22, th.ok); ic('check', 0, 0, 22, '#ffffff', 0.16); c.restore();
      kinetic(words(st[key + 'w']), t, { x: bx + gw / 2, y: by + bh + 58, size: 44, weight: 700, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', cap: true, bare: true });
    });
  } else if (name === 'beforeafter') {
    // two prints of the same chest from the same spot: worn, then refinished
    const fw = (w - 30) / 2, fh = 318;
    const frame = (fx, fresh, k, a) => {
      c.save(); c.globalAlpha *= a; c.translate(fx + fw / 2, y + 8 + fh / 2); c.scale(k, k); c.rotate((fresh ? 0.02 : -0.02) + (1 - k) * 0.2); c.translate(-fw / 2, -fh / 2);
      card(0, 0, fw, fh, 14, '#ffffff', 0.16);
      c.save(); rr(12, 12, fw - 24, fh - 78, 8); c.clip();
      c.fillStyle = '#e7e1d6'; c.fillRect(0, 0, fw, fh); c.fillStyle = '#c4bcae'; c.fillRect(0, fh - 132, fw, 132);
      dresser(fw / 2, 118, 0.5, fresh);
      c.restore();
      kinetic(words(fresh ? st.w2 : st.w1), t, { x: fw / 2, y: fh - 22, size: 40, weight: 800, fam: 'InterUI', color: fresh ? th.accent : th.sub, align: 'center', style: 'none', cap: true, bare: true });
      c.restore();
    };
    frame(x, false, spring(T0 - 0.1, 2, 0.6), clamp((T0 - 0.1) / 0.2));
    if (at('after') > -0.1) frame(x + fw + 30, true, spring(at('after') + 0.1, 2, 0.6), clamp((at('after') + 0.1) / 0.2));
    else { c.setLineDash([12, 10]); c.strokeStyle = rgba(th.ink, 0.2); c.lineWidth = 3; rr(x + fw + 30, y + 8, fw, fh, 14); c.stroke(); c.setLineDash([]); }
    if (at('same') > -0.1) {
      const ws = words(st.sameWords), lines = layout(ws, 42, 700, 'InterUI', 560, false, true, true), bw = lines[0].w + 130;
      const k = spring(at('same') + 0.1, 2.2, 0.55);
      c.save(); c.translate(x + w / 2, y + fh + 78); c.scale(k, k); card(-bw / 2, -44, bw, 88, 44, th.ink, 0.2); ic('camera', -bw / 2 + 52, 0, 40, '#fffdf8', 0.11);
      kinetic(ws, t, { lines, x: 30, y: 14, size: 42, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
      c.restore();
    }
  } else if (name === 'daylight') {
    // one print: the finished chest by a window, and the daylight that reaches it
    const fh = 346, k = spring(T0 - 0.1, 2, 0.6);
    c.save(); c.globalAlpha *= clamp((T0 - 0.1) / 0.2); c.translate(x + w / 2, y + 8 + fh / 2); c.scale(k, k); c.translate(-w / 2, -fh / 2);
    card(0, 0, w, fh, 14, '#ffffff', 0.16);
    c.save(); rr(12, 12, w - 24, fh - 24, 8); c.clip();
    const lk = st.light != null ? E.inOut(clamp((t - st.light) / 1.2)) : 0;
    c.fillStyle = mix('#cfc6b6', '#f3ead9', lk); c.fillRect(0, 0, w, fh); c.fillStyle = mix('#a99d88', '#d9c9ae', lk); c.fillRect(0, fh - 96, w, 96);
    // the window
    fillRR(46, 44, 176, 190, 10, '#ffffff'); const sg = c.createLinearGradient(0, 54, 0, 224); sg.addColorStop(0, '#8fc7f2'); sg.addColorStop(1, '#dff1fb'); c.fillStyle = sg; c.fillRect(56, 54, 156, 170);
    line(134, 54, 134, 224, '#ffffff', 8); line(56, 139, 212, 139, '#ffffff', 8); ic('sun', 174, 96, 44, '#ffd45c', 0.12);
    dresser(w - 190, 170, 0.5, true);
    if (lk > 0) { c.save(); c.globalAlpha *= 0.34 * lk; c.fillStyle = '#fff3c4'; c.beginPath(); c.moveTo(56, 54); c.lineTo(212, 54); c.lineTo(w - 20, fh - 12); c.lineTo(190, fh - 12); c.closePath(); c.fill(); c.restore(); }
    c.restore(); c.restore();
    if (st.near != null && t > st.near - 0.1) {
      const ws = words(st.nearWords), lines = layout(ws, 42, 700, 'InterUI', 560, false, true, true), bw = lines[0].w + 70;
      const nk = spring(t - st.near + 0.1, 2.2, 0.55);
      c.save(); c.translate(x + w / 2, y + fh + 66); c.scale(nk, nk); card(-bw / 2, -44, bw, 88, 44, th.ink, 0.2);
      kinetic(ws, t, { lines, x: 0, y: 14, size: 42, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
      c.restore();
    }
  } else if (name === 'hands') {
    // one print: a hand and a brush, the colour going on stroke by stroke
    const fh = 346, k = spring(T0 - 0.1, 2, 0.6), teal = '#2f7f7a';
    c.save(); c.globalAlpha *= clamp((T0 - 0.1) / 0.2); c.translate(x + w / 2, y + 8 + fh / 2); c.scale(k, k); c.translate(-w / 2, -fh / 2);
    card(0, 0, w, fh, 14, '#ffffff', 0.16);
    c.save(); rr(12, 12, w - 24, fh - 24, 8); c.clip();
    c.fillStyle = '#e6dccb'; c.fillRect(0, 0, w, fh);
    const pk = clamp((T0 - 0.5) / 3.2), bx0 = 60, bw0 = w - 200, edge = bx0 + bw0 * (0.18 + 0.72 * pk);
    fillRR(bx0, 70, bw0, 200, 12, '#9a7b5c'); circle(bx0 + bw0 / 2, 170, 15, '#5e4a36');
    c.save(); rr(bx0, 70, bw0, 200, 12); c.clip(); c.fillStyle = teal; c.fillRect(bx0, 70, edge - bx0, 200);
    for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(edge, 90 + i * 40, 16 + (i % 2) * 10, 22, 0, 0, TAU); c.fill(); }
    c.fillStyle = rgba('#ffffff', 0.1); for (let i = 0; i < 4; i++) c.fillRect(bx0, 92 + i * 48, edge - bx0 - 10, 6);
    c.restore();
    if (pk > 0.5) circle(bx0 + bw0 / 2, 170, 15, bx0 + bw0 / 2 < edge - 20 ? '#e9bd55' : '#5e4a36');
    // the brush and the hand that holds it
    const hy = 170 + Math.sin(t * 4.2) * 62;
    c.save(); c.translate(edge + 6, hy); c.rotate(-0.2 + Math.cos(t * 4.2) * 0.05);
    c.lineCap = 'round'; c.strokeStyle = '#e0a58a'; c.lineWidth = 78; c.beginPath(); c.moveTo(150, 34); c.lineTo(420, 200); c.stroke();
    c.strokeStyle = th.accent; c.lineWidth = 92; c.beginPath(); c.moveTo(330, 146); c.lineTo(480, 238); c.stroke();
    fillRR(-34, -26, 40, 52, 8, '#3a2a1c'); fillRR(-40, -26, 14, 52, 6, teal); fillRR(6, -22, 30, 44, 4, '#b9bec6'); fillRR(36, -11, 150, 22, 11, '#c98d4f');
    c.fillStyle = '#e0a58a'; c.beginPath(); c.ellipse(128, 12, 56, 44, 0.3, 0, TAU); c.fill();
    for (let i = 0; i < 4; i++) fillRR(78 + i * 24, -30, 20, 46, 10, shade('#e0a58a', -0.06 - i * 0.02));
    c.restore();
    c.restore(); c.restore();
    if (st.real != null && t > st.real - 0.1) {
      const ws = words(st.realWords), lines = layout(ws, 42, 700, 'InterUI', 560, false, true, true), bw = lines[0].w + 130;
      const nk = spring(t - st.real + 0.1, 2.2, 0.55);
      c.save(); c.translate(x + w / 2, y + fh + 66); c.scale(nk, nk); card(-bw / 2, -44, bw, 88, 44, th.ink, 0.2); ic('person', -bw / 2 + 52, 4, 40, '#fffdf8', 0.11);
      kinetic(ws, t, { lines, x: 30, y: 14, size: 42, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
      c.restore();
    }
  } else if (name === 'lines') {
    // the three prints, each with one line under it: what it was, and what you did
    const gw = (w - 40) / 3, gh = 190;
    const k1 = E.out(clamp((at('was') + 0.1) / 0.4)), k2 = E.out(clamp((at('did') + 0.1) / 0.4));
    for (let j = 0; j < 3; j++) {
      const bx = x + j * (gw + 20), ek = spring(T0 - 0.1 - j * 0.1, 2, 0.6);
      c.save(); c.translate(bx + gw / 2, y + 8 + gh / 2); c.scale(ek, ek); c.translate(-gw / 2, -gh / 2);
      card(0, 0, gw, gh, 12, '#ffffff', 0.14);
      c.save(); rr(9, 9, gw - 18, gh - 18, 6); c.clip();
      c.fillStyle = ['#e7e1d6', '#f3ead9', '#e6dccb'][j]; c.fillRect(0, 0, gw, gh);
      if (j === 0) { c.fillStyle = '#c4bcae'; c.fillRect(0, gh - 66, gw, 66); dresser(gw / 2 - 43, 90, 0.2, false); dresser(gw / 2 + 45, 90, 0.2, true); }
      else if (j === 1) { c.fillStyle = '#d9c9ae'; c.fillRect(0, gh - 56, gw, 56); fillRR(18, 26, 52, 66, 4, '#bfe0f5'); dresser(gw / 2 + 30, 96, 0.26, true); }
      else { fillRR(20, 44, gw - 70, 104, 6, '#2f7f7a'); fillRR(gw - 78, 70, 14, 50, 4, '#3a2a1c'); fillRR(gw - 64, 86, 60, 18, 9, '#c98d4f'); }
      c.restore(); c.restore();
      const lw = gw - 16;
      fillRR(bx + 8, y + gh + 34, lw * [0.8, 0.95, 0.7][j] * k1, 18, 9, rgba(th.ink, 0.4));
      fillRR(bx + 8, y + gh + 66, lw * [0.95, 0.7, 0.85][j] * k2, 18, 9, th.accent);
    }
    [['was', 'wasWords', rgba(th.ink, 0.4), th.ink], ['did', 'didWords', th.accent, th.accent]].forEach(([key, wk, sw, col], i) => {
      if (at(key) < -0.1) return;
      const ry = y + gh + 176 + i * 78;
      fillRR(x + 8, ry - 26, 70, 18, 9, sw);
      kinetic(words(st[wk]), t, { x: x + 104, y: ry, size: 54, weight: 700, fam: 'InterUI', color: col, align: 'left', style: 'none', cap: true, bare: true });
    });
  } else if (name === 'sign') {
    // a small sign on two stakes in the grass; the code lands on its word, then a phone scans it
    const gy = y + 318, k = spring(T0 - 0.1, 2, 0.6);
    fillRR(x, gy, w, 26, 13, '#a9c98a');
    c.save(); c.translate(x + 180, gy + 6); c.scale(k, k); c.rotate(-0.03);
    fillRR(-112, -96, 12, 100, 4, '#8a6b4a'); fillRR(100, -96, 12, 100, 4, '#8a6b4a');
    card(-160, -300, 320, 214, 16, '#ffffff', 0.16); c.strokeStyle = th.accent; c.lineWidth = 8; rr(-160, -300, 320, 214, 16); c.stroke();
    fillRR(-134, -272, 120, 20, 10, rgba(th.ink, 0.75)); fillRR(-134, -238, 90, 14, 7, rgba(th.ink, 0.3)); fillRR(-134, -212, 104, 14, 7, rgba(th.ink, 0.3));
    ic('house', -90, -146, 50, rgba(th.accent, 0.85), 0.09);
    if (at('code') > -0.1) { const ck = spring(at('code') + 0.1, 2.3, 0.55); c.save(); c.translate(74, -194); c.scale(ck, ck); scanCode(0, 0, 126, th.ink); c.restore(); }
    else { c.setLineDash([10, 8]); c.strokeStyle = rgba(th.ink, 0.22); c.lineWidth = 3; rr(11, -257, 126, 126, 10); c.stroke(); c.setLineDash([]); }
    c.restore();
    if (at('phone') > -0.1) {
      const pk = spring(at('phone') + 0.1, 2.1, 0.6), done = at('scan') > 0;
      c.save(); c.translate(x + w - 104, y + 168); c.scale(pk, pk); c.rotate(0.05);
      card(-88, -156, 176, 312, 32, '#14181f', 0.2); fillRR(-76, -144, 152, 288, 22, '#f4f5f7');
      scanCode(0, -34, 96, th.ink);
      c.strokeStyle = done ? th.ok : th.accent; c.lineWidth = 6; c.lineCap = 'round';
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([sx, sy]) => { c.beginPath(); c.moveTo(sx * 64, -34 + sy * 40); c.lineTo(sx * 64, -34 + sy * 64); c.lineTo(sx * 40, -34 + sy * 64); c.stroke(); });
      if (!done) { const ly = -34 - 56 + ((at('phone') * 1.3) % 1) * 112; fillRR(-58, ly, 116, 5, 2.5, th.accent); }
      else { const dk = spring(at('scan'), 2.4, 0.5); c.save(); c.translate(0, 82); c.scale(dk, dk); circle(0, 0, 30, th.ok); ic('check', 0, 0, 30, '#ffffff', 0.16); c.restore(); }
      c.restore();
    }
    if (at('code') > -0.1) pillWords(words(st.scanWords), t, x + w / 2, y + h - 52, th, spring(at('code') + 0.1, 2.2, 0.55));
  } else if (name === 'invoice') {
    // an invoice with the same code in its corner, handed to the customer
    const k = spring(T0 - 0.1, 2, 0.6);
    c.save(); c.translate(x + 176, y + 176); c.scale(k, k); c.rotate(-0.03);
    card(-150, -172, 300, 344, 12, '#ffffff', 0.16);
    fillRR(-126, -148, 120, 22, 8, rgba(th.ink, 0.8)); circle(108, -137, 16, rgba(th.accent, 0.85));
    for (let i = 0; i < 4; i++) { fillRR(-126, -98 + i * 32, [150, 120, 170, 100][i], 12, 6, rgba(th.ink, 0.3)); fillRR(80, -98 + i * 32, 46, 12, 6, rgba(th.ink, 0.5)); }
    line(-126, 34, 126, 34, rgba(th.ink, 0.2), 3); fillRR(48, 50, 78, 22, 8, th.accent); fillRR(48, 84, 56, 10, 5, rgba(th.ink, 0.25));
    if (at('code') > -0.1) { const ck = spring(at('code') + 0.1, 2.3, 0.55); c.save(); c.translate(-76, 102); c.scale(ck, ck); scanCode(0, 0, 92, th.ink); c.restore(); }
    else { c.setLineDash([10, 8]); c.strokeStyle = rgba(th.ink, 0.22); c.lineWidth = 3; rr(-122, 56, 92, 92, 10); c.stroke(); c.setLineDash([]); }
    c.restore();
    if (at('hand') > -0.1) {
      const hk = spring(at('hand') + 0.1, 2.2, 0.55), ak = E.out(clamp((at('hand') + 0.1) / 0.4));
      line(x + 350, y + 176, x + 350 + 70 * ak, y + 176, th.accent, 9);
      if (ak > 0.6) poly([x + 416, y + 154, x + 446, y + 176, x + 416, y + 198], th.accent);
      c.save(); c.translate(x + 534, y + 176); c.scale(hk, hk); circle(0, 0, 76, rgba(th.ink, 0.08)); ic('person', 0, 8, 84, th.ink, 0.08); c.restore();
    }
    if (at('code') > -0.25) pillWords(words(st.sameWords), t, x + w / 2, y + h - 52, th, spring(at('code') + 0.25, 2.2, 0.55));
  } else if (name === 'couch') {
    // the couch at home, and the phone: Tuesday chosen, then booked
    const k = spring(T0 - 0.1, 2, 0.6);
    c.save(); c.translate(x + 196, y + 196); c.scale(k, k);
    c.fillStyle = rgba('#000000', 0.1); c.beginPath(); c.ellipse(0, 112, 210, 18, 0, 0, TAU); c.fill();
    fillRR(-170, -84, 340, 130, 34, shade(th.accent, -0.12)); fillRR(-196, -6, 392, 96, 28, th.accent);
    fillRR(-206, -40, 60, 132, 26, shade(th.accent, -0.2)); fillRR(146, -40, 60, 132, 26, shade(th.accent, -0.2));
    fillRR(-166, 86, 24, 26, 6, '#3a2a1c'); fillRR(142, 86, 24, 26, 6, '#3a2a1c');
    fillRR(-112, -56, 96, 66, 20, '#fff3d6'); line(-18, -4, 136, -4, rgba('#000000', 0.12), 4);
    c.restore();
    const pk = spring(T0 - 0.3, 2.1, 0.6), px = x + w - 100, py = y + 176;
    c.save(); c.translate(px, py); c.scale(pk, pk); c.rotate(0.04);
    card(-92, -168, 184, 336, 32, '#14181f', 0.2); fillRR(-80, -156, 160, 312, 22, '#f4f5f7');
    fillRR(-62, -134, 90, 14, 7, rgba(th.ink, 0.6));
    const tue = at('tue') > -0.05 ? E.out(clamp((at('tue') + 0.05) / 0.3)) : 0;
    for (let i = 0; i < 5; i++) { const sel = i === 1; fillRR(-66 + i * 27, -100, 22, 52, 8, sel ? mix('#e3e5e9', th.accent, tue) : '#e3e5e9'); fillRR(-62 + i * 27, -92, 14, 5, 2.5, sel && tue > 0.5 ? '#ffffff' : '#aab0b8'); }
    for (let i = 0; i < 4; i++) fillRR(-66 + (i % 2) * 68, -30 + Math.floor(i / 2) * 40, 62, 30, 10, i === 2 && tue > 0.5 ? rgba(th.accent, 0.3) : '#e3e5e9');
    const bk = spring(at('tue') - 0.45, 2.4, 0.5);
    if (bk > 0) { c.save(); c.translate(0, 98); c.scale(bk, bk); fillRR(-66, -26, 132, 52, 26, th.ok); T('Booked', 0, 10, { size: 27, weight: 700, color: '#ffffff', align: 'center' }); c.restore(); }
    else { c.setLineDash([9, 8]); c.strokeStyle = '#c2c8d1'; c.lineWidth = 3; rr(-66, 72, 132, 52, 26); c.stroke(); c.setLineDash([]); }
    c.restore();
    if (at('tue') > -0.3) kinetic(words(st.tueWords), t, { x: x + 196, y: y + h - 44, size: 56, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', cap: true, bare: true });
  } else if (name === 'list') {
    // the customer list, one row each for nine customers; every stage adds a column
    const stg = st.stage, pitch = 42, rh = 34, stageOf = { name: 1, number: 1, did: 2, charged: 2 }, late = (key) => (stg > stageOf[key] ? 99 : at(key) + 0.1);
    for (let i = 0; i < 9; i++) {
      const ry = y + i * pitch;
      fillRR(x, ry, w, rh, 10, i % 2 ? rgba(th.ink, 0.035) : rgba(th.ink, 0.07));
      circle(x + 18, ry + rh / 2, 12, ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'][i % 5]);
      const k1 = E.out(clamp((late('name') - i * 0.04) / 0.3)); if (k1 > 0) fillRR(x + 40, ry + 11, (90 + (i * 37) % 60) * k1, 14, 7, rgba(th.ink, 0.7));
      const k2 = clamp((late('number') - i * 0.04) / 0.3); if (k2 > 0) for (let j = 0; j < 7; j++) fillRR(x + 206 + j * 15 + (j > 2 ? 8 : 0), ry + 10, 11, 16, 3, rgba(th.ink, 0.4 * k2));
      if (stg >= 2) {
        const k3 = E.out(clamp((late('did') - i * 0.04) / 0.3)), k4 = E.out(clamp((late('charged') - i * 0.04) / 0.3));
        if (k3 > 0) fillRR(x + 340, ry + 10, (70 + (i * 23) % 40) * k3, 16, 8, rgba(th.ink, 0.45));
        if (k4 > 0) fillRR(x + 468, ry + 7, 54 * k4, 22, 8, th.ok);
      }
      if (stg >= 3) {
        const k5 = spring(at('due') + 0.1 - i * 0.05, 2.3, 0.55);
        if (k5 > 0) { c.save(); c.translate(x + 584, ry + rh / 2); c.scale(k5, k5); fillRR(-44, -14, 88, 28, 8, th.accent); ic('calendar', -28, 0, 14, '#ffffff', 0.16); fillRR(-12, -5, 44, 10, 5, rgba('#ffffff', 0.9)); c.restore(); }
      }
    }
    const by = y + 9 * pitch;
    if (stg === 2) {
      [['did', 'w1', rgba(th.ink, 0.45), th.ink], ['charged', 'w2', th.ok, th.ok]].forEach(([key, wk, sw, col], i) => {
        if (at(key) < -0.1) return;
        fillRR(x + 8, by + 22 + i * 50, 60, 18, 9, sw);
        kinetic(words(st[wk]), t, { x: x + 90, y: by + 42 + i * 50, size: 42, weight: 700, fam: 'InterUI', color: col, align: 'left', style: 'none', cap: true, bare: true });
      });
    } else if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, by + 50, th, spring(t - st.pill + 0.1, 2.2, 0.55));
  } else if (name === 'write') {
    // nine customers, each written to by name
    for (let i = 0; i < 9; i++) {
      const cx = x + 105 + (i % 3) * 210, cy = y + 48 + Math.floor(i / 3) * 112, k = spring(T0 - 0.1 - i * 0.05, 2, 0.6);
      c.save(); c.translate(cx, cy); c.scale(k, k);
      circle(-58, 0, 31, ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'][i % 5]); ic('person', -58, 3, 32, rgba('#ffffff', 0.9), 0.1);
      fillRR(-16, -17, 64 + (i * 37) % 34, 15, 7, rgba(th.ink, 0.75)); fillRR(-16, 8, 54, 10, 5, rgba(th.ink, 0.2));
      const Tk = at('write') + 0.1 - i * 0.1;
      if (Tk > 0) { const mk = spring(Tk, 2.4, 0.5); c.save(); c.translate(-34, -26); c.scale(mk, mk); circle(0, 0, 20, th.accent); ic('mail', 0, 0, 20, '#ffffff', 0.13); c.restore(); }
      c.restore();
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 56, th, spring(t - st.pill + 0.1, 2.2, 0.55), 44);
  } else if (name === 'menu') {
    // a price list built in three steps (sizes, a price for each, what is included), then sent
    const stg = st.stage, late = (key, own) => (stg > own ? 99 : stg === own ? at(key) + 0.1 : -1);
    if (stg === 4) { const ok = E.out(clamp((T0 - 0.1) / 0.5)); c.save(); c.globalAlpha *= ok; fillRR(x - 6, y - 16, w + 12, 386, 26, rgba('#ffffff', 0.6)); c.strokeStyle = rgba(th.ink, 0.3); c.lineWidth = 4; rr(x - 6, y - 16, w + 12, 386, 26); c.stroke(); c.restore(); }
    [[92, 62], [124, 86], [156, 110]].forEach(([bw, bh], j) => {
      const cx = x + w / 6 + j * w / 3, Tk = late('s' + (j + 1), 1);
      if (Tk <= 0) { c.setLineDash([10, 8]); c.strokeStyle = rgba(th.ink, 0.18); c.lineWidth = 3; rr(cx - bw / 2, y + 150 - bh, bw, bh, 8); c.stroke(); c.setLineDash([]); }
      else {
        const k = spring(Tk, 2.2, 0.6);
        c.save(); c.translate(cx, y + 150); c.scale(k, k); planter(0, 0, bw, bh, t, j); c.restore();
        kinetic(words(st['w' + (j + 1)]), t, { x: cx, y: y + 196, size: 36, weight: 700, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', cap: true, bare: true });
      }
      const Pk = stg > 2 ? 99 : stg === 2 ? at('price') + 0.1 - j * 0.2 : -1;
      if (Pk > 0) {
        const k2 = spring(Pk, 2.3, 0.55);
        c.save(); c.translate(cx, y + 246); c.scale(k2, k2); c.rotate(-0.04 + j * 0.03);
        c.beginPath(); c.moveTo(-80, 0); c.lineTo(-54, -27); c.lineTo(80, -27); c.lineTo(80, 27); c.lineTo(-54, 27); c.closePath(); c.fillStyle = '#ffffff'; c.fill(); c.strokeStyle = rgba(th.ink, 0.25); c.lineWidth = 3; c.stroke();
        circle(-56, 0, 6, rgba(th.ink, 0.3)); T('$', -36, 13, { size: 36, weight: 800, color: th.accent }); fillRR(-10, -9, 44 + j * 14, 18, 9, rgba(th.ink, 0.8));
        c.restore();
      }
      const Ak = late('a' + (j + 1), 3);
      if (Ak > 0) {
        const k3 = spring(Ak, 2.2, 0.6);
        c.save(); c.translate(cx, y + 322); c.scale(k3, k3);
        fillRR(-100, -32, 200, 64, 32, j === 2 ? th.accent : '#ffffff'); ic(st.icons[j], -68, 0, 32, j === 2 ? '#ffffff' : th.accent, 0.11);
        kinetic(words(st['a' + (j + 1) + 'w']), t, { x: -40, y: 10, size: 28, weight: 700, fam: 'InterUI', color: j === 2 ? '#ffffff' : th.ink, align: 'left', style: 'none', cap: true, bare: true });
        c.restore();
      }
    });
    if (stg === 4 && at('send') > -0.1) { const k = spring(at('send') + 0.1, 2.4, 0.5); c.save(); c.translate(x + w - 16, y - 6); c.scale(k, k); circle(0, 0, 34, th.ok); ic('check', 0, 0, 34, '#ffffff', 0.15); c.restore(); }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), 42);
  } else if (name === 'bill') {
    // one job on paper, in four steps: the price agreed in writing, the invoice sent the same day, how and when to pay, paid
    const stg = st.stage, k = stg === 1 ? spring(T0 - 0.1, 2, 0.6) : 1, cx = x + 160, cy = y + 196;
    c.save(); c.translate(cx, cy); c.scale(k, k); c.rotate(-0.03);
    card(-150, -180, 300, 360, 12, '#ffffff', 0.16);
    fillRR(-126, -156, 120, 22, 8, rgba(th.ink, 0.8)); circle(108, -145, 16, rgba(th.accent, 0.85));
    for (let i = 0; i < 3; i++) { fillRR(-126, -112 + i * 28, [150, 120, 170][i], 12, 6, rgba(th.ink, 0.3)); fillRR(80, -112 + i * 28, 46, 12, 6, rgba(th.ink, 0.3)); }
    line(-126, -30, 126, -30, rgba(th.ink, 0.2), 3);
    const pk = stg > 1 ? 1 : E.out(clamp((at('price') + 0.1) / 0.35));
    if (pk > 0) { fillRR(-126, -18, 252, 50, 12, rgba(th.accent, 0.14 * pk)); T('$', -110, 20, { size: 36, weight: 800, color: th.accent, alpha: pk }); fillRR(-76, -2, 96 * pk, 20, 10, th.accent); }
    const sk = stg > 1 ? 1 : E.inOut(clamp((at('writing') + 0.1) / 0.6));
    if (sk > 0) { c.strokeStyle = rgba(th.ink, 0.75); c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); for (let i = 0; i <= Math.floor(30 * sk); i++) { const px = -120 + i * 5, py = 132 + Math.sin(i * 0.9) * 12 * (1 - i / 40); if (i) c.lineTo(px, py); else c.moveTo(px, py); } c.stroke(); line(-126, 152, 40, 152, rgba(th.ink, 0.2), 2); }
    if (stg >= 3) {
      [['how', 'card'], ['when', 'calendar']].forEach(([key, icn], i) => { const a = stg > 3 ? 1 : E.out(clamp((at(key) + 0.1) / 0.3)); if (a <= 0) return; c.save(); c.globalAlpha *= a; ic(icn, -106, 60 + i * 32 - 2, 22, th.accent, 0.13); fillRR(-84, 52 + i * 32, [150, 110][i], 12, 6, rgba(th.ink, 0.55)); c.restore(); });
    }
    if (stg === 4 && at('paid') > -0.1) {
      const Tk = at('paid') + 0.1, zk = spring(Tk, 2.4, 0.45);
      c.save(); c.translate(44, -78); c.rotate(-0.2); c.scale(lerp(1.7, 1, zk), lerp(1.7, 1, zk)); c.globalAlpha *= clamp(Tk / 0.12);
      c.strokeStyle = th.ok; c.lineWidth = 7; rr(-92, -44, 184, 88, 14); c.stroke();
      T('Paid', 0, 22, { size: 62, weight: 800, fam: th.display, color: th.ok, align: 'center' });
      c.restore();
    }
    c.restore();
    const rx = x + 490;
    if (stg === 1) {
      // the two of you, agreeing before the work starts
      [0, 1].forEach((i) => { const kk = spring(T0 - 0.3 - i * 0.2, 2.2, 0.55); c.save(); c.translate(rx - 70 + i * 140, y + 150); c.scale(kk, kk); circle(0, 0, 62, i ? rgba(th.accent, 0.16) : rgba(th.ink, 0.08)); ic('person', 0, 6, 68, i ? th.accent : th.ink, 0.08); c.restore(); });
      if (at('price') > -0.1) { const kk = spring(at('price') + 0.1, 2.4, 0.5); c.save(); c.translate(rx, y + 150); c.scale(kk, kk); circle(0, 0, 26, th.ok); ic('check', 0, 0, 26, '#ffffff', 0.16); c.restore(); }
    } else if (stg === 2) {
      // sent while the car still shines
      const Tk = at('send') + 0.1, ak = E.out(clamp(Tk / 0.4));
      if (Tk > 0) { line(x + 344, cy, x + 344 + 60 * ak, cy, th.accent, 9); if (ak > 0.6) poly([x + 400, cy - 22, x + 430, cy, x + 400, cy + 22], th.accent); }
      const hk = spring(Tk - 0.15, 2.2, 0.55);
      if (hk > 0) { c.save(); c.translate(rx + 30, cy); c.scale(hk, hk); circle(0, 0, 76, rgba(th.ink, 0.08)); ic('person', 0, 8, 84, th.ink, 0.08); c.restore(); }
      const ck = spring(T0 - 0.2, 2.2, 0.55);
      c.save(); c.translate(rx + 30, y + 40); c.scale(ck, ck); ic('car', 0, 0, 86, th.ink, 0.08); [[-52, -30, 16], [48, -34, 20], [8, -52, 12]].forEach(([sx, sy, r], i) => sparkle(sx, sy, r * (0.7 + 0.3 * Math.sin(t * 3 + i * 2)), th.accent)); c.restore();
    } else if (stg === 3) {
      [['how', 'card', 'w1'], ['when', 'calendar', 'w2']].forEach(([key, icn, wk], i) => {
        const Tk = at(key) + 0.1; if (Tk <= 0) { c.setLineDash([12, 10]); c.strokeStyle = rgba(th.ink, 0.18); c.lineWidth = 3; rr(x + 336, y + 60 + i * 140, w - 340, 112, 28); c.stroke(); c.setLineDash([]); return; }
        const kk = spring(Tk, 2.2, 0.6);
        c.save(); c.translate((1 - kk) * 90, 0); c.globalAlpha *= clamp(Tk / 0.2);
        card(x + 336, y + 60 + i * 140, w - 340, 112, 28, i ? th.accent : '#ffffff', 0.12);
        ic(icn, x + 380, y + 116 + i * 140, 40, i ? '#ffffff' : th.accent, 0.1);
        kinetic(words(st[wk]), t, { x: x + 420, y: y + 128 + i * 140, size: 33, weight: 700, fam: 'InterUI', color: i ? '#ffffff' : th.ink, align: 'left', style: 'none', cap: true, bare: true });
        c.restore();
      });
    } else if (stg === 4) {
      const hk = spring(T0 - 0.2, 2.2, 0.55);
      c.save(); c.translate(rx + 30, cy - 20); c.scale(hk, hk); circle(0, 0, 76, rgba(th.ok, 0.16)); ic('person', 0, 8, 84, th.ok, 0.08); c.restore();
      if (at('paid') > 0.3) { const kk = spring(at('paid') - 0.3, 2.4, 0.5); c.save(); c.translate(rx + 84, cy - 78); c.scale(kk, kk); circle(0, 0, 28, th.ok); ic('check', 0, 0, 28, '#ffffff', 0.16); c.restore(); }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), 42);
  } else if (name === 'line') {
    // a road from home with one line across it: the distance chosen, said first, a fee past it, and an answer for the far request
    const stg = st.stage, sy = y + 56, x0 = x + 44, x1 = x + w - 20, lx = x + w * 0.47, fx = x + w * 0.86;
    line(x0, sy, x1, sy, rgba(th.ink, 0.13), 18);
    const lk = stg > 1 ? 1 : E.out(clamp((at('line') + 0.1) / 0.6));
    if (lk > 0) line(x0, sy, lerp(x0, lx, lk), sy, th.accent, 18);
    if (stg >= 3) { const pk = stg > 3 ? 1 : E.out(clamp((at('past') + 0.1) / 0.5)); if (pk > 0) { c.strokeStyle = rgba(th.ink, 0.6); c.lineWidth = 8; c.lineCap = 'round'; c.setLineDash([2, 20]); c.beginPath(); c.moveTo(lx + 22, sy); c.lineTo(lerp(lx + 22, fx - 40, pk), sy); c.stroke(); c.setLineDash([]); } }
    circle(x0, sy, 38, '#ffffff'); ic('house', x0, sy, 42, th.ink, 0.1);
    if (lk > 0.5) { const k = spring((stg > 1 ? 9 : at('line')) - 0.2, 2.4, 0.5); c.save(); c.translate(lx, sy); c.scale(1, k); fillRR(-5, -50, 10, 100, 5, th.ink); poly([5, -50, 52, -36, 5, -22], th.accent); c.restore(); }
    if (stg >= 3) { const k = stg > 3 ? 1 : spring(at('past') - 0.3, 2.3, 0.5); if (k > 0) { c.save(); c.translate(fx, sy); c.scale(k, k); circle(0, 0, 36, th.ink); ic('pin', 0, 0, 38, '#ffffff', 0.12); c.restore(); } }
    const my = y + 232;
    if (stg === 1) {
      // half an hour: half the clock face
      const cx = x + w / 2, r = 92;
      circle(cx, my, r, '#ffffff'); c.strokeStyle = rgba(th.ink, 0.8); c.lineWidth = 7; c.beginPath(); c.arc(cx, my, r, 0, TAU); c.stroke();
      for (let i = 0; i < 12; i++) { const a = i * TAU / 12; line(cx + Math.cos(a) * (r - 20), my + Math.sin(a) * (r - 20), cx + Math.cos(a) * (r - 10), my + Math.sin(a) * (r - 10), rgba(th.ink, 0.4), 4); }
      if (lk > 0) { c.fillStyle = rgba(th.accent, 0.85); c.beginPath(); c.moveTo(cx, my); c.arc(cx, my, r - 14, -Math.PI / 2, -Math.PI / 2 + Math.PI * lk); c.closePath(); c.fill(); }
      circle(cx, my, 8, th.ink);
      const dk = at('dir') + 0.1;
      if (dk > 0) [0, 1, 2, 3].forEach((i) => { const a = i * TAU / 4 - Math.PI / 4, k = spring(dk - i * 0.08, 2.4, 0.5); if (k <= 0) return; c.save(); c.translate(cx + Math.cos(a) * (r + 46), my + Math.sin(a) * (r + 46)); c.rotate(a); c.scale(k, k); poly([-18, -20, 22, 0, -18, 20], th.ink); c.restore(); });
    } else if (stg === 2) {
      [['k1', 'mobile', 'w1'], ['k2', 'store', 'w2']].forEach(([key, icn, wk], i) => {
        const bx = x + i * (w / 2 + 8), bw = w / 2 - 8, by = y + 128, Tk = at(key) + 0.1;
        if (Tk <= 0) { c.setLineDash([12, 10]); c.strokeStyle = rgba(th.ink, 0.18); c.lineWidth = 3; rr(bx, by, bw, 216, 26); c.stroke(); c.setLineDash([]); return; }
        const kk = spring(Tk, 2.2, 0.6);
        c.save(); c.translate(bx + bw / 2, by + 108); c.scale(kk, kk); c.globalAlpha *= clamp(Tk / 0.2);
        card(-bw / 2, -108, bw, 216, 26, '#ffffff', 0.12);
        circle(-bw / 2 + 56, -58, 34, rgba(th.accent, 0.14)); ic(icn, -bw / 2 + 56, -58, 40, th.accent, 0.1);
        kinetic(words(st[wk]), t, { x: -bw / 2 + 104, y: -62, size: 36, weight: 700, fam: 'InterUI', color: th.ink, align: 'left', style: 'none', cap: true, bare: true, maxW: bw - 120, lh: 42 });
        // the same small road, with its line, on each of them
        const mk = spring(Tk - 0.35, 2.3, 0.5);
        if (mk > 0) { c.save(); c.translate(0, 56); c.scale(mk, mk); line(-bw / 2 + 34, 0, bw / 2 - 34, 0, rgba(th.ink, 0.14), 14); line(-bw / 2 + 34, 0, 0, 0, th.accent, 14); circle(-bw / 2 + 34, 0, 15, th.ink); fillRR(-4, -30, 8, 60, 4, th.ink); poly([4, -30, 34, -20, 4, -10], th.accent); c.restore(); }
        c.restore();
      });
    } else if (stg === 3) {
      // the van that goes past the line, and what that costs, said before it leaves
      const loop = (t * 0.32) % 1, vx = lerp(x0 + 60, fx - 30, E.inOut(loop));
      c.save(); c.globalAlpha *= Math.sin(Math.PI * loop) > 0.15 ? 1 : Math.sin(Math.PI * loop) / 0.15; ic('van', vx, sy + 92, 88, vx > lx ? th.accent : th.ink, 0.09); c.restore();
      const Tk = at('fee') + 0.1;
      if (Tk > 0) { const k = spring(Tk, 2.3, 0.55); c.save(); c.translate(x + w * 0.56, my + 62); c.scale(k * 1.05, k * 1.05); c.rotate(-0.05); priceTag(96, th); c.restore(); }
    } else if (stg === 4) {
      const qk = spring(T0 - 0.25, 2.2, 0.6);
      c.save(); c.translate(x + 150, my + 30); c.scale(qk, qk); card(-140, -76, 280, 152, 36, '#ffffff', 0.14); poly([60, 70, 110, 70, 104, 116], '#ffffff'); circle(-70, 0, 40, th.ink); ic('pin', -70, 0, 42, '#ffffff', 0.12); T('?', 52, 34, { size: 104, weight: 800, fam: th.display, color: th.ink, align: 'center' }); c.restore();
      const Tk = at('answer') + 0.1;
      if (Tk > 0) { const k = spring(Tk, 2.3, 0.55); c.save(); c.translate(x + w - 150, my + 56); c.scale(k, k); card(-140, -76, 280, 152, 36, th.accent, 0.16); poly([-110, 70, -60, 70, -104, 116], th.accent); circle(-68, 0, 40, '#ffffff'); ic('check', -68, 0, 42, th.ok, 0.16); T('$', 14, 30, { size: 84, weight: 800, color: '#ffffff' }); fillRR(64, -16, 56, 34, 12, rgba('#ffffff', 0.9)); c.restore(); }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), 42);
  } else if (name === 'rule') {
    // one rule on one sheet: chosen, written before the first lesson, repeated with every confirmation, agreed by both
    const stg = st.stage, leaf = (lx, ly, sc, mark, k = 1) => {
      c.save(); c.translate(lx, ly); c.scale(sc, sc);
      card(-70, -80, 140, 160, 16, '#ffffff', 0.14); fillRR(-70, -80, 140, 44, 16, mark === 'ahead' ? th.ok : th.accent); c.fillStyle = mark === 'ahead' ? th.ok : th.accent; c.fillRect(-70, -56, 140, 20);
      circle(-34, -60, 6, '#ffffff'); circle(34, -60, 6, '#ffffff');
      if (mark === 'ahead') { c.save(); c.translate(0, 22); c.scale(k, k); if (k > 0) { circle(0, 0, 36, rgba(th.ok, 0.16)); ic('check', 0, 0, 44, th.ok, 0.16); } c.restore(); }
      else note(-4, 14, 1.25, th.ink);
      c.restore();
    };
    const my = y + 170;
    if (stg === 1) {
      const k0 = spring(T0 - 0.1, 2.1, 0.6);
      c.save(); c.translate(0, (1 - k0) * 40); c.globalAlpha *= clamp(T0 / 0.25);
      leaf(x + 150, my, 1.2, 'ahead', spring(at('ahead') + 0.1, 2.4, 0.5)); leaf(x + w - 150, my, 1.2, 'day');
      line(x + 258, my, x + w - 268, my, rgba(th.ink, 0.35), 6); poly([x + w - 268, my - 16, x + w - 240, my, x + w - 268, my + 16], rgba(th.ink, 0.35));
      c.restore();
      const Ck = at('charged') + 0.1;
      if (Ck > 0) { const k = spring(Ck, 2.3, 0.5); c.save(); c.translate(x + w - 62, my - 96); c.scale(k, k); c.rotate(0.1); circle(0, 0, 46, th.accent); T('$', 0, 26, { size: 70, weight: 800, color: '#ffffff', align: 'center' }); c.restore(); }
    } else if (stg === 2) {
      // the sheet, written
      const sx = x + w / 2 - 20;
      c.save(); c.translate(sx, my + 14); c.rotate(-0.03);
      card(-170, -150, 340, 300, 14, '#ffffff', 0.16); fillRR(-170, -150, 340, 14, 7, th.accent);
      leaf(-106, -76, 0.5, 'ahead'); leaf(-34, -76, 0.5, 'day');
      const wk = E.inOut(clamp((at('writing') + 0.3) / 1.1));
      for (let i = 0; i < 4; i++) { const a = clamp(wk * 4 - i); if (a > 0) fillRR(-140, -10 + i * 34, [270, 240, 280, 170][i] * a, 13, 6, rgba(th.ink, 0.7)); }
      if (wk > 0 && wk < 1) { const i = Math.min(3, Math.floor(wk * 4)), a = wk * 4 - i; c.save(); c.translate(-140 + [270, 240, 280, 170][i] * a, -4 + i * 34); c.rotate(-0.5); ic('pencil', 26, -26, 72, th.accent, 0.1); c.restore(); }
      c.restore();
      const fk = spring(T0 - 0.2, 2.2, 0.55);
      c.save(); c.translate(x + w - 86, my - 70); c.scale(fk, fk); guitar(0, 96, 0.34, 0.2); c.restore();
    } else if (stg === 3) {
      // every confirmation carries it
      [0, 1, 2].forEach((i) => {
        const Tk = at('every') + 0.1 - i * 0.22, cx = x + 116 + i * 199, k = spring(T0 - 0.1 - i * 0.1, 2.1, 0.6);
        c.save(); c.translate(cx, my + 10); c.scale(k, k); c.rotate([-0.05, 0.02, 0.06][i]);
        card(-88, -100, 176, 200, 18, '#ffffff', 0.14); circle(0, -42, 36, rgba(th.ok, 0.16)); ic('check', 0, -42, 40, th.ok, 0.15);
        fillRR(-60, 14, 120, 12, 6, rgba(th.ink, 0.3)); fillRR(-60, 38, 86, 12, 6, rgba(th.ink, 0.3));
        if (Tk > 0) { const kk = spring(Tk, 2.4, 0.5); c.save(); c.translate(52, 70); c.scale(kk, kk); leaf(0, 0, 0.52, 'ahead'); c.restore(); }
        c.restore();
      });
    } else if (stg === 4) {
      // the same sheet, with two names under it
      c.save(); c.translate(x + w / 2, my + 14); c.rotate(0.02); const k = spring(T0 - 0.1, 2.1, 0.6); c.scale(k, k);
      card(-210, -150, 420, 300, 14, '#ffffff', 0.16); fillRR(-210, -150, 420, 14, 7, th.accent);
      leaf(-140, -70, 0.56, 'ahead'); leaf(-60, -70, 0.56, 'day');
      for (let i = 0; i < 3; i++) fillRR(10, -104 + i * 30, [170, 140, 110][i], 12, 6, rgba(th.ink, 0.55));
      [0, 1].forEach((i) => {
        const bx = -180 + i * 200; line(bx, 110, bx + 160, 110, rgba(th.ink, 0.25), 3);
        const sk = E.inOut(clamp((at('both') + 0.1 - i * 0.35) / 0.5));
        if (sk > 0) { c.strokeStyle = i ? th.accent : rgba(th.ink, 0.85); c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); for (let j = 0; j <= Math.floor(26 * sk); j++) { const px = bx + 6 + j * 5.6, py = 86 + Math.sin(j * (i ? 1.3 : 0.85) + i) * 16 * (1 - j / 40); if (j) c.lineTo(px, py); else c.moveTo(px, py); } c.stroke(); }
      });
      c.restore();
      if (at('both') > 0.75) { const kk = spring(at('both') - 0.75, 2.4, 0.5); c.save(); c.translate(x + w / 2 + 196, my - 124); c.scale(kk, kk); circle(0, 0, 36, th.ok); ic('check', 0, 0, 36, '#ffffff', 0.16); c.restore(); }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), 42);
  } else if (name === 'queue') {
    // a full month and a waiting list: a date instead of a no, the list itself, the next name written to, everyone in line
    const stg = st.stage, cols = ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'];
    const cal = (cx, cy, cell, open, ok) => {
      for (let i = 0; i < 28; i++) {
        const gx = cx + (i % 7 - 3) * (cell + 6), gy = cy + (Math.floor(i / 7) - 1.5) * (cell + 6), isO = i === open;
        const kin = E.out(clamp((T0 - 0.05 - i * 0.012) / 0.25));
        c.save(); c.translate(gx, gy); c.scale(kin * (isO ? 1 + 0.14 * ok : 1), kin * (isO ? 1 + 0.14 * ok : 1));
        fillRR(-cell / 2, -cell / 2, cell, cell, cell * 0.24, isO && ok > 0 ? mix('#cfc6b6', th.accent, clamp(ok)) : '#cfc6b6');
        if (isO && ok > 0.5) ic('check', 0, 0, cell * 0.62, '#ffffff', 0.17);
        else fillRR(-cell * 0.26, -cell * 0.06, cell * 0.52, cell * 0.12, cell * 0.06, rgba(th.ink, 0.3));
        c.restore();
      }
    };
    const row = (rx, ry, rw, i, a, b, d, hot = 0) => {
      fillRR(rx, ry, rw, 62, 16, hot > 0 ? mix('#ffffff', '#fde7dc', hot) : '#ffffff'); circle(rx + 34, ry + 31, 20, cols[i % 5]);
      if (a > 0) fillRR(rx + 66, ry + 23, (110 + (i * 37) % 50) * a, 16, 8, rgba(th.ink, 0.7));
      if (b > 0) for (let j = 0; j < 7; j++) fillRR(rx + 250 + j * 17 + (j > 2 ? 9 : 0), ry + 21, 12, 20, 3, rgba(th.ink, 0.38 * b));
      if (d > 0) { c.save(); c.translate(rx + rw - 44, ry + 31); c.scale(d, d); circle(0, 0, 22, rgba(th.accent, 0.16)); ic('wrench', 0, 0, 26, th.accent, 0.12); c.restore(); }
    };
    if (stg === 1) cal(x + w / 2, y + 168, 58, 19, spring(at('date') + 0.1, 2.3, 0.5));
    else if (stg === 2) {
      for (let i = 0; i < 4; i++) {
        const k = spring(T0 - 0.1 - i * 0.07, 2.1, 0.6); c.save(); c.translate(0, (1 - k) * 30); c.globalAlpha *= clamp((T0 - i * 0.07) / 0.2);
        row(x + 30, y + 14 + i * 78, w - 60, i, E.out(clamp((at('name') + 0.1 - i * 0.06) / 0.3)), clamp((at('number') + 0.1 - i * 0.06) / 0.3), spring(at('need') + 0.1 - i * 0.08, 2.3, 0.5));
        c.restore();
      }
    } else if (stg === 3) {
      const ok = spring(at('open') + 0.1, 2.3, 0.5), wk = at('write') + 0.1, sent = wk > 0 ? E.inOut(clamp(wk / 0.7)) : 0;
      cal(x + 146, y + 170, 30, 12, ok);
      for (let i = 0; i < 3; i++) { c.save(); c.globalAlpha *= i === 0 ? 1 : 1 - 0.25 * sent; row(x + 300, y + 60 + i * 78, w - 300, i, 1, 0, 0, i === 0 ? sent : 0); c.restore(); }
      if (wk > 0) {
        const mk = spring(wk, 2.4, 0.5), mx = lerp(x + w - 40, x + 196, E.inOut(clamp((wk - 0.25) / 0.8))), my = lerp(y + 91, y + 150, E.inOut(clamp((wk - 0.25) / 0.8)));
        c.save(); c.translate(mx, my); c.scale(mk, mk); circle(0, 0, 30, th.accent); ic('mail', 0, 0, 30, '#ffffff', 0.13); c.restore();
      }
    } else if (stg === 4) {
      line(x + 40, y + 236, x + w - 40, y + 236, rgba(th.ink, 0.14), 10);
      for (let i = 0; i < 5; i++) {
        const cx2 = x + 76 + i * 119, k = spring(Math.max(T0 - 0.1, at('line') + 0.1) - i * 0.1, 2.2, 0.55);
        c.save(); c.translate(cx2, y + 170); c.scale(k, k); circle(0, 0, 48, i ? rgba(th.ink, 0.08) : rgba(th.accent, 0.16)); ic('person', 0, 5, 54, i ? th.ink : th.accent, 0.08); c.restore();
        const kk = spring(at('know') + 0.1 - i * 0.1, 2.4, 0.5);
        if (kk > 0) { c.save(); c.translate(cx2 + 30, y + 92); c.scale(kk, kk); fillRR(-27, -24, 54, 48, 10, '#ffffff'); fillRR(-27, -24, 54, 16, 8, th.accent); ic('check', 0, 6, 22, th.ok, 0.2); c.restore(); }
      }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'pickup') {
    // pickup made boring: one window, one spot, orders ahead, and a Saturday that runs itself
    const stg = st.stage, cols = ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9', '#9cc9a3'];
    if (stg === 1) {
      const k0 = spring(T0 - 0.1, 2.1, 0.6);
      c.save(); c.translate(x + 150, y + 176); c.rotate(-0.04); c.scale(k0, k0);
      card(-130, -110, 260, 220, 18, '#ffffff', 0.16); fillRR(-130, -110, 260, 60, 18, th.accent); c.fillStyle = th.accent; c.fillRect(-130, -78, 260, 28);
      circle(-64, -80, 9, '#ffffff'); circle(64, -80, 9, '#ffffff');
      kinetic(words(st.dayWords), t, { x: 0, y: 48, size: 50, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', cap: true, bare: true });
      c.restore();
      const cx2 = x + w - 160, cy2 = y + 176, r = 112, wk = E.inOut(clamp((at('win') + 0.4) / 0.9));
      circle(cx2, cy2, r, '#ffffff'); c.strokeStyle = rgba(th.ink, 0.8); c.lineWidth = 7; c.beginPath(); c.arc(cx2, cy2, r, 0, TAU); c.stroke();
      if (wk > 0) { c.fillStyle = rgba(th.accent, 0.85); c.beginPath(); c.moveTo(cx2, cy2); c.arc(cx2, cy2, r - 16, -Math.PI, -Math.PI + Math.PI / 2 * wk); c.closePath(); c.fill(); }
      for (let i = 0; i < 12; i++) { const a = i * TAU / 12; line(cx2 + Math.cos(a) * (r - 22), cy2 + Math.sin(a) * (r - 22), cx2 + Math.cos(a) * (r - 10), cy2 + Math.sin(a) * (r - 10), rgba(th.ink, 0.45), 4); }
      circle(cx2, cy2, 9, th.ink);
    } else if (stg === 2) {
      // the side of the house: a door, a green mat, and a pin that lands on it
      const wx = x + 96, ww = w - 192, gy = y + 318, dx = x + w / 2 + 40;
      fillRR(wx, y + 36, ww, gy - y - 36, 8, '#f2e6d2'); for (let i = 1; i < 6; i++) line(wx, y + 36 + i * 47, wx + ww, y + 36 + i * 47, rgba('#8a623c', 0.14), 3);
      fillRR(wx + 44, y + 96, 110, 110, 8, '#bcd7ea'); line(wx + 99, y + 96, wx + 99, y + 206, '#f2e6d2', 6); line(wx + 44, y + 151, wx + 154, y + 151, '#f2e6d2', 6);
      fillRR(dx - 62, y + 92, 124, gy - y - 92, 8, '#8a4f2f'); fillRR(dx - 46, y + 110, 92, 70, 6, rgba('#ffffff', 0.14)); circle(dx + 40, y + 216, 8, '#e9c46a');
      line(x + 40, gy, x + w - 40, gy, rgba(th.ink, 0.22), 6);
      const mk = spring(at('mat') + 0.1, 2.3, 0.5);
      if (mk > 0) { c.save(); c.translate(dx, gy + 16); c.scale(mk, 1); fillRR(-92, -12, 184, 26, 8, '#3f9a55'); for (let i = 0; i < 7; i++) line(-76 + i * 25, -8, -76 + i * 25, 10, rgba('#ffffff', 0.25), 3); c.restore(); }
      const pk = at('door') + 0.1;
      if (pk > 0) { const k = spring(pk, 2.3, 0.45); c.save(); c.translate(dx, y + 58 - (1 - clamp(pk / 0.25)) * 80); c.scale(k, k); circle(0, 0, 40, th.accent); ic('pin', 0, 0, 42, '#ffffff', 0.12); c.restore(); }
    } else if (stg === 3) {
      for (let i = 0; i < 4; i++) {
        const ry = y + 14 + i * 78, k = spring(T0 - 0.1 - i * 0.07, 2.1, 0.6), n = [2, 1, 3, 2][i];
        c.save(); c.translate(0, (1 - k) * 30); c.globalAlpha *= clamp((T0 - i * 0.07) / 0.2);
        fillRR(x + 30, ry, w - 60, 62, 16, '#ffffff');
        const a = E.out(clamp((at('whom') + 0.1 - i * 0.06) / 0.3));
        if (a > 0) { c.save(); c.globalAlpha *= a; circle(x + 64, ry + 31, 20, cols[i % 5]); c.restore(); fillRR(x + 96, ry + 23, (120 + (i * 37) % 50) * a, 16, 8, rgba(th.ink, 0.7)); }
        for (let j = 0; j < n; j++) { const bk = spring(at('many') + 0.1 - i * 0.08 - j * 0.06, 2.4, 0.5); if (bk > 0) { c.save(); c.translate(x + w - 70 - j * 40, ry + 56); c.scale(bk, bk); sauceBottle(0, 0, 0.3, '#c9342b'); c.restore(); } }
        c.restore();
      }
    } else if (stg === 4) {
      // a table of bottles, a list with every name ticked, a phone that stays quiet
      const tk = spring(Math.max(-1, at('table')) + 0.1, 2.1, 0.6), ty = y + 300;
      if (at('table') > -0.1) {
        c.save(); c.translate(x + w / 2, ty); c.scale(tk, tk);
        fillRR(-250, -14, 500, 22, 8, '#8a623c'); fillRR(-220, 8, 16, 60, 4, '#7a5532'); fillRR(204, 8, 16, 60, 4, '#7a5532');
        for (let i = 0; i < 6; i++) sauceBottle(-200 + i * 80, -14, 0.62, ['#c9342b', '#d2552b', '#e0902b'][i % 3]);
        c.restore();
      }
      const lk = spring(at('list') + 0.1, 2.2, 0.55);
      if (lk > 0) {
        c.save(); c.translate(x + w - 130, y + 96); c.rotate(0.04); c.scale(lk, lk);
        card(-96, -92, 192, 184, 14, '#ffffff', 0.16); fillRR(-36, -104, 72, 24, 8, rgba(th.ink, 0.7));
        for (let i = 0; i < 4; i++) { const ck = spring(at('list') - 0.15 - i * 0.12, 2.4, 0.5); fillRR(-70, -58 + i * 36, 96, 12, 6, rgba(th.ink, 0.55)); if (ck > 0) { c.save(); c.translate(62, -52 + i * 36); c.scale(ck, ck); circle(0, 0, 13, th.ok); ic('check', 0, 0, 14, '#ffffff', 0.2); c.restore(); } }
        c.restore();
      }
      const pk = spring(at('phone') + 0.1, 2.2, 0.55);
      if (pk > 0) {
        c.save(); c.translate(x + 120, y + 100); c.rotate(-0.06); c.scale(pk, pk);
        fillRR(-56, -96, 112, 192, 22, th.ink); fillRR(-46, -84, 92, 168, 14, '#2f3a4a'); ic('moon', 0, -8, 56, '#f3e9b0', 0.1);
        c.restore();
      }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'trust') {
    // trust made visible: meet first, a written checklist, a photo after every visit, and the booking that comes back
    const stg = st.stage;
    const bowl = (bx, by, s, full) => { c.save(); c.translate(bx, by); c.scale(s, s); if (full > 0) { c.fillStyle = '#b5773f'; c.beginPath(); c.ellipse(0, -14, 40 * (0.6 + 0.4 * full), 12 * full, 0, 0, TAU); c.fill(); for (let i = 0; i < 5; i++) circle(-24 + i * 12, -18 - (i % 2) * 5, 6 * full, '#9a5f2e'); } poly([-50, -14, 50, -14, 36, 22, -36, 22], '#5b8fb9'); fillRR(-50, -18, 100, 10, 5, '#4a7aa0'); c.restore(); };
    if (stg === 1) {
      const mk = spring(at('meet') + 0.2, 2.2, 0.6);
      if (mk > 0) { c.save(); c.translate(x + 140, y + 170); c.scale(mk, mk); circle(0, 0, 92, rgba(th.accent, 0.14)); ic('person', 0, 8, 110, th.ink, 0.08); c.restore(); }
      const ck = spring(at('meet') - 0.05, 2.2, 0.6);
      if (ck > 0) { c.save(); c.translate(x + w - 150, y + 250); c.scale(ck * 0.66, ck * 0.66); catSit(0, 0, 1, '#e08a3c', t); c.restore(); }
      // ten minutes on a small clock between them
      const tk = at('ten') + 0.1, wk = E.inOut(clamp(tk / 0.8)), cx2 = x + w / 2 - 6, cy2 = y + 116;
      if (tk > -0.1) {
        const k = spring(tk + 0.1, 2.3, 0.5); c.save(); c.translate(cx2, cy2); c.scale(k, k);
        circle(0, 0, 58, '#ffffff'); c.strokeStyle = th.ink; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 58, 0, TAU); c.stroke();
        if (wk > 0) { c.fillStyle = rgba(th.accent, 0.85); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 48, -Math.PI / 2, -Math.PI / 2 + TAU / 6 * wk); c.closePath(); c.fill(); }
        circle(0, 0, 6, th.ink); c.restore();
      }
      const dk = spring(at('decides') + 0.1, 2.4, 0.5);
      if (dk > 0) { c.save(); c.translate(x + w - 92, y + 66); c.scale(dk, dk); circle(0, 0, 34, th.ok); ic('check', 0, 0, 34, '#ffffff', 0.18); c.restore(); }
    } else if (stg === 2) {
      const draw = [
        (ix, iy) => bowl(ix, iy + 6, 0.5, 1),
        (ix, iy) => { c.fillStyle = '#5b8fb9'; c.beginPath(); c.moveTo(ix, iy - 22); c.bezierCurveTo(ix + 20, iy, ix + 16, iy + 20, ix, iy + 20); c.bezierCurveTo(ix - 16, iy + 20, ix - 20, iy, ix, iy - 22); c.fill(); },
        (ix, iy) => { fillRR(ix - 24, iy - 8, 48, 26, 6, '#8a9299'); fillRR(ix - 28, iy - 14, 56, 10, 5, '#6b7078'); },
        (ix, iy) => { poly([ix - 16, iy + 4, ix + 16, iy + 4, ix + 12, iy + 22, ix - 12, iy + 22], '#c9744a'); c.fillStyle = '#4f9a5c'; [[-10, -10, -0.5], [10, -10, 0.5], [0, -18, 0]].forEach(([dx, dy, r]) => { c.save(); c.translate(ix + dx, iy + dy); c.rotate(r); c.beginPath(); c.ellipse(0, 0, 7, 15, 0, 0, TAU); c.fill(); c.restore(); }); },
      ];
      ['food', 'water', 'litter', 'plant'].forEach((key, i) => {
        const ry = y + 10 + i * 76, k = spring(T0 - 0.1 - i * 0.07, 2.1, 0.6);
        c.save(); c.translate(0, (1 - k) * 30); c.globalAlpha *= clamp((T0 - i * 0.07) / 0.2);
        fillRR(x + 30, ry, w - 60, 64, 16, '#ffffff'); circle(x + 74, ry + 32, 26, rgba(th.accent, 0.1)); draw[i](x + 74, ry + 30);
        fillRR(x + 120, ry + 25, [150, 120, 170, 190][i], 14, 7, rgba(th.ink, 0.6));
        const tk = spring(at(key) + 0.1, 2.4, 0.5);
        if (tk > 0) { c.save(); c.translate(x + w - 70, ry + 32); c.scale(tk, tk); circle(0, 0, 20, th.ok); ic('check', 0, 0, 20, '#ffffff', 0.2); c.restore(); }
        c.restore();
      });
    } else if (stg === 3) {
      // one picture, sent after the visit: a full bowl, a calm cat
      const pk = spring(Math.max(T0 - 0.1, at('photo') + 0.1), 2.2, 0.6), px = x + w / 2, py = y + 160;
      c.save(); c.translate(px, py); c.rotate(-0.04); c.scale(pk, pk);
      fillRR(-118, -150, 236, 300, 28, th.ink); fillRR(-104, -132, 208, 264, 16, '#f5ead8');
      c.save(); rr(-104, -132, 208, 264, 16); c.clip();
      c.fillStyle = '#cbb79a'; c.fillRect(-104, 60, 208, 80);
      const fk = E.out(clamp((at('bowl') + 0.1) / 0.5)); bowl(-44, 88, 0.62, fk);
      catSit(44, 112, 0.5, '#e08a3c', t, at('calm') > -0.1 ? 1 : 0);
      c.restore(); c.restore();
      const sk = spring(at('calm') + 0.2, 2.4, 0.5);
      if (sk > 0) { c.save(); c.translate(px + 120, py - 130); c.scale(sk, sk); circle(0, 0, 32, th.ok); ic('check', 0, 0, 32, '#ffffff', 0.18); c.restore(); }
      const mk = at('photo') + 0.1;
      if (mk > 0) { const k = spring(mk, 2.4, 0.5), mx = lerp(px + 230, px + 130, E.out(clamp(mk / 0.6))); c.save(); c.translate(mx, py + 40); c.scale(k, k); circle(0, 0, 30, th.accent); ic('camera', 0, 0, 32, '#ffffff', 0.12); c.restore(); }
    } else if (stg === 4) {
      // the beach, and the next booking made before the flight home
      const bk = spring(T0 - 0.1, 2.1, 0.6), bx = x + 40, bw = w - 80;
      c.save(); c.globalAlpha *= clamp(T0 / 0.3);
      fillRR(bx, y + 20, bw, 270, 22, '#cfe7f2'); c.fillStyle = '#7fb6d6'; c.fillRect(bx, y + 170, bw, 40); c.fillStyle = '#f1dcb0'; c.fillRect(bx, y + 210, bw, 80);
      c.save(); rr(bx, y + 20, bw, 270, 22); c.clip(); c.fillStyle = '#f1dcb0'; c.fillRect(bx, y + 210, bw, 80); c.restore();
      circle(bx + bw - 90, y + 80, 34 * bk, '#f2c14e');
      line(bx + 150, y + 270, bx + 190, y + 120, '#6b7078', 6); c.fillStyle = th.accent; c.beginPath(); c.moveTo(bx + 90, y + 136); c.quadraticCurveTo(bx + 190, y + 60, bx + 290, y + 104); c.closePath(); c.fill();
      c.restore();
      const ck = spring(at('books') + 0.1, 2.2, 0.55);
      if (ck > 0) {
        c.save(); c.translate(x + w - 150, y + 200); c.rotate(0.05); c.scale(ck, ck);
        card(-84, -76, 168, 152, 14, '#ffffff', 0.18); fillRR(-84, -76, 168, 40, 14, th.accent); c.fillStyle = th.accent; c.fillRect(-84, -56, 168, 20);
        circle(0, 18, 28, th.ok); ic('check', 0, 18, 28, '#ffffff', 0.2);
        c.restore();
      }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'deadline') {
    // a last order date said early, a number you can make, a note to last year's customers, and a quiet twenty third
    const stg = st.stage;
    const cal = (cx2, cy2, ws, hot, k) => {
      c.save(); c.translate(cx2, cy2); c.scale(k, k);
      card(-120, -100, 240, 200, 16, '#ffffff', 0.16); fillRR(-120, -100, 240, 50, 16, hot ? th.accent : '#b9b1a4'); c.fillStyle = hot ? th.accent : '#b9b1a4'; c.fillRect(-120, -74, 240, 24);
      circle(-60, -76, 8, '#ffffff'); circle(60, -76, 8, '#ffffff');
      kinetic(words(ws), t, { x: 0, y: 30, size: 42, weight: 800, fam: 'InterUI', color: th.ink, align: 'center', style: 'none', bare: true, maxW: 210, lh: 46 });
      c.restore();
    };
    if (stg === 1) {
      const k1 = spring(Math.max(T0 - 0.1, at('nov') + 0.1), 2.2, 0.6);
      cal(x + 160, y + 160, st.novWords, true, k1);
      const sk = spring(at('nov') + 0.3, 2.4, 0.5);
      if (sk > 0) { c.save(); c.translate(x + 262, y + 74); c.scale(sk, sk); circle(0, 0, 28, th.ok); ic('check', 0, 0, 28, '#ffffff', 0.2); c.restore(); }
      const nk = at('not') + 0.1;
      if (nk > 0) {
        const k2 = spring(nk, 2.2, 0.6); c.save(); c.globalAlpha *= 0.85; cal(x + w - 160, y + 176, st.lateWords, false, k2 * 0.9); c.restore();
        const xk = spring(nk - 0.3, 2.4, 0.5); if (xk > 0) { c.save(); c.translate(x + w - 70, y + 92); c.scale(xk, xk); circle(0, 0, 28, th.accent); ic('x', 0, 0, 26, '#ffffff', 0.2); c.restore(); }
      }
    } else if (stg === 2) {
      // twelve wreaths, then gone one by one, and the page says so
      const gk = at('gone') + 0.1;
      for (let i = 0; i < 12; i++) {
        const gx = x + 80 + (i % 6) * 84, gy = y + 80 + Math.floor(i / 6) * 100, k = spring(Math.max(T0 - 0.1, at('many') + 0.1) - i * 0.04, 2.3, 0.5);
        const gone = gk > 0 ? E.out(clamp((gk - i * 0.08) / 0.3)) : 0;
        if (k <= 0) continue;
        circle(gx, gy, 36, rgba(th.ink, 0.06));
        c.save(); c.translate(gx, gy); c.scale(k * (1 - 0.3 * gone), k * (1 - 0.3 * gone)); c.globalAlpha *= 1 - gone; wreath(0, -4, 26); c.restore();
      }
      const pk = spring(at('page') + 0.1, 2.3, 0.5);
      if (pk > 0) { c.save(); c.translate(x + w / 2, y + 286); c.scale(pk, pk); fillRR(-170, -26, 340, 52, 26, '#ffffff'); circle(-138, 0, 18, th.ok); ic('check', -138, 0, 18, '#ffffff', 0.2); fillRR(-108, -7, 220, 14, 7, rgba(th.ink, 0.6)); c.restore(); }
    } else if (stg === 3) {
      // a week before the date: a note to everyone who bought last year
      const nk = at('note') + 0.1;
      for (let i = 0; i < 4; i++) {
        const ry = y + 14 + i * 76, k = spring(T0 - 0.1 - i * 0.07, 2.1, 0.6), sent = nk > 0 ? E.inOut(clamp((nk - 0.2 - i * 0.18) / 0.5)) : 0;
        c.save(); c.translate(0, (1 - k) * 30); c.globalAlpha *= clamp((T0 - i * 0.07) / 0.2);
        fillRR(x + 30, ry, w - 60, 62, 16, sent > 0.9 ? '#fde7dc' : '#ffffff'); circle(x + 64, ry + 31, 20, ['#cfa38a', '#8fb3c9', '#c9b38f', '#b9a3c9'][i]);
        fillRR(x + 96, ry + 23, 130 + (i * 37) % 50, 16, 8, rgba(th.ink, 0.7));
        c.save(); c.translate(x + w - 170, ry + 31); wreath(0, 0, 16); c.restore();
        if (sent > 0) { const mk = spring(sent * 0.6, 2.4, 0.5); c.save(); c.translate(x + w - 70, ry + 31); c.scale(mk, mk); circle(0, 0, 22, th.accent); ic('mail', 0, 0, 22, '#ffffff', 0.13); c.restore(); }
        c.restore();
      }
    } else if (stg === 4) {
      // requests by week: the rush moves early, the twenty third goes quiet, and Christmas Eve is yours
      const H = [0.55, 0.9, 1, 0.7, 0.35, 0.12], qk = at('quiet') + 0.1;
      line(x + 40, y + 270, x + w - 40, y + 270, rgba(th.ink, 0.18), 6);
      H.forEach((hv, i) => {
        const k = E.out(clamp((T0 - 0.15 - i * 0.08) / 0.5)), bx = x + 70 + i * ((w - 140) / 6), hh = 210 * hv * k;
        fillRR(bx, y + 266 - hh, (w - 140) / 6 - 18, hh, 10, i === 5 ? (qk > 0 ? th.ok : rgba(th.accent, 0.5)) : rgba(th.accent, i < 3 ? 0.9 : 0.6));
      });
      const ek = spring(at('eve') + 0.1, 2.3, 0.5);
      if (ek > 0) { c.save(); c.translate(x + w - 92, y + 66); c.scale(ek, ek); circle(0, 0, 40, '#2f3a4a'); ic('moon', 0, 0, 46, '#f3e9b0', 0.1); ic('star', 22, -18, 18, '#f3e9b0', 0.1); c.restore(); }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'gift') {
    // a real gift: a note with a name and a code, a date range, one page to book with the code, January students
    const stg = st.stage;
    const chip = (cx, cy, s, n) => {
      c.save(); c.translate(cx, cy); c.scale(s, s);
      fillRR(-120, -30, 240, 60, 14, '#ffffff'); c.strokeStyle = th.accent; c.lineWidth = 4; c.setLineDash([10, 8]); rr(-120, -30, 240, 60, 14); c.stroke(); c.setLineDash([]);
      if (n > 0) { c.save(); c.beginPath(); c.rect(-100, -30, 200 * n / 9, 60); c.clip(); T('GIFT 4821', -92, 13, { size: 34, weight: 800, color: th.ink }); c.restore(); }
      c.restore();
    };
    if (stg === 1) {
      const tk = at('tree');
      if (tk > -0.1) {
        const k = spring(tk + 0.1, 2.0, 0.65), tx = x + 120, ty = y + 300;
        c.save(); c.translate(tx, ty); c.scale(k, k);
        fillRR(-12, -10, 24, 40, 4, '#8a5a3a');
        [[0, -230, 70], [0, -160, 95], [0, -80, 120]].forEach(([dx, dy, r]) => poly([dx - r, dy + 90, dx, dy, dx + r, dy + 90], '#3f7d54'));
        circle(-30, -100, 7, '#f2c14e'); circle(34, -60, 7, '#e86a6a'); circle(10, -170, 7, '#f2c14e');
        c.restore();
      }
      const nk = spring(T0 - 0.05, 2.1, 0.6), nx = x + 260, ny = y + 50;
      c.save(); c.translate(nx + 170, ny + 120); c.rotate(-0.04); c.scale(nk, nk); c.translate(-170, -120); c.globalAlpha *= clamp(T0 / 0.25);
      card(0, 0, 340, 240, 18, '#fffaf0', 0.14);
      c.fillStyle = th.accent; c.fillRect(290, 0, 22, 240);
      giftBox(301, 34, 0.75, th.accent, '#ffffff');
      T('Gift', 30, 62, { size: 46, weight: 800, fam: th.display, color: th.ink });
      const ak = at('name');
      if (ak > -0.1) {
        const m = clamp((ak + 0.1) / 0.7);
        c.strokeStyle = '#2f4a6b'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath();
        for (let px = 0; px <= 200 * m; px += 5) { const yy = 110 + Math.sin(px * 0.2) * 8 - Math.abs(Math.sin(px * 0.07)) * 6; px ? c.lineTo(32 + px, yy) : c.moveTo(32 + px, yy); }
        c.stroke(); line(30, 128, 250, 128, rgba(th.ink, 0.15), 3);
      }
      const ck = at('code');
      if (ck > -0.1) chip(150, 186, 0.8, Math.round(clamp((ck + 0.1) / 0.6) * 9));
      c.restore();
    } else if (stg === 2) {
      const bk = spring(T0 - 0.05, 2.1, 0.6), tw = 92, gap = 12, tx0 = x + (w - (6 * tw + 5 * gap)) / 2, ty = y + 40;
      c.save(); c.translate(0, (1 - bk) * 30); c.globalAlpha *= clamp(T0 / 0.25);
      const j = at('January'), a = at('April');
      const ext = j < -0.05 ? 0 : a < -0.05 ? 1 : lerp(1, 4, E.inOut(clamp((a + 0.1) / 0.6)));
      for (let i = 0; i < 6; i++) {
        const xx = tx0 + i * (tw + gap), on = i < Math.ceil(ext - 0.001) && ext > 0;
        card(xx, ty, tw, 120, 14, on ? th.accent : '#ffffff', 0.1);
        fillRR(xx, ty, tw, 30, 14, on ? mix(th.accent, '#000000', 0.15) : rgba(th.ink, 0.08));
        for (let r = 0; r < 3; r++) for (let q = 0; q < 4; q++) circle(xx + 18 + q * 19, ty + 54 + r * 22, 4, on ? rgba('#ffffff', 0.7) : rgba(th.ink, 0.18));
      }
      if (ext > 0) {
        const x1 = tx0 + 10, x2 = tx0 + (ext - 1) * (tw + gap) + tw - 10;
        line(x1, ty + 160, x2, ty + 160, th.accent, 10); circle(x1, ty + 160, 14, th.accent); circle(x2, ty + 160, 14, th.accent);
        T('January', x1 - 10, ty + 214, { size: 32, weight: 700, color: th.ink, alpha: clamp((j + 0.1) / 0.3) });
        if (a > -0.1) T('April', tx0 + 3 * (tw + gap) + tw / 2, ty + 214, { size: 32, weight: 700, color: th.ink, align: 'center', alpha: clamp((a + 0.1) / 0.3) });
      }
      c.restore();
      const fk = at('forever');
      if (fk > -0.1) {
        const k = spring(fk + 0.1, 2.3, 0.55);
        c.save(); c.translate(x + w / 2, y + 322); c.scale(k * 0.8, k * 0.8);
        c.strokeStyle = rgba(th.ink, 0.55); c.lineWidth = 12; c.beginPath();
        for (let u = 0; u <= TAU + 0.01; u += 0.08) { const d = 1 + Math.sin(u) ** 2, px = 80 * Math.cos(u) / d, py = 80 * Math.sin(u) * Math.cos(u) / d; u ? c.lineTo(px, py) : c.moveTo(px, py); }
        c.stroke();
        const sk2 = E.out(clamp((fk - 0.15) / 0.3)); line(-90, 50, lerp(-90, 90, sk2), lerp(50, -50, sk2), '#d64545', 12);
        c.restore();
      }
    } else if (stg === 3) {
      const pk = spring(T0 - 0.05, 2.1, 0.6), px = x + w / 2 - 130, py = y + 4;
      c.save(); c.translate(0, (1 - pk) * 40); c.globalAlpha *= clamp(T0 / 0.25);
      fillRR(px, py, 260, 330, 30, '#1d2126'); fillRR(px + 10, py + 12, 240, 306, 22, '#f4f5f7');
      fillRR(px + 28, py + 34, 110, 12, 6, rgba(th.ink, 0.5));
      const ck = at('code');
      chip(px + 130, py + 92, 0.82, ck < -0.1 ? 0 : Math.round(clamp((ck + 0.1) / 0.6) * 9));
      const ak = at('alone');
      for (let i = 0; i < 6; i++) {
        const gx = px + 32 + (i % 3) * 68, gy = py + 150 + Math.floor(i / 3) * 62, pick = i === 4 && ak > -0.1;
        fillRR(gx, gy, 58, 50, 12, pick ? th.accent : (i === 1 ? '#f1f2f3' : rgba(th.accent, 0.12)));
        if (pick) { const k = spring(ak + 0.1, 2.4, 0.5); c.save(); c.translate(gx + 29, gy + 25); c.scale(k, k); ic('check', 0, 0, 26, '#ffffff', 0.2); c.restore(); }
      }
      c.restore();
      if (ak > -0.1) { const k = spring(ak + 0.1, 2.2, 0.6); c.save(); c.translate(px + 330, py + 230); c.scale(k, k); circle(0, 0, 60, rgba(th.accent, 0.14)); ic('person', 0, 6, 74, th.ink, 0.08); c.restore(); }
    } else if (stg === 4) {
      const ck = spring(T0 - 0.05, 2.1, 0.6), cx2 = x + 40, cw = 330;
      c.save(); c.translate(0, (1 - ck) * 30); c.globalAlpha *= clamp(T0 / 0.25);
      card(cx2, y + 10, cw, 310, 18, '#ffffff', 0.12); fillRR(cx2, y + 10, cw, 64, 18, th.accent); c.fillStyle = th.accent; c.fillRect(cx2, y + 50, cw, 24);
      T('January', cx2 + 26, y + 56, { size: 34, weight: 800, color: '#ffffff' });
      [0, 1, 2].forEach((i) => { const jk = spring(at('students') + 0.1 - i * 0.18, 2.3, 0.55); if (jk <= 0) return; c.save(); c.translate(cx2 + cw / 2, y + 124 + i * 66); c.scale(jk, jk); fillRR(-140, -26, 280, 52, 14, rgba(th.accent, 0.1)); circle(-110, 0, 18, th.accent); ic('person', -110, 2, 22, '#ffffff', 0.12); fillRR(-80, -6, 130, 12, 6, rgba(th.ink, 0.45)); giftBox(110, 4, 0.4, th.accent, '#ffffff'); c.restore(); });
      c.restore();
      const pk = at('call');
      if (pk > -0.1) { const k = spring(pk + 0.1, 2.3, 0.55); c.save(); c.translate(x + w - 120, y + 150); c.scale(k, k); circle(0, 0, 70, '#ffffff'); ic('phone', 0, 0, 56, rgba(th.ink, 0.5), 0.1); line(-46, 46, 46, -46, '#d64545', 10); c.restore(); }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'ask') {
    // one question: ask every new customer, write it next to their name, count once a month, stop guessing
    const stg = st.stage, SRC = [['search', 0.82], ['person', 0.58], ['camera', 0.26], ['store', 0.04]];
    if (stg === 1) {
      const pk = at('customer');
      if (pk > -0.1) { const k = spring(pk + 0.1, 2.2, 0.6); c.save(); c.translate(x + 110, y + 230); c.scale(k, k); circle(0, 0, 86, rgba(th.accent, 0.14)); ic('person', 0, 8, 104, th.ink, 0.08); c.restore(); }
      const hk = at('How');
      if (hk > -0.1) {
        const k = spring(hk + 0.1, 2.3, 0.55), bx = x + 230, by = y + 40;
        c.save(); c.translate(bx, by + 70); c.scale(k, k); c.translate(-bx, -(by + 70));
        card(bx, by, 380, 140, 30, th.accent, 0.14); poly([bx + 40, by + 136, bx + 10, by + 186, bx + 90, by + 136], th.accent);
        T('How did you', bx + 30, by + 60, { size: 40, weight: 800, color: '#ffffff' }); T('find me?', bx + 30, by + 110, { size: 40, weight: 800, color: '#ffffff' });
        c.restore();
      }
    } else if (stg === 2) {
      const bk = spring(T0 - 0.05, 2.1, 0.6), lx = x + 30, lw = w - 60;
      c.save(); c.translate(0, (1 - bk) * 30); c.globalAlpha *= clamp(T0 / 0.25);
      card(lx, y + 10, lw, 300, 20, '#ffffff', 0.12);
      SRC.slice(0, 3).forEach(([icn], i) => {
        const ry = y + 44 + i * 88;
        circle(lx + 50, ry + 30, 26, rgba(th.ink, 0.1)); ic('person', lx + 50, ry + 33, 30, rgba(th.ink, 0.55), 0.1);
        fillRR(lx + 92, ry + 16, [150, 120, 170][i], 12, 6, rgba(th.ink, 0.5)); fillRR(lx + 92, ry + 38, 90, 9, 4, rgba(th.ink, 0.22));
        const k = spring(at('answer') + 0.1 - i * 0.22, 2.3, 0.55);
        if (k > 0) { c.save(); c.translate(lx + lw - 110, ry + 30); c.scale(k, k); fillRR(-80, -24, 160, 48, 24, rgba(th.accent, 0.14)); circle(-52, 0, 16, th.accent); ic(icn, -52, 0, 16, '#ffffff', 0.13); fillRR(-26, -5, 76, 10, 5, rgba(th.ink, 0.5)); c.restore(); }
        if (i < 2) line(lx + 24, ry + 74, lx + lw - 24, ry + 74, rgba(th.ink, 0.07), 2);
      });
      c.restore();
      const hk = at('head');
      if (hk > -0.1) {
        const k = spring(hk + 0.1, 2.3, 0.55);
        c.save(); c.translate(x + w - 90, y + 336); c.scale(k, k);
        [[-30, 4, 30], [0, -12, 36], [32, 4, 28], [0, 18, 30]].forEach(([dx, dy, r]) => circle(dx, dy, r, '#dde2e9'));
        circle(-60, 46, 10, '#dde2e9'); circle(-74, 64, 6, '#dde2e9');
        line(-56, 40, 56, -40, '#d64545', 9);
        c.restore();
      }
    } else if (stg === 3) {
      const ck = at('count'), sp = at('spend'), bx = x + 110, bwm = w - 170;
      SRC.forEach(([icn, v], i) => {
        const ry = y + 40 + i * 86, gk = E.inOut(clamp((ck + 0.1 - i * 0.12) / 0.7)), dim = sp > -0.1 && i > 0 ? 1 - 0.6 * clamp((sp + 0.1) / 0.4) : 1;
        c.save(); c.globalAlpha *= clamp(T0 / 0.25) * dim;
        circle(x + 50, ry + 28, 30, i === 0 && sp > -0.1 ? th.accent : rgba(th.ink, 0.1)); ic(icn, x + 50, ry + 28, 30, i === 0 && sp > -0.1 ? '#ffffff' : th.ink, 0.11);
        fillRR(bx, ry + 10, bwm, 36, 18, rgba(th.ink, 0.06));
        if (gk > 0) fillRR(bx, ry + 10, Math.max(36, bwm * v * gk), 36, 18, i === 0 ? th.accent : mix(th.accent, '#ffffff', 0.45));
        c.restore();
      });
      if (sp > -0.1) { const k = spring(sp + 0.1, 2.3, 0.55); c.save(); c.translate(bx + bwm * 0.82 + 40, y + 68); c.scale(k, k); circle(0, 0, 26, th.ok); ic('check', 0, 0, 24, '#ffffff', 0.2); c.restore(); }
    } else if (stg === 4) {
      const gk = at('guessing'), nk = at('nothing'), ek = at('evenings');
      if (gk > -0.1) {
        const k = spring(gk + 0.1, 2.2, 0.6), fade = nk > -0.1 ? 1 - 0.55 * clamp((nk + 0.1) / 0.4) : 1;
        c.save(); c.translate(x + 150, y + 160); c.scale(k, k); c.globalAlpha *= fade;
        card(-120, -120, 240, 240, 24, '#ffffff', 0.12); circle(0, -30, 46, rgba(th.ink, 0.1)); ic('store', 0, -30, 50, th.ink, 0.1);
        fillRR(-80, 50, 160, 22, 11, rgba(th.ink, 0.07)); fillRR(-80, 50, 22, 22, 11, rgba(th.ink, 0.3));
        c.restore();
        if (nk > -0.1) { const k2 = spring(nk + 0.1, 2.4, 0.5); c.save(); c.translate(x + 250, y + 60); c.scale(k2, k2); circle(0, 0, 32, '#d64545'); ic('x', 0, 0, 26, '#ffffff', 0.18); c.restore(); }
      }
      if (ek > -0.1) {
        const k = spring(ek + 0.1, 2.2, 0.6);
        c.save(); c.translate(x + w - 150, y + 160); c.scale(k, k);
        circle(0, 0, 120, '#1f2a44'); ic('moon', -14, -10, 64, '#f2d27a', 0.1); circle(70, 70, 36, th.ok); ic('check', 70, 70, 34, '#ffffff', 0.2);
        c.restore();
      }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'photo') {
    // look before you drive: a photo with every request, something for size, a price range by message, and a Saturday of real jobs
    const stg = st.stage;
    const hinge = (px, py, pw, ph) => {
      c.save(); rr(px, py, pw, ph, 10); c.clip(); c.fillStyle = '#efe7db'; c.fillRect(px, py, pw, ph);
      fillRR(px + pw * 0.2, py + ph * 0.18, pw * 0.6, ph * 0.7, 6, '#b48a5e');
      c.save(); c.translate(px + pw * 0.2, py + ph * 0.18); c.rotate(0.12); fillRR(0, 0, pw * 0.3, ph * 0.7, 4, '#c79c6c'); circle(pw * 0.25, ph * 0.38, 4, '#6b4a2e'); c.restore();
      fillRR(px + pw * 0.52, py + ph * 0.18, pw * 0.28, ph * 0.7, 4, '#c79c6c'); circle(px + pw * 0.56, py + ph * 0.53, 4, '#6b4a2e');
      c.restore();
    };
    if (stg === 1) {
      const pk = spring(T0 - 0.05, 2.1, 0.6), px = x + w / 2 - 110, py = y + 6;
      c.save(); c.translate(0, (1 - pk) * 40); c.globalAlpha *= clamp(T0 / 0.25);
      fillRR(px, py, 220, 300, 30, '#1d2126'); fillRR(px + 10, py + 12, 200, 276, 22, '#f4f5f7');
      fillRR(px + 22, py + 30, 140, 34, 14, '#ffffff'); fillRR(px + 34, py + 42, 100, 9, 4, rgba(th.ink, 0.35));
      const a1 = at('photo'), a2 = at('two');
      if (a1 > -0.1) { const k = spring(a1 + 0.1, 2.3, 0.55); c.save(); c.translate(px + 120, py + 140); c.scale(k, k); fillRR(-80, -52, 160, 104, 14, '#ffffff'); hinge(-74, -46, 148, 92); c.restore(); }
      if (a2 > -0.1) { const k = spring(a2 + 0.1, 2.3, 0.55); c.save(); c.translate(px + 136, py + 240); c.scale(k, k); fillRR(-60, -38, 120, 76, 12, '#ffffff'); hinge(-55, -33, 110, 66); c.restore(); }
      c.restore();
    } else if (stg === 2) {
      const pk = spring(T0 - 0.05, 2.1, 0.6), px = x + 40, py = y + 10, pw = w - 80, ph = 250;
      c.save(); c.translate(0, (1 - pk) * 30); c.globalAlpha *= clamp(T0 / 0.25);
      card(px, py, pw, ph, 18, '#ffffff', 0.12); c.save(); rr(px + 10, py + 10, pw - 20, ph - 20, 12); c.clip(); c.fillStyle = '#e9e4dc'; c.fillRect(px, py, pw, ph);
      c.strokeStyle = '#6b6158'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(px + pw * 0.44, py + 70); c.lineTo(px + pw * 0.5, py + 110); c.lineTo(px + pw * 0.46, py + 140); c.lineTo(px + pw * 0.53, py + 180); c.stroke();
      circle(px + pw * 0.49, py + 125, 18, '#7d736a');
      const ad = at('door'); if (ad > -0.1) { const k = clamp((ad + 0.1) / 0.4); c.save(); c.globalAlpha *= k; c.strokeStyle = '#8a5a3a'; c.lineWidth = 16; c.strokeRect(px + pw - 120, py + 30, 140, 260); c.restore(); }
      const ah = at('hand'); if (ah > -0.1) { const k = spring(ah + 0.1, 2.3, 0.55); c.save(); c.translate(px + pw * 0.28, py + 150); c.scale(k, k); c.fillStyle = '#d9a37c'; c.beginPath(); c.ellipse(0, 18, 30, 34, 0, 0, TAU); c.fill(); [-21, -7, 7, 21].forEach((dx, i) => fillRR(dx - 7, -40 + (i === 0 || i === 3 ? 10 : 0), 14, 46, 7, '#d9a37c')); fillRR(24, 2, 30, 13, 6, '#d9a37c'); c.restore(); }
      const as = at('shoe'); if (as > -0.1) { const k = spring(as + 0.1, 2.3, 0.55); c.save(); c.translate(px + pw * 0.62, py + 200); c.scale(k, k); c.fillStyle = '#3f4a5a'; c.beginPath(); c.moveTo(-50, 10); c.lineTo(-50, -26); c.lineTo(-14, -26); c.quadraticCurveTo(10, -6, 46, -2); c.quadraticCurveTo(58, 2, 54, 12); c.closePath(); c.fill(); fillRR(-52, 8, 108, 10, 4, '#e8e4dc'); c.restore(); }
      c.restore();
      c.restore();
    } else if (stg === 3) {
      const bk = spring(T0 - 0.05, 2.2, 0.6), bx = x + 60, bw = w - 120;
      c.save(); c.translate(0, (1 - bk) * 30); c.globalAlpha *= clamp(T0 / 0.25);
      fillRR(bx + 40, y + 20, bw - 40, 120, 24, th.accent);
      const rk = E.inOut(clamp((at('range') + 0.1) / 0.8));
      line(bx + 80, y + 82, bx + bw - 40, y + 82, rgba('#ffffff', 0.35), 10);
      const l1 = lerp(bx + 180, bx + 130, rk), l2 = lerp(bx + 200, bx + bw - 90, rk);
      line(l1, y + 82, l2, y + 82, '#ffffff', 10); circle(l1, y + 82, 16, '#ffffff'); circle(l2, y + 82, 16, '#ffffff');
      c.restore();
      const fk = at('fits'); if (fk > -0.1) { const k = spring(fk + 0.1, 2.3, 0.55); c.save(); c.translate(bx + 110, y + 196); c.scale(k, k); fillRR(-110, -36, 220, 72, 22, '#ffffff'); circle(-70, 0, 20, th.ok); ic('check', -70, 0, 20, '#ffffff', 0.2); fillRR(-36, -6, 110, 12, 6, rgba(th.ink, 0.4)); c.restore(); }
      const gk = at('go'); if (gk > -0.1) { const k = spring(gk + 0.1, 2.2, 0.6), vx = lerp(x + w - 200, x + w - 110, E.out(clamp(gk / 1.2))); c.save(); c.translate(vx, y + 290); c.scale(k, k); circle(0, 0, 50, rgba(th.accent, 0.12)); ic('van', 0, 0, 60, th.ink, 0.08); c.restore(); }
    } else if (stg === 4) {
      const ck = spring(T0 - 0.05, 2.1, 0.6), cx2 = x + 60, cw = 250;
      c.save(); c.translate(0, (1 - ck) * 30); c.globalAlpha *= clamp(T0 / 0.25);
      card(cx2, y + 10, cw, 300, 18, '#ffffff', 0.12); fillRR(cx2, y + 10, cw, 50, 18, th.accent); c.fillStyle = th.accent; c.fillRect(cx2, y + 40, cw, 20);
      ic('calendar', cx2 + 34, y + 35, 22, '#ffffff', 0.12); fillRR(cx2 + 60, y + 29, 90, 12, 6, rgba('#ffffff', 0.8));
      [0, 1, 2].forEach((i) => { const jk = spring(at('jobs') + 0.1 - i * 0.18, 2.3, 0.55); if (jk <= 0) return; c.save(); c.translate(cx2 + cw / 2, y + 110 + i * 70); c.scale(jk, jk); fillRR(-105, -28, 210, 56, 14, rgba(th.accent, 0.12)); circle(-74, 0, 18, th.accent); ic('wrench', -74, 0, 18, '#ffffff', 0.12); fillRR(-44, -6, 110, 12, 6, rgba(th.ink, 0.45)); c.restore(); });
      c.restore();
      const ek = at('evening'); if (ek > -0.1) { const k = spring(ek + 0.1, 2.3, 0.55); c.save(); c.translate(x + w - 120, y + 120); c.scale(k, k); circle(0, 0, 70, '#1f2a44'); ic('moon', -12, -8, 34, '#f2d27a', 0.1); circle(30, 34, 22, th.ok); ic('check', 30, 34, 22, '#ffffff', 0.2); c.restore(); }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'referral') {
    // a referral made easy: ask at the good moment, a link to send, a thank you, and parents who send it on the spot
    const stg = st.stage;
    const linkIcon = (lx, ly, s, col) => { c.save(); c.translate(lx, ly); c.scale(s, s); c.rotate(-0.6); c.strokeStyle = col; c.lineWidth = 7; rr(-30, -10, 34, 20, 10); c.stroke(); rr(-4, -10, 34, 20, 10); c.stroke(); c.restore(); };
    if (stg === 1) {
      const pk = spring(T0 - 0.05, 2.1, 0.6), px = x + 70, py = y + 10;
      c.save(); c.translate(0, (1 - pk) * 30); c.rotate(0); c.globalAlpha *= clamp(T0 / 0.25);
      card(px, py, 260, 300, 12, '#ffffff', 0.12); for (let i = 0; i < 7; i++) fillRR(px + 28, py + 70 + i * 30, [180, 150, 190, 120, 170, 160, 100][i], 10, 5, rgba(th.ink, 0.25));
      fillRR(px + 28, py + 28, 120, 14, 7, rgba(th.ink, 0.5));
      c.restore();
      const mk = at('mark'); if (mk > -0.1) { const k = spring(mk + 0.1, 2.3, 0.55); c.save(); c.translate(px + 230, py + 60); c.scale(k, k); c.strokeStyle = '#d64545'; c.lineWidth = 7; c.beginPath(); c.ellipse(0, 0, 54, 40, -0.15, 0, TAU); c.stroke(); c.rotate(Math.PI); ic('arrowdown', 0, 0, 34, '#d64545', 0.12); c.restore(); }
      const ak = at('ask'); if (ak > -0.1) { const k = spring(ak + 0.1, 2.3, 0.55); c.save(); c.translate(x + w - 110, y + 230); c.scale(k, k); fillRR(-80, -40, 160, 80, 24, th.accent); ic('chat', 0, 0, 36, '#ffffff', 0.12); c.restore(); }
    } else if (stg === 2) {
      const pk = spring(T0 - 0.05, 2.1, 0.6), px = x + w / 2 - 120, py = y + 6;
      c.save(); c.translate(0, (1 - pk) * 40); c.globalAlpha *= clamp(T0 / 0.25);
      fillRR(px, py, 240, 310, 30, '#1d2126'); fillRR(px + 10, py + 12, 220, 286, 22, '#f4f5f7');
      fillRR(px + 22, py + 30, 196, 66, 16, '#ffffff'); circle(px + 54, py + 63, 22, rgba(th.accent, 0.15)); linkIcon(px + 54, py + 63, 0.8, th.accent); fillRR(px + 86, py + 52, 110, 10, 5, rgba(th.ink, 0.5)); fillRR(px + 86, py + 70, 80, 8, 4, rgba(th.ink, 0.25));
      [['teach', 'pencil'], ['where', 'pin'], ['book', 'calendar']].forEach(([key, icn], i) => {
        const k = spring(at(key) + 0.1, 2.3, 0.55); if (k <= 0) return;
        c.save(); c.translate(px + 120, py + 136 + i * 56); c.scale(k, k); fillRR(-98, -22, 196, 44, 14, '#ffffff'); circle(-72, 0, 15, th.accent); ic(icn, -72, 0, 15, '#ffffff', 0.13); fillRR(-46, -5, [100, 80, 110][i], 10, 5, rgba(th.ink, 0.45)); c.restore();
      });
      c.restore();
    } else if (stg === 3) {
      const sk = at('signs'); if (sk > -0.1) { const k = spring(sk + 0.1, 2.2, 0.6); c.save(); c.translate(x + 130, y + 110); c.scale(k, k); circle(0, 0, 80, rgba(th.accent, 0.14)); ic('person', 0, 8, 96, th.ink, 0.08); circle(56, -52, 22, th.ok); ic('check', 56, -52, 22, '#ffffff', 0.2); c.restore(); }
      const nk = at('note'); if (nk > -0.1) { const k = spring(nk + 0.1, 2.3, 0.55); c.save(); c.translate(x + w - 140, y + 90); c.rotate(-0.05); c.scale(k, k); card(-90, -64, 180, 128, 14, '#fffaf0', 0.14); ic('mail', 0, -10, 40, th.accent, 0.1); fillRR(-50, 30, 100, 10, 5, rgba(th.ink, 0.35)); c.restore(); }
      const fk = at('free'); if (fk > -0.1) { const k = spring(fk + 0.1, 2.3, 0.55); c.save(); c.translate(x + w / 2 + 40, y + 250); c.scale(k, k); fillRR(-120, -36, 240, 72, 22, '#ffffff'); circle(-84, 0, 20, th.accent); ic('calendar', -84, 0, 20, '#ffffff', 0.12); fillRR(-52, -6, 110, 12, 6, rgba(th.ink, 0.45)); circle(92, 0, 14, th.ok); ic('check', 92, 0, 14, '#ffffff', 0.22); c.restore(); }
    } else if (stg === 4) {
      const pk = spring(T0 - 0.05, 2.1, 0.6);
      c.save(); c.globalAlpha *= clamp(T0 / 0.25);
      [[x + 110, 0], [x + w - 110, 1]].forEach(([px, i]) => { c.save(); c.translate(px, y + 170); c.scale(pk, pk); circle(0, 0, 76, rgba(th.accent, 0.1 + i * 0.06)); ic('person', 0, 8, 92, th.ink, 0.08); c.restore(); });
      c.restore();
      const nk = at('nobody'); if (nk > -0.1) { const k = clamp((nk + 0.1) / 0.3), dk = clamp((at('send') + 0.1) / 0.3); c.save(); c.globalAlpha *= k * (1 - dk) * 0.8; c.translate(x + 170, y + 60); fillRR(-60, -30, 120, 60, 30, '#e9e9ec'); T('?', -8, 12, { size: 34, weight: 800, color: '#9aa0a6' }); c.restore(); }
      const sd = at('send');
      if (sd > -0.1) {
        const m = E.inOut(clamp(sd / 0.9)), lx = lerp(x + 170, x + w - 170, m), ly = y + 120 - Math.sin(Math.PI * m) * 90;
        c.save(); c.translate(lx, ly); fillRR(-60, -26, 120, 52, 16, '#ffffff'); linkIcon(-26, 0, 0.6, th.accent); fillRR(-2, -5, 48, 10, 5, rgba(th.ink, 0.45)); c.restore();
        if (m >= 1) { const k = spring(sd - 0.9, 2.4, 0.5); c.save(); c.translate(x + w - 70, y + 110); c.scale(k, k); circle(0, 0, 20, th.ok); ic('check', 0, 0, 20, '#ffffff', 0.2); c.restore(); }
      }
    }
    if (st.pill != null && t > st.pill - 0.1) pillWords(words(st.pillWords), t, x + w / 2, y + h - 48, th, spring(t - st.pill + 0.1, 2.2, 0.55), st.pillSize || 42);
  } else if (name === 'verify') {
    const mx = x + w / 2, my = y + 180;
    const k = E.inOut(clamp((at('verify') > 0 ? at('verify') : T0 - 0.5) / 0.8));
    circle(mx, my, 170, rgba(th.ok, 0.12));
    c.strokeStyle = th.ok; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.arc(mx, my, 150, -Math.PI / 2, -Math.PI / 2 + TAU * k); c.stroke();
    if (k > 0.6) { const ck = spring((k - 0.6) * 3, 2.2, 0.5); c.save(); c.translate(mx, my); c.scale(ck, ck); ic('check', 0, 0, 170, th.ok, 0.12); c.restore(); }
    if (at('same') > 0) {
      const ws = words(st.sameWords), lines = layout(ws, 44, 700, 'InterUI', 600), bw = lines[0].w + 70;
      const sk = spring(at('same'), 2.2, 0.55);
      c.save(); c.translate(mx, my + 250); c.scale(sk, sk); card(-bw / 2, -46, bw, 92, 46, th.ink, 0.2);
      kinetic(ws, t, { lines, x: 0, y: 16, size: 44, weight: 700, fam: 'InterUI', color: '#fffdf8', align: 'center', style: 'none' });
      c.restore();
    }
  }
}
function bars(x, y, ws, th, h = 18, gap = 26) { ws.forEach((w, i) => fillRR(x, y + i * (h + gap), w, h, h / 2, rgba(th.ink, 0.12))); }
K.profile = (s, T0, t, th) => {
  const x = X0, y = 470, w = 710, h = 840;
  const ek = spring(T0, 1.6, 0.7);
  c.save(); c.translate(0, (1 - ek) * 600);
  card(x, y, w, h, 40, th.paper, 0.16);
  // header: the store icon and the words
  circle(x + 70, y + 76, 40, rgba(th.accent, 0.14)); ic('store', x + 70, y + 76, 44, th.accent, 0.1);
  T(s.head, x + 130, y + 90, { size: 38, weight: 700, color: th.ink });
  // progress: one segment per step
  const steps = s.steps || [];
  let cur = -1; steps.forEach((st, i) => { if (t >= st.at - 0.15) cur = i; });
  const segW = (w - 80 - (steps.length - 1) * 10) / steps.length;
  steps.forEach((st, i) => {
    const f = i < cur ? 1 : i === cur ? E.out(clamp((t - st.at) / 0.5)) : 0;
    fillRR(x + 40 + i * (segW + 10), y + 150, segW, 12, 6, rgba(th.ink, 0.1));
    if (f > 0) fillRR(x + 40 + i * (segW + 10), y + 150, segW * f, 12, 6, th.accent);
  });
  // body: the step title and its panel; panels slide like pages
  const px = x + 40, py = y + 210, pw = w - 80, ph = h - 250;
  if (cur < 0) {
    // before the first step: the empty profile, waiting
    kinetic(words(s.intro), t, { x: CX, y: py + (s.introY || 250), size: s.introSize || 96, fam: th.display, weight: 800, color: th.ink, align: 'center', key: s.key, keyColor: th.accent, maxW: pw, cap: true });
    if (s.introBars !== false) bars(px, py + 420, [pw - 100, pw - 220, pw - 300], th);
  } else {
    for (let i = Math.max(0, cur - 1); i <= cur; i++) {
      const st = steps[i];
      const sk = i === cur ? E.inOutQuint(clamp((t - st.at + 0.15) / 0.5)) : 1;
      const nxt = steps[i + 1];
      const outK = nxt && t >= nxt.at - 0.15 ? E.inOutQuint(clamp((t - nxt.at + 0.15) / 0.5)) : 0;
      if (i < cur && outK >= 1) continue;
      c.save(); rr(x, py - 10, w, ph + 20, 0); c.clip();
      c.translate(i === cur ? (1 - sk) * 700 : -outK * 700, 0);
      T(st.title, px, py + 64, { size: 66, weight: 800, fam: th.display, color: th.ink });
      panel(st.panel, t - st.at, t, st, th, px, py + 110, pw, ph - 120);
      c.restore();
    }
  }
  c.restore();
  if (s.free != null && t > s.free - 0.05) {
    const k = spring(t - s.free + 0.05, 2.4, 0.45);
    c.save(); c.translate(x + w - 110, y - 10); c.rotate(-0.16); c.scale(lerp(1.8, 1, k), lerp(1.8, 1, k)); c.globalAlpha *= clamp((t - s.free) / 0.1);
    c.strokeStyle = th.accent; c.lineWidth = 7; rr(-110, -48, 220, 96, 18); c.stroke();
    T(s.freeWord, 0, 22, { size: 62, weight: 800, fam: th.display, color: th.accent, align: 'center' });
    c.restore();
  }
};

// ------------------------------------------------------------------ Fix this website
// the site of the example landscaper inside a flat phone outline; the state changes per scene
const SITE = { w: 430, h: 860 };
function lawn(x, y, w, h, t) {
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#9fd3f5'); g.addColorStop(0.45, '#d7eefa'); g.addColorStop(0.46, '#4f9a3c'); g.addColorStop(1, '#2f7a2a');
  c.fillStyle = g; c.fillRect(x, y, w, h);
  for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? rgba('#ffffff', 0.08) : rgba('#000000', 0.06); poly([x + i * w / 8 - 40, y + h, x + (i + 1) * w / 8 - 40, y + h, x + w / 2 + (i - 3.5) * 14 + 7, y + h * 0.46, x + w / 2 + (i - 3.5) * 14 - 7, y + h * 0.46]); }
  // hedge and a tree
  fillRR(x, y + h * 0.36, w, h * 0.12, 30, '#2d6b2a');
  circle(x + w * 0.8, y + h * 0.26, h * 0.16, '#3b8a34'); c.fillStyle = '#6b4a2a'; c.fillRect(x + w * 0.8 - 8, y + h * 0.3, 16, h * 0.16);
  circle(x + w * 0.2, y + h * 0.12, 26, '#fff6c8');
}
// fk(name): 1 when that part is already fixed, its animation while it is being fixed, 0 before
function fixK(st, name) { return (st.fixed || []).includes(name) ? 1 : st.fix === name ? (st.fixK || 0) : 0; }
function both(k, old, neu) {
  if (k < 1) { c.save(); c.globalAlpha *= 1 - k; old(); c.restore(); }
  if (k > 0) { c.save(); c.globalAlpha *= k; c.translate(0, (1 - k) * 24); neu(k); c.restore(); }
}
function navBars(W, col) { for (let i = 0; i < 4; i++) fillRR(80 + i * 46, 38, 34, 8, 4, col); fillRR(W - 60, 30, 34, 6, 3, col); fillRR(W - 60, 42, 34, 6, 3, col); fillRR(W - 60, 54, 34, 6, 3, col); }
function loaf(x, y, w, h, col) {
  c.save(); c.translate(x, y);
  c.beginPath(); c.ellipse(0, 0, w, h, 0, 0, TAU); c.fillStyle = col; c.fill();
  c.beginPath(); c.ellipse(-w * 0.15, -h * 0.35, w * 0.6, h * 0.35, -0.1, 0, TAU); c.fillStyle = rgba('#ffffff', 0.12); c.fill();
  c.strokeStyle = shade(col, -0.35); c.lineWidth = 5; c.lineCap = 'round';
  for (let i = -1; i <= 1; i++) { c.beginPath(); c.moveTo(i * w * 0.4 - w * 0.12, -h * 0.5); c.lineTo(i * w * 0.4 + w * 0.12, h * 0.1); c.stroke(); }
  c.restore();
}
function croissant(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = -2; i <= 2; i++) { c.beginPath(); c.ellipse(i * 22, Math.abs(i) * 8, 26 - Math.abs(i) * 4, 30 - Math.abs(i) * 5, i * 0.35, 0, TAU); c.fillStyle = i % 2 ? '#c9822f' : '#dd9a45'; c.fill(); }
  c.restore();
}
function siteBakery(st, t, th) {
  const W = SITE.w, brown = '#7a4a22', ink = '#3a2414';
  c.fillStyle = '#fffaf3'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, brown); navBars(W, '#bba48c');
  // hours banner
  both(fixK(st, 'hours'), () => {
    c.fillStyle = '#f6d27a'; c.fillRect(0, 86, W, 64); ic('sun', 44, 118, 34, '#7a5200', 0.1);
    T('Summer hours', 80, 128, { size: 28, weight: 700, color: '#5a3d00' });
  }, () => {
    c.fillStyle = '#e2f4e6'; c.fillRect(0, 86, W, 64); ic('clock', 44, 118, 34, '#1d6b34', 0.1);
    fillRR(80, 106, 150, 14, 7, '#1d6b34'); fillRR(80, 128, 220, 10, 5, rgba('#1d6b34', 0.45));
    circle(W - 44, 118, 20, th.ok); ic('check', W - 44, 118, 22, '#0b2a14', 0.16);
  });
  // hero: the counter, loaves and croissants
  const hy = 150, hh = 300;
  const g = c.createLinearGradient(0, hy, 0, hy + hh); g.addColorStop(0, '#f1d9b5'); g.addColorStop(1, '#d9ab75');
  c.fillStyle = g; c.fillRect(0, hy, W, hh);
  c.fillStyle = '#8a5a2b'; c.fillRect(0, hy + hh - 70, W, 70); c.fillStyle = rgba('#000000', 0.12); c.fillRect(0, hy + hh - 70, W, 8);
  loaf(110, hy + hh - 110, 80, 42, '#b8732e'); loaf(250, hy + hh - 120, 90, 50, '#a8652a'); loaf(360, hy + hh - 104, 60, 36, '#c4843a');
  croissant(140, hy + hh - 40, 0.9); croissant(300, hy + hh - 36, 0.8);
  T('Menu', 30, 494, { size: 34, weight: 800, color: ink });
  // menu: a scanned page, or real lines with a photo each
  both(fixK(st, 'menu'), () => {
    c.save(); c.translate(W / 2, 680); c.rotate(-0.05);
    c.save(); c.globalAlpha *= 0.25; fillRR(-160, -140, 340, 300, 4, '#000000'); c.restore();
    fillRR(-170, -150, 340, 300, 4, '#e6e1d6');
    for (let i = 0; i < 22; i++) fillRR(-145 + (i % 2) * 160, -125 + Math.floor(i / 2) * 24, 120 - (i * 17) % 50, 6, 3, rgba('#6f685c', 0.45));
    circle(110, 100, 26, rgba('#6f685c', 0.18));
    c.restore();
  }, (k) => {
    const cols = ['#c4843a', '#e8c26a', '#b05a3a', '#f1e2c0'];
    for (let i = 0; i < 4; i++) {
      const rk = E.out(clamp(k * 4 - i)), ry = 520 + i * 82;
      c.save(); c.globalAlpha *= rk; c.translate((1 - rk) * 40, 0);
      circle(64, ry + 34, 32, cols[i]); circle(56, ry + 26, 10, rgba('#ffffff', 0.3));
      fillRR(112, ry + 16, 170 - i * 12, 16, 8, rgba(ink, 0.85)); fillRR(112, ry + 44, 210 - i * 20, 11, 6, '#d2c2ad');
      fillRR(W - 90, ry + 18, 58, 18, 9, brown);
      c.restore();
    }
  });
  // ordering: call during the rush, or order ahead
  both(fixK(st, 'order'), () => {
    fillRR(30, 880, W - 60, 250, 24, '#f3ede4');
    ic('phone', 84, 950, 54, brown, 0.09);
    for (let i = 0; i < 3; i++) { const a = (t * 1.6 + i / 3) % 1; c.strokeStyle = rgba(brown, 0.5 * (1 - a)); c.lineWidth = 4; c.beginPath(); c.arc(84, 950, 40 + a * 40, -0.9, 0.2); c.stroke(); }
    T('Call to order', 140, 962, { size: 34, weight: 800, color: ink });
    fillRR(60, 1030, 250, 14, 7, '#cdbda7'); fillRR(60, 1060, 190, 14, 7, '#cdbda7');
  }, (k) => {
    [0, 1, 2].forEach((i) => { const x = 95 + i * 120; circle(x, 950, 52, i === 1 ? rgba(th.ok, 0.25) : '#f3ede4'); if (i === 1) { c.strokeStyle = th.ok; c.lineWidth = 5; c.beginPath(); c.arc(x, 950, 52, 0, TAU); c.stroke(); } miniCake(x, 960, 0.16, i); });
    for (let i = 0; i < 7; i++) { const sel = i === 4; fillRR(30 + i * 54, 1030, 46, 46, 12, sel ? th.ok : '#f3ede4'); fillRR(42 + i * 54, 1050, 22, 6, 3, sel ? '#0b2a14' : '#bba48c'); }
    fillRR(30, 1096, W - 60, 64, 32, th.ok);
    T('Order ahead', W / 2, 1138, { size: 30, weight: 700, color: '#0b2a14', align: 'center' });
  });
}
function headBack(x, y, s, hair, style) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-46, 60, 92, 60, 30, '#e9ddd3');
  if (style === 'curls') { for (let i = 0; i < 14; i++) circle(Math.cos(i * 0.9) * (30 + (i % 3) * 8), -6 + Math.sin(i * 0.9) * (34 + (i % 2) * 8), 22, i % 2 ? hair : shade(hair, 0.12)); }
  else if (style === 'braid') { circle(0, -10, 44, hair); for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(0, 36 + i * 22, 16 - i, 14, 0, 0, TAU); c.fillStyle = i % 2 ? hair : shade(hair, -0.12); c.fill(); } }
  else { fillRR(-50, -50, 100, 110, 40, hair); fillRR(-50, 40, 100, 24, 8, shade(hair, -0.1)); }
  c.restore();
}
function siteSalon(st, t, th) {
  const W = SITE.w, rose = '#b0476b', ink = '#24161c';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, rose); navBars(W, '#c3b4bb');
  // hero: stock photo, or real clients' hair
  both(fixK(st, 'photos'), () => {
    const g = c.createLinearGradient(0, 86, 0, 436); g.addColorStop(0, '#d6dfe3'); g.addColorStop(1, '#9fb1b9'); c.fillStyle = g; c.fillRect(0, 86, W, 350);
    fillRR(W / 2 - 92, 160, 184, 230, 80, '#6b5244'); fillRR(W / 2 - 24, 290, 48, 80, 12, '#e4cbb9');
    c.beginPath(); c.ellipse(W / 2, 470, 160, 100, 0, 0, TAU); c.fillStyle = '#eef1f2'; c.fill();
    circle(W / 2, 250, 62, '#eed8c8'); c.beginPath(); c.ellipse(W / 2, 200, 70, 34, 0, Math.PI, TAU); c.fillStyle = '#6b5244'; c.fill();
    c.save(); c.beginPath(); c.rect(0, 86, W, 350); c.clip(); c.strokeStyle = rgba('#ffffff', 0.35); c.lineWidth = 2;
    for (let i = -10; i < 20; i++) { c.beginPath(); c.moveTo(i * 40, 86); c.lineTo(i * 40 + 350, 436); c.stroke(); } c.restore();
  }, () => {
    const bg = ['#f4e2d8', '#e8d8c6', '#efdbe6'], hair = ['#2b1d16', '#6b3e26', '#c79a5b'], sty = ['bob', 'curls', 'braid'];
    for (let i = 0; i < 3; i++) { const x = i * W / 3; c.fillStyle = bg[i]; c.fillRect(x, 86, W / 3 - 3, 350); c.save(); c.beginPath(); c.rect(x, 86, W / 3 - 3, 350); c.clip(); headBack(x + W / 6, 280, 1.1, hair[i], sty[i]); c.restore(); }
  });
  // where: nothing, or the address and a map
  both(fixK(st, 'address'), () => {
    fillRR(30, 470, 260, 16, 8, '#d5cdd1'); fillRR(30, 500, 200, 16, 8, '#d5cdd1');
    c.setLineDash([12, 10]); c.strokeStyle = '#d5cdd1'; c.lineWidth = 3; rr(30, 540, W - 60, 150, 16); c.stroke(); c.setLineDash([]);
  }, () => {
    ic('pin', 50, 488, 40, rose, 0.1); fillRR(84, 474, 220, 16, 8, rgba(ink, 0.8)); fillRR(84, 500, 160, 12, 6, '#c3b4bb');
    fillRR(30, 540, W - 60, 150, 16, '#e7efe4');
    c.strokeStyle = '#ffffff'; c.lineWidth = 16; c.beginPath(); c.moveTo(30, 640); c.lineTo(W - 30, 600); c.stroke(); c.beginPath(); c.moveTo(170, 540); c.lineTo(210, 690); c.stroke();
    fillRR(270, 560, 90, 50, 8, '#cfe0f2');
    circle(196, 612, 18, rose); circle(196, 612, 7, '#ffffff');
    circle(W - 70, 655, 22, '#2b4c7e'); ic('car', W - 70, 655, 26, '#ffffff', 0.12);
  });
  // booking: send a message and wait, or book online
  both(fixK(st, 'booking'), () => {
    fillRR(30, 730, W - 60, 64, 32, '#2b2f36');
    T('Send a message', W / 2, 772, { size: 28, weight: 700, color: '#ffffff', align: 'center' });
    fillRR(30, 820, 170, 64, 32, '#eef0f3');
    for (let i = 0; i < 3; i++) circle(78 + i * 36, 852, 9, rgba('#6b7280', 0.35 + 0.5 * (Math.floor(t * 3) % 3 === i)));
    ic('clock', 300, 852, 56, '#9aa3ad', 0.09);
  }, () => {
    for (let i = 0; i < 7; i++) { const sel = i === 2; fillRR(30 + i * 54, 730, 46, 56, 12, sel ? rose : '#f5eef1'); fillRR(42 + i * 54, 754, 22, 6, 3, sel ? '#ffffff' : '#c3b4bb'); }
    const sw = (W - 60 - 32) / 3;
    for (let i = 0; i < 6; i++) { const x = 30 + (i % 3) * (sw + 16), y = 806 + Math.floor(i / 3) * 64, sel = i === 4; fillRR(x, y, sw, 50, 14, sel ? th.ok : '#f5eef1'); fillRR(x + sw / 2 - 30, y + 20, 60, 10, 5, sel ? '#0b2a14' : '#c3b4bb'); }
    fillRR(30, 950, W - 60, 64, 32, th.ok);
    T('Book online', W / 2, 992, { size: 30, weight: 700, color: '#0b2a14', align: 'center' });
  });
}
function siteBike(st, t, th) {
  const W = SITE.w, ink = '#101418';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, '#1f6feb');
  const part = (name, y, h, draw) => {
    const k = (st.parts || {})[name] ?? 0;
    if (k <= 0) { c.setLineDash([12, 10]); c.strokeStyle = '#d7dce3'; c.lineWidth = 3; rr(24, y, W - 48, h, 16); c.stroke(); c.setLineDash([]); return; }
    c.save(); c.globalAlpha *= E.out(clamp(k)); c.translate(0, (1 - E.out(clamp(k))) * 30); draw(); c.restore();
  };
  part('head', 100, 150, () => { T('Bike repair,', 30, 160, { size: 50, weight: 800, color: ink }); T('west end.', 30, 222, { size: 50, weight: 800, color: '#1f6feb' }); });
  part('photo', 270, 310, () => {
    fillRR(24, 270, W - 48, 310, 18, '#e6edf4');
    for (let i = 0; i < 6; i++) fillRR(24, 286 + i * 26, W - 48, 10, 0, rgba('#9fb2c6', 0.35));
    bike(W / 2, 430, 0.5, t);
  });
  part('contact', 600, 80, () => {
    fillRR(24, 608, 180, 64, 32, ink); ic('phone', 64, 640, 26, '#ffffff', 0.11); T('Call', 130, 651, { size: 28, weight: 700, color: '#ffffff', align: 'center' });
    fillRR(220, 608, W - 244, 64, 32, th.ok); T('Book', 220 + (W - 244) / 2, 651, { size: 28, weight: 700, color: '#0b2a14', align: 'center' });
  });
  part('faq', 700, 150, () => {
    ['How long?', 'Do you pick up?'].forEach((q, i) => { fillRR(24, 706 + i * 74, W - 48, 62, 14, '#f2f4f7'); T(q, 44, 746 + i * 74, { size: 26, weight: 600, color: ink }); ic('back', W - 56, 737 + i * 74, 22, '#8b95a3', 0.12); });
  });
}
function sitePlumber(st, t, th) {
  const W = SITE.w, blue = '#1b5fa8', ink = '#0f1c2c';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, blue); navBars(W, '#a9b6c6');
  const g = c.createLinearGradient(0, 86, 0, 300); g.addColorStop(0, '#dbe9f7'); g.addColorStop(1, '#b9d2ec'); c.fillStyle = g; c.fillRect(0, 86, W, 214);
  ic('wrench', W - 96, 190, 120, rgba(blue, 0.55), 0.08); fillRR(30, 150, 210, 26, 10, rgba(ink, 0.85)); fillRR(30, 192, 150, 26, 10, rgba(ink, 0.85)); fillRR(30, 240, 120, 14, 7, rgba(ink, 0.35));
  // where: "serving the area", or the towns by name
  both(fixK(st, 'area'), () => {
    fillRR(30, 330, W - 60, 120, 18, '#f1f4f8'); T('Serving the area', W / 2, 402, { size: 34, weight: 700, color: rgba(ink, 0.75), align: 'center' });
  }, (k) => {
    for (let i = 0; i < 3; i++) { const y = 330 + i * 44; fillRR(30, y, W - 60, 36, 12, '#eef5ee'); ic('pin', 54, y + 18, 24, '#2f8f4e', 0.13); fillRR(78, y + 11, [150, 190, 120][i], 14, 7, rgba(ink, 0.75)); if (k > 0.5 + i * 0.12) ic('check', W - 58, y + 18, 20, '#2f8f4e', 0.16); }
  });
  // urgent: two business days, or what to do right now
  both(fixK(st, 'urgent'), () => {
    fillRR(30, 510, W - 60, 160, 18, '#f1f4f8'); ic('clock', 80, 590, 56, '#8b98a8', 0.09);
    T('We reply within', 130, 578, { size: 27, weight: 600, color: rgba(ink, 0.7) }); T('two business days', 130, 616, { size: 27, weight: 700, color: rgba(ink, 0.85) });
  }, () => {
    fillRR(30, 510, W - 60, 160, 18, '#fdecec'); T('Emergency', 52, 558, { size: 30, weight: 800, color: '#c62828' });
    fillRR(46, 580, W - 92, 70, 35, '#c62828'); ic('phone', 88, 615, 30, '#ffffff', 0.11); T('Call', 136, 626, { size: 30, weight: 800, color: '#ffffff' });
    T('day or night', W - 66, 624, { size: 22, weight: 600, color: rgba('#ffffff', 0.9), align: 'right' });
  });
  // the form: sent into silence, or a clear "we got it"
  both(fixK(st, 'form'), () => {
    for (let i = 0; i < 2; i++) { fillRR(30, 730 + i * 66, W - 60, 52, 12, '#f1f4f8'); fillRR(46, 750 + i * 66, [150, 210][i], 12, 6, '#a9b6c6'); }
    const sent = st.sent != null ? clamp(st.sent) : 0;
    fillRR(30, 870, W - 60, 64, 32, sent > 0 ? '#9fb0c4' : blue); T('Send', W / 2, 912, { size: 30, weight: 700, color: '#ffffff', align: 'center' });
    if (sent > 0.3) for (let i = 0; i < 3; i++) circle(W / 2 - 30 + i * 30, 972, 7, rgba('#8b98a8', 0.3 + 0.5 * (Math.floor(t * 3) % 3 === i)));
  }, (k) => {
    fillRR(30, 730, W - 60, 230, 22, '#e9f6ec'); circle(W / 2, 800, 40, '#2f8f4e'); ic('check', W / 2, 800, 40, '#ffffff', 0.14);
    T('We got it', W / 2, 884, { size: 34, weight: 800, color: '#14532d', align: 'center' });
    ic('clock', 110, 925, 28, '#2f8f4e', 0.12); fillRR(134, 918, 190, 14, 7, rgba('#14532d', 0.55));
  });
  // footer
  c.fillStyle = ink; c.fillRect(0, 1030, W, 900); circle(48, 1084, 18, '#ffffff'); for (let i = 0; i < 3; i++) fillRR(30, 1130 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function photoTile(x, y, w, h, i, r = 6) {
  const pal = [['#f3c9a8', '#d9825b'], ['#bcd4e6', '#5c86a8'], ['#e8d5b0', '#b58a4a'], ['#d7c4dd', '#8a6aa0'], ['#c8dbc2', '#6a9463'], ['#f0c3c8', '#c06a78']][i % 6];
  c.save(); c.beginPath(); rr(x, y, w, h, r); c.clip();
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, pal[0]); g.addColorStop(1, pal[1]); c.fillStyle = g; c.fillRect(x, y, w, h);
  if (i % 2) { circle(x + w * 0.5, y + h * 0.42, Math.min(w, h) * 0.2, rgba('#ffffff', 0.85)); c.beginPath(); c.ellipse(x + w * 0.5, y + h * 1.02, w * 0.3, h * 0.38, 0, 0, TAU); c.fillStyle = rgba('#ffffff', 0.85); c.fill(); }
  else { circle(x + w * 0.72, y + h * 0.3, Math.min(w, h) * 0.13, rgba('#ffffff', 0.9)); c.fillStyle = rgba('#ffffff', 0.55); c.beginPath(); c.moveTo(x, y + h); c.lineTo(x + w * 0.35, y + h * 0.5); c.lineTo(x + w * 0.6, y + h * 0.78); c.lineTo(x + w * 0.8, y + h * 0.6); c.lineTo(x + w, y + h * 0.85); c.lineTo(x + w, y + h); c.fill(); }
  c.restore();
}
function sitePhoto(st, t, th) {
  const W = SITE.w, ink = '#17171b', gold = '#b8893a';
  c.fillStyle = '#fbfaf8'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, ink); navBars(W, '#b9b4ac');
  // the work: forty thumbnails, or six large photos
  both(fixK(st, 'grid'), () => {
    for (let i = 0; i < 40; i++) photoTile(22 + (i % 8) * 49, 104 + Math.floor(i / 8) * 49, 43, 43, i * 5 + Math.floor(i / 8), 4);
    fillRR(22, 360, 160, 12, 6, '#cfcac2'); fillRR(22, 384, 110, 12, 6, '#cfcac2');
  }, () => {
    for (let i = 0; i < 6; i++) photoTile(22 + (i % 2) * 197, 104 + Math.floor(i / 2) * 124, 189, 116, i, 10);
  });
  // prices: "contact for rates", or packages with starting prices
  both(fixK(st, 'prices'), () => {
    fillRR(30, 520, W - 60, 150, 18, '#f0eee9'); fillRR(70, 562, W - 140, 66, 33, '#ffffff');
    T('Contact for rates', W / 2, 606, { size: 28, weight: 700, color: rgba(ink, 0.7), align: 'center' });
  }, (k) => {
    T('Packages', 30, 542, { size: 30, weight: 800, color: ink });
    for (let i = 0; i < 3; i++) { const x = 30 + i * 126, kk = clamp(k * 1.6 - i * 0.2); c.save(); c.translate(0, (1 - kk) * 20); c.globalAlpha *= kk; fillRR(x, 562, 116, 120, 14, i === 1 ? ink : '#f0eee9'); fillRR(x + 14, 580, 70, 12, 6, i === 1 ? rgba('#ffffff', 0.9) : rgba(ink, 0.7)); fillRR(x + 14, 604, 50, 10, 5, i === 1 ? rgba('#ffffff', 0.5) : rgba(ink, 0.3)); fillRR(x + 14, 640, [52, 64, 76][i], 24, 8, gold); c.restore(); }
  });
  // news: a post from three years ago, or recent work with no dates
  both(fixK(st, 'dates'), () => {
    fillRR(30, 740, W - 60, 190, 18, '#f0eee9'); c.save(); c.globalAlpha *= 0.55; photoTile(46, 756, 120, 158, 3, 10); c.restore();
    fillRR(184, 770, 170, 14, 7, rgba(ink, 0.55)); fillRR(184, 796, 120, 14, 7, rgba(ink, 0.3));
    ic('calendar', 198, 868, 28, '#a6534a', 0.12); T('three years ago', 220, 877, { size: 24, weight: 700, color: '#a6534a' });
  }, () => {
    T('Recent work', 30, 772, { size: 30, weight: 800, color: ink });
    for (let i = 0; i < 3; i++) photoTile(30 + i * 126, 794, 116, 140, i + 1, 10);
  });
  // footer
  c.fillStyle = ink; c.fillRect(0, 1000, W, 900); circle(48, 1054, 18, '#ffffff'); for (let i = 0; i < 3; i++) fillRR(30, 1100 + i * 30, [200, 250, 150][i], 12, 6, rgba('#ffffff', 0.35));
}
// the electrician: services written as codes, nothing that shows the work is safe, and an email at the very bottom
function siteElectric(st, t, th) {
  const W = SITE.w, amber = '#f2b01e', ink = '#1c1f26', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, amber);
  both(fixK(st, 'call'), () => navBars(W, '#b3b8c2'), (k) => {
    const sc = lerp(0.6, 1, E.outBack(clamp(k)));
    c.save(); c.translate(W / 2 + 24, 43); c.scale(sc, sc); fillRR(-150, -30, 300, 60, 30, th.ok); ic('phone', -84, 0, 26, '#0b2a14', 0.11); T('Call now', 20, 11, { size: 28, weight: 700, color: '#0b2a14', align: 'center' }); c.restore();
  });
  c.fillStyle = ink; c.fillRect(0, 86, W, 214); ic('bolt', W - 92, 192, 140, amber);
  fillRR(30, 150, 200, 26, 10, '#ffffff'); fillRR(30, 192, 140, 26, 10, '#ffffff'); fillRR(30, 240, 120, 14, 7, rgba('#ffffff', 0.45));
  T('Services', 30, 342, { size: 30, weight: 800, color: ink });
  // the services: rows of codes and part names, or one line the way a customer says it
  both(fixK(st, 'plain'), () => {
    for (let i = 0; i < 5; i++) {
      const y = 370 + i * 21;
      c.strokeStyle = '#8b93a1'; c.lineWidth = 1.5; rr(30, y, 78, 16, 3); c.stroke();
      for (let j = 0; j < 6; j++) fillRR(35 + j * 12 + (j > 1 ? 4 : 0), y + 4, [8, 8, 6, 8, 8, 6][(i + j) % 6], 8, 1, '#8b93a1');
      fillRR(118, y + 4, [150, 110, 170, 130, 90][i], 8, 4, '#b9bfc9'); fillRR(118 + [158, 118, 178, 138, 98][i], y + 4, [90, 120, 60, 110, 140][i], 8, 4, '#d3d8df');
    }
  }, (k) => {
    fillRR(30, 368, W - 60, 64, 16, '#fff3d2'); ic('bolt', 60, 400, 34, '#c98a00');
    T('My breaker keeps tripping', 86, 409, { size: 24, weight: 700, color: ink });
    for (let i = 0; i < 1; i++) { const kk = clamp(k * 2 - 0.6); c.save(); c.globalAlpha *= kk; fillRR(30, 438, W - 60, 34, 12, '#f3f4f6'); circle(52, 455, 8, amber); fillRR(72, 449, 190, 12, 6, rgba(ink, 0.6)); c.restore(); }
  });
  // proof: nothing where a licence and reviews should be, or the licence number and three reviews
  both(fixK(st, 'trust'), () => {
    fillRR(30, 510, W - 60, 160, 18, '#f3f4f6');
    for (let i = 0; i < 5; i++) fillRR(50, 534 + i * 26, [310, 280, 330, 250, 180][i], 10, 5, '#c9ced6');
  }, (k) => {
    fillRR(30, 510, W - 60, 66, 16, '#eaf7ee'); ic('shield', 64, 543, 38, green, 0.1);
    T('Licence', 96, 553, { size: 27, weight: 800, color: '#14532d' });
    for (let j = 0; j < 7; j++) fillRR(214 + j * 23, 531, 17, 25, 5, rgba('#14532d', 0.7));
    for (let i = 0; i < 3; i++) {
      const kk = clamp(k * 2.2 - 0.5 - i * 0.25), x = 30 + i * 126; c.save(); c.globalAlpha *= kk; c.translate(0, (1 - kk) * 16);
      fillRR(x, 588, 118, 84, 14, '#f3f4f6'); for (let j = 0; j < 5; j++) ic('star', x + 18 + j * 20, 610, 17, '#f5a623', 0.07);
      fillRR(x + 12, 630, 90, 9, 5, rgba(ink, 0.45)); fillRR(x + 12, 648, 62, 9, 5, rgba(ink, 0.25)); c.restore();
    }
  });
  // about, then the footer: the email address is the last thing on the page
  fillRR(30, 730, W - 60, 120, 16, '#f3f4f6'); ic('house', 96, 790, 64, '#9aa3b1', 0.08); fillRR(160, 766, 190, 14, 7, '#aeb5c0'); fillRR(160, 794, 150, 12, 6, '#cdd2da'); fillRR(160, 818, 170, 12, 6, '#cdd2da');
  for (let i = 0; i < 3; i++) fillRR(30, 880 + i * 28, [340, 300, 220][i], 12, 6, '#d3d8df');
  c.fillStyle = ink; c.fillRect(0, 1000, W, 900); circle(48, 1052, 18, amber); for (let i = 0; i < 2; i++) fillRR(30, 1096 + i * 28, [220, 170][i], 12, 6, rgba('#ffffff', 0.3));
  ic('mail', 50, 1182, 30, '#ffffff', 0.12); fillRR(78, 1174, 96, 16, 8, rgba('#ffffff', 0.8)); circle(184, 1182, 7, rgba('#ffffff', 0.8)); fillRR(196, 1174, 84, 16, 8, rgba('#ffffff', 0.8));
}
// the mover: nine paragraphs before anything, a page that slides sideways on a phone, and reviews signed by nobody
function siteMover(st, t, th) {
  const W = SITE.w, orange = '#f26b21', ink = '#14213d';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, orange); navBars(W, '#b3b8c2');
  both(fixK(st, 'lines'), () => {
    for (let p = 0; p < 9; p++) for (let j = 0; j < 3; j++) fillRR(30, 104 + p * 41 + j * 11, j < 2 ? W - 60 - ((p * 7 + j * 13) % 30) : W - 150 - (p * 23) % 110, 6, 3, '#b3b9c4');
  }, (k) => {
    c.fillStyle = '#fff1e6'; c.fillRect(0, 86, W, 384); ic('van', W - 120, 176, 170, orange, 0.07);
    [250, 210, 150].forEach((bw, i) => { const kk = clamp(k * 2.4 - i * 0.3); fillRR(30, 262 + i * 38, bw * kk, 26, 10, ink); });
    const bk = clamp(k * 2.4 - 1.1), sc = lerp(0.6, 1, E.outBack(bk));
    c.save(); c.globalAlpha *= bk; c.translate(145, 420); c.scale(sc, sc); fillRR(-115, -32, 230, 64, 32, orange); T('Get a quote', 0, 10, { size: 27, weight: 800, color: '#ffffff', align: 'center' }); c.restore();
  });
  // on a phone: a desktop page that slides sideways, or big text that fits
  both(fixK(st, 'phone'), () => {
    c.save(); c.translate(-26 + Math.sin(t * 2.3) * 24, 0);
    fillRR(30, 506, 520, 70, 6, '#dfe3e9');
    for (let i = 0; i < 24; i++) fillRR(30 + (i % 4) * 134, 590 + Math.floor(i / 4) * 15, 118 - (i * 13) % 30, 5, 2.5, '#b3b9c4');
    c.restore();
    fillRR(30, 690, W - 60, 6, 3, '#e3e6eb'); fillRR(30 + (0.5 + 0.5 * Math.sin(t * 2.3)) * 120, 690, 150, 6, 3, '#8b93a1');
  }, (k) => {
    fillRR(30, 510, W - 60, 190, 18, '#f3f4f6');
    [W - 110, W - 170].forEach((bw, i) => fillRR(50, 534 + i * 44, bw * clamp(k * 2 - i * 0.3), 30, 12, ink));
    for (let i = 0; i < 2; i++) fillRR(50, 634 + i * 28, [W - 120, W - 190][i], 14, 7, '#aeb5c0');
  });
  // reviews: "Great service, a customer", or three with a first name and a month
  T('Reviews', 30, 764, { size: 30, weight: 800, color: ink });
  both(fixK(st, 'reviews'), () => {
    fillRR(30, 782, W - 60, 150, 18, '#f3f4f6'); for (let j = 0; j < 5; j++) ic('star', 62 + j * 30, 814, 24, '#c2c8d1', 0.07);
    T('Great service', 50, 868, { size: 29, weight: 700, color: rgba(ink, 0.8), italic: true });
    T('A customer', 50, 906, { size: 22, weight: 600, color: '#8b93a1' });
  }, (k) => {
    for (let i = 0; i < 3; i++) {
      const kk = clamp(k * 2.2 - i * 0.3), y = 782 + i * 62; c.save(); c.globalAlpha *= kk; c.translate((1 - kk) * 30, 0);
      fillRR(30, y, W - 60, 54, 14, '#f3f4f6'); circle(58, y + 27, 18, ['#d98f6a', '#8aa9c4', '#9cc9a3'][i]); ic('person', 58, y + 30, 20, '#ffffff', 0.12);
      fillRR(86, y + 12, [64, 80, 56][i], 13, 6, ink); ic('calendar', [170, 186, 162][i], y + 19, 15, '#8b93a1', 0.13); fillRR([182, 198, 174][i], y + 13, 46, 11, 5, '#8b93a1');
      fillRR(86, y + 34, [190, 150, 210][i], 9, 4, '#c2c8d1'); for (let j = 0; j < 5; j++) ic('star', W - 132 + j * 19, y + 19, 15, '#f5a623', 0.07);
      c.restore();
    }
  });
  c.fillStyle = ink; c.fillRect(0, 1010, W, 900); circle(48, 1064, 18, orange); for (let i = 0; i < 3; i++) fillRR(30, 1110 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
// the repair shop: a headline that says nothing, a banner that never holds still, and the two questions everyone calls about
function siteGarage(st, t, th) {
  const W = SITE.w, red = '#c8402f', ink = '#17202b', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, red); navBars(W, '#b3b8c2');
  c.fillStyle = ink; c.fillRect(0, 86, W, 214); ic('wrench', W - 70, 150, 110, rgba('#ffffff', 0.14), 0.08);
  both(fixK(st, 'head'), () => {
    T('Welcome to', 30, 180, { size: 42, weight: 800, color: '#ffffff' }); T('our website', 30, 230, { size: 42, weight: 800, color: '#ffffff' });
    fillRR(30, 256, 150, 12, 6, rgba('#ffffff', 0.35));
  }, () => {
    T('Brakes, tires', 30, 162, { size: 37, weight: 800, color: '#ffffff' }); T('and oil changes', 30, 206, { size: 37, weight: 800, color: '#ffffff' });
    const kk = st.townT != null ? clamp(st.townT / 0.3 + 0.3) : 1;
    if (kk > 0) { c.save(); c.globalAlpha *= kk; c.translate((1 - E.out(kk)) * -30, 0); fillRR(30, 230, 216, 48, 24, red); ic('pin', 56, 254, 24, '#ffffff', 0.13); T('in your town', 78, 263, { size: 25, weight: 700, color: '#ffffff' }); c.restore(); }
  });
  // the banner: a new message every two seconds, or one that stays
  both(fixK(st, 'banner'), () => {
    const cols = ['#f6d27a', '#cfe0f2', '#f3c9c0'], n = Math.floor(t / 2), f = E.inOut(clamp((t / 2 - n) / 0.18));
    c.save(); c.beginPath(); c.rect(0, 320, W, 150); c.clip();
    [[n - 1, -f * W], [n, (1 - f) * W]].forEach(([idx, dx]) => {
      const i = ((idx % 3) + 3) % 3;
      c.fillStyle = cols[i]; c.fillRect(dx, 320, W, 150);
      fillRR(dx + 30, 350, [250, 200, 280][i], 22, 9, rgba(ink, 0.8)); fillRR(dx + 30, 386, [180, 260, 150][i], 16, 8, rgba(ink, 0.45)); fillRR(dx + 30, 420, [110, 90, 130][i], 30, 15, rgba(ink, 0.75));
      ic(['star', 'clock', 'car'][i], dx + W - 66, 402, 56, rgba(ink, 0.4), 0.09);
    });
    c.restore();
    for (let i = 0; i < 3; i++) circle(W / 2 - 22 + i * 22, 488, 6, i === n % 3 ? ink : '#c9ced6');
  }, () => {
    c.fillStyle = '#eef4ee'; c.fillRect(0, 320, W, 150);
    fillRR(30, 358, 250, 24, 10, rgba(ink, 0.85)); fillRR(30, 398, 190, 16, 8, rgba(ink, 0.45));
    circle(W - 66, 394, 28, green); ic('check', W - 66, 394, 30, '#ffffff', 0.15);
  });
  // the two questions: asked on the phone, or answered on the page
  both(fixK(st, 'faq'), () => {
    fillRR(30, 540, W - 60, 190, 18, '#f3f4f6');
    ic('phone', 84, 636, 58, red, 0.09);
    for (let i = 0; i < 3; i++) { const a = (t * 1.6 + i / 3) % 1; c.strokeStyle = rgba(red, 0.5 * (1 - a)); c.lineWidth = 4; c.beginPath(); c.arc(84, 636, 42 + a * 40, -0.9, 0.2); c.stroke(); }
    [['How much?', st.muchT], ['How long?', st.longT]].forEach(([q, T1], i) => {
      // before the questions are spoken the bubbles are plain bars: no lettering waits behind the caption
      const bar = () => fillRR(180 + i * 26, 584 + i * 74, 150 - i * 30, 22, 11, '#dfe3e8');
      if (T1 == null && !st.asked) { bar(); return; }
      const k = T1 != null ? spring(T1 + 0.1, 2.3, 0.55) : 1; if (k <= 0) { bar(); return; }
      c.save(); c.translate(180 + i * 26, 600 + i * 74); c.scale(k, k);
      poly([0, 0, -20, 14, 6, 18], '#ffffff'); fillRR(0, -30, 176, 60, 22, '#ffffff'); T(q, 20, 10, { size: 28, weight: 700, color: ink }); c.restore();
    });
  }, (k) => {
    T('Questions', 30, 560, { size: 30, weight: 800, color: ink });
    ['How much?', 'How long?'].forEach((q, i) => {
      const kk = clamp(k * 2 - i * 0.4), y = 590 + i * 74; c.save(); c.globalAlpha *= kk; c.translate((1 - kk) * 30, 0);
      fillRR(30, y, W - 60, 66, 14, '#eef4ee'); T(q, 48, y + 43, { size: 27, weight: 700, color: ink });
      if (i === 0) for (let j = 0; j < 2; j++) fillRR(214 + j * 66, y + 21, 56, 24, 8, rgba(ink, 0.75)); else { ic('clock', 226, y + 33, 24, ink, 0.13); fillRR(246, y + 24, 90, 18, 8, rgba(ink, 0.75)); }
      circle(W - 56, y + 33, 15, green); ic('check', W - 56, y + 33, 16, '#ffffff', 0.16); c.restore();
    });
  });
  c.fillStyle = ink; c.fillRect(0, 790, W, 1200); circle(48, 844, 18, red); for (let i = 0; i < 3; i++) fillRR(30, 890 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
// the dog groomer: a box that jumps up first, a search result that lands on nothing, and hours three taps deep
function siteGroomer(st, t, th) {
  const W = SITE.w, teal = '#2a9d8f', ink = '#22313a', green = '#2f8f4e';
  const header = () => { circle(36, 43, 18, teal); navBars(W, '#b9c2c0'); };
  const page = () => {
    c.fillStyle = '#fffaf5'; c.fillRect(0, 0, W, 2400); header();
    const g = c.createLinearGradient(0, 86, 0, 380); g.addColorStop(0, '#d9efe9'); g.addColorStop(1, '#bfe3da'); c.fillStyle = g; c.fillRect(0, 86, W, 294);
    for (let i = 0; i < 7; i++) circle(40 + (i * 67) % 360, 130 + (i * 97) % 210 + Math.sin(t * 1.3 + i) * 5, 10 + (i % 3) * 7, rgba('#ffffff', 0.6));
    dogFace(W / 2, 250, 92, '#c98d5b');
    fillRR(30, 404, 250, 26, 10, rgba(ink, 0.85)); fillRR(30, 444, 180, 14, 7, rgba(ink, 0.35));
    for (let i = 0; i < 3; i++) { const x = 30 + i * 126; fillRR(x, 490, 116, 130, 16, '#ffffff'); circle(x + 58, 536, 28, ['#f6d6c8', '#d9efe9', '#f3e4c4'][i]); ic(['scissors', 'star', 'clock'][i], x + 58, 536, 28, ink, 0.1); fillRR(x + 18, 582, 80, 11, 5, rgba(ink, 0.5)); fillRR(x + 28, 600, 60, 9, 4, rgba(ink, 0.25)); }
    for (let i = 0; i < 3; i++) fillRR(30, 660 + i * 30, [340, 300, 220][i], 12, 6, '#dcd3c8');
    c.fillStyle = ink; c.fillRect(0, 790, W, 1200); circle(48, 844, 18, teal); for (let i = 0; i < 3; i++) fillRR(30, 890 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
    // today's hours, on the first screen
    both(fixK(st, 'hours'), () => {}, (k) => {
      c.fillStyle = '#e2f4e6'; c.fillRect(0, 86, W, 60); ic('clock', 44, 116, 30, green, 0.11);
      T("Today's hours", 70, 125, { size: 25, weight: 800, color: '#14532d' });
      fillRR(252, 108, 96 * clamp(k * 2 - 0.6), 16, 8, rgba('#14532d', 0.7)); circle(W - 40, 116, 17, green); ic('check', W - 40, 116, 18, '#ffffff', 0.16);
    });
    // the box that jumps up before anything else
    if (st.pop !== false) both(fixK(st, 'popup'), () => {
      const k = st.popT != null ? spring(st.popT, 2.4, 0.5) : 1, a = st.popT != null ? clamp(st.popT / 0.15) : 1;
      if (a <= 0) return;
      c.save(); c.globalAlpha *= a; c.fillStyle = rgba('#0d1418', 0.5); c.fillRect(0, 0, W, 2400);
      c.translate(0, (1 - k) * 420);
      fillRR(40, 250, W - 80, 300, 22, '#ffffff');
      circle(W - 72, 282, 16, '#eef0f2'); ic('x', W - 72, 282, 14, '#8b939b', 0.16);
      ic('mail', W / 2, 322, 58, teal, 0.09);
      T('Join our newsletter', W / 2, 400, { size: 31, weight: 800, color: ink, align: 'center' });
      fillRR(70, 422, W - 140, 44, 10, '#f1f3f4'); fillRR(86, 438, 130, 12, 6, '#c2c8d1');
      fillRR(70, 478, W - 140, 48, 24, teal); fillRR(W / 2 - 40, 496, 80, 12, 6, rgba('#ffffff', 0.9));
      c.restore();
    }, () => {});
  };
  const search = () => {
    c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
    fillRR(20, 56, W - 40, 56, 28, '#f1f3f4'); ic('search', 52, 84, 24, '#8b939b', 0.12); fillRR(78, 76, 190, 16, 8, rgba(ink, 0.6));
    for (let i = 0; i < 3; i++) {
      const y = 150 + i * 166;
      if (i === 0) fillRR(14, y - 14, W - 28, 150, 16, rgba(teal, st.tapT > 0 ? 0.22 : 0.1));
      circle(44, y + 14, 16, i === 0 ? teal : '#d5dade'); fillRR(70, y + 9, [150, 120, 170][i], 10, 5, '#8b939b');
      fillRR(30, y + 42, [290, 250, 280][i], 20, 8, '#1a57c9');
      fillRR(30, y + 78, 330, 11, 5, '#c2c8d1'); fillRR(30, y + 100, [260, 300, 220][i], 11, 5, '#c2c8d1');
      if (st.linkOk && st.checkT != null) { const k = spring(st.checkT - i * 0.18, 2.4, 0.5); if (k > 0) { c.save(); c.translate(W - 48, y + 52); c.scale(k, k); circle(0, 0, 18, green); ic('check', 0, 0, 18, '#ffffff', 0.16); c.restore(); } }
    }
    if (st.tapT > 0 && st.tapT < 0.6) circle(170, 202, 16 + st.tapT * 80, rgba('#000000', 0.16 * (1 - st.tapT / 0.6)));
  };
  const notFound = () => {
    c.fillStyle = '#f6f7f9'; c.fillRect(0, 0, W, 2400); header();
    ic('warn', W / 2, 290, 110, '#9aa3ad', 0.07);
    T('Page not found', W / 2, 424, { size: 38, weight: 800, color: ink, align: 'center' });
    fillRR(W / 2 - 110, 456, 220, 12, 6, '#c2c8d1'); fillRR(W / 2 - 80, 480, 160, 12, 6, '#c2c8d1');
  };
  if (st.screen === 'search') {
    const k = st.landT != null ? E.inOut(clamp(st.landT / 0.3)) : 0;
    if (k > 0) { if (st.linkOk) page(); else notFound(); }
    if (k < 1) { c.save(); c.globalAlpha *= 1 - k; search(); c.restore(); }
    return;
  }
  page();
  // three taps to the hours: the menu, then About, then Contact
  if (st.menuT != null) {
    const slide = (T1) => (T1 == null ? 0 : E.inOutQuint(clamp((T1 - 0.12) / 0.35)));
    const ripple = (T1, x, y) => { if (T1 > 0 && T1 < 0.6) circle(x, y, 14 + T1 * 70, rgba('#000000', 0.18 * (1 - T1 / 0.6))); };
    const k1 = slide(st.menuT), k2 = slide(st.aboutT), k3 = slide(st.contactT);
    const sub = (k, title, body) => { c.save(); c.translate((1 - k) * W, 0); c.fillStyle = '#fffaf5'; c.fillRect(0, 0, W, 2400); c.fillStyle = rgba('#000000', 0.08); c.fillRect(-6, 0, 6, 2400); circle(36, 43, 18, teal); T(title, 30, 156, { size: 44, weight: 800, color: ink }); body(); c.restore(); };
    ripple(st.menuT, W - 43, 43);
    if (k1 > 0 && k2 < 1) sub(k1, 'Menu', () => {
      for (let i = 0; i < 4; i++) { const y = 196 + i * 76; fillRR(30, y, W - 60, 64, 14, '#ffffff'); if (i === 2) T('About', 50, y + 42, { size: 28, weight: 700, color: ink }); else fillRR(50, y + 25, [120, 160, 0, 140][i], 14, 7, rgba(ink, 0.45)); ic('back', W - 62, y + 32, -18, '#b9c2c0', 0.16); }
      ripple(st.aboutT, 110, 380);
    });
    if (k2 > 0 && k3 < 1) sub(k2, 'About', () => {
      fillRR(30, 190, W - 60, 150, 16, '#d9efe9'); dogFace(W / 2, 270, 52, '#c98d5b');
      for (let i = 0; i < 3; i++) fillRR(30, 364 + i * 28, [340, 300, 240][i], 12, 6, '#dcd3c8');
      fillRR(30, 466, W - 60, 64, 14, '#ffffff'); T('Contact', 50, 508, { size: 28, weight: 700, color: ink }); ic('back', W - 62, 498, -18, '#b9c2c0', 0.16);
      ripple(st.contactT, 110, 498);
    });
    if (k3 > 0) sub(k3, 'Contact', () => {
      [['phone', 190], ['mail', 150]].forEach(([n, bw], i) => { const y = 196 + i * 76; fillRR(30, y, W - 60, 64, 14, '#ffffff'); ic(n, 62, y + 32, 26, teal, 0.12); fillRR(92, y + 25, bw, 14, 7, rgba(ink, 0.45)); });
      for (let i = 0; i < 2; i++) fillRR(30, 372 + i * 28, [300, 220][i], 12, 6, '#dcd3c8');
      ic('clock', 44, 492, 22, ink, 0.13); T('Opening hours', 64, 500, { size: 22, weight: 700, color: ink }); fillRR(230, 486, 120, 12, 6, rgba(ink, 0.45));
    });
    if (k1 > 0) { c.save(); c.globalAlpha *= k1; [st.menuT, st.aboutT, st.contactT].forEach((T1, i) => circle(W / 2 - 36 + i * 36, 606, 12, T1 > 0 ? th.accent : '#d5dade')); c.restore(); }
  }
}
function note(x, y, s, col) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col; c.beginPath(); c.ellipse(-6, 14, 11, 8, -0.4, 0, TAU); c.fill(); c.fillRect(3, -26, 4, 40); c.beginPath(); c.moveTo(7, -26); c.quadraticCurveTo(26, -20, 22, -2); c.quadraticCurveTo(20, -12, 7, -14); c.closePath(); c.fill(); c.restore(); }
function siteDance(st, t, th) {
  const W = SITE.w, plum = '#7b3f8f', ink = '#2a2233', green = '#2f8f4e', rose = '#f3d3e2';
  c.fillStyle = '#fffafc'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, plum); navBars(W, '#c3b9c9');
  const g = c.createLinearGradient(0, 86, 0, 360); g.addColorStop(0, '#f6dbe8'); g.addColorStop(1, '#e9c3d8'); c.fillStyle = g; c.fillRect(0, 86, W, 274);
  // three small dancers: a head, a skirt, an arm up
  for (let i = 0; i < 3; i++) { const dx = 110 + i * 105, dy = 250 + (i === 1 ? -14 : 0) + Math.sin(t * 2 + i) * 4; circle(dx, dy - 62, 17, ['#d9a184', '#b97a56', '#e7b99c'][i]); poly([dx - 34, dy + 22, dx, dy - 44, dx + 34, dy + 22], ['#c75b8e', plum, '#e08ab2'][i]); line(dx + 8, dy - 34, dx + 34, dy - 74 + Math.sin(t * 2 + i) * 6, ['#d9a184', '#b97a56', '#e7b99c'][i], 7); fillRR(dx - 12, dy + 22, 8, 34, 4, ink); fillRR(dx + 4, dy + 22, 8, 34, 4, ink); }
  T('Classes', 30, 390, { size: 30, weight: 800, color: ink });
  both(fixK(st, 'age'), () => {
    [['Bronze', '#b9783f'], ['Silver', '#9aa3ad'], ['Gold', '#d4a72c']].forEach(([lab, col], i) => {
      const y = 430 + i * 70; fillRR(30, y, W - 60, 60, 14, '#ffffff'); circle(62, y + 30, 18, col); ic('star', 62, y + 30, 16, '#ffffff', 0.1);
      T(lab, 92, y + 40, { size: 28, weight: 700, color: ink }); fillRR(206, y + 23, [84, 62, 74][i], 14, 7, '#dcd3de');
      if (st.qT != null) { const k = spring(st.qT - i * 0.12, 2.4, 0.5); if (k > 0) { c.save(); c.translate(W - 106, y + 30); c.scale(k, k); circle(0, 0, 19, th.accent); T('?', 0, 11, { size: 30, weight: 800, color: '#ffffff', align: 'center' }); c.restore(); } }
    });
  }, (k) => {
    [['Age', 44], ['Day', 164], ['Time', 290]].forEach(([lab, lx]) => T(lab, lx, 438, { size: 25, weight: 800, color: '#5d5068' }));
    for (let i = 0; i < 3; i++) {
      const y = 462 + i * 62, a = clamp(k * 3 - i * 0.6); c.save(); c.globalAlpha *= a;
      fillRR(30, y, W - 60, 54, 14, '#ffffff'); fillRR(42, y + 11, 96, 32, 16, rose); fillRR(58, y + 21, [50, 62, 44][i], 12, 6, plum);
      fillRR(164, y + 20, [84, 96, 70][i], 14, 7, rgba(ink, 0.6)); ic('clock', 298, y + 27, 22, plum, 0.13); fillRR(318, y + 20, 60, 14, 7, rgba(ink, 0.6));
      c.restore();
    }
  });
  // signing up: a form to print, or a form on the page
  fillRR(30, 676, 150, 18, 8, rgba(ink, 0.75));
  both(fixK(st, 'signup'), () => {
    fillRR(30, 712, W - 60, 170, 18, '#f3eef5');
    fillRR(60, 736, 92, 120, 8, '#ffffff'); for (let i = 0; i < 5; i++) fillRR(72, 752 + i * 19, [68, 52, 68, 44, 60][i], 8, 4, '#cfc6d6');
    fillRR(184, 742, 46, 30, 6, rgba(ink, 0.7)); fillRR(176, 766, 62, 34, 8, rgba(ink, 0.85)); fillRR(190, 790, 34, 22, 3, '#ffffff');
    // the words wait for the voice: until then the caption would sit over them
    if (st.printed || (st.printT != null && st.printT > 0)) T('Print a form', 184, 846, { size: 27, weight: 800, color: ink }); else fillRR(184, 828, 150, 16, 8, rgba(ink, 0.3));
  }, (k) => {
    fillRR(30, 712, W - 60, 48, 12, '#f1edf4'); fillRR(46, 730, 120, 12, 6, '#bdb2c6');
    fillRR(30, 770, W - 60, 48, 12, '#f1edf4'); fillRR(46, 788, 90, 12, 6, '#bdb2c6');
    fillRR(30, 830, W - 60, 56, 28, green); T('Sign up', W / 2, 868, { size: 28, weight: 800, color: '#ffffff', align: 'center' });
  });
  c.fillStyle = ink; c.fillRect(0, 940, W, 1500); circle(48, 994, 18, plum); for (let i = 0; i < 3; i++) fillRR(30, 1040 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
  // the page that stands in front of the site, and its music
  const fk = fixK(st, 'enter');
  if (fk < 1) {
    c.save(); c.globalAlpha *= 1 - fk;
    const g2 = c.createLinearGradient(0, 0, 0, SITE.h); g2.addColorStop(0, '#3a1d47'); g2.addColorStop(1, '#1f1028'); c.fillStyle = g2; c.fillRect(0, 0, W, 2400);
    circle(W / 2, 250, 78, rgba('#ffffff', 0.08)); ic('star', W / 2, 250, 84, '#f3c9dd', 0.07);
    fillRR(W / 2 - 124, 400, 248, 62, 31, '#f3c9dd'); T('Click to enter', W / 2, 441, { size: 28, weight: 800, color: '#3a1d47', align: 'center' });
    if (st.musicT != null && st.musicT > 0) {
      for (let i = 0; i < 7; i++) { const a = ((st.musicT * 0.42 + i / 7) % 1), nx = (i % 2 ? 26 + (i * 17) % 40 : 356 + (i * 23) % 40) + Math.sin(st.musicT * 2 + i) * 8; c.save(); c.globalAlpha *= Math.min(1, st.musicT / 0.3) * (1 - a) * 0.95; note(nx, 560 - a * 420, 1.2 + (i % 3) * 0.35, '#ffd9ea'); c.restore(); }
      const pk = 1 + 0.12 * Math.sin(st.musicT * 9);
      c.save(); c.translate(W - 52, 60); c.scale(pk, pk); circle(0, 0, 24, rgba('#ffffff', 0.16)); note(2, -2, 0.8, '#ffffff'); c.restore();
    }
    c.restore();
  }
}
function siteRoofer(st, t, th) {
  const W = SITE.w, brick = '#b5523a', ink = '#1c2530', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, brick); navBars(W, '#b3b8c2');
  const g = c.createLinearGradient(0, 86, 0, 360); g.addColorStop(0, '#cfe3f2'); g.addColorStop(1, '#e9f1f6'); c.fillStyle = g; c.fillRect(0, 86, W, 274);
  fillRR(120, 250, 200, 110, 4, '#f2e9dc'); fillRR(268, 150, 30, 70, 3, '#8f4636'); poly([90, 256, 220, 150, 350, 256], '#3d4651');
  for (let i = 1; i < 4; i++) line(220 - i * 30, 150 + i * 25, 220 + i * 30, 150 + i * 25, rgba('#ffffff', 0.18), 3);
  fillRR(200, 290, 42, 70, 4, shade('#f2e9dc', -0.3)); fillRR(140, 282, 40, 36, 4, '#bcd7ea'); fillRR(262, 282, 40, 36, 4, '#bcd7ea');
  // the pages: half of them unfinished, or three that are done
  both(fixK(st, 'finish'), () => {
    for (let i = 0; i < 6; i++) {
      const x = 30 + (i % 2) * 190, y = 396 + Math.floor(i / 2) * 132, soon = [1, 2, 5].includes(i);
      if (soon) {
        fillRR(x, y, 180, 120, 14, '#f3f4f6'); c.setLineDash([9, 8]); c.strokeStyle = '#b3b8c2'; c.lineWidth = 3; rr(x, y, 180, 120, 14); c.stroke(); c.setLineDash([]);
        const k = st.soonT != null ? spring(st.soonT - [0, 0.15, 0, 0, 0, 0.3][i], 2.3, 0.55) : 1;
        if (k > 0) { c.save(); c.translate(x + 90, y + 60); c.scale(k, k); T('Coming', 0, -2, { size: 28, weight: 800, color: '#6d7480', align: 'center' }); T('soon', 0, 30, { size: 28, weight: 800, color: '#6d7480', align: 'center' }); c.restore(); }
      } else { fillRR(x, y, 180, 120, 14, '#eef1f4'); fillRR(x + 12, y + 12, 156, 58, 8, ['#cfe3f2', '#e9d9c9', '#d5e4d2'][i % 3]); ic('house', x + 90, y + 44, 30, rgba(ink, 0.5), 0.1); fillRR(x + 12, y + 82, 110, 12, 6, rgba(ink, 0.6)); fillRR(x + 12, y + 100, 70, 9, 4, rgba(ink, 0.25)); }
    }
  }, (k) => {
    for (let i = 0; i < 3; i++) {
      const y = 396 + i * 124, a = clamp(k * 3 - i * 0.6); c.save(); c.globalAlpha *= a;
      fillRR(30, y, W - 60, 110, 14, '#eef1f4'); fillRR(42, y + 12, 130, 86, 8, ['#cfe3f2', '#e9d9c9', '#d5e4d2'][i]); ic('house', 107, y + 56, 40, rgba(ink, 0.5), 0.1);
      fillRR(190, y + 26, [120, 100, 130][i], 16, 8, rgba(ink, 0.7)); fillRR(190, y + 54, 110, 11, 5, rgba(ink, 0.3)); fillRR(190, y + 74, 80, 11, 5, rgba(ink, 0.3));
      circle(W - 88, y + 55, 16, green); ic('check', W - 88, y + 55, 17, '#ffffff', 0.16);
      c.restore();
    }
  });
  // the words: pale grey on white, or dark
  const dk = fixK(st, 'dark'), tcol = (a) => mix(mix('#e6e8eb', '#ffffff', 1 - a), ink, dk * (0.35 + a * 0.6));
  fillRR(30, 826, 240, 24, 10, tcol(1));
  for (let i = 0; i < 6; i++) fillRR(30, 872 + i * 28, [370, 340, 360, 300, 350, 220][i], 13, 6, tcol(0.75));
  if (st.sunT != null && st.sunT > 0 && dk < 1) {
    const a = E.out(clamp(st.sunT / 0.8)) * (1 - dk);
    const sg = c.createRadialGradient(W - 40, 800, 10, W - 40, 800, 420); sg.addColorStop(0, rgba('#fff7d6', 0.95 * a)); sg.addColorStop(1, rgba('#fff7d6', 0)); c.fillStyle = sg; c.fillRect(0, 780, W, 290);
    c.save(); c.translate(W - 54, 796); c.rotate(st.sunT * 0.3); ic('sun', 0, 0, 62, rgba('#e0a020', a), 0.1); c.restore();
  }
  // asking for a quote: an account first, or just ask
  c.fillStyle = '#f4f6f8'; c.fillRect(0, 1064, W, 330);
  T('Ask for a quote', 30, 1112, { size: 30, weight: 800, color: ink });
  both(fixK(st, 'ask'), () => {
    fillRR(30, 1134, W - 60, 220, 16, '#ffffff');
    c.strokeStyle = ink; c.lineWidth = 5; c.beginPath(); c.arc(64, 1168, 10, Math.PI, 0); c.stroke(); fillRR(48, 1168, 32, 26, 6, ink);
    T('Create an account', 92, 1190, { size: 25, weight: 800, color: ink });
    fillRR(48, 1214, W - 96, 40, 10, '#eef1f4'); fillRR(62, 1228, 130, 11, 5, '#b3b8c2');
    fillRR(48, 1264, W - 96, 40, 10, '#eef1f4'); for (let i = 0; i < 8; i++) circle(68 + i * 18, 1284, 5, '#8b939b');
    fillRR(48, 1314, 150, 14, 7, '#c9ced6');
  }, (k) => {
    fillRR(30, 1134, W - 60, 130, 14, '#ffffff'); for (let i = 0; i < 3; i++) fillRR(48, 1156 + i * 28, [250, 300, 180][i] * clamp(k * 2 - i * 0.3), 12, 6, '#c2c8d1');
    fillRR(30, 1280, W - 60, 60, 30, green); T('Ask', W / 2, 1320, { size: 30, weight: 800, color: '#ffffff', align: 'center' });
  });
  c.fillStyle = ink; c.fillRect(0, 1394, W, 1200); circle(48, 1448, 18, brick); for (let i = 0; i < 3; i++) fillRR(30, 1494 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function siteKennel(st, t, th) {
  const W = SITE.w, rust = '#c7773a', ink = '#2b2620', green = '#2f8f4e', sand = '#f6efe4';
  c.fillStyle = '#fffcf7'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, rust); navBars(W, '#c9bfb2');
  // the yard: sky, grass, a fence, the kennel building with its three doors
  const g = c.createLinearGradient(0, 86, 0, 300); g.addColorStop(0, '#cfe6f3'); g.addColorStop(1, '#eaf3ee'); c.fillStyle = g; c.fillRect(0, 86, W, 214);
  c.fillStyle = '#9cc47a'; c.fillRect(0, 286, W, 74);
  for (let i = 0; i < 12; i++) fillRR(8 + i * 37, 248, 12, 56, 4, '#ffffff'); fillRR(0, 262, W, 9, 4, '#ffffff'); fillRR(0, 284, W, 9, 4, '#ffffff');
  fillRR(120, 176, 250, 132, 6, '#f2e2c8'); poly([104, 182, 245, 116, 386, 182], '#a5522f');
  for (let i = 0; i < 3; i++) { const dx = 150 + i * 72; fillRR(dx, 228, 46, 80, 23, '#4a3a2c'); c.fillStyle = '#4a3a2c'; c.fillRect(dx, 262, 46, 46); }
  dogFace(62, 318, 30 + Math.sin(t * 2.2) * 1.5, '#c98d5b'); dogFace(404, 326, 24, '#8d6a4a');
  // the first lines: filler that nobody replaced, or three true lines
  both(fixK(st, 'lines'), () => {
    const k = st.loremT != null ? spring(st.loremT, 2.3, 0.55) : 1;
    c.save(); c.translate(30, 420); c.scale(lerp(0.9, 1, k), lerp(0.9, 1, k)); T('Lorem ipsum', 0, 0, { size: 42, weight: 800, color: '#a59c90', italic: true }); c.restore();
    for (let i = 0; i < 4; i++) fillRR(30, 448 + i * 26, [370, 350, 362, 230][i], 12, 6, '#e3dcd0');
    c.setLineDash([8, 7]); c.strokeStyle = '#cfc5b6'; c.lineWidth = 2.5; rr(18, 378, W - 36, 182, 12); c.stroke(); c.setLineDash([]);
  }, (k) => {
    [['Who you are', 'person'], ['Where you are', 'pin'], ['What you do', 'check']].forEach(([lab, icn], i) => {
      const y = 384 + i * 60, a = clamp(k * 3 - i * 0.6); c.save(); c.globalAlpha *= a;
      fillRR(24, y, W - 48, 52, 14, sand); circle(54, y + 26, 18, '#ffffff'); ic(icn, 54, y + 26, 22, rust, 0.13);
      T(lab, 84, y + 35, { size: 26, weight: 800, color: ink });
      c.restore();
    });
  });
  // where the dogs sleep: no photo at all, or the yard, the rooms and the people
  T('Where the dogs sleep', 30, 622, { size: 29, weight: 800, color: ink });
  both(fixK(st, 'photos'), () => {
    for (let i = 0; i < 3; i++) {
      const x = 24 + i * 130, k = st.noT != null ? clamp((st.noT - i * 0.12) / 0.25) : 1;
      fillRR(x, 646, 122, 150, 12, '#f1ede6'); c.setLineDash([8, 7]); c.strokeStyle = '#c9bfb2'; c.lineWidth = 2.5; rr(x, 646, 122, 150, 12); c.stroke(); c.setLineDash([]);
      ic('camera', x + 61, 716, 44, mix('#c9bfb2', '#b5aa9b', k), 0.09); if (k > 0) { c.save(); c.globalAlpha *= k; line(x + 34, 744, x + 88, 690, '#b5aa9b', 5); c.restore(); }
    }
  }, (k) => {
    ['The yard', 'The rooms', 'The people'].forEach((lab, i) => {
      const x = 24 + i * 130, a = clamp(k * 3 - i * 0.6); c.save(); c.globalAlpha *= a;
      c.save(); rr(x, 646, 122, 118, 12); c.clip();
      if (i === 0) { c.fillStyle = '#cfe6f3'; c.fillRect(x, 646, 122, 118); c.fillStyle = '#8fbf6a'; c.fillRect(x, 716, 122, 60); for (let j = 0; j < 5; j++) fillRR(x + 6 + j * 25, 694, 8, 34, 3, '#ffffff'); fillRR(x, 704, 122, 6, 3, '#ffffff'); dogFace(x + 78, 738, 17, '#c98d5b'); }
      else if (i === 1) { c.fillStyle = '#f3e7d3'; c.fillRect(x, 646, 122, 118); c.fillStyle = '#d9c3a0'; c.fillRect(x, 730, 122, 40); fillRR(x + 14, 712, 94, 30, 15, '#7fa6c9'); fillRR(x + 24, 706, 74, 20, 10, '#a9c7e0'); fillRR(x + 78, 664, 30, 30, 4, '#cfe6f3'); circle(x + 30, 676, 8, '#f6d58a'); }
      else { c.fillStyle = '#e9f0e4'; c.fillRect(x, 646, 122, 118); circle(x + 46, 694, 18, '#c9906e'); fillRR(x + 22, 714, 48, 60, 18, rust); dogFace(x + 90, 736, 17, '#8d6a4a'); }
      c.restore();
      T(lab, x + 61, 792, { size: 23, weight: 800, color: ink, align: 'center' });
      c.restore();
    });
  });
  // the round links at the bottom: most lead nowhere, or only the ones that are alive
  c.fillStyle = sand; c.fillRect(0, 830, W, 190);
  fillRR(30, 856, 150, 16, 8, rgba(ink, 0.7));
  const lk = fixK(st, 'links'), dead = [0, 2, 3];
  ['chat', 'camera', 'play', 'mail'].forEach((icn, i) => {
    const isDead = dead.includes(i), dk = isDead && st.deadT != null ? clamp((st.deadT - dead.indexOf(i) * 0.18) / 0.25) : 0;
    const x0 = 66 + i * 100, x = isDead ? x0 : lerp(x0, W / 2, lk), a = isDead ? 1 - lk : 1;
    if (a <= 0) return;
    c.save(); c.globalAlpha *= a; c.translate(x, 940); const s2 = isDead ? 1 : lerp(1, 1.25, lk); c.scale(s2, s2);
    circle(0, 0, 36, isDead ? mix('#ffffff', '#ece6dc', dk) : '#ffffff'); ic(icn, 0, 0, 34, isDead ? mix(rust, '#b5aa9b', dk) : rust, 0.1);
    if (dk > 0) { const kk = spring(st.deadT - dead.indexOf(i) * 0.18, 2.4, 0.5); c.save(); c.translate(26, -26); c.scale(kk, kk); circle(0, 0, 16, th.accent); ic('x', 0, 0, 15, '#ffffff', 0.2); c.restore(); }
    if (!isDead && lk > 0.5) { const kk = clamp((lk - 0.5) * 2); c.save(); c.translate(26, -26); c.scale(kk, kk); circle(0, 0, 14, green); ic('check', 0, 0, 14, '#ffffff', 0.2); c.restore(); }
    c.restore();
  });
  c.fillStyle = ink; c.fillRect(0, 1020, W, 1500); circle(48, 1074, 18, rust); for (let i = 0; i < 3; i++) fillRR(30, 1120 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function siteBooks(st, t, th) {
  const W = SITE.w, navy = '#1f3a5f', ink = '#1b2430', green = '#2f8f4e', mint = '#e7f1ee';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  // the address bar: the browser's warning, or the little lock
  c.fillStyle = '#eef0f3'; c.fillRect(0, 0, W, 70);
  fillRR(60, 14, W - 120, 44, 22, '#ffffff');
  both(fixK(st, 'secure'), () => {
    const k = st.warnT != null ? spring(st.warnT, 2.4, 0.5) : 1, sc2 = lerp(0.9, 1.06, k);
    c.save(); c.translate(W / 2 - 44, 36); c.scale(sc2, sc2);
    fillRR(-102, -19, 204, 38, 19, '#fde3e1'); ic('warn', -78, -1, 24, '#d5342b', 0.14); T('Not secure', -56, 9, { size: 25, weight: 800, color: '#b3261e' });
    c.restore(); fillRR(W / 2 + 70, 30, 74, 12, 6, '#c9ced6');
  }, (k) => {
    c.save(); c.translate(86, 36); c.fillStyle = green; fillRR(-11, -3, 22, 18, 5, green); c.strokeStyle = green; c.lineWidth = 4; c.beginPath(); c.arc(0, -4, 7, Math.PI, 0); c.stroke(); c.restore();
    fillRR(108, 30, 190 * k, 12, 6, '#8b939b');
  });
  c.save(); c.translate(0, 70);
  circle(36, 43, 18, navy); navBars(W, '#b3b8c2');
  const g = c.createLinearGradient(0, 86, 0, 330); g.addColorStop(0, '#dfe9f3'); g.addColorStop(1, '#eef4f1'); c.fillStyle = g; c.fillRect(0, 86, W, 244);
  // a ledger: a tidy page of figures, a pencil, a calculator
  fillRR(50, 122, 210, 180, 10, '#ffffff'); fillRR(50, 122, 210, 30, 10, navy);
  for (let i = 0; i < 5; i++) { fillRR(66, 168 + i * 26, [110, 90, 120, 80, 100][i], 9, 4, rgba(ink, 0.35)); fillRR(204, 168 + i * 26, 40, 9, 4, rgba(ink, i === 4 ? 0.85 : 0.5)); }
  line(66, 286, 244, 286, rgba(ink, 0.3), 2);
  fillRR(292, 150, 92, 132, 12, navy); fillRR(304, 162, 68, 30, 6, '#cfe0f1'); for (let i = 0; i < 9; i++) fillRR(304 + (i % 3) * 24, 202 + Math.floor(i / 3) * 24, 20, 18, 4, rgba('#ffffff', i === 8 ? 0.9 : 0.35));
  // the banner: a tax deadline from a year that has passed
  const bk = fixK(st, 'dates'), bh = 96 * (1 - E.inOut(clamp(bk * 1.6 - 0.6)));
  if (bk < 1) {
    c.save(); c.globalAlpha *= 1 - clamp(bk * 1.6); rr(0, 330, W, 96, 0); c.clip();
    c.fillStyle = '#fff1c9'; c.fillRect(0, 330, W, 96); c.fillStyle = '#e0a020'; c.fillRect(0, 330, 8, 96);
    ic('calendar', 48, 378, 40, '#8a5a00', 0.1); T('Tax deadline', 82, 372, { size: 28, weight: 800, color: '#5c3d00' });
    const yk = st.yearT != null ? spring(st.yearT, 2.4, 0.5) : 1;
    fillRR(82, 386, 120, 11, 5, rgba('#5c3d00', 0.35));
    c.save(); c.translate(W - 86, 378); c.scale(lerp(0.85, 1.12, yk), lerp(0.85, 1.12, yk)); fillRR(-58, -30, 116, 60, 12, '#5c3d00'); T('2023', 0, 14, { size: 40, weight: 800, color: '#fff1c9', align: 'center' }); c.restore();
    c.restore();
  }
  c.translate(0, bh - 96);
  // what the firm does
  fillRR(30, 452, 220, 22, 9, rgba(ink, 0.85));
  for (let i = 0; i < 3; i++) { const y = 492 + i * 66; fillRR(24, y, W - 48, 56, 14, mint); circle(56, y + 28, 18, '#ffffff'); ic(['calc', 'pencil', 'mail'][i], 56, y + 28, 22, navy, 0.12); fillRR(88, y + 16, [190, 230, 160][i], 12, 6, rgba(ink, 0.7)); fillRR(88, y + 34, [130, 110, 150][i], 9, 4, rgba(ink, 0.3)); }
  // booking a call: write in and wait, or pick an open time
  c.fillStyle = '#f4f6f8'; c.fillRect(0, 706, W, 330);
  T('Book a call', 30, 756, { size: 31, weight: 800, color: ink });
  both(fixK(st, 'book'), () => {
    fillRR(30, 778, W - 60, 216, 16, '#ffffff'); ic('mail', 74, 832, 44, navy, 0.1);
    T('Email your', 112, 826, { size: 26, weight: 800, color: ink }); T('availability', 112, 858, { size: 26, weight: 800, color: ink });
    fillRR(48, 892, W - 96, 40, 10, '#eef1f4'); fillRR(62, 906, 170, 11, 5, '#b3b8c2');
    if (st.waitT != null && st.waitT > 0) { const a = clamp(st.waitT / 0.3); c.save(); c.globalAlpha *= a; ic('clock', 66, 962, 32, '#8b939b', 0.11); for (let i = 0; i < 3; i++) circle(104 + i * 24, 962, 6 + 3 * Math.max(0, Math.sin(st.waitT * 4 - i * 0.9)), '#8b939b'); c.restore(); }
  }, (k) => {
    for (let i = 0; i < 6; i++) {
      const x = 30 + (i % 3) * 126, y = 780 + Math.floor(i / 3) * 62, a = clamp(k * 3 - i * 0.3), pick = i === 4 && k > 0.8;
      c.save(); c.globalAlpha *= a; fillRR(x, y, 116, 52, 26, pick ? green : '#ffffff'); if (!pick) { c.strokeStyle = '#c9ced6'; c.lineWidth = 2.5; rr(x, y, 116, 52, 26); c.stroke(); }
      ic('clock', x + 30, y + 26, 24, pick ? '#ffffff' : navy, 0.12); fillRR(x + 50, y + 20, 46, 12, 6, pick ? '#ffffff' : rgba(ink, 0.6)); c.restore();
    }
    fillRR(30, 916, W - 60, 60, 30, green); T('Pick one', W / 2, 956, { size: 29, weight: 800, color: '#ffffff', align: 'center' });
  });
  c.fillStyle = ink; c.fillRect(0, 1036, W, 1500); circle(48, 1090, 18, '#8fb3dc'); for (let i = 0; i < 3; i++) fillRR(30, 1136 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
  c.restore();
}
// a print shop whose own page lets it down: a spelling mistake in the headline, five fonts and six colours, a stretched team photo
function teamPhoto(x, y, w, h, sx) {
  c.save(); rr(x, y, w, h, 12); c.clip();
  c.fillStyle = '#e9eef3'; c.fillRect(x, y, w, h); c.fillStyle = '#d5dde6'; c.fillRect(x, y + h * 0.62, w, h);
  c.translate(x + w / 2, y + h); c.scale(sx, 1);
  [[-74, '#c9906e', '#1c9fd6', 54], [0, '#8d5a3c', '#d6336c', 60], [74, '#e0b48e', '#2f9e44', 52]].forEach(([dx, skin, top, hr]) => {
    fillRR(dx - 34, -h * 0.42, 68, h * 0.5, 30, top);
    circle(dx, -h * 0.42 - hr * 0.45, hr * 0.5, skin);
    c.fillStyle = '#2a211b'; c.beginPath(); c.arc(dx, -h * 0.42 - hr * 0.55, hr * 0.5, Math.PI, TAU); c.fill();
  });
  c.restore();
}
function sitePrint(st, t, th) {
  const W = SITE.w, ink = '#1d1f24', mag = '#d6336c', cyan = '#1c9fd6', yel = '#f2c230';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, mag); navBars(W, '#c4c8ce');
  // the headline: misspelled, or right
  c.fillStyle = '#f5f3f0'; c.fillRect(0, 86, W, 250);
  both(fixK(st, 'spell'), () => {
    const k = st.typoT != null ? spring(st.typoT, 2.4, 0.5) : 1;
    c.save(); c.translate(30, 146); c.scale(lerp(0.92, 1, k), lerp(0.92, 1, k)); T('Proffesional', 0, 0, { size: 42, weight: 800, color: ink }); c.restore();
  }, () => { T('Professional', 30, 146, { size: 42, weight: 800, color: ink }); });
  T('print shop', 30, 194, { size: 42, weight: 800, color: ink });
  // what it prints: a card, a flyer, a poster, fanned
  [[60, 236, 92, 58, -0.12, cyan], [150, 226, 76, 100, 0.05, yel], [236, 220, 120, 96, -0.04, mag], [330, 230, 70, 92, 0.1, ink]].forEach(([x, y, w, h, r, col]) => {
    c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(r); card(-w / 2, -h / 2, w, h, 6, '#ffffff', 0.18); fillRR(-w / 2 + 8, -h / 2 + 8, w - 16, h * 0.4, 4, col); fillRR(-w / 2 + 8, h * 0.05, w * 0.6, 7, 3, rgba(ink, 0.4)); fillRR(-w / 2 + 8, h * 0.05 + 14, w * 0.4, 7, 3, rgba(ink, 0.25)); c.restore();
  });
  // the words under it: a ransom note, or two fonts and two colours
  both(fixK(st, 'fonts'), () => {
    const fams = [['Bebas', 400, 56], ['Marker', 400, 44], ['Mono', 600, 34], ['Play', 800, 42], ['Oswald', 700, 50], ['Bebas', 400, 60]];
    const cols = ['#d6336c', '#1c9fd6', '#f2c230', '#2f9e44', '#7048e8', '#f76707'];
    let x = 34, y = 404;
    ['Print', 'shop', 'makes', 'everything', 'look', 'sharp'].forEach((wd, i) => {
      const [fam, wt, sz] = fams[i], w = TW(wd, sz, wt, fam) + 28;
      if (x + w > W - 26) { x = 34; y += 70; }
      const k = st.fontsT != null ? spring(st.fontsT - i * 0.08, 2.6, 0.4) : 1, tile = i % 2 === 0;
      c.save(); c.translate(x + w / 2, y - sz * 0.32); c.rotate([-0.06, 0.05, -0.03, 0.04, -0.07, 0.03][i]); c.scale(lerp(0.8, 1, k), lerp(0.8, 1, k));
      if (tile) { const top = fam === 'Bebas' ? 0.86 : 0.62; fillRR(-w / 2, -sz * top, w, sz * (top + 0.6), 6, cols[(i + 2) % 6]); }
      T(wd, 0, sz * 0.34, { size: sz, weight: wt, fam, color: tile ? '#ffffff' : cols[i], align: 'center' });
      c.restore();
      x += w + 12;
    });
  }, () => {
    T('Print shop makes', 30, 420, { size: 38, weight: 800, fam: 'Play', color: ink });
    T('everything look sharp', 30, 466, { size: 30, weight: 600, color: rgba(ink, 0.7) });
    for (let i = 0; i < 2; i++) fillRR(30, 496 + i * 26, [330, 260][i], 11, 5, rgba(ink, 0.18));
    fillRR(30, 562, 170, 50, 25, mag);
  });
  // the team: stretched, or cropped
  T('The team', 30, 692, { size: 30, weight: 800, color: ink });
  const pk = fixK(st, 'photos'), wob = st.wideT != null && pk === 0 ? 0.12 * Math.sin(Math.min(st.wideT, 1.4) * 9) * (1 - clamp(st.wideT / 1.4)) : 0;
  both(pk, () => teamPhoto(24, 712, W - 48, 196, 2.1 + wob), () => teamPhoto(24, 712, W - 48, 196, 1.15));
  c.fillStyle = ink; c.fillRect(0, 944, W, 1500); circle(48, 998, 18, mag); for (let i = 0; i < 3; i++) fillRR(30, 1044 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
// a shoe repair shop whose page promises what nobody keeps: a chat that says online, the old address on the map, services it stopped years ago
function boot(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s);
  poly([-30, -110, 22, -110, 26, -20, 92, 0, 98, 30, -34, 30], col);
  fillRR(-36, 22, 136, 16, 6, '#2a211b'); fillRR(-30, -118, 54, 14, 6, '#5b3720');
  for (let i = 0; i < 4; i++) line(-14, -92 + i * 18, 12, -92 + i * 18, rgba('#ffffff', 0.55), 4);
  c.restore();
}
function siteCobbler(st, t, th) {
  const W = SITE.w, lea = '#7a4a2b', cream = '#fbf5ec', ink = '#2a211b', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, lea); navBars(W, '#c9bfb2');
  const g = c.createLinearGradient(0, 86, 0, 300); g.addColorStop(0, '#f3e2cc'); g.addColorStop(1, '#fbf1e4'); c.fillStyle = g; c.fillRect(0, 86, W, 214);
  T('Shoe repair', 30, 152, { size: 40, weight: 800, color: ink });
  for (let i = 0; i < 2; i++) fillRR(30, 176 + i * 24, [170, 130][i], 11, 5, rgba(ink, 0.3));
  fillRR(30, 236, 140, 44, 22, lea);
  boot(300, 262, 1.15, lea);
  // the chat: says online, nobody there; then a chat that answers
  c.fillStyle = cream; c.fillRect(0, 300, W, 250);
  card(24, 322, W - 48, 206, 18, '#ffffff', 0.1);
  fillRR(44, 342, 230, 46, 23, '#eef6f0'); circle(66, 365, 8, green); T('We are online!', 84, 374, { size: 23, weight: 800, color: ink });
  const wr = st.writeT != null ? clamp(st.writeT / 0.3) : (fixK(st, 'chat') > 0 ? 1 : 0);
  if (wr > 0) { c.save(); c.globalAlpha *= wr; c.translate((1 - wr) * 30, 0); fillRR(W - 220, 402, 172, 46, 18, lea); fillRR(W - 204, 420, 120, 10, 5, rgba('#ffffff', 0.8)); c.restore(); }
  both(fixK(st, 'chat'), () => {
    if (st.waitT == null || st.waitT <= 0) return;
    const a = clamp(st.waitT / 0.3); c.save(); c.globalAlpha *= a;
    ic('clock', 64, 488, 30, '#b5aa9b', 0.11); for (let i = 0; i < 3; i++) circle(98 + i * 22, 488, 5 + 3 * Math.max(0, Math.sin(st.waitT * 4 - i * 0.9)), '#b5aa9b');
    c.restore();
  }, (k) => {
    fillRR(44, 462, 200, 46, 18, '#eef6f0'); fillRR(60, 480, 150, 10, 5, rgba(ink, 0.45));
    circle(262, 485, 16, green); ic('check', 262, 485, 16, '#ffffff', 0.2);
  });
  // the map: the pin on the old address, then on the new one
  const mx = 24, my = 576, mw = W - 48, mh = 206;
  c.save(); rr(mx, my, mw, mh, 16); c.clip();
  c.fillStyle = '#efe9df'; c.fillRect(mx, my, mw, mh);
  c.fillStyle = '#cfe3c4'; c.fillRect(mx + 230, my + 20, 120, 70);
  [[0, 60, mw, 60], [0, 150, mw, 150], [110, 0, 110, mh], [260, 0, 260, mh]].forEach(([a, b, cc, d]) => line(mx + a, my + b, mx + cc, my + d, '#ffffff', 14));
  c.restore();
  const ak = fixK(st, 'address'), oldP = [mx + 110, my + 60], newP = [mx + 260, my + 150];
  const mv = st.movedT != null ? clamp(st.movedT / 0.4) : 0;
  if (mv > 0 && ak < 1) { c.save(); c.globalAlpha *= mv * (1 - ak); c.setLineDash([6, 10]); c.strokeStyle = lea; c.lineWidth = 4; c.beginPath(); c.moveTo(oldP[0] + 20, oldP[1] + 10); c.quadraticCurveTo(mx + 220, my + 50, newP[0] - 16, newP[1] - 20); c.stroke(); c.setLineDash([]); circle(newP[0], newP[1], 22, rgba(lea, 0.25)); ic('store', newP[0], newP[1], 24, lea, 0.12); c.restore(); }
  const px = lerp(oldP[0], newP[0], E.inOut(ak)), py = lerp(oldP[1], newP[1], E.inOut(ak)), pc = ak > 0.5 ? green : mix(lea, '#a39b8f', mv);
  c.save(); c.translate(px, py - 30); circle(0, 0, 22, pc); poly([-14, 10, 14, 10, 0, 32], pc); circle(0, 0, 8, '#ffffff'); c.restore();
  // one address, the same everywhere
  fillRR(24, 796, W - 48, 44, 14, cream); ic('pin', 50, 818, 22, ak > 0.5 ? green : lea, 0.13); fillRR(72, 812, 200, 11, 5, rgba(ink, 0.45));
  // the list: two services stopped years ago
  const lk = fixK(st, 'list'), gone = [2, 3];
  let y = 860;
  [['Shoe repair', 'wrench'], ['Boots', 'zip'], ['Key cutting', 'gear'], ['Engraving', 'pencil']].forEach(([lab, icn], i) => {
    const isGone = gone.includes(i), gk = isGone && st.goneT != null ? clamp((st.goneT - gone.indexOf(i) * 0.2) / 0.3) : 0;
    const hk = isGone ? 1 - E.inOut(lk) : 1;
    if (hk <= 0) return;
    c.save(); c.globalAlpha *= hk;
    fillRR(24, y, W - 48, 52 * hk, 14, isGone ? mix(cream, '#efebe4', gk) : cream);
    if (hk > 0.6) {
      circle(52, y + 26, 16, '#ffffff'); ic(icn, 52, y + 26, 20, isGone ? mix(lea, '#b5aa9b', gk) : lea, 0.13);
      T(lab, 80, y + 35, { size: 25, weight: 800, color: isGone ? mix(ink, '#a39b8f', gk) : ink });
      if (gk > 0) { line(78, y + 27, 78 + (TW(lab, 25, 800, 'InterUI') + 6) * gk, y + 27, th.accent, 4); const kk = spring(st.goneT - gone.indexOf(i) * 0.2, 2.4, 0.5); c.save(); c.translate(W - 56, y + 26); c.scale(kk, kk); circle(0, 0, 15, th.accent); ic('x', 0, 0, 14, '#ffffff', 0.2); c.restore(); }
    }
    c.restore();
    y += 62 * hk;
  });
  c.fillStyle = ink; c.fillRect(0, y + 20, W, 1500); circle(48, y + 74, 18, lea); for (let i = 0; i < 3; i++) fillRR(30, y + 120 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function cup(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 2; i++) { c.strokeStyle = rgba('#ffffff', 0.7); c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(-14 + i * 26, -70); c.bezierCurveTo(-26 + i * 26, -86, -2 + i * 26, -98, -14 + i * 26, -116); c.stroke(); }
  poly([-46, -54, 46, -54, 36, 20, -36, 20], col); c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(50, -24, 18, -Math.PI / 2, Math.PI / 2); c.stroke();
  c.fillStyle = '#ffffff'; c.beginPath(); c.ellipse(0, 26, 66, 12, 0, 0, TAU); c.fill();
  c.restore();
}
function siteCafe(st, t, th) {
  const W = SITE.w, br = '#7b4b33', cream = '#fbf5ee', ink = '#2a211b', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, br); navBars(W, '#c9bfb2');
  const g = c.createLinearGradient(0, 86, 0, 300); g.addColorStop(0, '#f6e3cf'); g.addColorStop(1, '#fcf1e6'); c.fillStyle = g; c.fillRect(0, 86, W, 214);
  T('Cafe', 30, 156, { size: 46, weight: 800, color: ink });
  for (let i = 0; i < 2; i++) fillRR(30, 180 + i * 24, [180, 130][i], 11, 5, rgba(ink, 0.3));
  fillRR(30, 240, 140, 42, 21, br);
  cup(318, 250, 1.2, '#d9895b');
  // the language switch: set to French
  const fr = st.frT != null ? clamp(st.frT / 0.3) : 0, lk = fixK(st, 'lang');
  fillRR(W - 132, 100, 104, 40, 20, '#ffffff'); c.strokeStyle = rgba(ink, 0.2); c.lineWidth = 2; rr(W - 132, 100, 104, 40, 20); c.stroke();
  fillRR(W - 132 + fr * 52, 100, 52, 40, 20, br);
  T('EN', W - 120, 128, { size: 20, weight: 800, color: fr > 0.5 ? rgba(ink, 0.5) : '#ffffff' });
  T('FR', W - 68, 128, { size: 20, weight: 800, color: fr > 0.5 ? '#ffffff' : rgba(ink, 0.5) });
  // the text: half of it still English after the switch, then all of it in French
  c.fillStyle = cream; c.fillRect(0, 300, W, 250);
  const L = [230, 330, 290, 350, 260, 310];
  L.forEach((lw, i) => {
    const eng = i % 2 === 1 && fr > 0, ek = eng ? fr * (1 - lk) : 0, ly = 330 + i * 34;
    fillRR(30, ly, lw, 12, 6, ek > 0 ? mix(rgba(ink, 0.4), '#c9a03a', ek) : rgba(ink, 0.4));
    if (ek > 0.05) { c.save(); c.globalAlpha *= ek; fillRR(30 + lw + 12, ly - 8, 40, 26, 8, '#f3dfa8'); T('EN', 30 + lw + 18, ly + 11, { size: 15, weight: 800, color: '#7a5c14' }); c.restore(); }
  });
  if (lk > 0) { const k = spring(lk * 0.8, 2.4, 0.5); c.save(); c.translate(W - 48, 516); c.scale(k, k); circle(0, 0, 16, green); ic('check', 0, 0, 16, '#ffffff', 0.2); c.restore(); }
  // the menu: what is in the soup, and in the muffins
  const ik = fixK(st, 'items');
  [['soup', 568], ['muffin', 720]].forEach(([it, iy], j) => {
    card(24, iy, W - 48, 136, 18, '#ffffff', 0.1);
    circle(84, iy + 68, 44, '#fbe9d8');
    if (it === 'soup') { poly([52, iy + 62, 116, iy + 62, 106, iy + 96, 62, iy + 96], '#c9744a'); c.fillStyle = '#e9b45a'; c.beginPath(); c.ellipse(84, iy + 62, 32, 8, 0, 0, TAU); c.fill(); }
    else { poly([60, iy + 74, 108, iy + 74, 102, iy + 104, 66, iy + 104], '#c9a37a'); c.fillStyle = '#8a5a3a'; c.beginPath(); c.ellipse(84, iy + 66, 30, 20, 0, 0, TAU); c.fill(); [[-12, -4], [8, -10], [14, 4]].forEach(([dx, dy]) => circle(84 + dx, iy + 66 + dy, 4, '#3a2418')); }
    fillRR(150, iy + 34, [150, 170][j], 14, 7, rgba(ink, 0.7)); fillRR(150, iy + 60, 110, 10, 5, rgba(ink, 0.3));
    const qT = j === 0 ? st.soupT : st.nutsT, qk = qT != null ? spring(qT + 0.1, 2.4, 0.5) : 0;
    both(ik, () => { if (qk > 0) { c.save(); c.translate(W - 64, iy + 46); c.scale(qk, qk); circle(0, 0, 22, th.accent); T('?', -7, 10, { size: 28, weight: 800, color: '#ffffff' }); c.restore(); } }, () => {
      [0, 1, 2].forEach((m) => { fillRR(150 + m * 72, iy + 86, 62, 26, 13, ['#eef6f0', '#fbefd9', '#e8f0fa'][m]); fillRR(162 + m * 72, iy + 96, 38, 6, 3, rgba(ink, 0.45)); });
      circle(W - 64, iy + 46, 16, green); ic('check', W - 64, iy + 46, 16, '#ffffff', 0.2);
    });
  });
  // the specials: sent away to another site, then on the page itself
  const sk = fixK(st, 'specials'), sy = 880;
  c.fillStyle = cream; c.fillRect(0, sy, W, 230);
  T("This week's specials", 30, sy + 46, { size: 26, weight: 800, color: ink });
  both(sk, () => {
    card(24, sy + 70, W - 48, 76, 16, '#ffffff', 0.1);
    T('see our Facebook page', 46, sy + 116, { size: 22, weight: 700, color: rgba(ink, 0.7) });
    c.save(); c.translate(W - 66, sy + 108); c.strokeStyle = rgba(ink, 0.6); c.lineWidth = 4; c.lineCap = 'round'; rr(-14, -10, 24, 24, 4); c.stroke(); line(-2, 2, 14, -14, rgba(ink, 0.6), 4); line(4, -14, 14, -14, rgba(ink, 0.6), 4); line(14, -14, 14, -4, rgba(ink, 0.6), 4); c.restore();
  }, () => {
    [0, 1, 2].forEach((m) => { const bx = 24 + m * 132; card(bx, sy + 66, 118, 128, 14, '#ffffff', 0.1); circle(bx + 59, sy + 112, 30, ['#f6dcc7', '#e9e2cf', '#f3e0d0'][m]); if (m === 1) cup(bx + 59, sy + 124, 0.42, '#d9895b'); else { c.fillStyle = m ? '#c9a37a' : '#d9a55b'; c.beginPath(); c.ellipse(bx + 59, sy + 112, 22, 14, 0, 0, TAU); c.fill(); } fillRR(bx + 22, sy + 160, 74, 10, 5, rgba(ink, 0.5)); });
  });
  c.fillStyle = ink; c.fillRect(0, sy + 230, W, 1500); circle(48, sy + 284, 18, br); for (let i = 0; i < 3; i++) fillRR(30, sy + 330 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function windowPane(x, y, w, h, col) {
  fillRR(x, y, w, h, 8, '#ffffff'); fillRR(x + 10, y + 10, w - 20, h - 20, 4, col);
  line(x + w / 2, y + 10, x + w / 2, y + h - 10, '#ffffff', 8); line(x + 10, y + h / 2, x + w - 10, y + h / 2, '#ffffff', 8);
}
function siteWindow(st, t, th) {
  const W = SITE.w, bl = '#2f6f9f', pale = '#f1f6fa', ink = '#1f2a33', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, bl); navBars(W, '#c4ccd3');
  const g = c.createLinearGradient(0, 86, 0, 300); g.addColorStop(0, '#dcebf6'); g.addColorStop(1, '#f1f7fb'); c.fillStyle = g; c.fillRect(0, 86, W, 214);
  T('Window', 30, 134, { size: 36, weight: 800, color: ink }); T('cleaning', 30, 172, { size: 36, weight: 800, color: ink });
  for (let i = 0; i < 2; i++) fillRR(30, 192 + i * 20, [170, 120][i], 11, 5, rgba(ink, 0.3));
  fillRR(30, 236, 140, 42, 21, bl);
  windowPane(256, 120, 146, 160, '#bcd7ea');
  c.save(); c.globalAlpha *= 0.75; c.strokeStyle = '#ffffff'; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(270, 250); c.quadraticCurveTo(320, 200, 390, 230); c.stroke(); c.restore();
  // the contact form: it thanks you, and the message goes to an inbox nobody opens
  c.fillStyle = pale; c.fillRect(0, 300, W, 260);
  card(24, 318, W - 48, 224, 18, '#ffffff', 0.1);
  for (let i = 0; i < 3; i++) { fillRR(44, 338 + i * 48, W - 88, 36, 10, '#eef2f5'); fillRR(58, 351 + i * 48, [90, 120, 150][i], 10, 5, rgba(ink, 0.3)); }
  const fk = fixK(st, 'form'), sent = st.sentT != null ? clamp(st.sentT / 0.3) : 0;
  fillRR(44, 486, 150, 40, 20, bl);
  if (sent > 0) {
    c.save(); c.globalAlpha *= sent; fillRR(24, 436, W - 48, 50, 14, '#e9f5ec'); circle(48, 461, 12, green); T('Thank you, we will be in touch.', 68, 469, { size: 19, weight: 800, color: ink }); c.restore();
  }
  both(fk, () => {
    const ik = st.inboxT != null ? clamp(st.inboxT / 0.4) : 0; if (ik <= 0) return;
    c.save(); c.globalAlpha *= ik;
    c.setLineDash([6, 8]); c.strokeStyle = rgba(ink, 0.35); c.lineWidth = 4; c.beginPath(); c.moveTo(210, 506); c.quadraticCurveTo(290, 540, 330, 506); c.stroke(); c.setLineDash([]);
    circle(358, 500, 26, '#e3e5e7'); ic('mail', 358, 500, 28, '#9aa0a6', 0.12);
    c.strokeStyle = rgba('#9aa0a6', 0.7); c.lineWidth = 2; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(378, 476); c.lineTo(392 + i * 4, 470 - i * 9); c.stroke(); }
    c.restore();
  }, () => {
    circle(358, 500, 26, '#e9f5ec'); ic('mail', 358, 500, 28, green, 0.12); circle(378, 482, 11, green); ic('check', 378, 482, 11, '#ffffff', 0.22);
  });
  // booking: a date picked, and nothing comes back; then a confirmation with the date and the time
  const bk = fixK(st, 'confirm'), by = 576;
  card(24, by, W - 48, 236, 18, '#ffffff', 0.1);
  for (let i = 0; i < 14; i++) { const gx = 48 + (i % 7) * 50, gy = by + 24 + Math.floor(i / 7) * 46; fillRR(gx, gy, 40, 36, 8, i === 9 ? bl : '#eef2f5'); }
  fillRR(44, by + 124, 150, 40, 20, bl);
  both(bk, () => {
    const nk = st.bookT != null ? clamp(st.bookT / 0.4) : 0; if (nk <= 0) return;
    c.save(); c.globalAlpha *= nk;
    fillRR(44, by + 180, W - 88, 40, 12, '#f3f4f6'); ic('clock', 70, by + 200, 24, '#9aa0a6', 0.11);
    for (let i = 0; i < 3; i++) circle(100 + i * 20, by + 200, 4 + 2.5 * Math.max(0, Math.sin(st.bookT * 4 - i * 0.9)), '#9aa0a6');
    const wk = st.workT != null ? spring(st.workT + 0.1, 2.4, 0.5) : 0;
    if (wk > 0) { c.save(); c.translate(W - 70, by + 200); c.scale(wk, wk); circle(0, 0, 20, th.accent); T('?', -6, 9, { size: 26, weight: 800, color: '#ffffff' }); c.restore(); }
    c.restore();
  }, () => {
    fillRR(44, by + 172, W - 88, 52, 14, '#e9f5ec'); circle(70, by + 198, 14, green); ic('check', 70, by + 198, 14, '#ffffff', 0.22);
    ic('calendar', 106, by + 198, 22, ink, 0.11); fillRR(124, by + 192, 70, 10, 5, rgba(ink, 0.55)); ic('clock', 220, by + 198, 22, ink, 0.11); fillRR(238, by + 192, 60, 10, 5, rgba(ink, 0.55));
  });
  // the email on the page: a free address with numbers in it, then one at the company's own name
  const ek = fixK(st, 'email'), ey = 832;
  fillRR(24, ey, W - 48, 56, 14, pale); ic('mail', 52, ey + 28, 24, bl, 0.12);
  both(ek, () => { fillRR(76, ey + 22, 120, 12, 6, rgba(ink, 0.45)); for (let i = 0; i < 4; i++) fillRR(204 + i * 18, ey + 18, 12, 20, 3, rgba(ink, 0.45)); fillRR(284, ey + 22, 80, 12, 6, rgba(ink, 0.3)); }, () => { fillRR(76, ey + 22, 110, 12, 6, rgba(ink, 0.55)); fillRR(194, ey + 22, 120, 12, 6, rgba(bl, 0.6)); circle(W - 52, ey + 28, 13, green); ic('check', W - 52, ey + 28, 13, '#ffffff', 0.22); });
  c.fillStyle = ink; c.fillRect(0, ey + 110, W, 1500); circle(48, ey + 164, 18, bl); for (let i = 0; i < 3; i++) fillRR(30, ey + 210 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function bedIcon(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-46, -30, 14, 52, 4, col); fillRR(-40, -2, 86, 20, 6, col); fillRR(-30, -14, 26, 14, 6, '#ffffff'); fillRR(-2, -12, 46, 12, 6, mix(col, '#ffffff', 0.5));
  fillRR(-40, 18, 8, 10, 2, col); fillRR(38, 18, 8, 10, 2, col);
  c.restore();
}
function tubIcon(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-44, -4, 88, 26, 12, col); fillRR(-40, 18, 8, 10, 2, col); fillRR(32, 18, 8, 10, 2, col);
  c.strokeStyle = col; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(-34, -4); c.lineTo(-34, -30); c.lineTo(-20, -30); c.stroke();
  [[-10, -16], [4, -22], [18, -14]].forEach(([dx, dy]) => circle(dx, dy, 5, mix(col, '#ffffff', 0.55)));
  c.restore();
}
function viewIcon(x, y, w, h) {
  fillRR(x, y, w, h, 6, '#ffffff'); c.save(); rr(x + 8, y + 8, w - 16, h - 16, 4); c.clip();
  c.fillStyle = '#cfe6f2'; c.fillRect(x, y, w, h);
  c.fillStyle = '#8fbf7a'; c.beginPath(); c.moveTo(x, y + h * 0.75); c.quadraticCurveTo(x + w * 0.3, y + h * 0.35, x + w * 0.6, y + h * 0.7); c.quadraticCurveTo(x + w * 0.8, y + h * 0.5, x + w, y + h * 0.62); c.lineTo(x + w, y + h); c.lineTo(x, y + h); c.fill();
  circle(x + w * 0.75, y + h * 0.3, 10, '#f2c14e'); c.restore();
  line(x + w / 2, y + 8, x + w / 2, y + h - 8, '#ffffff', 5);
}
function gardenTile(x, y, w, h, i) {
  fillRR(x, y, w, h, 10, '#dcebd2'); c.save(); rr(x, y, w, h, 10); c.clip();
  c.fillStyle = '#9ccc86'; c.fillRect(x, y + h * 0.62, w, h);
  [[0.2, 0.55, 26], [0.5, 0.48, 32], [0.8, 0.56, 24]].forEach(([fx, fy, r], j) => { circle(x + w * fx, y + h * fy, r, j % 2 ? '#5f9e57' : '#6fae62'); });
  [[0.15, 0.8], [0.35, 0.86], [0.62, 0.78], [0.86, 0.84]].forEach(([fx, fy], j) => circle(x + w * fx + i * 3, y + h * fy, 5, ['#e86a6a', '#f2c14e', '#e8a0c8', '#ffffff'][(j + i) % 4]));
  c.restore();
}
function siteInn(st, t, th) {
  const W = SITE.w, gr = '#3d7a5a', pale = '#f4f7f1', ink = '#22302a', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, gr); navBars(W, '#c4cdc6');
  const g = c.createLinearGradient(0, 86, 0, 300); g.addColorStop(0, '#e4efe0'); g.addColorStop(1, '#f6faf3'); c.fillStyle = g; c.fillRect(0, 86, W, 214);
  T('Bed and', 30, 134, { size: 36, weight: 800, color: ink }); T('breakfast', 30, 172, { size: 36, weight: 800, color: ink });
  for (let i = 0; i < 2; i++) fillRR(30, 192 + i * 20, [170, 120][i], 11, 5, rgba(ink, 0.3));
  fillRR(30, 236, 140, 42, 21, gr);
  c.save(); c.beginPath(); rr(250, 110, 156, 168, 16); c.clip(); c.fillStyle = '#d7ebf3'; c.fillRect(250, 110, 156, 168);
  circle(372, 150, 16, '#f2c14e'); c.fillStyle = '#9ccc86'; c.beginPath(); c.moveTo(250, 240); c.quadraticCurveTo(300, 180, 350, 230); c.quadraticCurveTo(380, 205, 406, 220); c.lineTo(406, 278); c.lineTo(250, 278); c.fill();
  poly([290, 236, 330, 206, 370, 236], '#c9744a'); fillRR(298, 234, 64, 40, 2, '#f3e6d0'); fillRR(322, 250, 16, 24, 2, '#8a5a3a'); c.restore();
  // the photos: all garden, then one for each room
  c.fillStyle = pale; c.fillRect(0, 300, W, 270);
  fillRR(30, 322, 120, 12, 6, rgba(ink, 0.45));
  const rk = fixK(st, 'rooms');
  const tiles = [[24, 350], [219, 350], [24, 458], [219, 458]];
  tiles.forEach(([x, y], i) => {
    both(rk, () => gardenTile(x, y, 187, 98, i), () => {
      if (i === 0) { fillRR(x, y, 187, 98, 10, '#f3ece2'); bedIcon(x + 94, y + 54, 1.1, '#8a6a52'); }
      else if (i === 1) { fillRR(x, y, 187, 98, 10, '#e9f1f5'); tubIcon(x + 94, y + 58, 1.05, '#6f93a8'); }
      else if (i === 2) { fillRR(x, y, 187, 98, 10, '#f3ece2'); viewIcon(x + 48, y + 12, 92, 74); }
      else gardenTile(x, y, 187, 98, i);
    });
  });
  if (rk > 0) { const k = spring(rk * 0.8, 2.4, 0.5); c.save(); c.translate(W - 40, 330); c.scale(k, k); circle(0, 0, 16, green); ic('check', 0, 0, 16, '#ffffff', 0.2); c.restore(); }
  // availability: an email and a wait, then open dates to book, and the cancellation rule beside the button
  const dk = fixK(st, 'dates'), ck = fixK(st, 'cancel'), by = 590;
  card(24, by, W - 48, 226, 18, '#ffffff', 0.1);
  both(dk, () => {
    fillRR(44, by + 24, 236, 46, 23, gr); T('Check availability', 62, by + 54, { size: 20, weight: 800, color: '#ffffff' });
    const mk = st.mailT != null ? clamp(st.mailT / 0.4) : 0;
    if (mk > 0) {
      c.save(); c.globalAlpha *= mk; fillRR(44, by + 90, W - 88, 52, 14, '#f3f4f6'); ic('mail', 74, by + 116, 26, '#9aa0a6', 0.12);
      for (let i = 0; i < 2; i++) fillRR(104, by + 104 + i * 16, [180, 120][i], 9, 4, rgba(ink, 0.25)); c.restore();
    }
    const wk = st.waitT != null ? clamp(st.waitT / 0.4) : 0;
    if (wk > 0) {
      c.save(); c.globalAlpha *= wk; fillRR(44, by + 156, W - 88, 46, 14, '#f3f4f6'); ic('clock', 72, by + 179, 24, '#9aa0a6', 0.11);
      for (let i = 0; i < 3; i++) circle(104 + i * 22, by + 179, 4 + 2.5 * Math.max(0, Math.sin(st.waitT * 4 - i * 0.9)), '#9aa0a6');
      c.restore();
    }
  }, () => {
    for (let i = 0; i < 14; i++) { const gx = 48 + (i % 7) * 50, gy = by + 22 + Math.floor(i / 7) * 46, open = [1, 2, 4, 8, 9, 12].includes(i); fillRR(gx, gy, 40, 36, 8, open ? '#e3f1e6' : '#f1f2f3'); if (open) circle(gx + 20, gy + 18, 6, green); }
    fillRR(44, by + 128, 110, 44, 22, gr); T('Book', 72, by + 157, { size: 20, weight: 800, color: '#ffffff' });
    both(ck, () => {
      const qk = st.cancelT != null ? spring(st.cancelT, 2.4, 0.5) : 0;
      if (qk > 0) { c.save(); c.translate(196, by + 150); c.scale(qk, qk); circle(0, 0, 22, th.accent); T('?', -7, 10, { size: 28, weight: 800, color: '#ffffff' }); c.restore(); }
    }, () => {
      circle(184, by + 150, 12, green); ic('check', 184, by + 150, 12, '#ffffff', 0.22); fillRR(204, by + 145, 160, 10, 5, rgba(ink, 0.45));
    });
  });
  c.fillStyle = ink; c.fillRect(0, by + 246, W, 1500); circle(48, by + 300, 18, gr); for (let i = 0; i < 3; i++) fillRR(30, by + 346 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function siteDeck(st, t, th) {
  const W = SITE.w, wd = '#8a5a34', pale = '#f7f3ee', ink = '#2b241e', green = '#2f8f4e', blue = '#1a56c4';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, wd); navBars(W, '#cfc6bc');
  // how the page shows up in a search: its title says Home, then what it does and where
  c.fillStyle = '#f3f4f6'; c.fillRect(0, 86, W, 214);
  fillRR(24, 102, W - 48, 36, 18, '#ffffff'); ic('search', 46, 120, 20, '#9aa0a6', 0.12); fillRR(64, 115, 120, 10, 5, rgba(ink, 0.2));
  card(24, 152, W - 48, 134, 16, '#ffffff', 0.08);
  const tk = fixK(st, 'title');
  fillRR(44, 170, 150, 9, 4, rgba(green, 0.6));
  both(tk, () => T('Home', 44, 214, { size: 28, weight: 700, color: blue }), () => T('Decks and fences', 44, 214, { size: 28, weight: 700, color: blue }));
  for (let i = 0; i < 2; i++) fillRR(44, 234 + i * 18, [300, 220][i], 9, 4, rgba(ink, 0.25));
  // the website itself
  const g = c.createLinearGradient(0, 300, 0, 480); g.addColorStop(0, '#f1e6d8'); g.addColorStop(1, '#f8f1e8'); c.fillStyle = g; c.fillRect(0, 300, W, 180);
  T('Deck', 30, 352, { size: 36, weight: 800, color: ink }); T('builder', 30, 390, { size: 36, weight: 800, color: ink });
  fillRR(30, 414, 140, 40, 20, wd);
  c.save(); rr(232, 318, 176, 146, 14); c.clip(); c.fillStyle = '#cfe6f2'; c.fillRect(232, 318, 176, 146);
  for (let i = 0; i < 5; i++) { c.fillStyle = i % 2 ? '#b07a4a' : '#a06c3e'; c.fillRect(232, 400 + i * 13, 176, 12); }
  for (let i = 0; i < 6; i++) fillRR(244 + i * 30, 352, 7, 48, 2, '#8a5a34'); fillRR(238, 348, 166, 8, 3, '#8a5a34');
  c.restore();
  // the towns: written inside a picture, then as words on the page
  const wk = fixK(st, 'towns');
  c.fillStyle = pale; c.fillRect(0, 480, W, 180);
  both(wk, () => {
    c.save(); rr(24, 500, W - 48, 140, 16); c.clip();
    const bg = c.createLinearGradient(24, 500, W - 24, 640); bg.addColorStop(0, '#c9a77c'); bg.addColorStop(1, '#8f6a45'); c.fillStyle = bg; c.fillRect(24, 500, W - 48, 140);
    c.strokeStyle = rgba('#ffffff', 0.85); c.lineWidth = 5; c.lineCap = 'round';
    for (let r = 0; r < 3; r++) { c.beginPath(); for (let x = 0; x <= 200; x += 6) { const yy = 540 + r * 34 + Math.sin(x * 0.18 + r) * 5; x ? c.lineTo(90 + x, yy) : c.moveTo(90 + x, yy); } c.stroke(); }
    ic('pin', 56, 572, 30, '#ffffff', 0.1);
    const sk = st.picT != null ? clamp(st.picT / 0.4) : 0;
    if (sk > 0) { c.save(); c.globalAlpha *= sk; ic('eyeoff', W - 66, 530, 30, '#ffffff', 0.1); c.restore(); }
    c.restore();
  }, () => {
    fillRR(30, 506, 150, 12, 6, rgba(ink, 0.45));
    [[30, 540, 110], [152, 540, 130], [294, 540, 100], [30, 590, 140], [182, 590, 96]].forEach(([x, y, w]) => { fillRR(x, y, w, 36, 18, '#ffffff'); ic('pin', x + 18, y + 18, 16, wd, 0.12); fillRR(x + 34, y + 13, w - 48, 10, 5, rgba(ink, 0.5)); });
  });
  // the services: one long paragraph, then one short page for each
  const vk = fixK(st, 'services');
  both(vk, () => {
    fillRR(30, 684, 160, 14, 7, rgba(ink, 0.55));
    const L = [360, 340, 368, 330, 356, 344, 362, 300, 352, 338, 364, 220];
    L.forEach((lw, i) => fillRR(30, 714 + i * 18, lw, 9, 4, rgba(ink, 0.3)));
  }, () => {
    [['plank', 0], ['wrench', 1], ['house', 2], ['brush', 3]].forEach(([icn, i]) => {
      const x = 24 + (i % 2) * 195, y = 680 + Math.floor(i / 2) * 116;
      card(x, y, 187, 104, 14, '#ffffff', 0.1); circle(x + 44, y + 52, 26, '#f3e6d6'); ic(icn, x + 44, y + 52, 26, wd, 0.11);
      fillRR(x + 82, y + 38, 80, 11, 5, rgba(ink, 0.55)); fillRR(x + 82, y + 58, 60, 9, 4, rgba(ink, 0.25));
      circle(x + 170, y + 18, 9, green);
    });
  });
  c.fillStyle = ink; c.fillRect(0, 930, W, 1500); circle(48, 984, 18, wd); for (let i = 0; i < 3; i++) fillRR(30, 1030 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function poinsettia(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 7; i++) { const a = (i - 3) * 0.48; c.save(); c.rotate(a); c.fillStyle = i % 2 ? '#c62f3a' : '#e04550'; c.beginPath(); c.ellipse(0, -28, 11, 28, 0, 0, TAU); c.fill(); c.restore(); }
  circle(0, -2, 7, '#f2c14e');
  poly([-24, 8, 24, 8, 18, 44, -18, 44], '#c9744a');
  c.restore();
}
function gcWreath(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.strokeStyle = '#3f7d54'; c.lineWidth = 16; c.beginPath(); c.arc(0, 0, 34, 0, TAU); c.stroke();
  for (let i = 0; i < 8; i++) { const a = i * TAU / 8; circle(Math.cos(a) * 34, Math.sin(a) * 34, 5, i % 2 ? '#e04550' : '#5f9e57'); }
  poly([-14, 30, 0, 40, -6, 54], '#c62f3a'); poly([14, 30, 0, 40, 6, 54], '#c62f3a'); circle(0, 38, 7, '#e04550');
  c.restore();
}
function firTree(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-6, 20, 12, 22, 3, '#8a5a3a');
  [[-62, 12, 0, -24], [-48, -14, 0, -46], [-34, -36, 0, -64]].forEach(([l, b, cx2, top]) => poly([l, b + 12, cx2, top, -l, b + 12], '#2f6b46'));
  c.restore();
}
function bulbFlower(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  line(0, 40, 0, -20, '#5f9e57', 6); line(0, 20, -16, -4, '#5f9e57', 5);
  [[-18, -30], [16, -34], [0, -50]].forEach(([dx, dy]) => { circle(dx, dy, 14, '#e86a6a'); circle(dx, dy, 5, '#f7d36b'); });
  poly([-18, 40, 18, 40, 14, 62, -14, 62], '#d8c3a0');
  c.restore();
}
function siteGarden(st, t, th) {
  const W = SITE.w, gr = '#2f6b46', pale = '#f3f7f0', ink = '#1f2d24', green = '#2f8f4e', red = '#d64545';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, gr); navBars(W, '#c4cdc6');
  const g = c.createLinearGradient(0, 86, 0, 340); g.addColorStop(0, '#e2eedd'); g.addColorStop(1, '#f5f9f2'); c.fillStyle = g; c.fillRect(0, 86, W, 254);
  T('Garden', 30, 132, { size: 36, weight: 800, color: ink }); T('centre', 30, 170, { size: 36, weight: 800, color: ink });
  firTree(330, 150, 0.9); poinsettia(380, 150, 0.55);
  // the first screen: fourteen buttons, then two
  const bk = fixK(st, 'buttons');
  both(bk, () => {
    const cols = ['#2f6b46', '#e04550', '#f2c14e', '#6f8fa8', '#8aa86f', '#c9744a', '#a77bb5'];
    let px = 24, py = 196; const ws = [96, 70, 110, 80, 64, 120, 88, 74, 100, 66, 92, 84, 112, 70];
    ws.forEach((bw, i) => { if (px + bw > W - 24) { px = 24; py += 36; } fillRR(px, py, bw, 28, 14, cols[i % cols.length]); fillRR(px + 12, py + 11, bw - 24, 6, 3, rgba('#ffffff', 0.7)); px += bw + 8; });
    const qk = st.tapT != null ? spring(st.tapT, 2.4, 0.5) : 0;
    if (qk > 0) { c.save(); c.translate(W - 50, 214); c.scale(qk, qk); circle(0, 0, 22, th.accent); T('?', -7, 10, { size: 28, weight: 800, color: '#ffffff' }); c.restore(); }
  }, () => {
    fillRR(24, 204, W - 48, 54, 27, gr); T('Hours and directions', W / 2, 239, { size: 22, weight: 800, color: '#ffffff', align: 'center' });
    c.strokeStyle = gr; c.lineWidth = 3; rr(24, 270, W - 48, 54, 27); c.stroke(); T('What is in stock', W / 2, 305, { size: 22, weight: 800, color: gr, align: 'center' });
  });
  // hours: no word about the holidays, then the holiday hours on top
  const hk = fixK(st, 'hours'), hy = 352;
  card(24, hy, W - 48, 128, 16, '#ffffff', 0.1);
  both(hk, () => {
    ic('clock', 54, hy + 34, 24, gr, 0.12); T('Hours', 78, hy + 43, { size: 24, weight: 800, color: ink });
    for (let i = 0; i < 2; i++) { fillRR(44, hy + 70 + i * 26, 110, 10, 5, rgba(ink, 0.3)); fillRR(W - 154, hy + 70 + i * 26, 110, 10, 5, rgba(ink, 0.3)); }
    const qk = st.shutT != null ? spring(st.shutT, 2.4, 0.5) : 0;
    if (qk > 0) { c.save(); c.translate(W - 60, hy + 34); c.scale(qk, qk); circle(0, 0, 22, th.accent); T('?', -7, 10, { size: 28, weight: 800, color: '#ffffff' }); c.restore(); }
  }, () => {
    fillRR(24, hy, W - 48, 50, 16, red); c.fillStyle = red; c.fillRect(24, hy + 34, W - 48, 16);
    T('Holiday hours', 44, hy + 34, { size: 24, weight: 800, color: '#ffffff' });
    [['Dec 25', 0], ['Dec 26', 1]].forEach(([d, i]) => { T(d, 44, hy + 84 + i * 30, { size: 20, weight: 700, color: ink }); T('Closed', W - 44, hy + 84 + i * 30, { size: 20, weight: 700, color: red, align: 'right' }); });
  });
  // in stock: the poinsettias still listed, then marked sold out
  const sk = fixK(st, 'stock'), sy = 500;
  c.fillStyle = pale; c.fillRect(0, sy - 12, W, 300);
  [[24, sy], [219, sy], [24, sy + 140], [219, sy + 140]].forEach(([x, y], i) => {
    card(x, y, 187, 128, 14, '#ffffff', 0.08);
    if (i === 0) poinsettia(x + 94, y + 50, 0.9);
    else if (i === 1) gcWreath(x + 94, y + 54, 0.8);
    else if (i === 2) firTree(x + 94, y + 74, 0.75);
    else bulbFlower(x + 94, y + 54, 0.8);
    if (i === 0) T('Poinsettias', x + 94, y + 118, { size: 18, weight: 700, color: ink, align: 'center' });
    else fillRR(x + 54, y + 108, 80, 10, 5, rgba(ink, 0.35));
    if (i === 0 && sk > 0) {
      c.save(); c.globalAlpha *= sk; fillRR(x, y, 187, 128, 14, rgba('#ffffff', 0.62));
      fillRR(x + 24, y + 42, 139, 40, 20, ink); T('Sold out', x + 94, y + 70, { size: 20, weight: 800, color: '#ffffff', align: 'center' }); c.restore();
    }
  });
  const qk = st.soldT != null && sk === 0 ? spring(st.soldT, 2.4, 0.5) : 0;
  if (qk > 0) { c.save(); c.translate(190, sy + 20); c.scale(qk, qk); circle(0, 0, 22, th.accent); T('?', -7, 10, { size: 28, weight: 800, color: '#ffffff' }); c.restore(); }
  c.fillStyle = ink; c.fillRect(0, 796, W, 1500); circle(48, 850, 18, gr); for (let i = 0; i < 3; i++) fillRR(30, 896 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
}
function keysArt(x, y, w, h) {
  fillRR(x, y, w, h, 10, '#2a2236'); const n = 7, kw = (w - 16) / n;
  for (let i = 0; i < n; i++) fillRR(x + 8 + i * kw, y + 8, kw - 3, h - 16, 3, '#ffffff');
  [0, 1, 3, 4, 5].forEach((i) => fillRR(x + 8 + (i + 1) * kw - kw * 0.3, y + 8, kw * 0.55, (h - 16) * 0.6, 2, '#2a2236'));
}
function guitarArt(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = col; c.beginPath(); c.ellipse(0, 20, 26, 24, 0, 0, TAU); c.fill(); c.beginPath(); c.ellipse(0, -10, 19, 18, 0, 0, TAU); c.fill();
  circle(0, 12, 8, '#2a2236'); fillRR(-4, -70, 8, 60, 3, '#6b4a2e'); fillRR(-7, -84, 14, 16, 3, '#6b4a2e');
  c.restore();
}
function drumArt(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(-34, -10, 68, 40, 6, col); c.fillStyle = '#f4f1ea'; c.beginPath(); c.ellipse(0, -10, 34, 10, 0, 0, TAU); c.fill();
  line(-30, -36, 6, -14, '#6b4a2e', 5); line(30, -36, -6, -14, '#6b4a2e', 5);
  c.restore();
}
function siteMusic(st, t, th) {
  const W = SITE.w, pr = '#5a3d8a', pale = '#f5f1fa', ink = '#251d33', green = '#2f8f4e';
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  circle(36, 43, 18, pr); navBars(W, '#cdc4d8');
  const g = c.createLinearGradient(0, 86, 0, 330); g.addColorStop(0, '#ece4f6'); g.addColorStop(1, '#faf7fd'); c.fillStyle = g; c.fillRect(0, 86, W, 244);
  T('Music', 30, 134, { size: 36, weight: 800, color: ink }); T('school', 30, 172, { size: 36, weight: 800, color: ink });
  keysArt(236, 112, 170, 110);
  fillRR(30, 200, 190, 46, 23, pr); T('Book a trial', 125, 230, { size: 20, weight: 800, color: '#ffffff', align: 'center' });
  for (let i = 0; i < 2; i++) fillRR(30, 270 + i * 20, [240, 180][i], 10, 5, rgba(ink, 0.25));
  // lessons: a price, then the price with its length and what is included
  const pk = fixK(st, 'price'), ly = 350;
  card(24, ly, W - 48, 156, 16, '#ffffff', 0.1);
  T('Lessons', 44, ly + 42, { size: 24, weight: 800, color: ink });
  T('$30', 44, ly + 100, { size: 46, weight: 800, color: pr });
  both(pk, () => {
    fillRR(44, ly + 124, 150, 10, 5, rgba(ink, 0.2));
    const qk = st.lenT != null ? spring(st.lenT, 2.4, 0.5) : 0;
    if (qk > 0) { c.save(); c.translate(200, ly + 84); c.scale(qk, qk); circle(0, 0, 24, th.accent); T('?', -8, 11, { size: 30, weight: 800, color: '#ffffff' }); c.restore(); }
  }, () => {
    fillRR(150, ly + 64, 170, 44, 22, pale); ic('clock', 176, ly + 86, 20, pr, 0.13); T('Half an hour', 196, ly + 93, { size: 19, weight: 700, color: ink });
    [0, 1].forEach((i) => { circle(54 + i * 160, ly + 130, 10, green); ic('check', 54 + i * 160, ly + 130, 10, '#ffffff', 0.24); fillRR(72 + i * 160, ly + 125, 110, 10, 5, rgba(ink, 0.4)); });
  });
  // the first lesson: nothing for a first timer, then what to bring, where to park, how long it lasts
  const fk = fixK(st, 'first'), fy = 526;
  c.fillStyle = pale; c.fillRect(0, fy - 6, W, 262);
  both(fk, () => {
    [[24, guitarArt, '#c9744a'], [155, drumArt, '#6f8fa8'], [286, guitarArt, '#8aa86f']].forEach(([x, art, col], i) => {
      card(x, fy + 16, 120, 150, 14, '#ffffff', 0.08); art(x + 60, fy + 100, 0.9, col);
    });
    for (let i = 0; i < 2; i++) fillRR(24, fy + 190 + i * 22, [300, 220][i], 10, 5, rgba(ink, 0.25));
    const qk = st.bringT != null ? spring(st.bringT, 2.4, 0.5) : 0;
    if (qk > 0) { c.save(); c.translate(W - 50, fy + 30); c.scale(qk, qk); circle(0, 0, 24, th.accent); T('?', -8, 11, { size: 30, weight: 800, color: '#ffffff' }); c.restore(); }
  }, () => {
    card(24, fy + 12, W - 48, 232, 16, '#ffffff', 0.1);
    T('The first lesson', 44, fy + 52, { size: 24, weight: 800, color: ink });
    [['bag', 'What to bring'], ['car', 'Where to park'], ['clock', 'How long it lasts']].forEach(([icn, txt], i) => {
      const ry = fy + 76 + i * 54; fillRR(40, ry, W - 80, 44, 14, pale); circle(66, ry + 22, 16, pr); ic(icn, 66, ry + 22, 16, '#ffffff', 0.13);
      T(txt, 94, ry + 29, { size: 20, weight: 700, color: ink });
    });
  });
  c.fillStyle = ink; c.fillRect(0, 800, W, 1500); circle(48, 854, 18, pr); for (let i = 0; i < 3; i++) fillRR(30, 900 + i * 30, [220, 170, 250][i], 12, 6, rgba('#ffffff', 0.35));
  // booking a trial: a sheet under another company's look, then the school's own booking page
  const bk = fixK(st, 'booking');
  const ok = st.openT != null ? E.inOut(clamp(st.openT / 0.6)) : (bk > 0 ? 1 : 0);
  if (ok > 0) {
    const sy = lerp(880, 120, ok);
    c.save(); c.globalAlpha *= 0.35 * ok; c.fillStyle = '#000000'; c.fillRect(0, 0, W, 1000); c.restore();
    fillRR(0, sy, W, 900, 30, '#ffffff');
    both(bk, () => {
      fillRR(0, sy, W, 90, 30, '#0f766e'); c.fillStyle = '#0f766e'; c.fillRect(0, sy + 60, W, 30);
      fillRR(30, sy + 26, 38, 38, 8, '#f2c14e'); fillRR(84, sy + 34, 120, 12, 6, rgba('#ffffff', 0.85)); fillRR(84, sy + 54, 80, 9, 4, rgba('#ffffff', 0.5));
      for (let i = 0; i < 9; i++) fillRR(30 + (i % 3) * 126, sy + 120 + Math.floor(i / 3) * 62, 114, 50, 10, '#eef4f3');
      const qk = st.scamT != null ? spring(st.scamT, 2.4, 0.5) : 0;
      if (qk > 0) { c.save(); c.translate(W - 56, sy + 45); c.scale(qk, qk); circle(0, 0, 26, th.accent); ic('warn', 0, -2, 28, '#ffffff', 0.12); c.restore(); }
    }, () => {
      fillRR(0, sy, W, 90, 30, pr); c.fillStyle = pr; c.fillRect(0, sy + 60, W, 30);
      circle(50, sy + 45, 19, '#ffffff'); circle(50, sy + 45, 12, pr);
      T('Book a trial', 84, sy + 54, { size: 24, weight: 800, color: '#ffffff' });
      for (let i = 0; i < 9; i++) { const open = [1, 3, 4, 7].includes(i), gx = 30 + (i % 3) * 126, gy = sy + 120 + Math.floor(i / 3) * 62; fillRR(gx, gy, 114, 50, 10, open ? '#ece4f6' : '#f3f3f5'); if (open) circle(gx + 57, gy + 25, 7, pr); }
      circle(54, sy + 340, 14, green); ic('check', 54, sy + 340, 14, '#ffffff', 0.22); fillRR(78, sy + 334, 180, 11, 5, rgba(ink, 0.45));
    });
  }
}
function site(st, t, th) {
  if (st.trade === 'garden') return siteGarden(st, t, th);
  if (st.trade === 'music') return siteMusic(st, t, th);
  if (st.trade === 'inn') return siteInn(st, t, th);
  if (st.trade === 'deck') return siteDeck(st, t, th);
  if (st.trade === 'cafe') return siteCafe(st, t, th);
  if (st.trade === 'window') return siteWindow(st, t, th);
  if (st.trade === 'print') return sitePrint(st, t, th);
  if (st.trade === 'cobbler') return siteCobbler(st, t, th);
  if (st.trade === 'kennel') return siteKennel(st, t, th);
  if (st.trade === 'books') return siteBooks(st, t, th);
  if (st.trade === 'dance') return siteDance(st, t, th);
  if (st.trade === 'roofer') return siteRoofer(st, t, th);
  if (st.trade === 'garage') return siteGarage(st, t, th);
  if (st.trade === 'groomer') return siteGroomer(st, t, th);
  if (st.trade === 'electrician') return siteElectric(st, t, th);
  if (st.trade === 'mover') return siteMover(st, t, th);
  if (st.trade === 'bakery') return siteBakery(st, t, th);
  if (st.trade === 'salon') return siteSalon(st, t, th);
  if (st.trade === 'bike') return siteBike(st, t, th);
  if (st.trade === 'plumber') return sitePlumber(st, t, th);
  if (st.trade === 'photo') return sitePhoto(st, t, th);
  const W = SITE.w;
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, 2400);
  // header
  if (st.button) {
    fillRR(0, 0, W, 86, 0, '#ffffff');
    circle(36, 43, 18, '#2f7a2a');
    const bk = st.buttonK ?? 1;
    c.save(); c.globalAlpha *= bk; c.translate(W / 2 + 20, 43); c.scale(lerp(0.6, 1, E.outBack(bk)), lerp(0.6, 1, E.outBack(bk)));
    fillRR(-150, -30, 300, 60, 30, th.ok);
    ic('phone', -106, 0, 26, '#0b2a14', 0.11);
    T(st.button, 12, 11, { size: 28, weight: 700, color: '#0b2a14', align: 'center' });
    c.restore();
  } else {
    circle(36, 43, 18, '#2f7a2a');
    for (let i = 0; i < 4; i++) fillRR(80 + i * 46, 38, 34, 8, 4, '#9aa3ad');
    // the phone number as a picture: a soft pixel block, not text
    fillRR(W - 150, 26, 130, 34, 6, '#dfe5ea');
    for (let i = 0; i < 9; i++) fillRR(W - 140 + i * 13, 36, 9, 14, 2, '#8b949e');
  }
  // hero
  const hy = 86, hh = 400;
  if (st.photo) {
    lawn(0, hy, W, hh, t);
    if (st.photoK != null && st.photoK < 1) { c.fillStyle = rgba('#ffffff', 1 - st.photoK); c.fillRect(0, hy, W, hh); }
  } else {
    c.fillStyle = '#1b222b'; c.fillRect(0, hy, W, hh);
    const sp = t * 5;
    for (let i = 0; i < 10; i++) { const a = sp + i * TAU / 10; circle(W / 2 + Math.cos(a) * 34, hy + hh / 2 + Math.sin(a) * 34, 6, rgba('#ffffff', 0.15 + 0.08 * ((i + Math.floor(sp * 10 / TAU)) % 10))); }
    fillRR(30, hy + hh - 30, W - 60, 8, 4, rgba('#ffffff', 0.15));
    fillRR(30, hy + hh - 30, (W - 60) * (0.08 + 0.05 * Math.sin(t * 0.4)), 8, 4, rgba('#ffffff', 0.5));
  }
  // intro lines
  [W - 60, W - 110, W - 170].forEach((w, i) => fillRR(30, 520 + i * 34, w, 16, 8, '#c9d0d7'));
  // form
  const fy = 650;
  if (st.short) {
    st.short.forEach((lab, i) => {
      const k = st.shortK != null ? E.out(clamp(st.shortK * 3 - i)) : 1;
      c.save(); c.globalAlpha *= k;
      T(lab, 30, fy + 30 + i * 112, { size: 26, weight: 600, color: '#3a434d' });
      fillRR(30, fy + 46 + i * 112, W - 60, 52, 12, '#f1f4f7');
      c.restore();
    });
    fillRR(30, fy + 46 + 3 * 112, W - 60, 64, 32, th.ok);
    T('Book', W / 2, fy + 46 + 3 * 112 + 42, { size: 30, weight: 700, color: '#0b2a14', align: 'center' });
  } else {
    for (let i = 0; i < 12; i++) {
      const lab = st.labels && st.labels[i];
      if (lab) T(lab, 30, fy + 28 + i * 100, { size: 24, weight: 600, color: '#3a434d' });
      else fillRR(30, fy + 14 + i * 100, 90 + (i * 37) % 120, 14, 7, '#c9d0d7');
      fillRR(30, fy + 40 + i * 100, W - 60, 46, 10, '#f1f4f7');
    }
  }
}
function marker(kind, box, k, col) {
  if (k <= 0) return;
  c.save(); c.strokeStyle = col; c.lineWidth = 9; c.lineCap = 'round'; c.lineJoin = 'round';
  const [x, y, w, h] = box;
  if (kind === 'circle') {
    c.beginPath();
    const n = 40, end = Math.floor(n * 1.15 * clamp(k));
    for (let i = 0; i <= end; i++) { const a = -2.2 + i / n * TAU; const r = 1 + Math.sin(i * 0.7) * 0.03; c.lineTo(x + w / 2 + Math.cos(a) * (w / 2 + 18) * r, y + h / 2 + Math.sin(a) * (h / 2 + 16) * r); }
    c.stroke();
  } else if (kind === 'x') {
    const k1 = clamp(k * 2), k2 = clamp(k * 2 - 1);
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + w * k1, y + h * k1); c.stroke();
    if (k2 > 0) { c.beginPath(); c.moveTo(x + w, y); c.lineTo(x + w - w * k2, y + h * k2); c.stroke(); }
  } else if (kind === 'under') { const ks = clamp(k); c.beginPath(); c.moveTo(x, y + h); c.quadraticCurveTo(x + w * ks * 0.5, y + h + 7, x + w * ks, y + h - 3); c.stroke();
  } else if (kind === 'strike') { const ks = clamp(k); c.beginPath(); c.moveTo(x, y + h / 2); c.lineTo(x + w * ks, y + h / 2 - 4 * ks); c.stroke(); }
  c.restore();
}
K.site = (s, T0, t, th) => {
  const v0 = s.view || [1, 430], v1 = s.view2 || v0;
  const vk = s.zoom != null ? E.inOut(clamp((t - s.zoom) / 0.9)) : 0;
  const sc = lerp(v0[0], v1[0], vk), fy = lerp(v0[1], v1[1], vk);
  const cx = CX, cy = 830;
  const st = Object.assign({}, s.state);
  if (s.fixAt != null) {
    const fk = clamp((t - s.fixAt) / 0.5);
    if (s.state.fix === 'button') { if (fk > 0) { st.button = s.state.button; st.buttonK = fk; } }
    if (s.state.fix === 'photo') { if (fk > 0) { st.photo = true; st.photoK = fk; } }
    if (s.state.fix === 'short') { if (fk > 0) { st.short = s.state.shortLabels; st.shortK = fk; } }
    st.fixK = E.inOut(fk);
  }
  if (s.builds) { st.parts = Object.assign({}, st.parts); for (const b of s.builds) st.parts[b.part] = clamp((t - b.at) / 0.6); }
  if (s.sentAt != null) st.sent = (t - s.sentAt) / 0.3;
  // cues: any named spoken word, handed to the site as seconds since it was said
  if (s.cues) for (const [k, v] of Object.entries(s.cues)) st[k] = t - v;
  const scroll = s.scroll ? lerp(s.scroll[1], s.scroll[2], E.inOut(clamp((t - s.scroll[0]) / (s.scroll[3] || 2.5)))) : 0;
  // phone outline
  c.save(); c.translate(cx, cy); c.scale(sc, sc); c.translate(-SITE.w / 2, -fy);
  c.save(); c.globalAlpha *= 0.35; fillRR(14, 24, SITE.w, SITE.h, 50, '#020a16'); c.restore();
  fillRR(-14, -14, SITE.w + 28, SITE.h + 28, 58, '#0a1a30');
  c.strokeStyle = rgba('#ffffff', 0.5); c.lineWidth = 3; rr(-14, -14, SITE.w + 28, SITE.h + 28, 58); c.stroke();
  c.save(); rr(0, 0, SITE.w, SITE.h, 46); c.clip();
  c.translate(0, -scroll);
  site(st, t, th);
  for (const m of s.marks || []) marker(m.kind, m.box, (t - m.at - (m.delay || 0)) / (m.dur || 0.5), m.ok ? th.ok : th.accent);
  if (s.tap != null && t > s.tap) {
    const Tk = t - s.tap, [tx, ty] = s.tapAt;
    circle(tx, ty, 20 + Tk * 70, rgba('#000000', 0.12 * (1 - clamp(Tk / 0.6))));
    if (Tk > 0.35) { const k = spring(Tk - 0.35, 2.4, 0.5); c.save(); c.translate(tx, ty); c.scale(k, k); circle(0, 0, 34, th.accent); ic('x', 0, 0, 30, '#fff', 0.16); c.restore(); }
  }
  c.restore();
  c.restore();
  // tag above the phone: "Problem one" in red, "Fix" in green
  if (s.tag) {
    const k = spring(T0 - 0.1, 2.2, 0.55);
    const ws = words(s.tag), lines = layout(ws, 58, 700, 'Oswald', 700);
    const bw = lines[0].w + 64, col = s.ok ? th.ok : th.accent;
    c.save(); c.translate(X0 + bw / 2, 416); c.scale(k, k); c.rotate(-0.02);
    fillRR(-bw / 2, -44, bw, 88, 14, col);
    kinetic(ws, t, { lines, x: 0, y: 22, size: 58, weight: 700, fam: 'Oswald', color: s.ok ? '#06210f' : '#ffffff', align: 'center', style: 'none' });
    c.restore();
  }
  // handwritten notes in marker
  for (const n of s.notes || []) {
    if (t < n.at - 0.1) continue;
    const ws = words([n.at, n.to || n.at]);
    c.save(); c.translate(n.x, n.y); c.rotate(n.rot ?? -0.05);
    kinetic(ws, t, { x: 0, y: 0, size: n.size || 64, weight: 400, fam: 'Marker', color: n.ok ? th.ok : (n.color || '#ffffff'), align: n.align || 'left', maxW: n.maxW || 420, lh: (n.size || 64) * 1.05 });
    c.restore();
  }
  if (s.down != null && t > s.down) {
    const Tk = t - s.down, k = E.out(clamp(Tk / 0.5));
    c.save(); c.globalAlpha *= k; c.translate(770, 640 + k * 80);
    ic('arrowdown', 0, 0, 120, th.accent, 0.12); c.restore();
  }
};

// ------------------------------------------------------------------ Myth or fact
function claimCard(s, t, th, y, scale, struck) {
  const ws = words(s.claim);
  c.save(); c.translate(CX, y); c.scale(scale, scale); c.rotate(-0.025);
  const lines = layout(ws, 70, 600, 'Play', 580, true);
  const h = lines.length * 84 + 170;
  card(-355, -h / 2, 710, h, 18, th.paper, 0.35);
  T('“', -315, -h / 2 + 150, { size: 230, weight: 800, fam: 'Play', color: th.accent });
  kinetic(ws, t, { lines, x: -300, y: -h / 2 + 140, size: 70, weight: 600, fam: 'Play', italic: true, color: th.ink, align: 'left', lh: 84 });
  if (struck != null && t > struck) marker('strike', [-310, -h / 2 + 100, 620, lines.length * 84], (t - struck) / 0.4, th.accent);
  c.restore();
  return h * scale;
}
K.quote = (s, T0, t, th) => {
  const hw = words(s.head);
  kinetic(hw, t, { x: CX, y: 520, size: 150, fam: 'Bebas', weight: 400, color: th.ok, align: 'center', style: 'slam', maxW: 720, zero: true });
  if (s.claim && t > s.claim[0] - 0.3) { const k = spring(t - s.claim[0] + 0.3, 1.8, 0.65); c.save(); c.translate(0, (1 - k) * 700); claimCard(s, t, th, 880, 1, null); c.restore(); }
};
function pill(x, y, w, h, label, col, ink, fill) {
  if (fill) fillRR(x - w / 2, y - h / 2, w, h, h / 2, col);
  else { c.strokeStyle = col; c.lineWidth = 6; rr(x - w / 2, y - h / 2, w, h, h / 2); c.stroke(); }
  T(label, x, y + h * 0.3, { size: h * 0.78, weight: 400, fam: 'Bebas', color: fill ? ink : col, align: 'center', ls: 2 });
}
K.guess = (s, T0, t, th) => {
  const fact = s.pick === 'Fact', vcol = fact ? th.ok : th.accent;   // a fact is not struck out, and its stamp is not red
  claimCard(s, t, th, 640, 0.86, fact ? null : s.verdict);
  const by = 1060;
  const v = s.verdict != null ? clamp((t - s.verdict) / 0.15) : 0;
  const pick = s.pick || 'Myth';
  ['Myth', 'Fact'].forEach((lab, i) => {
    const x = CX + (i ? 175 : -175), isPick = lab === pick;
    const k = spring(T0 - 0.15 - i * 0.12, 2, 0.6);
    c.save(); c.translate(x, by); c.scale(k * (isPick ? 1 + v * 0.08 : 1 - v * 0.1), k * (isPick ? 1 + v * 0.08 : 1 - v * 0.1));
    c.globalAlpha *= isPick ? 1 : 1 - v * 0.6;
    pill(0, 0, 310, 130, lab, i ? '#ffffff' : th.ok, th.ink, isPick && v > 0);
    c.restore();
  });
  // the countdown ring drains while the viewer guesses
  if (s.ring) {
    const rk = clamp((t - s.ring[0]) / (s.ring[1] - s.ring[0]));
    const a = 1 - v;
    c.save(); c.globalAlpha *= a;
    c.strokeStyle = rgba('#ffffff', 0.15); c.lineWidth = 14; c.beginPath(); c.arc(CX, by + 170, 56, 0, TAU); c.stroke();
    c.strokeStyle = th.ok; c.beginPath(); c.arc(CX, by + 170, 56, -Math.PI / 2, -Math.PI / 2 + TAU * (1 - rk)); c.stroke();
    ic('clock', CX, by + 170, 44, '#ffffff', 0.09);
    c.restore();
  }
  if (s.verdict != null && t > s.verdict - 0.02) {
    const Tk = t - s.verdict + 0.02, k = spring(Tk, 2.6, 0.42);
    c.save(); c.translate(CX + wob(Tk, 40, 8) * 10, 1240); c.rotate(-0.09); c.scale(lerp(2.4, 1, k), lerp(2.4, 1, k)); c.globalAlpha *= clamp(Tk / 0.08);
    c.strokeStyle = vcol; c.lineWidth = 12; rr(-210, -78, 420, 156, 16); c.stroke();
    T(s.verdictWord, 0, 58, { size: 170, weight: 400, fam: 'Bebas', color: vcol, align: 'center', ls: 6 });
    c.restore();
  }
};
// 100 dots: phase one lights a few, phase two floods the rest; the big figure counts with them
K.dots = (s, T0, t, th) => {
  const ph = (s.phases || []).filter((p) => t >= p.at - 0.15);
  const cur = ph[ph.length - 1];
  // survey chip before the first figure
  if (s.chip) {
    const ck = fadeIn(T0) * (s.phases && s.phases[0] ? 1 - clamp((t - s.phases[0].at + 0.3) / 0.3) : 1);
    if (ck > 0) {
      c.save(); c.globalAlpha *= ck;
      kinetic(words(s.chip), t, { x: CX, y: 520, size: 74, fam: 'Play', weight: 600, italic: true, color: '#ffffff', align: 'center', maxW: 700 });
      c.restore();
    }
  }
  if (cur) {
    const Tk = t - cur.at + 0.15;
    const target = parseFloat(cur.num), dp = (String(cur.num).split('.')[1] || '').replace(/[^0-9]/g, '').length;
    const ci = s.phases.indexOf(cur), base = ci > 0 && !cur.mode ? parseFloat(s.phases[ci - 1].num) : 0;   // a second figure counts on from the first
    const shown = target < 20 ? target : (base + (target - base) * E.out(clamp(Tk / 0.9))).toFixed(dp);
    const numS = shown + '%';
    c.save(); c.translate(CX, 580); const k = spring(Tk, 2.2, 0.5); c.scale(lerp(0.6, 1, k), lerp(0.6, 1, k));
    // the counting figure is drawn digit by digit from the final figure's glyphs, so only the spoken number is checked
    checkText(cur.num);
    fnt(260, 400, 'Bebas'); c.textAlign = 'center'; c.fillStyle = cur.color === 'a' ? th.accent : th.ok; c.fillText(numS, 0, 0);   // colour 'w' keeps the figure in the ok colour and lights its dots white
    c.restore();
    // the next phase may bring its words in early (lab), while the figure waits for its own word
    const nx = s.phases[ph.length], labP = nx && nx.lab != null && t >= nx.lab - 0.1 ? nx : cur;
    const lw = words([labP.from, labP.to]);
    kinetic(lw, t, { x: CX, y: 676, size: 44, weight: 600, fam: 'InterUI', color: '#ffffff', align: 'center', maxW: 680, lh: 52, bare: true });
  }
  const gx = CX - 9 * 30, gy = 826;
  for (let i = 0; i < 100; i++) {
    const r = Math.floor(i / 10), cI = i % 10;
    let col = rgba('#ffffff', 0.16), sc = 1;
    for (const p of ph) {
      // a later plain phase adds its dots after the ones already lit; every phase is fully lit within 1.5 s of its word
      const pi = s.phases.indexOf(p), n0 = !p.mode && pi > 0 ? s.phases[pi - 1].n : 0;
      const lit = p.mode === 'rest' ? i >= (s.phases[0].n) : i < p.n && i >= n0;
      if (!lit) continue;
      const d = (p.mode === 'rest' ? (i - s.phases[0].n) * 0.012 : (i - n0) * Math.min(0.18, 1.5 / (p.n - n0)));
      const k = clamp((t - p.at - d) / 0.25);
      if (k > 0) { col = mix(rgba('#ffffff', 0.16), p.color === 'a' ? th.accent : p.color === 'w' ? '#ffffff' : th.ok, k); sc = 1 + 0.4 * Math.sin(Math.PI * k); }
    }
    circle(gx + cI * 60, gy + r * 47, 19 * sc, col);
  }
  if (s.source) T(s.source, CX, 1300, { size: 26, weight: 500, fam: 'Mono', color: rgba('#ffffff', 0.6), align: 'center' });
};
// a business listing: the photo of the work, stars, and reviews; empty for the new business
function cleanRoom(x, y, w, h) {
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#f4efe6'); g.addColorStop(0.7, '#e8dfd0'); g.addColorStop(0.71, '#c9a77c'); g.addColorStop(1, '#b8915f');
  c.fillStyle = g; c.fillRect(x, y, w, h);
  fillRR(x + w * 0.55, y + 30, w * 0.3, h * 0.5, 6, '#dbeaf4'); c.fillStyle = '#ffffff'; c.fillRect(x + w * 0.7 - 3, y + 30, 6, h * 0.5); c.fillRect(x + w * 0.55, y + 30 + h * 0.25 - 3, w * 0.3, 6);
  c.save(); c.globalAlpha *= 0.35; poly([x + w * 0.55, y + 30 + h * 0.5, x + w * 0.85, y + 30 + h * 0.5, x + w * 0.7, y + h, x + w * 0.3, y + h], '#fff7dd'); c.restore();
  fillRR(x + 60, y + h * 0.42, w * 0.38, h * 0.3, 18, '#9fb7a6'); fillRR(x + 50, y + h * 0.52, w * 0.4, h * 0.2, 14, '#87a291');
  fillRR(x + w * 0.9 - 30, y + h * 0.5, 40, 50, 6, '#c47a4a'); circle(x + w * 0.9 - 10, y + h * 0.45, 30, '#4f8a4a');
  for (let i = 0; i < 4; i++) ic('star', x + 40 + i * 120, y + 40 + (i % 2) * 30, 16, rgba('#ffffff', 0.9), 0.07);
}
K.listing = (s, T0, t, th) => {
  const x = X0 + 20, y = 420, w = 670, h = 860;
  const ek = s.zero ? 1 : spring(T0, 1.7, 0.7);
  c.save(); c.translate(0, (1 - ek) * 500);
  card(x, y, w, h, 34, th.paper, 0.35);
  c.save(); rr(x, y, w, 300, 34); c.clip(); if (s.photo === 'clean') cleanRoom(x, y, w, 300); else lawn(x, y, w, 300, t); c.fillStyle = '#f4ead8'; c.fillRect(x, y + 290, w, 20); c.restore();
  fillRR(x + 40, y + 340, 300, 30, 15, rgba(th.ink, 0.75));
  fillRR(x + 40, y + 390, 200, 20, 10, rgba(th.ink, 0.25));
  for (let i = 0; i < 5; i++) {
    const k = s.empty ? 1 : spring(T0 - 0.3 - i * 0.1, 2.4, 0.5);
    c.save(); c.translate(x + 60 + i * 64, y + 460); c.scale(k, k);
    ic(s.empty ? 'starO' : 'star', 0, 0, 52, s.empty ? rgba(th.ink, 0.25) : '#f5a623', 0.07);
    c.restore();
  }
  if (!s.empty) {
    for (let i = 0; i < 3; i++) {
      const cue = s.reviews ? s.reviews[Math.min(i, s.reviews.length - 1)] + i * 0.3 : 0;
      const Tk = t - cue;
      if (Tk < 0) continue;
      const k = spring(Tk, 2, 0.6), ry = y + 520 + i * 110;
      c.save(); c.globalAlpha *= clamp(Tk / 0.2); c.translate((1 - k) * 80, 0);
      fillRR(x + 40, ry, w - 80, 92, 22, rgba(th.ink, 0.06));
      circle(x + 86, ry + 46, 24, ['#cfa38a', '#8fb3c9', '#c9b38f'][i]);
      for (let j = 0; j < 5; j++) ic('star', x + 140 + j * 26, ry + 30, 20, '#f5a623', 0.07);
      fillRR(x + 130, ry + 54, w - 260 - i * 40, 14, 7, rgba(th.ink, 0.25));
      c.restore();
    }
  } else {
    c.setLineDash([14, 10]); c.strokeStyle = rgba(th.ink, 0.3); c.lineWidth = 4; rr(x + 40, y + 520, w - 80, 200, 22); c.stroke(); c.setLineDash([]);
    if (s.none) { const ws = words(s.none); kinetic(ws, t, { x: x + w / 2, y: y + 640, size: 46, weight: 700, fam: 'InterUI', color: rgba(th.ink, 0.55), align: 'center', style: 'none' }); }
  }
  // the call button the stranger is about to press
  fillRR(x + 40, y + h - 120, w - 80, 84, 42, th.ink);
  ic('phone', x + w / 2 - 70, y + h - 78, 34, th.paper, 0.1);
  T('Call', x + w / 2 + 20, y + h - 64, { size: 38, weight: 700, color: th.paper, align: 'center' });
  c.restore();
  if (s.check != null && t > s.check) {
    // the stranger's eye moves over the reviews before calling
    const Tk = t - s.check, ex = x + 120 + (Math.sin(Tk * 2.2) * 0.5 + 0.5) * (w - 240), ey = y + 560 + Math.min(Tk * 90, 220);
    c.save(); c.globalAlpha *= clamp(Tk / 0.3);
    circle(ex, ey, 70, rgba('#ffffff', 0.18)); c.strokeStyle = '#ffffff'; c.lineWidth = 8; c.beginPath(); c.arc(ex, ey, 70, 0, TAU); c.stroke();
    line(ex + 50, ey + 50, ex + 100, ey + 100, '#ffffff', 14);
    c.restore();
  }
  if (s.risk != null && t > s.risk - 0.05) {
    const Tk = t - s.risk + 0.05, k = spring(Tk, 2.6, 0.45);
    const ws = words([s.risk, s.risk]), bw = TW(ws[0].w.replace(/[^A-Za-z]/g, ''), 120, 400, 'Bebas', false, 4) + 150;
    c.save(); c.translate(CX + 120, 560); c.rotate(-0.12); c.scale(lerp(2.2, 1, k), lerp(2.2, 1, k)); c.globalAlpha *= clamp(Tk / 0.08);
    c.strokeStyle = th.accent; c.lineWidth = 12; rr(-bw / 2, -70, bw, 140, 16); c.stroke();
    ic('warn', -bw / 2 + 62, -4, 60, th.accent, 0.11);
    T(ws[0].w.replace(/[^A-Za-z]/g, ''), 30, 48, { size: 120, weight: 400, fam: 'Bebas', color: th.accent, align: 'center', ls: 4 });
    c.restore();
  }
};

// ------------------------------------------------------------------ By the numbers
K.doc = (s, T0, t, th) => {
  const k = spring(T0, 1.6, 0.72);
  const x = X0 + 10, y = 470, w = 690, h = 700;
  c.save(); c.translate(0, (1 - k) * 700); c.rotate((1 - k) * 0.08);
  card(x, y, w, h, 20, '#f5f3ec', 0.4);
  fillRR(x, y, w, 16, 8, th.accent);
  kinetic(words(s.head), t, { x: x + 50, y: y + 110, size: s.headSize || 58, weight: 700, fam: 'InterUI', color: '#121418', align: 'left', style: 'none', maxW: 420, lh: 64, bare: true });
  if (s.year) {
    const yk = spring(t - s.year[0] + 0.1, 2.4, 0.5);
    c.save(); c.translate(x + w - 140, y + 100); c.rotate(0.08); c.scale(yk, yk);
    fillRR(-100, -50, 200, 100, 14, '#121418');
    kinetic(words(s.year), t, { x: 0, y: 34, size: 92, weight: 400, fam: 'Bebas', color: th.accent, align: 'center', style: 'none', bare: true });
    c.restore();
  }
  for (let i = 0; i < 2; i++) fillRR(x + 50, y + 220 + i * 40, w - 140 - i * 90, 16, 8, '#d9d6cc');
  kinetic(words(s.sub), t, { x: x + 50, y: y + 380, size: 52, weight: 700, fam: 'InterUI', color: '#121418', align: 'left', maxW: w - 100, lh: 62, key: s.key, keyColor: '#5a7a00', bare: true });
  for (let i = 0; i < (s.source ? 2 : 3); i++) fillRR(x + 50, y + 560 + i * 40, w - 120 - i * 120, 16, 8, '#d9d6cc'); // with a source line the third bar would run through it
  if (s.source) T(s.source, x + 50, y + h - 30, { size: 26, weight: 500, fam: 'Mono', color: '#5b5e66' });
  c.restore();
};
K.bars = (s, T0, t, th) => {
  (s.items || []).forEach((it, i) => {
    const y = 470 + i * 400;
    const Tk = t - it.at + 0.15;
    if (Tk < 0) return;
    const v = it.value / (s.max || 100), fk = E.inOutQuint(clamp(Tk / 1.1));
    checkText(it.num);
    const shown = (it.pre || '') + (it.value * fk).toFixed(it.dp || 0) + (it.suf ?? '%');
    fnt(230, 400, 'Bebas'); c.textAlign = 'left'; c.fillStyle = i ? th.accent : th.fg; c.globalAlpha = clamp(Tk / 0.2); c.fillText(shown, X0, y + 170); c.globalAlpha = 1;
    const lw = words([it.from, it.to]);
    if (s.wide) kinetic(lw, t, { x: X0, y: y + 320, size: 40, weight: 600, fam: 'InterUI', color: th.fg, align: 'left', maxW: 710, lh: 48, bare: true });
    else kinetic(lw, t, { x: X0 + 340, y: y + 80, size: 42, weight: 600, fam: 'InterUI', color: th.fg, align: 'left', maxW: 370, lh: 50, bare: true });
    fillRR(X0, y + 210, 710, 44, 22, rgba('#ffffff', 0.08));
    fillRR(X0, y + 210, 710 * v * fk, 44, 22, i ? th.accent : '#f3f3ee');
    if (it.sub) kinetic(words(it.sub), t, { x: X0, y: y - 20, size: 34, weight: 500, fam: 'Mono', color: th.sub, align: 'left', style: 'none' });
  });
};
function siteIcon(x, y, s, fail, k, th) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const col = fail ? mix('#f3f3ee', th.bad, k) : '#f3f3ee';
  c.strokeStyle = col; c.lineWidth = 6; rr(-50, -86, 100, 172, 18); c.stroke();
  fillRR(-36, -64, 72, 50, 8, rgba(col, 0.5));
  for (let i = 0; i < 3; i++) fillRR(-36, -2 + i * 22, 72 - i * 16, 10, 5, rgba(col, 0.4));
  if (fail && k > 0) { c.save(); c.globalAlpha *= k; circle(36, -76, 30, th.bad); ic('x', 36, -76, 26, '#121418', 0.18); c.restore(); }
  else if (!fail && k > 0) { c.save(); c.globalAlpha *= k; circle(36, -76, 30, th.ok); ic('check', 36, -76, 28, '#121418', 0.18); c.restore(); }
  c.restore();
}
K.sites = (s, T0, t, th) => {
  const n = s.n || 5, fail = s.fail || 2;
  kinetic(words(s.big), t, { x: CX, y: 560, size: 190, weight: 400, fam: 'Bebas', color: th.bad, align: 'center', style: 'slam', maxW: 720, lh: 170 });
  for (let i = 0; i < n; i++) {
    const k = spring(T0 - i * 0.08, 2, 0.6), isFail = i >= n - fail;
    const fk = s.mark != null ? clamp((t - s.mark - (isFail ? (i - n + fail) * 0.2 : i * 0.06)) / 0.3) : 0;
    c.save(); c.globalAlpha *= clamp(k) * (isFail ? 1 - fk * 0.25 : 1);
    siteIcon(X0 + 70 + i * 142, 1020 + (isFail ? fk * 18 : 0), 1.22, isFail, fk, th);
    c.restore();
  }
};
K.trio = (s, T0, t, th) => {
  // one size for the three lines: 70 px if every line fits the card, else 58 px (on two lines where needed)
  const big = (s.items || []).every((it) => layout(words([it.at, it.to]), 70, 400, 'Bebas', 425).length === 1);
  (s.items || []).forEach((it, i) => {
    const Tk = t - it.at + 0.15;
    const y = 480 + i * 270;
    if (Tk < 0) { fillRR(X0, y, 710, 220, 30, rgba('#ffffff', 0.03)); return; }
    const k = spring(Tk, 2.1, 0.6);
    c.save(); c.translate((1 - k) * 120, 0); c.globalAlpha *= clamp(Tk / 0.2);
    fillRR(X0, y, 710, 220, 30, rgba('#ffffff', i === 2 ? 0.12 : 0.06));
    circle(X0 + 120, y + 110, 76, i === 2 ? th.accent : rgba('#ffffff', 0.1));
    ic(it.icon, X0 + 120, y + 110, 90, i === 2 ? '#121418' : th.fg, 0.08);
    // a line too long for the card at 70 px is set smaller, on two lines if it needs them
    const tw = words([it.at, it.to]), col = i === 2 ? th.accent : th.fg;
    const full = tw;
    if (big) kinetic(tw, t, { x: X0 + 240, y: y + 135, size: 70, weight: 400, fam: 'Bebas', color: col, align: 'left', ls: 2, style: 'none', bare: true });
    else { const two = layout(full, 58, 400, 'Bebas', 420).length > 1; kinetic(tw, t, { x: X0 + 240, y: y + (two ? 104 : 130), size: 58, weight: 400, fam: 'Bebas', color: col, align: 'left', ls: 2, style: 'none', bare: true, maxW: 420, lh: 62 }); }
    c.restore();
  });
};
K.bounce = (s, T0, t, th) => {
  const x = X0 + 60, y = 430, w = 590, h = 860;
  const back = s.back != null ? E.inOut(clamp((t - s.back) / 0.6)) : 0;
  const open = s.hard != null ? E.inOut(clamp((t - s.hard) / 0.5)) * (1 - back) : 0;
  fillRR(x, y, w, h, 48, '#1d2026'); c.strokeStyle = rgba('#ffffff', 0.25); c.lineWidth = 4; rr(x, y, w, h, 48); c.stroke();
  c.save(); rr(x + 16, y + 16, w - 32, h - 32, 36); c.clip();
  c.fillStyle = '#f5f5f2'; c.fillRect(x, y, w, h);
  // results list
  fillRR(x + 40, y + 50, w - 80, 70, 35, '#e3e4e0'); ic('search', x + 80, y + 85, 30, '#8d939c', 0.1);
  const nx = s.next != null ? E.inOut(clamp((t - s.next) / 0.4)) : 0;
  for (let i = 0; i < 5; i++) {
    const ry = y + 160 + i * 130;
    const hi = i === 0 ? 1 - nx : i === 1 ? nx : 0;
    fillRR(x + 30, ry, w - 60, 112, 18, mix('#ffffff', '#eef9c8', hi));
    if (hi > 0) { c.strokeStyle = rgba('#5a7a00', hi); c.lineWidth = 5; rr(x + 30, ry, w - 60, 112, 18); c.stroke(); }
    fillRR(x + 60, ry + 30, 230 - i * 14, 18, 9, '#3c4250'); fillRR(x + 60, ry + 66, 330 - i * 20, 14, 7, '#b5b9c0');
    if (i === 1 && nx > 0.6) { const ck = spring(t - s.next - 0.25, 2.4, 0.5); c.save(); c.translate(x + w - 90, ry + 56); c.scale(ck, ck); circle(0, 0, 30, '#5a7a00'); ic('check', 0, 0, 28, '#fff', 0.16); c.restore(); }
  }
  // the hard-to-use page: a desktop layout squeezed onto a phone
  if (open > 0) {
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(lerp(0.3, 1, open), lerp(0.3, 1, open)); c.translate(-(x + w / 2), -(y + h / 2)); c.globalAlpha *= open;
    c.fillStyle = '#ffffff'; c.fillRect(x, y, w, h);
    for (let i = 0; i < 9; i++) fillRR(x + 30 + (i % 3) * 180, y + 60 + Math.floor(i / 3) * 40, 150, 10, 5, '#9aa0a8');
    fillRR(x + 30, y + 200, w - 60, 200, 6, '#d6dbe0');
    for (let i = 0; i < 24; i++) fillRR(x + 30 + (i % 4) * 135, y + 430 + Math.floor(i / 4) * 30, 120, 8, 4, '#c3c8ce');
    fillRR(x + w - 110, y + 680, 70, 22, 4, '#7d8590');
    // a thumb that misses
    const tk = (t - s.hard) % 1.2;
    circle(x + w - 90 + Math.sin(tk * 3) * 30, y + 700 + Math.cos(tk * 2) * 20, 46, rgba('#e0a58a', 0.85));
    c.restore();
  }
  c.restore();
  if (back > 0 && back < 1 || (s.back != null && t > s.back && t < s.back + 1)) {
    const k = clamp((t - s.back) / 0.8);
    c.save(); c.globalAlpha *= Math.sin(Math.PI * k); circle(x + 90, y + 90, 60, th.accent); ic('back', x + 86, y + 90, 60, '#121418', 0.16); c.restore();
  }
};

K.team = (s, T0, t, th) => {
  const tk = s.team != null ? clamp((t - s.team + 0.2) / 0.8) : 1;
  const ok = s.owner != null ? E.inOut(clamp((t - s.owner + 0.15) / 0.6)) : 0;
  // the team, top half
  c.save(); c.globalAlpha *= 1 - ok * 0.65;
  fillRR(X0, 330, 710, 420, 30, rgba('#ffffff', 0.05));
  for (let i = 0; i < 15; i++) {
    const k = spring(tk * 2 - (i % 5) * 0.08 - Math.floor(i / 5) * 0.12, 2.2, 0.55);
    c.save(); c.translate(X0 + 100 + (i % 5) * 128, 420 + Math.floor(i / 5) * 110); c.scale(k, k); ic('person', 0, 0, 70, i % 4 ? rgba(th.fg, 0.7) : th.accent, 0.08); c.restore();
  }
  if (s.teamWords) kinetic(words(s.teamWords), t, { x: X0 + 30, y: 820, size: 46, weight: 600, fam: 'InterUI', color: th.fg, align: 'left', maxW: 660, lh: 56 });
  c.restore();
  if (ok > 0) {
    // the owner, alone, lower half
    c.save(); c.globalAlpha *= ok; c.translate(0, (1 - ok) * 80);
    fillRR(X0, 900, 710, 400, 30, rgba('#ffffff', 0.09));
    circle(X0 + 170, 1090, 110, th.accent); ic('person', X0 + 170, 1100, 130, '#121418', 0.08);
    if (s.night != null && t > s.night - 0.1) { const nk = spring(t - s.night + 0.1, 2.2, 0.55); c.save(); c.translate(X0 + 300, 970); c.scale(nk, nk); ic('moon', 0, 0, 70, '#f3e9b0'); c.restore(); }
    if (s.ownerWords) kinetic(words(s.ownerWords), t, { x: X0 + 330, y: 990, size: 44, weight: 700, fam: 'InterUI', color: th.fg, align: 'left', maxW: 360, lh: 54 });
    if (s.paper != null && t > s.paper - 0.1) {
      for (let i = 0; i < 7; i++) {
        const k = spring(t - s.paper + 0.1 - i * 0.12, 2.4, 0.5); if (k <= 0) continue;
        c.save(); c.translate(X0 + 560 + Math.sin(i * 2.3) * 14, 1280 - i * 22); c.rotate(Math.sin(i * 1.7) * 0.08); c.scale(k, k);
        fillRR(-80, -12, 160, 24, 3, i % 2 ? '#f5f3ec' : '#e8e4d8'); c.restore();
      }
    }
    c.restore();
  }
};

// a customer far away and a customer near, and the one way both find you: a phone
K.reach = (s, T0, t, th) => {
  const cardAt = (x, at, far, wr) => {
    if (at == null || t < at - 0.15) { fillRR(x, 440, 340, 400, 30, rgba('#ffffff', 0.03)); return; }
    const Tk = t - at + 0.15, k = spring(Tk, 2.1, 0.6);
    c.save(); c.translate(x + 170, 640); c.scale(lerp(0.9, 1, clamp(k)), lerp(0.9, 1, clamp(k))); c.translate(-170, -200); c.globalAlpha *= clamp(Tk / 0.2);
    fillRR(0, 0, 340, 400, 30, rgba('#ffffff', 0.08));
    circle(60, 62, 36, far ? th.accent : th.ok); ic('person', 60, 67, 40, '#13201f', 0.1);
    if (far) {
      // three provinces: three wide tiles, a long dashed road across all of them
      ['#3f8f88', '#57a39a', '#2f7770'].forEach((col, i) => { const kk = spring(Tk - 0.15 - i * 0.12, 2.2, 0.6); c.save(); c.translate(64 + i * 106, 180); c.scale(kk, kk); fillRR(-48, -52 + (i % 2) * 14, 96, 104 - (i % 2) * 20, 18, col); c.restore(); });
      const rk = E.inOut(clamp((Tk - 0.5) / 0.8));
      c.strokeStyle = th.paper; c.lineWidth = 6; c.setLineDash([14, 12]); c.beginPath(); c.moveTo(34, 196); c.lineTo(34 + 272 * rk, 172 + Math.sin(rk * 3) * 8); c.stroke(); c.setLineDash([]);
    } else {
      // three streets: three short lines, a few houses, a short dashed walk
      for (let i = 0; i < 3; i++) { const kk = E.out(clamp((Tk - 0.15 - i * 0.12) / 0.3)); fillRR(40, 140 + i * 44, 260 * kk, 10, 5, rgba(th.paper, 0.5)); }
      [[70, 118], [200, 118], [260, 162], [120, 206], [230, 250]].forEach(([hx, hy], i) => { const kk = spring(Tk - 0.3 - i * 0.06, 2.2, 0.6); c.save(); c.translate(hx, hy); c.scale(kk, kk); fillRR(-15, -12, 30, 24, 5, rgba(th.paper, 0.85)); c.restore(); });
      const rk = E.inOut(clamp((Tk - 0.5) / 0.6));
      c.strokeStyle = th.ok; c.lineWidth = 6; c.setLineDash([10, 9]); c.beginPath(); c.moveTo(170, 126); c.lineTo(170, 126 + 116 * rk); c.stroke(); c.setLineDash([]);
    }
    kinetic(words(wr), t, { x: 30, y: 318, size: 56, weight: 400, fam: 'Bebas', color: th.fg, align: 'left', maxW: 290, lh: 56, style: 'none', cap: true, bare: true, key: ['three'], keyColor: far ? th.accent : th.ok });
    c.restore();
  };
  cardAt(X0, s.far, true, s.farWords);
  cardAt(X0 + 370, s.near, false, s.nearWords);
  if (s.same != null && t > s.same - 0.15) {
    const Tk = t - s.same + 0.15, k = spring(Tk, 2, 0.62);
    // both roads end at the same phone
    const rk = E.inOut(clamp((Tk - 0.1) / 0.6));
    c.lineWidth = 6; c.setLineDash([12, 10]); c.lineCap = 'round';
    [[X0 + 170, th.accent, -1], [X0 + 540, th.ok, 1]].forEach(([x0, col, d]) => { c.strokeStyle = col; c.beginPath(); c.moveTo(x0, 848); c.quadraticCurveTo(x0, 900, lerp(x0, CX + d * 70, rk), lerp(848, 930, rk)); c.stroke(); });
    c.setLineDash([]);
    c.save(); c.translate(CX, 1040); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2);
    fillRR(-112, -150, 224, 300, 34, '#13201f'); c.strokeStyle = rgba('#ffffff', 0.3); c.lineWidth = 4; rr(-112, -150, 224, 300, 34); c.stroke();
    fillRR(-98, -136, 196, 272, 24, th.paper);
    fillRR(-82, -116, 164, 44, 22, '#e2d8c4'); ic('search', -58, -94, 22, '#7b7466', 0.12);
    fillRR(-82, -56, 164, 84, 14, '#ffffff'); circle(-50, -14, 22, rgba(th.accent, 0.18)); ic('store', -50, -14, 26, th.accent, 0.11); fillRR(-18, -30, 84, 12, 6, '#13201f'); fillRR(-18, -8, 60, 10, 5, '#b8ae9a');
    for (let i = 0; i < 2; i++) { fillRR(-82, 40 + i * 44, 164, 34, 10, rgba('#13201f', 0.06)); fillRR(-68, 52 + i * 44, 100 - i * 24, 10, 5, rgba('#13201f', 0.2)); }
    const ck = spring(Tk - 0.6, 2.4, 0.5); c.save(); c.translate(70, -52); c.scale(ck, ck); circle(0, 0, 22, th.ok); ic('check', 0, 0, 22, '#13201f', 0.18); c.restore();
    c.restore();
  }
  if (s.online != null && t > s.online - 0.1) kinetic(words(s.onlineWords), t, { x: CX, y: 1306, size: 130, weight: 400, fam: 'Bebas', color: th.ok, align: 'center', style: 'slam' });
};

// ------------------------------------------------------------------ Owner asks
// one message thread; bubbles arrive on their words, replies after a typing indicator; the thread scrolls up
// a ranking: rows of bars in true proportion, each on its word; the row marked hi is the one the claim was about
// people in rows, and one business among them (one for about every thirty adults)
K.crowd = (s, T0, t, th) => {
  if (s.head) kinetic(words(s.head), t, { x: CX, y: 500, size: 60, weight: 700, fam: 'InterUI', color: th.fg, align: 'center', maxW: 700, lh: 68, bare: true, cap: true });
  const cols = 6, n = s.n || 30, gx = X0 + 60, gy = 700, cw = 118, rh = 110;
  for (let i = 0; i < n; i++) {
    const x = gx + (i % cols) * cw, y = gy + Math.floor(i / cols) * rh, k = spring(T0 - 0.1 - i * 0.03, 2.2, 0.6); if (k <= 0) continue;
    const ok = i === s.one && s.shop != null ? spring(t - s.shop + 0.1, 2.3, 0.5) : 0;
    c.save(); c.translate(x, y); c.scale(k, k);
    if (ok > 0) { c.scale(lerp(0.7, 1.12, ok), lerp(0.7, 1.12, ok)); circle(0, 0, 48, th.ok); ic('store', 0, 0, 50, '#13201f', 0.1); }
    else { circle(0, 0, 42, rgba('#ffffff', 0.1)); ic('person', 0, 4, 44, th.fg, 0.09); }
    c.restore();
  }
  if (s.foot) kinetic(words(s.foot), t, { x: CX, y: 1284, size: 84, weight: 400, fam: 'Bebas', color: th.ok, align: 'center', maxW: 700, bare: true });
};
// one fresh review against twenty old ones
K.weigh = (s, T0, t, th) => {
  const k1 = spring(t - s.one + 0.15, 2.2, 0.55);
  if (k1 > 0) {
    c.save(); c.translate(CX, 610); c.scale(k1, k1);
    fillRR(-355, -150, 710, 300, 30, rgba('#ffffff', 0.08));
    circle(-215, 0, 96, th.accent); ic('star', -215, 0, 110, '#121418', 0.08);
    c.restore();
    kinetic(words(s.oneWords), t, { x: CX - 90, y: 562, size: 58, weight: 700, fam: 'InterUI', color: th.fg, align: 'left', maxW: 420, lh: 68, bare: true, cap: true });
    if (s.more != null) { const pm = t - s.more; if (pm > 0 && pm < 0.9) { c.strokeStyle = rgba(th.accent, 1 - pm / 0.9); c.lineWidth = 8; c.beginPath(); c.arc(CX - 215, 610, 100 + pm * 80, 0, TAU); c.stroke(); } }
  } else fillRR(X0, 460, 710, 300, 30, rgba('#ffffff', 0.03));
  if (s.many != null && t > s.many - 0.15) {
    c.save(); c.globalAlpha *= clamp((t - s.many + 0.15) / 0.2); fillRR(X0, 820, 710, 400, 30, rgba('#ffffff', 0.04)); c.restore();
    for (let i = 0; i < 20; i++) { const kk = spring(t - s.many + 0.1 - i * 0.04, 2.3, 0.55); if (kk <= 0) continue; c.save(); c.translate(X0 + 82 + (i % 10) * 60.6, 900 + Math.floor(i / 10) * 72); c.scale(kk, kk); ic('star', 0, 0, 48, rgba('#ffffff', 0.26), 0.08); c.restore(); }
    kinetic(words(s.manyWords), t, { x: X0 + 56, y: 1120, size: 58, weight: 700, fam: 'InterUI', color: th.sub, align: 'left', maxW: 600, bare: true, cap: true });
  } else fillRR(X0, 820, 710, 400, 30, rgba('#ffffff', 0.03));
};
K.rank = (s, T0, t, th) => {
  const max = Math.max(...s.items.map((it) => it.v));
  s.items.forEach((it, i) => {
    const Tk = t - it.at + 0.15, y = 462 + i * 162;
    fillRR(X0, y + 78, 710, 36, 18, rgba('#ffffff', 0.07));
    if (Tk < 0) return;
    const k = E.out(clamp(Tk / 0.8)), col = it.hi ? th.ok : th.fg;
    kinetic(words([it.at, it.to]), t, { x: X0 + 6, y: y + 54, size: 50, weight: 700, fam: 'InterUI', color: col, align: 'left', style: 'none', bare: true });
    fillRR(X0, y + 78, Math.max(36, 710 * (it.v / max) * k), 36, 18, it.hi ? th.ok : rgba(th.fg, 0.55));
    if (it.tag) kinetic(words(it.tag), t, { x: X1 - 120, y: y + 56, size: 56, weight: 400, fam: 'Bebas', color: th.ok, align: 'left', style: 'none', bare: true });
  });
};
// a working day as eight hour blocks: the ones lost to chores go grey on their word, and come back on theirs
K.hours = (s, T0, t, th) => {
  if (s.head) kinetic(words(s.head), t, { x: X0 + 4, y: 500, size: 60, weight: 700, fam: 'InterUI', color: th.fg, align: 'left', maxW: 700, lh: 68, bare: true });
  const bw = 152, gap = 34, x0 = CX - (4 * bw + 3 * gap) / 2, y0 = 560;
  for (let i = 0; i < 8; i++) {
    const x = x0 + (i % 4) * (bw + gap), y = y0 + Math.floor(i / 4) * (bw + 78);
    const L = (s.lost || []).find((l) => l.i === i);
    const kin = spring(T0 - i * 0.05, 2.2, 0.6);
    const kk = L ? clamp((t - L.at) / 0.35) * (1 - (L.back != null ? clamp((t - L.back) / 0.4) : 0)) : 0;
    c.save(); c.translate(x + bw / 2, y + bw / 2); c.scale(kin * (1 - 0.06 * kk), kin * (1 - 0.06 * kk));
    fillRR(-bw / 2, -bw / 2, bw, bw, 30, mix(th.accent, '#2b2f37', kk));
    c.save(); c.globalAlpha *= 1 - kk; ic('clock', 0, 0, 78, '#121418', 0.08); c.restore();
    if (L && kk > 0) { c.save(); c.globalAlpha *= kk; ic(L.icon, 0, 0, 78, '#aab0ba', 0.08); c.restore(); }
    c.restore();
    if (L && L.lab && t > L.at - 0.1) kinetic(words(L.lab), t, { x: x + bw / 2, y: y + bw + 44, size: 30, weight: 600, fam: 'InterUI', color: th.fgSub, align: 'center', style: 'none', bare: true });
  }
  if (s.foot) kinetic(words(s.foot), t, { x: X0 + 4, y: s.footY || 1130, size: s.footSize || 92, fam: 'Bebas', weight: 400, color: th.fg, key: s.key, keyColor: th.accent, align: 'left', maxW: 700, lh: (s.footSize || 92) * 0.98 });
};
// two hundred squares: almost all one kind, a few another, so a small percent can be seen. s: head, all, allWords, few { at, idx, num, from, to }
K.field = (s, T0, t, th) => {
  if (s.head) kinetic(words(s.head), t, { x: X0 + 4, y: 478, size: 54, weight: 700, fam: 'InterUI', color: th.fg, align: 'left', maxW: 700, lh: 62, bare: true });
  const cols = 20, cell = 35.5, gx = X0, gy = 584, few = s.few;
  for (let i = 0; i < 200; i++) {
    const cI = i % cols, r = Math.floor(i / cols), x = gx + cI * cell, y = gy + r * cell;
    const ka = clamp((t - s.all - (cI + r) * 0.014) / 0.25), isFew = few.idx.includes(i), kf = isFew ? clamp((t - few.at) / 0.35) : 0;
    const sc = 1 + 0.6 * Math.sin(Math.PI * Math.min(1, kf)) + 0.25 * kf;
    c.save(); c.translate(x + cell / 2, y + cell / 2); c.scale(sc, sc);
    fillRR(-13, -13, 26, 26, 7, kf > 0 ? mix('#d9dbd3', th.accent, kf) : mix(rgba('#ffffff', 0.1), '#d9dbd3', ka * 0.8));
    c.restore();
  }
  if (s.allWords) kinetic(words(s.allWords), t, { x: X0 + 4, y: 1010, size: 50, weight: 600, fam: 'InterUI', color: th.fg, align: 'left', maxW: 700, bare: true });
  const Tk = t - few.at + 0.15;
  if (Tk > 0) {
    checkText(few.num);
    const k = spring(Tk, 2.2, 0.5);
    c.save(); c.translate(X0, 1264); c.scale(lerp(0.6, 1, k), lerp(0.6, 1, k)); c.globalAlpha *= clamp(Tk / 0.15);
    fnt(250, 400, 'Bebas'); c.textAlign = 'left'; c.fillStyle = th.accent; c.fillText(few.num, 0, 0);
    c.restore();
    kinetic(words([few.from, few.to]), t, { x: X0 + 470, y: 1196, size: 52, weight: 700, fam: 'InterUI', color: th.fg, align: 'left', maxW: 240, lh: 60, bare: true });
  }
};
// what grows and what does not: three rows, a line that climbs for the first two and stays flat for the last
K.grow = (s, T0, t, th) => {
  (s.items || []).forEach((it, i) => {
    const Tk = t - it.at + 0.15, y = 470 + i * 275;
    fillRR(X0, y, 710, 240, 30, rgba('#ffffff', it.flat ? 0.1 : 0.05));
    if (Tk < 0) return;
    kinetic(words([it.at, it.to]), t, { x: X0 + 40, y: y + 78, size: 46, weight: 700, fam: 'InterUI', color: it.flat ? th.bad : th.fg, align: 'left', maxW: 390, lh: 54, style: 'none', bare: true });
    const k = E.inOut(clamp((Tk - 0.15) / 1.2)), x0 = X0 + 440, w = 220, yb = y + 190, col = it.flat ? th.bad : th.accent;
    c.strokeStyle = rgba('#ffffff', 0.12); c.lineWidth = 4; c.beginPath(); c.moveTo(x0, yb + 12); c.lineTo(x0 + w, yb + 12); c.stroke();
    c.strokeStyle = col; c.lineWidth = 12; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath();
    let px = x0, py = yb;
    for (let j = 0; j <= 40 * k; j++) { const u = j / 40; px = x0 + u * w; py = yb - (it.flat ? 0 : 130 * u * u); if (j) c.lineTo(px, py); else c.moveTo(px, py); }
    c.stroke(); circle(px, py, 15, col);
  });
};
// the same business seen in three places: a search result, a map, its own page; then the hours differ, a phone number is old, and doubt creeps in
// s: c1 c2 c3 (cards), lab1 lab2 lab3 (words under them), differ, old, doubt, doubtWords
K.agree = (s, T0, t, th) => {
  const doubt = s.doubt != null ? t - s.doubt + 0.1 : -1, shake = doubt > 0 ? Math.sin(doubt * 26) * 6 * (1 - clamp(doubt / 0.8)) : 0;
  [['c1', 'lab1', 'search'], ['c2', 'lab2', 'pin'], ['c3', 'lab3', 'house']].forEach(([ck, lk, icn], i) => {
    const x = X0 + i * 245, y = 500, w = 220, h = 360, Tk = s[ck] != null ? t - s[ck] + 0.15 : -1;
    if (Tk <= 0) { c.setLineDash([12, 10]); c.strokeStyle = rgba(th.fg, 0.18); c.lineWidth = 3; rr(x, y, w, h, 28); c.stroke(); c.setLineDash([]); return; }
    const k = spring(Tk, 2.2, 0.6);
    c.save(); c.translate(x + w / 2 + (i === 1 ? shake : -shake), y + h / 2); c.scale(k, k); c.globalAlpha *= clamp(Tk / 0.2);
    card(-w / 2, -h / 2, w, h, 28, th.paper, 0.3);
    circle(0, -h / 2 + 66, 40, rgba(th.ink, 0.08)); ic(icn, 0, -h / 2 + 66, 44, th.ink, 0.1);
    // the hours: a clock; on the map it shows another time
    const dk = i === 1 && s.differ != null ? clamp((t - s.differ) / 0.5) : 0, cy = -h / 2 + 176;
    circle(-50, cy, 34, '#ffffff'); c.strokeStyle = dk > 0 ? mix(th.ink, th.accent, dk) : th.ink; c.lineWidth = 5; c.beginPath(); c.arc(-50, cy, 34, 0, TAU); c.stroke();
    const hA = -Math.PI / 2 + lerp(Math.PI * 1.5, Math.PI * 1.83, E.out(dk)), mA = -Math.PI / 2;
    line(-50, cy, -50 + Math.cos(hA) * 18, cy + Math.sin(hA) * 18, th.ink, 5); line(-50, cy, -50 + Math.cos(mA) * 26, cy + Math.sin(mA) * 26, th.ink, 4);
    fillRR(-4, cy - 14, 76, 11, 5, rgba(th.ink, 0.4)); fillRR(-4, cy + 6, 56, 11, 5, rgba(th.ink, 0.25));
    // the phone number; on its own page it is old
    const ok2 = i === 2 && s.old != null ? clamp((t - s.old) / 0.4) : 0, py = -h / 2 + 276;
    fillRR(-86, py - 28, 172, 56, 28, ok2 > 0 ? mix(rgba(th.ink, 0.08), rgba(th.accent, 0.22), ok2) : rgba(th.ink, 0.08));
    ic('phone', -56, py, 28, ok2 > 0 ? mix(th.ink, th.accent, ok2) : th.ink, 0.12); fillRR(-30, py - 6, 96, 12, 6, rgba(th.ink, 0.45));
    [[dk, -50 + 30, cy - 30], [ok2, 72, py - 26]].forEach(([kk, bx, by]) => { if (kk <= 0) return; const q = spring(kk * 0.5, 2.4, 0.5); c.save(); c.translate(bx, by); c.scale(q, q); circle(0, 0, 18, th.accent); ic('x', 0, 0, 17, '#ffffff', 0.2); c.restore(); });
    c.restore();
    kinetic(words(s[lk]), t, { x: x + w / 2, y: y + h + 70, size: 56, weight: 400, fam: 'Bebas', color: th.fg, align: 'center', style: 'none', bare: true, cap: true, maxW: w, lh: 56 });
  });
  if (doubt > 0) {
    c.save(); c.globalAlpha *= clamp(doubt / 0.25);
    kinetic(words(s.doubtWords), t, { x: CX, y: 1230, size: 86, weight: 400, fam: 'Bebas', color: th.accent, align: 'center', style: 'slam', bare: true, maxW: 710 });
    c.restore();
  }
};
// customers who come back: the shop and the regular who walks in and out, then a year of visits, every six weeks and every season
// s: head, back, w1 (words), w2 (words)
K.again = (s, T0, t, th) => {
  kinetic(words(s.head), t, { x: X0 + 4, y: 520, size: 84, weight: 400, fam: 'Bebas', color: th.fg, align: 'left', maxW: 710, lh: 82 });
  const sk = spring(T0 - 0.2, 2.2, 0.6), sx = 300, sy = 700;
  c.save(); c.translate(sx, sy); c.scale(sk, sk); circle(0, 0, 76, th.accent); ic('store', 0, 0, 80, '#121418', 0.09); c.restore();
  line(sx + 100, sy + 60, 800, sy + 60, rgba('#ffffff', 0.1), 6);
  if (s.back != null && t > s.back - 0.2) {
    // the regular: walks over, goes in, comes out, and does it again
    const p = ((t - s.back + 0.2) * 0.42) % 1, q = p < 0.5 ? E.inOut(p * 2) : 1 - E.inOut((p - 0.5) * 2);
    const x = lerp(780, sx + 110, q), a = q > 0.96 ? 1 - (q - 0.96) / 0.04 * 0.7 : 1;
    c.save(); c.globalAlpha *= a * clamp((t - s.back + 0.2) / 0.3); circle(x, sy + 18, 40, rgba('#ffffff', 0.12)); ic('person', x, sy + 20, 62, th.fg, 0.1); c.restore();
    const visits = Math.floor((t - s.back + 0.2) * 0.42 + 0.5);
    for (let i = 0; i < Math.min(visits, 6); i++) circle(sx - 60 + i * 24, sy + 104, 8, th.ok);
  }
  // a year in two strips: a visit every six weeks, and one every season
  [['w1', 900, 9, 1, 12], ['w2', 1100, 4, 1.5, 18]].forEach(([wk, y, n, first, r]) => {
    if (s[wk] == null || t < s[wk][0] - 0.15) return;
    const Tk = t - s[wk][0] + 0.15;
    c.save(); c.globalAlpha *= clamp(Tk / 0.25);
    kinetic(words(s[wk]), t, { x: X0 + 4, y, size: 64, weight: 400, fam: 'Bebas', color: th.fg, align: 'left', style: 'none', bare: true, cap: true });
    for (let m = 0; m < 12; m++) fillRR(X0 + m * 59.5, y + 30, 54, 58, 8, rgba('#ffffff', 0.06));
    for (let i = 0; i < n; i++) {
      const mo = first + i * (12 / n) - 0.5, kk = spring(Tk - 0.2 - i * 0.12, 2.4, 0.5);
      if (kk <= 0) continue;
      c.save(); c.translate(X0 + mo * 59.5 + 27, y + 59); c.scale(kk, kk); circle(0, 0, r, wk === 'w1' ? th.accent : th.ok); c.restore();
    }
    c.restore();
  });
};
// a word and what it holds: five tiles, each on its word. s: head, items [{ at, to, icon }]
K.grid = (s, T0, t, th) => {
  kinetic(words(s.head), t, { x: X0 + 4, y: 560, size: 140, weight: 400, fam: 'Bebas', color: th.accent, align: 'left', style: 'slam', bare: true });
  (s.items || []).forEach((it, i) => {
    const full = i === 4, x = full ? X0 : X0 + (i % 2) * 365, y = 620 + Math.floor(i / 2) * 200, w = full ? 710 : 345, h = 176;
    const Tk = t - it.at + 0.15;
    if (Tk <= 0) { fillRR(x, y, w, h, 28, rgba('#ffffff', 0.03)); return; }
    const k = spring(Tk, 2.2, 0.6);
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(lerp(0.85, 1, k), lerp(0.85, 1, k)); c.globalAlpha *= clamp(Tk / 0.2);
    fillRR(-w / 2, -h / 2, w, h, 28, rgba('#ffffff', 0.08));
    circle(-w / 2 + 78, 0, 52, th.accent);
    if (it.icon === 'dog') dogFace(-w / 2 + 78, 4, 34, '#121418');
    else if (it.icon === 'people') { [-22, 22].forEach((dx) => ic('person', -w / 2 + 78 + dx, 8, 40, '#121418', 0.1)); ic('person', -w / 2 + 78, -6, 44, '#121418', 0.1); }
    else ic(it.icon, -w / 2 + 78, 0, 58, '#121418', 0.09);
    c.restore();
    const ws = words([it.at, it.to]), two = layout(ws, 56, 400, 'Bebas', w - 170).length > 1;
    kinetic(ws, t, { x: x + 150, y: y + (two ? 78 : 106), size: 56, weight: 400, fam: 'Bebas', color: th.fg, align: 'left', style: 'none', bare: true, cap: true, maxW: w - 170, lh: 54 });
  });
};
// businesses that open and close: fourteen shops, ten go dark on "closed", the rest keep the count growing
// s: head, key, closed, grow, growWords
K.tally = (s, T0, t, th) => {
  kinetic(words(s.head), t, { x: X0 + 4, y: 520, size: 90, weight: 400, fam: 'Bebas', color: th.fg, align: 'left', maxW: 710, lh: 86, key: s.key, keyColor: th.bad || th.accent });
  const gone = [0, 2, 3, 5, 6, 7, 9, 10, 12, 13];
  const gk = s.grow != null ? t - s.grow + 0.1 : -1;
  for (let i = 0; i < 14; i++) {
    const x = 180 + (i % 7) * 100, y = 680 + Math.floor(i / 7) * 112, k = spring(T0 - 0.1 - i * 0.04, 2.3, 0.55);
    if (k <= 0) continue;
    const isGone = gone.includes(i), dk = isGone && s.closed != null ? clamp((t - s.closed - gone.indexOf(i) * 0.06) / 0.3) : 0;
    const pulse = !isGone && gk > 0 ? 1 + 0.12 * Math.sin(Math.PI * clamp(gk / 0.5)) : 1;
    c.save(); c.translate(x, y + dk * 10); c.scale(k * pulse, k * pulse); c.globalAlpha *= 1 - 0.7 * dk;
    circle(0, 0, 42, mix(th.accent, '#2b2f37', dk)); ic('store', 0, 0, 46, mix('#121418', '#5b616b', dk), 0.1);
    c.restore();
  }
  if (gk > 0) {
    c.save(); c.globalAlpha *= clamp(gk / 0.25);
    kinetic(words(s.growWords), t, { x: X0 + 4, y: 990, size: 72, weight: 400, fam: 'Bebas', color: th.ok, align: 'left', style: 'none', bare: true, maxW: 710 });
    c.restore();
    for (let i = 0; i < 5; i++) {
      const hk = E.out(clamp((gk - 0.25 - i * 0.12) / 0.6)), hh = (70 + i * 40) * hk;
      fillRR(X0 + 40 + i * 140, 1250 - hh, 100, hh, 12, i === 4 ? th.ok : rgba(th.ok, 0.45));
    }
  }
};
const OPT_W = 540;   // the widest a point inside an option bubble may run
// an ad that sends people to a page that is not ready: a slow page, no prices, no way to book; then the ad sends more
K.lands = (s, T0, t, th) => {
  const ek = spring(T0, 1.8, 0.7), more = s.more != null && t > s.more ? E.out(clamp((t - s.more) / 0.6)) : 0;
  const ax = 300, ay = 524, px = 125, py = 790, pw = 350, ph = 520;
  // the ad
  c.save(); c.translate(ax, ay); c.scale(ek * (1 + 0.04 * Math.sin(t * 5) * more), ek * (1 + 0.04 * Math.sin(t * 5) * more));
  c.scale(1.12, 1.12); card(-150, -66, 300, 132, 22, th.ok, 0.3);
  poly([-112, -12, -112, 14, -84, 14, -40, 40, -40, -38, -84, -12], th.ink); fillRR(-100, 14, 20, 30, 6, th.ink);
  for (let i = 0; i < 3; i++) { c.strokeStyle = rgba(th.ink, 0.75); c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.arc(-40, 0, 26 + i * 18, -0.6, 0.6); c.stroke(); }
  T('Ad', 96, 22, { size: 62, weight: 400, fam: 'Bebas', color: th.ink, align: 'center' });
  c.restore();
  // the phone it sends them to
  c.save(); c.translate(0, (1 - ek) * 700);
  fillRR(px, py, pw, ph, 44, '#1d2026'); c.strokeStyle = rgba('#ffffff', 0.3); c.lineWidth = 4; rr(px, py, pw, ph, 44); c.stroke();
  c.save(); rr(px + 14, py + 14, pw - 28, ph - 28, 32); c.clip(); c.fillStyle = '#f4ead8'; c.fillRect(px, py, pw, ph);
  const k1 = s.a1 != null ? clamp((t - s.a1 + 0.1) / 0.3) : 0, k2 = s.a2 != null ? clamp((t - s.a2 + 0.1) / 0.3) : 0, k3 = s.a3 != null ? clamp((t - s.a3 + 0.1) / 0.3) : 0;
  // 1: the page that is still loading
  fillRR(px + 34, py + 44, pw - 68, 150, 16, mix('#e6dcc8', '#d9cdb6', k1));
  for (let i = 0; i < 10; i++) { const a = t * 3.2 + i * TAU / 10; circle(px + pw / 2 + Math.cos(a) * 30, py + 119 + Math.sin(a) * 30, 6, rgba(th.ink, 0.12 + 0.07 * ((i + Math.floor(t * 5)) % 10))); }
  // 2: the list with no prices
  for (let i = 0; i < 3; i++) { const y = py + 226 + i * 50; fillRR(px + 34, y, 150 - i * 18, 16, 8, rgba(th.ink, 0.55)); c.setLineDash([7, 7]); c.strokeStyle = mix(rgba(th.ink, 0.25), th.accent, k2); c.lineWidth = 3; rr(px + pw - 110, y - 8, 76, 32, 10); c.stroke(); c.setLineDash([]); }
  // 3: no way to book
  c.setLineDash([10, 9]); c.strokeStyle = mix(rgba(th.ink, 0.25), th.accent, k3); c.lineWidth = 4; rr(px + 34, py + 392, pw - 68, 76, 38); c.stroke(); c.setLineDash([]);
  c.restore();
  [[k1, py + 119], [k2, py + 276], [k3, py + 430]].forEach(([k, y], i) => { if (k <= 0) return; const kk = spring((t - [s.a1, s.a2, s.a3][i]) + 0.1, 2.4, 0.5); c.save(); c.translate(px + pw - 6, y); c.scale(kk, kk); circle(0, 0, 32, th.accent); ic('x', 0, 0, 30, '#ffffff', 0.17); c.restore(); });
  c.restore();
  // what is wrong, in the narrator's words
  [['a1', 'w1', py + 119], ['a2', 'w2', py + 276], ['a3', 'w3', py + 430]].forEach(([key, wk, y]) => {
    if (s[key] == null || t < s[key] - 0.1) return;
    const kk = spring(t - s[key] + 0.1, 2.2, 0.6);
    c.save(); c.translate(524 + (1 - kk) * 80, y); c.globalAlpha *= clamp((t - s[key] + 0.1) / 0.2);
    kinetic(words(s[wk]), t, { x: 0, y: 22, size: 64, weight: 400, fam: 'Bebas', color: th.fg, align: 'left', style: 'none', bare: true, cap: true, maxW: 340, lh: 64 });
    c.restore();
  });
  // the people the ad sends: they reach the page and turn away
  const n = 7 + Math.round(9 * more);
  for (let i = 0; i < n; i++) {
    const p = ((t * (0.34 + 0.1 * more) + i / n) % 1), q = clamp(p / 0.55), r = clamp((p - 0.55) / 0.45);
    const sx = lerp(ax - 40 + (i % 4) * 34, px + pw / 2 + ((i * 37) % 160) - 80, E.inOut(q)), sy2 = lerp(ay + 96, py - 30, q);
    const dir = i % 2 ? 1 : -1, x = r > 0 ? sx + dir * r * (120 + (i % 4) * 26) : sx, y = r > 0 ? py - 30 - Math.sin(r * Math.PI) * 60 - r * 30 : sy2;
    if (x < 70) continue;
    circle(x, y, 15, r > 0 ? rgba(th.accent, 1 - r) : rgba(th.fg, Math.min(1, p * 8)));
  }
  if (s.more != null && t > s.more - 0.1) {
    c.save(); c.globalAlpha *= clamp((t - s.more + 0.1) / 0.25);
    kinetic(words(s.moreWords), t, { x: 660, y: 500, size: 64, weight: 400, fam: 'Bebas', color: th.ok, align: 'center', bare: true, cap: true, maxW: 380, lh: 60 });
    c.restore();
  }
};
// a tower and a small shop: the tool that started in the tower, the answer that now lives in the shop, and the night it works through
K.skyline = (s, T0, t, th) => {
  const ek = spring(T0, 1.6, 0.72), gy = 1210;
  const hop = s.shop != null ? E.inOut(clamp((t - s.shop) / 0.9)) : 0, nk = s.night != null ? E.inOut(clamp((t - s.night + 0.2) / 0.9)) : 0;
  // night comes down
  if (nk > 0) { c.fillStyle = rgba('#05070a', 0.5 * nk); c.fillRect(0, 0, 1080, 1920); c.save(); c.globalAlpha *= nk; ic('moon', 770, 650, 100, '#f3f3ee', 0.07); [[560, 640], [660, 720], [470, 700], [640, 600]].forEach(([sx, sy2], i) => sparkle(sx, sy2, 9 + 3 * Math.sin(t * 2 + i), rgba('#ffffff', 0.8))); c.restore(); }
  c.fillStyle = rgba('#ffffff', 0.08); c.fillRect(60, gy, 960, 6);
  c.save(); c.translate(0, (1 - ek) * 800);
  // the tower
  const tx = 130, tw = 250, ty = 660;
  fillRR(tx, ty, tw, gy - ty, 10, '#262a32'); fillRR(tx + tw / 2 - 5, ty - 70, 10, 70, 4, '#262a32'); circle(tx + tw / 2, ty - 74, 9, th.bad || '#ff6b4a');
  for (let i = 0; i < 40; i++) { const r = Math.floor(i / 4), cI = i % 4, lit = ((i * 7 + 3) % 5) < 3 && T0 > 0.3 + ((i * 13) % 40) * 0.02; fillRR(tx + 26 + cI * 54, ty + 30 + r * 56, 36, 34, 5, lit ? mix(th.accent, '#262a32', 0.25 + 0.5 * nk) : rgba('#ffffff', 0.07)); }
  // the shop
  const sx0 = 470, sw = 270, sy0 = 940;
  fillRR(sx0, sy0, sw, gy - sy0, 8, '#e9e2d2'); fillRR(sx0 + 150, sy0 + 110, 80, gy - sy0 - 110, 6, '#6f4d2e'); circle(sx0 + 166, sy0 + 196, 6, '#e9c98c');
  const glowK = Math.max(hop > 0.9 ? 1 : 0, 0) * (0.75 + 0.25 * Math.sin(t * 3));
  fillRR(sx0 + 30, sy0 + 110, 96, 90, 8, hop > 0.9 ? mix('#bcd7ea', th.accent, 0.75) : '#8fa9bd');
  if (glowK > 0) glow(sx0 + 78, sy0 + 155, 150, th.accent, 0.3 * glowK, 'lighter');
  for (let i = 0; i < 6; i++) { c.fillStyle = i % 2 ? '#f3f3ee' : (th.bad || '#ff6b4a'); c.beginPath(); c.moveTo(sx0 - 16 + i * 50.3, sy0 + 20); c.lineTo(sx0 - 16 + (i + 1) * 50.3, sy0 + 20); c.lineTo(sx0 - 26 + (i + 1) * 53.7, sy0 + 86); c.lineTo(sx0 - 26 + i * 53.7, sy0 + 86); c.closePath(); c.fill(); }
  fillRR(sx0 - 10, sy0 - 4, sw + 20, 28, 8, '#c9c2b2');
  c.restore();
  // the answer: a spark that starts on the tower and hops to the shop
  if (s.spark != null && t > s.spark - 0.1) {
    const k = spring(t - s.spark + 0.1, 2.3, 0.5), bx = lerp(tx + tw / 2 + 96, sx0 + sw / 2, hop), by = lerp(ty + 20, sy0 - 96, hop) - Math.sin(Math.PI * hop) * 170;
    c.save(); c.translate(bx, by); c.scale(k, k);
    glow(0, 0, 120, th.accent, 0.35, 'lighter');
    card(-62, -52, 124, 96, 30, th.accent, 0.3); poly([-26, 40, 10, 40, -22, 72], th.accent);
    sparkle(0, -4, 34 + 4 * Math.sin(t * 6), '#121418');
    c.restore();
  }
  // words
  if (s.top) {
    const cur = [...s.top].reverse().find((x) => t >= x.at - 0.1);
    if (cur) kinetic(words([cur.from, cur.to]), t, { x: CX, y: 470, size: cur.size || 84, weight: 400, fam: 'Bebas', color: th.fg, align: 'center', key: cur.key, keyColor: th.accent, bare: true, cap: true, maxW: 700, lh: (cur.size || 84) * 1.0 });
  }
  if (s.label && t > s.label[0] - 0.1) kinetic(words(s.label), t, { x: sx0 + sw / 2, y: gy + 70, size: 54, weight: 400, fam: 'Bebas', color: th.accent, align: 'center', bare: true, cap: true });
  // the two things it does at night
  (s.badges || []).forEach((b, i) => {
    if (t < b.at - 0.1) return;
    const k = spring(t - b.at + 0.1, 2.3, 0.5), bx = [sx0 - 20, sx0 + sw + 30][i], by = sy0 - 70 + i * 20;
    c.save(); c.translate(bx, by); c.scale(k, k); circle(0, 0, 60, '#f3f3ee'); ic(b.icon, 0, 0, 62, '#121418', 0.1); circle(42, -42, 26, th.accent); ic('check', 42, -42, 26, '#121418', 0.18); c.restore();
  });
};
function cloudShape(x, y, s, fill, stroke) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const blobs = [[-120, 20, 70], [-50, -40, 90], [50, -30, 80], [125, 20, 66], [0, 30, 80]];
  if (stroke) { c.fillStyle = stroke; blobs.forEach(([bx, by, r]) => { c.beginPath(); c.arc(bx, by, r + 7, 0, TAU); c.fill(); }); fillRR(-127, 20, 259, 74, 30, stroke); }
  c.fillStyle = fill; blobs.forEach(([bx, by, r]) => { c.beginPath(); c.arc(bx, by, r, 0, TAU); c.fill(); }); fillRR(-120, 20, 245, 66, 26, fill);
  c.restore();
}
// the cloud in plain pictures: three things leave the one computer in the back office, live online, and are there in the truck and at the kitchen table
K.cloud = (s, T0, t, th) => {
  const ek = spring(T0, 1.6, 0.72), up = s.lift != null ? E.inOut(clamp((t - s.lift) / 1.0)) : 0, away = s.away != null ? E.inOut(clamp((t - s.away) / 0.6)) : 0;
  const cx = CX, cy = 760, by = 1150, files = ['pencil', 'calendar', 'card'];
  // the cloud
  c.save(); c.globalAlpha *= clamp(T0 / 0.3); cloudShape(cx, cy + Math.sin(t * 1.1) * 4, 1.55, '#1d2026', up > 0.6 ? th.accent : rgba('#ffffff', 0.25)); c.restore();
  // the computer in the back office
  if (away < 1) {
    c.save(); c.globalAlpha *= (1 - away) * clamp(T0 / 0.3); c.translate(-away * 200, (1 - ek) * 600);
    fillRR(170, by + 60, 420, 22, 8, '#3a3f49'); fillRR(200, by + 82, 22, 80, 6, '#2c3038'); fillRR(540, by + 82, 22, 80, 6, '#2c3038');
    fillRR(250, by - 190, 280, 200, 16, '#cfc8b8'); fillRR(270, by - 172, 240, 150, 8, up > 0.5 ? '#2a2e36' : '#3b4f63'); fillRR(350, by + 10, 80, 30, 6, '#b3ac9c'); fillRR(310, by + 36, 160, 24, 8, '#cfc8b8');
    if (s.not != null && t > s.not - 0.05) { const k = spring(t - s.not + 0.05, 2.4, 0.5); c.save(); c.translate(548, by - 150); c.scale(k, k); circle(0, 0, 40, th.bad || '#ff6b4a'); ic('x', 0, 0, 38, '#121418', 0.17); c.restore(); }
    c.restore();
  }
  // the three files: on the screen, then up in the cloud
  files.forEach((icn, i) => {
    const d = clamp((up * 1.3 - i * 0.15)), k = E.inOut(d), x0 = 320 + i * 70, y0 = by - 98, x1 = cx - 160 + i * 160, y1 = cy - 14;
    const x = lerp(x0, x1, k), y = lerp(y0, y1, k) - Math.sin(Math.PI * k) * 90, sc = lerp(0.5, 1, k);
    c.save(); c.globalAlpha *= clamp(T0 / 0.3 - 0.5 - i * 0.2) * (away > 0 && k < 0.05 ? 1 - away : 1); c.translate(x, y); c.scale(sc, sc);
    fillRR(-52, -52, 104, 104, 22, k > 0.9 ? th.accent : '#f3f3ee'); ic(icn, 0, 0, 60, '#121418', 0.1);
    c.restore();
    const lab = s.names && s.names[i];
    if (lab != null && t > lab - 0.1) kinetic(words([lab, lab]), t, { x: x1, y: y1 + 104, size: 42, weight: 400, fam: 'Bebas', color: th.fg, align: 'center', bare: true, cap: true });
  });
  // where they are now
  (s.places || []).forEach((p, i) => {
    if (t < p.at - 0.1) return;
    const k = spring(t - p.at + 0.1, 2.2, 0.55), px = [280, 680][i], py = by - 20;
    const lk = E.out(clamp((t - p.at) / 0.5));
    c.strokeStyle = rgba(th.accent, 0.8); c.lineWidth = 6; c.lineCap = 'round'; c.setLineDash([4, 18]); c.beginPath(); c.moveTo(lerp(cx, px, 0.25), cy + 150); c.lineTo(lerp(lerp(cx, px, 0.25), px, lk), lerp(cy + 150, py - 110, lk)); c.stroke(); c.setLineDash([]);
    const dp = (t * 0.9 + i * 0.4) % 1; circle(lerp(lerp(cx, px, 0.25), px, dp), lerp(cy + 150, py - 110, dp), 9, th.accent);
    c.save(); c.translate(px, py); c.scale(k, k); circle(0, 0, 96, '#f3f3ee'); ic(p.icon, 0, 0, 104, '#121418', 0.075); c.restore();
    kinetic(words([p.from, p.to]), t, { x: px, y: py + 160, size: 46, weight: 400, fam: 'Bebas', color: th.accent, align: 'center', bare: true, cap: true, style: 'none' });
  });
  if (s.top) {
    const cur = [...s.top].reverse().find((x) => t >= x.at - 0.1);
    if (cur) kinetic(words([cur.from, cur.to]), t, { x: CX, y: 462, size: cur.size || 64, weight: 400, fam: 'Bebas', color: th.fg, align: 'center', key: cur.key, keyColor: th.accent, bare: true, cap: true, maxW: 700, lh: (cur.size || 64) * 1.0 });
  }
};
function bubbleSize(m) {
  const maxW = 560;
  const lines = m.text ? layoutText(m.text, 44, 500, maxW) : [];
  let h = lines.length * 56 + 46, w = Math.min(690, Math.max(...lines.map((l) => l.w), 0) + 60);
  if (m.rich) { const rh = { log: 330, night: 130, option: 0 }[m.rich.kind] ?? 0; h += rh; w = Math.max(w, 560); }
  let hAt = null;
  if (m.rich && m.rich.kind === 'option') {
    // the bubble grows as each point is said, so it never sits half empty
    // a long point wraps onto a second line instead of running out of the bubble
    const rows = [...(m.rich.pros || []), ...(m.rich.cons || [])].map((r) => Object.assign({ ls: layoutBal(r.text, 36, 600, OPT_W) }, r)), base = h;
    const rh = (r) => 66 + (r.ls.length - 1) * 44;
    h += 40 + rows.reduce((a, r) => a + rh(r), 0);
    w = Math.max(w, 620, Math.min(690, Math.max(0, ...rows.map((r) => Math.max(...r.ls.map((l) => l.w)))) + 132));
    hAt = (t) => { let a = 0, any = 0; for (const r of rows) { const k = r.at != null ? E.inOut(clamp((t - r.at + 0.25) / 0.3)) : 1; a += rh(r) * k; any = Math.max(any, k); } return base + 40 * any + a; };
  }
  return { lines, w, h, hAt };
}
function layoutText(s, size, weight, maxW) {
  const ws = s.split(' '); const out = []; let cur = '';
  for (const w of ws) { const nx = cur ? cur + ' ' + w : w; if (cur && TW(nx, size, weight) > maxW) { out.push({ s: cur, w: TW(cur, size, weight) }); cur = w; } else cur = nx; }
  if (cur) out.push({ s: cur, w: TW(cur, size, weight) });
  return out;
}
// two lines of about the same length, the first the longer, so no word is left alone
function layoutBal(s, size, weight, maxW) {
  const ls = layoutText(s, size, weight, maxW);
  if (ls.length !== 2) return ls;
  const ws = s.split(' '); let best = ls, bd = Math.abs(ls[0].w - ls[1].w);
  for (let i = 1; i < ws.length; i++) {
    const a = ws.slice(0, i).join(' '), b = ws.slice(i).join(' '), wa = TW(a, size, weight), wb = TW(b, size, weight);
    if (wa <= maxW && wb <= maxW && wa >= wb && wa - wb < bd) { bd = wa - wb; best = [{ s: a, w: wa }, { s: b, w: wb }]; }
  }
  return best;
}
function richBody(m, x, y, w, t, th, ink) {
  const r = m.rich;
  if (r.kind === 'log') {
    fillRR(x, y, w, 310, 22, rgba('#ffffff', 0.16));
    for (let i = 0; i < 4; i++) {
      const ry = y + 24 + i * 70, missed = i !== 2;
      const k = clamp((t - (r.at || 0) - i * 0.25) / 0.3);
      c.save(); c.globalAlpha *= k;
      ic(missed ? 'missed' : 'phone', x + 50, ry + 30, 34, missed ? '#ffb3b5' : '#ffffff', 0.11);
      fillRR(x + 96, ry + 18, 200 - i * 20, 16, 8, rgba('#ffffff', 0.7));
      fillRR(x + 96, ry + 44, 120, 10, 5, rgba('#ffffff', 0.35));
      if (missed && i === 3) { ic('moon', x + w - 60, ry + 30, 30, '#ffe39a'); }
      c.restore();
    }
  } else if (r.kind === 'night') {
    fillRR(x, y, w, 110, 22, rgba('#ffffff', 0.16));
    ic('moon', x + 56, y + 55, 44, '#ffe39a');
    ic('missed', x + 130, y + 55, 34, '#ffb3b5', 0.11);
    fillRR(x + 190, y + 36, 180, 16, 8, rgba('#ffffff', 0.7)); fillRR(x + 190, y + 64, 110, 10, 5, rgba('#ffffff', 0.35));
  } else if (r.kind === 'option') {
    let yy = y + 10;
    const row = (txt, good, at) => {
      const k = at != null ? clamp((t - at + 0.1) / 0.3) : 1;
      c.save(); c.globalAlpha *= k;
      circle(x + 30, yy + 26, 22, good ? th.ok : th.bad);
      ic(good ? 'check' : 'x', x + 30, yy + 26, 22, '#ffffff', 0.18);
      const ls = layoutBal(txt, 36, 600, OPT_W);
      ls.forEach((l, i) => T(l.s, x + 68, yy + 40 + i * 44, { size: 36, weight: 600, color: ink }));
      c.restore(); yy += 66 + (ls.length - 1) * 44;
    };
    (r.pros || []).forEach((p) => row(p.text, true, p.at));
    (r.cons || []).forEach((p) => row(p.text, false, p.at));
  }
}
K.dm = (s, T0, t, th) => {
  // app bar
  const top = 380;
  fillRR(X0 - 10, top, 730, 100, 28, '#ffffff');
  ic('back', X0 + 34, top + 50, 40, th.sub, 0.11);
  circle(X0 + 110, top + 50, 32, '#d9dcef'); ic('person', X0 + 110, top + 52, 34, '#8a8fb0', 0.09);
  T('Owner', X0 + 160, top + 62, { size: 36, weight: 700, color: th.ink });
  circle(X0 + 680, top + 50, 10, th.ok);
  // bubbles
  const msgs = (s.msgs || []).map((m) => Object.assign({ size: bubbleSize(m) }, m));
  const floor = 1300, gap = 22;
  // total height of what has arrived, with each new bubble growing in
  let total = 0;
  const shown = [];
  for (const m of msgs) {
    const Tk = m.zero ? Math.max(t - m.at, 1) : t - m.at;
    const typing = m.side === 'out' && Tk > -0.75 && Tk < 0;
    if (Tk < 0 && !typing) continue;
    const grow = typing ? 1 : spring(Tk, 2.2, 0.75);
    const h = typing ? 84 : m.size.hAt ? m.size.hAt(t) : m.size.h;
    shown.push({ m, Tk, typing, h, grow });
    total += h * Math.min(1, grow) + gap;
  }
  c.save(); rr(X0 - 20, top + 110, 760, floor - top - 110, 0); c.clip();
  let y = Math.min(top + 140, floor - total);
  for (const b of shown) {
    const { m, Tk, typing, h, grow } = b;
    const w = typing ? 150 : m.size.w;
    const out = m.side === 'out';
    const x = out ? X1 - w : X0;
    const col = out ? th.accent : '#ffffff', ink = out ? '#ffffff' : th.ink;
    c.save(); c.globalAlpha *= clamp(typing ? (Tk + 0.75) / 0.2 : Tk / 0.15);
    const sc = typing ? 1 : lerp(0.85, 1, clamp(grow));
    c.translate(out ? x + w : x, y + h); c.scale(sc, sc); c.translate(-(out ? x + w : x), -(y + h));
    if (!out) { c.save(); c.globalAlpha *= 0.12; fillRR(x + 6, y + 10, w, h, 34, '#20243a'); c.restore(); }
    fillRR(x, y, w, h, 34, col);
    if (m.hi && !typing) { c.strokeStyle = '#ffd04a'; c.lineWidth = 6; rr(x - 3, y - 3, w + 6, h + 6, 36); c.stroke(); }
    if (typing) for (let i = 0; i < 3; i++) circle(x + 45 + i * 30, y + 42 + Math.sin(t * 9 - i * 0.8) * 6, 10, rgba('#ffffff', 0.85));
    else {
      m.size.lines.forEach((l, i) => T(l.s, x + 30, y + 64 + i * 56, { size: 44, weight: 500, color: ink }));
      if (m.rich) richBody(m, x + 20, y + 46 + m.size.lines.length * 56, w - 40, t, th, ink);
    }
    c.restore();
    y += h * Math.min(1, grow) + gap;
  }
  c.restore();
};

export const KINDS = K;
