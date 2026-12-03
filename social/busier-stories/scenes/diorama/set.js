// set.js: the cutaway kitchen corner and every prop. All words on screen are set here, in code:
// 2008, ELECTION 2008 (TV), NO (letters), OBAMA O's, CAP'N McCAIN'S (boxes), $40 (tag). Nothing else.
import * as THREE from 'three';
import { PAL, hex, matte, glow, mesh, rbox, sph, cyl, cap, slab, at, blob, halo, canvas, ctex, V3, DEG, rng, clamp, lerp, sstep, wob } from './kit.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const ROOM = { X0: -2.4, X1: 2.4, Z0: -2.2, Z1: 2.2, WH: 4.0, T: 0.22 };
export const TABLE = { x: 0.25, z: 0, w: 1.7, d: 1.2, y: 1.0 };
export const SLOT = V3(-1.7, 1.3, -2.08);
export const TVPOS = V3(0.7, 2.37, -1.58);

const C = (c) => hex(c);

// ------------------------------------------------------------------ textures
function floorTex() {
  return ctex(canvas(1024, 1024, (g, w, h) => {
    const r = rng(11); g.fillStyle = C(PAL.wood); g.fillRect(0, 0, w, h);
    const rows = 11, ph = h / rows;
    for (let i = 0; i < rows; i++) {
      let x = -r() * 300; while (x < w) { const len = 260 + r() * 260; const k = 0.9 + r() * 0.2;
        g.fillStyle = `rgba(${k > 1 ? '255,225,180' : '95,50,25'},${Math.abs(k - 1) * 0.9})`; g.fillRect(x, i * ph, len, ph);
        g.fillStyle = 'rgba(92,48,28,0.5)'; g.fillRect(x + len - 2, i * ph, 3, ph); x += len; }
      g.fillStyle = 'rgba(92,48,28,0.55)'; g.fillRect(0, i * ph - 1.5, w, 3);
    }
    // baked occlusion toward the two walls (left edge = left wall, top edge = back wall)
    let gr = g.createLinearGradient(0, 0, 260, 0); gr.addColorStop(0, 'rgba(40,24,60,0.5)'); gr.addColorStop(1, 'rgba(40,24,60,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    gr = g.createLinearGradient(0, 0, 0, 260); gr.addColorStop(0, 'rgba(40,24,60,0.5)'); gr.addColorStop(1, 'rgba(40,24,60,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  }));
}
function wallTex(mirror) {
  return ctex(canvas(512, 512, (g, w, h) => {
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h);
    let gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(30,26,80,0.0)'); gr.addColorStop(0.55, 'rgba(30,26,80,0.08)'); gr.addColorStop(1, 'rgba(30,26,80,0.42)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    const x0 = mirror ? w : 0, x1 = mirror ? w - 170 : 170; gr = g.createLinearGradient(x0, 0, x1, 0); gr.addColorStop(0, 'rgba(30,26,80,0.45)'); gr.addColorStop(1, 'rgba(30,26,80,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  }));
}
function labelObama() {
  return ctex(canvas(560, 800, (g, w, h) => {
    const gr = g.createRadialGradient(w / 2, 300, 40, w / 2, 300, 560); gr.addColorStop(0, '#5a6ee0'); gr.addColorStop(1, C(PAL.blueDeep)); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // sunburst rays behind the name
    g.save(); g.translate(w / 2, 300); g.fillStyle = 'rgba(245,232,204,0.09)'; for (let i = 0; i < 14; i++) { g.rotate(Math.PI * 2 / 14); g.beginPath(); g.moveTo(0, 0); g.lineTo(-52, -700); g.lineTo(52, -700); g.fill(); } g.restore();
    // stripes and stars at the foot
    g.fillStyle = C(PAL.coral); g.fillRect(0, h - 120, w, 120); g.fillStyle = C(PAL.cream); g.fillRect(0, h - 126, w, 12); g.fillRect(0, h - 78, w, 14); g.fillRect(0, h - 36, w, 14);
    const star = (x, y, r, col) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.fill(); };
    star(70, 70, 26, C(PAL.cream)); star(w - 70, 70, 26, C(PAL.cream)); star(124, 112, 13, C(PAL.mustard)); star(w - 124, 112, 13, C(PAL.mustard));
    // bowl of rings
    g.fillStyle = C(PAL.blueDeep); g.beginPath(); g.ellipse(w / 2, 668, 190, 22, 0, 0, 7); g.fill();
    const ring = (x, y, r, a) => { g.save(); g.translate(x, y); g.rotate(a); g.lineWidth = r * 0.62; g.strokeStyle = C(PAL.mustardDeep); g.beginPath(); g.ellipse(0, 3, r, r * 0.72, 0, 0, 7); g.stroke(); g.strokeStyle = C(PAL.mustard); g.beginPath(); g.ellipse(0, 0, r, r * 0.72, 0, 0, 7); g.stroke(); g.restore(); };
    [[190, 520, 30, 0.3], [262, 498, 32, -0.2], [338, 508, 30, 0.5], [398, 530, 28, -0.4], [226, 548, 30, 0.1], [304, 545, 32, 0.6], [364, 556, 28, -0.1], [150, 548, 24, 0.7], [282, 462, 26, 0.2], [430, 470, 20, 0.4], [120, 468, 18, -0.5]].forEach((r) => ring(...r));
    g.fillStyle = C(PAL.cream); g.beginPath(); g.moveTo(96, 560); g.lineTo(w - 96, 560); g.quadraticCurveTo(w - 110, 676, w / 2, 676); g.quadraticCurveTo(110, 676, 96, 560); g.fill();
    g.fillStyle = C(PAL.creamDim); g.beginPath(); g.moveTo(96, 560); g.lineTo(w - 96, 560); g.lineTo(w - 99, 580); g.lineTo(99, 580); g.fill();
    // the name
    const word = (txt, y, size, col, sk) => { g.save(); g.translate(w / 2, y); g.transform(1, -0.07, sk, 1, 0, 0); g.font = `700 ${size}px "Oswald"`; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round';
      g.fillStyle = C(PAL.ink); g.fillText(txt, 7, 9); g.strokeStyle = C(PAL.ink); g.lineWidth = 16; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); };
    word('OBAMA', 232, 168, C(PAL.cream), -0.1); word("O's", 420, 196, C(PAL.mustard), -0.1);
  }));
}
function labelMcCain() {
  return ctex(canvas(560, 800, (g, w, h) => {
    const gr = g.createRadialGradient(w / 2, 300, 40, w / 2, 300, 560); gr.addColorStop(0, '#f47a5e'); gr.addColorStop(1, C(PAL.coralDeep)); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.save(); g.translate(w / 2, 300); g.fillStyle = 'rgba(245,232,204,0.1)'; for (let i = 0; i < 14; i++) { g.rotate(Math.PI * 2 / 14); g.beginPath(); g.moveTo(0, 0); g.lineTo(-52, -700); g.lineTo(52, -700); g.fill(); } g.restore();
    g.fillStyle = C(PAL.blueDeep); g.fillRect(0, h - 120, w, 120); g.fillStyle = C(PAL.cream); g.fillRect(0, h - 126, w, 12);
    const star = (x, y, r, col) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.fill(); };
    for (let i = 0; i < 5; i++) star(80 + i * 100, h - 56, 26, C(PAL.cream));
    star(70, 66, 24, C(PAL.cream)); star(w - 70, 66, 24, C(PAL.cream));
    g.fillStyle = C(PAL.coralDeep); g.beginPath(); g.ellipse(w / 2, 668, 190, 22, 0, 0, 7); g.fill();
    const puff = (x, y, r) => { g.fillStyle = C(PAL.mustardDeep); g.beginPath(); g.arc(x, y + 3, r, 0, 7); g.fill(); g.fillStyle = C(PAL.mustard); g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.arc(x - r * 0.3, y - r * 0.3, r * 0.3, 0, 7); g.fill(); };
    [[180, 530, 30], [250, 512, 34], [322, 520, 32], [392, 536, 30], [215, 552, 30], [290, 550, 32], [356, 558, 28], [146, 552, 24], [276, 474, 22], [424, 486, 18], [126, 480, 16]].forEach((r) => puff(...r));
    g.fillStyle = C(PAL.cream); g.beginPath(); g.moveTo(96, 560); g.lineTo(w - 96, 560); g.quadraticCurveTo(w - 110, 676, w / 2, 676); g.quadraticCurveTo(110, 676, 96, 560); g.fill();
    g.fillStyle = C(PAL.creamDim); g.beginPath(); g.moveTo(96, 560); g.lineTo(w - 96, 560); g.lineTo(w - 99, 580); g.lineTo(99, 580); g.fill();
    const word = (txt, y, size, col, sk) => { g.save(); g.translate(w / 2, y); g.transform(1, -0.07, sk, 1, 0, 0); g.font = `700 ${size}px "Oswald"`; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round';
      g.fillStyle = C(PAL.ink); g.fillText(txt, 6, 8); g.strokeStyle = C(PAL.ink); g.lineWidth = 15; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); };
    word("CAP'N", 218, 150, C(PAL.cream), -0.1); word("McCAIN'S", 392, 128, C(PAL.mustard), -0.1);
  }));
}
function boxBack(col, deep) { return ctex(canvas(280, 400, (g, w, h) => { g.fillStyle = C(col); g.fillRect(0, 0, w, h); g.fillStyle = C(deep); for (let i = 0; i < 7; i++) g.fillRect(36, 70 + i * 34, w - 72 - (i % 3) * 30, 10); g.fillStyle = C(PAL.cream); g.fillRect(36, 320, 90, 50); })); }
function letterTex(i) {
  return ctex(canvas(448, 304, (g, w, h) => {
    g.fillStyle = C(PAL.cream); g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(120,100,80,0.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 0); g.lineTo(w / 2, h * 0.52); g.lineTo(w, 0); g.stroke();
    g.fillStyle = 'rgba(120,100,80,0.28)'; for (let k = 0; k < 3; k++) g.fillRect(40, 226 + k * 20, 130 - k * 26, 8);
    g.save(); g.translate(w / 2 + 34, h / 2 + 18); g.rotate([-0.14, 0.1, -0.06][i % 3]);
    g.strokeStyle = C(PAL.coral); g.lineWidth = 14; g.lineJoin = 'round'; g.strokeRect(-128, -84, 256, 168);
    g.fillStyle = C(PAL.coral); g.font = '400 178px "Bebas Neue"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('NO', 2, 10); g.restore();
  }));
}
function tagTex() {
  return ctex(canvas(384, 256, (g, w, h) => {
    g.fillStyle = C(PAL.cream); g.fillRect(0, 0, w, h);
    g.strokeStyle = C(PAL.coral); g.lineWidth = 8; g.strokeRect(18, 18, w - 36, h - 36);
    g.fillStyle = C(PAL.coral); g.font = '400 206px "Bebas Neue"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$40', w / 2 + 22, h / 2 + 12);
    g.fillStyle = C(PAL.ink); g.beginPath(); g.arc(42, h / 2, 13, 0, 7); g.fill();
  }));
}
function plainBoxTex() { return ctex(canvas(210, 300, (g, w, h) => { g.fillStyle = C(PAL.creamDim); g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(160,130,90,0.35)'; g.fillRect(24, 34, w - 48, 16); g.fillRect(24, 62, w - 90, 12); g.strokeStyle = 'rgba(160,130,90,0.55)'; g.lineWidth = 12; g.beginPath(); g.ellipse(w / 2, 180, 46, 46, 0, 0, 7); g.stroke(); g.fillStyle = 'rgba(160,130,90,0.35)'; g.fillRect(24, 250, w - 48, 14); })); }
function posterTex() { return ctex(canvas(256, 320, (g, w, h) => { g.fillStyle = C(PAL.cream); g.fillRect(0, 0, w, h); g.fillStyle = C(PAL.mustard); g.beginPath(); g.arc(w / 2, 130, 62, 0, 7); g.fill(); g.fillStyle = C(PAL.teal); g.beginPath(); g.moveTo(0, 250); g.quadraticCurveTo(70, 150, 150, 230); g.quadraticCurveTo(200, 170, 256, 220); g.lineTo(256, 320); g.lineTo(0, 320); g.fill(); g.fillStyle = C(PAL.coral); g.beginPath(); g.moveTo(0, 280); g.quadraticCurveTo(120, 220, 256, 270); g.lineTo(256, 320); g.lineTo(0, 320); g.fill(); })); }
function tileTex() { return ctex(canvas(384, 256, (g, w, h) => { g.fillStyle = C(PAL.cream); g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(150,130,110,0.5)'; g.lineWidth = 4; for (let x = 0; x <= w; x += 64) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y <= h; y += 64) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(30,26,80,0)'); gr.addColorStop(1, 'rgba(30,26,80,0.25)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); })); }

// ------------------------------------------------------------------ the TV broadcast (no person, ever: a podium, flags, bunting, the year)
function drawTV(g, t, w, h) {
  const cutT = [0, 1.75, 3.4, 5.15, 7.02, 8.6, 10.4, 12.3, 99]; let k = 0; while (t >= cutT[k + 1]) k++;
  const mode = k % 2;   // 0: the year card, 1: the stage
  const lt = t - cutT[k];
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2f3da6'); gr.addColorStop(1, '#1b2266'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  const star = (x, y, r, col) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5 + t * 0.2, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.fill(); };
  const bunting = (y) => { for (let i = 0; i < 6; i++) { const x = (i + 0.5) * w / 6; for (let j = 0; j < 3; j++) { g.fillStyle = [C(PAL.coral), C(PAL.cream), '#5a6ee0'][j]; g.beginPath(); g.moveTo(x, y); g.arc(x, y, w / 12 - j * 7, 0, Math.PI); g.fill(); } } };
  if (mode === 0) {
    g.save(); g.translate(w / 2, h / 2); g.fillStyle = 'rgba(245,232,204,0.1)'; g.rotate(t * 0.25); for (let i = 0; i < 12; i++) { g.rotate(Math.PI / 6); g.beginPath(); g.moveTo(0, 0); g.lineTo(-22, -300); g.lineTo(22, -300); g.fill(); } g.restore();
    g.fillStyle = C(PAL.coral); g.fillRect(0, h - 54, w, 54); g.fillStyle = C(PAL.cream); g.fillRect(0, h - 60, w, 8); g.fillRect(0, h - 30, w, 8);
    const s = 1 + 0.04 * Math.exp(-lt * 5);
    g.save(); g.translate(w / 2, h / 2 - 8); g.scale(s, s); g.font = '400 150px "Bebas Neue"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#141a55'; g.fillText('2008', 5, 12); g.fillStyle = C(PAL.cream); g.fillText('2008', 0, 6); g.restore();
    star(34, 30, 15, C(PAL.mustard)); star(w - 34, 30, 15, C(PAL.mustard));
  } else {
    bunting(0);
    // flags either side, waving
    for (const s of [-1, 1]) { const x = w / 2 + s * 104; g.fillStyle = C(PAL.creamDim); g.fillRect(x - 3, 52, 6, 150);
      for (let i = 0; i < 5; i++) { g.fillStyle = i % 2 ? C(PAL.cream) : C(PAL.coral); g.beginPath(); const y0 = 58 + i * 11; g.moveTo(x, y0); for (let u = 0; u <= 1.001; u += 0.1) g.lineTo(x + s * u * 62, y0 + Math.sin(u * 5 - t * 5 + s) * 5 * u); for (let u = 1; u >= -0.001; u -= 0.1) g.lineTo(x + s * u * 62, y0 + 11.5 + Math.sin(u * 5 - t * 5 + s) * 5 * u); g.fill(); }
      g.fillStyle = '#3e4fb8'; g.fillRect(s > 0 ? x : x - 26, 58, 26, 24); }
    // empty podium with microphones
    g.fillStyle = '#12174a'; g.fillRect(0, 196, w, 44);
    g.fillStyle = C(PAL.wood); g.beginPath(); g.moveTo(w / 2 - 44, 126); g.lineTo(w / 2 + 44, 126); g.lineTo(w / 2 + 34, 214); g.lineTo(w / 2 - 34, 214); g.fill();
    g.fillStyle = C(PAL.woodDeep); g.fillRect(w / 2 - 52, 116, 104, 14);
    star(w / 2, 166, 20, C(PAL.cream));
    g.strokeStyle = C(PAL.ink); g.lineWidth = 3.5; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(w / 2 + s * 14, 116); g.lineTo(w / 2 + s * 20, 92); g.stroke(); g.fillStyle = C(PAL.ink); g.beginPath(); g.arc(w / 2 + s * 21, 89, 5.5, 0, 7); g.fill(); }
    // confetti drifting
    const r = rng(5); for (let i = 0; i < 26; i++) { const x = r() * w, sp = 20 + r() * 30, y = ((r() * 240 + t * sp) % 200); g.fillStyle = [C(PAL.coral), C(PAL.cream), C(PAL.mustard)][i % 3]; g.fillRect(x + Math.sin(t * 3 + i) * 5, y, 5, 3); }
    // lower third
    g.fillStyle = C(PAL.coral); g.fillRect(0, 202, w, 38); g.fillStyle = C(PAL.cream); g.fillRect(0, 199, w, 4);
    g.font = '700 27px "Oswald"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = C(PAL.cream); g.fillText('ELECTION 2008', w / 2, 222);
  }
  // scan lines, a slow roll bar and a cut flash
  g.fillStyle = 'rgba(10,10,40,0.16)'; for (let y = 0; y < h; y += 4) g.fillRect(0, y, w, 1.5);
  const ry = ((t * 46) % (h + 80)) - 40; const rg = g.createLinearGradient(0, ry - 30, 0, ry + 30); rg.addColorStop(0, 'rgba(255,255,255,0)'); rg.addColorStop(0.5, 'rgba(255,255,255,0.09)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = rg; g.fillRect(0, ry - 30, w, 60);
  if (lt < 0.1) { g.fillStyle = `rgba(255,255,255,${0.55 * (1 - lt / 0.1)})`; g.fillRect(0, 0, w, h); }
  const vg = g.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, h * 0.85); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,20,0.5)'); g.fillStyle = vg; g.fillRect(0, 0, w, h);
  return { mode, flash: lt < 0.12 ? 1 - lt / 0.12 : 0 };
}
function drawWindow(g, t, w, h) {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#191a4a'); gr.addColorStop(0.7, '#3c3a8a'); gr.addColorStop(1, '#6a55a8'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  const r = rng(3); g.fillStyle = 'rgba(245,232,204,0.85)'; for (let i = 0; i < 30; i++) { const x = r() * w, y = r() * h * 0.55, s = 0.8 + r() * 1.4, tw = 0.6 + 0.4 * Math.sin(t * (1 + r() * 2) + i); g.globalAlpha = tw; g.fillRect(x, y, s, s); } g.globalAlpha = 1;
  const mg = g.createRadialGradient(190, 62, 4, 190, 62, 70); mg.addColorStop(0, 'rgba(245,232,204,0.5)'); mg.addColorStop(1, 'rgba(245,232,204,0)'); g.fillStyle = mg; g.fillRect(100, 0, 180, 150);
  g.fillStyle = C(PAL.cream); g.beginPath(); g.arc(190, 62, 22, 0, 7); g.fill();
  const layer = (seed, base, col, lit) => { const q = rng(seed); let x = -10; while (x < w) { const bw = 26 + q() * 34, bh = base + q() * 90; g.fillStyle = col; g.fillRect(x, h - bh, bw, bh);
    for (let yy = h - bh + 8; yy < h - 6; yy += 13) for (let xx = x + 5; xx < x + bw - 6; xx += 10) { const on = q() < lit; const fl = q(); if (on && !(fl < 0.12 && Math.sin(t * (0.6 + fl * 9) + xx) > 0.3)) { g.fillStyle = q() < 0.8 ? 'rgba(244,183,62,0.95)' : 'rgba(245,232,204,0.9)'; g.fillRect(xx, yy, 5, 7); } }
    x += bw + 2; } };
  layer(21, 70, '#2a2a6c', 0.22); layer(22, 30, '#1a1a4c', 0.34);
  g.fillStyle = `rgba(233,97,74,${0.5 + 0.5 * Math.sin(t * 3.2)})`; g.beginPath(); g.arc(64, h - 148, 3.2, 0, 7); g.fill(); g.fillStyle = '#1a1a4c'; g.fillRect(63, h - 146, 2.5, 40);
}

// ------------------------------------------------------------------ build
export function buildSet(scene) {
  const S = {}; const R = ROOM;
  const M = {
    wall: matte(PAL.wall, { rough: 0.95, rim: 0.05 }), wallDeep: matte(PAL.wallDeep, { rim: 0.08 }), cream: matte(PAL.cream), creamDim: matte(PAL.creamDim),
    coral: matte(PAL.coral), coralDeep: matte(PAL.coralDeep), mustard: matte(PAL.mustard, { rough: 0.6 }), mustardDeep: matte(PAL.mustardDeep),
    teal: matte(PAL.teal), tealDeep: matte(PAL.tealDeep), wood: matte(PAL.wood), woodDeep: matte(PAL.woodDeep), tableTop: matte(0xe2ad74, { rough: 0.7 }),
    ink: matte(PAL.ink, { rough: 0.6 }), night: matte(PAL.night), blue: matte(PAL.blue), leaf: matte(PAL.teal, { rough: 0.7, rim: 0.3 }), leafDeep: matte(PAL.tealDeep, { rough: 0.7 }),
  };
  S.M = M;
  const add = (m, parent = scene) => { parent.add(m); return m; };
  const cx = (R.X0 + R.X1) / 2, cz = (R.Z0 + R.Z1) / 2, sw = R.X1 - R.X0, sd = R.Z1 - R.Z0;

  // plinth, floor, walls
  add(at(rbox(sw + R.T + 0.1, 0.36, sd + R.T + 0.1, 0.07, matte(0x4a4c9c, { rim: 0.3 })), cx - R.T / 2, -0.2, cz - R.T / 2));
  const floor = mesh(new THREE.PlaneGeometry(sw, sd), matte(0xffffff, { rough: 0.72, extra: { map: floorTex() } }), { cast: false }); floor.rotation.x = -Math.PI / 2; floor.position.set(cx, 0.001, cz); add(floor);
  add(at(rbox(sw + 0.03, 0.06, sd + 0.03, 0.02, M.woodDeep, { cast: false }), cx, -0.032, cz));
  add(at(rbox(R.T, R.WH, sd + R.T, 0.03, M.wallDeep), R.X0 - R.T / 2, R.WH / 2, cz - R.T / 2));
  add(at(rbox(sw, R.WH, R.T, 0.03, M.wallDeep), cx, R.WH / 2, R.Z0 - R.T / 2));
  const wl = mesh(new THREE.PlaneGeometry(sd, R.WH), matte(PAL.wall, { rough: 0.95, rim: 0.04, extra: { map: wallTex(true) } }), { cast: false }); wl.rotation.y = Math.PI / 2; wl.position.set(R.X0 + 0.004, R.WH / 2, cz); add(wl);
  const wb = mesh(new THREE.PlaneGeometry(sw, R.WH), matte(PAL.wall, { rough: 0.95, rim: 0.04, extra: { map: wallTex(false) } }), { cast: false }); wb.position.set(cx, R.WH / 2, R.Z0 + 0.004); add(wb);
  // cream caps on the cut edges, skirting
  add(at(rbox(R.T + 0.05, 0.09, sd + R.T + 0.05, 0.03, M.cream), R.X0 - R.T / 2, R.WH + 0.03, cz - R.T / 2));
  add(at(rbox(sw + 0.02, 0.09, R.T + 0.05, 0.03, M.cream), cx + 0.01, R.WH + 0.03, R.Z0 - R.T / 2));
  add(at(rbox(R.T + 0.05, R.WH + 0.06, 0.07, 0.03, M.cream), R.X0 - R.T / 2, R.WH / 2 + 0.02, R.Z1 + 0.01));
  add(at(rbox(0.07, R.WH + 0.06, R.T + 0.05, 0.03, M.cream), R.X1 + 0.01, R.WH / 2 + 0.02, R.Z0 - R.T / 2));
  add(at(rbox(0.05, 0.2, sd, 0.02, M.cream, { cast: false }), R.X0 + 0.025, 0.1, cz));
  add(at(rbox(sw, 0.2, 0.05, 0.02, M.cream, { cast: false }), cx, 0.1, R.Z0 + 0.025));

  // ---- door with the mail slot (back wall, left)
  { const g = new THREE.Group(); g.position.set(-1.7, 0, R.Z0); add(g);
    g.add(at(rbox(1.1, 2.46, 0.08, 0.03, M.cream), 0, 1.23, 0.04)); g.add(at(rbox(0.92, 2.3, 0.1, 0.03, M.teal), 0, 1.17, 0.06));
    g.add(at(rbox(0.66, 0.72, 0.03, 0.025, M.tealDeep, { cast: false }), 0, 1.92, 0.105)); g.add(at(rbox(0.66, 0.8, 0.03, 0.025, M.tealDeep, { cast: false }), 0, 0.56, 0.105));
    g.add(at(sph(0.065, M.mustard), 0.34, 1.12, 0.15));
    g.add(at(rbox(0.56, 0.2, 0.03, 0.02, M.mustard, { cast: false }), 0, 1.3, 0.115)); g.add(at(rbox(0.44, 0.07, 0.02, 0.01, M.ink, { cast: false }), 0, 1.3, 0.128));
    const hinge = new THREE.Group(); hinge.position.set(0, 1.365, 0.136); g.add(hinge); hinge.add(at(rbox(0.47, 0.13, 0.02, 0.008, M.mustardDeep, { cast: false }), 0, -0.062, 0)); S.flap = hinge;
  }
  // ---- fridge with the little TV on top
  { const g = new THREE.Group(); g.position.set(0.7, 0, -1.84); add(g);
    g.add(at(rbox(0.86, 2.0, 0.72, 0.1, M.cream), 0, 1.0, 0)); g.add(at(rbox(0.8, 0.02, 0.03, 0.008, M.creamDim, { cast: false }), 0, 1.38, 0.355));
    g.add(at(cap(0.028, 0.26, M.mustard), 0.3, 1.62, 0.39)); g.add(at(cap(0.028, 0.4, M.mustard), 0.3, 0.98, 0.39));
    [[-0.2, 1.72, PAL.coral], [-0.05, 1.56, PAL.teal], [-0.24, 1.5, PAL.mustard]].forEach(([x, y, c]) => g.add(at(cyl(0.04, 0.04, 0.02, matte(c), { cast: false }), x, y, 0.365, Math.PI / 2)));
    g.add(at(rbox(0.2, 0.24, 0.01, 0.004, M.creamDim, { cast: false }), -0.12, 1.0, 0.362, 0, 0, 0.06)); g.add(at(cyl(0.035, 0.035, 0.02, M.coral, { cast: false }), -0.12, 1.1, 0.368, Math.PI / 2));
    add(at(blob(1.5, 1.2, 0.4), 0.7, 0.004, -1.7));
    const tv = new THREE.Group(); tv.position.set(0, 2.0, 0.0); g.add(tv); S.tv = tv;
    tv.add(at(rbox(0.9, 0.68, 0.5, 0.1, M.tealDeep), 0, 0.37, 0)); tv.add(at(rbox(0.7, 0.56, 0.04, 0.05, M.ink, { cast: false }), -0.07, 0.37, 0.245));
    S.tvCanvas = canvas(320, 240); S.tvG = S.tvCanvas.getContext('2d'); S.tvTex = ctex(S.tvCanvas);
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.465), new THREE.MeshBasicMaterial({ map: S.tvTex, toneMapped: false })); scr.position.set(-0.07, 0.37, 0.268); tv.add(scr); S.tvScreen = scr;
    for (const y of [0.5, 0.36]) tv.add(at(cyl(0.035, 0.035, 0.04, M.mustard, { cast: false }), 0.36, y, 0.25, Math.PI / 2)); tv.add(at(rbox(0.07, 0.1, 0.02, 0.008, M.ink, { cast: false }), 0.36, 0.2, 0.25));
    for (const s of [-1, 1]) { tv.add(at(cyl(0.012, 0.012, 0.5, M.creamDim, { cast: false }), s * 0.14, 0.92, -0.05, 0, 0, s * -0.5)); tv.add(at(sph(0.03, M.mustard, { cast: false }, 10, 8), s * 0.26, 1.14, -0.05)); tv.add(at(cyl(0.05, 0.06, 0.06, M.ink, { cast: false }), s * 0.28, 0.03, 0.1)); }
    tv.add(at(cyl(0.07, 0.09, 0.05, M.ink, { cast: false }), 0, 0.72, -0.05));
    S.tvLight = new THREE.PointLight(0x8fa8ff, 0, 5.2, 1.5); S.tvLight.position.copy(TVPOS).add(V3(0, 0, 0.35)); scene.add(S.tvLight);
    S.tvHalo = halo(2.1, 0x7f96ff, 0.3); S.tvHalo.position.copy(TVPOS).add(V3(-0.07, 0, 0.1)); scene.add(S.tvHalo);
  }
  // ---- counter, backsplash, shelves (back wall, right)
  { const g = new THREE.Group(); g.position.set(1.78, 0, -1.88); add(g);
    g.add(at(rbox(1.2, 0.94, 0.62, 0.05, M.teal), 0, 0.5, 0)); g.add(at(rbox(1.14, 0.1, 0.56, 0.02, M.ink, { cast: false }), 0, 0.05, -0.02));
    g.add(at(slab(1.26, 0.68, 0.08, 0.05, M.cream), 0, 1.0, 0));
    for (const s of [-1, 1]) { g.add(at(rbox(0.5, 0.66, 0.03, 0.03, M.tealDeep, { cast: false }), s * 0.29, 0.52, 0.31)); g.add(at(sph(0.04, M.mustard, { cast: false }, 12, 8), s * 0.1, 0.62, 0.34)); }
    const tiles = mesh(new THREE.PlaneGeometry(1.26, 0.84), matte(0xffffff, { rough: 0.5, extra: { map: tileTex() } }), { cast: false }); tiles.position.set(0, 1.46, -0.312); g.add(tiles);
    // kettle and toaster
    const k = new THREE.Group(); k.position.set(-0.3, 1.04, 0.02); g.add(k); k.add(at(cyl(0.13, 0.17, 0.26, M.coral), 0, 0.13, 0)); k.add(at(sph(0.13, M.coral), 0, 0.26, 0)); k.add(at(sph(0.035, M.ink, {}, 10, 8), 0, 0.4, 0)); k.add(at(cyl(0.025, 0.04, 0.16, M.coral), 0.17, 0.2, 0, 0, 0, -0.9));
    const hd = mesh(new THREE.TorusGeometry(0.1, 0.02, 8, 20, Math.PI), M.ink); hd.position.set(-0.13, 0.2, 0); hd.rotation.z = Math.PI / 2; k.add(hd);
    g.add(at(rbox(0.36, 0.24, 0.22, 0.07, M.creamDim), 0.3, 1.16, 0.0)); g.add(at(rbox(0.24, 0.02, 0.04, 0.008, M.ink, { cast: false }), 0.3, 1.281, -0.04)); g.add(at(rbox(0.24, 0.02, 0.04, 0.008, M.ink, { cast: false }), 0.3, 1.281, 0.05)); g.add(at(rbox(0.03, 0.07, 0.03, 0.01, M.ink, { cast: false }), 0.49, 1.2, 0.0));
    // shelves with small props
    for (const y of [2.12, 2.92]) { g.add(at(rbox(1.2, 0.06, 0.34, 0.02, M.wood), 0, y, -0.15)); for (const s of [-1, 1]) g.add(at(rbox(0.04, 0.16, 0.26, 0.012, M.woodDeep, { cast: false }), s * 0.48, y - 0.1, -0.17)); }
    const p1 = [[-0.44, 0.34, 0.22, 0.13, M.coral], [-0.2, 0.42, 0.24, 0.13, M.mustard], [0.05, 0.3, 0.2, 0.12, M.cream]];
    p1.forEach(([x, h, w, d, m], i) => g.add(at(rbox(w, h, d, 0.015, m), x, 2.15 + h / 2, -0.16, 0, (i - 1) * 0.12, 0)));
    for (let i = 0; i < 3; i++) g.add(at(cyl(0.11, 0.07, 0.07, M.cream), 0.38, 2.19 + i * 0.05, -0.14));
    g.add(at(cyl(0.085, 0.085, 0.24, matte(0xbfd8d2, { rough: 0.35 })), -0.4, 3.07, -0.15)); g.add(at(cyl(0.09, 0.09, 0.04, M.mustard), -0.4, 3.2, -0.15));
    g.add(at(cyl(0.075, 0.075, 0.2, matte(0xbfd8d2, { rough: 0.35 })), -0.18, 3.05, -0.15)); g.add(at(cyl(0.08, 0.08, 0.04, M.coral), -0.18, 3.16, -0.15));
    const pot = at(cyl(0.11, 0.08, 0.16, M.cream), 0.28, 3.03, -0.15); g.add(pot); S.shelfPlant = new THREE.Group(); S.shelfPlant.position.set(0.28, 3.11, -0.15); g.add(S.shelfPlant);
    for (let i = 0; i < 6; i++) { const a = i * 1.05; const lf = sph(0.1, M.leaf, {}, 12, 8); lf.scale.set(0.5, 1.3, 0.28); lf.position.set(Math.cos(a) * 0.07, 0.1 + (i % 2) * 0.04, Math.sin(a) * 0.07); lf.rotation.set(Math.sin(a) * 0.5, 0, -Math.cos(a) * 0.5); S.shelfPlant.add(lf); }
    add(at(blob(1.8, 1.2, 0.36), 1.78, 0.004, -1.7));
  }
  // ---- wall clock and a small poster (back wall, between door and fridge)
  { const g = new THREE.Group(); g.position.set(-0.52, 3.0, R.Z0 + 0.03); add(g);
    g.add(at(cyl(0.3, 0.3, 0.05, M.ink), 0, 0, 0, Math.PI / 2)); g.add(at(cyl(0.26, 0.26, 0.052, M.cream, { cast: false }), 0, 0, 0.004, Math.PI / 2));
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.add(at(rbox(0.018, i % 3 ? 0.035 : 0.06, 0.01, 0.004, M.ink, { cast: false }), Math.sin(a) * 0.215, Math.cos(a) * 0.215, 0.032, 0, 0, -a)); }
    const hand = (len, w, m) => { const p = new THREE.Group(); p.position.z = 0.04; p.add(at(rbox(w, len, 0.012, 0.004, m, { cast: false }), 0, len / 2 - 0.02, 0)); g.add(p); return p; };
    S.clockH = hand(0.12, 0.03, M.ink); S.clockM = hand(0.19, 0.022, M.ink); S.clockS = hand(0.2, 0.01, M.coral); g.add(at(sph(0.022, M.coral, { cast: false }, 10, 8), 0, 0, 0.05));
  }
  // ---- window with the night city, radiator, poster (left wall)
  { const g = new THREE.Group(); g.position.set(R.X0, 0, -0.05); g.rotation.y = Math.PI / 2; add(g);   // local x runs toward -z, local z is +x (into the room)
    S.winCanvas = canvas(256, 272); S.winG = S.winCanvas.getContext('2d'); S.winTex = ctex(S.winCanvas);
    const glass = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.7), new THREE.MeshBasicMaterial({ map: S.winTex, toneMapped: false })); glass.position.set(0, 2.3, 0.02); g.add(glass);
    const fr = (w, h, x, y) => g.add(at(rbox(w, h, 0.12, 0.03, M.cream), x, y, 0.05));
    fr(1.84, 0.12, 0, 3.2); fr(1.84, 0.12, 0, 1.4); fr(0.12, 1.9, -0.86, 2.3); fr(0.12, 1.9, 0.86, 2.3); fr(0.06, 1.7, 0, 2.3); fr(1.62, 0.06, 0, 2.3);
    g.add(at(rbox(2.0, 0.07, 0.3, 0.03, M.cream), 0, 1.32, 0.13));
    g.add(at(rbox(1.7, 0.34, 0.07, 0.03, M.creamDim), 0, 3.02, 0.1)); g.add(at(cyl(0.006, 0.006, 0.3, M.ink, { cast: false }), 0.6, 2.72, 0.14)); g.add(at(sph(0.03, M.mustard, { cast: false }, 10, 8), 0.6, 2.56, 0.14));
    g.add(at(cyl(0.11, 0.085, 0.17, M.coral), -0.55, 1.44, 0.14)); const cac = cap(0.07, 0.14, M.leaf); cac.position.set(-0.55, 1.64, 0.14); g.add(cac); g.add(at(sph(0.05, M.leaf, {}, 10, 8), -0.47, 1.68, 0.14));
    for (let i = 0; i < 7; i++) g.add(at(cap(0.055, 0.58, M.creamDim), -0.54 + i * 0.18, 0.62, 0.14)); g.add(at(cyl(0.025, 0.025, 1.3, M.creamDim, { cast: false }), 0, 0.3, 0.12, 0, 0, Math.PI / 2)); g.add(at(blob(1.6, 0.5, 0.3), 0, 0.005, 0.2));
    const pf = new THREE.Group(); pf.position.set(-1.62, 2.35, 0.03); g.add(pf); pf.add(at(rbox(0.66, 0.82, 0.05, 0.02, M.wood), 0, 0, 0));
    const pm = mesh(new THREE.PlaneGeometry(0.56, 0.7), matte(0xffffff, { extra: { map: posterTex() } }), { cast: false }); pm.position.z = 0.03; pf.add(pm);
    S.winHalo = halo(3.4, 0x6f78e8, 0.16); S.winHalo.position.set(R.X0 + 0.3, 2.3, -0.05); scene.add(S.winHalo);
  }
  // ---- beam and hanging lamp
  { add(at(rbox(3.5, 0.17, 0.17, 0.03, M.wood), R.X0 + 1.72, 3.86, 0)); add(at(rbox(0.12, 0.8, 0.12, 0.03, M.woodDeep), R.X0 + 0.3, 3.56, 0, 0, 0, -0.7));
    const lamp = new THREE.Group(); lamp.position.set(0.45, 3.78, 0); add(lamp); S.lamp = lamp;
    lamp.add(at(cyl(0.012, 0.012, 0.44, M.ink, { cast: false }), 0, -0.22, 0)); lamp.add(at(cyl(0.06, 0.08, 0.08, M.ink, { cast: false }), 0, -0.45, 0));
    const shade = mesh(new THREE.CylinderGeometry(0.1, 0.44, 0.34, 40, 1, true), matte(PAL.mustard, { rough: 0.55, extra: { side: THREE.DoubleSide } }), { cast: false }); shade.position.y = -0.64; lamp.add(shade);
    lamp.add(at(mesh(new THREE.TorusGeometry(0.44, 0.022, 8, 40), M.mustardDeep, { cast: false }), 0, -0.81, 0, Math.PI / 2));
    S.bulb = at(sph(0.1, glow(0xfff0c8, 1.6), { cast: false, recv: false }), 0, -0.74, 0); lamp.add(S.bulb);
    S.lampHalo = halo(1.9, 0xffc878, 0.5); S.lampHalo.position.set(0, -0.76, 0); lamp.add(S.lampHalo);
    S.lampAnchor = new THREE.Object3D(); S.lampAnchor.position.set(0, -0.7, 0); lamp.add(S.lampAnchor);
  }
  // ---- rug, table, chairs
  add(at(slab(3.1, 2.4, 0.03, 0.5, M.coral, { cast: false }, 0.008), 0.2, 0.02, -0.12)); add(at(slab(2.8, 2.1, 0.03, 0.4, M.cream, { cast: false }, 0.008), 0.2, 0.026, -0.12)); add(at(slab(2.62, 1.92, 0.03, 0.34, M.coral, { cast: false }, 0.008), 0.2, 0.032, -0.12));
  { const g = new THREE.Group(); g.position.set(TABLE.x, 0, TABLE.z); add(g);
    g.add(at(slab(TABLE.w, TABLE.d, 0.1, 0.16, M.tableTop), 0, 0.95, 0)); g.add(at(rbox(TABLE.w - 0.42, 0.12, TABLE.d - 0.42, 0.03, M.woodDeep), 0, 0.85, 0));
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) g.add(at(cyl(0.075, 0.05, 0.9, M.woodDeep), sx * (TABLE.w / 2 - 0.2), 0.45, sz * (TABLE.d / 2 - 0.2)));
    add(at(blob(2.5, 2.0, 0.42), TABLE.x, 0.04, TABLE.z));
  }
  const chair = (x, z, yaw) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = yaw; add(g);
    g.add(at(rbox(0.66, 0.09, 0.64, 0.04, M.creamDim), 0, 0.455, 0)); for (const sx of [-1, 1]) for (const sz of [-1, 1]) g.add(at(cyl(0.045, 0.035, 0.42, M.creamDim), sx * 0.26, 0.21, sz * 0.25));
    for (const sx of [-1, 1]) g.add(at(cyl(0.04, 0.04, 0.78, M.creamDim), sx * 0.27, 0.86, -0.3, -0.1)); g.add(at(rbox(0.66, 0.34, 0.07, 0.035, M.creamDim), 0, 1.14, -0.335, -0.1));
    g.add(at(blob(1.0, 1.0, 0.36), 0, 0.04, 0)); return g; };
  S.chairA = chair(-1.12, -0.05, 78 * DEG); S.chairB = chair(0.15, -1.04, 12 * DEG);
  // ---- floor plant (front left)
  { const g = new THREE.Group(); g.position.set(-1.82, 0, 1.6); add(g); g.add(at(cyl(0.3, 0.22, 0.46, M.mustard), 0, 0.23, 0)); g.add(at(cyl(0.31, 0.31, 0.06, M.mustardDeep), 0, 0.46, 0)); g.add(at(cyl(0.26, 0.26, 0.02, M.ink, { cast: false }), 0, 0.492, 0)); g.add(at(blob(1.2, 1.2, 0.4), 0, 0.005, 0));
    S.leaves = []; const r = rng(8);
    for (let i = 0; i < 9; i++) { const a = i * 2.4 + r() * 0.4, tilt = 0.25 + (i % 3) * 0.28, len = 0.7 + r() * 0.55;
      const st = new THREE.Group(); st.position.set(0, 0.48, 0); st.rotation.set(0, a, 0); g.add(st); const bend = new THREE.Group(); bend.rotation.z = -tilt; st.add(bend);
      bend.add(at(cyl(0.016, 0.022, len, M.leafDeep, { cast: false }), 0, len / 2, 0));
      const lf = sph(0.2, i % 2 ? M.leaf : M.leafDeep, {}, 16, 10); lf.scale.set(0.82, 1.5, 0.16); lf.position.set(0, len + 0.18, 0); lf.rotation.z = -0.35; bend.add(lf);
      S.leaves.push({ bend, tilt, ph: r() * 6 }); }
  }
  // ---- moving boxes (front right), bin and crumpled ideas (left)
  { add(at(rbox(0.86, 0.58, 0.66, 0.03, M.wood), 1.82, 0.29, 1.6, 0, 0.2, 0)); add(at(rbox(0.87, 0.02, 0.12, 0.005, M.creamDim, { cast: false }), 1.82, 0.585, 1.6, 0, 0.2, 0));
    add(at(rbox(0.56, 0.42, 0.48, 0.03, M.woodDeep), 1.76, 0.79, 1.58, 0, -0.25, 0)); add(at(rbox(0.57, 0.02, 0.1, 0.005, M.creamDim, { cast: false }), 1.76, 1.005, 1.58, 0, -0.25, 0)); add(at(blob(1.5, 1.3, 0.4), 1.82, 0.005, 1.6));
    const bin = mesh(new THREE.CylinderGeometry(0.25, 0.19, 0.5, 28, 1, true), matte(PAL.tealDeep, { extra: { side: THREE.DoubleSide } })); at(bin, -1.95, 0.25, 0.95); add(bin); add(at(cyl(0.19, 0.19, 0.02, M.tealDeep), -1.95, 0.01, 0.95)); add(at(blob(0.9, 0.9, 0.36), -1.95, 0.005, 0.95));
    const paper = matte(PAL.cream, { extra: { flatShading: true } }); const r = rng(4);
    [[-1.95, 0.44, 0.95], [-1.9, 0.5, 1.0], [-1.55, 0.09, 1.15], [-1.38, 0.09, 0.82], [-1.62, 0.09, 0.6], [-2.05, 0.09, 0.55], [-1.2, 0.09, 1.3]].forEach(([x, y, z]) => { const b = mesh(new THREE.IcosahedronGeometry(0.085 + r() * 0.02, 1), paper); const p = b.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) * (0.85 + r() * 0.3), p.getY(i) * (0.85 + r() * 0.3), p.getZ(i) * (0.85 + r() * 0.3)); b.geometry.computeVertexNormals(); at(b, x, y, z, r() * 3, r() * 3, 0); add(b); if (y < 0.2) add(at(blob(0.3, 0.3, 0.3), x, 0.006, z)); });
  }
  // ---- table props
  const ty = TABLE.y;
  { // the plain cereal box and the bowl
    const mats = [M.creamDim, M.creamDim, M.creamDim, M.creamDim, matte(0xffffff, { extra: { map: plainBoxTex() } }), M.creamDim];
    S.plainBox = mesh(new RoundedBoxGeometry(0.42, 0.6, 0.16, 3, 0.015), mats); at(S.plainBox, 0.98, ty + 0.3, -0.36, 0, 0.5, 0); add(S.plainBox); add(at(blob(0.6, 0.4, 0.4), 0.98, ty + 0.004, -0.36));
    const bowl = new THREE.Group(); bowl.position.set(0.9, ty, 0.12); add(bowl); S.bowl = bowl;
    const pts = []; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; pts.push(new THREE.Vector2(0.07 + Math.sin(a) * 0.15, 0.02 + (1 - Math.cos(a)) * 0.14)); }
    bowl.add(mesh(new THREE.LatheGeometry(pts, 32), matte(PAL.cream, { extra: { side: THREE.DoubleSide } }))); bowl.add(at(cyl(0.075, 0.075, 0.03, M.cream), 0, 0.015, 0)); bowl.add(at(cyl(0.2, 0.2, 0.01, matte(0xfbf4e2, { rough: 0.3 }), { cast: false }), 0, 0.125, 0));
    const r = rng(9); for (let i = 0; i < 9; i++) { const a = r() * 6.3, d = r() * 0.14; const o = mesh(new THREE.TorusGeometry(0.03, 0.014, 6, 14), M.mustard, { cast: false }); at(o, Math.cos(a) * d, 0.137, Math.sin(a) * d, Math.PI / 2 + (r() - 0.5) * 0.5, 0, r() * 3); bowl.add(o); }
    bowl.add(at(cap(0.012, 0.3, M.creamDim), 0.12, 0.2, -0.06, 0, 0, -0.9)); add(at(blob(0.6, 0.6, 0.4), 0.9, ty + 0.004, 0.12));
  }
  { // mug with steam
    const g = new THREE.Group(); g.position.set(-0.3, ty, -0.42); add(g); g.add(at(cyl(0.085, 0.075, 0.17, M.teal), 0, 0.085, 0)); g.add(at(cyl(0.07, 0.07, 0.01, M.ink, { cast: false }), 0, 0.168, 0));
    const hd = mesh(new THREE.TorusGeometry(0.055, 0.016, 8, 18, Math.PI), M.teal); hd.position.set(0, 0.09, -0.08); hd.rotation.set(0, Math.PI / 2, -Math.PI / 2); g.add(hd); add(at(blob(0.34, 0.34, 0.4), -0.3, ty + 0.004, -0.42));
    S.steam = []; for (let i = 0; i < 4; i++) { const s = halo(0.16, 0xffffff, 0.2); s.material.blending = THREE.NormalBlending; scene.add(s); S.steam.push(s); } S.steamAt = V3(-0.3, ty + 0.2, -0.42);
  }
  { // paper pad and pencil
    S.padCanvas = canvas(512, 384); S.padG = S.padCanvas.getContext('2d'); S.padTex = ctex(S.padCanvas);
    const mats = [M.cream, M.cream, matte(0xffffff, { extra: { map: S.padTex } }), M.cream, M.cream, M.cream];
    S.pad = mesh(new THREE.BoxGeometry(0.62, 0.025, 0.46), mats); at(S.pad, -0.17, ty + 0.0135, 0.1, 0, 0.12, 0); add(S.pad); add(at(blob(0.8, 0.62, 0.3), -0.17, ty + 0.004, 0.1));
    const pc = new THREE.Group(); add(pc); S.pencil = pc;   // local +y is the blunt end, the tip is at the origin
    pc.add(at(cyl(0.024, 0.024, 0.3, M.mustard, {}, 8), 0, 0.2, 0)); pc.add(at(cyl(0.024, 0.004, 0.05, M.cream, {}, 8), 0, 0.025, 0)); pc.add(at(cyl(0.008, 0.001, 0.016, M.ink, {}, 8), 0, 0.008, 0)); pc.add(at(cyl(0.026, 0.026, 0.04, M.coral, {}, 10), 0, 0.37, 0));
  }
  { // wallet: two flaps on a hinge
    const w = new THREE.Group(); add(w); S.wallet = w; const mat = matte(PAL.woodDeep, { rough: 0.6 }), inner = matte(0x7a4a2c);
    S.walletFlaps = [-1, 1].map((s) => { const h = new THREE.Group(); w.add(h); h.add(at(rbox(0.25, 0.035, 0.22, 0.015, mat), 0, 0, s * 0.11)); h.add(at(rbox(0.21, 0.012, 0.17, 0.004, inner, { cast: false }), 0, 0.02, s * 0.11)); return h; });
  }
  // letters marked NO
  S.letters = [0, 1, 2].map((i) => { const tex = letterTex(i); const top = matte(0xffffff, { extra: { map: tex } }); const m = mesh(new THREE.BoxGeometry(0.58, 0.022, 0.39), [M.cream, M.cream, top, top, M.cream, M.cream]); m.visible = false; add(m); const b = blob(0.72, 0.52, 0.0); add(b); m.userData.blob = b; return m; });
  // the two finished boxes and the price tag
  const hero = (label, col, deep) => { const side = matte(col), mats = [side, side, side, side, matte(0xffffff, { rough: 0.62, extra: { map: label } }), matte(0xffffff, { extra: { map: boxBack(col, deep) } })];
    const g = new THREE.Group(); const m = mesh(new RoundedBoxGeometry(0.72, 1.02, 0.26, 3, 0.02), mats); g.add(m); g.visible = false; add(g); return g; };
  S.boxO = hero(labelObama(), PAL.blue, PAL.blueDeep); S.boxC = hero(labelMcCain(), PAL.coral, PAL.coralDeep);
  S.boxCBlob = blob(1.0, 0.6, 0); add(S.boxCBlob);
  { const tag = new THREE.Group(); add(tag); tag.visible = false; S.tag = tag;   // pivot = where the string is tied
    const strLen = 0.3; tag.add(at(cyl(0.007, 0.007, strLen, M.cream, { cast: false }, 6), 0, -strLen / 2, 0));
    const tt = tagTex(); const face = matte(0xffffff, { rough: 0.7, extra: { map: tt } }); const plate = mesh(new THREE.BoxGeometry(0.54, 0.36, 0.022), [M.cream, M.cream, M.cream, M.cream, face, face]);
    const pg = new THREE.Group(); pg.position.y = -strLen; tag.add(pg); S.tagPlate = pg; plate.position.set(0.21, -0.02, 0); plate.rotation.z = 0; pg.add(plate);
  }
  // spark burst (the idea): eight small rays around the head
  S.spark = new THREE.Group(); add(S.spark); S.sparkRays = []; for (let i = 0; i < 8; i++) { const r = cap(0.028, 0.16, glow(0xffd77a, 1.3), { cast: false, recv: false }); S.spark.add(r); S.sparkRays.push(r); } S.spark.visible = false;
  // dust puff under the shaken wallet
  S.puffs = []; for (let i = 0; i < 5; i++) { const s = halo(0.1, 0xf5e8cc, 0.0); s.material.blending = THREE.NormalBlending; scene.add(s); S.puffs.push(s); }

  // per frame: everything in the world that lives on its own
  S.live = (t, tvBoost = 1) => {
    const tv = drawTV(S.tvG, t, 320, 240); S.tvTex.needsUpdate = true;
    const fl = 0.8 + 0.14 * Math.sin(t * 23.0) * Math.sin(t * 7.3) + 0.1 * wob(t * 9, 3) + tv.flash * 0.7 + (tv.mode === 0 ? 0.12 : 0);
    S.tvLight.intensity = 5.2 * fl * tvBoost; S.tvLight.color.set(tv.mode === 0 ? 0x94a6ff : 0xa9b0f2); S.tvHalo.material.opacity = 0.2 + 0.13 * fl;
    drawWindow(S.winG, t, 256, 272); S.winTex.needsUpdate = true;
    for (const L of S.leaves) L.bend.rotation.z = -L.tilt + 0.035 * Math.sin(t * 1.1 + L.ph) + 0.015 * Math.sin(t * 2.7 + L.ph * 2);
    S.shelfPlant.rotation.z = 0.03 * Math.sin(t * 1.3);
    const sec = Math.floor(t) + (1 - Math.exp(-(t % 1) * 22)) - 1; S.clockS.rotation.z = -(sec + 12) * Math.PI / 30; S.clockM.rotation.z = -(47 + t / 60) * Math.PI / 30; S.clockH.rotation.z = -(11.8) * Math.PI / 6;
    S.steam.forEach((s, i) => { const u = ((t * 0.42 + i / 4) % 1); s.position.set(S.steamAt.x + Math.sin(u * 5 + i * 2) * 0.04, S.steamAt.y + u * 0.5, S.steamAt.z + Math.cos(u * 4 + i) * 0.03); const k = 0.12 + u * 0.2; s.scale.set(k, k, 1); s.material.opacity = 0.22 * Math.sin(u * Math.PI); });
  };
  return S;
}
// the sketch on the pad: strokes in pad canvas pixels (512 x 384). Returns the pencil tip position in canvas pixels.
const STROKES = (() => {
  const st = []; const box = [[150, 60], [330, 40], [350, 330], [165, 345], [150, 60]]; st.push(box);
  st.push([[330, 40], [372, 70], [392, 318], [350, 330]]);
  const circ = (cx, cy, r, n = 14) => { const p = []; for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2 - 1; p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.9]); } return p; };
  st.push(circ(246, 140, 46)); st.push(circ(246, 140, 22, 10));
  st.push([[176, 226], [326, 214]]); st.push([[180, 254], [300, 246]]);
  st.push(circ(210, 300, 16, 8)); st.push(circ(254, 296, 16, 8)); st.push(circ(298, 292, 16, 8));
  const star = []; for (let i = 0; i <= 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 9 : 22; star.push([440 + Math.cos(a) * r, 90 + Math.sin(a) * r]); } st.push(star);
  st.push([[420, 150], [470, 146]]); st.push([[420, 176], [462, 172]]); st.push([[60, 120], [110, 110]]); st.push([[56, 150], [104, 142]]); st.push([[62, 300], [110, 250], [84, 250], [110, 250], [106, 276]]);
  let total = 0; const segs = []; st.forEach((p, si) => { for (let i = 1; i < p.length; i++) { const L = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); segs.push({ a: p[i - 1], b: p[i], L, s0: total, si }); total += L; } total += 26; });
  return { st, segs, total };
})();
export function drawPad(S, u) {
  const g = S.padG; g.fillStyle = C(PAL.cream); g.fillRect(0, 0, 512, 384);
  g.strokeStyle = 'rgba(62,79,184,0.14)'; g.lineWidth = 2; for (let y = 48; y < 384; y += 40) { g.beginPath(); g.moveTo(0, y); g.lineTo(512, y); g.stroke(); }
  const s = clamp(u) * STROKES.total; let tip = STROKES.segs[0].a; let down = false;
  g.strokeStyle = C(PAL.ink); g.lineWidth = 7; g.lineCap = 'round'; g.lineJoin = 'round';
  for (const sg of STROKES.segs) { if (s <= sg.s0) break; const k = clamp((s - sg.s0) / sg.L); const x = lerp(sg.a[0], sg.b[0], k), y = lerp(sg.a[1], sg.b[1], k); g.beginPath(); g.moveTo(sg.a[0], sg.a[1]); g.lineTo(x, y); g.stroke(); tip = [x, y]; down = s < sg.s0 + sg.L; }
  S.padTex.needsUpdate = true; return { tip, down };
}
