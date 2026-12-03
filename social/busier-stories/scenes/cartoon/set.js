// set.js: the kitchen, painted. Gouache blocks with dry-brush streaks and no ink line (ink is for what acts),
// in two layers per shot for parallax: the back wall (window, counter, fridge, calendar) and the table with the floor.
// Two moods of the same room: night (cold wall, warm lamp pool) and dawn (the payoff, sun through the window).
import { TAU, clamp, lerp, smooth, n1, n2, hash, rng, spline, ell, quad, poly, rrect, trace, fillPts, streaks, canvas, mixc, alpha, INK } from './ink.js';
import { label, letter, mug } from './props.js';

export const PAL = {
  night: {
    wall0: '#13263a', wall1: '#255060', glow: [255, 190, 104, 0.34], stripe: 0.04,
    tile: '#2e5c6a', tile2: '#27505f', grout: '#183443', trim: '#40727a',
    ctop: '#8a7c92', cab: '#2f4262', cab2: '#263654', knob: '#cdbb98',
    frame: '#c3cfc6', frameSh: '#6c8894', sill: '#a8b8b4',
    table0: '#dba05c', table1: '#9a6549', table2: '#4c3348', grain: ['#eebb74', '#b7773f', '#f4c98a', '#8f5a40'], apron: '#734839', apron2: '#3b2836', leg: '#3b2836',
    floor0: '#121627', floor1: '#1c2440', fridge: '#86aaa0', fridgeSh: '#507682', metal: '#a7bbc3', metalSh: '#5c7486', shelf: '#6a4a44', shelfSh: '#3f2c38',
  },
  dawn: {
    wall0: '#6e5484', wall1: '#e79c80', glow: [255, 222, 150, 0.55], stripe: 0.05,
    tile: '#e0a08c', tile2: '#d08f86', grout: '#a9686f', trim: '#f6c3a0',
    ctop: '#f0d2bc', cab: '#8d6c96', cab2: '#785a84', knob: '#f3dba8',
    frame: '#fff4dc', frameSh: '#e6a98c', sill: '#fbe0bd',
    table0: '#f6c47c', table1: '#cc8650', table2: '#8c5648', grain: ['#ffd795', '#d99558', '#ffe3ac', '#b56f47'], apron: '#a05f45', apron2: '#6b3d40', leg: '#5c3540',
    floor0: '#35263f', floor1: '#473354', fridge: '#d6e6cf', fridgeSh: '#9db4b3', metal: '#f0e2cf', metalSh: '#b99a9a', shelf: '#a8684c', shelfSh: '#70424a',
  },
};

function vgrad(g, x, y0, y1, stops) { const gr = g.createLinearGradient(x, y0, x, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; }
function soft(g, x, y, r, c, a) { const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},${a})`); gr.addColorStop(1, `rgba(${c[0]},${c[1]},${c[2]},0)`); g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2); }
// a painted block: flat fill, rough dry-brush edge, streaks of nearby tones
function block(g, pts, col, o = {}) {
  const rough = pts.map((p, i) => [p[0] + n1(i * 0.9, o.seed || 1) * (o.rough ?? 1.2), p[1] + n1(i * 0.9 + 40, o.seed || 1) * (o.rough ?? 1.2)]);
  fillPts(g, rough, col);
  if (o.tones) { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const p of pts) { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); x1 = Math.max(x1, p[0]); y1 = Math.max(y1, p[1]); } g.save(); trace(g, rough); g.clip(); streaks(g, [x0, y0, x1, y1], o.tones, { seed: o.seed || 1, n: o.n ?? 14, len: o.len ?? (x1 - x0) * 0.7, wid: o.wid ?? (y1 - y0) * 0.3, alpha: o.alpha ?? 0.16, angle: o.angle ?? 0 }); g.restore(); }
}
const R = (x, y, w, h) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], 16);

// ---------------------------------------------------------------- the window: a city outside
export function paintSky(g, win, mood, seed = 5) {
  const { x, y, w, h } = win; const r = rng(seed); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip();
  const lights = [];
  if (mood === 'night') {
    g.fillStyle = vgrad(g, x, y, y + h, [[0, '#0b0f2e'], [0.55, '#1a2a66'], [1, '#41509a']]); g.fillRect(x, y, w, h);
    streaks(g, [x, y, x + w, y + h], ['#22357a', '#0c1236', '#4a5bab'], { seed, n: 26, len: w * 0.8, wid: h * 0.07, alpha: 0.22 });
    for (let i = 0; i < 46; i++) { const sx = x + r() * w, sy = y + r() * h * 0.6, sr = 0.8 + r() * 1.5; g.fillStyle = `rgba(255,250,225,${0.4 + r() * 0.6})`; g.beginPath(); g.arc(sx, sy, sr, 0, TAU); g.fill(); }
    const mx = x + w * 0.24, my = y + h * 0.2, mr = w * 0.075; soft(g, mx, my, mr * 4.5, [200, 215, 255], 0.3); g.fillStyle = '#f6f0cf'; g.beginPath(); g.arc(mx, my, mr, 0, TAU); g.fill(); g.fillStyle = '#16225c'; g.beginPath(); g.arc(mx + mr * 0.42, my - mr * 0.2, mr * 0.9, 0, TAU); g.fill();
  } else {
    g.fillStyle = vgrad(g, x, y, y + h, [[0, '#7f8fd2'], [0.36, '#f2a98a'], [0.66, '#ffcf86'], [1, '#fff0b4']]); g.fillRect(x, y, w, h);
    streaks(g, [x, y, x + w, y + h * 0.6], ['#ffd9a8', '#f79f86', '#a59bd6', '#fff0c8'], { seed, n: 30, len: w * 0.9, wid: h * 0.05, alpha: 0.3 });
    const sx = x + w * (win.sun ?? 0.6), sy = y + h * 0.8; soft(g, sx, sy, w * 0.9, [255, 244, 190], 0.85); g.fillStyle = '#fffbe0'; g.beginPath(); g.arc(sx, sy, w * 0.13, 0, TAU); g.fill();
    for (let i = 0; i < 5; i++) { const cx = x + r() * w, cy = y + h * (0.12 + r() * 0.4), cw = w * (0.2 + r() * 0.3); g.fillStyle = `rgba(255,${200 + r() * 40},${190 + r() * 30},0.75)`; g.beginPath(); g.ellipse(cx, cy, cw, h * 0.018, 0, 0, TAU); g.fill(); g.fillStyle = 'rgba(214,120,130,0.5)'; g.beginPath(); g.ellipse(cx + 6, cy + h * 0.014, cw * 0.8, h * 0.01, 0, 0, TAU); g.fill(); }
  }
  // two rows of buildings
  const rows = mood === 'night' ? [['#1b2a66', 0.5, 0.9], ['#0b1030', 0.3, 1]] : [['#c98a98', 0.5, 0.9], ['#5b3d70', 0.3, 1]];
  rows.forEach(([col, top, dens], ri) => {
    let bx = x - 10; while (bx < x + w) {
      const bw = w * (0.09 + r() * 0.12), bh = h * (top * (0.35 + r() * 0.75)); const by = y + h - bh;
      g.fillStyle = col; g.fillRect(bx, by, bw, bh + 2);
      if (r() > 0.6) { g.fillRect(bx + bw * 0.3, by - bh * 0.1, bw * 0.4, bh * 0.1 + 1); if (ri === 1 && r() > 0.4) { g.fillRect(bx + bw * 0.48, by - bh * 0.1 - h * 0.07, 2.5, h * 0.07); lights.push({ x: bx + bw * 0.49 + 1, y: by - bh * 0.1 - h * 0.07, kind: 'beacon' }); } }
      if (mood === 'dawn' && ri === 1) { g.fillStyle = 'rgba(255,214,150,0.5)'; g.fillRect(bx + bw - 3, by, 3, bh); }
      const cw = bw / 5, ch = h * 0.034; for (let cx = bx + cw * 0.7; cx < bx + bw - cw * 0.8; cx += cw) for (let cy = by + ch * 0.8; cy < y + h - ch; cy += ch * 1.5) {
        const on = r() < (mood === 'night' ? 0.34 : 0.1) * dens; if (!on) continue; const warm = r() > 0.25; const c = ri === 0 ? (warm ? '#d9b574' : '#8fbfd8') : (warm ? '#ffd98a' : '#a8e4ff');
        g.fillStyle = c; g.fillRect(cx, cy, cw * 0.56, ch * 0.8); if (r() < 0.22) lights.push({ x: cx, y: cy, w: cw * 0.56, h: ch * 0.8, c, off: col, ph: r() * 50, kind: 'win' });
      }
      bx += bw + r() * 4;
    }
  });
  g.restore(); return lights;
}
export function skyLife(ctx, win, t, mood) { // a few windows go dark and light again; the beacon blinks; on ones
  for (const l of win.lights || []) {
    if (l.kind === 'beacon') { const on = (t * 0.9 + 0.2) % 1 < 0.45; if (on) { ctx.fillStyle = 'rgba(255,90,80,0.35)'; ctx.beginPath(); ctx.arc(l.x, l.y, 8, 0, TAU); ctx.fill(); ctx.fillStyle = '#ff6a5c'; ctx.beginPath(); ctx.arc(l.x, l.y, 3, 0, TAU); ctx.fill(); } }
    else { const k = Math.floor((t + l.ph) / 2.3); if (hash(k * 3.7 + l.ph) < (mood === 'night' ? 0.4 : 0.7)) { ctx.fillStyle = l.off; ctx.fillRect(l.x - 0.5, l.y - 0.5, l.w + 1, l.h + 1); } }
  }
}

// ---------------------------------------------------------------- back wall
export function paintBack(L, mood, RS = 1.25) {
  const pal = PAL[mood]; const c = canvas(Math.round(1080 * RS), Math.round(1920 * RS)); const g = c.getContext('2d'); g.scale(RS, RS);
  const by = L.table.by; const dado = L.dado;
  g.fillStyle = vgrad(g, 0, 0, dado, [[0, pal.wall0], [1, pal.wall1]]); g.fillRect(0, 0, 1080, dado + 2);
  for (let x = 14; x < 1080; x += 58) { g.fillStyle = `rgba(255,255,255,${pal.stripe})`; g.fillRect(x, 0, 24, dado); g.fillStyle = `rgba(0,0,20,${pal.stripe})`; g.fillRect(x + 24, 0, 3, dado); }
  streaks(g, [0, 0, 1080, dado], [pal.wall0, pal.wall1, mixc(pal.wall1, '#ffffff', 0.15)], { seed: 11, n: 90, len: 520, wid: 36, alpha: 0.13 });
  if (L.glow) soft(g, L.glow.x, L.glow.y, L.glow.r, pal.glow, pal.glow[3]);
  // window
  if (L.win) {
    const w = L.win; const fr = w.f || 16;
    block(g, R(w.x - fr, w.y - fr, w.w + fr * 2, w.h + fr * 2), pal.frame, { tones: [pal.frameSh, '#ffffff'], seed: 3, n: 8, alpha: 0.2 });
    w.lights = paintSky(g, w, mood, 5);
    g.fillStyle = pal.frame; g.fillRect(w.x + w.w / 2 - fr * 0.3, w.y, fr * 0.6, w.h); g.fillRect(w.x, w.y + w.h * 0.46, w.w, fr * 0.6);
    g.fillStyle = alpha(pal.frameSh, 0.8); g.fillRect(w.x, w.y, w.w, 5); g.fillRect(w.x, w.y, 5, w.h); g.fillRect(w.x + w.w / 2 + fr * 0.3, w.y, 3, w.h); g.fillRect(w.x, w.y + w.h * 0.46 + fr * 0.6, w.w, 3);
    block(g, R(w.x - fr - 14, w.y + w.h + fr - 2, w.w + fr * 2 + 28, 20), pal.sill, { tones: [pal.frameSh], seed: 4, n: 5 });
    g.fillStyle = 'rgba(8,10,30,0.28)'; g.fillRect(w.x - fr - 10, w.y + w.h + fr + 18, w.w + fr * 2 + 20, 9);
    // valance: a strip of cloth with scallops
    const vy = w.y - fr - 6, vh = w.h * 0.17; g.fillStyle = mood === 'night' ? '#8d4a56' : '#e2705e'; g.beginPath(); g.moveTo(w.x - fr - 12, vy); g.lineTo(w.x + w.w + fr + 12, vy); g.lineTo(w.x + w.w + fr + 12, vy + vh); const ns = 7; for (let i = ns; i > 0; i--) { const x1 = w.x - fr - 12 + (w.w + fr * 2 + 24) * (i - 1) / ns; const xm = x1 + (w.w + fr * 2 + 24) / ns / 2; g.quadraticCurveTo(xm, vy + vh + 24, x1, vy + vh); } g.closePath(); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.13)'; for (let i = 0; i < ns * 2; i++) g.fillRect(w.x - fr - 12 + (w.w + fr * 2 + 24) * i / (ns * 2), vy, (w.w + fr * 2 + 24) / (ns * 4), vh + 6);
    g.fillStyle = mood === 'night' ? '#4a2c44' : '#9a4a50'; g.fillRect(w.x - fr - 18, vy - 7, w.w + fr * 2 + 36, 9);
    // a plant on the sill
    const px = w.x + w.w * 0.84, py = w.y + w.h + fr - 2; g.fillStyle = mood === 'night' ? '#b0603e' : '#e0825a'; g.beginPath(); g.moveTo(px - 22, py - 34); g.lineTo(px + 22, py - 34); g.lineTo(px + 16, py); g.lineTo(px - 16, py); g.fill();
    const leaf = mood === 'night' ? ['#1f5a4a', '#2c7a5c'] : ['#3f8a5a', '#6fb86a']; for (let i = 0; i < 7; i++) { const a = -Math.PI / 2 + (i - 3) * 0.33, l = 44 + hash(i) * 30; g.fillStyle = leaf[i % 2]; g.beginPath(); g.ellipse(px + Math.cos(a) * l * 0.5, py - 34 + Math.sin(a) * l * 0.5, l * 0.52, 9, a, 0, TAU); g.fill(); }
  }
  // backsplash tiles and counter
  const cy = L.counterY ?? by - 150;
  g.fillStyle = pal.tile; g.fillRect(0, dado, 1080, cy - dado + 4);
  const ts = L.tile || 56; for (let ty = dado; ty < cy; ty += ts) for (let tx = ((ty - dado) / ts % 2) * ts / 2 - ts; tx < 1080; tx += ts) { const hv = hash2i(tx, ty); if (hv > 0.5) { g.fillStyle = alpha(pal.tile2, 0.9); g.fillRect(tx, ty, ts, ts); } if (hv > 0.93) { g.fillStyle = alpha(pal.trim, 0.55); g.fillRect(tx, ty, ts, ts); } g.fillStyle = 'rgba(255,255,255,0.05)'; g.fillRect(tx + 4, ty + 4, ts - 12, 5); }
  g.strokeStyle = pal.grout; g.lineWidth = 2.5; for (let ty = dado; ty < cy; ty += ts) { g.beginPath(); g.moveTo(0, ty); g.lineTo(1080, ty); g.stroke(); for (let tx = ((ty - dado) / ts % 2) * ts / 2 - ts; tx < 1080; tx += ts) { g.beginPath(); g.moveTo(tx, ty); g.lineTo(tx, ty + ts); g.stroke(); } }
  block(g, R(0, dado - 12, 1080, 14), pal.trim, { tones: [pal.wall1], seed: 6, n: 6 });
  streaks(g, [0, dado, 1080, cy], [pal.tile, pal.grout, pal.trim], { seed: 13, n: 40, len: 400, wid: 30, alpha: 0.1 });
  // counter
  block(g, R(0, cy + 16, 1080, by - cy + 40), pal.cab, { tones: [pal.cab2, mixc(pal.cab, '#ffffff', 0.1)], seed: 8, n: 26, len: 300, wid: 40, alpha: 0.2 });
  for (let x = 30; x < 1080; x += 250) { g.fillStyle = pal.cab2; g.fillRect(x, cy + 34, 220, by - cy); g.fillStyle = alpha('#ffffff', 0.05); g.fillRect(x + 8, cy + 42, 204, 5); g.fillStyle = pal.knob; g.beginPath(); g.arc(x + 196, cy + 66, 7, 0, TAU); g.fill(); }
  block(g, R(-4, cy, 1088, 20), pal.ctop, { tones: ['#ffffff', pal.cab], seed: 9, n: 10, alpha: 0.14 });
  g.fillStyle = 'rgba(6,8,28,0.3)'; g.fillRect(0, cy + 20, 1080, 9);
  // things on the counter (kept to the edges; the centre belongs to the actors)
  for (const it of L.counter || []) counterItem(g, it, cy, pal, mood);
  // shelf for the TV
  if (L.shelf) { const s = L.shelf; g.fillStyle = 'rgba(6,8,28,0.25)'; g.fillRect(s.x + 8, s.y + 16, s.w - 6, 12); block(g, R(s.x, s.y, s.w, 16), pal.shelf, { tones: [pal.shelfSh, '#ffffff'], seed: 2, n: 6, alpha: 0.18 }); for (const bx of [s.x + 36, s.x + s.w - 52]) { g.fillStyle = pal.shelfSh; g.beginPath(); g.moveTo(bx, s.y + 16); g.lineTo(bx + 16, s.y + 16); g.lineTo(bx + 4, s.y + 56); g.lineTo(bx, s.y + 56); g.fill(); } }
  // calendar: the year, set in type
  if (L.cal) { const k = L.cal; const w = k.w, h = w * 1.3; g.save(); g.translate(k.x, k.y); g.rotate(k.rot || -0.03);
    g.fillStyle = 'rgba(6,8,28,0.3)'; g.fillRect(5, 7, w, h); g.fillStyle = mood === 'night' ? '#d9d6c8' : '#fff6e2'; g.fillRect(0, 0, w, h); g.fillStyle = '#c8362e'; g.fillRect(0, 0, w, h * 0.34);
    label(g, '2008', w / 2, h * 0.27, h * 0.25, { font: 'Oswald', weight: 700, fill: '#fff6e2' });
    g.fillStyle = 'rgba(60,70,110,0.5)'; for (let r = 0; r < 4; r++) for (let q = 0; q < 6; q++) g.fillRect(w * 0.1 + q * w * 0.14, h * 0.42 + r * h * 0.13, w * 0.09, h * 0.07);
    g.fillStyle = '#c8362e'; g.fillRect(w * 0.1 + 3 * w * 0.14, h * 0.42 + 1 * h * 0.13, w * 0.09, h * 0.07);
    g.fillStyle = '#3a2c36'; g.beginPath(); g.arc(w / 2, -4, 5, 0, TAU); g.fill(); g.restore(); }
  // fridge
  if (L.fridge) { const f = L.fridge; block(g, rrect(f.x, f.y, 260, by - f.y + 60, 26), pal.fridge, { tones: [pal.fridgeSh, '#ffffff'], seed: 15, n: 16, len: 300, wid: 50, alpha: 0.14, angle: 1.57 });
    g.fillStyle = alpha(pal.fridgeSh, 0.9); g.fillRect(f.x, f.y + (f.split || 190), 260, 7); g.fillStyle = pal.metal; g.fillRect(f.x + 22, f.y + (f.split || 190) - 96, 12, 70); g.fillRect(f.x + 22, f.y + (f.split || 190) + 32, 12, 110);
    const notes = [['#f6e7a8', 70, 40, 0.06], ['#f2a79a', 96, 96, -0.08], ['#bfe0e8', 60, 250, 0.04]]; for (const [col, nx, ny, rt] of notes) { g.save(); g.translate(f.x + nx, f.y + ny); g.rotate(rt); g.fillStyle = mood === 'night' ? mixc(col, '#3a5a7a', 0.35) : col; g.fillRect(0, 0, 46, 46); g.fillStyle = 'rgba(40,50,90,0.45)'; for (let i = 0; i < 3; i++) g.fillRect(7, 12 + i * 10, 32 - i * 8, 3); g.fillStyle = '#c8362e'; g.beginPath(); g.arc(23, 3, 5, 0, TAU); g.fill(); g.restore(); }
    g.fillStyle = 'rgba(6,8,28,0.22)'; g.fillRect(f.x - 12, f.y + 20, 12, by - f.y); }
  // corner darkness: the room falls away from the light
  if (mood === 'night') { const vg = g.createRadialGradient(L.glow ? L.glow.x : 540, L.glow ? L.glow.y + 300 : 800, 300, 540, 800, 1250); vg.addColorStop(0, 'rgba(6,8,30,0)'); vg.addColorStop(1, 'rgba(6,8,30,0.6)'); g.fillStyle = vg; g.fillRect(0, 0, 1080, 1920); }
  return c;
}
const hash2i = (x, y) => hash(Math.round(x) * 0.731 + Math.round(y) * 1.913);
function counterItem(g, it, cy, pal, mood) {
  const x = it.x, s = it.s || 1; const dk = (c) => (mood === 'night' ? mixc(c, '#1f3a56', 0.42) : c);
  g.save(); g.translate(x, cy); g.scale(s, s);
  g.fillStyle = 'rgba(6,8,28,0.25)'; g.beginPath(); g.ellipse(0, 2, 60, 7, 0, 0, TAU); g.fill();
  if (it.k === 'toaster') { fillPts(g, rrect(-56, -74, 112, 74, 18), dk('#cfd6da')); fillPts(g, rrect(-56, -30, 112, 30, 10), dk('#9aa7b2')); g.fillStyle = dk('#3a2c36'); g.fillRect(-36, -78, 30, 7); g.fillRect(6, -78, 30, 7); g.fillStyle = dk('#e8c58a'); g.fillRect(-34, -92, 26, 16); g.fillStyle = 'rgba(255,255,255,0.22)'; g.fillRect(-46, -66, 10, 30); }
  else if (it.k === 'kettle') { g.fillStyle = dk('#d9584a'); g.beginPath(); g.ellipse(0, -36, 48, 40, 0, 0, TAU); g.fill(); g.fillRect(-44, -30, 88, 30); g.strokeStyle = dk('#3a2c36'); g.lineWidth = 8; g.beginPath(); g.arc(0, -70, 30, Math.PI * 1.05, Math.PI * 1.95); g.stroke(); g.fillStyle = dk('#d9584a'); g.beginPath(); g.moveTo(40, -52); g.lineTo(72, -70); g.lineTo(70, -58); g.lineTo(44, -34); g.fill(); g.fillStyle = 'rgba(255,255,255,0.25)'; g.beginPath(); g.ellipse(-22, -50, 7, 16, 0.4, 0, TAU); g.fill(); }
  else if (it.k === 'jar') { fillPts(g, rrect(-30, -84, 60, 84, 12), dk('#b9d6d2')); g.fillStyle = dk('#e8c58a'); g.fillRect(-26, -50, 52, 46); g.fillStyle = dk('#7a4f3a'); g.fillRect(-32, -96, 64, 16); g.fillStyle = 'rgba(255,255,255,0.3)'; g.fillRect(-20, -76, 7, 60); }
  else if (it.k === 'utensils') { g.strokeStyle = dk('#b9a48a'); g.lineWidth = 7; g.lineCap = 'round'; for (const [a, l] of [[-0.3, 120], [0.05, 134], [0.34, 112]]) { g.beginPath(); g.moveTo(0, -50); g.lineTo(Math.sin(a) * l, -50 - Math.cos(a) * l); g.stroke(); } g.fillStyle = dk('#b9a48a'); g.beginPath(); g.ellipse(Math.sin(-0.3) * 128, -50 - Math.cos(-0.3) * 128, 13, 19, -0.3, 0, TAU); g.fill(); g.beginPath(); g.ellipse(Math.sin(0.34) * 118, -50 - Math.cos(0.34) * 118, 16, 12, 0.34, 0, TAU); g.fill(); fillPts(g, rrect(-30, -64, 60, 64, 10), dk('#5f8fb5')); g.fillStyle = dk('#fbf6ea'); g.fillRect(-30, -40, 60, 8); }
  else if (it.k === 'plates') { for (let i = 0; i < 4; i++) { g.fillStyle = dk(i % 2 ? '#e8e0cf' : '#fbf6ea'); g.beginPath(); g.ellipse(-30 + i * 20, -44, 9, 44, 0.12, 0, TAU); g.fill(); } g.fillStyle = dk('#7a4f3a'); g.fillRect(-52, -12, 104, 12); }
  g.restore();
}

// ---------------------------------------------------------------- table and floor
export function tablePoly(L) { const t = L.table; return [[t.inset, t.by], [1080 - t.inset, t.by], [1080 + t.over, t.fy], [-t.over, t.fy]]; }
export function paintFront(L, mood, RS = 1.25) {
  const pal = PAL[mood]; const c = canvas(Math.round(1080 * RS), Math.round(1920 * RS)); const g = c.getContext('2d'); g.scale(RS, RS);
  const t = L.table; const by = t.by, fy = t.fy;
  // floor under and in front of the table
  g.fillStyle = vgrad(g, 0, fy - 60, 1920, [[0, pal.floor0], [1, pal.floor1]]); g.fillRect(0, by + 20, 1080, 1920 - by);
  const hz = fy - 240; for (let r = 0; r < 9; r++) { const y0 = fy + 20 + r * r * 7 + r * 16, y1 = fy + 20 + (r + 1) * (r + 1) * 7 + (r + 1) * 16; for (let q = -8; q < 9; q++) { if ((q + r) & 1) continue; const xa = (y) => 540 + (q * 150) * ((y - hz) / 500), xb = (y) => 540 + ((q + 1) * 150) * ((y - hz) / 500); g.fillStyle = alpha(pal.floor1, 0.9); g.beginPath(); g.moveTo(xa(y0), y0); g.lineTo(xb(y0), y0); g.lineTo(xb(y1), y1); g.lineTo(xa(y1), y1); g.fill(); } }
  streaks(g, [0, fy, 1080, 1920], [pal.floor0, pal.floor1, '#000010'], { seed: 21, n: 40, len: 500, wid: 50, alpha: 0.16 });
  // legs
  for (const lx of [t.legX ?? 40, 1080 - (t.legX ?? 40) - 44]) block(g, R(lx, fy + 30, 44, 1920 - fy), pal.leg, { tones: [pal.apron], seed: 4, n: 5, angle: 1.57 });
  // under-table darkness
  g.fillStyle = vgrad(g, 0, fy, fy + 420, [[0, 'rgba(5,6,22,0.72)'], [1, 'rgba(5,6,22,0.18)']]); g.fillRect(0, fy, 1080, 1920 - fy);
  return c;
}
// the table top is its own cache so legs and chairs can be drawn between floor and top
export function paintTop(L, mood, RS = 1.25) {
  const pal = PAL[mood]; const c = canvas(Math.round(1080 * RS), Math.round(1920 * RS)); const g = c.getContext('2d'); g.scale(RS, RS);
  const t = L.table; const by = t.by, fy = t.fy; const tp = tablePoly(L);
  // apron
  block(g, poly([[-t.over, fy - 2], [1080 + t.over, fy - 2], [1080 + t.over, fy + (t.apron ?? 64)], [-t.over, fy + (t.apron ?? 64)]], 20), pal.apron, { tones: [pal.apron2, pal.table1], seed: 5, n: 14, len: 500, wid: 20, alpha: 0.2 });
  g.fillStyle = alpha(pal.apron2, 0.85); g.fillRect(-t.over, fy + (t.apron ?? 64) - 12, 1080 + t.over * 2, 14);
  // top
  g.save(); trace(g, poly(tp, 20)); g.clip();
  const lg = g.createRadialGradient(t.px ?? 540, (by + fy) / 2 - 30, 40, t.px ?? 540, (by + fy) / 2, 760); lg.addColorStop(0, pal.table0); lg.addColorStop(0.55, pal.table1); lg.addColorStop(1, pal.table2); g.fillStyle = lg; g.fillRect(-100, by - 10, 1300, fy - by + 20);
  streaks(g, [-60, by, 1140, fy], pal.grain, { seed: 31, n: 120, len: 620, wid: 9, alpha: 0.17, jit: 0.03 });
  streaks(g, [-60, by, 1140, fy], [pal.table2, pal.table0], { seed: 32, n: 40, len: 700, wid: 30, alpha: 0.1, jit: 0.02 });
  g.strokeStyle = alpha(pal.table2, 0.4); g.lineWidth = 3; for (let i = 1; i < 4; i++) { const y = lerp(by, fy, Math.pow(i / 4, 1.5)); g.beginPath(); g.moveTo(-100, y); g.lineTo(1200, y); g.stroke(); }
  // a mug ring and a few knots
  g.strokeStyle = alpha(pal.table2, 0.3); g.lineWidth = 4; g.beginPath(); g.ellipse(t.ringX ?? 860, lerp(by, fy, 0.5), 30, 13, 0, 0, TAU); g.stroke();
  g.fillStyle = 'rgba(255,240,200,0.32)'; g.fillRect(-100, by, 1300, 4);
  g.restore();
  // front lip highlight
  g.fillStyle = alpha(pal.grain[2], 0.75); g.fillRect(-t.over, fy - 6, 1080 + t.over * 2, 6);
  return c;
}
