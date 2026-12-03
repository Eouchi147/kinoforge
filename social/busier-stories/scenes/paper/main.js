// SAVED BY CEREAL: one scene, cut-paper collage puppet theatre in colour. 13.9 s, 30 fps, 1080x1920.
//
// SHOT PLAN (3 shots, both cuts on a narration beat; times are the word times in cereal-scene/timeline.json)
//
// S1  0.00 to 3.30  f0..98     "2008. Two founders are out of money."
//     Why this shot: the year and the election first, then who is broke. Starts tight and sharp on the little TV
//     (title card ELECTION / 2008) with the founders soft in the foreground; one pull back and focus rack finds them.
//     0.47 "2008."     the TV card reads 2008, sharp, centre of frame
//     0.80 to 2.35     pull back and rack focus to the kitchen table (lands as "Two founders" 1.51 is spoken)
//     1.51 "Two founders"  A (tall, hoodie) has his head in his hand; B (short, striped shirt) opens his wallet
//     2.28 anticipation, 2.46 "out"  B flips the wallet upside down and lifts it; shakes it through "of money" 2.63 to 3.0
//     2.58             nothing falls out but a moth, which flies up to the lamp and circles it for the rest of the film
// CUT 3.30 on "Every": closer two-shot, because the next beat is about what lands on the table and what it does to them.
// S2  3.30 to 9.50  f99..284   "Every investor says no. So, in the middle of a presidential election, they design a breakfast cereal."
//     3.50 "Every"     letter 1 (stamped NO) lands, table things hop, both flinch and sink
//     3.93 "investor"  letter 2 lands
//     4.43 "no."       letter 3, the big one, lands on the word; camera takes the thump
//     4.50 to 5.00     the beat of defeat: A drops face down onto his arms, B falls back in his chair, the lamp dims
//     5.50 "in the middle"  the TV cuts from the title card to the rally (empty podium, flags, balloons; no person)
//     5.66 to 7.00 "of a presidential election,"  A lifts his head; eyes, then head, go to the TV
//     7.00 to 7.58     A looks TV, cereal box, TV, cereal box
//     7.60 "they"      the idea lands: A straightens, eyes wide, finger up, the lamp flares
//     7.76 to 7.86 "design"  he takes the pencil from behind his ear
//     8.00 to 9.40 "a breakfast cereal."  he sketches a cereal box on the pad, fast; B leans in, chin on fist, one brow up
//     9.20             B gets it: eyes wide, hands open, grin
// CUT 9.50 on "Forty": wider and higher, a time jump to the finished boxes (no gluing or folding is shown).
// S3  9.50 to 13.90 f285..416  "Forty dollars a box."
//     9.50 "$40"       A stands on his stool and thrusts OBAMA O's overhead with both hands; the $40 tag, tied to the
//                      lamp, swings in on the word and settles; CAP'N McCAIN'S stands on the table under B's hand
//     10.37 "a box."   second little hoist of the box, B's fist goes up
//     11.3 to 11.7     both turn to us; 12.2 they look at each other; 12.55 a shared laugh; life to the last frame
//                      (lamp and tag sway, moth, steam, TV flicker, city lights, blinks)
// Puppets are sampled on twos (per shot), camera, light and lamp on ones. Everything is a pure function of the frame.
import * as THREE from 'three';
import { D0, camZ, clamp, lerp, smooth, noise1, rng } from './paper.js';
import { put } from './paper.js';
import { buildStocks, buildStage, tvProgram, FLOOR } from './stage.js';
import { buildProps } from './props.js';
import { CUT1, CUT2, C1, C2, poseA, poseB, camera, lights, lampSway, tvMode, letter, thump, wallet, heroBox, tagPos, TAG, BOXM, BOXS, BOXP, BOWL, MUG, PAD, sketchU, pencilState } from './act.js';
import { buildFounders } from './puppet.js';

const q = new URLSearchParams(location.search);
const W = +q.get('w') || 1080, H = +q.get('h') || 1920, FPS = 30, DUR = 13.9, K = W / 1080;
const KEY_I = 1.5, AMB_I = 0.66, LAMP_I = 1.25e6, TV_I = 1.6e5;
const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H; document.body.appendChild(canvas);
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, alpha: false, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = false; renderer.autoClear = false;

const scene = new THREE.Scene();
const G = { bg: new THREE.Group(), mid: new THREE.Group(), fg: new THREE.Group() }; scene.add(G.bg, G.mid, G.fg);
const layer = (parent, z) => { const s = (D0 - camZ(z)) / D0, g = new THREE.Group(); g.position.set(540 * (1 - s), -1000 * (1 - s), z); g.scale.set(s, s, 1); g.userData.z = z; parent.add(g); return g; };
const camera3 = new THREE.PerspectiveCamera(2 * Math.atan(960 / D0) * 180 / Math.PI, W / H, 200, 9000);

// ---- lights: one key lamp (shadows), a cool night fill, the hanging lamp's pool, the TV's glow
const key = new THREE.DirectionalLight(0xfff0dc, 1.25); key.castShadow = true; key.shadow.mapSize.set(4096, 4096);
const KEYDIR = new THREE.Vector3(-0.44, 0.54, 0.72).normalize();
Object.assign(key.shadow.camera, { left: -1250, right: 1250, top: 1450, bottom: -1450, near: 800, far: 4200 }); key.shadow.bias = -0.0004; key.shadow.radius = 2.4; key.shadow.camera.updateProjectionMatrix();
key.target.position.set(500, -1050, 0); scene.add(key, key.target);
const amb = new THREE.AmbientLight(0x6480c8, 0.62); scene.add(amb);
const lampL = new THREE.PointLight(0xffc98a, 1.5e6, 0, 2); scene.add(lampL);
const tvL = new THREE.PointLight(0x9db8ff, 1.2e5, 0, 2); scene.add(tvL);

// ---- post: each depth group renders to its own target, gets its own defocus, then they stack (a multiplane camera)
const rtOpt = { type: THREE.HalfFloatType, format: THREE.RGBAFormat, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: true };
const rtA = new THREE.WebGLRenderTarget(W, H, rtOpt), rtB = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, depthBuffer: false }), rtC = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, depthBuffer: false }), rtAcc = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, depthBuffer: false });
const rtTiny = new THREE.WebGLRenderTarget(8, 8, { depthBuffer: true });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsScene = new THREE.Scene(), fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); fsScene.add(fsQuad);
const VS = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const blurMat = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, d: { value: new THREE.Vector2() } }, vertexShader: VS, depthTest: false, depthWrite: false, blending: THREE.NoBlending,
  fragmentShader: 'uniform sampler2D t; uniform vec2 d; varying vec2 vUv; void main(){ vec4 s = vec4(0.0); float n = 0.0; for (int i = -6; i <= 6; i++) { float w = exp(-float(i * i) / 18.0); s += w * texture2D(t, vUv + d * float(i)); n += w; } gl_FragColor = s / n; }' });
const copyMat = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, gain: { value: new THREE.Vector3(1, 1, 1) } }, vertexShader: VS, depthTest: false, depthWrite: false, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
  fragmentShader: 'uniform sampler2D t; uniform vec3 gain; varying vec2 vUv; void main(){ vec4 c = texture2D(t, vUv); gl_FragColor = vec4(c.rgb * gain, c.a); }' });
const finMat = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, time: { value: 0 }, res: { value: new THREE.Vector2(W, H) }, vig: { value: 0.5 }, expo: { value: 1 }, warm: { value: 0 } }, vertexShader: VS, depthTest: false, depthWrite: false, blending: THREE.NoBlending,
  fragmentShader: `uniform sampler2D t; uniform float time, vig, expo, warm; uniform vec2 res; varying vec2 vUv;
    float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    void main(){ vec3 c = texture2D(t, vUv).rgb * expo;
      vec2 p = (vUv - vec2(0.46, 0.56)) * vec2(1.0, 1.55); float v = smoothstep(0.30, 1.05, length(p)); c *= 1.0 - vig * v;
      c *= mix(vec3(1.0), vec3(1.06, 1.0, 0.92), warm);
      c = c / (1.0 + 0.22 * c) * 1.22;                                   // soft shoulder so the lamp pool never clips hard
      c = pow(max(c, 0.0), vec3(1.0 / 2.2));
      c = mix(c, c * c * (3.0 - 2.0 * c), 0.22);                         // a little contrast
      float g = hash(floor(vUv * res / 1.5) + fract(time * 7.13) * 91.0) - 0.5; c += g * 0.028;
      gl_FragColor = vec4(c, 1.0); }` });
function fs(mat, target) { fsQuad.material = mat; renderer.setRenderTarget(target); renderer.render(fsScene, fsCam); }
function drawGroup(g, blurPx, first) {
  for (const k in G) G[k].visible = G[k] === g;
  renderer.setRenderTarget(rtA); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera3);
  let src = rtA;
  if (blurPx > 0.35) { blurMat.uniforms.t.value = rtA.texture; blurMat.uniforms.d.value.set(blurPx / 6 / W, 0); fs(blurMat, rtB); blurMat.uniforms.t.value = rtB.texture; blurMat.uniforms.d.value.set(0, blurPx / 6 / H); fs(blurMat, rtC); src = rtC; }
  copyMat.uniforms.t.value = src.texture; renderer.setRenderTarget(rtAcc); if (first) { renderer.setClearColor(0x000000, 1); renderer.clear(); } fs(copyMat, rtAcc);
}

// ---- build (fonts first: labels are drawn into the paper once)
for (const f of ['400 20px "Bebas Neue"', '700 20px "Oswald"', '900 20px "Playfair Display"']) await document.fonts.load(f);
await document.fonts.ready;
buildStocks();
const ST = buildStage({ layer, G });
const PR = buildProps((m) => ST.M.add(m));
const { A, B } = buildFounders((m) => ST.M.add(m));
const dbg = { zoom: q.get('zoom'), cx: q.get('cx'), cy: q.get('cy') };
const facePt = (P) => { const h = P.headF, d = P.dir, c = Math.cos(h.r), s = Math.sin(h.r); return [h.x + d * 44 * c + 84 * s, h.y + d * 44 * s - 84 * c]; };
let padKey = -1, tvKey = '';
const BLUR_A = 1.25e5 * K;

function stage(i) {
  const shot = i < CUT1 ? 0 : i < CUT2 ? 1 : 2, s0 = [0, CUT1, CUT2][shot];
  const f2 = s0 + Math.floor((i - s0) / 2) * 2, tp = f2 / FPS, t = i / FPS, hero = shot === 2;
  const jr = rng(f2 * 613 + 17), J = (a) => (jr() - 0.5) * 2 * a;
  const P = (name, x, y, rot = 0, sx = 1, sy = 1, vis = true, z = null) => { const m = PR[name]; m.visible = vis; if (vis) put(m, x + J(0.3), y + J(0.3), rot + J(0.003), z === null ? m.userData.z : z, sx, sy); return m; };
  // ---- the founders (two passes: the first finds where their faces are, so each can look at the other)
  let world = { faceA: [380, 1120], faceB: [650, 1150] };
  for (let pass = 0; pass < 2; pass++) { A.apply(poseA(tp, world), f2); B.apply(poseB(tp, world), f2); world = { faceA: facePt(A), faceB: facePt(B) }; }
  // ---- table things
  const th = thump(tp), hop = Math.max(0, th) * 5;
  P('spoon', BOWL[0] + 24, BOWL[1] - 22 - hop, 0.55 + th * 0.05); P('bowl', BOWL[0], BOWL[1] - hop, th * 0.02); P('bowlTop', BOWL[0], BOWL[1] - hop, th * 0.02);
  P('plainSide', BOXP[0], BOXP[1] - hop * 0.7, th * 0.035, 1, 1, !hero); P('plain', BOXP[0], BOXP[1] - hop * 0.7, th * 0.035, 1, 1, !hero);
  P('mug', MUG[0], MUG[1] - hop * 0.5, 0);
  PR.steam.forEach((m, k) => { const u = ((tp * 0.42 + k / 3) % 1); m.visible = true; put(m, MUG[0] - 2 + 5 * Math.sin(u * 5 + k * 2), MUG[1] - 44 - u * 46, 0.2 * Math.sin(u * 6 + k), m.userData.z, 0.8 + 0.5 * u, 0.7 + 0.6 * u); m.material.opacity = 0.5 * Math.sin(Math.min(1, u * 1.15) * Math.PI); });
  const su = hero ? 1 : sketchU(tp), sk = Math.round(su * 400); if (sk !== padKey) { PR.pad.userData.redraw({ u: su }); padKey = sk; }
  const pu = smooth(7.88, 8.0, tp); P('pad', PAD.x - 10 * (1 - pu), PAD.y, PAD.rot, 1, PAD.sq, true, tp < 7.9 ? -4.2 : -1.9); // he pulls the pad out from under the letters
  const pen = pencilState(tp); if (pen) P('pencil', pen.tip[0], pen.tip[1], pen.rot, 1, pen.lying ? 0.6 : 1, true, pen.lying ? -1.6 : 23.8); else PR.pencil.visible = false;
  const wl = wallet(tp); P('wallet', wl.x, wl.y, wl.rot, 1, wl.sq, wl.vis, wl.held ? 23.8 : -3.4);
  for (let k = 0; k < 3; k++) { const l = letter(k, tp); if (l) P('letter' + k, l.x, l.y, l.rot, 1, l.sq); else PR['letter' + k].visible = false; }
  // ---- the payoff: two finished boxes and a price tag
  for (const n of ['boxO', 'boxM']) for (const s of ['Side', 'Top', '']) PR[n + s].visible = hero;
  PR.tag.visible = PR.tagString.visible = hero;
  if (hero) {
    const hb = heroBox(tp);
    P('boxOSide', hb.x, hb.y, hb.rot, BOXS, BOXS, true, 4.3); P('boxOTop', hb.x, hb.y, hb.rot, BOXS, BOXS, true, 4.35); P('boxO', hb.x, hb.y, hb.rot, BOXS, BOXS, true, 4.4);
    P('boxMSide', BOXM[0], BOXM[1], 0.02, BOXS, BOXS, true, -4.7); P('boxMTop', BOXM[0], BOXM[1], 0.02, BOXS, BOXS, true, -4.65); P('boxM', BOXM[0], BOXM[1], 0.02, BOXS, BOXS, true, -4.6);
    const tg = tagPos(tp), a = tg[2], tw = a * 0.35 + 0.05 * Math.sin((tp - C2) * 5);
    put(PR.tagString, tg[3], tg[4], a, 26, 1, TAG.len / 660); put(PR.tag, tg[0] - Math.sin(a + tw) * 30 * TAG.s, tg[1] + Math.cos(a + tw) * 30 * TAG.s, a + tw, 26.4, TAG.s, TAG.s);
  }
  // ---- a moth: the only thing in the wallet; it finds the lamp
  { const m0 = 2.58, vis = tp >= m0; PR.mothL.visible = PR.mothR.visible = vis;
    if (vis) { const w = tp - m0, go = smooth(0, 2.2, w), lx = ST.lamp.x + 58 * Math.cos(w * 2.1) + 14 * Math.sin(w * 5.3), ly = ST.lamp.y + ST.lamp.len + 14 + 30 * Math.sin(w * 2.9 + 1) + 8 * Math.sin(w * 7.1);
      const sx0 = 618 - 30 * Math.sin(w * 3), sy0 = 1130 - w * 60, x = lerp(sx0, lx, go), y = lerp(sy0, ly, go) - 60 * Math.sin(go * Math.PI), fl = ((f2 / 2) | 0) % 2 ? 1 : 0.35, r = 0.3 * Math.sin(w * 6);
      put(PR.mothL, x, y, r, 24.5, fl, 1); put(PR.mothR, x, y, r, 24.5, fl, 1); } }
  // ---- the room breathes
  const ck = ST.clock; put(ST.clockS, ck[0], ck[1], Math.floor(tp + 20) * Math.PI / 30, 4.0);
  ST.cityLights.forEach((m, k) => { m.visible = k === 3 ? tp > 6.1 : k === 7 ? tp < 11.2 : k === 10 ? (tp < 2.0 || tp > 8.3) : true; });
  ST.stars.forEach((m, k) => { const s = 1 + 0.3 * Math.sin(tp * 3 + k * 1.7); m.scale.set(s, s, 1); });
  ST.vines.forEach((v) => { let x = v.x, y = v.y, a = 0; v.leaves.forEach((m, k) => { a = 0.05 * Math.sin(tp * 1.3 + v.ph + k * 0.5) * (k + 1); put(m, x, y + k * 26, Math.PI + a + (k % 2 ? 0.5 : -0.5), m.position.z); x += Math.sin(a) * 26; }); });
  ST.fgLeaves.forEach((m) => { const [lx, ly, rot, ph] = m.userData.base; put(m, lx, ly, rot + 0.025 * Math.sin(tp * 1.1 + ph), m.position.z); });
  const mode = tvMode(tp), flash = tp >= 5.5 && tp < 5.57, key2 = mode + ':' + f2 + flash;
  if (key2 !== tvKey) { ST.screen.userData.redraw({ draw: (g) => { tvProgram(g, f2, mode); if (flash) { g.fillStyle = 'rgba(235,240,255,0.8)'; g.fillRect(-70, -53, 140, 106); } } }); tvKey = key2; }
  return { t, tp, shot, hero, flash, mode };
}

async function render(i, t) {
  const s = stage(i), c = dbg.zoom ? { x: +(dbg.cx || 500), y: +(dbg.cy || 1010), zoom: +dbg.zoom, focus: +(q.get('focus') || 0) } : camera(i), dist = D0 / c.zoom;
  camera3.position.set(c.x, -c.y, dist); camera3.rotation.set(0, 0, 0); camera3.updateMatrixWorld();
  // light and the lamp's swing are on ones
  const li = lights(t), sway = lampSway(t), L = ST.lamp, ca = Math.cos(sway), sa = Math.sin(sway);
  for (const m of L.parts) { const [ox, oy] = m.userData.off; m.position.x = L.x + ox * ca - oy * sa; m.position.y = -(L.y + ox * sa + oy * ca); m.rotation.z = -sway; }
  lampL.position.set(L.x - sa * (L.len + 90), -(L.y + ca * (L.len + 90)), 330); lampL.intensity = LAMP_I * li.lamp;
  L.bulb.material.color.setScalar(1.1 * li.lamp);
  const fl = 0.78 + 0.22 * noise1(t * 9.0, 3) + (s.flash ? 0.9 : 0);
  tvL.position.set(ST.tv.x, -ST.tv.y, 12); tvL.intensity = s.hero ? 0 : TV_I * fl * (s.mode ? 1.1 : 1); // in the last shot the second box stands in front of the tube tvL.color.setRGB(s.mode ? 0.72 : 0.6, s.mode ? 0.78 : 0.72, 1);
  ST.screen.material.color.setScalar(0.92 + 0.14 * noise1(t * 9.0, 3));
  key.intensity = KEY_I * li.key; amb.intensity = AMB_I * li.amb;
  key.position.copy(key.target.position).addScaledVector(KEYDIR, 2600); key.position.x += 26 * noise1(t * 0.6, 5); key.position.y += 18 * noise1(t * 0.5, 9);
  finMat.uniforms.warm.value = li.warm; finMat.uniforms.expo.value = li.expo;
  // shadows once, with everything on stage
  for (const k in G) G[k].visible = true; renderer.shadowMap.needsUpdate = true; renderer.setRenderTarget(rtTiny); renderer.clear(); renderer.render(scene, camera3);
  const df = dist - c.focus, coc = (zc) => Math.min(16 * K, BLUR_A * Math.abs(1 / df - 1 / (dist - zc)));
  drawGroup(G.bg, coc(camZ(-112)), true); drawGroup(G.mid, coc(0), false); drawGroup(G.fg, coc(camZ(130)), false);
  finMat.uniforms.t.value = rtAcc.texture; finMat.uniforms.time.value = i; fs(finMat, null);
}
window.KF = { width: W, height: H, fps: FPS, duration: DUR, canvas, render };
window.KF_READY = true;
