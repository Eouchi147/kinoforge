// act.js: the choreography. Every channel is a pure function of time (seconds), keyed to the narration:
//   0.47 "2008."  1.51 "Two founders"  2.47 "out of money."  3.29 "Every investor says"  4.41 "no."
//   4.99 "So,"  6.43 "presidential election,"  7.63 "they"  7.79 "design"  8.27 "breakfast cereal."  9.51 "$40"  10.37 "a box."
// Puppets are sampled on twos by the caller; camera and light on ones.
import { clamp, lerp, smooth, noise1 } from './paper.js';
import { sketchTip } from './props.js';

export const FPS = 30, CUT1 = 99, CUT2 = 285, C1 = CUT1 / FPS, C2 = CUT2 / FPS; // cuts at 3.30 s ("Every") and 9.50 s ("$40")
const EASE = { io: (u) => u * u * (3 - 2 * u), o: (u) => 1 - Math.pow(1 - u, 3), i: (u) => u * u * u, l: (u) => u, s: (u) => (u >= 1 ? 1 : 0),
  b: (u) => { const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); } };
// keyed channel: [[t, value, ease into this key], ...]; numbers or arrays of numbers; strings step
function tr(keys) {
  return (t) => {
    if (t <= keys[0][0]) return keys[0][1];
    for (let j = 1; j < keys.length; j++) if (t < keys[j][0]) {
      const [ta, va] = keys[j - 1], [tb, vb, e = 'io'] = keys[j];
      if (typeof vb !== 'number' && !Array.isArray(vb)) return va;
      const u = EASE[e]((t - ta) / (tb - ta));
      return Array.isArray(vb) ? vb.map((v, k) => lerp(va[k], v, u)) : lerp(va, vb, u);
    }
    return keys[keys.length - 1][1];
  };
}
const blink = (t, times, len = 0.1) => { for (const b of times) if (t >= b && t < b + len) return 1; return 0; };

// ------------------------------------------------------------------ fixed places on the stage
export const TV = [510, 1002], BOXP = [556, 1252], BOWL = [474, 1254], MUG = [640, 1244], PAD = { x: 408, y: 1276, rot: -0.1, sq: 0.46 };
const TABLE_Y = 1262;
// ---- rejection letters: fall like paper (sway, flutter), then lie down on the table
export const LETTERS = [
  { ts: 3.00, tl: 3.50, x: 494, y: 1287, rot: -0.17, sway: 34, ph: 0.4 },
  { ts: 3.47, tl: 3.93, x: 598, y: 1289, rot: 0.2, sway: -30, ph: 1.9 },
  { ts: 3.98, tl: 4.43, x: 544, y: 1283, rot: -0.04, sway: 22, ph: 3.1 }, // the big one, on "no."
];
export function letter(k, t) {
  const L = LETTERS[k]; if (t < L.ts) return null; if (t >= C2) return null;
  const u = clamp((t - L.ts) / (L.tl - L.ts)), e = Math.pow(u, 1.15), a = 1 - u;
  const lay = smooth(0.8, 1, u), post = t - L.tl;
  let sq = lerp(1, 0.44, lay); if (post > 0) sq = 0.44 - 0.07 * Math.exp(-post * 16) * Math.cos(post * 34);
  return { x: L.x + L.sway * a * Math.sin(u * 8.2 + L.ph) + L.sway * 1.6 * a * a, y: lerp(430, L.y, e), rot: L.rot + 0.42 * a * Math.sin(u * 8.2 + L.ph + 1.2), sq, landed: post >= 0 };
}
const letterPos = (k, t) => { const l = letter(k, Math.max(t, LETTERS[k].ts + 0.001)); return [l.x, l.y]; };
// what each landing does to things on the table (a short hop)
export const thump = (t) => { let s = 0; LETTERS.forEach((L, k) => { const p = t - L.tl; if (p >= 0 && p < 0.3) s += (k === 2 ? 1 : 0.55) * Math.exp(-p * 14) * Math.cos(p * 40); }); return s; };

// ---- the sketch
export const SK0 = 8.0, SK1 = 9.4;
export const sketchU = (t) => clamp((t - SK0) / (SK1 - SK0));
export function padPoint(px, py) { const c = Math.cos(PAD.rot), s = Math.sin(PAD.rot), y = py * PAD.sq; return [PAD.x + px * c - y * s, PAD.y + px * s + y * c]; }
export function pencilState(t) { // { tip:[x,y], rot } while A holds it
  if (t < 7.86) return null;
  if (t >= C2) return { tip: padPoint(30, 10), rot: 1.25, lying: true };
  const tipS = sketchTip(sketchU(Math.max(t, SK0))), onPad = padPoint(tipS[0], tipS[1]);
  if (t < SK0) { const u = EASE.io(clamp((t - 7.86) / (SK0 - 7.86))); const from = [240, 1122]; return { tip: [lerp(from[0], onPad[0], u), lerp(from[1], onPad[1], u) - 30 * Math.sin(u * Math.PI) * 0.3], rot: lerp(0.9, -0.5, u) }; }
  if (t > SK1) { const u = EASE.io(clamp((t - SK1) / 0.1)); return { tip: [onPad[0] - 4 * u, onPad[1] - 16 * u], rot: -0.5 + 0.12 * u }; }
  return { tip: onPad, rot: -0.5 + 0.1 * Math.sin(t * 23) };
}

// ---- B's wallet
const wPos = tr([[0, [626, 1256]], [1.62, [626, 1256]], [1.8, [624, 1248]], [2.08, [626, 1256]], [2.28, [634, 1270]], [2.46, [596, 1128], 'o'], [2.55, [596, 1144]], [2.62, [596, 1124], 'o'], [2.72, [596, 1146]], [2.8, [596, 1126], 'o'], [2.92, [596, 1142]], [3.0, [596, 1130], 'o'], [3.06, [596, 1130]], [3.28, [624, 1260]], [3.98, [626, 1262]], [4.12, [634, 1280], 'i'], [20, [634, 1280]]]);
const wRot = tr([[0, -0.22], [1.62, -0.22], [1.8, -0.42], [2.08, -0.22], [2.28, -0.5], [2.46, 3.14, 'o'], [2.55, 3.34], [2.62, 2.98], [2.72, 3.34], [2.8, 2.96], [2.92, 3.28], [3.0, 3.1], [3.28, 3.3], [3.98, 3.3], [4.12, 3.02, 'i'], [20, 3.02]]);
const wSq = tr([[0, 1], [3.98, 1], [4.12, 0.5, 'i'], [20, 0.5]]);
export const wallet = (t) => { const p = wPos(t); return { x: p[0], y: p[1], rot: wRot(t), sq: wSq(t), held: t < 4.14, vis: t < C2 }; };

// ---- hero props: the trophy box (held overhead by A, who stands on his stool), the second box, the price tag
const boxLift = tr([[C2, 56], [C2 + 0.16, -10, 'o'], [C2 + 0.4, 0], [10.32, 0], [10.42, 12], [10.53, -10, 'o'], [10.8, 0], [20, 0]]);
const boxR = tr([[C2, -0.16], [C2 + 0.16, 0.05, 'o'], [C2 + 0.4, -0.03], [10.32, -0.03], [10.42, -0.07], [10.53, 0.04, 'o'], [10.8, -0.02], [20, -0.02]]);
export const BOXS = 1.3;
const laugh = (t, ph) => { const w = t - 12.55 - ph; return w > 0 ? 6 * Math.exp(-w * 1.4) * Math.abs(Math.sin(w * 10.5)) : 0; };
const hipA = (t) => { const h = A_.hip(t); return [h[0], h[1] + laugh(t, 0)]; }, hipB = (t) => { const h = B_.hip(t); return [h[0], h[1] + laugh(t, 0.07)]; };
export const heroBox = (t) => { const w = t - C2, h = hipA(t); return { x: 266 + 2 * Math.sin(w * 1.6), y: h[1] - 386 + boxLift(t) + 2 * Math.sin(w * 2.1 + 1), rot: boxR(t) + 0.012 * Math.sin(w * 1.6 + 0.5) }; };
const boxPt = (hb, lx, ly) => { const c = Math.cos(hb.rot), sn = Math.sin(hb.rot); return [hb.x + lx * c - ly * sn, hb.y + lx * sn + ly * c]; };
export const BOXM = [492, 1262];
export const TAG = { ox: 86, oy: 386, len: 150, s: 1.2 }; // tied to the rim of the lamp shade
export function tagAngle(t) { const w = t - (C2 - 0.12); return -1.2 * Math.exp(-w * 0.85) * Math.cos(w * 5.0) - 0.035 * Math.sin(w * 2.3); } // negative = to the right of its pivot
export function tagPos(t) { const sw = lampSway(t), c = Math.cos(sw), sn = Math.sin(sw), px = 505 + TAG.ox * c - TAG.oy * sn, py = 300 + TAG.ox * sn + TAG.oy * c, a = tagAngle(t); return [px - Math.sin(a) * TAG.len, py + Math.cos(a) * TAG.len, a, px, py]; }

// ================================================================ A: the tall one in the hoodie (left, faces right)
const A_ = {
  hip: tr([[0, [262, 1414]], [7.58, [262, 1414]], [7.68, [264, 1406], 'o'], [7.9, [262, 1414]], [C2 - 0.001, [262, 1414]], [C2, [262, 1094], 's'], [C2 + 0.16, [262, 1076], 'o'], [C2 + 0.4, [262, 1081]], [10.32, [262, 1081]], [10.42, [262, 1091]], [10.53, [262, 1076], 'o'], [10.8, [262, 1081]], [20, [262, 1081]]]),
  spine: tr([[0, 0.36], [C1 - 0.001, 0.37], [C1, 0.30, 's'], [3.5, 0.30], [3.66, 0.36, 'o'], [3.93, 0.36], [4.08, 0.42, 'o'], [4.43, 0.42], [4.52, 0.37, 'o'], [4.74, 0.47, 'i'], [5.74, 0.47], [6.3, 0.34], [7.0, 0.28], [7.44, 0.28], [7.58, 0.42], [7.68, 0.04, 'o'], [7.84, 0.1], [7.96, 0.1], [8.12, 0.25], [9.2, 0.27], [9.36, 0.18], [C2 - 0.001, 0.18], [C2, 0.05, 's'], [C2 + 0.16, -0.09, 'o'], [C2 + 0.4, -0.04], [10.32, -0.04], [10.42, -0.01], [10.53, -0.08, 'o'], [10.8, -0.04], [20, -0.04]]),
  head: tr([[0, 0.34], [2.3, 0.34], [2.5, 0.4], [2.72, 0.3], [2.95, 0.38], [3.2, 0.34], [C1 - 0.001, 0.34], [C1, 0.06, 's'], [3.5, 0.12], [3.66, 0.2, 'o'], [3.93, 0.2], [4.08, 0.28, 'o'], [4.43, 0.28], [4.52, 0.2, 'o'], [4.74, 0.54, 'i'], [4.8, 0.48, 'o'], [4.87, 0.54, 'i'], [5.22, 0.54], [5.5, 0.46], [5.8, 0.5], [6.32, -0.08], [7.0, -0.15], [7.06, -0.15], [7.2, 0.16], [7.26, 0.16], [7.36, 0.0], [7.42, 0.0], [7.5, 0.16], [7.58, 0.24], [7.68, -0.14, 'o'], [7.84, -0.06], [7.98, -0.06], [8.12, 0.32], [9.18, 0.32], [9.32, 0.02], [C2 - 0.001, 0.02], [C2, -0.16, 's'], [C2 + 0.16, -0.36, 'o'], [C2 + 0.4, -0.3], [10.75, -0.3], [10.95, -0.14], [11.5, -0.14], [11.72, -0.1], [12.25, -0.1], [12.45, 0.1], [20, 0.1]]),
  nod: tr([[0, 0.5], [C1 - 0.001, 0.5], [C1, -0.3, 's'], [3.5, 0.4], [4.1, -0.1], [4.43, 0.4], [4.74, 0.5], [5.6, 0.2], [6.3, -0.5], [7.0, -0.6], [7.2, 0.4], [7.36, -0.3], [7.5, 0.4], [7.68, -0.3], [7.98, -0.2], [8.12, 0.6], [9.18, 0.6], [9.32, 0], [C2 - 0.001, 0], [C2, -0.6, 's'], [10.75, -0.6], [10.95, 0], [20, 0]]),
  turn: tr([[0, 0], [11.45, 0], [11.72, -0.75], [12.25, -0.75], [12.45, -0.25], [20, -0.25]]),
  lid: tr([[0, 1], [C1 - 0.001, 1], [C1, 0.12, 's'], [3.5, 0.12], [3.52, 1, 's'], [3.6, 0.3, 's'], [3.93, 0.3], [3.95, 1, 's'], [4.03, 0.45, 's'], [4.43, 0.45], [4.45, 1, 's'], [5.44, 1], [5.5, 0.55, 's'], [5.6, 0.55], [5.66, 0.18, 's'], [6.5, 0.12], [7.46, 0.12], [7.54, 0.42], [7.6, 0, 's'], [8.0, 0], [8.12, 0.28], [9.2, 0.28], [9.26, 0.08, 's'], [C2, 0.04, 's'], [20, 0.04]]),
  eyeS: tr([[0, 1], [7.59, 1], [7.6, 1.24, 's'], [7.9, 1.14], [8.12, 1], [9.2, 1], [9.26, 1.08, 's'], [C2, 1.12, 's'], [11.5, 1.08], [20, 1.08]]),
  low: tr([[0, 0], [8.0, 0], [8.12, 0.12], [9.2, 0.12], [C2, 0.1, 's'], [11.5, 0.1], [11.72, 0.22], [20, 0.22]]),
  brow: tr([[0, [2, -0.3]], [C1 - 0.001, [2, -0.3]], [C1, [-4, -0.4], 's'], [4.5, [1, -0.42]], [5.6, [1, -0.36]], [5.72, [-2, -0.26]], [6.4, [-3, -0.16]], [7.0, [-6, -0.05]], [7.5, [3, 0.2]], [7.6, [-12, -0.06], 's'], [7.9, [-8, -0.02]], [8.12, [2, 0.18]], [9.18, [2, 0.18]], [9.3, [-7, 0]], [C2, [-9, -0.08], 's'], [20, [-8, -0.08]]]),
  mouth: tr([[0, 'frown'], [C1, 'o'], [3.56, 'frown'], [5.9, 'flat'], [6.86, 'o'], [7.6, 'oh'], [7.96, 'smile'], [9.26, 'grin'], [20, 'grin']]),
  feetN: tr([[0, [432, 1574]], [C2 - 0.001, [432, 1574]], [C2, [234, 1397], 's'], [20, [234, 1397]]]),
  feetF: tr([[0, [486, 1570]], [C2 - 0.001, [486, 1570]], [C2, [266, 1396], 's'], [20, [266, 1396]]]),
};
function lookA(t) {
  if (t < C1) return null;
  if (t < 3.56) return letterPos(0, t); if (t < 3.64) return [494, 1287]; if (t < 4.0) return letterPos(1, t); if (t < 4.08) return [598, 1289]; if (t < 4.46) return letterPos(2, t);
  if (t < 5.44) return null; if (t < 5.6) return [540, 1262]; if (t < 7.0) return TV; if (t < 7.22) return [BOXP[0], BOXP[1] - 70]; if (t < 7.38) return TV; if (t < 7.6) return [BOXP[0], BOXP[1] - 70];
  if (t < 7.86) return [640, 1010]; if (t < 9.22) return pencilState(Math.max(t, 8.0)).tip; if (t < C2) return 'B';
  if (t < 10.7) return 'box'; if (t < 11.42) return tagPos(t); if (t < 12.3) return null; return 'B';
}
export function poseA(t, world) { // world: { faceB:[x,y] } from the previous evaluation
  const w = t - C2, br = 0.011 * Math.sin(t * 1.85), hero = t >= C2;
  const spine = A_.spine(t) + br, headR = A_.head(t) - br * 0.6;
  const o = { hip: hipA(t), spine, head: headR, nod: A_.nod(t), turn: A_.turn(t), lid: Math.max(A_.lid(t), blink(t, [6.62, 8.84, 10.92, 12.5])), eyeS: A_.eyeS(t), low: A_.low(t), mouth: A_.mouth(t),
    legN: { foot: A_.feetN(t) }, legF: { foot: A_.feetF(t) } };
  const b = A_.brow(t); o.brow0 = b; o.brow1 = [b[0] * 0.9, b[1]];
  let L = lookA(t); if (L === 'B') L = world.faceB; if (L === 'box') { const hb = heroBox(t); L = [hb.x + 40, hb.y - 150]; }
  if (L) o.look = [L[0], L[1], 1]; else if (hero) o.eye = [-0.15, 0.05];
  // secondary: hair tufts, hood and drawstrings drag behind the head and chest
  const R = (x) => A_.spine(x) + A_.head(x); o.tuft = clamp(2.2 * (R(t - 0.07) - R(t)) + 1.2 * (R(t - 0.14) - R(t - 0.07)), -0.5, 0.5) + 0.02 * Math.sin(t * 2.3);
  const Sp = (x) => A_.spine(x); o.hoodLag = clamp(1.2 * (Sp(t - 0.07) - Sp(t)), -0.2, 0.2);
  o.strings = [0, 1].map((k) => clamp(2.6 * (Sp(t - 0.07 - k * 0.03) - Sp(t)) + 1.6 * (Sp(t - 0.17) - Sp(t - 0.07)), -0.9, 0.9) + 0.03 * Math.sin(t * 2.1 + k));
  // arms
  const pen = pencilState(t); o.pencilOff = t >= 7.86;
  if (t < C1) { o.armN = { headRel: [46, -126], rot: -0.15, bend: 1 }; o.armF = { headRel: [2, -150], rot: 0.2, bend: 1 }; }
  else if (t < 4.5) { o.armN = { headRel: [12, -38], rot: -0.2, bend: 1 }; o.armF = { headRel: [44, 6], rot: -0.3, bend: 1 }; }
  else if (t < 7.58) {
    const d = EASE.i(clamp((t - 4.5) / 0.24)), up = EASE.io(clamp((t - 5.76) / 0.5));
    o.armN = { hand: [lerp(lerp(392, 480, d), 446, up), lerp(lerp(1180, 1270, d), 1262, up)], rotW: lerp(-0.6, -1.45, d), bend: 1 };
    o.armF = { hand: [lerp(lerp(410, 452, d), 414, up), lerp(lerp(1200, 1246, d), 1250, up)], rotW: lerp(-0.6, -1.3, d), bend: 1 };
  } else if (t < 7.86) { // the idea: a finger goes up beside his face, then the hand goes for the pencil behind his ear
    const u = EASE.b(clamp((t - 7.6) / 0.12)), v = EASE.io(clamp((t - 7.76) / 0.1));
    o.armN = v > 0 ? { hand: [lerp(398, 256, v), lerp(1124, 1100, v)], rotW: lerp(-3.14, -3.9, v), shape: v > 0.5 ? 'fist' : 'point', grip: v > 0.5, bend: 1 } : { hand: [lerp(446, 398, u), lerp(1262, 1124, u)], rotW: lerp(-1.45, -3.14, clamp(u)), shape: t >= 7.6 ? 'point' : 'mitt', bend: 1 };
    o.armF = { hand: [408, 1254], rotW: -1.3, bend: 1 };
  } else if (!hero) {
    const ax = [Math.sin(pen.rot), -Math.cos(pen.rot)];
    o.armN = { hand: [pen.tip[0] + ax[0] * 30 - 6, pen.tip[1] + ax[1] * 30 - 4], rotW: 0.35, shape: 'fist', grip: true, bend: 1 };
    const u = EASE.io(clamp((t - 7.9) / 0.2)); o.armF = { hand: [lerp(408, 366, u), lerp(1254, 1268, u)], rotW: lerp(-1.3, -1.0, u), bend: 1 };
  } else { // both hands under the bottom corners of the box, arms up either side of his head
    const hb = heroBox(t);
    o.armN = { hand: boxPt(hb, -84, 12), rotW: 3.14 + hb.rot - 0.12, shape: 'fist', grip: true, bend: -1 };
    o.armF = { hand: boxPt(hb, 92, 12), rotW: 3.14 + hb.rot + 0.12, shape: 'fist', grip: true, bend: 1 };
  }
  return o;
}

// ================================================================ B: the short one in the striped shirt (right, faces left)
const B_ = {
  hip: tr([[0, [748, 1438]], [C2 - 0.001, [748, 1438]], [C2, [742, 1316], 's'], [C2 + 0.2, [742, 1302], 'o'], [20, [742, 1302]]]),
  spine: tr([[0, 0.16], [2.08, 0.16], [2.28, 0.22], [2.46, 0.05, 'o'], [3.0, 0.07], [3.28, 0.22], [C1, 0.2, 's'], [3.93, 0.2], [4.0, 0.09, 'o'], [4.25, 0.17], [4.43, 0.17], [4.5, 0.13], [4.8, -0.15], [4.98, -0.11], [7.62, -0.11], [7.74, 0.12, 'o'], [7.96, 0.12], [8.3, 0.34], [9.05, 0.34], [9.13, 0.38], [9.25, 0.2, 'o'], [C2 - 0.001, 0.2], [C2, 0.02, 's'], [C2 + 0.22, 0.1, 'o'], [20, 0.09]]),
  head: tr([[0, 0.22], [1.6, 0.22], [1.76, 0.3], [2.0, 0.22], [2.28, 0.3], [2.46, -0.14, 'o'], [3.0, -0.1], [3.28, 0.3], [C1, -0.08, 's'], [3.5, 0.12], [3.64, -0.12], [3.93, 0.12], [4.0, -0.08, 'o'], [4.2, -0.14], [4.5, 0.1], [4.82, -0.36], [5.0, -0.3], [5.62, -0.3], [5.8, -0.04], [6.2, -0.04], [6.42, -0.22], [6.74, -0.22], [6.9, 0.02], [7.62, 0.04], [7.74, -0.04, 'o'], [7.96, 0], [8.3, 0.22], [8.72, 0.22], [8.82, 0.06], [8.94, 0.06], [9.03, 0.22], [9.13, 0.27], [9.25, -0.06, 'o'], [C2 - 0.001, -0.06], [C2, -0.2, 's'], [10.6, -0.2], [10.8, -0.08], [11.32, -0.08], [11.56, 0], [12.18, 0], [12.38, -0.18], [20, -0.18]]),
  nod: tr([[0, 0.5], [2.28, 0.5], [2.46, -0.6], [3.0, -0.5], [3.28, 0.5], [C1, -0.5, 's'], [3.5, 0.3], [3.64, -0.5], [3.93, 0.4], [4.2, -0.5], [4.43, 0.4], [4.82, -0.5], [5.62, -0.5], [5.8, 0], [6.2, 0], [6.42, -0.4], [6.74, -0.4], [6.9, 0.1], [7.62, 0.1], [7.74, 0], [7.96, 0], [8.3, 0.5], [8.72, 0.5], [8.82, 0], [8.94, 0], [9.03, 0.5], [9.25, 0], [C2, -0.6, 's'], [10.6, -0.6], [10.8, -0.3], [11.32, -0.3], [11.56, 0], [20, 0]]),
  turn: tr([[0, 0], [11.3, 0], [11.56, -0.75], [12.18, -0.75], [12.38, -0.25], [20, -0.25]]),
  lid: tr([[0, 0.3], [2.44, 0.3], [2.46, 0.04, 's'], [3.06, 0.04], [3.2, 0.42], [C1, 0.06, 's'], [3.93, 0.06], [3.95, 1, 's'], [4.03, 0.1, 's'], [4.43, 0.1], [4.45, 1, 's'], [5.66, 1], [5.68, 0.6, 's'], [6.2, 0.6], [6.24, 1, 's'], [6.8, 1], [6.82, 0.55, 's'], [7.16, 0.55], [7.2, 1, 's'], [7.62, 1], [7.64, 0, 's'], [7.96, 0.12], [8.3, 0.3], [9.18, 0.3], [9.2, 0, 's'], [C2, 0.04, 's'], [20, 0.04]]),
  eyeS: tr([[0, 1], [7.63, 1], [7.64, 1.14, 's'], [7.96, 1.04], [8.3, 1], [9.19, 1], [9.2, 1.22, 's'], [C2, 1.12, 's'], [20, 1.08]]),
  low: tr([[0, 0], [8.2, 0], [8.3, 0.14], [9.18, 0.14], [9.2, 0, 's'], [11.3, 0.08], [11.56, 0.22], [20, 0.22]]),
  brow0: tr([[0, [-2, -0.25]], [2.44, [-2, -0.25]], [2.46, [-7, -0.1], 's'], [3.06, [-6, -0.14]], [3.24, [1, -0.42]], [C1, [-5, -0.36], 's'], [4.5, [2, -0.44]], [7.62, [2, -0.44]], [7.64, [-9, -0.05], 's'], [7.96, [-6, -0.05]], [8.3, [-9, -0.24]], [9.18, [-9, -0.24]], [9.2, [-12, 0], 's'], [C2, [-9, -0.06], 's'], [20, [-8, -0.06]]]),
  brow1: tr([[0, [-2, -0.25]], [2.44, [-2, -0.25]], [2.46, [-7, -0.1], 's'], [3.06, [-6, -0.14]], [3.24, [1, -0.42]], [C1, [-5, -0.36], 's'], [4.5, [2, -0.44]], [7.62, [2, -0.44]], [7.64, [-9, -0.05], 's'], [7.96, [-6, -0.05]], [8.3, [4, 0.3]], [9.18, [4, 0.3]], [9.2, [-12, 0], 's'], [C2, [-9, -0.06], 's'], [20, [-8, -0.06]]]),
  mouth: tr([[0, 'flat'], [2.46, 'o'], [3.1, 'frown'], [C1, 'o'], [3.56, 'flat'], [3.98, 'o'], [4.5, 'frown'], [7.64, 'o'], [8.24, 'smirk'], [9.2, 'grin'], [C2, 'oh'], [10.0, 'grin'], [20, 'grin']]),
  feetN: tr([[0, [604, 1576]], [C2 - 0.001, [604, 1576]], [C2, [708, 1576], 's'], [20, [708, 1576]]]),
  feetF: tr([[0, [556, 1572]], [C2 - 0.001, [556, 1572]], [C2, [668, 1573], 's'], [20, [668, 1573]]]),
};
function lookB(t) {
  if (t < 2.96) { const w = wallet(t); return [w.x, w.y]; } if (t < 3.12) return [606, 1262]; if (t < C1) return [600, 1300];
  if (t < 3.56) return letterPos(0, t); if (t < 3.64) return [494, 1287]; if (t < 4.0) return letterPos(1, t); if (t < 4.1) return [598, 1289]; if (t < 4.46) return letterPos(2, t);
  if (t < 5.68) return null; if (t < 6.24) return TV; if (t < 6.82) return null; if (t < 7.2) return 'A'; if (t < 7.64) return null;
  if (t < 7.96) return 'A'; if (t < 8.74) return [PAD.x, PAD.y]; if (t < 8.95) return 'A'; if (t < 9.2) return [PAD.x, PAD.y]; if (t < C2) return 'A';
  if (t < 10.6) return tagPos(t); if (t < 11.3) return 'box'; if (t < 12.2) return null; return 'A';
}
export function poseB(t, world) {
  const br = 0.012 * Math.sin(t * 1.6 + 1.3), hero = t >= C2, wl = wallet(t);
  const o = { hip: hipB(t), spine: B_.spine(t) + br, head: B_.head(t) - br * 0.6, nod: B_.nod(t), turn: B_.turn(t), lid: Math.max(B_.lid(t), blink(t, [1.2, 8.56, 10.3, 11.98, 13.0])), eyeS: B_.eyeS(t), low: B_.low(t), mouth: B_.mouth(t),
    brow0: B_.brow0(t), brow1: B_.brow1(t), legN: { foot: B_.feetN(t), bend: -1 }, legF: { foot: B_.feetF(t), bend: -1 } };
  let L = lookB(t); if (L === 'A') L = world.faceA; if (L === 'box') { const hb = heroBox(t); L = [hb.x, hb.y - 150]; }
  if (L) o.look = [L[0], L[1], 1]; else if (hero) o.eye = [-0.15, 0.05];
  if (t >= 8.24 && t < 9.2) o.mouthRot = 0.25;
  const R = (x) => B_.spine(x) + B_.head(x); o.tuft = clamp(1.6 * (R(t - 0.07) - R(t)) + 0.8 * (R(t - 0.14) - R(t - 0.07)), -0.4, 0.4);
  if (t < 4.14) { // the wallet
    const fl = EASE.io(clamp((t - 2.28) / 0.2));
    o.armN = { hand: [wl.x + 4, wl.y + 16 * wl.sq], rotW: 3.14 - 0.2, shape: 'fist', grip: true, bend: 1 };
    o.armF = { hand: [lerp(wl.x - 30, 590, fl), lerp(wl.y + 10, 1258, fl)], rotW: lerp(2.6, 1.3, fl), bend: 1 };
  } else if (t < 7.64) { // he gives up: falls back in his chair, one arm hanging
    const u = EASE.io(clamp((t - 4.5) / 0.4)), w = Math.max(0, t - 4.9), sw = 7 * Math.exp(-w * 3) * Math.sin(w * 9);
    o.armN = { hand: [lerp(614, 716, u) + sw, lerp(1262, 1322, Math.pow(u, 1.6)) - 3 * Math.abs(sw)], rotW: lerp(1.4, 1.1, u), bend: 1 };
    o.armF = { hand: [lerp(590, 630, u), lerp(1258, 1263, u)], rotW: 1.35, bend: 1 };
  } else if (t < 8.1) { const u = EASE.o(clamp((t - 7.64) / 0.14)); o.armN = { hand: [lerp(716, 606, u), lerp(1322, 1254, u) - 30 * Math.sin(u * Math.PI)], rotW: lerp(1.1, 1.4, u), bend: 1 }; o.armF = { hand: [lerp(630, 584, u), 1258], rotW: 1.3, bend: 1 }; }
  else if (t < 9.2) { const u = EASE.io(clamp((t - 8.1) / 0.2)); o.armN = { headRel: [lerp(-30, 38, u), lerp(110, 6, u)], rotW: lerp(1.4, 2.5, u), shape: 'fist', bend: 1 }; o.armF = { hand: [580, 1260], rotW: 1.3, bend: 1 }; }
  else if (!hero) { const u = EASE.b(clamp((t - 9.2) / 0.14)); o.armN = { hand: [lerp(640, 566, u), lerp(1200, 1238, u)], rotW: 1.45, shape: 'point', bend: 1 }; o.armF = { hand: [lerp(580, 604, u), lerp(1260, 1256, u)], rotW: 1.3, bend: 1 }; } // he gets it: jabs a finger at the sketch
  else { // one hand pats his own box, the other fist goes up
    const w = t - C2, u = EASE.b(clamp(w / 0.3)), pump = Math.exp(-Math.max(0, w - 0.9) * 2.2) * Math.max(0, Math.sin((w - 0.9) * 9)) * (w > 0.9 ? 1 : 0), bob = 3 * Math.sin(w * 2.4);
    o.armN = { hand: [lerp(776, 758, u), lerp(1150, 972, u) + bob + 16 * pump], rotW: 3.14 + 0.1 * (1 - u), shape: 'fist', grip: true, bend: -1 };
    const pat = 5 * Math.max(0, Math.sin(w * 7)) * Math.exp(-w * 0.9); o.armF = { hand: [622 + pat, 1108], rotW: 1.75, shape: 'mitt', bend: 1 };
  }
  return o;
}

// ================================================================ camera (on ones): centre (stage px at the puppet plane), zoom, focus depth
const expl = (a, b, u) => a * Math.pow(b / a, u);
export function camera(i) {
  const t = i / FPS;
  if (i < CUT1) { // S1: the TV says 2008; pull back to find two founders at a kitchen table (opens low enough that B's hands and wallet sit above the caption band)
    const u = EASE.io(clamp((t - 0.8) / 1.55)), dr = (t - 2.35) > 0 ? (t - 2.35) : 0;
    return { x: lerp(524, 550, u), y: lerp(1142, 1058, u) + dr * 3, zoom: expl(2.3, 1.13, u) * (1 + 0.012 * dr), focus: lerp(-120, 0, EASE.io(clamp((t - 0.95) / 1.1))), shot: 0 };
  }
  if (i < CUT2) { // S2: two-shot; the letters land; a slow push in as the idea arrives
    const u = EASE.io(clamp((t - 4.6) / 3.2)), k = smooth(C1, C2, t);
    const sh = thump(t) * 3.2;
    return { x: lerp(546, 536, u), y: lerp(1104, 1118, u) + sh, zoom: lerp(1.4, 1.5, u) * (1 + 0.008 * k), focus: 0, shot: 1 };
  }
  const w = t - C2, u = EASE.o(clamp(w / 4.4)); // S3: the poster
  return { x: 530, y: lerp(1004, 998, u), zoom: lerp(1.12, 1.165, u), focus: 0, shot: 2 };
}
// ================================================================ light (on ones)
export function lights(t) {
  const idea = smooth(7.58, 7.72, t), hero = t >= C2 ? 1 : 0, low = smooth(4.4, 5.0, t) * (1 - smooth(5.6, 7.0, t));
  return { lamp: (1 - 0.2 * low) * (1 + 0.34 * idea * (1 + 0.35 * Math.exp(-(Math.max(0, t - 7.6)) * 5))) * (1 + 0.0 * hero) * (1 + 0.012 * noise1(t * 11, 2)),
    key: 1 - 0.1 * low + 0.1 * hero, amb: 1 + 0.12 * hero, warm: 0.3 * idea + 0.3 * hero, expo: (1 - 0.06 * low) * (1 + 0.05 * hero) };
}
export function lampSway(t) { const w = t - (C2 + 0.12); return 0.011 * Math.sin(t * 1.7) + 0.005 * Math.sin(t * 2.9 + 1) + (w > 0 ? 0.03 * Math.exp(-w * 0.6) * Math.sin(w * 3.4) : 0); }
export const tvMode = (t) => (t < 5.5 ? 0 : 1);
