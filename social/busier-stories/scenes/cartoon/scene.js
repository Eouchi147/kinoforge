// SAVED BY CEREAL: one scene, hand-drawn 2D cartoon (ink on gouache), 13.9 s, 417 frames at 30 fps, 1080x1920.
//
// PLAN (word times from scenes/cereal-scene/timeline.json; characters on twos, camera and effects on ones)
// Shot 1  WIDE, night kitchen        0.00 to 5.00 s (frames 0..149)   slow push in
//   0.47 "2008."      the TV lower third ELECTION 2008 slides in (wall calendar also reads 2008)
//   1.51 "Two"        Tall lifts the wallet;  1.83 "founders" it is upside down over his waiting palm
//   2.47 "out" 2.63 "of" 2.75 "money."   three shakes, one moth flutters out and goes to the lamp; Short drags his hands down his face and watches
//   3.29 "Every"      letter 1 lands (3.40), both flinch and sink
//   3.69 "investor"   letter 2 lands (3.82), lower
//   4.41 "no."        letter 3 slaps down on the word (4.44): Tall's chin hits the table, Short has sunk to his eyes
// Shot 2  CLOSE on Tall              5.00 to 7.73 s (frames 150..231)  cut on "So,": the turn starts in his eyes
//   5.63 "in the middle"  eyes drift up to the TV;  6.43 "presidential" head follows, the election glows on his face
//   7.07 "election,"  eyes drop to the cereal box, back to the TV, to the box again
//   7.50 anticipation (squash), 7.63 "they": he shoots upright, the idea lands
// Shot 3  TWO SHOT over the table    7.73 to 9.50 s (frames 232..284)  cut on the action, pencil hits paper on "design" 7.79
//   7.79 to 8.60      Tall sketches fast (smears), Short leans in with one brow up
//   8.67 "cereal."    Tall turns the sketch to us: a cereal box;  9.00 Short gets it
// Shot 4  HERO, dawn                 9.50 to 13.90 s (frames 285..416) match cut sketch to finished box on "$40" 9.51
//   9.51 "Forty dollars"  OBAMA O's goes up like a trophy, the $40 tag swings in; CAP'N McCAIN'S stands on the table
//   10.37 "box."      Short pats his box; then the pose holds and lives: breathing, blinks, tag, TV flicker, sunrise
//
// Why each cut: 1>2 the story moves from the room to one mind; 2>3 the idea becomes work; 3>4 night becomes morning,
// the drawing becomes the thing (same screen position), and the price lands on its word.
import { TAU, clamp, lerp, smooth, n1, n2, hash, rng, E, INK, W, canvas, paperCanvas, line, quad, ell, inkLine, group, mixc, alpha } from './ink.js';
import { POSE0, TALL, SHORT, solve, drawBody, drawArm, drawLegs } from './rig.js';
import * as PR from './props.js';
import { PAL, paintBack, paintFront, paintTop, skyLife } from './set.js';

const FPS = 30, WW = 1080, HH = 1920;
const P = (...os) => Object.assign({}, POSE0, ...os);
function mixPose(a, b, u) { const o = {}; for (const k in a) o[k] = a[k] + (b[k] - a[k]) * u; return o; }
// keys: [time, pose, ease]. The ease shapes the arrival at that key.
function track(keys) { return (t) => { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) { const a = keys[i - 1], b = keys[i]; return mixPose(a[1], b[1], (b[2] || E.io)((t - a[0]) / (b[0] - a[0]))); } return keys[keys.length - 1][1]; }; }
function num(keys) { return (t) => { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) { const a = keys[i - 1], b = keys[i]; return lerp(a[1], b[1], (b[2] || E.io)((t - a[0]) / (b[0] - a[0]))); } return keys[keys.length - 1][1]; }; }
const twos = (f) => Math.floor(f / 2) * 2 / FPS;
// blink: lids shut for about 4 frames around each listed time
function blink(p, t, times) { let k = 0; for (const b of times) { const d = Math.abs(t - b); if (d < 0.1) k = Math.max(k, d < 0.04 ? 1 : 0.6); } return k ? { ...p, lid: Math.max(p.lid, k) } : p; }
// breathing and tiny shifts, so nobody is ever frozen
function alive(p, t, ph, amt = 1) { const b = Math.sin(t * 1.9 + ph); return { ...p, st: p.st * (1 + 0.012 * b * amt), shrL: p.shrL + 2.4 * b * amt, shrR: p.shrR + 2.4 * b * amt, hy: p.hy - 1.6 * b * amt, hx: p.hx + 1.4 * Math.sin(t * 0.7 + ph * 2) * amt, tilt: p.tilt + 0.008 * Math.sin(t * 0.9 + ph) * amt }; }

export async function create(cv, W_, H_, q) {
  const ctx = cv.getContext('2d'); const SC = W_ / WW; const dbg = q.get('safe') === '1';
  const paper = paperCanvas(WW, HH, 3);
  const layerA = canvas(W_, H_), layerB = canvas(W_, H_), tmp = canvas(W_, H_);
  const gA = layerA.getContext('2d'), gB = layerB.getContext('2d'), gT = tmp.getContext('2d');
  const cache = {}; const cached = (key, fn) => (cache[key] || (cache[key] = fn()));

  // camera: stage point (x, y) sits at frame centre at depth 1; far layers move less
  function cam(g, c, d = 1) { const z = 1 + (c.z - 1) * d; g.setTransform(SC * z, 0, 0, SC * z, SC * (540 - (540 + (c.x - 540) * d) * z), SC * (960 - (960 + (c.y - 960) * d) * z)); }
  const toScreen = (c, x, y) => [540 + (x - c.x) * c.z, 960 + (y - c.y) * c.z];
  function rim(g, layer, dx, dy, col, a) { if (q.get('norim')) return; // light catching the edge of a whole drawing
    gT.setTransform(1, 0, 0, 1, 0, 0); gT.globalCompositeOperation = 'source-over'; gT.clearRect(0, 0, W_, H_); gT.drawImage(layer, 0, 0);
    gT.globalCompositeOperation = 'destination-out'; gT.drawImage(layer, dx * SC, dy * SC); gT.globalCompositeOperation = 'source-in'; gT.fillStyle = col; gT.fillRect(0, 0, W_, H_); gT.globalCompositeOperation = 'source-over';
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.globalCompositeOperation = 'screen'; g.drawImage(tmp, 0, 0); g.restore();
  }
  function blob(g, x, y, rx, ry, a = 0.3, col = '10,8,34') { const gr = g.createRadialGradient(0, 0, 0, 0, 0, 1); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(0.6, `rgba(${col},${a * 0.6})`); gr.addColorStop(1, `rgba(${col},0)`); g.save(); g.translate(x, y); g.scale(rx, ry); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, 1, 0, TAU); g.fill(); g.restore(); }
  function glow(g, x, y, r, rgbv, a, op = 'screen') { const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${rgbv},${a})`); gr.addColorStop(1, `rgba(${rgbv},0)`); g.save(); g.globalCompositeOperation = op; g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2); g.restore(); }
  function finish(f) { // paper tooth over everything, a soft vignette, the safe guides when asked
    ctx.setTransform(SC, 0, 0, SC, 0, 0);
    const vg = ctx.createRadialGradient(500, 880, 520, 540, 960, 1250); vg.addColorStop(0, 'rgba(8,6,30,0)'); vg.addColorStop(1, 'rgba(8,6,30,0.42)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, WW, HH);
    ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.5; const j = Math.floor(f / 2); ctx.drawImage(paper, (hash(j) * 8 - 4) | 0, (hash(j + 9) * 8 - 4) | 0, WW + 8, HH + 8); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
    if (dbg) { ctx.strokeStyle = 'rgba(0,255,120,0.8)'; ctx.lineWidth = 3; ctx.strokeRect(119, 288, 842 - 119, 1250 - 288); ctx.strokeStyle = 'rgba(255,60,200,0.8)'; ctx.strokeRect(0, 1330, 1080, 150); ctx.fillStyle = '#fff'; ctx.font = '28px monospace'; ctx.fillText('f' + f + '  ' + (f / FPS).toFixed(2) + 's', 20, 40); }
  }
  // draw one character through the two layers: body behind the table, arms in front of it
  function lagOf(fn, c, pl, t) { const a = solve(c, fn(t), pl), b = solve(c, fn(t - 2 / FPS), pl), d = solve(c, fn(t - 5 / FPS), pl); const x = (b.H[0] - a.H[0]) * 0.8 + (d.H[0] - b.H[0]) * 0.45, y = (b.H[1] - a.H[1]) * 0.8 + (d.H[1] - b.H[1]) * 0.45; const m = Math.hypot(x, y), k = m > 26 ? 26 / m : 1; return [x * k, y * k]; }
  function smearOf(fn, c, pl, t, sd) { const a = solve(c, fn(t), pl), b = solve(c, fn(t - 2 / FPS), pl); const A = sd === 'L' ? a.TL : a.TR, B = sd === 'L' ? b.TL : b.TR; return [B[0] - A[0], B[1] - A[1]]; }
  const lightFor = (c, dir) => { INK.light = dir; };

  // ================================================================ SHOT 1: wide, night
  const L1 = { table: { by: 1150, fy: 1500, inset: -30, over: 90, px: 470, ringX: 890 }, dado: 800, counterY: 962, win: { x: 96, y: 222, w: 290, h: 300 }, shelf: { x: 562, y: 520, w: 292 }, cal: { x: 432, y: 404, w: 92 }, fridge: { x: 912, y: 560 }, counter: [{ k: 'toaster', x: 76, s: 1.05 }, { k: 'jar', x: 168, s: 0.9 }, { k: 'utensils', x: 868, s: 0.8 }], glow: { x: 480, y: 560, r: 640 } };
  const plA1 = { x: 285, y: 1255, s: 1.12 }, plB1 = { x: 705, y: 1255, s: 1.12 };
  const A = { turn: 0.3, bags: 1 }, B = { turn: -0.28 };
  // Tall: wallet business, then three steps down
  const a_look = P(A, { slump: 0.45, lean: 4, nod: 0.75, tilt: 0.04, gx: 0.1, gy: 0.95, lid: 0.38, lidSl: 0.7, bLa: 0.42, bRa: 0.42, bLy: 3, bRy: 3, ms: -0.55, mw: 0.8, lx: 248, ly: 1108, rx: 352, ry: 1108, lcu: 0.55, rcu: 0.55, lhr: 0.5, rhr: -0.5 });
  const a_antic = P(a_look, { slump: 0.56, nod: 0.9, lx: 252, ly: 1128, rx: 348, ry: 1128, shrL: 6, shrR: 6 });
  const a_up = P(A, { slump: 0.2, lean: 10, nod: -0.1, tilt: -0.07, turn: 0.42, gx: 0.85, gy: -0.25, lid: 0.16, lidSl: 0.5, bLa: 0.34, bRa: 0.3, bLy: -6, bRy: -9, ms: -0.3, mw: 0.75, mo: 0.2, lx: 392, ly: 1122, lb: 1, lhr: -1.5, lsp: 0.5, lcu: 0.12, lth: 0.8, rx: 462, ry: 870, rb: 1, rcu: 0.72, rth: 0.1, rhr: -1.75, shrR: 12 });
  const a_shD = P(a_up, { ry: 916, rx: 458, gy: 0.2, st: 0.985, shrR: 4 }), a_shU = P(a_up, { ry: 852, rx: 465, gy: 0, shrR: 16 });
  const a_stare = P(a_up, { slump: 0.42, nod: 0.5, tilt: 0.02, turn: 0.36, gx: 0.6, gy: 0.9, lid: 0.4, lidSl: 0.9, bLa: 0.5, bRa: 0.5, bLy: 4, bRy: 4, ms: -0.7, mo: 0, ry: 920, rx: 456, shrR: 0, lx: 390, ly: 1128 });
  const a_fl1 = P(a_stare, { slump: 0.3, shrL: 16, shrR: 16, gx: 0.5, gy: 1, lid: 0.05, es: 1.12, bLy: -8, bRy: -8, hsq: -0.15, ry: 940 });
  const a_s1 = P(a_stare, { slump: 0.62, nod: 0.6, gx: 0.5, gy: 1, lid: 0.42, rx: 372, ry: 1196, rb: -1, rhr: 0.2, rcu: 0.3, rth: 0.35, lx: 226, ly: 1200, lhr: 0.3, lsp: 0.2, lcu: 0.3, lth: 0.35 });
  const a_fl2 = P(a_s1, { slump: 0.5, shrL: 14, shrR: 14, lid: 0.1, es: 1.08, hsq: -0.1 });
  const a_s2 = P(a_s1, { slump: 0.85, lean: -4, nod: 0.5, tilt: -0.08, gx: 0.45, gy: 0.9, lid: 0.5, ms: -0.85, mw: 0.9, bLa: 0.6, bRa: 0.6, lx: 200, ly: 1206, rx: 378, ry: 1204 });
  const a_fl3 = P(a_s2, { slump: 0.7, shrL: 18, shrR: 18, lid: 0.04, es: 1.15, hsq: -0.2, bLy: -10, bRy: -10 });
  const a_thunk = P(A, { slump: 1, py: 44, lean: 8, hy: 20, nod: 0.1, tilt: 0.05, hsq: 0.75, gx: 0.3, gy: 0.4, lid: 0.55, lidSl: 1, bLa: 0.62, bRa: 0.62, bLy: 5, bRy: 5, ms: -0.6, mw: 1.05, lx: 186, ly: 1236, lb: 1, lhr: 0.5, lcu: 0.2, lsp: 0.25, rx: 392, ry: 1238, rb: -1, rhr: -0.4, rcu: 0.2, rsp: 0.25, shrL: 14, shrR: 14 });
  const a_flat = P(a_thunk, { hsq: 0.35, hy: 13, shrL: 4, shrR: 4, lid: 0.62 });
  const trA1 = track([[0, a_look], [1.2, a_look], [1.5, a_antic, E.io], [1.83, a_up, E.ob], [2.38, a_up], [2.5, a_shD, E.o], [2.58, a_shU, E.o], [2.67, a_shD, E.o], [2.72, a_shU, E.o], [2.8, a_shD, E.o], [2.9, a_up, E.o], [3.2, a_stare, E.io],
    [3.42, a_stare], [3.5, a_fl1, E.o], [3.74, a_s1, E.io], [3.84, a_s1], [3.92, a_fl2, E.o], [4.2, a_s2, E.io], [4.44, a_s2], [4.5, a_fl3, E.o], [4.64, a_thunk, E.i], [4.84, a_flat, E.ob]]);
  // Short: face in his hands, a look through the drag, then he sinks behind the table edge
  const bh = { lew: 1, lex: 622, ley: 1182, rew: 1, rex: 792, rey: 1182 };
  const b_hide = P(B, bh, { slump: 0.9, py: 14, nod: 0.75, turn: -0.12, lid: 1, ms: -0.6, bLa: 0.5, bRa: 0.5, lx: 668, ly: 1040, rx: 744, ry: 1040, lhr: 0.12, rhr: -0.12, lsp: 0.3, rsp: 0.3, lcu: 0.1, rcu: 0.1, lth: 0.2, rth: 0.2 });
  const b_hide2 = P(b_hide, { tilt: 0.05, hx: 5 });
  const b_drag = P(B, bh, { slump: 0.8, py: 10, nod: 0.3, turn: -0.4, tilt: -0.04, lid: 0.3, lidSl: 0.9, gx: -0.95, gy: -0.1, ms: -0.5, mw: 0.85, bLa: 0.5, bRa: 0.5, bLy: -4, bRy: -4, lx: 650, ly: 1094, rx: 756, ry: 1098, lhr: 0.3, rhr: -0.3, lsp: 0.4, rsp: 0.4, lcu: 0.25, rcu: 0.25, lth: 0.5, rth: 0.5 });
  const b_sigh = P(b_drag, { lid: 0.55, gx: -0.7, gy: 0.5, bLy: 4, bRy: 4, ms: -0.8, slump: 0.92 });
  const grip = { lew: 0, rew: 0, lx: 600, ly: 1124, rx: 810, ry: 1124, lhw: 1, lha: 1.72, rhw: 1, rha: 1.42, lhr: 0, rhr: 0, lb: 1, rb: -1, lcu: 0.3, rcu: 0.3, lsp: 0.12, rsp: 0.12, lth: 0.05, rth: 0.05 };
  const b_fl1 = P(b_sigh, { shrL: 16, shrR: 16, lid: 0.04, es: 1.14, gx: -0.5, gy: 1, bLy: -9, bRy: -9, hsq: -0.15, slump: 0.7 });
  const b_k1 = P(B, grip, { slump: 0.9, py: 52, hy: -34, nod: 0.2, turn: -0.2, lid: 0.3, lidSl: 0.8, gx: -0.45, gy: 1, bLa: 0.55, bRa: 0.55, ms: -0.7 });
  const b_k2 = P(b_k1, { py: 58, hy: -14, lid: 0.36, bLy: 3, bRy: 3 });
  const b_k3 = P(b_k1, { py: 66, hy: 2, lid: 0.42, bLy: 6, bRy: 6, nod: 0.05, gy: 0.8, tilt: 0.04 });
  const b_fl = (p) => P(p, { hy: p.hy - 16, lid: 0.04, es: 1.14, bLy: -10, bRy: -10 });
  const trB1 = track([[0, b_hide], [0.9, b_hide2], [1.8, b_hide], [2.2, b_drag, E.io], [2.86, b_drag], [3.2, b_sigh, E.io], [3.42, b_sigh], [3.5, b_fl1, E.o], [3.74, b_k1, E.io], [3.84, b_k1], [3.9, b_fl(b_k1), E.o], [4.2, b_k2, E.io], [4.44, b_k2], [4.5, b_fl(b_k2), E.o], [4.78, b_k3, E.io]]);
  const ARMK = ['lew', 'lex', 'ley', 'rew', 'rex', 'rey', 'lx', 'ly', 'rx', 'ry', 'lhw', 'lha', 'rhw', 'rha', 'lhr', 'rhr', 'lb', 'rb', 'lcu', 'rcu', 'lsp', 'rsp', 'lth', 'rth'];
  // letters: [land time, x, y, rot, from]
  const LET = [[3.40, 440, 1252, -0.2, -1], [3.82, 566, 1260, 0.24, 1], [4.44, 504, 1240, -0.05, 1]];
  const camS1 = (t) => ({ z: lerp(1.11, 1.17, E.io2(clamp(t / 5))), x: lerp(532, 512, E.io2(clamp(t / 5))), y: lerp(1056, 1048, E.io2(clamp(t / 5))) });

  function roomDynamic(g, L, c, t, mood, o = {}) { // what lives in the back wall: city, TV, lamp
    cam(g, c, 0.8); if (L.win) skyLife(g, L.win, t, mood);
    if (L.tv) { PR.tv(g, L.tv.x, L.tv.y, L.tv.w, t, { banner: o.banner ?? 1 }); }
  }
  function lampAng(t, kicks = []) { let a = 0.022 * Math.sin(t * 1.5) + 0.008 * Math.sin(t * 2.9 + 1); for (const [k, amp] of kicks) if (t > k) a += amp * Math.exp(-(t - k) * 1.8) * Math.sin((t - k) * 7.5); return a; }

  function shot1(f, t) {
    const c = camS1(t), tq = twos(f); INK.seed = Math.floor(f / 3) + 11;
    const back = cached('b1', () => paintBack(L1, 'night')), front = cached('f1', () => paintFront(L1, 'night')), top = cached('t1', () => paintTop(L1, 'night'));
    const tvp = { x: 588, y: 334, w: 232 }; const la = lampAng(t, [[4.46, 0.05]]);
    cam(ctx, c, 0.8); ctx.drawImage(back, 0, 0, WW, HH);
    roomDynamic(ctx, { ...L1, tv: tvp }, c, t, 'night', { banner: E.o(clamp((t - 0.42) / 0.3)) });
    cam(ctx, c, 1); ctx.drawImage(front, 0, 0, WW, HH);
    // chairs, legs
    INK.light = [0.5, -0.86]; PR.chair(ctx, 285, 996, 236, 330); PR.chair(ctx, 705, 1052, 246, 280);
    const tap = Math.max(0, Math.sin(tq * 21)) * (t < 3.3 ? 9 : 0);
    drawLegs(ctx, TALL, [{ kx: 236, ky: 1520, fx: 214, fy: 1806, dir: -1 }, { kx: 336, ky: 1520, fx: 352, fy: 1812 - tap, dir: 1 }], 1.12);
    drawLegs(ctx, SHORT, [{ kx: 652, ky: 1520, fx: 640, fy: 1800, dir: -1 }, { kx: 758, ky: 1520, fx: 776, fy: 1804, dir: 1 }], 1.12);
    const ug = ctx.createLinearGradient(0, 1500, 0, 1920); ug.addColorStop(0, 'rgba(6,7,26,0.82)'); ug.addColorStop(1, 'rgba(6,7,26,0.42)'); ctx.fillStyle = ug; ctx.fillRect(-100, 1490, 1300, 500);
    // bodies
    let pa = alive(trA1(tq), tq, 0, t > 4.6 ? 0.6 : 1), pb = alive(trB1(tq), tq, 1.7, 1); pa = blink(pa, tq, [0.7, 2.25]); pb = blink(pb, tq, [2.6]);
    // Short's hands change grip in one drawing (a pose pop), never through a blended in-between
    if (tq > 3.5 && tq < 3.74) { const src = tq < 3.62 ? b_fl1 : b_k1; for (const k of ARMK) pb[k] = src[k]; }
    const ra = solve(TALL, pa, plA1), rb = solve(SHORT, pb, plB1);
    gA.setTransform(1, 0, 0, 1, 0, 0); gA.clearRect(0, 0, W_, H_); cam(gA, c, 1);
    const flat1 = tq >= 4.64; INK.light = [0.6, -0.8]; if (flat1) { drawArm(gA, ra, 'L', { noHand: true }); drawArm(gA, ra, 'R', { noHand: true }); }
    INK.light = [0.6, -0.8]; drawBody(gA, ra, { lag: lagOf((x) => trA1(x), TALL, plA1, tq), breath: Math.sin(tq * 1.9) });
    INK.light = [-0.6, -0.8]; drawBody(gA, rb, { lag: lagOf((x) => trB1(x), SHORT, plB1, tq), breath: Math.sin(tq * 1.9 + 1.7) });
    const sunk = tq >= 3.62;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerA, 0, 0); rim(ctx, layerA, -6, 3, 'rgb(120,210,255)', 0.5 * PR.tvFlicker(t));
    // table and what lies on it
    cam(ctx, c, 1); ctx.drawImage(top, 0, 0, WW, HH);
    INK.light = [0.3, -0.95];
    PR.letter(ctx, 150, 1392, 0.2, 1.1, 0.6, 7, { blank: true }); PR.letter(ctx, 120, 1372, -0.12, 1.1, 0.6, 8, { blank: true }); PR.letter(ctx, 930, 1420, -0.3, 1.0, 0.6, 9, { blank: true });
    blob(ctx, 512, 1192, 96, 14, 0.4); PR.plainBox(ctx, 504, 1190, 0.96);
    blob(ctx, 602, 1206, 56, 10, 0.35); PR.bowl(ctx, 600, 1192, 0.74);
    blob(ctx, 886, 1232, 40, 9, 0.35); PR.mug(ctx, 884, 1230, 0.86); PR.steam(ctx, 884, 1178, t, 0.9, 0.22);
    // letters fall on their words
    for (let i = 0; i < LET.length; i++) { const [tl, x, y, rot, from] = LET[i]; const u = (tq - (tl - 0.34)) / 0.34; if (u <= 0) continue;
      if (u < 1) { const e = E.i2(u); const fx = lerp(x + from * 260, x, E.o(u)) + Math.sin(u * 9) * 26 * (1 - u), fy = lerp(y - 720, y, e); blob(ctx, x, y + 6, 90 * u, 14 * u, 0.3 * u); PR.letter(ctx, fx, fy, rot + (1 - u) * from * 1.1, 1.05, lerp(1, 0.62, e) * (0.75 + 0.25 * Math.cos(u * 11)), i + 1); }
      else { const s = tq - tl; const sq = 1 + 0.12 * Math.exp(-s * 16) * Math.cos(s * 40); blob(ctx, x + 4, y + 8, 98, 15, 0.3); PR.letter(ctx, x, y, rot, 1.05 * sq, 0.62 / sq, i + 1); } }
    // arms, wallet
    gB.setTransform(1, 0, 0, 1, 0, 0); gB.clearRect(0, 0, W_, H_); cam(gB, c, 1);
    INK.light = [0.6, -0.8];
    const wUp = tq >= 1.68, onTable = tq >= 3.62;
    if (onTable) { blob(gB, 262, 1296, 84, 14, 0.3); gB.save(); gB.translate(260, 1286); gB.scale(1, 0.52); PR.wallet(gB, 0, 0, 0.12, 0, 1.1, 'book'); gB.restore(); }
    if (flat1) { gB.save(); gB.beginPath(); gB.rect(-600, L1.table.by - 2, 2400, 2400); gB.clip(); }
    drawArm(gB, ra, 'L', {});
    if (!onTable && !wUp) PR.wallet(gB, (ra.handL[0] + ra.handR[0]) / 2, (ra.handL[1] + ra.handR[1]) / 2 - 22, (ra.handR[1] - ra.handL[1]) * 0.01, 0, 1.12, 'book');
    drawArm(gB, ra, 'R', { smear: smearOf((x) => trA1(x), TALL, plA1, tq, 'R') });
    if (flat1) gB.restore();
    if (!onTable && wUp) { const hx = ra.handR[0] + Math.cos(ra.aR) * 62, hy = ra.handR[1] + Math.sin(ra.aR) * 62; const v = solve(TALL, trA1(tq - 2 / FPS), plA1).handR[1] - ra.handR[1]; PR.wallet(gB, hx, hy, clamp(v * 0.012, -0.3, 0.3), 0.52 + clamp(v * 0.012, -0.24, 0.34), 1.3, 'tent'); }
    INK.light = [-0.6, -0.8];
    if (sunk) { drawArm(gB, rb, 'L', { onlyHand: true }); drawArm(gB, rb, 'R', { onlyHand: true }); } else { drawArm(gB, rb, 'L'); drawArm(gB, rb, 'R'); }
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerB, 0, 0); rim(ctx, layerB, -5, 3, 'rgb(120,210,255)', 0.4 * PR.tvFlicker(t));
    // all the wallet holds: one moth. It flutters out on the last shake and goes to live at the lamp.
    if (t > 2.56) { cam(ctx, c, 1); const u = clamp((t - 2.56) / 1.3), e = E.io(u); const orb = t * 2.3;
      const mx = lerp(446, 486 + Math.cos(orb) * 74, e) + Math.sin(t * 13) * 20 * (1 - e * 0.6), my = lerp(968, 300 + Math.sin(orb * 1.3) * 34, e) + Math.cos(t * 17) * 12;
      const fl = Math.sin(t * 46), wsp = 9 + 26 * Math.abs(fl); INK.light = [0, -1];
      const wing = (d) => W([[mx, my - 5], [mx + d * wsp, my - 30], [mx + d * (wsp + 12), my - 6], [mx + d * wsp * 0.8, my + 16], [mx, my + 7]]);
      group(ctx, [{ pts: wing(-1), fill: '#f4ead0' }, { pts: wing(1), fill: '#f4ead0' }, { pts: W(ell(mx, my, 5.5, 13)), fill: '#7c6a52' }], { w: 3.2 }); }
    // impact ticks when a letter lands
    cam(ctx, c, 1); for (const [tl, x, y] of LET) { const s = t - tl; if (s >= 0 && s < 0.14) { for (let i = 0; i < 6; i++) { const a = Math.PI + i / 5 * Math.PI, r0 = 96 + s * 260, r1 = r0 + 20; inkLine(ctx, line(x + Math.cos(a) * r0, y + Math.sin(a) * r0 * 0.5, x + Math.cos(a) * r1, y + Math.sin(a) * r1 * 0.5), { w: 4, color: '#fff4d8' }); } } }
    // lamp in front, then the light
    cam(ctx, c, 1.15); INK.light = [0, -1]; PR.lamp(ctx, 486, -40, 250, la, 1.05, 1);
    lightNight(c, t, { lamp: [486 + Math.sin(-la) * 250, 250], pool: [480, 1250], tv: [704, 420] });
    finish(f);
  }
  function lightNight(c, t, o) {
    ctx.setTransform(SC, 0, 0, SC, 0, 0);
    const [lx, ly] = toScreen({ ...c, z: 1 + (c.z - 1) * 1.15 }, o.lamp[0], o.lamp[1]); const [px, py] = toScreen(c, o.pool[0], o.pool[1]); const [tx, ty] = toScreen(c, o.tv[0], o.tv[1]);
    // night: everything away from the lamp goes blue and deep
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; const mg = ctx.createRadialGradient(px, py - 220 * c.z, 200 * c.z, px, py - 100, 1150 * c.z); mg.addColorStop(0, '#ffffff'); mg.addColorStop(0.42, '#d9d2e4'); mg.addColorStop(1, '#4a5aa4'); ctx.fillStyle = mg; ctx.fillRect(0, 0, WW, HH); ctx.restore();
    // the cone of the lamp, and its pool on the table
    if (!o.noCone) { ctx.save(); ctx.globalCompositeOperation = 'screen'; const cg = ctx.createLinearGradient(0, ly, 0, py + 200); cg.addColorStop(0, 'rgba(255,206,120,0.26)'); cg.addColorStop(1, 'rgba(255,206,120,0.0)'); ctx.fillStyle = cg; ctx.beginPath(); ctx.moveTo(lx - 80 * c.z, ly + 40); ctx.lineTo(lx + 80 * c.z, ly + 40); ctx.lineTo(px + 620 * c.z, py + 260); ctx.lineTo(px - 620 * c.z, py + 260); ctx.fill(); ctx.restore(); }
    glow(ctx, lx, ly + 46, 210 * c.z, '255,200,120', 0.34); glow(ctx, lx, ly + 44, 60 * c.z, '255,244,210', 0.85);
    glow(ctx, px, py, 560 * c.z, '255,190,110', 0.16 + 0.2 * (o.warm || 0)); if (o.warm) glow(ctx, px, py - 420 * c.z, 760 * c.z, '255,200,120', 0.2 * o.warm);
    // the TV breathes cold light into the room
    const fl = PR.tvFlicker(t); glow(ctx, tx, ty, 520 * c.z, '110,190,255', 0.26 * fl); glow(ctx, tx, ty, 170 * c.z, '190,230,255', 0.3 * fl);
  }


  // ================================================================ SHOT 2: close on Tall. The turn happens in his eyes.
  const L2 = { table: { by: 1118, fy: 1770, inset: -60, over: 160, px: 380, ringX: 900 }, dado: 640, counterY: 900, tile: 104, win: { x: -70, y: 130, w: 300, h: 360, f: 24 }, shelf: { x: 560, y: 548, w: 400 }, counter: [{ k: 'jar', x: 90, s: 1.5 }], glow: { x: 330, y: 620, r: 760 } };
  const plA2 = { x: 400, y: 1301, s: 2.0 };
  const c_flat = P(A, { slump: 1, py: 44, lean: 8, hy: 13, tilt: 0.05, hsq: 0.35, nod: 0.1, gx: 0.05, gy: 0.9, lid: 0.62, lidSl: 1, bLa: 0.62, bRa: 0.62, bLy: 5, bRy: 5, ms: -0.6, mw: 1.05, lx: 122, ly: 1208, lb: 1, lhr: 0.5, lcu: 0.2, lsp: 0.25, rx: 598, ry: 1212, rb: -1, rhr: -0.4, rcu: 0.2, rsp: 0.25, shrL: 4, shrR: 4 });
  const c_sighIn = P(c_flat, { hsq: 0.2, shrL: 14, shrR: 14, hy: 6, lid: 0.7, mo: 0, ms: -0.4 });
  const c_sighOut = P(c_flat, { hsq: 0.48, mw: 0.5, mo: 0.3, ms: -0.1, lid: 0.72, hy: 16 });
  const c_eyeTV = P(c_flat, { gx: 0.9, gy: -0.8, lid: 0.5, lidSl: 0.7 });
  const c_headTV = P(c_flat, { gx: 0.92, gy: -0.82, lid: 0.3, lidSl: 0.4, turn: 0.52, tilt: -0.1, nod: -0.25, hsq: 0.26, bLa: 0.3, bRa: 0.2, bLy: -2, bRy: -9, ms: -0.3, hy: 8 });
  const c_box = P(c_headTV, { gx: 1, gy: 0.5, lid: 0.22, nod: 0.05, tilt: -0.04, bRy: -4, bLy: -2 });
  const c_tv2 = P(c_headTV, { lid: 0.12, bLy: -10, bRy: -14, bLa: 0.1, bRa: 0.1, ms: -0.1, tilt: -0.12, es: 1.05 });
  const c_box2 = P(c_box, { lid: 0.04, es: 1.14, pup: 0.78, bLy: -14, bRy: -16, bLa: 0, bRa: 0, ms: 0, mo: 0.25, mw: 0.6, hsq: 0.2 });
  const c_antic = P(c_box2, { hsq: 0.62, hy: 22, lid: 0.85, es: 1, pup: 1, shrL: 18, shrR: 18, mo: 0, mw: 0.9, ms: 0.2, bLy: 4, bRy: 4, tilt: 0.02 });
  const c_pop = P(A, { slump: -0.05, st: 1.13, hsq: -0.55, turn: 0.38, tilt: -0.05, nod: -0.2, gx: 0.6, gy: 0.2, lid: 0, lidSl: 0, es: 1.34, pup: 0.6, bLy: -26, bRy: -28, mo: 1.05, mw: 0.9, ms: 0.55, teeth: 1, tongue: 1, bags: 0.4, lx: 150, ly: 1126, lb: 1, lhr: 0.3, lsp: 0.9, lcu: 0, lth: 0.9, rx: 642, ry: 470, rb: 1, rhr: -0.1, rpt: 1, rcu: 0.9, rth: 0.5, shrR: 20, shrL: 6 });
  const c_set = P(c_pop, { st: 1.0, hsq: 0, es: 1.22, pup: 0.75, bLy: -20, bRy: -22, mo: 0.8, ms: 0.9, ry: 520, shrR: 12, shrL: 0, bags: 0.3 });
  const trA2 = track([[5.0, c_flat], [5.12, c_sighIn, E.io], [5.36, c_sighOut, E.io], [5.6, c_flat, E.io], [5.66, c_flat], [5.92, c_eyeTV, E.io], [6.36, c_eyeTV], [6.72, c_headTV, E.io], [6.98, c_headTV], [7.07, c_box, E.o], [7.2, c_box], [7.27, c_tv2, E.o], [7.35, c_tv2], [7.42, c_box2, E.o], [7.47, c_box2], [7.56, c_antic, E.o], [7.66, c_pop, E.o], [7.76, c_set, E.io]]);
  const camS2 = (t) => { const u = E.io2(clamp((t - 5) / 2.7)); const up = E.io(clamp((t - 7.54) / 0.16)); return { z: lerp(1.0, 1.06, u), x: lerp(540, 520, u), y: lerp(1030, 1010, u) - up * 70 }; };
  function shot2(f, t) {
    const c = camS2(t), tq = twos(f); INK.seed = Math.floor(f / 3) + 211;
    const back = cached('b2', () => paintBack(L2, 'night')), top = cached('t2', () => paintTop(L2, 'night'));
    const idea = smooth(7.56, 7.68, t);
    cam(ctx, c, 0.8); ctx.drawImage(back, 0, 0, WW, HH);
    roomDynamic(ctx, { ...L2, tv: { x: 592, y: 300, w: 310 } }, c, t, 'night', { banner: 1 });
    cam(ctx, c, 1); INK.light = [0.5, -0.86]; PR.chair(ctx, 400, 700, 440, 640);
    let pa = alive(trA2(tq), tq, 0.4, t < 7.5 ? 0.7 : 0.3); pa = blink(pa, tq, [6.2]);
    const ra = solve(TALL, pa, plA2);
    gA.setTransform(1, 0, 0, 1, 0, 0); gA.clearRect(0, 0, W_, H_); cam(gA, c, 1);
    // while he lies flat his upper arms pass behind his head: drawn behind the body here, and again over the table below its back edge
    const flat2 = tq < 7.56; INK.light = [0.55, -0.83]; if (flat2) { drawArm(gA, ra, 'L', { noHand: true }); drawArm(gA, ra, 'R', { noHand: true }); }
    INK.light = [0.55, -0.83]; drawBody(gA, ra, { lag: lagOf((x) => trA2(Math.max(5, x)), TALL, plA2, tq), breath: Math.sin(tq * 1.9) });
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerA, 0, 0); rim(ctx, layerA, -9, 3, 'rgb(130,215,255)', 0.62 * PR.tvFlicker(t));
    cam(ctx, c, 1); ctx.drawImage(top, 0, 0, WW, HH);
    INK.light = [0.3, -0.95];
    blob(ctx, 338, 1262, 190, 26, 0.3); PR.letter(ctx, 330, 1250, -0.1, 1.9, 0.6, 3); PR.pencil(ctx, 180, 1420, -0.12, 2.0); PR.letter(ctx, 900, 1560, 0.3, 2.0, 0.6, 7, { blank: true });
    gB.setTransform(1, 0, 0, 1, 0, 0); gB.clearRect(0, 0, W_, H_); cam(gB, c, 1);
    INK.light = [0.55, -0.83]; if (flat2) { gB.save(); gB.beginPath(); gB.rect(-600, L2.table.by - 2, 2400, 2400); gB.clip(); }
    drawArm(gB, ra, 'L', { smear: smearOf((x) => trA2(Math.max(5, x)), TALL, plA2, tq, 'L') }); drawArm(gB, ra, 'R', { smear: smearOf((x) => trA2(Math.max(5, x)), TALL, plA2, tq, 'R') }); if (flat2) gB.restore();
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerB, 0, 0); rim(ctx, layerB, -8, 3, 'rgb(130,215,255)', 0.5 * PR.tvFlicker(t));
    // the cereal box, close to the lens
    cam(ctx, c, 1.12); INK.light = [-0.5, -0.86]; blob(ctx, 748, 1262, 190, 26, 0.4); PR.plainBox(ctx, 738, 1256, 1.85);
    // the idea: ticks of light off his head, on ones
    if (t > 7.6) { cam(ctx, c, 1); const u = (t - 7.6) / 0.2; const hx = ra.head[0], hy = ra.head[1] - 120; for (let i = 0; i < 9; i++) { const a = -Math.PI * 0.95 + i / 8 * Math.PI * 0.9, r0 = 300 + u * 70, r1 = r0 + 70 * (1 - u * 0.5); inkLine(ctx, line(hx + Math.cos(a) * r0, hy + Math.sin(a) * r0, hx + Math.cos(a) * r1, hy + Math.sin(a) * r1, 10), { w: 12 * (1 - u * 0.5), color: '#ffe9a8', t0: 0.3, t1: 0.1 }); } }
    lightNight(c, t, { lamp: [300, -260], pool: [380, 1300], tv: [700, 420], noCone: true, warm: idea });
    finish(f);
  }

  // ================================================================ SHOT 3: the idea becomes work
  const L3 = { table: { by: 1085, fy: 1650, inset: -40, over: 120, px: 480, ringX: 900 }, dado: 600, counterY: 880, tile: 78, win: { x: 30, y: 96, w: 300, h: 330, f: 20 }, shelf: { x: 640, y: 384, w: 330 }, counter: [{ k: 'toaster', x: 60, s: 1.3 }, { k: 'utensils', x: 960, s: 1.1 }], glow: { x: 490, y: 420, r: 700 } };
  const plA3 = { x: 262, y: 1300, s: 1.5 }, plB3 = { x: 744, y: 1300, s: 1.5 };
  const PAPER = { x: 440, y: 1162 };
  const d_draw = P(A, { slump: 0.42, lean: 26, nod: 0.72, tilt: 0.1, turn: 0.42, gx: 0.5, gy: 0.95, lid: 0.2, es: 1.05, bLy: -4, bRy: -4, bLa: -0.22, bRa: -0.22, ms: 0.5, tout: 1, bags: 0.3, lx: 336, ly: 1196, lb: 1, lhw: 1, lha: 0.2, lcu: 0.2, lsp: 0.3, lth: 0.6, rx: 452, ry: 1140, rb: -0.3, rhw: 1, rha: 1.2, rcu: 0.85, rth: 0.2, shrR: 8 });
  const d_show = P(A, { slump: 0.05, lean: 4, st: 1.03, nod: -0.15, tilt: -0.06, turn: 0.5, gx: 0.95, gy: 0.3, lid: 0.05, es: 1.1, bLy: -16, bRy: -18, ms: 1, mo: 0.75, teeth: 1, tongue: 0.8, blush: 0.6, bags: 0.2, lx: 268, ly: 1120, lb: 0.6, lhw: 1, lha: 0, lcu: 0.5, lth: 0.75, lsp: 0.1, rx: 530, ry: 1114, rb: -0.6, rhw: 1, rha: 3.14, rcu: 0.5, rth: 0.75, rsp: 0.1, shrL: 8, shrR: 8 });
  const d_show0 = P(d_show, { st: 1.08, hsq: -0.25, shrL: 16, shrR: 16 });
  const trA3 = (t) => { // scribble: the pencil hand loops over the paper, fast, on ones inside the stroke
    if (t < 8.6) { const u = t - 7.76; const k = smooth(7.74, 7.8, t); const p = { ...d_draw }; p.rx = 448 + Math.sin(u * 23) * 44 * k + Math.sin(u * 7.3) * 14; p.ry = 1122 + Math.cos(u * 17) * 18 * k + Math.sin(u * 5.1) * 7; p.shrR = 8 + Math.sin(u * 23) * 5; p.hx = Math.sin(u * 11.5) * 3; p.tilt = 0.1 + Math.sin(u * 11.5) * 0.015; p.gx = 0.5 + Math.sin(u * 23) * 0.2; return p; }
    return track([[8.6, d_draw], [8.66, P(d_draw, { slump: 0.5, shrL: 10, shrR: 14, rx: 520, ry: 1150, tout: 0, ms: 0.7 }), E.o], [8.8, d_show0, E.o], [8.92, d_show, E.io]])(t);
  };
  const e_doubt = P(B, { slump: 0.25, lean: -34, tilt: -0.14, turn: -0.5, nod: 0.35, gx: -0.85, gy: 0.75, lid: 0.34, lidSl: 0.2, bLy: -13, bLa: 0.1, bRy: 5, bRa: -0.3, ms: -0.35, mw: 0.7, mx: -8, mt: 0.2, lew: 1, lex: 574, ley: 1182, lx: 700, ly: 1190, lhw: 1, lha: 0.1, lcu: 0.25, rew: 1, rex: 884, rey: 1176, rx: 772, ry: 1206, rhw: 1, rha: 3.0, rcu: 0.25, shrR: 6 });
  const e_doubt2 = P(e_doubt, { gx: -0.98, gy: -0.15, tilt: -0.2, bLy: -17, lean: -36, hx: 4 });
  const e_see = P(e_doubt, { gx: -0.8, gy: 0.5, lid: 0.12, bLy: -8, bRy: -4, bRa: 0, ms: 0, mt: 0, mx: 0, mo: 0.2, mw: 0.55, tilt: -0.05, lean: -12, gx: -0.95, gy: 0.6 });
  const e_antic = P(e_see, { slump: 0.45, lid: 0.8, shrL: 12, shrR: 12, hsq: 0.3, mo: 0 });
  const e_got = P(B, { slump: 0, st: 1.06, lean: -18, tilt: 0.06, turn: -0.45, nod: -0.1, gx: -0.9, gy: 0.6, lid: 0, es: 1.3, pup: 0.7, bLy: -24, bRy: -24, ms: 0.9, mo: 1, teeth: 1, tongue: 1, blush: 0.5, hsq: -0.3, lew: 0, lx: 596, ly: 1120, lb: 0.3, lhw: 1, lha: 2.9, lpt: 1, lcu: 0.9, lth: 0.6, rew: 1, rex: 884, rey: 1176, rx: 772, ry: 1206, rhw: 1, rha: 3.0, rcu: 0.25, shrL: 14, shrR: 14 });
  const e_got2 = P(e_got, { st: 1, hsq: 0, es: 1.18, pup: 0.85, lx: 590, ly: 1126, shrL: 6, shrR: 6 });
  const trB3 = track([[7.73, e_doubt], [8.1, e_doubt], [8.3, e_doubt2, E.io], [8.62, e_doubt2], [8.86, e_see, E.io], [8.98, e_antic, E.o], [9.1, e_got, E.o], [9.24, e_got2, E.io]]);
  const camS3 = (t) => { const u = E.io2(clamp((t - 7.73) / 1.77)); return { z: lerp(1.04, 1.1, u), x: lerp(528, 508, u), y: lerp(1006, 1022, u) }; };
  function shot3(f, t) {
    const c = camS3(t), tq = twos(f); INK.seed = Math.floor(f / 3) + 311;
    const back = cached('b3', () => paintBack(L3, 'night')), top = cached('t3', () => paintTop(L3, 'night'));
    const la = lampAng(t, [[7.6, 0.07]]);
    cam(ctx, c, 0.8); ctx.drawImage(back, 0, 0, WW, HH);
    roomDynamic(ctx, { ...L3, tv: { x: 670, y: 176, w: 256 } }, c, t, 'night', { banner: 1 });
    cam(ctx, c, 1); INK.light = [0.5, -0.86]; PR.chair(ctx, 262, 930, 320, 460); PR.chair(ctx, 744, 1000, 330, 400);
    const fa = (x) => trA3(Math.max(7.74, x)), fb = (x) => trB3(Math.max(7.73, x));
    const hand = f < 262; // while he scribbles, his drawing arm runs on ones
    let pa = alive(fa(hand ? t : tq), tq, 0.4, 0.5), pb = alive(fb(tq), tq, 2.1, 0.8); pb = blink(pb, tq, [8.74]);
    if (tq > 8.98 && tq < 9.1) { for (const k of ARMK.concat(['lpt'])) pb[k] = (tq < 9.03 ? e_antic : e_got)[k]; } // his arm unfolds in one drawing, not through a blend
    const ra = solve(TALL, pa, plA3), rb = solve(SHORT, pb, plB3);
    gA.setTransform(1, 0, 0, 1, 0, 0); gA.clearRect(0, 0, W_, H_); cam(gA, c, 1);
    INK.light = [0.5, -0.86]; drawBody(gA, ra, { lag: lagOf(fa, TALL, plA3, tq), breath: Math.sin(tq * 2.2) });
    INK.light = [-0.5, -0.86]; drawBody(gA, rb, { lag: lagOf(fb, SHORT, plB3, tq), breath: Math.sin(tq * 1.9 + 1.7) });
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerA, 0, 0); rim(ctx, layerA, -6, 3, 'rgb(120,210,255)', 0.42 * PR.tvFlicker(t));
    cam(ctx, c, 1); ctx.drawImage(top, 0, 0, WW, HH);
    INK.light = [0.3, -0.95];
    PR.letter(ctx, 150, 1262, 0.5, 1.3, 0.6, 2); PR.letter(ctx, 880, 1316, -0.34, 1.3, 0.6, 5); PR.letter(ctx, 150, 1450, -0.2, 1.4, 0.6, 7, { blank: true });
    blob(ctx, 962, 1200, 60, 12, 0.35); PR.mug(ctx, 960, 1198, 1.15); PR.steam(ctx, 960, 1130, t, 1.1, 0.22);
    // the paper: flat while he draws, then turned to face us
    const lift = E.ob(clamp((tq - 8.66) / 0.24)); const prog = clamp((t - 7.79) / 0.8);
    const px = lerp(PAPER.x, 398, lift), py = lerp(PAPER.y, 1106, lift), psy = lerp(0.5, 1, lift), prot = lerp(-0.06, -0.03, lift);
    gB.setTransform(1, 0, 0, 1, 0, 0); gB.clearRect(0, 0, W_, H_); cam(gB, c, 1);
    blob(gB, px + 6, lerp(py + 8, 1236, lift), 128, lerp(70, 14, lift), 0.3);
    const held = tq >= 8.66; // once he grabs the sheet his arms are behind it, only the hands wrap its edges
    if (held) { INK.light = [0.5, -0.86]; drawArm(gB, ra, 'L', { noHand: true }); drawArm(gB, ra, 'R', { noHand: true }); }
    INK.light = [0.3, -0.95]; PR.sketchPaper(gB, px, py, prot, 0.98, psy, prog, { lw: 8 });
    INK.light = [0.5, -0.86];
    if (held) { drawArm(gB, ra, 'L', { onlyHand: true }); drawArm(gB, ra, 'R', { onlyHand: true }); }
    else { drawArm(gB, ra, 'L'); const hx = ra.handR[0] + Math.cos(ra.aR) * 62, hy = ra.handR[1] + Math.sin(ra.aR) * 62; PR.pencil(gB, hx - 26, hy + 42, -1.0, 1.3); drawArm(gB, ra, 'R', { smear: smearOf(fa, TALL, plA3, t, 'R').map((v) => v * 0.8) }); }
    INK.light = [-0.5, -0.86]; drawArm(gB, rb, 'L', { smear: smearOf(fb, SHORT, plB3, tq, 'L') }); drawArm(gB, rb, 'R');
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerB, 0, 0); rim(ctx, layerB, -5, 3, 'rgb(120,210,255)', 0.36 * PR.tvFlicker(t));
    // graphite flying while he draws, on ones
    if (t > 7.8 && t < 8.6) { cam(ctx, c, 1); for (let i = 0; i < 5; i++) { const k = Math.floor(t * 30) * 7 + i; const a = -0.3 - hash(k) * 2.4, r0 = 40 + hash(k + 1) * 30, r1 = r0 + 26; const hx = ra.handR[0] - 20, hy = ra.handR[1] + 30; inkLine(ctx, line(hx + Math.cos(a) * r0, hy + Math.sin(a) * r0 * 0.6, hx + Math.cos(a) * r1, hy + Math.sin(a) * r1 * 0.6, 8), { w: 3.4, color: '#fff1cf' }); } }
    cam(ctx, c, 1.15); INK.light = [0, -1]; PR.lamp(ctx, 490, -60, 210, la, 1.35, 1);
    lightNight(c, t, { lamp: [490 + Math.sin(-la) * 210, 150], pool: [486, 1170], tv: [760, 270], warm: 0.6 });
    finish(f);
  }

  // ================================================================ SHOT 4: morning. The drawing is now the thing.
  const L4 = { table: { by: 1180, fy: 1566, inset: -40, over: 110, px: 470, ringX: 150 }, dado: 872, counterY: 1016, win: { x: 150, y: 230, w: 470, h: 560, f: 22, sun: 0.7 }, shelf: { x: 800, y: 806, w: 330 }, counter: [{ k: 'plates', x: 64, s: 1.1 }, { k: 'kettle', x: 720, s: 0.8 }], glow: { x: 420, y: 560, r: 860 } };
  const plA4 = { x: 322, y: 1165, s: 1.0 }, plB4 = { x: 714, y: 1215, s: 1.0 };
  const AH = { turn: 0.34, bags: 0 }, BH = { turn: -0.3 };
  const h_0 = P(AH, { slump: 0.22, py: 12, lean: 14, nod: 0.3, tilt: 0.06, gx: 0.6, gy: 0.9, lid: 0.05, es: 1.1, bLy: -12, bRy: -12, ms: 1, mo: 0.6, teeth: 1, tongue: 0.6, lx: 340, ly: 1110, lb: 1, lhr: -0.6, lcu: 0.5, rx: 452, ry: 1150, rb: -1, rhr: 0.4, rcu: 0.6, rth: 0.2 });
  const h_up = P(AH, { st: 1.08, lean: 10, nod: -0.5, tilt: -0.1, turn: 0.4, gx: 0.6, gy: -1, lid: 0, es: 1.2, pup: 0.85, bLy: -22, bRy: -24, ms: 1, mo: 1.1, teeth: 1, tongue: 1, blush: 0.8, hsq: -0.2, lx: 168, ly: 792, lb: -1, lhr: 0.25, lcu: 1, lth: 0.15, lsp: 0, rx: 452, ry: 676, rb: 1, rhr: 0.25, rcu: 0.55, rth: 0.6, shrR: 26, shrL: -4 });
  const h_hold = P(h_up, { st: 1, hsq: 0, es: 1.12, pup: 1, mo: 0.9, rx: 450, ry: 708, shrR: 20, lx: 174, ly: 820, shrL: 10, bLy: -18, bRy: -20 });
  const h_cam = P(h_hold, { nod: -0.1, tilt: -0.04, turn: 0.2, gx: 0.2, gy: 0.1, mo: 0.7, lidLow: 0.3 });
  const h_toB = P(h_hold, { nod: 0, tilt: 0.05, turn: 0.55, gx: 0.95, gy: 0.5, mo: 0.75, lidLow: 0.35, lean: 16 });
  const h_proud = P(h_hold, { nod: -0.4, tilt: -0.08, gx: 0.5, gy: -0.9, mo: 0.35, ms: 1, lidLow: 0.45, lid: 0.16, st: 1.02, ry: 700 });
  const h_bliss = P(h_proud, { lid: 1, lidLow: 1, mo: 0.5, nod: -0.3, lx: 166, ly: 786, shrL: 16, st: 1.03 });
  const h_out = P(h_cam, { ry: 704, lx: 176, ly: 826, mo: 0.6 });
  const trA4 = track([[9.5, h_0], [9.72, h_up, E.o4], [9.94, h_hold, E.io], [10.3, h_hold], [10.62, h_cam, E.io], [10.95, h_cam], [11.25, h_toB, E.io], [11.9, h_toB], [12.25, h_proud, E.io], [12.6, h_proud], [12.76, h_bliss, E.o], [13.2, h_bliss], [13.42, h_out, E.io]]);
  const g_0 = P(BH, { slump: 0.1, lean: -8, nod: -0.2, tilt: 0.08, turn: 0.2, gx: 0.95, gy: -0.9, lid: 0.02, es: 1.14, bLy: -18, bRy: -20, ms: 1, mo: 0.8, teeth: 1, tongue: 1, lx: 494, ly: 974, lb: -0.5, lhw: 1, lha: 3.0, lcu: 0.2, lsp: 0.2, lth: 0.5, rx: 800, ry: 1160, rb: -1, rhw: 1, rha: 2.2, rsp: 0.1, rcu: 0.8, rth: 0.3, shrR: 8 });
  const g_tag = P(g_0, { turn: 0.05, gx: 0.1, gy: -1, tilt: 0.02, nod: -0.3 });
  const g_tag2 = P(g_0, { turn: 0.12, gx: 0.45, gy: -0.95, tilt: 0.05, nod: -0.28, mo: 0.6 });
  const g_box = P(BH, { slump: 0.12, lean: -14, nod: 0.25, tilt: -0.06, turn: -0.4, gx: -0.75, gy: 0.8, lid: 0.1, lidLow: 0.35, bLy: -10, bRy: -10, ms: 1, mo: 0.55, teeth: 1, tongue: 0.6, blush: 0.7, lx: 494, ly: 974, lb: -0.5, lhw: 1, lha: 3.0, lcu: 0.2, lsp: 0.2, lth: 0.5, rx: 800, ry: 1160, rb: -1, rhw: 1, rha: 2.2, rsp: 0.1, rcu: 0.8, rth: 0.3 });
  const g_patU = P(g_box, { ly: 936, lha: 2.75, shrL: 8 }), g_patD = P(g_box, { ly: 976, st: 0.99 });
  const g_toA = P(g_box, { nod: -0.15, tilt: -0.1, turn: -0.5, gx: -0.95, gy: -0.6, mo: 0.75, lean: -18 });
  const g_pumpA = P(g_toA, { slump: 0.25, rx: 806, ry: 1178, rhw: 0, rcu: 1, rth: 0.1, rsp: 0, lid: 0.7, shrR: -4 });
  const g_pump = P(g_toA, { st: 1.05, rew: 1, rex: 852, rey: 1146, rx: 752, ry: 1040, rb: -1, rhw: 0, rhr: -0.2, rcu: 1, rth: 0.1, rsp: 0, lid: 1, lidLow: 1, mo: 1, shrR: 18, hsq: -0.15, tilt: 0.06 });
  const g_rest = P(g_toA, { rew: 1, rex: 852, rey: 1156, rx: 756, ry: 1062, rb: -1, rhw: 0, rhr: -0.3, rcu: 1, rth: 0.1, rsp: 0, turn: -0.3, gx: -0.5, gy: -0.9, nod: -0.3, tilt: 0.04, mo: 0.6, lidLow: 0.4 });
  const trB4 = track([[9.5, g_0], [9.78, g_0], [9.95, g_tag, E.io], [10.14, g_tag2, E.io], [10.3, g_box, E.io], [10.37, g_patU, E.o], [10.45, g_patD, E.i], [10.53, g_patU, E.o], [10.61, g_patD, E.i], [10.75, g_box, E.o], [11.1, g_box], [11.4, g_toA, E.io], [11.75, g_toA], [11.86, g_pumpA, E.io], [11.98, g_pump, E.o], [12.3, g_pump], [12.6, g_rest, E.io]]);
  const boxPos = (t) => { const u = E.o4(clamp((t - 9.5) / 0.22)); const o = E.io(clamp((t - 9.72) / 0.22)); return { x: lerp(432, 478, u), y: lerp(1196, 668, u) + o * 30, s: lerp(0.66, 1, u), sy: 1 + 0.12 * Math.sin(Math.PI * clamp((t - 9.5) / 0.24)), rot: lerp(0.03, -0.09, u) }; };
  const tagA = (t) => { const s = t - 9.5; return s < 0 ? 1.15 : 1.15 * Math.exp(-s * 2.3) * Math.cos(s * 6) + 0.03 * Math.sin(s * 2.3) * smooth(1.2, 2.6, s); };
  const LOOPS = (() => { const r = rng(77); const o = []; for (let i = 0; i < 9; i++) o.push({ vx: (r() - 0.5) * 900, vy: -700 - r() * 500, gy: 1236 + r() * 190, rot: r() * 6, w: (r() - 0.5) * 14, r: 15 + r() * 6, col: r() > 0.5 ? '#eba63c' : '#f2bd58' }); return o; })();
  const camS4 = (t) => { const u = E.io2(clamp((t - 9.5) / 4.4)); const k = 1 - E.o(clamp((t - 9.5) / 0.3)); return { z: lerp(1.06, 1.11, u), x: lerp(540, 530, u), y: lerp(912, 895, u) + k * 70 }; };
  function shot4(f, t) {
    const c = camS4(t), tq = twos(f); INK.seed = Math.floor(f / 3) + 411;
    const back = cached('b4', () => paintBack(L4, 'dawn')), front = cached('f4', () => paintFront(L4, 'dawn')), top = cached('t4', () => paintTop(L4, 'dawn'));
    const la = lampAng(t, [[9.6, 0.05]]); const sun = clamp((t - 9.5) / 4.4);
    cam(ctx, c, 0.8); ctx.drawImage(back, 0, 0, WW, HH);
    roomDynamic(ctx, { ...L4, tv: { x: 842, y: 612, w: 240 } }, c, t, 'dawn', { banner: 1 });
    cam(ctx, c, 1); ctx.drawImage(front, 0, 0, WW, HH);
    INK.light = [-0.5, -0.86];
    drawLegs(ctx, TALL, [{ kx: 286, ky: 1560, fx: 270, fy: 1880, dir: -1 }, { kx: 364, ky: 1560, fx: 384, fy: 1884, dir: 1 }], 1.0);
    drawLegs(ctx, SHORT, [{ kx: 664, ky: 1560, fx: 650, fy: 1880, dir: -1 }, { kx: 746, ky: 1560, fx: 766, fy: 1884, dir: 1 }], 1.0);
    const ug = ctx.createLinearGradient(0, 1566, 0, 1920); ug.addColorStop(0, 'rgba(40,20,50,0.7)'); ug.addColorStop(1, 'rgba(40,20,50,0.3)'); ctx.fillStyle = ug; ctx.fillRect(-100, 1560, 1300, 500);
    const fa = (x) => trA4(Math.max(9.5, x)), fb = (x) => trB4(Math.max(9.5, x));
    const fast = t < 9.96; // the thrust plays on ones, then back to twos
    let pa = alive(fa(fast ? t : tq), tq, 0.4, 1), pb = alive(fb(tq), tq, 2.1, 1); pa = blink(pa, tq, [10.5, 12.0, 13.62]); pb = blink(pb, tq, [10.86, 13.0]);
    if (tq > 11.86 && tq < 11.98) { for (const k of ARMK) pb[k] = (tq < 11.92 ? g_pumpA : g_pump)[k]; } // the fist comes up in one drawing
    const hop = (x, k) => -9 * Math.max(0, Math.sin((x - k) * 9)) * (x > k && x < k + 0.35 ? 1 : 0); pa.py += hop(tq, 10.72) + hop(tq, 12.28); pb.py += hop(tq, 11.98);
    const ra = solve(TALL, pa, plA4), rb = solve(SHORT, pb, plB4);
    gA.setTransform(1, 0, 0, 1, 0, 0); gA.clearRect(0, 0, W_, H_); cam(gA, c, 1);
    INK.light = [-0.5, -0.86]; drawBody(gA, ra, { lag: lagOf(fa, TALL, plA4, tq), breath: Math.sin(tq * 1.9) });
    drawBody(gA, rb, { lag: lagOf(fb, SHORT, plB4, tq), breath: Math.sin(tq * 1.9 + 1.7) });
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerA, 0, 0); rim(ctx, layerA, 7, 4, 'rgb(255,214,130)', 0.8);
    cam(ctx, c, 1); ctx.drawImage(top, 0, 0, WW, HH);
    // the night's work, pushed aside
    INK.light = [-0.3, -0.95];
    PR.sketchPaper(ctx, 196, 1404, 0.3, 0.74, 0.5, 1, { lw: 4 }); PR.letter(ctx, 905, 1440, -0.3, 1.2, 0.6, 9, { blank: true }); PR.pencil(ctx, 300, 1470, -0.2, 1.1);
    blob(ctx, 224, 1262, 62, 11, 0.3, '70,30,50'); PR.bowl(ctx, 222, 1250, 0.86); blob(ctx, 908, 1262, 44, 9, 0.3, '70,30,50'); PR.mug(ctx, 906, 1260, 0.9); PR.steam(ctx, 906, 1206, t, 0.95, 0.3);
    blob(ctx, 486, 1212, 120, 15, 0.34, '70,30,50'); PR.heroBox(ctx, 'mccain', 474, 1208, 0.95, 0.015);
    // cereal loops: a small burst on the cut that settles on the table
    for (const l of LOOPS) { const s = t - 9.5; let x = 480 + l.vx * s, y = 720 + l.vy * s + 1500 * s * s; const tl = (-l.vy + Math.sqrt(l.vy * l.vy + 4 * 1500 * (l.gy - 720))) / 3000; let rot = l.rot + l.w * s, sq = 0.8;
      if (s > tl) { const d = s - tl; x = 480 + l.vx * tl + l.vx * 0.12 * (1 - Math.exp(-d * 6)); y = l.gy - Math.abs(Math.sin(d * 13)) * 34 * Math.exp(-d * 5.5); rot = l.rot + l.w * tl; sq = lerp(0.8, 0.5, clamp(d * 4)); blob(ctx, x, l.gy + 5, l.r * 1.2, 4, 0.25, '70,30,50'); }
      PR.loop(ctx, x, y, l.r, rot, l.col, sq); }
    // arms and the trophy
    gB.setTransform(1, 0, 0, 1, 0, 0); gB.clearRect(0, 0, W_, H_); cam(gB, c, 1);
    INK.light = [-0.5, -0.86];
    const bp = boxPos(t); drawArm(gB, ra, 'L', { smear: smearOf(fa, TALL, plA4, tq, 'L') });
    PR.heroBox(gB, 'obama', bp.x, bp.y, bp.s, bp.rot, 1 / Math.sqrt(bp.sy), bp.sy);
    drawArm(gB, ra, 'R', { smear: fast ? smearOf(fa, TALL, plA4, t, 'R') : null });
    drawArm(gB, rb, 'L', {}); drawArm(gB, rb, 'R', { smear: smearOf(fb, SHORT, plB4, tq, 'R') });
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(layerB, 0, 0); rim(ctx, layerB, 6, 4, 'rgb(255,214,130)', 0.7);
    // the price, swinging in on its word
    cam(ctx, c, 1.06); INK.light = [-0.5, -0.86]; const a1 = tagA(t), a0 = tagA(t - 0.07); PR.tag(ctx, 706, -70, 440, a1, (a0 - a1) * 1.6, 1);
    cam(ctx, c, 1.15); INK.light = [0, -1]; PR.lamp(ctx, 934, -60, 200, la, 1.0, 0.5);
    lightDawn(c, t, sun);
    finish(f);
  }
  function lightDawn(c, t, sun) {
    ctx.setTransform(SC, 0, 0, SC, 0, 0);
    const [wx, wy] = toScreen({ ...c, z: 1 + (c.z - 1) * 0.8, x: 540 + (c.x - 540) * 0.8, y: 960 + (c.y - 960) * 0.8 }, 480, 690);
    // morning comes in through the window in soft shafts
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    for (let i = 0; i < 4; i++) { const x0 = wx - 250 + i * 128, w0 = 84; const sh = 0.05 + 0.03 * Math.sin(t * 0.7 + i * 1.9); const gr = ctx.createLinearGradient(0, wy - 300, 0, 1700); gr.addColorStop(0, `rgba(255,226,160,${(0.16 + sh) * (0.7 + 0.3 * sun)})`); gr.addColorStop(1, 'rgba(255,226,160,0)'); ctx.fillStyle = gr; ctx.beginPath(); ctx.moveTo(x0, wy - 300); ctx.lineTo(x0 + w0, wy - 300); ctx.lineTo(x0 + w0 + 520, 1700); ctx.lineTo(x0 + 260, 1700); ctx.fill(); }
    ctx.restore();
    glow(ctx, wx + 40, wy - 30, 620, '255,214,140', 0.3 + 0.16 * sun); glow(ctx, wx + 60, wy + 60, 240, '255,246,214', 0.3 + 0.2 * sun);
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; const mg = ctx.createRadialGradient(wx, wy, 380, 540, 960, 1300); mg.addColorStop(0, '#ffffff'); mg.addColorStop(1, '#a887b8'); ctx.fillStyle = mg; ctx.fillRect(0, 0, WW, HH); ctx.restore();
    // dust in the light, on ones
    for (let i = 0; i < 26; i++) { const ph = hash(i * 3.1), sp = 0.02 + hash(i * 7.7) * 0.03; const u = (ph + t * sp) % 1; const x = wx - 240 + hash(i * 1.3) * 700 + u * 160 + Math.sin(t * 0.9 + i) * 10, y = wy - 280 + u * 1100; const a = Math.sin(u * Math.PI) * (0.3 + 0.5 * hash(i * 9.1)); ctx.fillStyle = `rgba(255,240,200,${a})`; ctx.beginPath(); ctx.arc(x, y, 1.6 + hash(i * 5.3) * 2.2, 0, TAU); ctx.fill(); }
    const [tx, ty] = toScreen(c, 950, 700); const fl = PR.tvFlicker(t); glow(ctx, tx, ty, 300, '130,200,255', 0.2 * fl);
  }

  return {
    render(f, t) {
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = '#0c1024'; ctx.fillRect(0, 0, W_, H_);
      if (f < 150) shot1(f, t); else if (f < 232) shot2(f, t); else if (f < 285) shot3(f, t); else shot4(f, t);
    },
  };
}
