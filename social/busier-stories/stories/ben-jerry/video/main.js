// THE FIVE DOLLAR COURSE: cut-paper puppet theatre in three.js. 1080x1920, 30 fps, length from timeline.json.
// Everything is keyed to the words in ../timeline.json (looked up by text and beat in act.js), so a re-voiced
// narration re-times the film with no code edits. Shot and set plan: the comment at the top of act.js.
import * as THREE from 'three';
import { D0, camZ, noise1 } from './paper.js';
import { buildStocks, makeLayers, LAYERS } from './sets.js';
import { buildAct } from './act.js';

const q = new URLSearchParams(location.search);
const W = +q.get('w') || 1080, H = +q.get('h') || 1920, FPS = 30, K = W / 1080;
const TL = await (await fetch(new URL('../timeline.json', location.href))).json();
const DUR = TL.duration;

const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H; document.body.appendChild(canvas);
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, alpha: false, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = false; renderer.autoClear = false;

const scene = new THREE.Scene();
const G = { bg: new THREE.Group(), mid: new THREE.Group(), fg: new THREE.Group() }; scene.add(G.bg, G.mid, G.fg);
const layer = (parent, z) => { const s = (D0 - camZ(z)) / D0, g = new THREE.Group(); g.position.set(540 * (1 - s), -1000 * (1 - s), z); g.scale.set(s, s, 1); g.userData.z = z; parent.add(g); return g; };
const camera3 = new THREE.PerspectiveCamera(2 * Math.atan(960 / D0) * 180 / Math.PI, W / H, 200, 9000);

// ---- lights: a key (shadows), an ambient fill, one practical point light per set
const key = new THREE.DirectionalLight(0xfff0dc, 1.25); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
Object.assign(key.shadow.camera, { left: -1300, right: 1300, top: 1500, bottom: -1500, near: 800, far: 4600 }); key.shadow.bias = -0.0005; key.shadow.radius = 2.2; key.shadow.camera.updateProjectionMatrix();
key.target.position.set(540, -1050, 0); scene.add(key, key.target);
const amb = new THREE.AmbientLight(0x6480c8, 0.62); scene.add(amb);
const prac = new THREE.PointLight(0xffc98a, 1.5e6, 0, 2); scene.add(prac);

// ---- post: multiplane (each depth group renders to its own target, gets its own defocus, then they stack)
const rtOpt = { type: THREE.HalfFloatType, format: THREE.RGBAFormat, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: true };
const rtA = new THREE.WebGLRenderTarget(W, H, rtOpt), rtB = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, depthBuffer: false }), rtC = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, depthBuffer: false }), rtAcc = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, depthBuffer: false });
const rtTiny = new THREE.WebGLRenderTarget(8, 8, { depthBuffer: true });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsScene = new THREE.Scene(), fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); fsScene.add(fsQuad);
const VS = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const blurMat = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, d: { value: new THREE.Vector2() } }, vertexShader: VS, depthTest: false, depthWrite: false, blending: THREE.NoBlending,
  fragmentShader: 'uniform sampler2D t; uniform vec2 d; varying vec2 vUv; void main(){ vec4 s = vec4(0.0); float n = 0.0; for (int i = -6; i <= 6; i++) { float w = exp(-float(i * i) / 18.0); s += w * texture2D(t, vUv + d * float(i)); n += w; } gl_FragColor = s / n; }' });
const copyMat = new THREE.ShaderMaterial({ uniforms: { t: { value: null } }, vertexShader: VS, depthTest: false, depthWrite: false, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
  fragmentShader: 'uniform sampler2D t; varying vec2 vUv; void main(){ gl_FragColor = texture2D(t, vUv); }' });
const finMat = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, time: { value: 0 }, res: { value: new THREE.Vector2(W, H) }, vig: { value: 0.5 }, expo: { value: 1 }, warm: { value: 0 } }, vertexShader: VS, depthTest: false, depthWrite: false, blending: THREE.NoBlending,
  fragmentShader: `uniform sampler2D t; uniform float time, vig, expo, warm; uniform vec2 res; varying vec2 vUv;
    float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    void main(){ vec3 c = texture2D(t, vUv).rgb * expo;
      vec2 p = (vUv - vec2(0.45, 0.56)) * vec2(1.0, 1.55); float v = smoothstep(0.30, 1.05, length(p)); c *= 1.0 - vig * v;
      c *= mix(vec3(1.0), vec3(1.06, 1.0, 0.92), warm);
      c = c / (1.0 + 0.22 * c) * 1.22;
      c = pow(max(c, 0.0), vec3(1.0 / 2.2));
      c = mix(c, c * c * (3.0 - 2.0 * c), 0.22);
      float g = hash(floor(vUv * res / 1.5) + fract(time * 7.13) * 91.0) - 0.5; c += g * 0.026;
      gl_FragColor = vec4(c, 1.0); }` });
function fs(mat, target) { fsQuad.material = mat; renderer.setRenderTarget(target); renderer.render(fsScene, fsCam); }
function drawPass(show, blurPx, first) { // show: () => sets visibility for this pass
  show();
  renderer.setRenderTarget(rtA); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera3);
  let src = rtA;
  if (blurPx > 0.6) { blurMat.uniforms.t.value = rtA.texture; blurMat.uniforms.d.value.set(blurPx / 6 / W, 0); fs(blurMat, rtB); blurMat.uniforms.t.value = rtB.texture; blurMat.uniforms.d.value.set(0, blurPx / 6 / H); fs(blurMat, rtC); src = rtC; }
  copyMat.uniforms.t.value = src.texture; renderer.setRenderTarget(rtAcc); if (first) { renderer.setClearColor(0x000000, 1); renderer.clear(); } fs(copyMat, rtAcc);
}

// ---- build (fonts first: words are drawn into the paper once)
for (const f of ['700 20px "Playfair Display"', '900 20px "Playfair Display"', '600 20px "Cormorant Garamond"', '700 20px "Cormorant Garamond"', '500 20px "Oswald"', '700 20px "Oswald"', '400 20px "Bebas Neue"', '400 20px "Permanent Marker"', '600 20px "Instrument Sans"', '500 20px "Instrument Sans"']) await document.fonts.load(f);
await document.fonts.ready;
buildStocks();
makeLayers({ layer, G });
const ACT = buildAct(TL, { FPS });
const BLUR_A = 1.25e5 * K;

async function render(i, t) {
  const st = ACT.stage(i), c = ACT.camera(i), dist = D0 / c.zoom;
  camera3.position.set(c.x, -c.y, dist); camera3.rotation.set(0, 0, 0); camera3.updateMatrixWorld();
  const li = ACT.lights(t);
  key.color.setRGB(...li.keyCol); key.intensity = 1.5 * li.key; amb.color.setRGB(...li.ambCol); amb.intensity = 0.66 * li.amb;
  key.position.copy(key.target.position).addScaledVector(new THREE.Vector3(...li.keyDir).normalize(), 2800); key.position.x += 26 * noise1(t * 0.6, 5); key.position.y += 18 * noise1(t * 0.5, 9);
  prac.position.set(li.prac.x, -li.prac.y, li.prac.z); prac.color.setRGB(...li.prac.col); prac.intensity = li.prac.i;
  finMat.uniforms.warm.value = li.warm; finMat.uniforms.expo.value = li.expo; finMat.uniforms.vig.value = li.vig;
  // shadows once, with everything on stage
  for (const k in G) G[k].visible = true; renderer.shadowMap.needsUpdate = true; renderer.setRenderTarget(rtTiny); renderer.clear(); renderer.render(scene, camera3);
  const df = dist - c.focus, coc = (zc) => Math.min(16 * K, BLUR_A * Math.abs(1 / df - 1 / (dist - zc)));
  const only = (g) => () => { for (const k in G) G[k].visible = G[k] === g; };
  if (st.over) { // a page is turning: everything else first, then the turning set on top of it
    const ov = st.over, hideOv = (v) => { for (const k in ov.w) ov.w[k].outer.visible = v; };
    const others = (v) => { for (const L of Object.values(LAYERS)) for (const ch of L.children) ch.visible = v ? ch.userData.vis0 : false; };
    for (const L of Object.values(LAYERS)) for (const ch of L.children) ch.userData.vis0 = ch.visible;
    drawPass(() => { only(G.bg)(); hideOv(false); }, coc(camZ(-118)), true); drawPass(() => { only(G.mid)(); }, coc(0), false);
    drawPass(() => { only(G.bg)(); others(false); hideOv(true); }, coc(camZ(-118)), false); drawPass(() => { only(G.mid)(); }, coc(0), false);
    others(true); drawPass(only(G.fg), coc(camZ(130)), false);
  } else {
    drawPass(only(G.bg), coc(camZ(-118)), true); drawPass(only(G.mid), coc(0), false); drawPass(only(G.fg), coc(camZ(130)), false);
  }
  finMat.uniforms.t.value = rtAcc.texture; finMat.uniforms.time.value = i; fs(finMat, null);
}
window.KF = { width: W, height: H, fps: FPS, duration: DUR, canvas, render };
window.KF_READY = true;
