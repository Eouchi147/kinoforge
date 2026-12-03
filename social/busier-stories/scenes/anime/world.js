// world.js: the painted kitchen at night (cached once), the TV broadcast, the lamp, and every prop.
// All words on screen are set here in code: 2008, ELECTION 2008, NO, OBAMA O's, CAP'N McCAIN'S, $40.
import { P, fs, inside, mk, rng, hash, noise1, lerp, clamp, TAU, rgba, mix, text, pen, limb } from './kit.js';

export const lg = (g, x0, y0, x1, y1, stops) => { const gr = g.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; };
export function glow(g, x, y, r, color, a = 1, op = 'screen', sy = 1) {
  g.save(); g.globalCompositeOperation = op; g.translate(x, y); g.scale(1, sy); const gr = g.createRadialGradient(0, 0, 0, 0, 0, r);
  gr.addColorStop(0, rgba(color, a)); gr.addColorStop(.5, rgba(color, a * .32)); gr.addColorStop(1, rgba(color, 0)); g.fillStyle = gr; g.fillRect(-r, -r, r * 2, r * 2); g.restore();
}
const R = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
const RR = (g, x, y, w, h, r, c, line, lw = 2) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (c) { g.fillStyle = c; g.fill(); } if (line) { g.strokeStyle = line; g.lineWidth = lw; g.stroke(); } };
// painterly texture: soft translucent dabs inside a rectangle
function dabs(g, x, y, w, h, n, seed, cols, o = {}) {
  const r = rng(seed); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip();
  for (let k = 0; k < n; k++) { const px = x + r() * w, py = y + r() * h, L = (o.len || 60) * (.4 + r()), th = (o.th || 10) * (.4 + r()); g.globalAlpha = (o.a || .08) * (.4 + r()); g.fillStyle = cols[Math.floor(r() * cols.length)];
    g.save(); g.translate(px, py); g.rotate((o.ang || 0) + (r() - .5) * (o.jit ?? .3)); g.beginPath(); g.ellipse(0, 0, L, th, 0, 0, TAU); g.fill(); g.restore(); }
  g.restore();
}

// ---------- the city through the window ----------
function city(g, x, y, w, h, seed = 5) {
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip();
  g.fillStyle = lg(g, 0, y, 0, y + h, [[0, '#0a0e2a'], [.45, '#232863'], [.72, '#6a3f84'], [.86, '#d8705e'], [1, '#f2a25c']]); g.fillRect(x, y, w, h);
  const r = rng(seed);
  for (let k = 0; k < 46; k++) { g.globalAlpha = .3 + r() * .6; g.fillStyle = '#dfe6ff'; g.beginPath(); g.arc(x + r() * w, y + r() * h * .5, .6 + r() * 1.1, 0, TAU); g.fill(); } g.globalAlpha = 1;
  // far skyline, then near towers, each with lit windows
  const row = (base, minH, maxH, bw, col, lit, wcol) => { let bx = x - 10; while (bx < x + w) { const ww = bw * (.6 + r() * .9), hh = lerp(minH, maxH, r() ** 1.6); g.fillStyle = col; g.fillRect(bx, base - hh, ww, hh + 60);
      if (r() < .3) g.fillRect(bx + ww * .4, base - hh - 14 - r() * 20, 3, 34);
      for (let wy = base - hh + 6; wy < base + 40; wy += 9) for (let wx = bx + 4; wx < bx + ww - 5; wx += 7) if (r() < lit) { g.fillStyle = wcol[Math.floor(r() * wcol.length)]; g.globalAlpha = .5 + r() * .5; g.fillRect(wx, wy, 3.4, 4.6); g.globalAlpha = 1; }
      bx += ww + 2 + r() * 6; } };
  row(y + h * .86, h * .12, h * .34, 34, '#2c2a5c', .16, ['#ffd58a', '#ffe9b8', '#9fd8ff']);
  row(y + h * 1.0, h * .16, h * .52, 52, '#12132e', .22, ['#ffcf7a', '#fff0c4', '#7fd0ff', '#ffb070']);
  glow(g, x + w * .5, y + h * .9, w * .9, '#ff9c6a', .35, 'screen', .35);
  g.restore();
}
export function cityTwinkle(g, x, y, w, h, t) { // a few windows switching, a mast light blinking
  const r = rng(91); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip();
  for (let k = 0; k < 26; k++) { const px = x + r() * w, py = y + h * (.5 + r() * .5), ph = r() * 10, on = Math.sin(t * (.3 + r() * .5) + ph * 7) > .55 - r() * .5;
    if (on) { g.fillStyle = k % 3 ? '#ffe0a0' : '#a8dcff'; g.globalAlpha = .85; g.fillRect(px, py, 3.4, 4.6); } }
  g.globalAlpha = .5 + .5 * Math.sin(t * 3.1) ** 8; glow(g, x + w * .63, y + h * .44, 14, '#ff4a4a', 1); g.restore();
}

// ---------- the kitchen, wide (static paint, cached at S times the frame) ----------
export function makeKitchen(S = 1.3) {
  const c = mk(1080 * S, 1920 * S), g = c.getContext('2d'); g.scale(S, S);
  // wall and ceiling
  g.fillStyle = lg(g, 0, 296, 0, 1346, [[0, '#1a2038'], [.4, '#2a3654'], [1, '#222a46']]); g.fillRect(0, 296, 1080, 1050);
  dabs(g, 0, 296, 1080, 1050, 260, 3, ['#3a4a6e', '#18203a', '#2e3e60'], { len: 80, th: 16, a: .09, ang: Math.PI / 2, jit: .25 });
  g.fillStyle = lg(g, 0, 0, 0, 296, [[0, '#0b0d1c'], [1, '#161a30']]); g.fillRect(0, 0, 1080, 296);
  dabs(g, 0, 0, 1080, 296, 60, 4, ['#1f2644', '#0a0c18'], { len: 160, th: 14, a: .12, jit: .08 });
  R(g, 0, 292, 1080, 10, '#313c5e'); R(g, 0, 302, 1080, 3, '#0e1122');
  glow(g, 540, 640, 620, '#ffb46a', .30, 'screen', .9); // lamp pool on the wall
  // window with the city
  RR(g, 118, 408, 364, 504, 6, '#4b5880', '#151a30', 3);
  city(g, 138, 428, 324, 464);
  R(g, 294, 428, 12, 464, '#4b5880'); R(g, 138, 652, 324, 10, '#4b5880');
  R(g, 294, 428, 3, 464, '#7f90bd'); R(g, 138, 652, 324, 2, '#7f90bd');
  for (let k = 0; k < 9; k++) { R(g, 138, 430 + k * 11, 324, 7, rgba('#8f9cc4', .92)); R(g, 138, 436 + k * 11, 324, 2, '#2a3252'); } // blinds, half raised
  R(g, 448, 430, 2, 210, '#aab6d8'); RR(g, 444, 636, 10, 16, 3, '#cdd6ee');
  RR(g, 104, 904, 392, 18, 3, '#6c7aa6', '#151a30', 2.5); R(g, 108, 906, 384, 3, '#a9c2f2'); // sill, lit by the city
  fs(g, P('M168,904 L176,862 L222,862 L230,904 Z'), '#8a4a3c', '#1c1426', 2.2); // plant pot
  g.fillStyle = '#1f4a44'; g.strokeStyle = '#122a2c'; g.lineWidth = 2; for (const [a, L, wv] of [[-1.9, 78, 14], [-1.4, 96, 16], [-1.0, 84, 14], [-2.3, 64, 12], [-.6, 60, 12], [-1.65, 70, 11]]) { g.save(); g.translate(199, 862); g.rotate(a + Math.PI / 2); g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(wv, -L * .5, 0, -L); g.quadraticCurveTo(-wv, -L * .5, 0, 0); g.fill(); g.stroke(); g.restore(); }
  RR(g, 396, 872, 36, 32, 5, '#c9cfe6', '#1c1426', 2.2); g.strokeStyle = '#1c1426'; g.lineWidth = 3; g.beginPath(); g.arc(434, 888, 9, -1.2, 1.2); g.stroke();
  glow(g, 300, 660, 420, '#5d7fe0', .22);
  // backsplash tiles and counter
  R(g, 30, 922, 566, 46, '#2b3757'); g.strokeStyle = rgba('#131830', .7); g.lineWidth = 1.5; for (let x = 30; x < 596; x += 31) { g.beginPath(); g.moveTo(x, 922); g.lineTo(x, 968); g.stroke(); } g.beginPath(); g.moveTo(30, 945); g.lineTo(596, 945); g.stroke();
  R(g, 20, 964, 586, 18, '#7482ae'); R(g, 20, 964, 586, 4, '#b4c4ee'); R(g, 20, 982, 586, 6, '#10142a');
  g.fillStyle = lg(g, 0, 988, 0, 1346, [[0, '#2c3858'], [1, '#1a2038']]); g.fillRect(30, 988, 566, 358);
  for (const x of [44, 186, 328, 470]) { RR(g, x, 1004, 126, 300, 4, '#33416a', '#131830', 2.5); RR(g, x + 96, 1040, 8, 44, 3, '#93a2cc'); }
  R(g, 30, 1316, 566, 30, '#0f1326');
  // dish rack, kettle (the steam is animated on top)
  g.strokeStyle = '#93a2cc'; g.lineWidth = 3; g.strokeRect(46, 928, 96, 34); for (let k = 0; k < 5; k++) { g.fillStyle = '#d5dcf0'; g.beginPath(); g.ellipse(60 + k * 17, 934, 5, 26, .12, 0, TAU); g.fill(); g.strokeStyle = '#1c1426'; g.lineWidth = 1.6; g.stroke(); }
  fs(g, P('M506,964 C498,930 506,900 520,892 L566,892 C580,900 588,930 580,964 Z'), '#9aa7cc', '#1c1426', 2.4); fs(g, P('M506,932 L484,914 L490,908 L510,920 Z'), '#9aa7cc', '#1c1426', 2.2);
  g.strokeStyle = '#1c1426'; g.lineWidth = 5; g.beginPath(); g.arc(543, 892, 24, Math.PI, 0); g.stroke(); R(g, 524, 902, 8, 50, rgba('#ffffff', .35));
  // shelf and clock between the window and the fridge
  R(g, 494, 700, 112, 10, '#5a6690'); R(g, 494, 710, 112, 4, '#10142a');
  RR(g, 504, 652, 26, 48, 3, '#b0563e', '#1c1426', 2); RR(g, 536, 664, 22, 36, 3, '#d0b064', '#1c1426', 2); RR(g, 564, 646, 30, 54, 3, '#4f8a82', '#1c1426', 2);
  g.fillStyle = '#e8e6da'; g.beginPath(); g.arc(550, 560, 40, 0, TAU); g.fill(); g.strokeStyle = '#1c1426'; g.lineWidth = 5; g.stroke();
  g.lineWidth = 2; for (let k = 0; k < 12; k++) { const a = k / 12 * TAU; g.beginPath(); g.moveTo(550 + Math.cos(a) * 33, 560 + Math.sin(a) * 33); g.lineTo(550 + Math.cos(a) * 37, 560 + Math.sin(a) * 37); g.stroke(); }
  g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(550, 560); g.lineTo(550 + 20 * Math.cos(-.35), 560 + 20 * Math.sin(-.35)); g.moveTo(550, 560); g.lineTo(550 + 30 * Math.cos(2.3), 560 + 30 * Math.sin(2.3)); g.stroke();
  // fridge
  g.fillStyle = lg(g, 620, 0, 900, 0, [[0, '#56628a'], [.25, '#687599'], [1, '#3b4568']]); g.beginPath(); g.roundRect(620, 611, 280, 735, 8); g.fill(); g.strokeStyle = '#131830'; g.lineWidth = 3; g.stroke();
  R(g, 620, 822, 280, 5, '#131830'); RR(g, 636, 700, 10, 96, 5, '#a9b6dc', '#131830', 2); RR(g, 636, 850, 10, 150, 5, '#a9b6dc', '#131830', 2);
  dabs(g, 620, 611, 280, 735, 50, 8, ['#8090bb', '#2c3558'], { len: 70, th: 10, a: .1, ang: Math.PI / 2, jit: .1 });
  // on the fridge door: a calendar (2008), notes, a photo
  g.save(); g.translate(790, 900); g.rotate(-.03); RR(g, -50, -64, 100, 128, 2, '#eee9dc', '#1c1426', 2); R(g, -50, -64, 100, 30, '#b8443c'); text(g, '2008', 0, -42, '700 24px "Oswald"', '#fff4e0', { ls: 2 });
  for (let r = 0; r < 5; r++) for (let q = 0; q < 7; q++) R(g, -42 + q * 12.4, -24 + r * 17, 8, 9, (r * 7 + q) % 9 === 4 ? '#b8443c' : '#b9b4a8'); g.restore();
  g.save(); g.translate(690, 880); g.rotate(.06); R(g, -24, -24, 48, 48, '#e8d36a'); g.strokeStyle = '#7a6a2a'; g.lineWidth = 2; for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(-16, -10 + k * 11); g.lineTo(14 - k * 6, -10 + k * 11); g.stroke(); } g.restore();
  g.save(); g.translate(716, 960); g.rotate(-.08); R(g, -22, -22, 44, 44, '#e89a8a'); g.strokeStyle = '#8a4038'; g.lineWidth = 2; for (let k = 0; k < 2; k++) { g.beginPath(); g.moveTo(-14, -8 + k * 12); g.lineTo(12, -8 + k * 12); g.stroke(); } g.restore();
  g.save(); g.translate(820, 720); g.rotate(.05); RR(g, -34, -26, 68, 52, 2, '#f0ece0', '#1c1426', 2); g.fillStyle = lg(g, 0, -20, 0, 20, [[0, '#7fb0e0'], [.6, '#e8c890'], [1, '#5a8a5a']]); g.fillRect(-28, -20, 56, 40); g.restore();
  for (const [mx, my, mc] of [[690, 854, '#d0483e'], [716, 936, '#4fa08a'], [820, 692, '#e0b040'], [760, 834, '#5a7fd0']]) { g.fillStyle = mc; g.beginPath(); g.arc(mx, my, 6, 0, TAU); g.fill(); g.strokeStyle = '#131830'; g.lineWidth = 1.5; g.stroke(); }
  // doorway to the right, cardboard boxes
  g.fillStyle = lg(g, 900, 0, 1080, 0, [[0, '#0b0d1c'], [1, '#12152a']]); g.fillRect(912, 380, 168, 966); R(g, 900, 372, 14, 974, '#3b4770'); R(g, 900, 372, 180, 12, '#3b4770');
  for (const [bx, by, bw, bh, rot] of [[930, 1200, 150, 146, .02], [946, 1090, 120, 112, -.04]]) { g.save(); g.translate(bx + bw / 2, by + bh / 2); g.rotate(rot); RR(g, -bw / 2, -bh / 2, bw, bh, 3, '#7a6248', '#1c1426', 2.5); R(g, -bw / 2, -bh / 2, bw, 16, '#8f7556'); R(g, -8, -bh / 2, 16, bh, rgba('#c8b088', .5)); g.restore(); }
  // floor: boards running to a vanishing point, baseboard, a pool of lamp light
  g.fillStyle = lg(g, 0, 1346, 0, 1920, [[0, '#2b2944'], [.4, '#211f36'], [1, '#100f1c']]); g.fillRect(0, 1346, 1080, 574);
  g.save(); g.beginPath(); g.rect(0, 1346, 1080, 574); g.clip(); g.strokeStyle = rgba('#0c0b18', .8); g.lineWidth = 2.5;
  for (let k = -14; k <= 14; k++) { g.beginPath(); g.moveTo(540 + k * 44, 1346); g.lineTo(540 + k * 190, 1920); g.stroke(); }
  dabs(g, 0, 1346, 1080, 574, 120, 12, ['#3c3a5e', '#0c0b18'], { len: 120, th: 9, a: .1, jit: .06 }); g.restore();
  R(g, 0, 1326, 1080, 20, '#141830'); R(g, 0, 1326, 1080, 3, '#39446a');
  glow(g, 540, 1560, 560, '#ffac5e', .22, 'screen', .38);
  // corner darkening so the eye stays on the table
  g.fillStyle = lg(g, 0, 0, 0, 1920, [[0, 'rgba(6,6,18,.55)'], [.2, 'rgba(6,6,18,0)'], [.8, 'rgba(6,6,18,0)'], [1, 'rgba(6,6,18,.6)']]); g.fillRect(0, 0, 1080, 1920);
  return c;
}

// ---------- the TV and the broadcast ----------
// the election as a stage: bunting, two flags, an empty podium in a spotlight, a lower third that reads ELECTION 2008
export function broadcast(g, x, y, w, h, t, o = {}) {
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, w * .05); g.clip(); g.translate(x, y); const u = w / 200; g.scale(u, u); const H = h / u;
  g.fillStyle = lg(g, 0, 0, 0, H, [[0, '#10245e'], [.6, '#1c3f96'], [1, '#0e1c4a']]); g.fillRect(0, 0, 200, H);
  for (let k = 0; k < 9; k++) R(g, k * 25 + 4, 0, 10, H, rgba('#0a1638', .35)); // curtain folds
  glow(g, 100, H * .5, 110, '#bfe0ff', .55); // spotlight
  for (let k = 0; k < 5; k++) { const cx = 20 + k * 40; g.save(); g.translate(cx, 4); for (let s = 0; s < 3; s++) { g.fillStyle = ['#d8362e', '#f4f1e8', '#2a55c8'][s]; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, 22 - s * 6.5, 0, Math.PI); g.closePath(); g.fill(); } g.restore(); } // bunting
  for (const [fx, dir] of [[26, 1], [174, -1]]) { // flags on poles, stirring
    R(g, fx - 1.5, 30, 3, H - 60, '#d9c27a'); g.beginPath(); g.arc(fx, 29, 3.4, 0, TAU); g.fillStyle = '#e8d08a'; g.fill();
    const wv = Math.sin(t * 1.6 + fx) * 2.5; g.save(); g.translate(fx, 34); g.scale(dir, 1);
    const fl = P(`M0,0 L34,${4 + wv} C36,${30 + wv} 30,54 26,74 L0,70 Z`); inside(g, fl, () => { for (let s = 0; s < 8; s++) R(g, s * 4.6, -4, 4.6, 90, s % 2 ? '#f4f1e8' : '#d8362e'); R(g, -2, -4, 22, 30, '#22469e'); g.fillStyle = '#f4f1e8'; for (let a = 0; a < 6; a++) { g.beginPath(); g.arc(4 + (a % 3) * 6, 6 + Math.floor(a / 3) * 9, 1.3, 0, TAU); g.fill(); } });
    g.restore(); }
  // podium with two microphones
  const py = H * .46; fs(g, P(`M72,${py} L128,${py} L122,${H - 34} L78,${H - 34} Z`), '#7a4a2c', '#2a160e', 1.6); R(g, 66, py - 7, 68, 8, '#9a6238'); g.strokeStyle = '#2a160e'; g.lineWidth = 1.4; g.strokeRect(66, py - 7, 68, 8);
  RR(g, 86, py + 10, 28, 22, 3, '#22469e', '#f4f1e8', 1.5); g.fillStyle = '#f4f1e8'; const st = new Path2D(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * TAU / 10, rr = k % 2 ? 3 : 7.4; st[k ? 'lineTo' : 'moveTo'](100 + Math.cos(a) * rr, py + 21 + Math.sin(a) * rr); } g.fill(st);
  g.strokeStyle = '#11131c'; g.lineWidth = 1.8; g.beginPath(); g.moveTo(92, py - 7); g.lineTo(88, py - 24); g.moveTo(108, py - 7); g.lineTo(112, py - 24); g.stroke(); RR(g, 85, py - 31, 6, 9, 2.5, '#11131c'); RR(g, 109, py - 31, 6, 9, 2.5, '#11131c');
  // lower third
  R(g, 0, H - 32, 200, 32, '#0c1436'); R(g, 0, H - 32, 200, 3, '#d8362e'); R(g, 0, H - 6, 200, 6, '#d8362e');
  text(g, 'ELECTION 2008', 100, H - 11.5, '700 15px "Oswald"', '#ffffff', { ls: 1.2 });
  // scanlines, roll bar, flicker
  g.fillStyle = 'rgba(0,0,10,.16)'; for (let sy = 0; sy < H; sy += 3) g.fillRect(0, sy, 200, 1);
  const ry = ((t * 46) % (H + 60)) - 30; g.fillStyle = lg(g, 0, ry - 16, 0, ry + 16, [[0, 'rgba(255,255,255,0)'], [.5, 'rgba(255,255,255,.10)'], [1, 'rgba(255,255,255,0)']]); g.fillRect(0, ry - 16, 200, 32);
  g.fillStyle = rgba('#bfe6ff', .05 + .05 * flicker(t)); g.fillRect(0, 0, 200, H);
  g.restore();
}
export const flicker = (t) => .5 + .5 * noise1(Math.floor(t * 15) * .73, 9) * .8 + .2 * Math.sin(t * 7.3);
export function tv(g, x, y, w, t, o = {}) { // a small CRT set: x,y = top left of the body, w = body width
  const h = w * .8, u = w / 210;
  g.strokeStyle = '#8a94b8'; g.lineWidth = 2.5 * u; g.lineCap = 'round'; g.beginPath(); g.moveTo(x + w * .46, y + 2); g.lineTo(x + w * .26, y - 46 * u); g.moveTo(x + w * .54, y + 2); g.lineTo(x + w * .78, y - 52 * u); g.stroke();
  g.beginPath(); g.roundRect(x, y, w, h, 12 * u); g.fillStyle = lg(g, x, y, x, y + h, [[0, '#3d4568'], [1, '#1c2038']]); g.fill(); g.strokeStyle = '#0c0e1c'; g.lineWidth = 3 * u; g.stroke();
  const sx = x + 12 * u, sy = y + 12 * u, sw = w - 58 * u, sh = h - 24 * u;
  g.beginPath(); g.roundRect(sx - 4 * u, sy - 4 * u, sw + 8 * u, sh + 8 * u, 12 * u); g.fillStyle = '#0a0b16'; g.fill();
  broadcast(g, sx, sy, sw, sh, t, o);
  for (let k = 0; k < 2; k++) { g.beginPath(); g.arc(x + w - 23 * u, y + (34 + k * 30) * u, 9 * u, 0, TAU); g.fillStyle = '#586088'; g.fill(); g.strokeStyle = '#0c0e1c'; g.lineWidth = 2 * u; g.stroke(); }
  for (let k = 0; k < 5; k++) R(g, x + w - 36 * u, y + (94 + k * 9) * u, 26 * u, 3 * u, '#0c0e1c');
  g.beginPath(); g.arc(x + w - 23 * u, y + h - 16 * u, 3 * u, 0, TAU); g.fillStyle = '#ff5a4a'; g.fill();
  return { sx, sy, sw, sh };
}

// ---------- lamp ----------
export function lamp(g, x, yTop, len, sway, o = {}) { // cord from (x, yTop), shade at the end, swinging by "sway" radians
  g.save(); g.translate(x, yTop); g.rotate(sway); const s = o.s || 1;
  g.strokeStyle = '#0c0d18'; g.lineWidth = 3 * s; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, len); g.stroke();
  const sh = P(`M${-14 * s},${len} L${14 * s},${len} L${62 * s},${len + 70 * s} L${-62 * s},${len + 70 * s} Z`);
  g.fillStyle = lg(g, -62 * s, 0, 62 * s, 0, [[0, '#2a2f4a'], [.5, '#59648c'], [1, '#22263e']]); g.fill(sh); g.strokeStyle = '#0c0d18'; g.lineWidth = 2.5 * s; g.stroke(sh);
  g.fillStyle = '#fff3d0'; g.beginPath(); g.ellipse(0, len + 70 * s, 60 * s, 9 * s, 0, 0, TAU); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(0, len + 72 * s, 22 * s, 6 * s, 0, 0, TAU); g.fill();
  g.restore();
}
export function lampCone(g, x, y, w0, w1, h, a = .16, col = '#ffd9a0') { // the visible shaft of light under the shade
  g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = lg(g, 0, y, 0, y + h, [[0, rgba(col, a)], [.7, rgba(col, a * .35)], [1, rgba(col, 0)]]);
  g.beginPath(); g.moveTo(x - w0, y); g.lineTo(x + w0, y); g.lineTo(x + w1, y + h); g.lineTo(x - w1, y + h); g.closePath(); g.fill(); g.restore();
}
export function steam(g, x, y, t, n = 5, a = .2) {
  g.save(); g.globalCompositeOperation = 'screen';
  for (let k = 0; k < n; k++) { const u = (t * .16 + k / n) % 1, px = x + Math.sin(u * 5 + k * 2 + t * .4) * 10 * (0.4 + u), py = y - u * 100; glow(g, px, py, 12 + u * 26, '#cfe0ff', a * Math.sin(u * Math.PI)); }
  g.restore();
}

// ---------- props ----------
const INK = '#2a1b30';
export function table(g, o = {}) { // the kitchen table, wide shot coordinates
  const top = P('M196,1128 L884,1128 L966,1224 L114,1224 Z');
  g.fillStyle = lg(g, 0, 1128, 0, 1224, [[0, '#8a6244'], [1, '#b98658']]); g.fill(top);
  inside(g, top, () => { glow(g, 540, 1168, 330, '#ffe0a8', .55, 'screen', .3); g.strokeStyle = rgba('#5a3a26', .35); g.lineWidth = 1.5; for (let k = -6; k <= 6; k++) { g.beginPath(); g.moveTo(540 + k * 52, 1128); g.lineTo(540 + k * 66, 1224); g.stroke(); } });
  g.strokeStyle = INK; g.lineWidth = 2.4; g.stroke(top);
  g.fillStyle = lg(g, 0, 1224, 0, 1262, [[0, '#6b4630'], [1, '#3e2a26']]); g.fillRect(114, 1224, 852, 36); g.strokeRect(114, 1224, 852, 36);
  for (const [x0, x1] of [[132, 172], [908, 948]]) { g.fillStyle = lg(g, x0, 0, x1, 0, [[0, '#4a3028'], [1, '#2a1c20']]); g.fillRect(x0, 1260, x1 - x0, 330); g.strokeRect(x0, 1260, x1 - x0, 330); }
  for (const [x0, x1] of [[236, 262], [818, 844]]) { g.fillStyle = '#1e1620'; g.fillRect(x0, 1260, x1 - x0, 190); }
  g.fillStyle = 'rgba(8,6,16,.5)'; g.beginPath(); g.ellipse(540, 1590, 470, 46, 0, 0, TAU); g.fill();
}
export function plainBox(g, x, y, w, h, o = {}) { // an ordinary cereal box: no brand, no words
  const d = w * .34;
  fs(g, P(`M${x + w},${y} L${x + w + d},${y - d * .28} L${x + w + d},${y + h - d * .28} L${x + w},${y + h} Z`), '#9a9ab0', INK, 2.2);
  fs(g, P(`M${x},${y} L${x + d},${y - d * .28} L${x + w + d},${y - d * .28} L${x + w},${y} Z`), '#e8e6e0', INK, 2.2);
  const f = P(`M${x},${y} L${x + w},${y} L${x + w},${y + h} L${x},${y + h} Z`); fs(g, f, '#e9e4d6', null);
  inside(g, f, () => { R(g, x, y + h * .12, w, h * .2, '#d95a3a'); g.fillStyle = '#f3d27a'; g.beginPath(); g.arc(x + w * .5, y + h * .64, w * .3, 0, TAU); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x + w * .5, y + h * .68, w * .26, w * .1, 0, 0, TAU); g.fill();
    g.fillStyle = '#c8873c'; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + w * (.34 + k * .08), y + h * (.66 + (k % 2) * .025), w * .035, 0, TAU); g.fill(); }
    R(g, x + w * .2, y + h * .18, w * .6, h * .05, '#fff'); R(g, x + w * .14, y + h * .88, w * .4, h * .025, '#8a8678'); R(g, x + w * .14, y + h * .925, w * .26, h * .02, '#8a8678');
    g.fillStyle = 'rgba(40,30,70,.16)'; g.fillRect(x, y, w * .16, h); });
  fs(g, f, null, INK, 2.2);
}
export function bowl(g, x, y, s = 1, o = {}) { // bowl with a spoon, a few rings floating
  g.save(); g.translate(x, y); g.scale(s, s);
  g.strokeStyle = INK; g.lineWidth = 2.2 * pen.k / s; g.lineCap = 'round';
  g.save(); g.rotate(-.5); RR(g, 20, -70, 7, 62, 3, '#c9d0e4', INK, 2 * pen.k / s); g.restore();
  const b = P('M-52,-22 C-48,14 -30,30 0,30 C30,30 48,14 52,-22 Z'); fs(g, b, '#eef0f6', INK, 2.2 / s); inside(g, b, () => { g.fillStyle = '#a9b0d0'; g.fill(P('M-60,-22 L-30,-22 C-28,6 -16,22 6,30 L-40,40 Z')); R(g, -60, -8, 120, 5, '#5a7fd0'); });
  g.fillStyle = '#fbf8ee'; g.beginPath(); g.ellipse(0, -22, 52, 11, 0, 0, TAU); g.fill(); g.stroke();
  g.strokeStyle = '#c8873c'; g.lineWidth = 3.4; for (const [rx, ry] of [[-22, -23], [-4, -19], [14, -24], [28, -20], [-34, -21]]) { g.beginPath(); g.ellipse(rx, ry, 5, 2.6, 0, 0, TAU); g.stroke(); }
  g.restore();
}
export function card(g, x, y, rot, col, s = 1) { // a blank bank card: no network mark, no numbers
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s * .46); RR(g, -34, -21, 68, 42, 5, col, INK, 2 * pen.k); R(g, -34, -12, 68, 8, 'rgba(12,10,28,.7)'); RR(g, -26, 2, 12, 9, 2, '#e8c66a'); g.restore();
}
export function wallet(g, o = {}) { // open billfold, drawn around its fold (origin), empty
  const sp = o.spread ?? 1; // 0 closed .. 1 open flat
  fs(g, P(`M-4,-30 L${-64 * sp - 4},-26 C${-70 * sp - 4},-10 ${-70 * sp - 4},10 ${-64 * sp - 4},26 L-4,30 Z`), '#5a3626', INK, 2.2);
  fs(g, P(`M4,-30 L${64 * sp + 4},-26 C${70 * sp + 4},-10 ${70 * sp + 4},10 ${64 * sp + 4},26 L4,30 Z`), '#6b4230', INK, 2.2);
  fs(g, P('M-5,-31 L5,-31 L5,31 L-5,31 Z'), '#3e241a', INK, 1.8);
  if (sp > .5) { g.fillStyle = '#2a1812'; g.fillRect(-58 * sp, -18, 48 * sp, 4); g.fillRect(12 * sp, -18, 48 * sp, 4); g.fillRect(12 * sp, -6, 48 * sp, 3); g.fillStyle = '#1b0f0c'; g.fillRect(-58 * sp, -14, 48 * sp, 26); }
}
export function laptop(g, x, y, s = 1, t = 0) { // open laptop seen from the back-side three-quarter: lid glow only, no logo
  g.save(); g.translate(x, y); g.scale(s, s);
  fs(g, P('M-70,0 L60,0 L84,26 L-58,26 Z'), '#8b93b0', INK, 2.2 / s);
  fs(g, P('M-70,0 L-84,-88 L44,-88 L60,0 Z'), '#aeb6d2', INK, 2.2 / s);
  g.restore();
}
export function letterNO(g, w, h, o = {}) { // a rejection letter: grey lines for text, one red stamp that says NO. origin = centre
  g.save();
  g.fillStyle = 'rgba(6,4,16,.35)'; g.fillRect(-w / 2 + 8, -h / 2 + 12, w, h);
  g.fillStyle = lg(g, 0, -h / 2, 0, h / 2, [[0, '#fbf8f0'], [1, '#e2ddd0']]); g.fillRect(-w / 2, -h / 2, w, h); g.strokeStyle = INK; g.lineWidth = 2.2 * pen.k; g.strokeRect(-w / 2, -h / 2, w, h);
  R(g, -w * .38, -h * .40, w * .3, h * .045, '#3d4a78'); R(g, -w * .38, -h * .33, w * .18, h * .018, '#9a9cae');
  const r = rng(o.seed || 1); for (let k = 0; k < 9; k++) R(g, -w * .38, -h * .22 + k * h * .058, w * (.5 + r() * .26), h * .02, '#a9a9b8');
  R(g, -w * .38, h * .36, w * .22, h * .02, '#a9a9b8');
  if (o.stamp !== 0) stampNO(g, w * .1, h * .12, w * .62, o.stamp ?? 1);
  g.restore();
}
export function stampNO(g, x, y, w, a = 1, rot = -.2) { // the red stamp. w = stamp width
  g.save(); g.translate(x, y); g.rotate(rot); g.globalAlpha *= a; const h = w * .56, col = '#d42a2a';
  g.strokeStyle = col; g.lineWidth = w * .06; g.lineJoin = 'round'; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, w * .06); g.stroke();
  g.lineWidth = w * .02; g.beginPath(); g.roundRect(-w / 2 + w * .07, -h / 2 + w * .07, w - w * .14, h - w * .14, w * .03); g.stroke();
  text(g, 'NO', 0, h * .27, `700 ${w * .44}px "Oswald"`, col, { ls: w * .04 });
  g.restore();
}
// the finished boxes. kind 'O' = OBAMA O's (blue), 'C' = CAP'N McCAIN'S (red). origin = centre of the front face.
export function heroBox(g, kind, w, h, o = {}) {
  const d = w * .30, sd = o.side ?? 1, x = -w / 2, y = -h / 2, up = o.up ?? .22; // side face on the right (sd=1) or left (-1); top seen from below when up < 0
  const C = kind === 'O' ? { a: '#3f7fe8', b: '#1a3f9c', side: '#122c72', top: '#5f98f0', accent: '#ffd23e', band: '#e23c32' } : { a: '#e8483c', b: '#a01c1c', side: '#6e1216', top: '#f0685a', accent: '#ffd23e', band: '#1f3f9c' };
  const sx = sd > 0 ? x + w : x;
  fs(g, P(`M${sx},${y} L${sx + sd * d},${y - d * up} L${sx + sd * d},${y + h - d * up} L${sx},${y + h} Z`), C.side, INK, 2.4);
  if (up > 0) fs(g, P(`M${x},${y} L${x + sd * d},${y - d * up} L${x + w + sd * d},${y - d * up} L${x + w},${y} Z`), C.top, INK, 2.4);
  else fs(g, P(`M${x},${y + h} L${x + sd * d},${y + h - d * up} L${x + w + sd * d},${y + h - d * up} L${x + w},${y + h} Z`), mix(C.side, '#000000', .3), INK, 2.4);
  const f = P(`M${x},${y} L${x + w},${y} L${x + w},${y + h} L${x},${y + h} Z`);
  g.fillStyle = lg(g, 0, y, 0, y + h, [[0, C.a], [1, C.b]]); g.fill(f);
  inside(g, f, () => {
    // sunburst behind the name
    g.save(); g.translate(0, y + h * .3); g.globalAlpha = .16; g.fillStyle = '#ffffff'; for (let k = 0; k < 14; k++) { g.rotate(TAU / 14); g.beginPath(); g.moveTo(0, 0); g.lineTo(w * 1.2, -w * .1); g.lineTo(w * 1.2, w * .1); g.closePath(); g.fill(); } g.restore();
    R(g, x, y + h * .045, w, h * .028, C.accent); R(g, x, y + h * .93, w, h * .028, C.accent);
    // stars
    const star = (cx, cy, r, col) => { g.fillStyle = col; g.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * TAU / 10, rr = k % 2 ? r * .42 : r; g[k ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); } g.closePath(); g.fill(); };
    star(x + w * .14, y + h * .14, w * .055, '#fff'); star(x + w * .86, y + h * .14, w * .055, '#fff'); star(x + w * .5, y + h * .115, w * .04, C.accent);
    // the name, set in code
    if (kind === 'O') {
      text(g, 'OBAMA', 0, y + h * .30, `700 ${w * .245}px "Oswald"`, '#ffffff', { stroke: '#0c1c50', sw: w * .035, ls: w * .008 });
      text(g, "O's", 0, y + h * .50, `700 ${w * .33}px "Oswald"`, C.accent, { stroke: '#0c1c50', sw: w * .04 });
    } else {
      text(g, "CAP'N", 0, y + h * .28, `700 ${w * .21}px "Oswald"`, '#ffffff', { stroke: '#4a0c10', sw: w * .035, ls: w * .008 });
      text(g, "McCAIN'S", 0, y + h * .45, `700 ${w * .185}px "Oswald"`, C.accent, { stroke: '#4a0c10', sw: w * .035 });
    }
    // a bowl of cereal
    const by = y + h * .76, bw = w * .34; g.fillStyle = '#fbf8ee'; g.strokeStyle = INK; g.lineWidth = 2 * pen.k;
    const bl = P(`M${-bw},${by - bw * .1} C${-bw * .9},${by + bw * .6} ${-bw * .5},${by + bw * .78} 0,${by + bw * .78} C${bw * .5},${by + bw * .78} ${bw * .9},${by + bw * .6} ${bw},${by - bw * .1} Z`); fs(g, bl, '#f4f2ea', INK, 2);
    inside(g, bl, () => { R(g, -bw, by + bw * .22, bw * 2, bw * .1, C.band); g.fillStyle = 'rgba(60,50,110,.22)'; g.fillRect(-bw, by - bw, bw * .5, bw * 2); });
    g.fillStyle = '#fffdf4'; g.beginPath(); g.ellipse(0, by - bw * .1, bw, bw * .24, 0, 0, TAU); g.fill(); g.stroke();
    if (kind === 'O') { g.strokeStyle = '#c98a3a'; g.lineWidth = w * .028; for (const [rx, ry] of [[-.55, -.12], [-.2, -.02], [.18, -.16], [.5, -.06], [-.02, -.24], [.34, .02], [-.4, .02]]) { g.beginPath(); g.ellipse(rx * bw, by + ry * bw - bw * .04, bw * .13, bw * .07, 0, 0, TAU); g.stroke(); }
      for (const [rx, ry, rr] of [[-.78, -1.5, .2], [.74, -1.2, .16], [.2, -1.75, .13]]) { g.lineWidth = w * .03; g.beginPath(); g.ellipse(rx * bw, by + ry * bw * .5, bw * rr, bw * rr * .8, .3, 0, TAU); g.stroke(); } }
    else { g.fillStyle = '#d99a3c'; g.strokeStyle = '#8a5a1c'; g.lineWidth = 1.5 * pen.k; for (const [rx, ry] of [[-.55, -.12], [-.2, -.02], [.18, -.16], [.5, -.06], [-.02, -.24], [.34, .02], [-.4, .02], [-.7, -.02], [.7, -.14]]) { g.beginPath(); g.roundRect(rx * bw - bw * .1, by + ry * bw - bw * .12, bw * .2, bw * .16, bw * .05); g.fill(); g.stroke(); }
      // a captain's hat (a hat only, no face)
      g.save(); g.translate(0, y + h * .575); const hw = w * .2; fs(g, P(`M${-hw},0 C${-hw * 1.1},${-hw * .6} ${hw * 1.1},${-hw * .6} ${hw},0 Z`), '#f4f2ea', INK, 2); fs(g, P(`M${-hw * .9},0 L${hw * .9},0 L${hw * .8},${hw * .22} L${-hw * .8},${hw * .22} Z`), '#16224e', INK, 2); fs(g, P(`M${-hw * 1.05},${hw * .22} Q0,${hw * .5} ${hw * 1.05},${hw * .22} Q0,${hw * .34} ${-hw * 1.05},${hw * .22} Z`), '#0c1230', INK, 2); g.fillStyle = C.accent; g.beginPath(); g.arc(0, hw * .1, hw * .1, 0, TAU); g.fill(); g.restore(); }
    // gloss and form shadow
    g.fillStyle = lg(g, x, 0, x + w, 0, sd > 0 ? [[0, 'rgba(255,255,255,.16)'], [.3, 'rgba(255,255,255,0)'], [.8, 'rgba(10,8,40,0)'], [1, 'rgba(10,8,40,.28)']] : [[0, 'rgba(10,8,40,.28)'], [.2, 'rgba(10,8,40,0)'], [.7, 'rgba(255,255,255,0)'], [1, 'rgba(255,255,255,.16)']]); g.fillRect(x, y, w, h);
  });
  fs(g, f, null, INK, 2.6);
}
export function priceTag(g, w, o = {}) { // origin = the hole where the string ties; the tag hangs below
  const h = w * .62;
  g.save(); g.fillStyle = 'rgba(6,4,16,.3)'; g.beginPath(); g.roundRect(-w * .5 + 6, h * .2 + 8, w, h, w * .06); g.fill();
  const tg = P(`M${-w * .5},${h * .46} L${-w * .26},${h * .2} L${w * .5},${h * .2} L${w * .5},${h * 1.2} L${-w * .26},${h * 1.2} L${-w * .5},${h * .94} Z`);
  g.save(); g.translate(w * .22, -h * .2); fs(g, tg, '#fff6dc', INK, 2.6); inside(g, tg, () => { g.fillStyle = 'rgba(190,150,80,.25)'; g.fillRect(-w, h * .95, w * 2, h); g.strokeStyle = '#d42a2a'; g.lineWidth = w * .016; g.strokeRect(-w * .2, h * .29, w * .64, h * .82); });
  g.fillStyle = '#1d1426'; g.beginPath(); g.arc(-w * .34, h * .7, w * .045, 0, TAU); g.fill();
  text(g, '$40', w * .13, h * .93, `700 ${w * .44}px "Oswald"`, '#d42a2a', {});
  g.restore(); g.restore();
  return { hole: [w * .22 - w * .34, -h * .2 + h * .7] };
}
export function pencil(g, len = 190, o = {}) { // origin = the tip, body runs along +x
  fs(g, P(`M0,0 L26,-7 L26,7 Z`), '#e8c9a0', INK, 1.8); fs(g, P('M0,0 L9,-2.6 L9,2.6 Z'), '#2a2630');
  g.fillStyle = lg(g, 0, -8, 0, 8, [[0, '#ffd84a'], [.5, '#f0b62a'], [1, '#b8801c']]); g.fillRect(26, -7, len - 50, 14); g.strokeStyle = INK; g.lineWidth = 1.8 * pen.k; g.strokeRect(26, -7, len - 50, 14);
  R(g, len - 24, -7.5, 12, 15, '#b9c0d0'); g.strokeRect(len - 24, -7.5, 12, 15); RR(g, len - 12, -7, 14, 14, 4, '#e88a8a', INK, 1.8 * pen.k);
}
