// props.js: everything the founders touch. All words on screen are set here, in code, spelled exactly:
// NO, OBAMA O's, CAP'N McCAIN'S, $40 (the TV's ELECTION 2008 is in stage.js). No brand marks anywhere.
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, starPath, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect } from './paper.js';
import { ST } from './stage.js';

// the sketch: a cereal box drawn in pencil, as polylines in pad space (pad is 130 x 150, origin at its centre)
const arc = (cx, cy, rx, ry, a0, a1, n = 14) => { const P = []; for (let k = 0; k <= n; k++) { const a = lerp(a0, a1, k / n); P.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a)]); } return P; };
export const STROKES = [
  [[-36, -58], [-34, 44]], [[-34, 44], [24, 42]], [[24, 42], [22, -60]], [[22, -60], [-36, -58]],            // the box front
  [[22, -60], [40, -68], [41, 32], [24, 42]], [[-36, -58], [-20, -67], [40, -68]],                               // its side and top
  arc(-7, -22, 17, 17, -1.2, 5.4, 18),                                                                           // a big O
  [[-28, -48], [-20, -42], [-12, -49], [-4, -42], [4, -49], [12, -43]],                                          // a zigzag of title
  arc(-6, 20, 20, 13, 0.1, 3.05, 10), [[-27, 20], [15, 20]],                                                     // a bowl
  arc(-14, 14, 4, 4, 0, 6.3, 8), arc(-4, 12, 4, 4, 0, 6.3, 8), arc(6, 15, 4, 4, 0, 6.3, 8),                      // rings in it
  [[-30, 34], [-22, 30], [-14, 35], [-6, 30], [2, 35], [10, 30], [18, 35]],
  [[46, -40], [58, -52]], [[48, -24], [62, -26]], [[46, -8], [58, 2]],                                           // it shines
];
const SLEN = STROKES.map((P) => { let L = 0; for (let k = 1; k < P.length; k++) L += Math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]); return L; });
const STOT = SLEN.reduce((a, b) => a + b, 0);
/** pencil tip at progress u (0..1) in pad space, and whether the pencil is down */
export function sketchTip(u) {
  let L = clamp(u) * STOT;
  for (let s = 0; s < STROKES.length; s++) { if (L <= SLEN[s] || s === STROKES.length - 1) { const P = STROKES[s]; let l = Math.min(L, SLEN[s]); for (let k = 1; k < P.length; k++) { const seg = Math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]); if (l <= seg || k === P.length - 1) { const q = seg ? Math.min(1, l / seg) : 0; return [lerp(P[k - 1][0], P[k][0], q), lerp(P[k - 1][1], P[k][1], q), s]; } l -= seg; } } L -= SLEN[s]; }
  return [0, 0, 0];
}
function sketchDraw(g, u) {
  let L = clamp(u) * STOT; g.lineCap = 'round'; g.lineJoin = 'round';
  for (let s = 0; s < STROKES.length && L > 0; s++) {
    const P = STROKES[s]; let l = Math.min(L, SLEN[s]); L -= SLEN[s];
    for (const [w, a, o] of [[2.6, 0.5, 0], [1.3, 0.75, 0.5]]) { g.strokeStyle = `rgba(52,48,56,${a})`; g.lineWidth = w; g.beginPath(); g.moveTo(P[0][0] + o, P[0][1] + o); let r = l;
      for (let k = 1; k < P.length && r > 0; k++) { const seg = Math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]), q = seg ? Math.min(1, r / seg) : 0; g.lineTo(lerp(P[k - 1][0], P[k][0], q) + o, lerp(P[k - 1][1], P[k][1], q) + o); r -= seg; } g.stroke(); }
  }
}

function boxArt(kind) {
  const W = 150, Hh = 205;
  return (g) => {
    g.save(); g.textAlign = 'center'; g.textBaseline = 'alphabetic';
    if (kind === 'O') {
      g.fillStyle = 'rgba(120,170,235,0.33)'; for (let k = 0; k < 9; k++) { const a0 = Math.PI + k * Math.PI / 9, a1 = a0 + Math.PI / 18; g.beginPath(); g.moveTo(0, -62); g.lineTo(260 * Math.cos(a0), -62 + 260 * Math.sin(a0)); g.lineTo(260 * Math.cos(a1), -62 + 260 * Math.sin(a1)); g.closePath(); g.fill(); }
      g.fillStyle = 'rgb(198,58,46)'; g.fillRect(-80, -210, 160, 34); g.fillStyle = 'rgb(244,238,222)'; g.fillRect(-80, -177, 160, 4); for (let k = 0; k < 5; k++) { starPath(g, -52 + k * 26, -193, 7.2); g.fill(); }
      // bowl of O rings
      g.fillStyle = 'rgb(214,160,78)'; g.strokeStyle = 'rgb(160,104,40)'; g.lineWidth = 1.2; const r = rng(9);
      for (let k = 0; k < 16; k++) { const x = -40 + r() * 80, y = -52 + r() * 14 - 12 * Math.sin((x + 40) / 80 * Math.PI); g.beginPath(); g.arc(x, y, 8.5, 0, 7); g.arc(x, y, 3.2, 0, 7, true); g.fill('evenodd'); g.stroke(); }
      g.fillStyle = 'rgb(246,240,226)'; g.beginPath(); g.moveTo(-56, -50); g.quadraticCurveTo(-50, -8, -24, -6); g.lineTo(24, -6); g.quadraticCurveTo(50, -8, 56, -50); g.closePath(); g.fill();
      g.fillStyle = 'rgb(198,58,46)'; g.fillRect(-52, -40, 104, 6);
      for (const [x, y, s] of [[-52, -82, 1], [54, -92, 0.9], [44, -66, 0.7]]) { g.fillStyle = 'rgb(226,176,92)'; g.beginPath(); g.arc(x, y, 9 * s, 0, 7); g.arc(x, y, 3.4 * s, 0, 7, true); g.fill('evenodd'); }
      g.font = '700 41px "Oswald"'; g.fillStyle = 'rgb(18,32,84)'; g.fillText('OBAMA', 2.5, -127.5); g.fillStyle = 'rgb(250,244,228)'; g.fillText('OBAMA', 0, -130);
      g.font = '700 47px "Oswald"'; g.fillStyle = 'rgb(18,32,84)'; g.fillText("O's", 2.5, -83.5); g.fillStyle = 'rgb(248,206,84)'; g.fillText("O's", 0, -86);
    } else {
      g.fillStyle = 'rgb(28,44,100)'; g.fillRect(-80, -210, 160, 34); g.fillStyle = 'rgb(244,238,222)'; g.fillRect(-80, -177, 160, 4); for (let k = 0; k < 5; k++) { starPath(g, -52 + k * 26, -193, 7.2); g.fill(); }
      g.fillStyle = 'rgba(255,150,120,0.22)'; for (let k = 0; k < 7; k++) g.fillRect(-80, -168 + k * 26, 160, 12);
      // a captain's hat (a hat, not a face)
      g.fillStyle = 'rgb(246,240,226)'; g.beginPath(); g.moveTo(-36, -52); g.quadraticCurveTo(-44, -84, 0, -86); g.quadraticCurveTo(44, -84, 36, -52); g.closePath(); g.fill();
      g.fillStyle = 'rgb(28,44,100)'; g.fillRect(-34, -56, 68, 13); g.fillStyle = 'rgb(20,22,34)'; g.beginPath(); g.moveTo(-40, -43); g.quadraticCurveTo(0, -24, 40, -43); g.quadraticCurveTo(0, -37, -40, -43); g.fill();
      g.fillStyle = 'rgb(240,196,80)'; starPath(g, 0, -66, 9); g.fill(); g.fillRect(-34, -45, 68, 2.4);
      g.fillStyle = 'rgb(246,240,226)'; g.beginPath(); g.moveTo(-50, -26); g.quadraticCurveTo(-46, -4, -22, -4); g.lineTo(22, -4); g.quadraticCurveTo(46, -4, 50, -26); g.closePath(); g.fill();
      const r = rng(4); for (let k = 0; k < 12; k++) { g.fillStyle = k % 3 ? 'rgb(240,200,96)' : 'rgb(226,150,70)'; g.beginPath(); g.arc(-38 + r() * 76, -30 + r() * 6, 6.5, 0, 7); g.fill(); }
      g.fillStyle = 'rgb(28,44,100)'; g.fillRect(-46, -18, 92, 5);
      g.font = '700 39px "Oswald"'; g.fillStyle = 'rgb(70,14,18)'; g.fillText("CAP'N", 2.5, -131.5); g.fillStyle = 'rgb(250,244,228)'; g.fillText("CAP'N", 0, -134);
      g.font = '700 31px "Oswald"'; g.fillStyle = 'rgb(70,14,18)'; g.fillText("McCAIN'S", 2.5, -96.5); g.fillStyle = 'rgb(248,206,84)'; g.fillText("McCAIN'S", 0, -99);
    }
    g.restore();
  };
}

export function buildProps(add) { // add(mesh) puts it on the middle layer; callers place with put()
  const P = {}; const mk = (name, o, z) => { const m = piece(o); m.userData.z = z; P[name] = m; add(m); return m; };
  // ---- bowl, spoon, the plain box, a mug
  mk('spoon', { d: rrect(-3, -64, 6, 64, 3) + ellipse(0, -70, 9, 12), stock: ST.grey, res: 3, core: [230, 232, 236] }, -5.6);
  mk('bowl', { d: 'M -42 -30 Q -40 0 -18 0 L 18 0 Q 40 0 42 -30 Z', stock: ST.cream, res: 3, paint: (g) => { g.fillStyle = 'rgb(60,96,160)'; g.fillRect(-50, -22, 100, 5); } }, -5);
  mk('bowlTop', { d: ellipse(0, -30, 41, 10), fill: [244, 240, 228], res: 3, coreW: 0.5, shadow: false, paint: (g) => { const r = rng(21); g.fillStyle = 'rgb(214,160,78)'; g.strokeStyle = 'rgb(160,104,40)'; g.lineWidth = 0.8; for (let k = 0; k < 14; k++) { const x = -32 + r() * 64, y = -33 + r() * 6; g.beginPath(); g.ellipse(x, y, 6, 4, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = 'rgb(244,240,228)'; g.beginPath(); g.ellipse(x, y, 2, 1.3, 0, 0, 7); g.fill(); g.fillStyle = 'rgb(214,160,78)'; } } }, -4.9);
  mk('plainSide', { d: poly([[43, -124], [56, -132], [56, -9], [43, 0]]), stock: ST.kraftD, res: 2.5 }, -5.5);
  mk('plain', { d: rect(-43, -124, 86, 124), stock: ST.kraft, res: 3, prot: 0, paint: (g) => { g.fillStyle = 'rgb(240,234,216)'; g.beginPath(); g.ellipse(0, -62, 30, 36, 0, 0, 7); g.fill(); g.fillStyle = 'rgb(120,150,140)'; g.fillRect(-50, -124, 100, 14); g.fillRect(-50, -12, 100, 12);
    g.fillStyle = 'rgb(150,108,70)'; g.beginPath(); g.moveTo(-17, -60); g.quadraticCurveTo(-15, -42, -6, -42); g.lineTo(6, -42); g.quadraticCurveTo(15, -42, 17, -60); g.closePath(); g.fill(); g.fillStyle = 'rgb(214,160,78)'; g.beginPath(); g.ellipse(0, -61, 16, 5, 0, 0, 7); g.fill();
    g.strokeStyle = 'rgb(150,108,70)'; g.lineWidth = 2; g.lineCap = 'round'; for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(k * 7, -70); g.quadraticCurveTo(k * 7 + 4, -78, k * 7, -86); g.stroke(); } } }, -5.4);
  mk('mug', { d: 'M -18 -42 L 18 -42 L 15 0 L -15 0 Z M 16 -34 Q 34 -34 32 -20 Q 30 -8 15 -10 L 15 -15 Q 25 -14 26 -22 Q 26 -29 16 -28 Z', stock: ST.teal, res: 3, paint: (g) => { g.fillStyle = 'rgba(240,236,220,0.9)'; g.fillRect(-20, -30, 40, 5); } }, -5.2);
  P.steam = []; for (let k = 0; k < 3; k++) { const m = mk('steam' + k, { d: 'M -3 0 Q -12 -12 -2 -22 Q 8 -32 -1 -44 Q 2 -46 4 -44 Q 14 -32 4 -22 Q -6 -12 3 0 Z', fill: [240, 240, 236], res: 3, coreW: 0, shadow: false, seed: 800 + k }, -5.25 + k * 0.01); m.material.opacity = 0.4; P.steam.push(m); }
  // ---- A's pad (redrawn as the sketch grows) and the pencil
  mk('pad', { d: rect(-65, -75, 130, 150), stock: ST.white, res: 4, dynamic: true, prot: 0, paint: (g, sh, e) => { g.fillStyle = 'rgba(96,140,200,0.16)'; for (let y = -58; y < 74; y += 13) g.fillRect(-65, y, 130, 1); g.fillStyle = 'rgba(200,62,48,0.25)'; g.fillRect(-50, -75, 1.2, 150); if (e) sketchDraw(g, e.u); } }, -4.2);
  mk('pencil', { d: rrect(-3.6, -86, 7.2, 86, 2), fill: [240, 196, 70], res: 3, coreW: 0.4, paint: (g) => { g.fillStyle = 'rgb(226,140,140)'; g.fillRect(-5, -88, 10, 9); g.fillStyle = 'rgb(170,176,180)'; g.fillRect(-5, -79, 10, 6); g.fillStyle = 'rgb(226,190,150)'; g.beginPath(); g.moveTo(-4, -10); g.lineTo(4, -10); g.lineTo(0, 1); g.fill(); g.fillStyle = 'rgb(50,46,50)'; g.beginPath(); g.moveTo(-1.6, -3.4); g.lineTo(1.6, -3.4); g.lineTo(0, 1); g.fill(); g.fillStyle = 'rgba(160,110,20,0.35)'; g.fillRect(1, -74, 2, 62); } }, 23.8);
  // ---- B's wallet: an open bifold, visibly empty
  mk('wallet', { d: rrect(-44, -30, 88, 60, 7), stock: ST.woodDk, res: 3.5, core: [214, 180, 150], paint: (g) => { g.fillStyle = 'rgba(40,22,14,0.55)'; g.fillRect(-1.2, -32, 2.4, 64); g.fillStyle = 'rgba(30,16,10,0.6)'; g.fillRect(-38, -24, 34, 6); g.fillRect(6, -24, 34, 6);
    g.strokeStyle = 'rgba(40,22,14,0.5)'; g.lineWidth = 1.6; for (const x of [-38, 6]) for (const y of [-8, 4]) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + 34, y); g.stroke(); }
    g.setLineDash([3, 3]); g.strokeStyle = 'rgba(236,206,170,0.55)'; g.lineWidth = 1; g.strokeRect(-40, -26, 80, 52); g.setLineDash([]); } }, 22.8);
  // ---- rejection letters: greeked lines, one word, stamped in red
  P.letters = [];
  for (let k = 0; k < 3; k++) {
    const big = k === 2 ? 1.18 : 1;
    const m = mk('letter' + k, { d: rect(-59 * big, -75 * big, 118 * big, 150 * big), stock: ST.white, res: 3.5, seed: 700 + k, prot: 0, paint: (g) => {
      const r = rng(50 + k); g.scale(big, big);
      g.fillStyle = ['rgb(60,96,160)', 'rgb(70,120,100)', 'rgb(40,44,60)'][k]; g.fillRect(-46, -62, 30, 9); g.fillStyle = 'rgba(60,58,64,0.55)'; g.fillRect(-46, -48, 46, 2.4);
      for (let y = -34; y < 62; y += 7.4) { let x = -46; const end = r() < 0.2 ? 0 : 44; while (x < end) { const w = 6 + r() * 16; g.fillRect(x, y, Math.min(w, 46 - x), 2.4); x += w + 3; } }
      g.save(); g.translate(4, 6); g.rotate(-0.2 + k * 0.12); g.strokeStyle = 'rgba(200,36,32,0.92)'; g.lineWidth = 5; g.strokeRect(-41, -27, 82, 54); g.fillStyle = 'rgba(200,36,32,0.94)'; g.font = '700 50px "Oswald"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('NO', 0, 3);
      g.fillStyle = 'rgba(240,236,226,0.6)'; for (let q = 0; q < 70; q++) g.fillRect(-44 + r() * 88, -30 + r() * 60, 1 + r() * 3, 1 + r() * 2); g.restore(); // a worn rubber stamp
    }, over: null }, -3 + k * 0.35);
    P.letters.push(m);
  }
  // ---- the two finished boxes and the price tag
  for (const [name, kind, st, stD] of [['boxO', 'O', ST.blue, ST.blueD], ['boxM', 'M', ST.red, ST.redD]]) {
    mk(name + 'Side', { d: poly([[75, -205], [92, -216], [92, -12], [75, 0]]), stock: stD, res: 2.5 }, 0);
    mk(name + 'Top', { d: poly([[-75, -205], [-58, -216], [92, -216], [75, -205]]), stock: stD, res: 2.5 }, 0);
    mk(name, { d: rect(-75, -205, 150, 205), stock: st, res: 4, prot: 0.4, paint: boxArt(kind) }, 0);
  }
  mk('tagString', { d: rect(-1.4, 0, 2.8, 660), fill: [236, 228, 208], res: 2, coreW: 0, cutOpts: { amp: 0.3 } }, 26);
  mk('tag', { d: 'M -62 -22 L -40 -44 L 40 -44 L 62 -22 L 62 44 L -62 44 Z', stock: ST.kraft, res: 4, prot: 0, paint: (g) => { g.strokeStyle = 'rgba(120,80,40,0.55)'; g.lineWidth = 1.6; g.strokeRect(-54, -14, 108, 50); g.fillStyle = 'rgb(186,36,34)'; g.font = '900 54px "Playfair Display"'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillText('$40', 0, 31);
    g.fillStyle = 'rgb(246,240,226)'; g.beginPath(); g.arc(0, -30, 9, 0, 7); g.fill(); g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.arc(0, -30, 4, 0, 7); g.fill(); g.globalCompositeOperation = 'source-over'; } }, 26.4);
  // ---- a moth (the only thing in the wallet), drawn to the lamp
  mk('mothL', { d: 'M 0 0 Q -16 -14 -15 2 Q -12 12 0 4 Z', fill: [214, 204, 180], res: 4, coreW: 0.3 }, 24.5);
  mk('mothR', { d: 'M 0 0 Q 16 -14 15 2 Q 12 12 0 4 Z', fill: [200, 190, 166], res: 4, coreW: 0.3 }, 24.5);
  return P;
}
