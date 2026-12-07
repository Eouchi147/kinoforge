// engine.js: the "Explain" engine for the five teaching series (Zero to found, Fix this website, Myth or fact,
// By the numbers, Owner asks). Same contract as After hours: a story page calls boot(); the engine loads
// script.json, timeline.json, plan.json and render.json, resolves every cue to a spoken word (never a second),
// dry-runs every scene so an unknown kind or an on-screen word the narration does not say throws at load, and
// exposes window.KF. Frames are a pure function of time.
// Each series has its own theme (palette, fonts, background, transition) so the five never read as one template.
import { c, setCtx, clamp, lerp, E, rgba, setNarration, makeGrain, grain, norm } from '../afterhours/core.js';
import { makeResolver } from '../afterhours/engine.js';
import { KINDS, THEMES, chips, setTL } from './kinds.js';

const FPS = 30;
let W, H, S0, canvas, ctx0, buf, bctx, TL, PLAN, RJ, SC, TH, SCRIPT;

// "@word", "@b3:word", "@word#2", "@word^end": a spoken word; anything else is a plain value
function resolveDeep(v, beat, R, ctx) {
  if (typeof v === 'string' && v[0] === '@') return R(v.slice(1), beat, ctx);
  if (Array.isArray(v)) return v.map((x) => resolveDeep(x, beat, R, ctx));
  if (v && typeof v === 'object') { const o = {}; for (const [k, x] of Object.entries(v)) o[k] = resolveDeep(x, beat, R, ctx); return o; }
  return v;
}

function compile(plan, tl) {
  const R = makeResolver(tl);
  const base = [], over = [];
  (plan.scenes || []).forEach((s, i) => {
    const ctx = `(scene ${i}, ${s.kind})`;
    if (!KINDS[s.kind]) throw new Error(`unknown scene kind "${s.kind}" ${ctx}; known: ${Object.keys(KINDS).join(', ')}`);
    if (s.beat == null || !tl.beats[s.beat]) throw new Error(`scene needs a beat that exists ${ctx}`);
    const r = resolveDeep(s, s.beat, R, ctx);
    r.t0 = s.at ? r.at - (s.lead ?? 0.12) : tl.beats[s.beat].start;
    if (i === 0) r.t0 = 0;
    r.idx = i;
    (s.over ? over : base).push(r);
  });
  base.sort((a, b) => a.t0 - b.t0);
  base.forEach((s, i) => { s.t1 = i + 1 < base.length ? base[i + 1].t0 : tl.duration + 1; s.prev = i ? base[i - 1] : null; });
  for (const s of over) if (s.until == null) s.t1 = tl.beats[s.beat].end; else s.t1 = s.until;
  const url = tl.words.filter((w) => norm(w.w) === 'busier.ca').pop();
  return { base, over, duration: tl.duration, url: url ? url.start : tl.duration - 2 };
}

function drawScene(s, t) {
  c.save();
  // a slow push-in keeps every held frame alive (never on the lockup)
  if (s.kind !== 'lockup' && !s.over) { const z = 1 + 0.03 * clamp((t - s.t0) / Math.max(2, s.t1 - s.t0)); c.translate(480, 820); c.scale(z, z); c.translate(-480, -820); }
  KINDS[s.kind](s, t - s.t0, t, TH);
  c.restore();
}

function content(t) {
  let k = 0;
  for (let i = 0; i < SC.base.length; i++) if (SC.base[i].t0 <= t) k = i;
  const s = SC.base[k], prev = s.prev;
  const tr = s.in || TH.trans, d = tr.dur || 0.5;
  const p = (t - s.t0) / d;
  if (!prev || tr.type === 'cut' || p >= 1 || p < 0) { drawScene(s, t); return; }
  const e = E.inOutQuint(clamp(p));
  // outgoing scene straight onto the frame, incoming through the buffer so overlapping shapes stay solid
  c.save();
  if (tr.type === 'slide') c.translate(-e * 1080 * 0.35, 0);
  if (tr.type === 'rise') c.translate(0, -e * 420);
  if (tr.type === 'squash') { c.translate(480, 0); c.scale(1 - e, 1); c.translate(-480, 0); }
  c.globalAlpha = tr.type === 'squash' ? 1 : 1 - e;
  if (!(tr.type === 'squash' && e >= 0.5)) drawScene(prev, t);
  c.restore();
  setCtx(bctx); bctx.setTransform(S0, 0, 0, S0, 0, 0); bctx.clearRect(0, 0, 1080, 1920);
  drawScene(s, t);
  setCtx(ctx0);
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  let a = e, dx = 0, dy = 0, sx = 1;
  if (tr.type === 'slide') { dx = (1 - e) * 1080 * 0.5 * S0; }
  if (tr.type === 'rise') { dy = (1 - e) * 520 * S0; }
  if (tr.type === 'squash') { a = e >= 0.5 ? 1 : 0; sx = Math.max(0.001, (e - 0.5) * 2); }
  c.globalAlpha = a;
  if (sx !== 1) { c.translate(480 * S0, 0); c.scale(sx, 1); c.translate(-480 * S0, 0); }
  c.drawImage(buf, dx, dy);
  c.restore();
  c.setTransform(S0, 0, 0, S0, 0, 0);
}

function render(i, t) {
  setCtx(ctx0);
  c.setTransform(S0, 0, 0, S0, 0, 0);
  TH.bg(t);
  content(t);
  for (const s of SC.over) if (t >= s.t0 && t < s.t1 + 0.4) drawScene(s, t);
  // series chip and Example tag: the series name and, on invented stories, "Example"
  const out = 1 - clamp((t - (SC.url - 0.6)) / 0.3);
  if (out > 0) { c.save(); c.globalAlpha = out; chips(PLAN.chip || TH.chip, SCRIPT.example !== false && PLAN.example !== false, t, TH); c.restore(); }
  c.setTransform(S0, 0, 0, S0, 0, 0);
  if (TH.vig) {
    const g = c.createRadialGradient(480, 860, 600, 480, 900, 1350);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, rgba('#000000', TH.vig));
    c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  }
  grain(i, W, H, TH.grain ?? 0.8);
}

async function loadFonts() {
  const nm = '/harness/node_modules/@fontsource';
  const list = [['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', '400 700', 'normal'],
    ['Mono', '/social/busier-stories/fonts/jetbrains-mono-latin-wght-normal.woff2', '400 800', 'normal'],
    ['Bebas', `${nm}/bebas-neue/files/bebas-neue-latin-400-normal.woff2`, '400', 'normal'],
    ['Marker', `${nm}/permanent-marker/files/permanent-marker-latin-400-normal.woff2`, '400', 'normal']];
  for (const w of [400, 500, 600, 700]) list.push(['InterUI', `${nm}/inter/files/inter-latin-${w}-normal.woff2`, String(w), 'normal']);
  for (const w of [500, 700]) list.push(['Oswald', `${nm}/oswald/files/oswald-latin-${w}-normal.woff2`, String(w), 'normal']);
  for (const w of [600, 800]) { list.push(['Play', `${nm}/playfair-display/files/playfair-display-latin-${w}-normal.woff2`, String(w), 'normal']); list.push(['Play', `${nm}/playfair-display/files/playfair-display-latin-${w}-italic.woff2`, String(w), 'italic']); }
  for (const [fam, url, weight, style] of list) { const f = new FontFace(fam, `url(${url})`, { weight, style }); await f.load(); document.fonts.add(f); }
  await document.fonts.ready;
}
async function getJSON(u, optional) {
  const r = await fetch(u);
  if (!r.ok) { if (optional) return null; throw new Error(`cannot load ${u}`); }
  return r.json();
}

export async function boot(opt = {}) {
  const base = opt.base || '../';
  const q = new URLSearchParams(location.search);
  W = +(q.get('w') || 1080); H = +(q.get('h') || 1920); S0 = W / 1080;
  canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H; document.body.appendChild(canvas);
  ctx0 = canvas.getContext('2d');
  buf = document.createElement('canvas'); buf.width = W; buf.height = H; bctx = buf.getContext('2d');
  try {
    await loadFonts();
    const [script, tl, plan, rj] = await Promise.all([getJSON(base + 'script.json'), getJSON(base + 'timeline.json'), getJSON(base + 'plan.json'), getJSON(base + 'render.json', true)]);
    SCRIPT = script; TL = tl; PLAN = plan; RJ = rj || {};
    TH = THEMES[plan.theme];
    if (!TH) throw new Error(`unknown theme "${plan.theme}"; known: ${Object.keys(THEMES).join(', ')}`);
    // on-screen words: the narration, the brief's allowed labels, the series chip, and the plan's own short
    // list (each with its reason in plan.allowWhy, for example a source name that the voice does not read out)
    setNarration(tl.words.flatMap((w) => w.w.split(' ')).concat((PLAN.chip || TH.chip).split(' '), plan.allow || []));
    setTL(tl);
    makeGrain();
    SC = compile(plan, tl);
    dryRun();
    window.KF = { width: W, height: H, fps: FPS, duration: tl.duration, canvas, render: (i, t) => render(i, t), marks: marks() };
    render(0, 0);
    window.KF_READY = true;
  } catch (e) {
    console.error('explain boot failed:', e && e.stack ? e.stack : e);
    document.body.setAttribute('data-error', String(e && e.message));
    throw e;
  }
}

function dryRun() {
  const keep = { W, H, S0, ctx0, buf, bctx };
  const small = document.createElement('canvas'); small.width = 54; small.height = 96;
  ctx0 = small.getContext('2d'); W = 54; H = 96; S0 = 54 / 1080;
  buf = document.createElement('canvas'); buf.width = 54; buf.height = 96; bctx = buf.getContext('2d');
  try {
    for (let t = 0; t < SC.duration; t += 0.25) render(Math.round(t * FPS), t);
  } finally { ({ W, H, S0, ctx0, buf, bctx } = keep); }
}

function marks() {
  const m = [{ name: 'frame0', t: 0 }];
  TL.beats.forEach((b, i) => { m.push({ name: `b${i}-start`, t: b.start + 0.4 }); m.push({ name: `b${i}-mid`, t: (b.start + b.end) / 2 }); m.push({ name: `b${i}-end`, t: b.end - 0.1 }); });
  m.push({ name: 'lockup', t: SC.url + 1.2 });
  m.push({ name: 'last', t: SC.duration - 1 / FPS });
  return m.sort((a, b) => a.t - b.t);
}
