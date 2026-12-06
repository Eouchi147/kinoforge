// "The first hour" (the 2011 lead response study), kinetic typography on a clock face. Canvas 2D; the words are the film.
// The stage is one clock that never cuts: its hour hand keeps the story's time, its first-hour wedge is the hero.
// Every action is keyed to a word in ../timeline.json (looked up by text, beat and occurrence), so a re-voice re-times it.
// Every frame is a pure function of its frame number (seeded noise only).
const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920), FPS = 30;
const out = document.getElementById('kf'); out.width = W; out.height = H;
const octx = out.getContext('2d');
const mk = () => { const v = document.createElement('canvas'); v.width = W; v.height = H; return v; };
const M = mk(), L1 = mk(), L2 = mk();
const mctx = M.getContext('2d'), l1 = L1.getContext('2d'), l2 = L2.getContext('2d');
let c = mctx;
const S = Math.min(W / 1080, H / 1920), OX = (W - 1080 * S) / 2, OY = (H - 1920 * S) / 2;
const CX = 482; // centre of the safe area (x 119..842)
const TAU = Math.PI * 2;

// ------------------------------------------------------------------ maths (copied from stories/instagram/video)
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const P = (t, t0, d) => cl((t - t0) / d);
const E = {
  inQuad: (t) => t * t, outQuad: (t) => t * (2 - t),
  inCubic: (t) => t * t * t, outCubic: (t) => 1 - Math.pow(1 - t, 3),
  inOutCubic: (t) => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  outQuart: (t) => 1 - Math.pow(1 - t, 4),
  outExpo: (t) => t >= 1 ? 1 : 1 - Math.pow(2, -10 * t),
  inOutSine: (t) => -(Math.cos(Math.PI * t) - 1) / 2,
  outBack: (t, k = 1.70158) => 1 + (k + 1) * Math.pow(t - 1, 3) + k * Math.pow(t - 1, 2),
};
const noise1 = (t, s = 0) => 0.5 * Math.sin(t + s) + 0.25 * Math.sin(t * 2.3 + s * 1.7 + 1.1) + 0.125 * Math.sin(t * 5.1 + s * 0.3 + 2.2) + 0.0625 * Math.sin(t * 11.7 + 3.3 + s);
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const mixc = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const rgba = (a, al = 1) => `rgba(${a[0] | 0},${a[1] | 0},${a[2] | 0},${al})`;

// palette: warm paper and ink, a vermilion "hot lead", cold steel and frost; Busier blue only in the last beat
const C = { hot: '#e0432a', hotD: '#a92b17', steel: '#6f8ea6', ice: '#a9d4f0', frost: '#f2f9ff', blue: '#2f7df6', blueL: '#79b4ff', white: '#fffcf6' };
const HOT = hex(C.hot), ICE = hex(C.ice), STEEL = hex(C.steel), FROST = hex(C.frost);

// ------------------------------------------------------------------ fonts + timeline
const NM = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['InterX', NM + 'inter/files/inter-latin-800-normal.woff2', { weight: '800' }],
  ['InterX', NM + 'inter/files/inter-latin-600-normal.woff2', { weight: '600' }],
  ['Fell', NM + 'im-fell-english/files/im-fell-english-latin-400-italic.woff2', { style: 'italic' }],
  ['FellR', NM + 'im-fell-english/files/im-fell-english-latin-400-normal.woff2', {}],
  ['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); }));
const TL = await (await fetch(Q.get('tl') ? './' + Q.get('tl') : '../timeline.json')).json();
const DUR = TL.duration, NB = TL.beats.length;
const norm = (s) => s.toLowerCase().replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, '');
const BW = TL.beats.map((bt, bi) => (key, n = 0) => {
  let k = 0;
  for (const w of TL.words) if (w.beat === bi && norm(w.w) === key) { if (k === n) return { t: w.start, e: w.end, s: w.w }; k++; }
  // a missing word is a broken film: fail loudly, never fall back to a guessed time
  const msg = `first-hour: word not found in timeline: beat ${bi}, "${key}", occurrence ${n}`;
  console.error(msg); (window.KF_MISSES = window.KF_MISSES || []).push(bi + ':' + key + ':' + n);
  throw new Error(msg);
});
// wd(beat, 'key#n'): a word by text and occurrence; '_' stands for a space ("37_percent")
const wd = (b, k) => { const [key, n] = k.split('#'); return BW[b](norm(key.replace(/_/g, ' ')), +(n || 0)); };
const BS = TL.beats.map((bt, i) => i === 0 ? 0 : Math.min(bt.start, TL.words[bt.word0].start) - 0.07);
const bEnd = (i) => i < NB - 1 ? BS[i + 1] : DUR;
const beatAt = (t) => { let i = 0; for (let k = 0; k < BS.length; k++) if (t >= BS[k]) i = k; return i; };
const ANT = 0.1; // a word starts entering 3 frames before it is spoken

// the times this film is keyed to (all looked up here at load, so a missing word stops the page before KF_READY)
const K = {
  reply: wd(0, 'reply').t, within0: wd(0, 'within').t, hour0: wd(0, 'hour').e,
  k1sent: wd(1, 'sent').t, k1inq: wd(1, 'inquiries').t, k1n: wd(1, '2,241').t, k1comp: wd(1, 'companies').t,
  p37: wd(2, '37_percent').t, p23: wd(2, '23_percent').t, never: wd(2, 'never').t,
  million: wd(3, 'million').t, replying: wd(3, 'replying').t, within3: wd(3, 'within').t, hour3: wd(3, 'hour').e,
  seven3: wd(3, 'seven').t, than3: wd(3, 'than').t, waiting3: wd(3, 'waiting').t, hour3b: wd(3, 'hour#1').e,
  day4: wd(4, 'day').t, more4: wd(4, 'more').e, first4: wd(4, 'first').t, sixty: wd(4, 'sixty').t,
  lesson: wd(5, 'lesson').t, cold: wd(5, 'cold').t, days: wd(5, 'days').e,
  how: wd(6, 'how').t, inquiry6: wd(6, 'inquiry').t, inquiry6e: wd(6, 'inquiry').e, busier: wd(6, 'busier').t, right: wd(6, 'right').t,
  f1: wd(6, 'a#1').t, chat: wd(6, 'chat').t, website: wd(6, 'website').t,
  f2: wd(6, 'an').t, receptionist: wd(6, 'receptionist').t,
  f3: wd(6, 'and').t, every: wd(6, 'every').t, saved: wd(6, 'saved').t, sent6: wd(6, 'sent').t, you6: wd(6, 'you#1').t,
  day6: wd(6, 'day').t, night6: wd(6, 'night').e, tB: wd(6, 'busier.ca').t,
};
// feature windows in the Busier beat (each opens a little before its first word)
const FW = [K.f1 - 0.2, K.f2 - 0.2, K.f3 - 0.2, K.day6 - 0.26];

// ------------------------------------------------------------------ type helpers (design space 1080x1920; copied, then extended)
let GA = 1;
function font(o, x = c) {
  const z = o.size;
  if (o.f === 'F') x.font = `italic 400 ${z}px Fell`;
  else if (o.f === 'R') x.font = `400 ${z}px FellR`;
  else if (o.f === 'I') x.font = `${o.wt || 500} ${z}px Inst`;
  else x.font = `${o.wt || 800} ${z}px InterX`;
  x.letterSpacing = (LS(o) * z).toFixed(2) + 'px';
  x.fontKerning = 'normal';
}
const LS = (o) => o.ls ?? (o.f === 'D' || !o.f ? -0.04 : 0);
function mw(s, o) { font(o); return c.measureText(s).width - LS(o) * o.size; }
// draw one word: o = {f, size, wt, ls, color, x, y (baseline), align, alpha, rot, sc, rv (mask reveal 0..1), glow}
function dt(s, o) {
  const al = (o.alpha ?? 1) * GA;
  if (al <= 0.003) return 0;
  font(o);
  const ww = c.measureText(s).width - LS(o) * o.size;
  const ax = o.align === 'center' ? -ww / 2 : o.align === 'right' ? -ww : 0;
  c.save();
  c.translate(o.x, o.y);
  if (o.rot) c.rotate(o.rot);
  const sc = o.sc ?? 1; if (sc !== 1) c.scale(sc, sc);
  c.globalAlpha = cl(al);
  const rv = o.rv ?? 1;
  if (rv < 1) {
    if (rv <= 0) { c.restore(); return ww; }
    const top = -o.size * 1.0, bot = o.size * 0.3;
    c.beginPath(); c.rect(ax - o.size * 0.15, top, ww + o.size * 0.3, bot - top); c.clip();
    c.translate(0, (1 - rv) * (bot - top));
  }
  if (o.glow) { c.shadowColor = o.glowCol || o.color; c.shadowBlur = o.glow * S; }
  if (o.stroke) { c.lineWidth = o.stroke; c.strokeStyle = o.color; c.lineJoin = 'round'; c.strokeText(s, ax, 0); }
  else { c.fillStyle = o.color; c.fillText(s, ax, 0); }
  c.restore();
  return ww;
}
const gapOf = (it, prev, opt) => (opt.gap ?? 0.26) * Math.min(it.o.size, prev.o.size) * (it.o.f === 'D' && prev.o.f === 'D' ? 0.85 : 1);
function lineW(items, opt = {}) { return items.reduce((a, it, i) => a + mw(it.s, it.o) + (i ? gapOf(it, items[i - 1], opt) : 0), 0); }
// a line of words on one baseline, each revealed on its own spoken time. items: [{s, t, o}]
function line(items, x, y, align, t, opt = {}) {
  const ws = items.map((it) => mw(it.s, it.o));
  const total = lineW(items, opt);
  let xx = align === 'center' ? x - total / 2 : align === 'right' ? x - total : x;
  const pos = [];
  items.forEach((it, i) => {
    if (i) xx += gapOf(it, items[i - 1], opt);
    const p = E.outExpo(P(t, it.t - (opt.ant ?? ANT), opt.dur || 0.42));
    dt(it.s, { ...it.o, x: xx, y, align: 'left', rv: p, alpha: (it.o.alpha ?? 1) * cl(p * 3) });
    pos.push([xx, ws[i]]);
    xx += ws[i];
  });
  return { left: align === 'center' ? x - total / 2 : align === 'right' ? x - total : x, width: total, pos };
}
// a centred line scaled down to fit a width
function fline(items, x, y, t, maxW, opt = {}) {
  const w = lineW(items, opt), sc = Math.min(1, maxW / w);
  group(x, y, sc, 0, 0, 0, 1, () => line(items, x, y, 'center', t, opt));
}
// items from a spec of words in one beat: 'reply to a lead' ('#n' picks an occurrence, '_' joins two timeline tokens)
const IT = (b, spec, o, mod = {}) => spec.split(' ').map((k) => { const x = wd(b, k); const m = mod[k]; return { s: m && m.s ? m.s : x.s, t: x.t, o: m ? { ...o, ...m } : o }; });
// letters of a word staggered up out of a mask
function stagger(s, o, t0, t, dur = 0.34, st = 0.035) {
  font(o);
  const total = mw(s, o);
  const xx = o.align === 'center' ? o.x - total / 2 : o.align === 'right' ? o.x - total : o.x;
  for (let k = 0; k < s.length; k++) {
    const x0 = xx + mw(s.slice(0, k), o);
    const p = E.outExpo(P(t, t0 - ANT + k * st, dur));
    dt(s[k], { ...o, x: x0, align: 'left', rv: p, alpha: (o.alpha ?? 1) * cl(p * 2.5) });
  }
  return { left: xx, width: total };
}
// a heavy word that lands: it drops in from slightly larger and settles (no pop: four frames of fade under it)
function slam(s, o, tw, t, amt = 0.32, dur = 0.34) {
  const p = P(t, tw - ANT, dur); if (p <= 0) return;
  const e = E.outCubic(p);
  dt(s, { ...o, sc: (o.sc ?? 1) * (1 + amt * (1 - e)), alpha: (o.alpha ?? 1) * cl(p * 4) });
}
function group(px, py, sc, dx, dy, rot, alpha, fn) {
  if (alpha <= 0.003) return;
  c.save(); const g = GA; GA *= alpha;
  c.translate(px + dx, py + dy); if (rot) c.rotate(rot); c.scale(sc, sc); c.translate(-px, -py);
  fn(); GA = g; c.restore();
}
function rrect(x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
const fillR = (x, y, w, h, r, col, a = 1) => { if (a * GA <= 0.003) return; c.save(); c.globalAlpha = GA * a; rrect(x, y, w, h, r); c.fillStyle = col; c.fill(); c.restore(); };
const disc = (x, y, r, col, a = 1) => { if (a * GA <= 0.003 || r <= 0) return; c.save(); c.globalAlpha = GA * a; c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); c.restore(); };

// ------------------------------------------------------------------ glyph sampling (dots of 2,241, frost seeds on words)
function glyphMask(str, o) {
  const cv = document.createElement('canvas'), x = cv.getContext('2d'), pad = Math.ceil(o.size * 0.3);
  font(o, x); const tw = x.measureText(str).width - LS(o) * o.size;
  cv.width = Math.ceil(tw + pad * 2 + o.size * 0.2); cv.height = Math.ceil(o.size * 1.5 + pad * 2);
  font(o, x); x.fillStyle = '#fff'; x.fillText(str, pad, pad + o.size);
  return { d: x.getImageData(0, 0, cv.width, cv.height).data, w: cv.width, h: cv.height, ox: pad + tw / 2, oy: pad + o.size };
}
const inside = (m, x, y) => x >= 0 && y >= 0 && x < m.w && y < m.h && m.d[(y * m.w + x) * 4 + 3] > 128;
// n points filling the glyphs, evenly spread (grid step chosen so the grid holds at least n, then a seeded pick)
function fillPoints(str, o, n, seed) {
  const m = glyphMask(str, o), r = rng(seed);
  let g = 8, pts = [];
  for (let it = 0; it < 30; it++) {
    pts = [];
    for (let y = 0; y < m.h; y += g) for (let x = ((y / g) & 1) ? g / 2 : 0; x < m.w; x += g) if (inside(m, Math.round(x), Math.round(y))) pts.push([x, y]);
    if (pts.length >= n) break; g *= 0.94;
  }
  for (let i = pts.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [pts[i], pts[j]] = [pts[j], pts[i]]; }
  return pts.slice(0, n).map(([x, y]) => [x - m.ox + (r() - 0.5) * g * 0.5, y - m.oy + (r() - 0.5) * g * 0.5]);
}
function edgePoints(str, o, n, seed) {
  const m = glyphMask(str, o), r = rng(seed), pts = [];
  for (let y = 1; y < m.h - 1; y += 2) for (let x = 1; x < m.w - 1; x += 2) if (inside(m, x, y) && (!inside(m, x + 2, y) || !inside(m, x - 2, y) || !inside(m, x, y + 2) || !inside(m, x, y - 2))) pts.push([x - m.ox, y - m.oy]);
  const res = []; for (let k = 0; k < n && pts.length; k++) res.push(pts[Math.floor(r() * pts.length)]);
  return res;
}
// frost: seeded dendrites, each segment knows when (0..1) it grows
function dendrites(seeds, seed, opt) {
  const R = rng(seed), segs = [];
  function grow(x, y, a, len, depth, g0, g1) {
    const n = Math.max(2, Math.round(len / opt.step));
    let px = x, py = y;
    for (let k = 0; k < n; k++) {
      a += (R() - 0.5) * 0.22;
      const nx = px + Math.cos(a) * len / n, ny = py + Math.sin(a) * len / n;
      const ga = lerp(g0, g1, k / n), gb = lerp(g0, g1, (k + 1) / n);
      segs.push([px, py, nx, ny, ga, gb, depth]);
      if (depth > 0 && R() < opt.branch) {
        const sd = R() < 0.5 ? 1 : -1, l2 = len * (0.22 + R() * 0.3) * (1 - k / n * 0.6);
        grow(nx, ny, a + sd * Math.PI / 3, l2, depth - 1, gb, gb + (g1 - g0) * 0.55);
        if (R() < 0.35) grow(nx, ny, a - sd * Math.PI / 3, l2 * 0.7, depth - 1, gb, gb + (g1 - g0) * 0.5);
      }
      px = nx; py = ny;
    }
  }
  for (const s of seeds) grow(s[0], s[1], s[2], s[3], opt.depth, s[4], s[4] + opt.span);
  return segs;
}
function drawFrost(segs, p, col, alpha, lw) {
  if (p <= 0 || alpha * GA <= 0.003) return;
  c.save(); c.lineCap = 'round';
  c.beginPath();
  for (const [x0, y0, x1, y1, ga, gb] of segs) {
    if (p <= ga) continue;
    const q = p >= gb ? 1 : (p - ga) / (gb - ga);
    c.moveTo(x0, y0); c.lineTo(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q);
  }
  c.strokeStyle = col;
  c.globalAlpha = GA * alpha * 0.22; c.lineWidth = lw * 3.2; c.stroke();
  c.globalAlpha = GA * alpha; c.lineWidth = lw; c.stroke();
  c.restore();
}
const wordFrost = (str, o, n, seed, len) => dendrites(edgePoints(str, o, n, seed).map((p, k) => { const R = rng(seed * 31 + k); return [p[0], p[1], R() * TAU, len * (0.5 + R()), R() * 0.45]; }), seed + 7, { step: 7, branch: 0.42, depth: 2, span: 0.55 });

// ------------------------------------------------------------------ hits (shake + lamp flare; copied)
const HITS = [];
const hit = (t, a) => HITS.push([t, a]);
function shake(t) {
  let x = 0, y = 0, r = 0;
  for (const [h, a] of HITS) { const u = t - h; if (u < 0 || u > 0.6) continue; const k = a * Math.exp(-u * 13); x += k * 10 * Math.sin(u * 61 + h); y += k * 13 * Math.sin(u * 53 + h * 2); r += k * 0.003 * Math.sin(u * 47 + h); }
  return { x, y, r };
}
const flare = (t) => HITS.reduce((s, [h, a]) => { const u = t - h; return u >= -0.03 && u < 1.2 ? s + a * Math.exp(-Math.max(0, u) * 5) : s; }, 0);

// ------------------------------------------------------------------ palette over time (warm paper, cooling, cold night, thaw)
const PALS = {
  warm: { top: '#f4ecdc', bot: '#dfcfb3', lamp: '#fff7e4', cool: '#c9b79a', ink: '#1b1713', soft: '#6e6252', face: '#f9f3e7', shade: '#3a2a18', tex: 0.34, vig: 0.42 },
  cool: { top: '#e4e7e5', bot: '#bfc9cf', lamp: '#f4f8fb', cool: '#9fb0bc', ink: '#192027', soft: '#596a77', face: '#eff2f2', shade: '#1d2a35', tex: 0.28, vig: 0.42 },
  cold: { top: '#22394c', bot: '#0b1621', lamp: '#5f94bb', cool: '#0f2232', ink: '#e9f4fb', soft: '#8eb0c7', face: '#1a2d3d', shade: '#000000', tex: 0.18, vig: 0.6 },
  thaw: { top: '#f7f0e3', bot: '#e5d6bd', lamp: '#fffaee', cool: '#d1c0a2', ink: '#1b1713', soft: '#6e6252', face: '#fdf8ee', shade: '#3a2a18', tex: 0.3, vig: 0.36 },
};
for (const p of Object.values(PALS)) for (const k of Object.keys(p)) if (typeof p[k] === 'string') p[k] = hex(p[k]);
const PALK = [[K.day4 - 0.25, 1.5, 'cool'], [BS[5] - 0.12, 0.55, 'cold'], [BS[6] - 0.12, 0.7, 'cool'], [K.busier - 0.25, 1.0, 'thaw']];
const mixPal = (a, b, k) => { const o = {}; for (const key of Object.keys(a)) o[key] = typeof a[key] === 'number' ? lerp(a[key], b[key], k) : mixc(a[key], b[key], k); return o; };
function pal(t) { let p = PALS.warm; for (const [t0, d, n] of PALK) { const k = E.inOutSine(P(t, t0, d)); if (k > 0) p = mixPal(p, PALS[n], k); } return p; }
let PC = null; // the frame's palette: rgb arrays plus css strings
const INK = (a = 1) => rgba(PC.ink, a), SOFT = (a = 1) => rgba(PC.soft, a);

// ------------------------------------------------------------------ background: paper, lamp light, texture, grain
const paperTex = (() => {
  // one frame-sized sheet (no tiles, no seams): soft blotches plus fibres, in design units
  const zw = 1180, zh = 2020, cv = document.createElement('canvas'); cv.width = zw; cv.height = zh; const x = cv.getContext('2d');
  const n = 60, sm = document.createElement('canvas'); sm.width = n; sm.height = Math.round(n * zh / zw); const sx = sm.getContext('2d'), im = sx.createImageData(sm.width, sm.height), r = rng(911);
  for (let i = 0; i < sm.width * sm.height; i++) { const v = 205 + r() * 50; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  sx.putImageData(im, 0, 0); x.fillStyle = '#e6e6e6'; x.fillRect(0, 0, zw, zh); x.filter = 'blur(14px)'; x.imageSmoothingEnabled = true; x.drawImage(sm, -30, -30, zw + 60, zh + 60); x.filter = 'none';
  x.strokeStyle = 'rgba(70,50,30,0.08)'; x.lineWidth = 1;
  for (let i = 0; i < 2600; i++) { const px = r() * zw, py = r() * zh, a = r() * TAU, l = 8 + r() * 26; x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px + Math.cos(a + 0.4) * l * 0.5, py + Math.sin(a + 0.4) * l * 0.5, px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke(); }
  return cv;
})();
const grain = [0, 1, 2].map((g) => {
  const z = 256, cv = document.createElement('canvas'); cv.width = cv.height = z;
  const x = cv.getContext('2d'), im = x.createImageData(z, z), r = rng(77 + g * 31);
  for (let i = 0; i < z * z; i++) { const v = 128 + (r() + r() + r() - 1.5) * 120; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  x.putImageData(im, 0, 0); return cv;
});
const vig = (() => {
  const cv = mk(), x = cv.getContext('2d');
  const g = x.createRadialGradient(W * 0.45, H * 0.4, H * 0.2, W * 0.5, H * 0.5, H * 0.8);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,1)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return cv;
})();
function glow(x, y, r, col, a) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.55, rgba(col, a * 0.35)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2);
}
function background(t, cam, p) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  const g = c.createLinearGradient(0, 0, W * 0.3, H); g.addColorStop(0, rgba(p.top)); g.addColorStop(1, rgba(p.bot));
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  const px = -cam.x * 0.1 * S, py = -cam.y * 0.1 * S, fl = Math.min(1.2, flare(t));
  // a lamp from the upper left that drifts, and a cooler pool low right
  glow(W * (0.2 + 0.07 * Math.sin(t * 0.17)) + px, H * (0.2 + 0.05 * Math.sin(t * 0.11 + 1)) + py, W * 1.05, p.lamp, 0.75 + 0.2 * fl);
  glow(W * (0.92 + 0.05 * Math.sin(t * 0.13 + 2)) + px, H * (0.86 + 0.04 * Math.sin(t * 0.09)) + py, W * 0.9, p.cool, 0.45);
  // paper fibre texture, parallax against the camera
  c.globalCompositeOperation = 'multiply'; c.globalAlpha = p.tex;
  c.drawImage(paperTex, OX - 50 * S + px * 0.5, OY - 50 * S + py * 0.5, 1180 * S, 2020 * S);
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  // a ghost dial low in the frame (below the safe area): a slow turning second clock that fills the lower picture
  c.setTransform(S, 0, 0, S, OX + px * 0.6, OY + py * 0.6);
  const gx = 540, gy = 2110, R0 = 900, rot = t * 0.035;
  c.strokeStyle = rgba(p.ink, 0.1); c.lineWidth = 2;
  c.beginPath(); c.arc(gx, gy, R0, 0, TAU); c.stroke(); c.beginPath(); c.arc(gx, gy, R0 - 120, 0, TAU); c.stroke();
  c.beginPath();
  for (let k = 0; k < 120; k++) { const a = rot + k * TAU / 120, l = k % 10 === 0 ? 90 : k % 2 ? 26 : 44; c.moveTo(gx + Math.cos(a) * (R0 - 6), gy + Math.sin(a) * (R0 - 6)); c.lineTo(gx + Math.cos(a) * (R0 - 6 - l), gy + Math.sin(a) * (R0 - 6 - l)); }
  c.lineWidth = 2.4; c.strokeStyle = rgba(p.ink, 0.12); c.stroke();
  c.setTransform(1, 0, 0, 1, 0, 0);
}
function finish(t, frame, p) {
  octx.setTransform(1, 0, 0, 1, 0, 0);
  octx.globalCompositeOperation = 'source-over'; octx.globalAlpha = p.vig * 0.55;
  octx.drawImage(vig, 0, 0);
  octx.globalCompositeOperation = 'overlay'; octx.globalAlpha = 0.1;
  const r = rng(frame * 7 + 3), tile = grain[frame % 3], z = 256 * Math.max(1, Math.round(S * 1.2));
  const ox = -Math.floor(r() * z), oy = -Math.floor(r() * z);
  for (let y = oy; y < H; y += z) for (let x = ox; x < W; x += z) octx.drawImage(tile, x, y, z, z);
  octx.globalCompositeOperation = 'source-over'; octx.globalAlpha = 1;
}

// ------------------------------------------------------------------ the clock: state, hand, wedges, ticks
const ang = (h) => -Math.PI / 2 + h * Math.PI / 6;
// the lockup geometry (the clock face shrinks into the Busier ring)
const LK = (() => {
  const D = 184, sw = 0.18 * D, oW = { f: 'I', wt: 600, size: 156, ls: -0.01 };
  const ww = mw('Busier', oW), gap = 34, total = D + gap + ww, lx = CX - total / 2;
  return { D, sw, rr: D / 2 - sw / 2, oW, ww, gap, lx, cx: lx + D / 2, cy: 760 };
})();
const S0 = { x: 482, y: 745, r: 318, a: 1, lens: 0, ring: 0 };
const CLK = [
  [BS[1] - 0.1, 0.75, { x: 482, y: 770, r: 480, a: 0.22 }],
  [BS[2] - 0.1, 0.85, { x: 482, y: 740, r: 290, a: 1 }],
  [BS[3] - 0.1, 0.6, { x: 482, y: 770, r: 440, a: 0.16 }],
  [K.replying - 0.5, 0.65, { x: 482, y: 650, r: 170, a: 1 }],
  [BS[4] - 0.1, 0.7, { x: 482, y: 735, r: 320, a: 1 }],
  [BS[5] - 0.1, 0.7, { x: 482, y: 760, r: 430, a: 0.5 }],
  [BS[6] - 0.1, 0.7, { x: 482, y: 745, r: 300, a: 1 }],
  [FW[0] - 0.3, 0.55, { x: 482, y: 795, r: 285, a: 1, lens: 1 }],
  [K.tB - 0.5, 0.46, { x: LK.cx, y: LK.cy, r: LK.rr, a: 1, lens: 1, ring: 1 }],
];
function clockState(t) {
  let s = { ...S0 };
  for (const [t0, d, k] of CLK) { const e = E.inOutCubic(P(t, t0, d)); if (e > 0) for (const key of Object.keys(k)) s[key] = lerp(s[key], k[key], e); }
  return s;
}
// the hour hand, in hours from twelve, keyed to words
const HAND = [
  [K.reply - 0.16, 0.4, 0, E.inOutCubic],
  [K.within0 - ANT, K.hour0 - K.within0 + 0.12, 1, E.inOutSine],
  [K.replying - 0.2, 0.35, 0, E.inOutCubic],
  [K.within3 - ANT, K.hour3 - K.within3 + 0.1, 1, E.inOutSine],
  [K.waiting3 - ANT, K.hour3b - K.waiting3 + 0.1, 2, E.inOutSine],
  [K.day4 - 0.15, K.more4 - K.day4 + 0.45, 26, E.inOutCubic],
  [K.first4 - 0.18, 0.45, 25, (x) => E.outBack(x, 1.4)],
  [K.how - 0.1, K.inquiry6e - K.how + 0.4, 25.6, E.inOutSine],
  [K.right - 0.12, 0.42, 24, (x) => E.outBack(x, 1.6)],
  [K.day6 - 0.2, K.night6 - K.day6 + 0.35, 48, E.inOutCubic],
];
function handH(t) { let v = 1; for (const [t0, d, k, e] of HAND) { const q = P(t, t0, d); if (q > 0) v = lerp(v, k, e(q)); } return v; }
// first-hour wedge (hot) and second-hour wedge (cold): how much shows and how strong
function wedges(t) {
  const h = handH(t), early = t < K.day4 - 0.15;
  const w1 = early ? cl(h) : 1, w2 = early ? cl(h - 1) : 1;
  let a1 = 1;
  if (t >= BS[1]) a1 = 0.75;
  if (t >= BS[2] - 0.1) a1 = lerp(0.75, 0.32, P(t, BS[2] - 0.1, 0.5));
  if (t >= BS[3] - 0.1) a1 = lerp(0.32, 1, P(t, BS[3], 0.4));
  a1 *= 1 - P(t, K.day4 - 0.15, 0.25);
  a1 += P(t, K.first4 - 0.1, 0.25) * (1 - P(t, BS[6] - 0.1, 0.4));
  const a2 = P(t, K.waiting3 - 0.2, 0.3) * (1 - P(t, K.day4 - 0.15, 0.25));
  const cold = P(t, K.cold - 0.1, 0.8); // the hot wedge itself goes cold in the lesson
  return { w1, w2, a1, a2, cold };
}
function tickLit(t, k) { return P(t, K.sixty - 0.14 + (k / 60) * 0.5, 0.08) * (1 - P(t, BS[5] - 0.1, 0.4)); }
function hand(x, y, r, a, col, alpha) {
  if (alpha * GA <= 0.003) return;
  c.save(); c.translate(x, y); c.rotate(a + Math.PI / 2); c.globalAlpha = GA * alpha; c.fillStyle = col;
  const L = r * 0.64, T = r * 0.16, w = r * 0.032;
  c.beginPath(); c.moveTo(-w * 1.25, 0); c.lineTo(-w * 0.32, -L); c.lineTo(0, -L - r * 0.04); c.lineTo(w * 0.32, -L); c.lineTo(w * 1.25, 0);
  c.lineTo(w * 0.9, T); c.lineTo(-w * 0.9, T); c.closePath(); c.fill();
  c.beginPath(); c.arc(0, -L * 0.62, w * 1.6, 0, TAU); c.fill();
  c.restore();
}
function clockLayer(t, p) {
  const s = clockState(t); if (s.a <= 0.003) return s;
  const { x, y, r } = s, ink = p.ink, wd_ = wedges(t), live = 1 - s.ring, ghost = s.a;
  c.save(); const g0 = GA; GA = ghost;
  // cast shadow, the face, the rim
  if (live > 0.01) {
    c.globalAlpha = GA * live;
    const sh = c.createRadialGradient(x + r * 0.05, y + r * 0.08, r * 0.86, x + r * 0.05, y + r * 0.08, r * 1.14);
    sh.addColorStop(0, rgba(p.shade, 0.22)); sh.addColorStop(1, rgba(p.shade, 0));
    c.fillStyle = sh; c.beginPath(); c.arc(x + r * 0.05, y + r * 0.08, r * 1.14, 0, TAU); c.fill();
    const fg = c.createRadialGradient(x - r * 0.3, y - r * 0.35, r * 0.1, x, y, r);
    const face = s.lens > 0 ? mixc(p.face, [255, 252, 246], s.lens) : p.face;
    fg.addColorStop(0, rgba(mixc(face, [255, 255, 255], 0.35))); fg.addColorStop(1, rgba(mixc(face, p.shade, 0.07)));
    c.fillStyle = fg; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill();
  }
  // the lens: feature drawings inside the face (Busier beat)
  if (s.lens > 0.01 && live > 0.01) lensContent(t, x, y, r, s.lens * live);
  // wedges
  if (live > 0.01 && s.lens < 0.99) {
    const lf = (1 - s.lens) * live;
    const wedge = (h0, h1, col, al) => {
      if (h1 <= h0 || al * GA <= 0.003) return;
      c.globalAlpha = GA * al; c.fillStyle = col;
      c.beginPath(); c.moveTo(x, y); c.arc(x, y, r * 0.93, ang(h0), ang(h1)); c.closePath(); c.fill();
    };
    const hc = mixc(HOT, STEEL, wd_.cold);
    const glowP = P(t, K.first4 - 0.1, 0.25) * Math.exp(-Math.max(0, t - K.first4) * 1.6);
    wedge(0, wd_.w1, rgba(hc), (0.85 + 0.15 * glowP) * wd_.a1 * lf);
    wedge(1, 1 + wd_.w2, rgba(STEEL), 0.38 * wd_.a2 * lf);
    if (wd_.a1 * lf > 0.01 && wd_.w1 > 0.01) { // a hairline at the wedge's leading edge
      c.globalAlpha = GA * wd_.a1 * lf; c.strokeStyle = rgba(mixc(hex(C.hotD), STEEL, wd_.cold)); c.lineWidth = Math.max(1.5, r * 0.006);
      c.beginPath(); c.arc(x, y, r * 0.93, ang(0), ang(wd_.w1)); c.stroke();
    }
  }
  // the rim (in ring mode it thickens into the Busier ring)
  c.globalAlpha = GA;
  const rimW = lerp(Math.max(2, r * 0.012), LK.sw, s.ring);
  c.strokeStyle = rgba(mixc(ink, hex(C.blue), s.ring)); c.lineWidth = rimW;
  c.beginPath(); c.arc(x, y, r, 0, TAU); c.stroke();
  if (live > 0.01) {
    c.globalAlpha = GA * live * 0.5; c.lineWidth = Math.max(1, r * 0.004);
    c.beginPath(); c.arc(x, y, r * 0.975, 0, TAU); c.stroke();
    // sixty minute ticks and twelve hour ticks
    for (let k = 0; k < 60; k++) {
      const a = -Math.PI / 2 + k * TAU / 60, hr = k % 5 === 0, lit = tickLit(t, k);
      const r1 = r * 0.955, r0 = r * (hr ? 0.86 : 0.915) - lit * r * 0.05;
      c.globalAlpha = GA * live * (hr ? 0.95 : 0.6 + 0.4 * lit);
      c.strokeStyle = lit > 0.01 ? rgba(mixc(ink, HOT, lit)) : rgba(ink);
      c.lineWidth = Math.max(1, r * (hr ? 0.016 : 0.006) * (1 + lit * 0.8));
      c.beginPath(); c.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); c.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1); c.stroke();
    }
  }
  // the hour hand, with motion blur when it spins
  const ha = live * (1 - s.lens);
  if (ha > 0.01) {
    const a = ang(handH(t)), a0 = ang(handH(t - 1 / FPS)), da = a - a0;
    if (Math.abs(da) > 0.08) for (let k = 6; k >= 1; k--) hand(x, y, r, a - da * k / 6, rgba(ink), ha * 0.12);
    c.save(); c.globalAlpha = 1; c.translate(r * 0.012, r * 0.02);
    hand(x, y, r, a, rgba(p.shade), ha * 0.16); c.restore();
    hand(x, y, r, a, rgba(ink), ha);
    disc(x, y, r * 0.05, rgba(ink), ha);
    disc(x, y, r * 0.018, rgba(mixc(HOT, STEEL, wd_.cold)), ha);
  }
  GA = g0; c.restore();
  return s;
}

// ------------------------------------------------------------------ the 2,241 companies (dots), beats 1 and 2
const NDOTS = parseInt(wd(1, '2,241').s.replace(/[^0-9]/g, ''), 10); // the number the narration says, nothing else
const N37 = Math.round(NDOTS * 0.37), N23 = Math.round(NDOTS * 0.23);
const NUM = (() => {
  const o = { f: 'D', size: 300, ls: -0.03 }; o.size = Math.min(330, 300 * 690 / mw(wd(1, '2,241').s, o));
  return { o, y: 930, pts: fillPoints(wd(1, '2,241').s, o, NDOTS, 2241) };
})();
const DOTS = (() => {
  const r = rng(4242), ctr = [CX, NUM.y - NUM.o.size * 0.36];
  const d = NUM.pts.map(([px, py], k) => ({ nx: CX + px, ny: NUM.y + py, sx: -40 + r() * 1160, sy: 660 + Math.pow(r(), 0.8) * 700, ra: r(), rb: r(), rc: r(), row: Math.floor(r() * 6) }));
  // the ring order: by angle around the number's centre, clockwise from twelve
  const order = d.map((p, k) => [((Math.atan2(p.ny - ctr[1], p.nx - ctr[0]) + Math.PI / 2) % TAU + TAU) % TAU, k]).sort((a, b) => a[0] - b[0]);
  order.forEach(([, k], slot) => { d[k].frac = (slot + 0.5) / NDOTS; d[k].slot = slot; });
  return d;
})();
const RING = { x: 482, y: 740 };
function dotsLayer(t) {
  if (t < K.k1sent - 0.3 || t > BS[3] + 0.6) return;
  const out_ = P(t, BS[3] - 0.12, 0.5), ink = PC.ink;
  const buckets = { ink: [], hot: [], steel: [], frost: [] };
  const p37 = P(t, K.p37 - 0.08, 0.7) * 0.37, p23 = P(t, K.p23 - 0.08, 0.6) * 0.23, frozen = P(t, K.never - 0.05, 0.6);
  const wave = (t - K.k1inq + 0.1) * 1500;
  for (const d of DOTS) {
    const ap = P(t, K.k1sent - 0.15 + d.ra * 0.7, 0.35); if (ap <= 0) continue;
    // scatter, with a slow drift
    let x = d.sx + 14 * noise1(t * 0.6 + d.ra * 20, d.rb * 9), y = d.sy + 14 * noise1(t * 0.5 + d.rb * 20, d.ra * 7);
    let rad = 2.5;
    const wr = Math.hypot(x - CX, y - 600) - wave; if (Math.abs(wr) < 60) rad += 1.6 * (1 - Math.abs(wr) / 60);
    // converge into the digits on "2,241"
    const q = E.inOutCubic(P(t, K.k1n - 0.32 + d.rb * 0.4, 0.62));
    if (q > 0) {
      const mx = lerp(x, d.nx, q), my = lerp(y, d.ny, q), bend = Math.sin(Math.PI * q) * 70 * (d.rc - 0.5);
      x = mx + bend; y = my - bend * 0.5; rad = lerp(rad, 2.7, q);
      if (q >= 1) { x += 0.8 * Math.sin(t * 3 + d.ra * 40); y += 0.8 * Math.cos(t * 2.7 + d.rb * 40); }
    }
    // into the ring around the clock in beat 2
    const qr = E.inOutCubic(P(t, BS[2] - 0.05 + d.frac * 0.35, 0.75));
    let cat = 'ink';
    if (qr > 0) {
      const a = -Math.PI / 2 + d.frac * TAU, rr = 312 + d.row * 6.4;
      let rx = RING.x + Math.cos(a) * rr, ry = RING.y + Math.sin(a) * rr;
      if (d.slot < N37 && d.frac < p37) cat = 'hot';
      if (d.slot >= NDOTS - N23 && 1 - d.frac < p23) {
        cat = frozen > 0.5 ? 'frost' : 'steel';
        const sag = frozen * (6 + d.ra * 10); rx += Math.cos(a) * sag; ry += Math.sin(a) * sag;
      }
      x = lerp(x, rx, qr); y = lerp(y, ry, qr); rad = lerp(rad, 2.3, qr);
      if (out_ > 0) { x += Math.cos(a) * out_ * 120 * (0.5 + d.ra); y += Math.sin(a) * out_ * 120 * (0.5 + d.ra); }
    }
    buckets[cat].push(x, y, rad * (1 - out_ * 0.5));
  }
  const al = (1 - out_);
  const cols = { ink: [rgba(ink), 0.82], hot: [C.hot, 1], steel: [C.steel, 0.95], frost: [rgba(mixc(STEEL, [214, 232, 244], 0.7)), 0.95] };
  for (const [k, arr] of Object.entries(buckets)) {
    if (!arr.length) continue;
    c.save(); c.globalAlpha = GA * al * cols[k][1] * 1; c.fillStyle = cols[k][0]; c.beginPath();
    for (let i = 0; i < arr.length; i += 3) { c.moveTo(arr[i] + arr[i + 2], arr[i + 1]); c.arc(arr[i], arr[i + 1], arr[i + 2], 0, TAU); }
    c.fill(); c.restore();
  }
  // the two spans on the dial: 37 percent hot, 23 percent cold (only the narration's numbers)
  if (p37 > 0) { c.save(); c.globalAlpha = GA * al; c.strokeStyle = C.hot; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.arc(RING.x, RING.y, 360, -Math.PI / 2, -Math.PI / 2 + p37 * TAU); c.stroke(); c.restore(); }
  if (p23 > 0) { c.save(); c.globalAlpha = GA * al; c.strokeStyle = C.steel; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.arc(RING.x, RING.y, 360, -Math.PI / 2 - p23 * TAU, -Math.PI / 2); c.stroke(); c.restore(); }
}

// ------------------------------------------------------------------ beat 0: Reply to a lead within an hour then seven times as likely
const oF = (size, color) => ({ f: 'F', size, color });
const oD = (size, color, x = {}) => ({ f: 'D', size, color, ...x });
function beat0core(t) {
  line(IT(0, 'reply to a lead', oF(62, INK())), CX, 318, 'center', t);
  line(IT(0, 'within an hour', oD(70, C.hot)), CX, 395, 'center', t, { gap: 0.3 });
  const o7 = oD(220, INK()); o7.size = Math.min(230, 220 * 640 / mw('seven', o7));
  const w7 = mw(wd(0, 'seven').s, o7);
  void w7;
  line(IT(0, 'nearly', oF(58, INK())), 392, 618, 'center', t);
  slam(wd(0, 'seven').s, { ...o7, x: CX, y: 800, align: 'center' }, wd(0, 'seven').t, t, 0.34);
  slam(wd(0, 'times').s, { ...o7, x: CX, y: 975, align: 'center' }, wd(0, 'times').t, t, 0.22);
  line(IT(0, 'as likely to#1 reach', oF(56, INK())), CX, 1125, 'center', t);
  line(IT(0, 'the decision maker', oD(76, INK()), { the: { f: 'F', size: 60, color: SOFT() }, maker: { color: C.hot } }), CX, 1212, 'center', t);
}
function beat0(t) {
  // frame 0 is the finished poster; it lifts away and the line rebuilds on its words
  if (t < 0.24) { const q = E.inQuad(P(t, 0.07, 0.15)); group(CX, 760, 1 + 0.06 * q, 0, -30 * q, 0, 1 - q, () => beat0core(99)); }
  if (t >= 0.1) beat0core(t);
}

// ------------------------------------------------------------------ beat 1: In 2011, a Harvard Business Review study sent web inquiries to 2,241 companies.
function envelope(x, y, rot, a) {
  if (a * GA <= 0.003) return;
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = GA * a;
  rrect(-24, -16, 48, 32, 4); c.fillStyle = C.white; c.fill(); c.strokeStyle = INK(0.85); c.lineWidth = 2.2; c.stroke();
  c.beginPath(); c.moveTo(-22, -13); c.lineTo(0, 3); c.lineTo(22, -13); c.stroke();
  c.restore();
}
function beat1(t) {
  line([...IT(1, 'in', oF(76, INK())), ...IT(1, '2011', oD(132, C.hot))], CX, 410, 'center', t, { gap: 0.2 });
  fline([...IT(1, 'a', oF(56, SOFT())), ...IT(1, 'harvard business review', { f: 'R', size: 60, color: INK() }), ...IT(1, 'study', oF(56, SOFT()))], CX, 500, t, 700, { gap: 0.22 });
  line(IT(1, 'sent web inquiries to', oF(52, SOFT())), CX, 580, 'center', t);
  // web inquiries fly out from the line (before the number gathers)
  const R = rng(17);
  for (let k = 0; k < 12; k++) {
    const a0 = R() * TAU, t0 = K.k1sent + k * 0.07, d = 360 + R() * 280, spin = (R() - 0.5) * 0.9;
    const q = P(t, t0, 1.0), e = E.outCubic(q), al = cl(q * 6) * (1 - P(t, t0 + 0.65, 0.4));
    envelope(CX + Math.cos(a0) * d * e, 640 + Math.abs(Math.sin(a0)) * d * e * 0.9, spin * e, al);
  }
  // the number itself is the dots (dotsLayer); a hairline outline breathes in once they land
  const ol = P(t, K.k1n + 0.35, 0.5) * (1 - P(t, BS[2] - 0.1, 0.3));
  if (ol > 0) { font(NUM.o); c.save(); c.globalAlpha = GA * ol * 0.22; c.strokeStyle = INK(); c.lineWidth = 1.4; const w = mw(wd(1, '2,241').s, NUM.o); c.strokeText(wd(1, '2,241').s, CX - w / 2, NUM.y); c.restore(); }
  slam(wd(1, 'companies').s, { ...oF(92, INK()), x: CX, y: 1085, align: 'center' }, K.k1comp, t, 0.12, 0.4);
}

// ------------------------------------------------------------------ beat 2: Only 37 percent replied within an hour. 23 percent never replied.
const F23 = (() => { const o = oD(170, '#fff'); return { o, segs: wordFrost(wd(2, '23_percent').s.split(' ')[0], o, 70, 23, 26) }; })();
function beat2(t) {
  const sp = E.inOutCubic(P(t, K.p23 - 0.32, 0.5));
  const n37 = wd(2, '37_percent').s.split(' '), n23 = wd(2, '23_percent').s.split(' ');
  line(IT(2, 'only', oF(62, SOFT()), {}), CX, 548, 'center', t);
  // 37 percent: huge and hot, then it steps left to make room
  const x37 = lerp(CX, 330, sp), s37 = lerp(290, 158, sp), y37 = lerp(805, 790, sp);
  slam(n37[0], { ...oD(s37, C.hot), x: x37, y: y37, align: 'center' }, K.p37, t, 0.3);
  const pc = P(t, K.p37 + 0.15 - ANT, 0.3);
  dt(n37[1], { ...oD(lerp(58, 42, sp), INK(), { wt: 600, ls: 0.02 }), x: x37, y: y37 + lerp(66, 48, sp), align: 'center', rv: E.outExpo(pc), alpha: cl(pc * 3) });
  // its caption: one line, then two short lines in the left half
  const cap1 = 1 - P(t, K.p23 - 0.4, 0.2), cap2 = P(t, K.p23 - 0.2, 0.3);
  group(CX, 935, 1, 0, 0, 0, cap1, () => line(IT(2, 'replied within an hour', oF(46, INK())), CX, 935, 'center', t));
  group(330, 900, 1, 0, 0, 0, cap2, () => { line(IT(2, 'replied within', oF(40, INK())), 330, 896, 'center', 99); line(IT(2, 'an hour', oF(40, INK())), 330, 940, 'center', 99); });
  // 23 percent: lands in the right half, cold, and frosts over on "never replied."
  const cold = P(t, K.never - 0.1, 0.8);
  const c23 = rgba(mixc(STEEL, [120, 150, 175], cold));
  slam(n23[0], { ...oD(158, c23), x: 640, y: 790, align: 'center' }, K.p23, t, 0.3);
  const pc2 = P(t, K.p23 + 0.15 - ANT, 0.3);
  dt(n23[1], { ...oD(42, INK(), { wt: 600, ls: 0.02 }), x: 640, y: 838, align: 'center', rv: E.outExpo(pc2), alpha: cl(pc2 * 3) });
  line(IT(2, 'never', oF(40, rgba(STEEL))), 640, 896, 'center', t);
  line(IT(2, 'replied#1', oF(40, rgba(STEEL))), 640, 940, 'center', t);
  if (cold > 0) { c.save(); c.translate(640, 790); c.scale(158 / 170, 158 / 170); drawFrost(F23.segs, cold, 'rgba(255,255,255,1)', 0.95, 1.7); c.restore(); }
}

// ------------------------------------------------------------------ beat 3: over a million leads; seven times likelier than one more hour
const LEADROWS = (() => { const r = rng(303), s = wd(3, 'leads').s.replace(/[^a-z]/gi, ''); return Array.from({ length: 30 }, (_, k) => ({ y: 250 + k * 46, off: r() * 400, sp: 10 + r() * 16, dir: k % 2 ? 1 : -1, txt: Array(26).fill(s).join('  ') })); })();
function beat3(t) {
  const up = E.inOutCubic(P(t, K.replying - 0.5, 0.65));
  // a quiet field of the word, a million times over (texture, not a count)
  const fa = P(t, K.million - 0.2, 0.6) * (1 - up * 0.6);
  if (fa > 0) {
    for (const r of LEADROWS) dt(r.txt, { ...oF(30, INK()), x: -200 - r.off + r.dir * (t - BS[3]) * r.sp, y: r.y, align: 'left', alpha: 0.075 * fa });
  }
  group(CX, 800, lerp(1, 0.5, up), 0, lerp(0, -440, up), 0, 1, () => {
    line(IT(3, 'in over', oF(70, SOFT())), CX, 650, 'center', t);
    const om = oD(190, INK()); om.size = Math.min(190, 190 * 700 / lineW(IT(3, 'a million', om)));
    line(IT(3, 'a million', om), CX, 845, 'center', t, { gap: 0.3 });
    line(IT(3, 'leads', oF(96, INK())), CX, 975, 'center', t);
  });
  // under the clock: the comparison
  const sw = P(t, K.than3 - 0.2, 0.25);
  line(IT(3, 'replying within the hour', oF(50, INK()), { the: { color: C.hot }, hour: { color: C.hot } }), CX, 875, 'center', t);
  group(CX, 925, 1, 0, -10 * sw, 0, 1 - sw, () => line(IT(3, 'made reaching a#1 decision maker', oF(44, SOFT())), CX, 925, 'center', t));
  group(CX, 925, 1, 0, 10 * (1 - sw), 0, sw, () => line(IT(3, 'than waiting one more hour#1', oF(46, rgba(STEEL))), CX, 925, 'center', t));
  // "seven" set seven times, receding: the front copy is hot, six echoes stack back into depth
  const t7 = K.seven3, s7 = wd(3, 'seven').s, o7 = oD(150, C.hot); o7.size = Math.min(150, 150 * 560 / mw(s7, o7));
  for (let k = 6; k >= 0; k--) {
    const q = P(t, t7 - ANT + (6 - k) * 0.045, 0.3); if (q <= 0) continue;
    // a stack of layers: each copy is paper filled and inked at the edge, so the nearer ones cover the farther
    const sc = Math.pow(0.9, k), yy = 1150 - k * 27 + (1 - E.outCubic(q)) * 30, al = cl(q * 3);
    if (k === 0) { dt(s7, { ...o7, color: C.hot, x: CX, y: yy, align: 'center', alpha: al }); continue; }
    dt(s7, { ...o7, size: o7.size * sc, color: rgba(mixc(PC.top, PC.ink, 0.04 * (7 - k))), x: CX, y: yy, align: 'center', alpha: al });
    dt(s7, { ...o7, size: o7.size * sc, color: INK(0.75 - k * 0.07), stroke: 1.6, x: CX, y: yy, align: 'center', alpha: al });
  }
  line(IT(3, 'nearly', oF(46, SOFT())), 150, 1010, 'left', t);
  line(IT(3, 'times likelier', oF(60, INK())), CX, 1228, 'center', t);
}

// ------------------------------------------------------------------ beat 4: Against waiting a day or more then sixty times better.
function beat4(t) {
  line(IT(4, 'against waiting', oF(58, SOFT())), CX, 352, 'center', t);
  line(IT(4, 'a day or more', oD(84, rgba(STEEL)), { a: { f: 'F', size: 62 }, or: { f: 'F', size: 62 } }), CX, 1160, 'center', t);
  line(IT(4, 'the first hour', oF(54, INK())), CX, 562, 'center', t);
  line(IT(4, 'did more#1 than', oF(44, SOFT())), CX, 622, 'center', t);
  const o6 = oD(230, C.hot); o6.size = Math.min(230, 230 * 560 / mw(wd(4, 'sixty').s, o6));
  slam(wd(4, 'sixty').s, { ...o6, x: CX, y: 830, align: 'center' }, K.sixty, t, 0.4, 0.36);
  line(IT(4, 'times', oD(84, INK())), CX, 915, 'center', t);
  line(IT(4, 'better', oF(74, INK())), CX, 1000, 'center', t);
}

// ------------------------------------------------------------------ beat 5: The lesson: a lead goes cold in hours, not days.
const FLEAD = (() => { const o = oD(290, '#fff'); return { o, segs: wordFrost(wd(5, 'lead').s, o, 120, 51, 34) }; })();
const FCOLD = (() => { const o = oD(250, '#fff'); return { o, segs: wordFrost(wd(5, 'cold').s, o, 110, 52, 30) }; })();
const EDGE = (() => {
  const r = rng(808), seeds = [];
  for (let k = 0; k < 120; k++) {
    const e = Math.floor(r() * 4), u = Math.pow(r(), 1.7) * 0.5 * (r() < 0.5 ? 1 : -1) + 0.5;
    const [x, y, a] = e === 0 ? [u * 1080, -6, Math.PI / 2] : e === 1 ? [1086, u * 1920, Math.PI] : e === 2 ? [u * 1080, 1926, -Math.PI / 2] : [-6, u * 1920, 0];
    seeds.push([x, y, a + (r() - 0.5) * 1.0, 60 + r() * 150, r() * 0.45]);
  }
  return dendrites(seeds, 809, { step: 10, branch: 0.5, depth: 3, span: 0.55 });
})();
function beat5(t) {
  const iceC = rgba(ICE), fr = rgba(FROST);
  line(IT(5, 'the lesson', oF(66, rgba(mixc(PC.soft, FROST, 0.6)))), CX, 365, 'center', t);
  const cool = E.inOutSine(P(t, K.cold - 0.08, 0.7));
  const leadCol = rgba(mixc(HOT, ICE, cool));
  line(IT(5, 'a', oF(72, fr)), 150, 552, 'left', t);
  const pl = P(t, wd(5, 'lead').t - ANT, 0.34);
  if (pl > 0) {
    const e = E.outCubic(pl), o = { ...FLEAD.o, color: leadCol, x: CX, y: 780, align: 'center', sc: 1 + 0.25 * (1 - e), alpha: cl(pl * 4), glow: 60 * (1 - cool), glowCol: 'rgba(255,90,50,0.8)' };
    dt(wd(5, 'lead').s, o);
    c.save(); c.translate(CX, 780); drawFrost(FLEAD.segs, P(t, K.cold - 0.05, 1.7), fr, 0.9, 1.8); c.restore();
  }
  line(IT(5, 'goes', oF(66, fr)), CX, 880, 'center', t);
  const pc = P(t, K.cold - ANT, 0.34);
  if (pc > 0) {
    slam(wd(5, 'cold').s, { ...FCOLD.o, color: iceC, x: CX, y: 1090, align: 'center' }, K.cold, t, 0.3);
    c.save(); c.translate(CX, 1090); drawFrost(FCOLD.segs, P(t, K.cold + 0.05, 1.3), fr, 0.95, 1.8); c.restore();
  }
  line(IT(5, 'in hours not days', oF(56, fr), { hours: { f: 'D', size: 72, color: fr }, days: { alpha: 0.55 } }), CX, 1215, 'center', t);
}
function edgeFrost(t) {
  const grow = P(t, BS[5] - 0.1, K.days - BS[5] + 0.6), thaw = 1 - P(t, K.busier - 0.4, 0.9);
  const p = grow * (t < BS[6] ? 1 : lerp(1, 0.55, P(t, BS[6], 0.6))) * thaw;
  if (p <= 0) return;
  const onPaper = P(t, BS[6] - 0.1, 0.6);
  const col = rgba(mixc(FROST, [150, 178, 198], onPaper));
  c.setTransform(S, 0, 0, S, OX, OY); GA = 1;
  // a frost bloom at the edges of the glass
  c.save(); c.globalAlpha = 0.5 * p * (1 - onPaper * 0.7);
  const g = c.createRadialGradient(540, 960, 620, 540, 960, 1150); g.addColorStop(0, 'rgba(225,240,250,0)'); g.addColorStop(1, 'rgba(225,240,250,0.55)');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920); c.restore();
  drawFrost(EDGE, p, col, 0.85, 2);
}

// ------------------------------------------------------------------ beat 6: Busier
function chip(x, y, w, h, col, line_, a, tail = 1) {
  if (a * GA <= 0.003) return;
  c.save(); c.globalAlpha = GA * a;
  rrect(x, y, w, h, h * 0.36); c.fillStyle = col; c.fill();
  c.beginPath(); c.moveTo(x + (tail > 0 ? 18 : w - 18), y + h - 2); c.lineTo(x + (tail > 0 ? 8 : w - 8), y + h + 12); c.lineTo(x + (tail > 0 ? 34 : w - 34), y + h - 2); c.fill();
  c.fillStyle = line_; const n = h > 60 ? 2 : 1;
  for (let k = 0; k < n; k++) { rrect(x + 16, y + h / 2 - (n - 1) * 9 + k * 18 - 4, (w - 32) * (k ? 0.6 : 0.9), 8, 4); c.fill(); }
  c.restore();
}
function tick(x, y, s, p, col, lw = 4) {
  if (p <= 0) return;
  c.save(); c.globalAlpha = GA; c.strokeStyle = col; c.lineWidth = lw; c.lineCap = 'round'; c.lineJoin = 'round';
  const pts = [[-0.5, 0], [-0.15, 0.35], [0.55, -0.4]], L1_ = 0.49, L2_ = 1.03, tot = L1_ + L2_, d = p * tot;
  c.beginPath(); c.moveTo(x + pts[0][0] * s, y + pts[0][1] * s);
  if (d <= L1_) c.lineTo(x + lerp(pts[0][0], pts[1][0], d / L1_) * s, y + lerp(pts[0][1], pts[1][1], d / L1_) * s);
  else { c.lineTo(x + pts[1][0] * s, y + pts[1][1] * s); const q = (d - L1_) / L2_; c.lineTo(x + lerp(pts[1][0], pts[2][0], q) * s, y + lerp(pts[1][1], pts[2][1], q) * s); }
  c.stroke(); c.restore();
}
// the four lens drawings (local units: the lens radius is 250)
const GREY = '#e6ddcf', GREY2 = '#cfc4b2', INKD = '#1b1713';
function lensWebsite(t) {
  const pb = E.outCubic(P(t, FW[0], 0.4));
  c.save(); c.translate(0, (1 - pb) * 26);
  fillR(-176, -132, 352, 270, 16, 'rgba(40,30,20,0.12)'); // shadow
  fillR(-180, -142, 352, 270, 16, '#ffffff');
  c.save(); c.globalAlpha = GA * 0.3; rrect(-180, -142, 352, 270, 16); c.strokeStyle = INKD; c.lineWidth = 2; c.stroke(); c.restore();
  fillR(-180, -142, 352, 34, 16, '#efe7da'); fillR(-180, -124, 352, 16, 0, '#efe7da');
  [0, 1, 2].forEach((k) => disc(-160 + k * 16, -125, 5, ['#e0432a', '#e8b33a', '#7fb069'][k], 0.8));
  fillR(-100, -133, 200, 17, 8, '#ffffff');
  fillR(-158, -90, 210, 74, 8, GREY); fillR(-158, 0, 150, 11, 5, GREY2); fillR(-158, 22, 120, 11, 5, GREY2); fillR(-158, 44, 170, 11, 5, GREY2);
  fillR(-158, 78, 92, 26, 13, INKD, 0.85);
  // the chat: a button that opens into a panel; question, typing, a reply right away
  const bt = E.outBack(P(t, FW[0] + 0.15, 0.35), 2);
  const op = E.outBack(P(t, K.chat - 0.08, 0.38), 1.3);
  if (op < 0.02) disc(138, 102, 24 * bt, C.blue);
  else {
    c.save(); c.translate(150, 116); c.scale(op, op); c.translate(-150, -116);
    fillR(12, -86, 168, 214, 14, 'rgba(20,30,60,0.14)');
    fillR(8, -92, 168, 214, 14, '#ffffff');
    c.save(); c.globalAlpha = GA * 0.25; rrect(8, -92, 168, 214, 14); c.strokeStyle = INKD; c.lineWidth = 2; c.stroke(); c.restore();
    fillR(8, -92, 168, 34, 14, C.blue); fillR(8, -72, 168, 14, 0, C.blue);
    disc(28, -75, 7, '#ffffff', 0.9); fillR(42, -79, 60, 8, 4, '#ffffff', 0.8);
    const q1 = E.outBack(P(t, K.chat + 0.1, 0.3));
    if (q1 > 0) { c.save(); c.translate(22, -40); c.scale(q1, q1); fillR(0, 0, 110, 34, 12, GREY); fillR(12, 13, 78, 8, 4, GREY2); c.restore(); }
    const ty = P(t, K.chat + 0.28, 0.1) * (1 - P(t, K.website - 0.12, 0.08));
    for (let k = 0; k < 3; k++) disc(150 - 34 + k * 14, 18, 4.5, C.blue, ty * (0.4 + 0.6 * (0.5 + 0.5 * Math.sin(t * 14 - k))));
    const q2 = E.outBack(P(t, K.website - 0.1, 0.32));
    if (q2 > 0) { c.save(); c.translate(164, 2); c.scale(q2, q2); fillR(-120, 0, 120, 52, 14, C.blue); fillR(-106, 14, 90, 8, 4, '#ffffff', 0.9); fillR(-106, 30, 60, 8, 4, '#ffffff', 0.9); c.restore(); }
    c.restore();
  }
  c.restore();
}
function lensPhone(t) {
  const pb = E.outCubic(P(t, FW[1], 0.4)), ans = E.inOutCubic(P(t, K.receptionist - 0.06, 0.3));
  const ring = (1 - ans) * P(t, FW[1] + 0.1, 0.1);
  c.save(); c.translate(-10, (1 - pb) * 30); c.rotate(ring * 0.05 * Math.sin(t * 46));
  fillR(-84, -172, 184, 360, 32, 'rgba(30,20,10,0.15)');
  fillR(-92, -182, 184, 360, 32, INKD);
  const sc = mixc([246, 240, 230], hex(C.blue), ans);
  fillR(-82, -172, 164, 340, 25, rgba(sc));
  fillR(-24, -166, 48, 10, 5, INKD);
  // incoming: a generic caller and the answer button
  const inc = 1 - ans;
  disc(0, -70, 38, GREY2, inc); disc(0, -82, 14, '#ffffff', inc * 0.9);
  c.save(); c.globalAlpha = GA * inc * 0.9; c.fillStyle = '#ffffff'; c.beginPath(); c.ellipse(0, -48, 24, 13, 0, Math.PI, 0); c.fill(); c.restore();
  const pul = 0.5 + 0.5 * Math.sin(t * 9);
  disc(0, 112, 30 + 6 * pul * inc, C.blue, inc * 0.25); disc(0, 112, 26, C.blue, inc);
  // answered: the AI receptionist speaks (a live waveform)
  if (ans > 0) {
    dt('AI receptionist', { f: 'I', wt: 600, size: 23, color: '#ffffff', x: 0, y: -104, align: 'center', alpha: ans });
    disc(0, -40, 26, '#ffffff', ans * 0.2); disc(0, -40, 15, '#ffffff', ans * 0.9);
    for (let k = 0; k < 13; k++) {
      const hh = 8 + 44 * Math.abs(noise1(t * 7 + k * 0.9, k)) * (0.6 + 0.4 * Math.sin(k * 0.7 + 1));
      fillR(-66 + k * 11, 40 - hh / 2, 6, hh, 3, '#ffffff', ans * 0.95);
    }
  }
  c.restore();
  // ringing arcs beside the phone
  if (ring > 0.01) for (let k = 0; k < 3; k++) {
    const u = ((t * 1.8 + k / 3) % 1);
    c.save(); c.globalAlpha = GA * ring * (1 - u); c.strokeStyle = C.blue; c.lineWidth = 4; c.lineCap = 'round';
    c.beginPath(); c.arc(-10, -40, 120 + u * 70, -0.5, 0.5); c.stroke(); c.beginPath(); c.arc(-10, -40, 120 + u * 70, Math.PI - 0.5, Math.PI + 0.5); c.stroke(); c.restore();
  }
}
function lensInbox(t) {
  const pb = E.outCubic(P(t, FW[2], 0.4));
  c.save(); c.translate(0, (1 - pb) * 26);
  fillR(-196, -148, 250, 300, 16, 'rgba(40,30,20,0.12)');
  fillR(-200, -156, 250, 300, 16, '#ffffff');
  c.save(); c.globalAlpha = GA * 0.25; rrect(-200, -156, 250, 300, 16); c.strokeStyle = INKD; c.lineWidth = 2; c.stroke(); c.restore();
  fillR(-200, -156, 250, 34, 16, '#efe7da'); fillR(-200, -136, 250, 14, 0, '#efe7da');
  for (let k = 0; k < 4; k++) {
    const q = E.outBack(P(t, Math.min(FW[2] + 0.3 + k * 0.22, K.every - 0.12 + k * 0.13), 0.32), 1.4); if (q <= 0) continue;
    const y = -108 + k * 62;
    c.save(); c.globalAlpha = GA * cl(q * 3); c.translate(0, (1 - q) * -30);
    disc(-174, y + 22, 14, [C.hot, '#e8b33a', C.steel, '#7fb069'][k], 0.85);
    fillR(-150, y + 12, 120, 9, 4, GREY2); fillR(-150, y + 28, 80, 8, 4, GREY);
    c.restore();
    tick(18, y + 22, 26, P(t, K.saved - 0.06 + k * 0.08, 0.25), C.blue, 4);
  }
  // the owner's phone: an inquiry flies over and lands as a notification
  fillR(84, -126, 112, 250, 20, INKD);
  fillR(90, -120, 100, 238, 15, '#f6f0e6');
  const fly = E.inOutCubic(P(t, K.sent6 - 0.1, 0.42));
  if (fly > 0 && fly < 1) { const x = lerp(-120, 140, fly), y = lerp(-86, -70, fly) - Math.sin(Math.PI * fly) * 70; fillR(x - 34, y - 12, 68, 24, 8, C.blue, 0.9); }
  const nt = E.outBack(P(t, K.you6 - 0.15, 0.3));
  if (nt > 0) {
    c.save(); c.translate(140, -82); c.scale(nt, nt);
    fillR(-44, -20, 88, 44, 9, C.blue); fillR(-34, -8, 54, 7, 3, '#ffffff', 0.9); fillR(-34, 6, 36, 7, 3, '#ffffff', 0.9);
    c.restore();
    c.save(); c.translate(140, 0); c.rotate(0.05 * Math.sin(t * 50) * (1 - P(t, K.you6 + 0.1, 0.3))); c.restore();
  }
  c.restore();
}
function lensDayNight(t, r) {
  // a sky that turns: day half and night half, while the hand runs round the clock twice
  const h = handH(t), a = ang(h);
  c.save(); c.rotate(a + Math.PI / 2);
  const gd = c.createLinearGradient(0, -r, 0, 0); gd.addColorStop(0, '#ffcf7a'); gd.addColorStop(1, '#fff1d6');
  c.globalAlpha = GA; c.fillStyle = gd; c.beginPath(); c.arc(0, 0, r, Math.PI, 0); c.closePath(); c.fill();
  const gn = c.createLinearGradient(0, r, 0, 0); gn.addColorStop(0, '#0e1733'); gn.addColorStop(1, '#22305e');
  c.fillStyle = gn; c.beginPath(); c.arc(0, 0, r, 0, Math.PI); c.closePath(); c.fill();
  disc(0, -r * 0.55, r * 0.17, '#ffb845'); disc(0, -r * 0.55, r * 0.26, '#ffb845', 0.25);
  disc(0, r * 0.55, r * 0.15, '#f4f1e6'); disc(r * 0.06, r * 0.52, r * 0.13, '#22305e');
  const R = rng(5);
  for (let k = 0; k < 22; k++) { const sa = R() * Math.PI, sr = r * (0.2 + R() * 0.7); disc(Math.cos(sa) * sr, Math.sin(sa) * sr, 1.6 + R() * 1.8, '#ffffff', 0.5 + 0.5 * Math.sin(t * 5 + k)); }
  c.restore();
  hand(0, 0, r * 1.1, a, '#ffffff', 0.55); hand(0, 0, r * 1.06, a, INKD, 1);
  disc(0, 0, 9, INKD); disc(0, 0, 4, C.blue);
}
const LENS = [lensWebsite, lensPhone, lensInbox, lensDayNight];
function lensContent(t, x, y, r, a) {
  let cur = -1; for (let k = 0; k < 4; k++) if (t >= FW[k] - 0.05) cur = k;
  if (cur < 0) return;
  const k = r / 250, cr = r * 0.9;
  c.save(); const g = GA; GA *= a;
  c.beginPath(); c.arc(x, y, cr, 0, TAU); c.clip();
  const draw = (i) => { c.save(); c.translate(x, y); c.scale(k, k); LENS[i](t, 250 * 0.9); c.restore(); };
  // each feature arrives with a clock wipe: a sweep from twelve, a blue second hand on its edge
  const sw = E.inOutCubic(P(t, FW[cur] - 0.05, 0.36));
  if (cur > 0 && sw < 1) draw(cur - 1);
  if (sw > 0) {
    c.save();
    if (sw < 1) { c.beginPath(); c.moveTo(x, y); c.arc(x, y, cr + 2, -Math.PI / 2, -Math.PI / 2 + TAU * sw); c.closePath(); c.clip(); }
    c.globalAlpha = GA; c.fillStyle = C.white; c.fillRect(x - cr, y - cr, cr * 2, cr * 2);
    draw(cur); c.restore();
    if (sw < 1) { const aa = -Math.PI / 2 + TAU * sw; c.globalAlpha = GA; c.strokeStyle = C.blue; c.lineWidth = 4; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(aa) * cr, y + Math.sin(aa) * cr); c.stroke(); }
  }
  GA = g; c.restore();
}
function lockup(t, tB) {
  const { D, sw, rr, oW, ww, gap, lx, cx, cy } = LK;
  const breathe = 1 + 0.006 * Math.sin((t - tB) * 1.9);
  group(CX, cy, breathe, 0, 0, 0, 1, () => {
    if (t >= tB - 0.04) {
      c.save(); c.globalAlpha = GA; c.lineWidth = sw; c.strokeStyle = C.blue; c.beginPath(); c.arc(cx, cy, rr, 0, TAU); c.stroke();
      const sa = -Math.PI / 4 + (t - tB) * 0.9; c.globalAlpha = GA * 0.35; c.strokeStyle = '#a9ccff'; c.lineWidth = sw * 0.34;
      c.beginPath(); c.arc(cx, cy, rr, sa, sa + 0.7); c.stroke(); c.restore();
    }
    const nodeP = P(t, tB - 0.04, 0.32);
    if (nodeP > 0) {
      const nx = cx + rr * Math.cos(-Math.PI / 4), ny = cy + rr * Math.sin(-Math.PI / 4), s = E.outBack(nodeP, 2.4), nr = sw * 0.74;
      const pulse = 0.5 + 0.5 * Math.sin((t - tB) * 2.6);
      disc(nx, ny, nr * (1.9 + 0.3 * pulse), C.blueL, 0.2 * pulse * cl(nodeP * 2));
      disc(nx, ny, (nr + 6) * s, rgba(PC.top)); disc(nx, ny, nr * s, C.blueL);
    }
    stagger('Busier', { ...oW, color: INK(), x: lx + D + gap, y: cy + oW.size * 0.35, align: 'left' }, tB + 0.08, t, 0.36, 0.045);
    const sub = { f: 'I', wt: 400, size: 54, color: INK(0.9) };
    const q1 = E.outExpo(P(t, tB + 0.38, 0.5));
    dt('More booked customers.', { ...sub, x: CX, y: cy + 192, align: 'center', rv: q1, alpha: cl(q1 * 3) });
    const q2 = E.outExpo(P(t, tB + 0.58, 0.5));
    dt('busier.ca', { ...sub, wt: 600, color: C.blue, x: CX, y: cy + 272, align: 'center', rv: q2, alpha: cl(q2 * 3) });
    const rl = E.outCubic(P(t, tB + 0.66, 0.6));
    if (rl > 0) fillR(CX - 60 * rl, cy + 122, 120 * rl, 2, 1, C.blue, 0.5);
  });
  void ww;
}
function beat6(t) {
  const fA = 1 - P(t, K.busier - 0.3, 0.25), fB = 1 - P(t, FW[0] - 0.32, 0.22);
  // the question, while the hand creeps on and an inquiry waits
  group(CX, 380, 1, 0, -30 * (1 - fA), 0, fA, () => line(IT(6, 'how fast', oD(124, INK())), CX, 395, 'center', t, { gap: 0.3 }));
  group(CX, 1130, 1, 0, 0, 0, fA, () => fline(IT(6, 'do you answer a new inquiry', oF(54, INK())), CX, 1135, t, 700));
  const ci = E.outBack(P(t, K.inquiry6 - 0.2, 0.4)) * fB;
  if (ci > 0) {
    c.save(); c.translate(668, 520); c.scale(ci, ci); c.translate(-668, -520);
    c.save(); c.globalAlpha = GA * 0.12; rrect(586, 474, 172, 82, 22); c.fillStyle = '#000'; c.fill(); c.restore();
    chip(580, 466, 172, 82, '#ffffff', GREY2, 1);
    const ans = P(t, K.right - 0.05, 0.25);
    disc(745, 470, 13, ans > 0.5 ? C.blue : C.hot, 1);
    if (ans <= 0.5) disc(745, 470, 13 + 8 * (0.5 + 0.5 * Math.sin(t * 8)), C.hot, 0.25);
    tick(745, 471, 14, P(t, K.right + 0.05, 0.2), '#ffffff', 3.5);
    c.restore();
  }
  // Busier answers it right away
  const rb = E.outBack(P(t, K.right + 0.05, 0.35)) * fB;
  if (rb > 0) { c.save(); c.translate(560, 600); c.scale(rb, rb); c.translate(-560, -600); chip(470, 570, 190, 64, C.blue, 'rgba(255,255,255,0.9)', 1, -1); c.restore(); }
  const pr = P(t, K.right - 0.05, 0.7);
  if (pr > 0 && pr < 1) { const s = clockState(t); c.save(); c.globalAlpha = GA * (1 - pr) * fB; c.strokeStyle = C.blue; c.lineWidth = 6; c.beginPath(); c.arc(s.x, s.y, s.r * (1 + 0.25 * E.outCubic(pr)), 0, TAU); c.stroke(); c.restore(); }
  group(CX, 380, 1, 0, 0, 0, fB, () => stagger(wd(6, 'busier').s, { f: 'I', wt: 600, size: 132, ls: -0.01, color: INK(), x: CX, y: 405, align: 'center' }, K.busier, t, 0.36, 0.04));
  group(CX, 1120, 1, 0, 0, 0, fB * (1 - fA), () => {
    fline(IT(6, 'is one system that answers', oF(52, INK())), CX, 1122, t, 700);
    line(IT(6, 'right away', oD(100, C.blue), {}), CX, 1222, 'center', t, { gap: 0.3 });
  });
  // the features: words above and below the lens, one set per feature
  const sets = [
    [IT(6, 'a#1 chat', oD(128, C.blue), { 'a#1': { f: 'F', size: 72, color: SOFT() } }), IT(6, 'on your website', oF(58, INK()))],
    [IT(6, 'an ai receptionist', oD(104, C.blue), { an: { f: 'F', size: 70, color: SOFT() } }), IT(6, 'on#1 your#1 phone', oF(58, INK()))],
    [IT(6, 'and every inquiry#1', oD(116, C.blue), { and: { f: 'F', size: 70, color: SOFT() }, every: { f: 'F', size: 70, color: SOFT() } }), IT(6, 'saved and#1 sent to you#1', oF(58, INK()))],
    [IT(6, 'day and#2 night', oD(128, C.blue), { 'and#2': { f: 'F', size: 76, color: SOFT() } }), null],
  ];
  for (let k = 0; k < 4; k++) {
    const tin = FW[k], tout = k < 3 ? FW[k + 1] : K.tB + 0.45; // day and night lifts away while the lockup builds
    const a = P(t, tin - 0.2, 0.15) * (1 - P(t, tout - 0.12, 0.18)); if (a <= 0) continue;
    const lift = E.inCubic(P(t, tout - 0.12, 0.18));
    const ant = k === 3 ? 0.2 : ANT;
    group(CX, 430, 1, 0, -26 * lift, 0, a, () => fline(sets[k][0], CX, 440, t, 690, { gap: 0.3, ant }));
    if (sets[k][1]) group(CX, 1135, 1, 0, 18 * lift, 0, a, () => fline(sets[k][1], CX, 1140, t, 720, { ant }));
  }
  if (t >= K.tB - 0.6) lockup(t, K.tB);
}

// ------------------------------------------------------------------ hits
(() => {
  hit(wd(0, 'seven').t, 0.6); hit(wd(0, 'times').t, 0.3); hit(wd(0, 'decision').t, 0.15);
  hit(wd(1, '2011').t, 0.3); hit(K.k1n + 0.25, 0.45);
  hit(K.p37, 0.6); hit(K.p23, 0.45);
  hit(K.seven3, 0.55);
  hit(K.day4, 0.25); hit(K.first4, 0.3); hit(K.sixty, 0.85);
  hit(wd(5, 'lead').t, 0.35); hit(K.cold, 0.7);
  hit(K.right, 0.45); hit(K.tB, 0.25);
})();

// ------------------------------------------------------------------ camera and transitions
function camera(t) {
  const i = beatAt(t), b0 = BS[i], b1 = bEnd(i);
  const push = 1 + 0.03 * E.inOutSine(P(t, b0, b1 - b0));
  const sh = shake(t);
  const drift = { x: 5 * noise1(t * 0.45, 3), y: 6 * noise1(t * 0.38, 7), r: 0.004 * noise1(t * 0.27, 11) };
  return { x: sh.x + drift.x, y: sh.y + drift.y, rot: drift.r + sh.r, sc: push };
}
function applyCam(x, cam) {
  x.setTransform(S, 0, 0, S, OX, OY);
  x.translate(CX + cam.x, 800 + cam.y); x.rotate(cam.rot); x.scale(cam.sc, cam.sc); x.translate(-CX, -800);
}
// beat changes: a clock wipe (a vermilion second hand sweeps one turn round the clock's centre) or a soft continuation
const WIPE = [false, true, false, true, false, true, true];
const WD = 0.46;
const wipeAt = (t) => { for (let j = 1; j < NB; j++) if (WIPE[j] && t >= BS[j] - 0.12 && t < BS[j] - 0.12 + WD) return { j, p: E.inOutCubic((t - BS[j] + 0.12) / WD) }; return null; };
const BEATS = [beat0, beat1, beat2, beat3, beat4, beat5, beat6];
function drawBeat(x, i, t, cam, alpha = 1) {
  c = x; applyCam(x, cam); GA = alpha; c.globalAlpha = 1; BEATS[i](t); GA = 1;
}
const clear = (x) => { x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, H); };
function render(frame) {
  const t = frame / FPS;
  const p = pal(t); PC = p;
  const cam = camera(t), i = beatAt(t);
  c = mctx; background(t, cam, p);
  applyCam(mctx, cam); GA = 1;
  const cs = clockLayer(t, p);
  applyCam(mctx, cam); dotsLayer(t);
  // the type layer
  const wp = wipeAt(t);
  clear(l1);
  if (wp) {
    clear(l2);
    drawBeat(l1, wp.j - 1, t, cam); drawBeat(l2, wp.j, t, cam);
    const sector = (x, inv) => {
      applyCam(x, cam); x.globalCompositeOperation = inv ? 'destination-out' : 'destination-in';
      x.beginPath(); x.moveTo(cs.x, cs.y); x.arc(cs.x, cs.y, 3000, -Math.PI / 2, -Math.PI / 2 + TAU * Math.max(0.0001, wp.p)); x.closePath(); x.fillStyle = '#000'; x.fill();
      x.globalCompositeOperation = 'source-over';
    };
    sector(l2, false); sector(l1, true);
  } else {
    if ((i === 2 || i === 4) && t - BS[i] < 0.32) drawBeat(l1, i - 1, t, cam, 1 - E.inOutSine(P(t, BS[i], 0.32)));
    drawBeat(l1, i, t, cam);
  }
  c = mctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1;
  c.drawImage(L1, 0, 0); if (wp) c.drawImage(L2, 0, 0);
  // the second hand of the wipe
  if (wp) {
    applyCam(mctx, cam); const a = -Math.PI / 2 + TAU * wp.p;
    c.save(); c.globalAlpha = Math.sin(Math.PI * wp.p) * 0.95 + 0.05; c.strokeStyle = C.hot; c.lineWidth = 4; c.lineCap = 'round';
    c.beginPath(); c.moveTo(cs.x - Math.cos(a) * 60, cs.y - Math.sin(a) * 60); c.lineTo(cs.x + Math.cos(a) * 2400, cs.y + Math.sin(a) * 2400); c.stroke();
    c.fillStyle = C.hot; c.beginPath(); c.arc(cs.x, cs.y, 10, 0, TAU); c.fill(); c.restore();
  }
  edgeFrost(t);
  octx.setTransform(1, 0, 0, 1, 0, 0); octx.globalAlpha = 1; octx.globalCompositeOperation = 'source-over';
  octx.drawImage(M, 0, 0);
  finish(t, frame, p);
}

// check every word lookup once before reporting ready: a re-voice with a missing word fails loudly here
for (let i = 0; i < NB; i++) for (const u of [0, 0.5, 0.999]) render(Math.floor(lerp(BS[i], bEnd(i), u) * FPS));

window.KF = { width: W, height: H, fps: FPS, duration: DUR, canvas: out, render: async (i) => render(i) };
window.KF_READY = true;
