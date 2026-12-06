// "A line out the door": a Vox style cut paper collage explainer. Canvas 2D, every frame a pure function of t.
import { makeTimeline, clamp, sstep, hash, TAU, rng, E } from './lib.js';
import { C, setR, buildTiles, TILES, drawMarker, drawHighlight, drawScript, mk, tornRect } from './paper.js';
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
    ['KBebas', fs + 'bebas-neue/files/bebas-neue-latin-400-normal.woff2', { weight: '400' }],
    ['KFell', fs + 'im-fell-english/files/im-fell-english-latin-400-normal.woff2', { weight: '400' }],
    ['KType', fs + 'special-elite/files/special-elite-latin-400-normal.woff2', { weight: '400' }],
    ['KOswald', fs + 'oswald/files/oswald-latin-600-normal.woff2', { weight: '600' }],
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
  drawHighlight(x, -tw2 / 2 - 12, tw2 / 2 + 12, 60, 36, sstep(t0 + 0.5, t0 + 1.15, t), 77);
  x.font = '600 40px KInst'; x.fillStyle = C.brand;
  x.fillText('busier.ca', 0, 136);
}

async function boot() {
  const tlj = await (await fetch(q.get('tl') || '../timeline.json')).json(); // ?tl= only for local tests
  const tl = makeTimeline(tlj);
  await loadFonts();
  setR(S * 1.3);
  buildTiles();
  const sc = buildScene(tl);
  const grains = grainTiles();
  const kraft = ctx.createPattern(TILES.ground, 'repeat');
  kraft.setTransform(new DOMMatrix().scale(0.8));
  const lamp = ctx.createRadialGradient(W * 0.25, H * 0.16, 0, W * 0.25, H * 0.16, H * 0.95);
  lamp.addColorStop(0, 'rgba(255,226,180,0.22)'); lamp.addColorStop(0.5, 'rgba(255,226,180,0.07)'); lamp.addColorStop(1, 'rgba(255,226,180,0)');
  const vig = ctx.createRadialGradient(W * 0.46, H * 0.42, H * 0.3, W * 0.46, H * 0.45, H * 0.82);
  vig.addColorStop(0, 'rgba(255,255,255,1)'); vig.addColorStop(1, 'rgba(70,92,88,1)');

  const ID = new DOMMatrix();
  let CAM = ID;
  function drawSprite(Sp, M, lift, alpha) {
    const ctx = ctxW;
    const ext = [-(Sp.w / 2 + Sp.pad), -(Sp.h / 2 + Sp.pad), Sp.w + 2 * Sp.pad, Sp.h + 2 * Sp.pad];
    ctx.setTransform(CAM.translate(5 + 18 * lift, 8 + 26 * lift).multiply(M).scale(1 + 0.03 * lift));
    ctx.globalAlpha = alpha * (0.5 - 0.22 * lift);
    if (!Sp.noShadow) ctx.drawImage(Sp.sh, ...ext);
    const m = CAM.translate(-2 * lift, -6 * lift).multiply(M).scale(1 + 0.028 * lift);
    ctx.setTransform(m); ctx.globalAlpha = alpha;
    ctx.drawImage(Sp.img, ...ext);
    ctx.globalAlpha = 1;
    return m;
  }

  const acc = mk(W, H), actx = acc.getContext('2d');
  function render(i, t) {
    const cam0 = sc.camera(t), g = cam0.glide;
    const n = g > 0.08 ? Math.max(2, Math.round(2 + g * 4)) : 1;
    if (n === 1) drawWorld(ctx, i, t);
    else { // camera motion blur over a 180 degree shutter during glides
      for (let k = 0; k < n; k++) {
        const tk = clamp(t + (k / (n - 1) - 0.5) / 60, cam0.lo, cam0.hi - 1e-4); // never blur across a cut
        drawWorld(actx, i + (k + 1) / (n + 1), tk);
        ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'source-over';
        ctx.globalAlpha = 1 / (k + 1); ctx.drawImage(acc, 0, 0);
      }
      ctx.globalAlpha = 1;
    }
    overlays(t);
  }
  let ctxW = ctx;
  function drawWorld(target, i, t) {
    ctxW = target;
    const ctx = target;
    const cam = sc.camera(t);
    const z = cam.z * S, cs = Math.cos(cam.r) * z, sn = Math.sin(cam.r) * z;
    CAM = new DOMMatrix([cs, sn, -sn, cs, F[0] * S - (cs * cam.x - sn * cam.y), F[1] * S - (sn * cam.x + cs * cam.y)]);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
    ctx.setTransform(CAM);
    ctx.fillStyle = kraft;
    ctx.fillRect(cam.x - 1700 / cam.z, cam.y - 1900 / cam.z, 3400 / cam.z, 3800 / cam.z);
    const vx = 640 / cam.z, vy = 1180 / cam.z;
    // background scraps (resting, no jitter)
    for (const b of sc.bg) {
      if (Math.abs(b.x - cam.x) > vx + 700 || Math.abs(b.y - cam.y) > vy + 700) continue;
      drawSprite(b.S, new DOMMatrix().translate(b.x, b.y).rotate(b.r * 180 / Math.PI).scale(b.s), 0, 1);
    }
    // props and annotations in depth order
    const frame = i;
    const worldM = (p) => {
      if (p._f === frame) return p;
      const ps = pose(p, t);
      let M = ID, vis = ps.vis;
      if (p.parent) { const pp = worldM(p.parent); M = pp._Mw; vis = vis && pp._vis; }
      p._Mw = M.translate(p.x + ps.dx, p.y + ps.dy).rotate((p.r + ps.dr) * 180 / Math.PI).scale(p.s * (1 + ps.ds));
      p._vis = vis; p._ps = ps; p._f = frame; p._drawn = false;
      return p;
    };
    const items = [];
    for (const p of sc.props) { worldM(p); items.push(p); }
    for (const a of sc.annos) items.push(a);
    items.sort((a, b) => a.z - b.z);
    for (const it of items) {
      if (it.S !== undefined || it.draw) { // a prop
        const p = it;
        if (!p._vis) continue;
        const M = p._Mw;
        if (Math.abs(M.e - cam.x) > vx + 700 || Math.abs(M.f - cam.y) > vy + 700) continue;
        const alpha = p.alpha ? p.alpha(t, p._ps.tq) : 1;
        if (alpha <= 0) continue;
        if (p.draw) {
          ctx.setTransform(CAM.multiply(M));
          p.draw(ctx, t, p._ps.tq, { sprite: (x, ox, oy, lift) => drawSprite(p.S, M.translate(ox, oy), lift, 1) });
          p._M = CAM.multiply(M); p._drawn = true;
        } else {
          p._M = drawSprite(p.S, M, p._ps.lift, alpha); p._drawn = true;
          if (p.live) { ctx.setTransform(p._M); p.live(ctx, t, p._ps.tq); }
        }
      } else { // an annotation
        const a = it;
        if (t < a.t0) continue;
        if (a.anchor) { const p = sc.byId[a.anchor]; if (!p._drawn) continue; ctx.setTransform(p._M); } else ctx.setTransform(CAM);
        let pr = a.kind === 'lockup' ? 1 : sstep(a.t0, a.t1, t);
        if (a.off !== undefined) pr *= 1 - sstep(a.off, a.off + 0.25, t);
        if (a.kind === 'mk') drawMarker(ctx, a.strokes, pr, { w: a.w, col: a.col });
        else if (a.kind === 'hi') drawHighlight(ctx, a.x0, a.x1, a.y, a.h, pr, a.seed || 1);
        else if (a.kind === 'txt') drawScript(ctx, a.text, a.x, a.y, a.size, pr, { col: a.col, rot: a.rot || 0, align: a.align || 'left' });
        else if (a.kind === 'lockup') drawLockup(ctx, t, a.tH);
      }
    }
  }
  // torn paper wipes that hide the cut on every beat start
  const WIPE = 0.5, wipeTiles = ['hot', 'news', 'teal', 'foil', 'butcher', 'hot', 'news'];
  const edges = sc.cuts.map((_, b) => { const r = rng(70 + b), a = [], c = []; let d = 0, e = 0;
    for (let i = 0; i <= 60; i++) { d = d * 0.85 + (r() - 0.5) * 22; e = e * 0.85 + (r() - 0.5) * 22; a.push(d + (r() - 0.5) * 9); c.push(e + (r() - 0.5) * 9); } return [a, c]; });
  const wipePat = {};
  function drawWipe(t) {
    for (let b = 1; b < sc.cuts.length; b++) {
      const u = (t - (sc.cuts[b] - WIPE / 2)) / WIPE;
      if (u <= 0 || u >= 1) continue;
      const dir = (b - 1) % 4; // 0 up, 1 left, 2 down, 3 right
      const horiz = dir % 2 === 1, Lm = horiz ? W : H, Cm = horiz ? H : W;
      const k = E.inOutCubic(u);
      const len = Lm * 1.3, p = (1.05 - 2.45 * k) * Lm; // lead edge position along the travel axis
      const [ea, ec] = edges[b];
      const pt = (i, off, edge) => { const c = (i / 60) * Cm * 1.04 - Cm * 0.02, l = off + edge[i] * S; const forward = dir === 0 || dir === 1; const v = forward ? l : Lm - l; return horiz ? [v, c] : [c, v]; };
      const poly = new Path2D();
      for (let i = 0; i <= 60; i++) { const q = pt(i, p, ea); i ? poly.lineTo(q[0], q[1]) : poly.moveTo(q[0], q[1]); }
      for (let i = 60; i >= 0; i--) { const q = pt(i, p + len, ec); poly.lineTo(q[0], q[1]); }
      poly.closePath();
      const key = wipeTiles[(b - 1) % wipeTiles.length];
      if (!wipePat[key]) { wipePat[key] = ctx.createPattern(TILES[key], 'repeat'); wipePat[key].setTransform(new DOMMatrix().scale(S * 1.2)); }
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      const sh = 26 * S, sdx = horiz ? (dir === 1 ? sh : -sh) : 0, sdy = horiz ? 0 : (dir === 0 ? sh : -sh);
      ctx.save(); ctx.translate(sdx * 0.6, sdy * 0.6); ctx.filter = `blur(${(10 * S).toFixed(1)}px)`; ctx.fillStyle = 'rgba(10,25,22,0.45)'; ctx.fill(poly); ctx.restore();
      ctx.fillStyle = wipePat[key]; ctx.fill(poly);
      // the white paper core along both torn edges
      ctx.lineWidth = 5 * S; ctx.strokeStyle = C.fringe; ctx.lineJoin = 'round';
      for (const [off, edge] of [[p, ea], [p + len, ec]]) { ctx.beginPath(); for (let i = 0; i <= 60; i++) { const q = pt(i, off, edge); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); } ctx.stroke(); }
    }
  }
  function overlays(t) {
    drawWipe(t);
    // light, vignette, paper grain boil (screen space)
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = lamp; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = vig; ctx.fillRect(0, 0, W, H);
    const step = Math.floor(t * 12 + 1e-4);
    const gp = ctx.createPattern(grains[step % 3], 'repeat');
    gp.setTransform(new DOMMatrix().translate(Math.floor(hash(step, 1) * 256), Math.floor(hash(step, 2) * 256)).scale(Math.max(1, S)));
    ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.16; ctx.fillStyle = gp; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  }

  if (tl.missing.length) console.error('timeline misses: ' + tl.missing.join(', ')); else console.log('timeline: all word lookups found');
  window.KF = { width: W, height: H, fps: 30, duration: tl.duration, canvas, render: async (i, t) => render(i, t) };
  window.KF_READY = true;
}

boot().catch((e) => { console.error('boot failed', e && e.stack || e); });
