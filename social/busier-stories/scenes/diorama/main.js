// SAVED BY CEREAL: one scene as an isometric toy diorama (three.js). 13.9 s, 30 fps, 1080x1920.
//
// SHOT PLAN: one continuous motivated camera. Word times come from cereal-scene/timeline.json.
//   0.00 to 1.5   starts tight on the TV (the year card, "2008." lands at 0.47) and pulls back and down into the room:
//                 the election is the world, then the two broke founders in it.
//   1.5 to 3.3    "Two founders are out of money": A holds his head in both hands; B opens his wallet (1.51), lifts it
//                 (2.28 anticipation), flips it over and shakes it (2.46 "out", 2.63 "of money"): nothing falls out, a puff of dust.
//   3.3 to 5.0    push in. Letters marked NO shoot out of the mail slot and land on the table on "Every" (3.42),
//                 "investor" (3.80) and "no." (4.50); each makes both flinch; the lamp dims; A sinks, B falls back in his chair.
//   5.0 to 9.5    "So, in the middle of a presidential election": the TV cuts to the stage (5.15), A lifts his head, eyes lead
//                 (5.9), then head. TV, plain box, TV, plain box (7.0 to 7.55). 7.62 "they": the idea lands (spark, lamp flare,
//                 he pops upright). 7.84 "design": pencil in hand, he sketches fast on the pad; B leans in, chin on fist, one brow
//                 up, then gets it (9.2). The camera orbits and pushes in on the sketch.
//   9.5 to 13.9   "Forty dollars a box": a time jump. The finished boxes pop in (OBAMA O's thrust overhead by A, CAP'N McCAIN'S
//                 on the table under B's hand), the $40 tag swings in on the word. Orbit ends on the hero close-up, held alive.
import * as THREE from 'three';
import { PAL, V3, DEG, canvas, ctex, clamp, lerp, sstep, E, key, kick, bump, wob, rng } from './kit.js';
import { Toy, faceDefaults } from './toy.js';
import { buildSet, drawPad, TABLE, SLOT, TVPOS } from './set.js';

const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = +(q.get('h') || 1920), FPS = 30, DUR = 13.9;
const cv = document.createElement('canvas'); cv.width = W; cv.height = H; document.body.appendChild(cv);
await Promise.all(['400 40px "Bangers"', '400 40px "Bebas Neue"', '700 40px "Oswald"'].map((f) => document.fonts.load(f)));
await document.fonts.ready;

const renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
scene.background = ctex(canvas(270, 480, (g, w, h) => { const r = g.createRadialGradient(w * 0.46, h * 0.44, 20, w * 0.46, h * 0.44, h * 0.72); r.addColorStop(0, '#5450a6'); r.addColorStop(0.55, '#3a3780'); r.addColorStop(1, '#232150'); g.fillStyle = r; g.fillRect(0, 0, w, h); }));
const camera = new THREE.PerspectiveCamera(12, W / H, 5, 200);

const hemi = new THREE.HemisphereLight(0x9aa0f0, 0x6a5078, 1.25); scene.add(hemi);
const keyL = new THREE.DirectionalLight(0xfff2e0, 1.5); keyL.position.set(4.5, 9, 7); keyL.target.position.set(0, 1, 0); scene.add(keyL, keyL.target);
keyL.castShadow = true; keyL.shadow.mapSize.set(1536, 1536); Object.assign(keyL.shadow.camera, { left: -5, right: 5, top: 5.5, bottom: -3.5, near: 1, far: 30 }); keyL.shadow.bias = -0.0004; keyL.shadow.normalBias = 0.03; keyL.shadow.radius = 5;
const rimL = new THREE.DirectionalLight(0x8f9cff, 0.9); rimL.position.set(-6, 5, -4); scene.add(rimL);
const lampL = new THREE.SpotLight(0xffc680, 46, 9, 1.0, 0.9, 1.7); lampL.castShadow = true; lampL.shadow.mapSize.set(1024, 1024); lampL.shadow.bias = -0.0006; lampL.shadow.normalBias = 0.03; lampL.shadow.radius = 6; lampL.shadow.camera.near = 0.3; lampL.shadow.camera.far = 8; scene.add(lampL, lampL.target);

const S = buildSet(scene);
const A = new Toy(scene, { top: PAL.coral, topDeep: PAL.coralDeep, legs: PAL.night, shoe: PAL.cream, skin: PAL.skin, hair: PAL.hairA, hairStyle: 'swoop', hoodie: true, bodyR: 0.3, bodyL: 0.42, headR: 0.43, armR: 0.095, handR: 0.125, upper: 0.37, lower: 0.36, legR: 0.115, thigh: 0.46, shin: 0.44 });
const B = new Toy(scene, { top: PAL.teal, topDeep: PAL.tealDeep, legs: PAL.night, shoe: PAL.mustard, skin: PAL.skin, hair: PAL.hairB, hairStyle: 'curls', collar: true, bodyR: 0.33, bodyL: 0.26, headR: 0.45, armR: 0.1, handR: 0.13, upper: 0.34, lower: 0.33, legR: 0.12, thigh: 0.42, shin: 0.4 });

// ---- post: tilt-shift blur, vignette, grain on a copy of the frame
const fbTex = new THREE.FramebufferTexture(W, H); fbTex.minFilter = fbTex.magFilter = THREE.LinearFilter;
const postScene = new THREE.Scene(), postCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const postMat = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, toneMapped: false,
  uniforms: { tD: { value: fbTex }, uRes: { value: new THREE.Vector2(W, H) }, uFocus: { value: 0.56 }, uBand: { value: 0.2 }, uMax: { value: 9 * H / 1920 }, uTime: { value: 0 }, uVig: { value: 0.32 }, uFlash: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
  fragmentShader: `uniform sampler2D tD; uniform vec2 uRes; uniform float uFocus, uBand, uMax, uTime, uVig, uFlash; varying vec2 vUv;
    float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    void main(){
      float d = abs(vUv.y - uFocus); float r = uMax * smoothstep(uBand, uBand + 0.36, d);
      vec3 c = texture2D(tD, vUv).rgb;
      if (r > 0.4) { vec3 s = c; float n = 1.0; for (int i = 0; i < 20; i++) { float fi = float(i) + 0.5; float a = fi * 2.39996; float rr = sqrt(fi / 20.0) * r; s += texture2D(tD, vUv + vec2(cos(a), sin(a)) * rr / uRes).rgb; n += 1.0; } c = s / n; }
      vec2 q = vUv - vec2(0.46, 0.56); q.x *= uRes.x / uRes.y; c *= 1.0 - uVig * smoothstep(0.25, 0.75, length(q));
      c = mix(vec3(dot(c, vec3(0.299, 0.587, 0.114))), c, 1.08);
      c += vec3(1.0, 0.82, 0.5) * uFlash * 0.06;
      c += (hash(gl_FragCoord.xy + fract(uTime) * 91.7) - 0.5) * 0.018;
      gl_FragColor = vec4(c, 1.0);
    }` });
postScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), postMat));

function setCam(az, el, p, tx, ty, tz) {
  const dist = H / (p * (H / 1920) * 2 * Math.tan(6 * DEG));
  camera.position.set(tx + dist * Math.sin(az * DEG) * Math.cos(el * DEG), ty + dist * Math.sin(el * DEG), tz + dist * Math.cos(az * DEG) * Math.cos(el * DEG));
  camera.lookAt(tx, ty, tz); camera.updateMatrixWorld();
}

// ---------------------------------------------------------------------------------------------- layout and cues
const ty = TABLE.y;
const HIPA = V3(-1.12, 0.62, -0.05), YAWA = 78 * DEG, HIPB = V3(0.15, 0.62, -1.02), YAWB = 12 * DEG;
const fw = (yaw) => V3(Math.sin(yaw), 0, Math.cos(yaw)), lf = (yaw) => V3(Math.cos(yaw), 0, -Math.sin(yaw));
const place = (hip, yaw, f, l, y) => V3(hip.x, y, hip.z).addScaledVector(fw(yaw), f).addScaledVector(lf(yaw), l);
const T_LAND = [3.42, 3.80, 4.50], T_FLY = 0.42;                 // letters: landing times (on the words) and flight time
const LAND = [[0.40, 0.40, 0.2], [0.52, 0.30, -0.45], [0.46, 0.50, 0.15]];   // x, z, yaw of each letter
const PAD = V3(-0.25, ty, 0.30), PADYAW = 0.12;
const PEN_REST = V3(-0.5, ty + 0.03, 0.66);
const T_SK0 = 8.05, T_SK1 = 9.4, T_IDEA = 7.62, T_GRAB = 7.84, T_POP = 9.46;
const blinkTimes = (seed) => { const r = rng(seed); const a = []; let t = 0.7; while (t < 14) { a.push(t); t += 1.6 + r() * 2.0; } return a; };
const blinkOf = (ts, t) => { let b = 0; for (const t0 of ts) { const d = Math.abs(t - t0) / 0.075; if (d < 1) b = Math.max(b, 1 - d); } return b; };
const BL_A = blinkTimes(3), BL_B = blinkTimes(7);

// pad coordinates (canvas pixels) to world
function padWorld(px, py, lift = 0) {
  const lx = (px / 512 - 0.5) * 0.62, lz = (py / 384 - 0.5) * 0.46;
  return V3(PAD.x + lx * Math.cos(PADYAW) + lz * Math.sin(PADYAW), ty + 0.027 + lift, PAD.z - lx * Math.sin(PADYAW) + lz * Math.cos(PADYAW));
}

// ---------------------------------------------------------------------------------------------- the actors
function actorA(t) {
  const lean = (tt) => key([[0, 0.24], [0.6, 0.3, 'io'], [1.6, 0.26, 'io'], [2.7, 0.4, 'io'], [3.3, 0.38], [3.42, 0.26, 'o'], [3.62, 0.42, 'io'], [3.8, 0.3, 'o'], [4.0, 0.5, 'io'], [4.5, 0.46], [4.6, 0.3, 'o'], [4.95, 0.9, 'io'],
    [5.7, 0.9], [6.5, 0.5, 'io'], [7.1, 0.3, 'io'], [7.5, 0.34], [7.6, 0.5, 'io'], [7.72, -0.08, 'back2'], [8.1, 0.3, 'io'], [9.1, 0.42, 'io'], [9.3, 0.62, 'io'], [9.5, -0.12, 'o5'], [10.3, -0.04, 'io'], [11.2, -0.08, 'io'], [13.9, -0.02, 'io']], tt);
  const hipY = key([[0, 0], [9.2, 0], [9.38, -0.1, 'io'], [9.7, 0.36, 'back'], [13.9, 0.36]], t), hipF = key([[9.3, 0], [9.7, 0.3, 'o']], t);
  const hip = HIPA.clone().addScaledVector(fw(YAWA), hipF); hip.y += hipY;
  const stand = sstep(9.4, 9.7, t);
  const p = { hip, yaw: YAWA, lean: [lean(t) + 0.012 * Math.sin(t * 2.3), 0, 0], stretch: 1 + 0.008 * Math.sin(t * 2.3) + (t > 12.5 ? 0.02 * Math.abs(Math.sin((t - 12.55) * 13)) * Math.exp(-(t - 12.55) * 0.9) * (t > 12.55) : 0), head: [0, 0, 0], headUp: 0, shrug: [0, 0], face: faceDefaults(), P: (f, l, y) => place(hip, YAWA, f, l, y) };
  const fl = [bump(t, 3.44, 0.0, 0.2), bump(t, 3.82, 0.0, 0.2), bump(t, 4.52, 0.0, 0.3)];
  const fk = Math.max(...fl);
  // head
  const yaw = key([[0, 0], [5.7, 0], [6.0, 0.15, 'io'], [6.6, 0.62, 'io'], [7.0, 0.62], [7.16, 0.33, 'io'], [7.36, 0.62, 'io'], [7.5, 0.33, 'io'], [7.66, 0.15, 'io'], [7.95, -0.15, 'io'], [9.25, -0.17], [9.5, 0.1, 'io'], [10.9, 0.0, 'io'], [11.3, -0.3, 'io'], [12.0, -0.3], [12.3, 0.2, 'io'], [13.9, 0.2, 'io']], t);
  const pit = key([[0, -0.22], [2.7, -0.3, 'io'], [4.3, -0.34], [4.95, -0.62, 'io'], [5.7, -0.62], [6.5, -0.18, 'io'], [7.0, 0.12, 'io'], [7.16, -0.3, 'io'], [7.36, 0.12, 'io'], [7.5, -0.3, 'io'], [7.72, 0.2, 'back'], [8.05, -0.3, 'io'], [9.25, -0.35], [9.5, 0.1, 'o'], [13.9, 0.12, 'io']], t);
  p.head = [yaw, pit - (lean(t) - lean(t - 0.1)) * 1.3 - 0.14 * fk, 0.04 * Math.sin(t * 0.9)];
  p.headUp = -0.05 * fk + 0.03 * bump(t, 7.72, 0.04, 0.35) - 0.02 * Math.sin(t * 2.3);
  p.headSquash = 1 - 0.05 * fk + 0.05 * bump(t, 7.78, 0.04, 0.3);
  p.shrug = [0.1 * fk, 0.1 * fk];
  // face
  const f = p.face;
  const idea = sstep(T_IDEA, T_IDEA + 0.05, t) * (1 - sstep(8.0, 8.4, t)), joy = sstep(9.46, 9.6, t);
  const asleep = sstep(4.55, 4.9, t) * (1 - sstep(5.7, 6.1, t));
  f.blink = Math.max(blinkOf(BL_A, t) * (1 - joy), asleep * 0.8);
  f.squeeze = Math.max(bump(t, 2.9, 0.2, 0.25) * sstep(2.4, 2.6, t), fk * 1.0);
  f.look = [key([[0, 0], [5.8, 0], [6.1, 0.95, 'io'], [7.0, 0.95], [7.16, 0.1, 'io'], [7.36, 0.95, 'io'], [7.5, 0.1, 'io'], [7.66, 0.5, 'io'], [8.0, -0.2, 'io'], [9.3, -0.2], [9.55, 0.3, 'io'], [11.2, 0.2], [11.35, 0.8, 'io'], [12.0, 0.8], [12.3, 0.95, 'io'], [13.9, 0.95]], t),
    key([[0, -0.8], [5.8, -0.8], [6.2, 0.3, 'io'], [7.0, 0.5], [7.16, -0.5, 'io'], [7.36, 0.5, 'io'], [7.5, -0.5, 'io'], [7.66, 0.3, 'io'], [8.0, -0.7, 'io'], [9.3, -0.7], [9.55, 0.45, 'io'], [13.9, 0.1]], t)];
  const lookDown = 1 - joy;
  f.wide = 1 + 0.4 * idea + 0.15 * joy;
  f.browL = f.browR = key([[0, [0.25, 0.9]], [4.9, [0.1, 1.0], 'io'], [6.4, [0.35, 0.5], 'io'], [7.0, [0.5, 0.3], 'io'], [7.62, [1.0, 0.0], 'o'], [8.05, [0.05, -0.8], 'io'], [9.3, [0.25, -0.5], 'io'], [9.5, [0.95, 0.2], 'o'], [13.9, [0.85, 0.3], 'io']], t);
  const mo = key([[0, [14, -0.8, 0]], [4.9, [12, -0.9, 0]], [6.4, [12, -0.2, 0]], [7.62, [20, 0.5, 0.55], 'o'], [8.2, [12, 0.2, 0], 'io'], [9.3, [11, 0.1, 0], 'io'], [9.52, [24, 1.0, 0.9], 'o'], [13.9, [24, 1.0, 0.7], 'io']], t);
  f.mouth = { w: mo[0], c: mo[1], o: mo[2] };
  f.blush = 0.8 * joy;
  const lau = sstep(12.55, 12.62, t); f.happy = lau; f.mouth = lau > 0.5 ? { w: 27, c: 1, o: 0.95 } : f.mouth;
  // hands
  const rest = [p.P(0.45, 0.3, 1.06), p.P(0.45, -0.3, 1.06)];
  p.handL = rest[0].clone(); p.handR = rest[1].clone();
  p.footL = place(HIPA, YAWA, 0.44, 0.17, 0); p.footR = place(HIPA, YAWA, 0.44, -0.17, 0);
  p.footYaw = 0;
  // flinch and sink drag the rest hands down a little
  p.handL.y += 0.0; p.handR.y += 0.0;
  p.cradle = key([[0, 1], [4.95, 1], [5.55, 1], [6.3, 0, 'io'], [13.9, 0]], t);
  // finger up (left hand) on the idea, then it comes down to steady the pad
  const up = key([[7.5, 0], [7.74, 1, 'back'], [8.05, 1], [8.4, 0, 'io'], [9.3, 0]], t);
  p.upL = up;
  // pencil hand
  const pw = key([[7.5, 0], [T_GRAB, 1, 'io'], [9.35, 1], [9.55, 0, 'io']], t);
  p.penW = pw;
  // hero: both hands on OBAMA O's
  p.boxW = sstep(T_POP - 0.02, T_POP + 0.1, t);
  p.stand = stand;
  return p;
}

function actorB(t) {
  const lean = (tt) => key([[0, 0.2], [1.5, 0.22, 'io'], [2.2, 0.24, 'io'], [2.3, 0.1, 'io'], [2.48, 0.36, 'o'], [3.1, 0.22, 'io'], [3.42, 0.2], [3.5, 0.06, 'o'], [3.8, 0.12], [3.9, 0.0, 'o'], [4.45, 0.0], [4.6, -0.32, 'o'], [5.7, -0.34], [6.5, -0.12, 'io'], [7.3, 0.04, 'io'], [7.95, 0.16, 'io'], [8.9, 0.24, 'io'], [9.15, 0.3, 'io'], [9.33, 0.1, 'back2'], [10.0, 0.16, 'io'], [13.9, 0.2, 'io']], tt);
  const hip = HIPB.clone();
  const p = { hip, yaw: YAWB, lean: [lean(t) + 0.012 * Math.sin(t * 2.1 + 1), 0, 0], stretch: 1 + 0.008 * Math.sin(t * 2.1 + 1) + (t > 12.55 ? 0.02 * Math.abs(Math.sin((t - 12.55) * 13)) * Math.exp(-(t - 12.55) * 0.9) : 0), head: [0, 0, 0], headUp: 0, shrug: [0, 0], face: faceDefaults(), P: (f, l, y) => place(hip, YAWB, f, l, y) };
  const fk = Math.max(bump(t, 3.44, 0, 0.2), bump(t, 3.82, 0, 0.2), bump(t, 4.52, 0, 0.3));
  const yaw = key([[0, 0], [1.4, 0.0], [1.7, -0.1, 'io'], [3.3, -0.1], [4.6, 0.35, 'io'], [5.6, 0.35], [6.0, 0.7, 'io'], [6.7, 0.0, 'io'], [7.5, -0.1, 'io'], [8.0, -0.4, 'io'], [9.0, -0.42], [9.33, -0.1, 'back2'], [10.2, 0.0, 'io'], [11.3, 0.7, 'io'], [12.0, 0.7], [12.3, 0.12, 'io'], [13.9, 0.14, 'io']], t);
  const pit = key([[0, -0.1], [1.5, -0.22, 'io'], [2.2, -0.24], [2.5, 0.0, 'o'], [3.0, -0.12, 'io'], [4.6, 0.3, 'o'], [5.7, 0.35], [6.5, 0.0, 'io'], [7.3, -0.05, 'io'], [8.0, -0.12, 'io'], [9.0, -0.12], [9.33, 0.15, 'back2'], [13.9, 0.1, 'io']], t);
  p.head = [yaw, pit - (lean(t) - lean(t - 0.1)) * 1.3 - 0.14 * fk, 0.08 * Math.sin(t * 0.8) + 0.18 * sstep(7.9, 8.3, t) * (1 - sstep(9.1, 9.3, t))];
  p.headUp = -0.05 * fk - 0.02 * Math.sin(t * 2.1);
  p.headSquash = 1 - 0.05 * fk;
  p.shrug = [0.1 * fk, 0.1 * fk];
  const f = p.face, joy = sstep(9.2, 9.35, t);
  const gets = sstep(9.2, 9.3, t);
  f.blink = Math.max(blinkOf(BL_B, t) * (1 - gets), sstep(4.6, 4.9, t) * (1 - sstep(5.8, 6.2, t)) * 0.7);
  f.squeeze = Math.max(fk, bump(t, 2.95, 0.15, 0.2) * 0.9 * sstep(2.6, 2.7, t));
  f.look = [key([[0, 0], [1.4, 0.0], [1.7, 0.0], [6.0, 0.0], [6.1, 0.8, 'io'], [6.5, -0.2, 'io'], [7.5, 0.0], [8.0, -0.5, 'io'], [9.1, -0.5], [9.3, 0.3, 'io'], [11.3, 0.6, 'io'], [12.0, 0.6], [12.3, -0.9, 'io'], [13.9, -0.9]], t), key([[0, -0.6], [1.5, -0.8, 'io'], [2.3, -0.8], [2.6, 0.5, 'o'], [3.1, -0.7, 'io'], [5.0, 0.6, 'io'], [6.5, 0.0, 'io'], [8.0, -0.6, 'io'], [9.3, 0.1, 'io'], [13.9, 0.0]], t)];
  f.wide = 1 + 0.45 * gets;
  f.browL = key([[0, [0.1, 0.9]], [4.9, [0.05, 1.0], 'io'], [6.5, [0.3, 0.4], 'io'], [7.9, [0.95, -0.1], 'io'], [9.0, [1.0, -0.15]], [9.25, [1.2, 0.0], 'o'], [13.9, [0.9, 0.3], 'io']], t);
  f.browR = key([[0, [0.1, 0.9]], [4.9, [0.05, 1.0], 'io'], [6.5, [0.3, 0.4], 'io'], [7.9, [-0.2, -0.5], 'io'], [9.0, [-0.25, -0.6]], [9.25, [1.2, 0.0], 'o'], [13.9, [0.9, 0.3], 'io']], t);
  const mo = key([[0, [14, -0.7, 0]], [2.4, [12, -0.8, 0.3]], [3.0, [12, -0.9, 0]], [4.9, [12, -1.0, 0.0]], [6.5, [12, -0.3, 0]], [7.9, [10, -0.5, 0], 'io'], [9.0, [10, -0.3, 0], 'io'], [9.3, [26, 1.0, 0.8], 'o'], [13.9, [26, 1.0, 0.75], 'io']], t);
  f.mouth = { w: mo[0], c: mo[1], o: mo[2], skew: 0.5 * sstep(7.9, 8.3, t) * (1 - gets) };
  f.blush = 0.7 * joy;
  const lau = sstep(12.55, 12.62, t); f.happy = lau; f.mouth = lau > 0.5 ? { w: 28, c: 1, o: 0.95 } : f.mouth;
  p.footL = place(HIPB, YAWB, 0.44, 0.17, 0); p.footR = place(HIPB, YAWB, 0.44, -0.17, 0); p.footYaw = 0;
  p.cradle = 0;
  // wallet hand (B's left, world +x side): closed on table, open, lift, flip, shake, then limp
  p.handL = p.P(0.45, 0.3, 1.06); p.handR = p.P(0.45, -0.3, 1.06);
  return p;
}

// ---------------------------------------------------------------------------------------------- per frame
const pose = {};
function solve(T, p) {
  T.update(p);
  if (p.cradle > 0.001) {
    const R = T.c.headR, hw = T.head.localToWorld(V3(0, R * 0.7, R * 0.15)), l = lf(p.yaw), f = fw(p.yaw);
    const w = p.cradle;
    p.handL = p.handL.clone().lerp(hw.clone().addScaledVector(l, R * 1.02).addScaledVector(f, 0.12).add(V3(0, -0.14, 0)), w);
    p.handR = p.handR.clone().lerp(hw.clone().addScaledVector(l, -R * 1.02).addScaledVector(f, 0.12).add(V3(0, -0.14, 0)), w);
    T.update(p);
  }
}
function lerpV(a, b, w) { return a.clone().lerp(b, w); }

function render(i, t) {
  S.live(t, 1 + 0.5 * bump(t, T_IDEA, 0.0, 0.5));
  // ---- lamp: sway, dims on the thump (4.5 to 5.6), flares on the idea
  S.lamp.rotation.z = 0.025 * Math.sin(t * 1.7) + 0.01 * Math.sin(t * 3.1); S.lamp.rotation.x = 0.012 * Math.sin(t * 1.3 + 1); S.lamp.updateMatrixWorld(true);
  const lamp = (1 - 0.32 * (sstep(4.5, 4.62, t) - sstep(5.4, 6.2, t))) * (1 + 0.9 * bump(t, 7.7, 0.05, 0.55)) * (1 + 0.25 * bump(t, T_POP + 0.05, 0.05, 0.5));
  lampL.intensity = 46 * lamp; S.lampHalo.material.opacity = 0.5 * Math.min(1.5, lamp); S.lampHalo.scale.setScalar(1.9 * (0.9 + 0.1 * lamp));
  const lp = S.lampAnchor.getWorldPosition(V3()); lampL.position.copy(lp); lampL.target.position.set(lp.x, 0, lp.z); lampL.target.updateMatrixWorld();
  // ---- mail slot flap and the three letters
  let flapOpen = 0;
  S.letters.forEach((L, k) => {
    const tl = T_LAND[k], t0 = tl - T_FLY, la = LAND[k];
    L.visible = t >= t0; S.letters[k].userData.blob.visible = t >= tl;
    const u = clamp((t - t0) / T_FLY);
    flapOpen = Math.max(flapOpen, bump(t, t0 + 0.05, 0.08, 0.16));
    const land = V3(la[0], ty + 0.04 + k * 0.024, la[1]);
    const e = E.i2(u) * 0.35 + E.io2(u) * 0.65;
    const pos = V3(lerp(SLOT.x + 0.1, land.x, e), lerp(SLOT.y, land.y, u * u * (3 - 2 * u)) + 1.5 * 4 * u * (1 - u) * (1 - u * 0.4), lerp(SLOT.z + 0.35, land.z, e));
    const dt = t - tl, bn = dt > 0 ? 0.08 * Math.exp(-8 * dt) * Math.abs(Math.sin(2 * Math.PI * 2.6 * dt)) : 0;
    L.position.set(pos.x, (u >= 1 ? land.y : pos.y) + bn, pos.z);
    const spin = (1 - u) * (1 - u);
    L.rotation.set((2.4 + k) * spin * 1.3, la[2] + 9 * spin * (k % 2 ? -1 : 1), (1.7 - k) * spin);
    const sc = 0.8 * sstep(t0, t0 + 0.06, t); L.scale.setScalar(Math.max(sc, 0.001));
    const bl = S.letters[k].userData.blob; bl.position.set(land.x, ty + 0.006, land.z); bl.rotation.z = -la[2]; bl.material.opacity = 0.32 * sstep(tl, tl + 0.05, t);
  });
  S.flap.rotation.x = -0.9 * flapOpen;
  // table things hop on each landing
  const hop = kick(t, 3.42, 5, 9) * 0.5 + kick(t, 3.8, 5, 9) * 0.5 + kick(t, 4.5, 4.2, 6) * 1.1;
  S.bowl.position.set(1.0, ty + 0.012 * Math.abs(hop), 0.05); S.plainBox.position.set(1.0, ty + 0.3 + 0.01 * Math.abs(hop), -0.42);

  // ---- the actors
  const pa = actorA(t), pb = actorB(t);
  // A: seated rest hands may sink with the slump; hand overrides per beat
  const A_head = (v) => A.head.localToWorld(v);
  solve(A, pa);
  // pad and pencil
  const sk = clamp((t - T_SK0) / (T_SK1 - T_SK0)), skE = sk > 0 ? sk * sk * (3 - 2 * sk) * 0.25 + sk * 0.75 : 0;
  const pad = drawPad(S, skE);
  S.pad.position.set(PAD.x, ty + 0.0135, PAD.z); S.pad.rotation.set(0, PADYAW, 0);
  const tipDown = padWorld(pad.tip[0], pad.tip[1], pad.down ? 0.012 : 0.05);
  const penDir = V3(-0.45, 1, 0.5).normalize();
  const penG = sstep(T_GRAB, T_GRAB + 0.2, t) * (1 - sstep(9.35, 9.6, t));
  const wob2 = V3(0.01 * Math.sin(t * 30), 0, 0.01 * Math.cos(t * 26)).multiplyScalar(t > T_SK0 && t < T_SK1 ? 1 : 0);
  const liftArc = V3(0, 0.16 * 4 * penG * (1 - penG) * (t < 8.3 ? 1 : 0), 0);
  const tip = lerpV(PEN_REST, tipDown.add(wob2), penG).add(liftArc);
  const penAfter = t > 9.5 ? padWorld(430, 330, 0.0) : null;
  const penPos = penAfter ? lerpV(tipDown, V3(-0.1, ty + 0.03, 0.55), sstep(9.5, 9.9, t)) : tip;
  S.pencil.position.copy(penPos); S.pencil.quaternion.setFromUnitVectors(V3(0, 1, 0), lerpV(V3(0.2, 0.02, -1).normalize(), penDir, penG).normalize());
  const penHand = penPos.clone().addScaledVector(V3(0, 1, 0).applyQuaternion(S.pencil.quaternion), 0.2);

  // hero boxes
  const bx = T_POP, tp = Math.max(0, t - bx);
  const camAz = key([[0, 28], [1.5, 36, 'io'], [2.6, 38, 'io'], [4.5, 44, 'io'], [7.0, 48, 'io'], [8.4, 51, 'io'], [9.5, 52, 'io'], [10.5, 56, 'io'], [13.9, 58, 'io']], t);
  const camR = V3(Math.cos(camAz * DEG), 0, -Math.sin(camAz * DEG));
  const standT = sstep(9.4, 9.7, t);
  const hipA = pa.hip;
  const headA = V3(hipA.x, 0, hipA.z);
  const thrust = key([[bx, 0], [bx + 0.3, 1, 'back2'], [13.9, 1]], t);
  const boxBase = V3(hipA.x + 0.05, 2.5, hipA.z - 0.05).addScaledVector(camR, -0.1);
  const oPos = lerpV(V3(hipA.x + 0.45, 1.5, hipA.z + 0.2), boxBase.clone().add(V3(0, 0.5, 0)), thrust).add(V3(0.015 * Math.sin(t * 3.1), 0.03 * Math.sin(t * 2.3 + 1) * (t > 10.6 ? 1 : 0), 0));
  const byaw = camAz * DEG * 0.9;
  const popO = E.back2(clamp((t - bx) / 0.18)), popC = E.back2(clamp((t - bx - 0.06) / 0.18));
  S.boxO.visible = t >= bx; S.boxO.position.copy(oPos); S.boxO.rotation.set(0.04 * Math.sin(t * 2.0), byaw, 0.05 * Math.sin(t * 2.6 + 1) * thrust); S.boxO.scale.setScalar(Math.max(popO, 0.001));
  const cPos = V3(0.2, ty + 0.51, 0.1);
  S.boxC.visible = t >= bx + 0.04; S.boxC.position.set(cPos.x, cPos.y, cPos.z); S.boxC.rotation.set(0, byaw, 0); S.boxC.scale.setScalar(Math.max(popC, 0.001));
  S.boxCBlob.position.set(cPos.x, ty + 0.007, cPos.z); S.boxCBlob.rotation.z = -byaw; S.boxCBlob.material.opacity = 0.34 * (t >= bx + 0.04 ? 1 : 0);
  // A hands (non seated), applied then re-solved
  const h1 = V3().copy(oPos).addScaledVector(camR, -0.42).add(V3(0, -0.4, 0.0)), h2 = V3().copy(oPos).addScaledVector(camR, 0.42).add(V3(0, -0.4, 0));
  const aHead = A.head.localToWorld(V3(0, 0.34, 0));
  const wB = pa.boxW * (1 - 0);
  // A hand L (character's left): pad corner / finger up / box
  const ahaPos = aHead.clone().add(V3(0, 0.62, 0)).addScaledVector(lf(YAWA), 0.1);
  const padSteady = padWorld(60, 90, 0.04);
  let hl = pa.handL.clone(); hl = lerpV(hl, padSteady, sstep(8.3, 8.7, t) * (1 - sstep(9.25, 9.45, t)));
  hl = lerpV(hl, ahaPos, pa.upL * (1 - sstep(8.3, 8.7, t)));
  let hr = pa.handR.clone(); hr = lerpV(hr, penHand, pa.penW);
  // which box hand is which: the one nearer camera right
  hl = lerpV(hl, (h1.distanceTo(hl) < h2.distanceTo(hl) ? h1 : h2), wB);
  hr = lerpV(hr, (h1.distanceTo(hl) < h2.distanceTo(hl) ? h2 : h1), wB);
  // feet: planted
  pa.handL = hl; pa.handR = hr; pa.cradle = pa.cradle * (1 - pa.penW) * (1 - pa.upL);
  pa.poleR = V3(0.3, -0.7, 0.2); pa.poleL = V3(-0.1, -0.8, -0.5);
  if (wB > 0.01) { pa.poleL = V3(0, -1, 0).addScaledVector(camR, -0.6); pa.poleR = V3(0, -1, 0).addScaledVector(camR, 0.6); }
  solve(A, pa);

  // ---- B: wallet, then hands
  const wf = key([[0, 0.55], [1.5, 0.55], [2.3, 0.55], [13.9, 0.55]], t);
  const lift = key([[0, 0], [1.3, 0, 'io'], [1.55, 0.2, 'io'], [2.22, 0.2], [2.3, 0.0, 'io'], [2.46, 0.95, 'o5'], [3.1, 0.95], [3.35, 0.0, 'io'], [13.9, 0]], t);
  const roll = key([[0, 0], [2.3, 0], [2.52, Math.PI, 'o5'], [3.12, Math.PI], [3.34, 0, 'io'], [13.9, 0]], t);
  const shake = sstep(2.52, 2.6, t) * (1 - sstep(3.05, 3.12, t));
  const shk = shake * (0.05 * Math.sin(t * 52) + 0.02 * Math.sin(t * 31));
  const lpB = pb.P(0.46, 0.34, 1.06);
  const handW = lpB.clone().add(V3(0, lift * 0.42 + shk * 1.4 + (t > 3.12 ? 0 : 0), 0)).addScaledVector(fw(YAWB), 0.1 * lift);
  const limp = sstep(3.34, 3.6, t) * (1 - sstep(9.0, 9.3, t)) ;
  let bl = handW;
  bl = lerpV(bl, pb.P(0.1, 0.5, 0.74), limp * sstep(4.45, 4.7, t));
  // B right hand: rests, rubs eye on "out", then falls limp, chin on fist while A sketches, hero
  const eyeW = key([[2.4, 0], [2.6, 1, 'o'], [3.05, 1], [3.3, 0, 'io']], t);
  let br = pb.P(0.45, -0.34, 1.06);
  br = lerpV(br, pb.P(0.1, -0.5, 0.72), sstep(4.45, 4.7, t) * (1 - sstep(6.2, 6.8, t)));
  const R_B = B.c.headR;
  const chin = key([[7.8, 0], [8.2, 1, 'io'], [9.2, 1], [9.3, 0, 'back2']], t);
  pb.handR = br; pb.handL = bl;
  solve(B, pb);
  const chinPos = B.head.localToWorld(V3(-0.02, R_B * 0.1, R_B * 0.85));
  const eyePos = B.head.localToWorld(V3(-0.1, R_B * 0.95, R_B * 0.8));
  br = lerpV(br, eyePos, eyeW * 0.0); br = lerpV(br, chinPos.clone().add(V3(0, -0.05, 0)), chin);
  // hero (B): left fist pumps up, right hand on the McCain box
  const jo = sstep(9.33, 9.5, t);
  const pump = bump(t, 10.4, 0.1, 0.4) + 0.6 * bump(t, 12.58, 0.05, 0.3) + 0.5 * bump(t, 12.9, 0.05, 0.3);
  const fistUp = pb.P(0.4, 0.5, 1.95 + 0.0).add(V3(0, 0.18 * pump + 0.04 * Math.sin(t * 2.1), 0));
  bl = lerpV(bl, fistUp, jo);
  br = lerpV(br, V3(cPos.x - 0.05, cPos.y + 0.56, cPos.z - 0.02), jo);
  pb.handL = bl; pb.handR = br; pb.cradle = 0;
  pb.poleL = jo > 0.5 ? V3(0.8, -0.2, 0.2) : null; if (!pb.poleL) delete pb.poleL;
  solve(B, pb);
  // wallet follows B's left hand
  const wDir = fw(YAWB);
  S.wallet.position.copy(pb.handL).addScaledVector(wDir, 0.13).add(V3(0, 0.05 - 0.1 * (roll > 1.5 ? 1 : 0), 0));
  S.wallet.rotation.set(0, YAWB, roll + shk * 2.2, 'YXZ');
  S.wallet.visible = jo < 0.5 || true;
  S.walletFlaps.forEach((fl, k) => { const s = k === 0 ? -1 : 1; fl.rotation.x = -s * (0.55 + 0.25 * sstep(1.4, 1.6, t) * 0.0); });
  S.wallet.position.y += (jo > 0.5 ? 0 : 0);
  if (t > 3.4) { S.wallet.position.set(lerp(S.wallet.position.x, 0.6, sstep(4.4, 4.7, t)), lerp(S.wallet.position.y, ty + 0.03, sstep(4.4, 4.7, t)), lerp(S.wallet.position.z, -0.2, sstep(4.4, 4.7, t))); }
  // dust puffs under the shaken wallet
  S.puffs.forEach((s, k) => { const u = clamp((t - (2.62 + k * 0.07)) / 0.7); s.position.set(S.wallet.position.x + (k - 2) * 0.05 + 0.1 * u * (k % 2 ? 1 : -1), 2.0 + 0.0 + (S.wallet.position.y - 1.3) * 0 - 0.1 - u * 0.25 + 0.0, S.wallet.position.z + 0.05 * (k - 2)); s.position.y = S.wallet.position.y - 0.12 - u * 0.3; s.scale.setScalar(0.1 + 0.34 * u); s.material.opacity = 0.0 + 0.4 * Math.sin(u * Math.PI) * (u > 0 && u < 1 ? 1 : 0) * (t < 3.5 ? 1 : 0); });
  // ---- the idea: eight spark rays around A's head, billboard to camera
  const sp = clamp((t - T_IDEA) / 0.55);
  S.spark.visible = sp > 0 && sp < 1;
  S.spark.position.copy(A.head.localToWorld(V3(0, 0.34, 0.1))); S.spark.quaternion.copy(camera.quaternion);
  S.sparkRays.forEach((r, k) => { const a = k / 8 * Math.PI * 2 + 0.2, d = 0.62 + 0.55 * E.o(sp); r.position.set(Math.cos(a) * d, Math.sin(a) * d * 1.0, 0); r.rotation.z = a - Math.PI / 2; r.scale.set(1, (1 - sp) * 1.2 + 0.05, 1); });
  // ---- pop puffs for the boxes reuse the same sprites
  S.puffs.forEach((s, k) => { if (t >= T_POP - 0.02 && t < T_POP + 0.7) { const u = clamp((t - T_POP) / 0.55); const a = k / 5 * Math.PI * 2; s.position.set(cPos.x + Math.cos(a) * 0.5 * u, cPos.y + 0.0 + 0.1 * u, cPos.z + Math.sin(a) * 0.4 * u); s.scale.setScalar(0.2 + 0.6 * u); s.material.opacity = 0.5 * Math.sin(u * Math.PI); } });

  // ---- the $40 tag: tied to the lamp shade rim, swings in on "forty"
  const tt = t - T_POP;
  S.tag.visible = t >= T_POP - 0.01;
  S.tag.position.set(0.85, 3.1, 0.25);
  const sw = tt < 0 ? 0 : 0.75 * Math.exp(-1.15 * tt) * Math.cos(2 * Math.PI * 0.62 * tt) + 0.045 * Math.sin(t * 1.9) + 0.02 * Math.sin(t * 3.4);
  S.tag.rotation.set(0.03 * Math.sin(t * 1.4) + 0.2 * Math.exp(-1.6 * Math.max(tt, 0)) * Math.sin(2 * Math.PI * 0.45 * tt), byaw, sw);
  S.tag.scale.setScalar(Math.max(E.back2(clamp(tt / 0.15)) * 1.3, 0.001));

  // ---- camera: one continuous move
  const cam = [[0, 28, 20, 250, 0.2, 2.0, -0.9], [1.5, 36, 28, 205, 0.0, 1.65, -0.25], [2.6, 38, 29, 255, -0.2, 1.5, -0.1], [4.5, 44, 27, 295, -0.15, 1.42, 0.0], [5.9, 45, 26, 285, -0.3, 1.45, 0.0], [7.0, 48, 25, 330, -0.75, 1.62, 0.0], [8.4, 51, 24, 335, -0.45, 1.5, 0.15],
    [9.4, 52, 24, 310, -0.2, 1.75, 0.1], [10.6, 56, 24, 330, -0.1, 2.0, 0.1], [13.9, 58, 23, 350, -0.1, 2.0, 0.1]];
  let k2 = 1; while (cam[k2][0] < t && k2 < cam.length - 1) k2++;
  const a = cam[k2 - 1], b = cam[k2]; const u = clamp((t - a[0]) / (b[0] - a[0])), e = E.io(u);
  const c = a.slice(1).map((v, n) => v + (b[n + 1] - v) * e);
  const th = kick(t, 3.42, 6, 9, true) * 0.014 + kick(t, 3.8, 6, 9, true) * 0.014 + kick(t, 4.5, 5, 7, true) * 0.04;
  setCam(c[0] + 0.5 * Math.sin(t * 0.4), c[1] + 0.3 * Math.sin(t * 0.33), c[2] * (1 + 0.003 * Math.sin(t * 0.5)), c[3], c[4] + th + 0.01 * Math.sin(t * 0.7), c[5]);
  const up = bump(t, 9.46, 0.0, 0.25);
  postMat.uniforms.uBand.value = lerp(0.2, 0.3, sstep(2.0, 4.0, t)) + 0.0;
  postMat.uniforms.uMax.value = (9 - 4 * sstep(5.5, 7.0, t) + 0 * up) * H / 1920;
  postMat.uniforms.uFlash.value = bump(t, T_IDEA + 0.06, 0.04, 0.4) + 1.2 * bump(t, T_POP + 0.02, 0.02, 0.2);
  renderer.setRenderTarget(null); renderer.render(scene, camera);
  if (q.get('post') !== '0') { renderer.copyFramebufferToTexture(fbTex); postMat.uniforms.uTime.value = t; renderer.render(postScene, postCam); }
  renderer.getContext().finish();
}
window.KF = { width: W, height: H, fps: FPS, duration: DUR, canvas: cv, render: (i, t) => render(i, t) };
window.KF_READY = true;
