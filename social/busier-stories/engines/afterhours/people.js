// people.js: simple, warm, generic flat figures. A figure is a seeded look (skin, hair style and colour, clothes)
// and a pose. Limbs are thick round-capped strokes on a small skeleton, so poses are cheap and consistent.
// figure(look, { x, y, scale, flip, pose, t, phase, glow })   origin = between the feet, figure about 560 tall.
// sleeper(look, { x, y, scale, t })                           lying in bed, head on the pillow (for asleep).
import { c, TAU, lerp, rng, mix, rgba, shade, circle, ellipse, rr, glow, softShadow, wob } from './core.js';

export const SKIN = ['#f5d3b8', '#ebbd98', '#d9a077', '#bf845a', '#9a6342', '#74462d', '#5a3522'];
export const HAIR = ['#1b1411', '#2c1d16', '#46291c', '#6e4325', '#a8723d', '#d2a865', '#9b9aa2', '#3a2a40'];
export const HAIR_STYLES = ['short', 'bob', 'bun', 'long', 'curly', 'ponytail', 'buzz', 'scarf', 'waves', 'patchy'];
export const TOPS = ['#d9624a', '#3f8a96', '#e2ad4b', '#7262d4', '#2f9270', '#cf5f8d', '#3d64b5', '#efe7d8', '#e07f3e', '#5b8f4e'];
export const BOTTOMS = ['#2a3150', '#3d2e29', '#4a5262', '#203049', '#6a4a3a', '#2f3b33'];

// a look from a seed; any field may be overridden in the plan's cast entry
export function makeLook(o = {}) {
  const r = rng((o.seed || 1) * 7 + 3);
  const look = {
    skin: SKIN[Math.floor(r() * SKIN.length)],
    hairCol: HAIR[Math.floor(r() * 6)],
    hair: HAIR_STYLES[Math.floor(r() * HAIR_STYLES.length)],
    top: TOPS[Math.floor(r() * TOPS.length)],
    bottom: BOTTOMS[Math.floor(r() * BOTTOMS.length)],
    shoe: r() < 0.5 ? '#1c1a22' : '#efe9de',
    build: 0.92 + r() * 0.2,
    height: 0.95 + r() * 0.1,
    scarf: TOPS[Math.floor(r() * TOPS.length)],
    apron: null,
  };
  if (typeof o.skin === 'number') o = Object.assign({}, o, { skin: SKIN[o.skin] });
  if (typeof o.hairCol === 'number') o = Object.assign({}, o, { hairCol: HAIR[o.hairCol] });
  Object.assign(look, o);
  if (!HAIR_STYLES.includes(look.hair)) throw new Error(`unknown hair style: ${look.hair}`);
  return look;
}

// joint targets per pose, relative to the shoulder of each arm (b = back arm, f = front arm); y up is negative
const POSES = {
  stand: { b: [[-6, 80], [-4, 170]], f: [[8, 80], [10, 170]], head: 0, lean: 0, legs: 'stand' },
  phone: { b: [[-8, 82], [-2, 170]], f: [[34, 78], [-14, 88]], head: 0.18, lean: 0.02, legs: 'stand', phone: 'f' },
  typing: { b: [[6, 84], [52, 92]], f: [[30, 80], [-10, 90]], head: 0.22, lean: 0.03, legs: 'stand', phone: 'f', two: true },
  call: { b: [[-8, 82], [-2, 170]], f: [[64, 20], [8, -68]], head: -0.08, lean: -0.01, legs: 'stand', phone: 'ear' },
  startled: { b: [[-58, 0], [-74, -92]], f: [[58, 0], [74, -92]], head: -0.1, lean: -0.04, legs: 'wide', mouth: 'o' },
  working: { b: [[30, 74], [96, 92]], f: [[44, 70], [118, 70]], head: 0.2, lean: 0.06, legs: 'stand' },
  walk: { b: [[-6, 82], [-4, 170]], f: [[8, 82], [10, 170]], head: 0, lean: 0.03, legs: 'walk' },
  point: { b: [[-6, 80], [-4, 170]], f: [[70, 34], [140, 6]], head: -0.05, lean: 0, legs: 'stand' },
  sit: { b: [[6, 84], [52, 92]], f: [[30, 80], [-10, 90]], head: 0.22, lean: 0.03, legs: 'none', phone: 'f', two: true },
  rest: { b: [[-44, 70], [-84, 168]], f: [[44, 70], [84, 168]], head: -0.1, lean: -0.05, legs: 'none' },
  cut: { b: [[-8, 82], [-2, 170]], f: [[78, 14], [22, -92]], head: 0.06, lean: 0, legs: 'stand' }, // cutting your own hair (look `tool: "scissors"`)
  cello: { b: [[-66, 26], [22, -8]], f: [[64, 76], [104, 116]], head: 0.1, lean: 0, legs: 'none' }, // seated, playing (place `stage`)
  back: { b: [[-6, 80], [-4, 170]], f: [[8, 80], [10, 170]], head: 0, lean: 0, legs: 'stand', back: true },
  cheer: { b: [[-40, 50], [-30, -40]], f: [[60, 10], [70, -90]], head: -0.12, lean: -0.02, legs: 'stand' },
};
export const POSE_NAMES = Object.keys(POSES);

function limb(x0, y0, x1, y1, x2, y2, w, col) {
  c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo(x1, y1, x2, y2);
  c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.lineJoin = 'round'; c.stroke();
}

const line2 = (a, b, x, y, col, w) => { c.beginPath(); c.moveTo(a, b); c.lineTo(x, y); c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.stroke(); };

function hairBack(L, hx, hy, R) {
  c.fillStyle = L.hairCol;
  if (L.hair === 'long' || L.hair === 'waves') {
    c.beginPath();
    c.moveTo(hx - R * 1.05, hy - R * 0.2);
    c.quadraticCurveTo(hx - R * 1.35, hy + R * 1.4, hx - R * 0.9, hy + R * 2.1);
    c.lineTo(hx + R * 0.95, hy + R * 2.1);
    c.quadraticCurveTo(hx + R * 1.35, hy + R * 1.3, hx + R * 1.05, hy - R * 0.2);
    c.closePath(); c.fill();
  } else if (L.hair === 'ponytail') {
    c.beginPath();
    c.moveTo(hx - R * 0.8, hy - R * 0.5);
    c.quadraticCurveTo(hx - R * 1.9, hy + R * 0.2, hx - R * 1.35, hy + R * 1.6);
    c.quadraticCurveTo(hx - R * 1.0, hy + R * 0.6, hx - R * 0.4, hy - R * 0.2);
    c.closePath(); c.fill();
  } else if (L.hair === 'bob') {
    rr(hx - R * 1.12, hy - R * 0.6, R * 2.24, R * 1.75, R * 0.5); c.fill();
  } else if (L.hair === 'scarf') {
    c.fillStyle = L.scarf;
    c.beginPath();
    c.moveTo(hx - R * 1.2, hy);
    c.arc(hx, hy - R * 0.05, R * 1.2, Math.PI, 0);
    c.quadraticCurveTo(hx + R * 1.5, hy + R * 1.5, hx + R * 1.1, hy + R * 2.2);
    c.lineTo(hx - R * 1.1, hy + R * 2.2);
    c.quadraticCurveTo(hx - R * 1.5, hy + R * 1.5, hx - R * 1.2, hy);
    c.fill();
  }
}
function hairFront(L, hx, hy, R, turn) {
  c.fillStyle = L.hairCol;
  const s = L.hair;
  if (s === 'scarf') {
    c.fillStyle = shade(L.scarf, -0.12);
    c.beginPath(); c.arc(hx, hy - R * 0.05, R * 1.2, Math.PI * 1.05, Math.PI * 1.95); c.arc(hx + turn * 0.4, hy + R * 0.05, R * 0.98, Math.PI * 1.95, Math.PI * 1.05, true); c.fill();
    return;
  }
  if (s === 'patchy') {
    // a haircut that went wrong: long tufts on one side, bare steps on the other (set 16)
    c.fillStyle = rgba(L.hairCol, 0.45); c.beginPath(); c.arc(hx, hy, R * 1.02, Math.PI * 1.05, Math.PI * 1.95); c.quadraticCurveTo(hx, hy - R * 0.5, hx - R * 0.98, hy - R * 0.2); c.fill();
    c.fillStyle = L.hairCol; c.beginPath(); c.arc(hx, hy, R * 1.1, Math.PI * 1.0, Math.PI * 1.52); c.lineTo(hx + R * 0.04, hy - R * 0.62); c.lineTo(hx - R * 0.2, hy - R * 0.44); c.lineTo(hx - R * 0.34, hy - R * 0.66); c.lineTo(hx - R * 0.62, hy - R * 0.2); c.lineTo(hx - R * 1.06, hy + R * 0.3); c.closePath(); c.fill();
    for (const [a, r] of [[1.12, 0.26], [1.26, 0.32], [1.4, 0.24]]) circle(hx + Math.cos(a * Math.PI) * R * 1.06, hy + Math.sin(a * Math.PI) * R * 1.06, R * r, L.hairCol);
    for (const [a, w] of [[1.62, 0.09], [1.76, 0.06], [1.86, 0.1]]) { c.beginPath(); c.arc(hx, hy, R * 1.12, Math.PI * a, Math.PI * (a + w)); c.arc(hx, hy, R * 0.8, Math.PI * (a + w), Math.PI * a, true); c.closePath(); c.fill(); }
    return;
  }
  if (s === 'buzz') {
    c.fillStyle = rgba(L.hairCol, 0.85);
    c.beginPath(); c.arc(hx, hy, R * 1.02, Math.PI * 1.08, Math.PI * 1.92); c.quadraticCurveTo(hx, hy - R * 0.55, hx - R * 0.98, hy - R * 0.25); c.fill();
    return;
  }
  // cap with a side-swept fringe
  c.beginPath();
  c.arc(hx, hy, R * 1.06, Math.PI * 1.0, Math.PI * 2.0);
  c.quadraticCurveTo(hx + R * 0.7 + turn, hy - R * 0.2, hx + R * 0.1 + turn, hy - R * 0.45);
  c.quadraticCurveTo(hx - R * 0.6, hy - R * 0.25, hx - R * 1.06, hy + R * 0.25);
  c.closePath(); c.fill();
  if (s === 'bun') circle(hx - R * 0.15, hy - R * 1.12, R * 0.48, L.hairCol);
  if (s === 'curly') {
    for (let k = 0; k < 9; k++) {
      const a = Math.PI * (0.95 + k * 0.135);
      circle(hx + Math.cos(a) * R * 1.02, hy + Math.sin(a) * R * 1.0, R * 0.36, L.hairCol);
    }
  }
  if (s === 'waves' || s === 'long') {
    c.beginPath(); c.moveTo(hx + R * 0.9, hy - R * 0.4); c.quadraticCurveTo(hx + R * 1.25, hy + R * 0.6, hx + R * 0.95, hy + R * 1.3);
    c.lineTo(hx + R * 0.75, hy + R * 0.3); c.closePath(); c.fill();
  }
  if (s === 'bob') {
    c.beginPath(); c.moveTo(hx + R * 0.85, hy - R * 0.5); c.lineTo(hx + R * 1.12, hy + R * 1.1); c.lineTo(hx + R * 0.72, hy + R * 1.1); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(hx - R * 0.85, hy - R * 0.5); c.lineTo(hx - R * 1.12, hy + R * 1.1); c.lineTo(hx - R * 0.72, hy + R * 1.1); c.closePath(); c.fill();
  }
}

function face(L, hx, hy, R, turn, o) {
  const eyeY = hy + R * 0.08, ex = hx + turn;
  const dark = '#22160f';
  if (o.eyes === 'closed') {
    c.strokeStyle = dark; c.lineWidth = 3.4; c.lineCap = 'round';
    for (const dx of [-R * 0.34, R * 0.34]) { c.beginPath(); c.arc(ex + dx, eyeY - 2, R * 0.13, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke(); }
  } else {
    const blink = o.blink ? 0.25 : 1;
    for (const dx of [-R * 0.34, R * 0.34]) ellipse(ex + dx, eyeY, R * 0.085, R * 0.11 * blink, dark);
  }
  // cheeks
  ellipse(ex - R * 0.56, eyeY + R * 0.34, R * 0.17, R * 0.1, rgba('#ff6b5b', 0.22));
  ellipse(ex + R * 0.56, eyeY + R * 0.34, R * 0.17, R * 0.1, rgba('#ff6b5b', 0.22));
  // nose and mouth
  c.strokeStyle = shade(L.skin, -0.3); c.lineWidth = 3; c.lineCap = 'round';
  c.beginPath(); c.moveTo(ex + R * 0.04, eyeY + R * 0.18); c.quadraticCurveTo(ex + R * 0.16, eyeY + R * 0.34, ex + R * 0.02, eyeY + R * 0.38); c.stroke();
  if (o.mouth === 'o') ellipse(ex + R * 0.02, eyeY + R * 0.62, R * 0.11, R * 0.14, '#5a2a24');
  else if (o.mouth !== 'none') {
    c.strokeStyle = '#6b3028'; c.lineWidth = 3.2;
    c.beginPath(); c.arc(ex + R * 0.02, eyeY + R * 0.42, R * 0.2, 0.2 * Math.PI, 0.8 * Math.PI); c.stroke();
  }
}

function head(L, hx, hy, R, turn, o, back) {
  hairBack(L, hx, hy, R);
  // ear
  circle(hx - R * 0.92 + turn * 0.2, hy + R * 0.12, R * 0.2, shade(L.skin, -0.08));
  ellipse(hx, hy, R, R * 1.06, L.skin);
  if (back) { c.fillStyle = L.hairCol; ellipse(hx, hy - R * 0.06, R * 1.04, R * 1.04, L.hairCol); if (L.hair === 'scarf') ellipse(hx, hy - R * 0.06, R * 1.12, R * 1.12, L.scarf); return; }
  // jaw shading for form
  c.save(); c.beginPath(); c.ellipse(hx, hy, R, R * 1.06, 0, 0, TAU); c.clip();
  ellipse(hx - R * 0.9, hy + R * 0.2, R * 0.55, R * 1.2, rgba('#3a1a10', 0.1));
  c.restore();
  face(L, hx, hy, R, turn, o);
  hairFront(L, hx, hy, R, turn);
  if (L.hat) { // a knitted hat (set 16)
    c.fillStyle = L.hat; c.beginPath(); c.arc(hx, hy - R * 0.2, R * 1.12, Math.PI, 0); c.closePath(); c.fill(); circle(hx, hy - R * 1.36, R * 0.24, shade(L.hat, 0.25));
    rr(hx - R * 1.18, hy - R * 0.5, R * 2.36, R * 0.42, 12); c.fillStyle = shade(L.hat, -0.16); c.fill(); c.strokeStyle = rgba('#ffffff', 0.18); c.lineWidth = 4; for (let k = -4; k <= 4; k++) { c.beginPath(); c.moveTo(hx + k * R * 0.24, hy - R * 0.46); c.lineTo(hx + k * R * 0.24, hy - R * 0.14); c.stroke(); }
  }
}

function phoneProp(x, y, ang, glowOn, t) {
  c.save(); c.translate(x, y); c.rotate(ang);
  rr(-17, -30, 34, 60, 7); c.fillStyle = '#16151d'; c.fill();
  rr(-13.5, -26, 27, 52, 5); c.fillStyle = glowOn ? '#cfe6ff' : '#2d3448'; c.fill();
  c.restore();
  if (glowOn) { glow(x, y - 60, 260, '#9fd0ff', 0.4); glow(x, y, 90, '#e6f3ff', 0.35); }
}

// the figure, facing right by default (flip:-1 faces left)
export function figure(L, o) {
  const pose = POSES[o.pose || 'stand'];
  if (!pose) throw new Error(`unknown pose: ${o.pose}`);
  const t = o.t || 0, ph = o.phase || 0;
  const s = (o.scale || 1) * L.height, flip = o.flip || 1;
  c.save(); c.translate(o.x, o.y); c.scale(s * flip, s);
  if (o.shadow !== false && pose.legs !== 'none') softShadow(0, 4, 120 * L.build, 22, 0.32);
  const bw = L.build, breathe = Math.sin(t * 1.7 + ph) * 2.2;
  const hipY = -250, shY = -432 + breathe, lean = pose.lean * 300;
  const hx0 = lean * 0.5;
  // legs
  const legW = 44 * bw, trou = L.bottom;
  const leg = (sx, kneeX, footX, footY) => {
    limb(sx, hipY, kneeX, -128, footX, -24 + footY, legW, trou);
    rr(footX - 18, -34 + footY, 58, 32, 14); c.fillStyle = L.shoe; c.fill();
  };
  if (pose.legs === 'walk') {
    const w = Math.sin((t + ph) * 7.2), w2 = Math.max(0, Math.cos((t + ph) * 7.2));
    leg(-14, -14 - w * 40, -10 - w * 70, -Math.max(0, w) * 0 - w2 * 0);
    leg(14, 14 + w * 40, 10 + w * 70, 0);
  } else if (pose.legs === 'wide') {
    leg(-18, -40, -58, 0); leg(18, 40, 58, 0);
  } else if (pose.legs === 'stand') {
    leg(-20, -24, -26, 0); leg(20, 22, 22, 0);
  }
  // arms (shoulders)
  const sw = 62 * bw, armW = 32 * bw;
  const swingA = pose.legs === 'walk' ? Math.sin((t + ph) * 7.2) * 34 : 0;
  const workA = o.pose === 'working' ? Math.sin((t + ph) * 9) * 14 : 0;
  const sb = [hx0 - sw * 0.82, shY + 12], sf = [hx0 + sw * 0.82, shY + 12];
  const armPts = (sh, def, k) => {
    const [e, h] = def;
    const sx = k === 'b' ? -swingA : swingA;
    return [sh[0], sh[1], sh[0] + e[0] + sx * 0.5, sh[1] + e[1], sh[0] + h[0] + sx + (k === 'f' ? workA : -workA * 0.7), sh[1] + h[1] + (k === 'f' ? -Math.abs(workA) * 0.4 : 0)];
  };
  const A = armPts(sb, pose.b, 'b'), B = armPts(sf, pose.f, 'f');
  const sleeveB = shade(L.top, -0.18);
  if (!pose.back) {
    limb(A[0], A[1], A[2], A[3], A[4], A[5], armW, sleeveB);
    circle(A[4], A[5], armW * 0.62, shade(L.skin, -0.1));
  }
  // a floor-length gown (`gown: true` in the look): the skirt covers the legs; seated it is wider and shorter
  if (L.gown) { const sit = o.pose === 'cello', hem = sit ? -10 : -12, wd = sit ? 176 : 128; c.fillStyle = shade(L.top, -0.06); c.beginPath(); c.moveTo(-50 * bw, hipY - 20); c.lineTo(50 * bw, hipY - 20); c.quadraticCurveTo(wd * (sit ? 1.05 : 0.7), hipY + (sit ? 40 : 110), wd, hem); c.quadraticCurveTo(0, hem + 26, -wd, hem); c.quadraticCurveTo(-wd * (sit ? 1.05 : 0.7), hipY + (sit ? 40 : 110), -50 * bw, hipY - 20); c.fill(); c.strokeStyle = rgba('#ffffff', 0.12); c.lineWidth = 7; for (const k of [-0.45, 0.1, 0.55]) { c.beginPath(); c.moveTo(k * 50, hipY + 20); c.quadraticCurveTo(k * wd * 0.7, hipY + 120, k * wd, hem - 4); c.stroke(); } }
  // torso
  c.fillStyle = L.top;
  c.beginPath();
  c.moveTo(hx0 - sw, shY + 22);
  c.quadraticCurveTo(hx0 - sw, shY - 6, hx0 - sw + 28, shY - 8);
  c.lineTo(hx0 + sw - 28, shY - 8);
  c.quadraticCurveTo(hx0 + sw, shY - 6, hx0 + sw, shY + 22);
  c.lineTo(52 * bw, hipY + 18);
  c.quadraticCurveTo(0, hipY + 30, -52 * bw, hipY + 18);
  c.closePath(); c.fill();
  // torso light and shade (flat editorial form)
  c.save(); c.clip();
  c.fillStyle = rgba('#000000', 0.12); c.fillRect(hx0 - sw - 10, shY - 20, sw * 0.7, 240);
  c.fillStyle = rgba('#ffffff', 0.08); c.fillRect(hx0 + sw * 0.35, shY - 20, sw, 240);
  if (L.zip && pose.back) { // the zipper down the back of a gown: 'closed', or 'open' with the back showing
    const zx = hx0; if (L.zip === 'open') { c.fillStyle = L.skin; c.beginPath(); c.moveTo(zx - 34, shY - 12); c.quadraticCurveTo(zx - 20, shY + 90, zx, shY + 176); c.quadraticCurveTo(zx + 20, shY + 90, zx + 34, shY - 12); c.fill(); c.setLineDash([5, 5]); c.strokeStyle = '#f2e6c8'; c.lineWidth = 6; c.lineCap = 'butt'; for (const k of [-1, 1]) { c.beginPath(); c.moveTo(zx + k * 34, shY - 10); c.quadraticCurveTo(zx + k * 20, shY + 90, zx, shY + 176); c.stroke(); } c.setLineDash([]); rr(zx - 7, shY + 168, 14, 26, 5); c.fillStyle = '#f2e6c8'; c.fill(); }
    else { c.setLineDash([5, 4]); c.strokeStyle = '#f2e6c8'; c.lineWidth = 6; c.lineCap = 'butt'; c.beginPath(); c.moveTo(zx, shY - 8); c.lineTo(zx, shY + 190); c.stroke(); c.setLineDash([]); rr(zx - 7, shY - 6, 14, 28, 5); c.fillStyle = '#f2e6c8'; c.fill(); }
  }
  if (L.apron) { c.fillStyle = L.apron; rr(hx0 - sw * 0.62, shY + 60, sw * 1.24, 200, 18); c.fill(); }
  c.restore();
  // neck and head
  const nx = hx0 + 4;
  rr(nx - 17, shY - 40, 34, 44, 12); c.fillStyle = shade(L.skin, -0.12); c.fill();
  const R = 50, hy = shY - 88 + pose.head * 26, hx = nx + pose.head * 30 + 6;
  c.save(); c.translate(hx, hy); c.rotate(pose.head * 0.5 + wob(o.react || -1, 14, 5) * 0.08); c.translate(-hx, -hy);
  head(L, hx, hy, R, pose.back ? 0 : 9, { eyes: o.eyes, mouth: o.mouth || pose.mouth, blink: o.blink }, pose.back);
  c.restore();
  // front arm and hand
  if (!pose.back) {
    limb(B[0], B[1], B[2], B[3], B[4], B[5], armW, L.top);
    circle(B[4], B[5], armW * 0.64, L.skin);
  } else {
    limb(A[0], A[1], A[2], A[3], A[4], A[5], armW, sleeveB);
    limb(B[0], B[1], B[2], B[3], B[4], B[5], armW, sleeveB);
  }
  // phone
  if (pose.phone === 'f') phoneProp(B[4] + 6, B[5] - 26, -0.25, o.glow !== false, t);
  if (pose.phone === 'ear') phoneProp(B[4] + 4, B[5] + 8, 0.35, false, t);
  if (pose.two) circle(A[4], A[5], armW * 0.64, L.skin);
  if (L.tool === 'scissors' && o.pose === 'cut') { c.save(); c.translate(B[4] - 6, B[5] - 10); c.rotate(-1.2); const sn = 0.16 + 0.16 * Math.abs(Math.sin(t * 7)); for (const k of [-1, 1]) { c.save(); c.rotate(k * sn); line2(0, 0, 62, 0, '#dfe6ec', 9); circle(-22, k * 6, 13, '#d9483b'); circle(-22, k * 6, 6, L.skin); c.restore(); } c.restore(); }
  if (o.held) o.held(B[4], B[5]);
  c.restore();
}

// lying in bed: head on the pillow to the left, body under the blanket (the bed draws the blanket on top)
export function sleeper(L, o) {
  const s = o.scale || 1, t = o.t || 0;
  c.save(); c.translate(o.x, o.y); c.scale(s, s);
  const breathe = Math.sin(t * 1.2) * 3;
  c.save(); c.translate(0, 0); c.rotate(-1.35);
  head(L, 0, 0, 50, 7, { eyes: 'closed', mouth: 'none' }, false);
  c.restore();
  // shoulder lump under blanket handled by bed; small hand on pillow
  circle(52, 40 + breathe * 0.3, 18, L.skin);
  c.restore();
}
