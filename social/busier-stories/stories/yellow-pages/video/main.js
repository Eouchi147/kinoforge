// "Fifty names, no numbers": a Vox style paper collage explainer. Canvas 2D, every frame a pure function of t.
// Engine copied from stories/dominos/video/main.js (sprites, 12 fps piece stepping, grain, lockup); new here: page flips
// over the spine at the left edge and dives (a zoom through a doorway or a screen with a short motion blur).
import { makeTimeline, clamp, sstep, hash, TAU, rng, E, lerp } from './lib.js';
import { C, setR, buildTiles, TILES, drawMarker, drawHighlight, drawScript, mk, tilePattern } from './paper.js';
import { buildScene, pose, F } from './scene.js';

const q = new URLSearchParams(location.search);
const W = +q.get('w') || 1080, H = +q.get('h') || 1920;
const S = W / 1080;
const canvas = document.createElement('canvas');
canvas.width = W; canvas.height = H;
canvas.style.cssText = 'display:block;width:100vw;height:auto';
document.body.appendChild(canvas);
const ctx = canvas.getContext('2d');

async function loadFonts() {
  const fs = '/harness/node_modules/@fontsource/';
  const list = [
    ['KFell', fs + 'im-fell-english/files/im-fell-english-latin-400-normal.woff2', { weight: '400' }],
    ['KFell', fs + 'im-fell-english/files/im-fell-english-latin-400-italic.woff2', { weight: '400', style: 'italic' }],
    ['KCinzel', fs + 'cinzel/files/cinzel-latin-900-normal.woff2', { weight: '900' }],
    ['KOswald', fs + 'oswald/files/oswald-latin-600-normal.woff2', { weight: '600' }],
    ['KOswald', fs + 'oswald/files/oswald-latin-700-normal.woff2', { weight: '700' }],
    ['KMarker', fs + 'permanent-marker/files/permanent-marker-latin-400-normal.woff2', { weight: '400' }],
    ['KInst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
  ];
  await Promise.all(list.map(async ([fam, url, desc]) => { const f = new FontFace(fam, `url(${url})`, desc); await f.load(); document.fonts.add(f); }));
  await document.fonts.ready;
}

function grainTiles() {
  const out = [];
  for (let k = 0; k < 3; k++) {
    const c = mk(256, 256), x = c.getContext('2d'), id = x.createImageData(256, 256), r = rng(900 + k);
    for (let i = 0; i < 256 * 256; i++) { const v = 128 + (r() - 0.5) * 120; id.data[i * 4] = v; id.data[i * 4 + 1] = v; id.data[i * 4 + 2] = v; id.data[i * 4 + 3] = 255; }
    x.putImageData(id, 0, 0); out.push(c);
  }
  return out;
}

// the Busier lockup, drawn as vector: ring (stroke 18% of its diameter), node at 45 degrees upper right, wordmark, lines
function drawLockup(x, t, t0) {
  const D = 118, sw = D * 0.18, rr = (D - sw) / 2;
  x.font = '600 106px KInst';
  const tw = x.measureText('Busier').width, gap = 30, total = D + gap + tw, sx = -total / 2, cx = sx + D / 2, cy = -74;
  x.lineWidth = sw; x.strokeStyle = C.brand; x.beginPath(); x.arc(cx, cy, rr, 0, TAU); x.stroke();
  x.fillStyle = C.node; x.beginPath(); x.arc(cx + rr * Math.SQRT1_2, cy - rr * Math.SQRT1_2, D * 0.12, 0, TAU); x.fill();
  x.fillStyle = C.ink; x.textAlign = 'left'; x.textBaseline = 'alphabetic';
  x.fillText('Busier', sx + D + gap, cy + 38);
  x.font = '500 46px KInst'; x.textAlign = 'center';
  const tag = 'More booked customers.', tw2 = x.measureText(tag).width;
  x.fillText(tag, 0, 70);
  drawHighlight(x, -tw2 / 2 - 12, tw2 / 2 + 12, 60, 36, sstep(t0 + 0.5, t0 + 1.15, t), 77, '#ffd84a');
  x.font = '600 40px KInst'; x.fillStyle = C.brand;
  x.fillText('busier.ca', 0, 136);
}

async function boot() {
  const tlj = await (await fetch('../timeline.json')).json();
  const tl = makeTimeline(tlj);
  await loadFonts();
  setR(S * 1.3);
  buildTiles();
  const sc = buildScene(tl);
  const grains = grainTiles();
  const desk = ctx.createPattern(TILES.blotter, 'repeat');
  desk.setTransform(new DOMMatrix().scale(0.8));
  const lamp = ctx.createRadialGradient(W * 0.25, H * 0.16, 0, W * 0.25, H * 0.16, H * 0.95);
  lamp.addColorStop(0, 'rgba(255,238,205,0.22)'); lamp.addColorStop(0.5, 'rgba(255,238,205,0.06)'); lamp.addColorStop(1, 'rgba(255,238,205,0)');
  const vig = ctx.createRadialGradient(W * 0.46, H * 0.42, H * 0.3, W * 0.46, H * 0.45, H * 0.82);
  vig.addColorStop(0, 'rgba(255,255,255,1)'); vig.addColorStop(1, 'rgba(110,92,84,1)');
  const pats = {};

  const ID = new DOMMatrix();
  let CAM = ID, ctxW = ctx;
  function drawSprite(Sp, M, lift, alpha) {
    const ctx = ctxW;
    const ext = [-(Sp.w / 2 + Sp.pad), -(Sp.h / 2 + Sp.pad), Sp.w + 2 * Sp.pad, Sp.h + 2 * Sp.pad];
    ctx.setTransform(CAM.translate(5 + 18 * lift, 8 + 26 * lift).multiply(M).scale(1 + 0.03 * lift));
    ctx.globalAlpha = alpha * (0.5 - 0.22 * lift);
    ctx.drawImage(Sp.sh, ...ext);
    const m = CAM.translate(-2 * lift, -6 * lift).multiply(M).scale(1 + 0.028 * lift);
    ctx.setTransform(m); ctx.globalAlpha = alpha;
    ctx.drawImage(Sp.img, ...ext);
    ctx.globalAlpha = 1;
    return m;
  }

  const acc = mk(W, H), actx = acc.getContext('2d');
  const sub = mk(W, H), sctx = sub.getContext('2d');
  const zoomAbout = (cam, p, m) => ({ ...cam, x: p[0] + (cam.x - p[0]) / m, y: p[1] + (cam.y - p[1]) / m, z: cam.z * m });
  const toScreen = (cam, p) => [F[0] * S + cam.z * S * (p[0] - cam.x), F[1] * S + cam.z * S * (p[1] - cam.y)];

  function render(i, t) {
    const tr = sc.trans.find((r) => t >= r.t0 && t < r.t1);
    if (!tr) drawWorld(ctx, i, t, sc.camera(t));
    else if (tr.kind === 'flip') flip(i, t, tr);
    else dive(i, t, tr);
    overlays(t);
  }

  // a page turns over the spine at the left edge: the outgoing frame, cut in vertical strips, curls up toward the viewer
  function flip(i, t, tr) {
    const u = clamp((t - tr.t0) / (tr.t1 - tr.t0));
    drawWorld(ctx, i, t, sc.camera(tr.t1));
    drawWorld(actx, i, t, sc.camera(tr.t0));
    const th = (Math.PI / 2 + 0.08) * E.inOutSine(u), bend = 0.55 * Math.sin(Math.PI * u);
    const N = 40, Dp = 2.3 * W, cy = H * 0.5;
    const xs = [0], zs = [0];
    for (let k = 0; k < N; k++) { const f = (k + 0.5) / N, a = th + bend * f * f; xs.push(xs[k] + Math.cos(a) * W / N); zs.push(zs[k] + Math.sin(a) * W / N); }
    const P = xs.map((x0, k) => { const f = Dp / Math.max(200, Dp - zs[k]); return [x0 * f, f]; });
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    // the shadow the lifting page casts on the next page
    const ex = P[N][0];
    ctx.globalAlpha = 1;
    const sh = ctx.createLinearGradient(Math.max(0, ex), 0, Math.max(0, ex) + 260 * S, 0);
    const sa = 0.42 * Math.sin(Math.min(th, Math.PI / 2)) + 0.1;
    sh.addColorStop(0, `rgba(30,20,5,${sa})`); sh.addColorStop(1, 'rgba(30,20,5,0)');
    ctx.fillStyle = sh; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = `rgba(30,20,5,${0.18 * Math.sin(Math.PI * u)})`; ctx.fillRect(0, 0, W, H);
    for (let k = 0; k < N; k++) {
      const [x0, f0] = P[k], [x1, f1] = P[k + 1];
      if (x1 - x0 < 0.5) continue;
      const f = (f0 + f1) / 2, a = th + bend * ((k + 0.5) / N) ** 2;
      const sx = k * W / N, sw = W / N;
      ctx.drawImage(acc, sx, 0, sw, H, x0, cy - cy * f, x1 - x0 + 1, H * f);
      const shade = 0.5 * (1 - Math.cos(Math.min(a, Math.PI / 2)));
      ctx.fillStyle = `rgba(40,25,5,${shade * 0.55})`; ctx.fillRect(x0, cy - cy * f, x1 - x0 + 1, H * f);
      const glint = Math.max(0, Math.sin(a * 2)) * 0.12 * Math.sin(Math.PI * u);
      if (glint > 0.005) { ctx.fillStyle = `rgba(255,248,225,${glint})`; ctx.fillRect(x0, cy - cy * f, x1 - x0 + 1, H * f); }
    }
  }

  // a dive: zoom hard into a point of the outgoing station, then out of the matching point of the next, motion blurred
  function dive(i, t, tr) {
    const camA = sc.camera(tr.t0), camB = sc.camera(tr.t1);
    const sA = toScreen(camA, tr.pa), sB = toScreen(camB, tr.pb);
    const n = 4;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    for (let s = 0; s < n; s++) {
      const tk = t + (s / (n - 1) - 0.5) / 45;
      const u = clamp((tk - tr.t0) / (tr.t1 - tr.t0));
      const frame = (cam, p, m, target) => {
        let c = zoomAbout(cam, p, m);
        return c;
      };
      // outgoing: push in about pa
      const mA = 1 + (tr.m - 1) * E.inCubic(clamp(u / 0.55));
      // incoming: start zoomed out about pb with pb on pa's screen spot, ease to the real camera
      const v = clamp((u - 0.45) / 0.55), mB = lerp(tr.m0 || 0.6, 1, E.outCubic(v));
      const fade = sstep(0.42, 0.58, u);
      if (fade < 1) drawWorld(sctx, i + s / n, tk, frame(camA, tr.pa, mA));
      if (fade > 0) {
        const c = frame(camB, tr.pb, mB), k = E.outCubic(v);
        const off = [(sA[0] - sB[0]) * (1 - k), (sA[1] - sB[1]) * (1 - k)];
        c.x -= off[0] / (c.z * S); c.y -= off[1] / (c.z * S);
        if (fade >= 1) drawWorld(sctx, i + s / n, tk, c);
        else { drawWorld(actx, i + s / n, tk, c); sctx.setTransform(1, 0, 0, 1, 0, 0); sctx.globalAlpha = fade; sctx.globalCompositeOperation = 'source-over'; sctx.drawImage(acc, 0, 0); sctx.globalAlpha = 1; }
      }
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha = 1 / (s + 1); ctx.drawImage(sub, 0, 0);
    }
    ctx.globalAlpha = 1;
  }

  function drawWorld(target, i, t, cam) {
    ctxW = target;
    const ctx = target;
    const z = cam.z * S, cs = Math.cos(cam.r) * z, sn = Math.sin(cam.r) * z;
    CAM = new DOMMatrix([cs, sn, -sn, cs, F[0] * S - (cs * cam.x - sn * cam.y), F[1] * S - (sn * cam.x + cs * cam.y)]);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
    ctx.setTransform(CAM);
    ctx.fillStyle = desk;
    ctx.fillRect(cam.x - 1700 / cam.z, cam.y - 1900 / cam.z, 3400 / cam.z, 3800 / cam.z);
    const vx = 640 / cam.z, vy = 1180 / cam.z;
    for (const b of sc.bg) {
      if (Math.abs(b.x - cam.x) > vx + 700 || Math.abs(b.y - cam.y) > vy + 700) continue;
      drawSprite(b.S, new DOMMatrix().translate(b.x, b.y).rotate(b.r * 180 / Math.PI).scale(b.s), 0, 1);
    }
    const frame = i;
    const worldM = (p) => {
      if (p._f === frame) return p;
      const ps = pose(p, t);
      let M = ID, vis = ps.vis;
      if (p.parent) { const pp = worldM(p.parent); M = pp._Mw; vis = vis && pp._vis; }
      p._Mw = M.translate(p.x + ps.dx, p.y + ps.dy).rotate((p.r + ps.dr) * 180 / Math.PI).scale(p.s * (1 + ps.ds));
      p._vis = vis; p._ps = ps; p._f = frame;
      return p;
    };
    const items = [];
    for (const p of sc.props) { worldM(p); p._drawn = false; items.push(p); }
    for (const a of sc.annos) items.push(a);
    items.sort((a, b) => a.z - b.z);
    for (const it of items) {
      if (it.S !== undefined || it.draw) { // a prop
        const p = it;
        if (!p._vis) continue;
        const M = p._Mw;
        if (Math.abs(M.e - cam.x) > vx + 900 || Math.abs(M.f - cam.y) > vy + 1300) continue;
        const alpha = p.alpha ? p.alpha(t, p._ps.tq) : 1;
        if (alpha <= 0) continue;
        if (p.draw) {
          ctx.setTransform(CAM.multiply(M));
          p.draw(ctx, t, p._ps.tq, {
            sprite: (x, ox, oy, lift) => drawSprite(p.S, M.translate(ox, oy), lift, 1),
            spr: (Sp, local, lift, a) => drawSprite(Sp, M.multiply(local), lift, a),
            pat: (key) => (pats[key] ||= tilePattern(ctx, key, 7)),
          });
          ctx.globalAlpha = 1;
          p._M = CAM.multiply(M); p._drawn = true;
        } else {
          p._M = drawSprite(p.S, M, p._ps.lift, alpha); p._drawn = true;
          if (p.live) { ctx.setTransform(p._M); ctx.globalAlpha = alpha; p.live(ctx, t, p._ps.tq); ctx.globalAlpha = 1; }
        }
      } else { // an annotation
        const a = it;
        if (t < a.t0) continue;
        if (a.anchor) { const p = sc.byId[a.anchor]; if (!p._drawn) continue; ctx.setTransform(p._M); } else ctx.setTransform(CAM);
        let pr = a.kind === 'lockup' ? 1 : sstep(a.t0, a.t1, t);
        if (a.off !== undefined) pr *= 1 - sstep(a.off, a.off + 0.25, t);
        if (pr <= 0) continue;
        if (a.kind === 'mk') drawMarker(ctx, a.strokes, pr, { w: a.w, col: a.col });
        else if (a.kind === 'hi') drawHighlight(ctx, a.x0, a.x1, a.y, a.h, pr, a.seed || 1);
        else if (a.kind === 'txt') drawScript(ctx, a.text, a.x, a.y, a.size, pr, { col: a.col, rot: a.rot || 0, align: a.align || 'left', font: a.font || 'KMarker' });
        else if (a.kind === 'lockup') drawLockup(ctx, t, a.tH);
      }
    }
  }
  function overlays(t) {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1;
    const dusk = sc.tint(t);
    if (dusk > 0.001) { ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(40,55,105,${dusk})`; ctx.fillRect(0, 0, W, H); }
    ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = lamp; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = vig; ctx.fillRect(0, 0, W, H);
    const step = Math.floor(t * 12 + 1e-4);
    const gp = ctx.createPattern(grains[step % 3], 'repeat');
    gp.setTransform(new DOMMatrix().translate(Math.floor(hash(step, 1) * 256), Math.floor(hash(step, 2) * 256)).scale(Math.max(1, S)));
    ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.15; ctx.fillStyle = gp; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  }

  if (tl.missing.length) console.error('timeline misses: ' + tl.missing.join(', ')); else console.log('timeline: all word lookups found');
  window.KF = { width: W, height: H, fps: 30, duration: tl.duration, canvas, render: async (i, t) => render(i, t) };
  window.KF_READY = true;
}

boot().catch((e) => { console.error('boot failed', e && e.stack || e); window.KF_FAIL = String(e); });
