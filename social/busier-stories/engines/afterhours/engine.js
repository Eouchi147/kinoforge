// engine.js: the "After hours" video engine. A story page calls boot(); the engine loads script.json,
// timeline.json, plan.json and render.json from the story folder, compiles the plan (every cue is a word of the
// narration, never a second), checks every component and every on-screen word, and exposes window.KF.
// Frames are a pure function of time: render(i, t) has no state, so any frame renders on its own.
import {
  c, setCtx, setLang, clamp, lerp, E, spring, rgba, mix, noise1, grain, makeGrain, setNarration, norm, FONT, glow,
} from './core.js';
import { PLACES } from './places.js';
import { figure, sleeper, makeLook, POSE_NAMES } from './people.js';
import { SCREENS, phoneBody, PH, SW, SH } from './screens.js';
import { exampleTag, clockStamp, featureLabel, lessonCard, lockup, rewindFx, stamp, SAFE } from './overlays.js';

const TRANSITIONS = ['cut', 'dissolve', 'pan', 'whip', 'push', 'tilt', 'rewind'];
const CARDS = ['lesson', 'lockup'];
const FPS = 30;
const TOD = { night: 0, dusk: 0.42, dawn: 0.5, morning: 0.78, day: 1 };
const MOOD = {
  warm: { tint: '#ffb070', a: 0.06, vig: 0.42 },
  tense: { tint: '#5a7cff', a: 0.07, vig: 0.5 },
  bright: { tint: '#fff0c0', a: 0.05, vig: 0.3 },
};

// ------------------------------------------------------------------ cue resolution (words, never seconds)
// "word"          first match of the word in the current beat (case and punctuation ignored)
// "word#2"        second match in the beat
// "b3:word"       a word in beat 3 (beats count from 0)
// "word^end"      the end of the word instead of its start
// "beat" / "beat^end"   the start or end of the current beat
export function makeResolver(tl) {
  const nrm = (s) => norm(s).replace(/[.']/g, '');
  return function resolve(ref, beat, ctx = '') {
    if (typeof ref !== 'string') throw new Error(`cue must be a word (string), got ${JSON.stringify(ref)} ${ctx}`);
    let s = ref, b = beat, end = false, n = 1;
    const m = s.match(/^b(\d+):(.*)$/); if (m) { b = +m[1]; s = m[2]; }
    if (s.endsWith('^end')) { end = true; s = s.slice(0, -4); }
    const h = s.match(/^(.*)#(\d+)$/); if (h) { s = h[1]; n = +h[2]; }
    if (!tl.beats[b]) throw new Error(`no beat ${b} for cue "${ref}" ${ctx}`);
    if (s === 'beat') return end ? tl.beats[b].end : tl.beats[b].start;
    const hits = tl.words.filter((w) => w.beat === b && nrm(w.w) === nrm(s));
    if (!hits[n - 1]) {
      const say = tl.words.filter((w) => w.beat === b).map((w) => w.w).join(' ');
      throw new Error(`word not found: "${s}"${n > 1 ? ' #' + n : ''} in beat ${b} ${ctx} (beat says: ${say})`);
    }
    return end ? hits[n - 1].end : hits[n - 1].start;
  };
}

// ------------------------------------------------------------------ compile the plan
export function compile(plan, tl) {
  const R = makeResolver(tl);
  const lead = (o) => ((o.lead ?? 2) / FPS);
  const cast = {};
  for (const [k, v] of Object.entries(plan.cast || {})) cast[k] = makeLook(v);
  if (!plan.beats || plan.beats.length !== tl.beats.length) throw new Error(`plan has ${plan.beats ? plan.beats.length : 0} beats, the timeline has ${tl.beats.length}`);
  const shots = [];
  plan.beats.forEach((pb, bi) => {
    if (!pb.shots || !pb.shots.length) throw new Error(`beat ${bi} has no shots`);
    pb.shots.forEach((sh, si) => {
      const ctx = `(beat ${bi}, shot ${si})`;
      const at = sh.at || 'beat';
      let t0 = R(at, bi, ctx) - (at === 'beat' ? 0 : lead(sh));
      if (bi === 0 && si === 0) t0 = 0;
      if (!PLACES[sh.place]) throw new Error(`unknown place: "${sh.place}" ${ctx}; known: ${Object.keys(PLACES).join(', ')}`);
      const tin = sh.in || { type: 'cut' };
      if (!TRANSITIONS.includes(tin.type)) throw new Error(`unknown transition: "${tin.type}" ${ctx}`);
      if (sh.card && !CARDS.includes(sh.card.type)) throw new Error(`unknown card: "${sh.card.type}" ${ctx}`);
      const ins = sh.insert ? Object.assign({ phone: 'main' }, sh.insert) : null;
      if (ins && !SCREENS[ins.screen]) throw new Error(`unknown screen: "${ins.screen}" ${ctx}; known: ${Object.keys(SCREENS).join(', ')}`);
      const events = [];
      for (const ev of sh.events || []) {
        if (!ev.do) throw new Error(`event without "do" ${ctx}`);
        events.push({ name: ev.do, t: R(ev.at, bi, ctx + ' event ' + ev.do) - lead(ev) + (ev.after ? ev.after / FPS : 0) });
      }
      const people = (sh.people || []).map((p, pi) => {
        if (!cast[p.who]) throw new Error(`unknown cast member: "${p.who}" ${ctx}`);
        const poses = [{ t: -1e9, pose: p.pose || 'stand' }];
        for (const ps of p.poses || []) poses.push({ t: R(ps.at, bi, ctx) - lead(ps), pose: ps.pose, eyes: ps.eyes, mouth: ps.mouth });
        for (const ps of poses) if (!POSE_NAMES.includes(ps.pose) && ps.pose !== 'asleep') throw new Error(`unknown pose: "${ps.pose}" ${ctx}`);
        const move = p.move ? [].concat(p.move).map((m) => Object.assign({}, m, { t: R(m.at, bi, ctx) - lead(m) })) : null;
        const react = p.react ? R(p.react, bi, ctx) : null;
        return Object.assign({}, p, { look: cast[p.who], poses, move, reactT: react });
      });
      const moves = (sh.cam && sh.cam.moves || []).map((m) => Object.assign({}, m, { t: R(m.at, bi, ctx) - lead(m) }));
      const label = sh.label ? { text: sh.label.text, size: sh.label.size, y: sh.label.y, t: sh.label.at ? R(sh.label.at, bi, ctx) - lead(sh.label) : null } : null;
      const rewindTo = tin.type === 'rewind' ? R(tin.to, bi, ctx + ' rewind') : null;
      todVal((sh.set || {}).tod, ctx);
      const todKeysT = (sh.todKeys || []).map((k) => Object.assign({}, k, { tod: todVal(k.tod, ctx), t: R(k.at, bi, ctx) - lead(k) }));
      const stamp = sh.stamp ? Object.assign({}, sh.stamp, { t: R(sh.stamp.at, bi, ctx) - lead(sh.stamp) }) : null;
      const card = sh.card ? Object.assign({}, sh.card, { t: sh.card.at ? R(sh.card.at, bi, ctx) - lead(sh.card) : null }) : null;
      const stamps = (sh.stamps || []).map((q) => Object.assign({}, q, { t: R(q.at, bi, ctx) - lead(q) }));
      shots.push(Object.assign({}, sh, { beat: bi, idx: shots.length, t0, in: Object.assign({ dur: 0.5 }, tin, { to: rewindTo }), insert: ins, events, people, moves, label, card, todKeysT, stamp, stamps }));
    });
  });
  for (let i = 0; i < shots.length; i++) {
    shots[i].t1 = i + 1 < shots.length ? shots[i + 1].t0 : tl.duration;
    if (shots[i].t1 <= shots[i].t0) throw new Error(`shot ${i} (beat ${shots[i].beat}) has no time: its cue is not after the previous shot's cue`);
    if (shots[i].label && shots[i].label.t == null) shots[i].label.t = shots[i].t0;
    if (shots[i].card && shots[i].card.t == null) shots[i].card.t = shots[i].t0;
  }
  // insert runs: consecutive shots that keep the same phone; events are shared across a run
  let run = null;
  for (const s of shots) {
    if (s.insert && run && run.phone === s.insert.phone && run.last === s.idx - 1 && !s.insert.fresh) { run.last = s.idx; run.t1 = s.t1; run.shots.push(s); }
    else if (s.insert) { run = { phone: s.insert.phone, first: s.idx, last: s.idx, t0: s.t0, t1: s.t1, shots: [s] }; }
    else run = null;
    s.run = s.insert ? run : null;
  }
  for (const s of shots) if (s.run && !s.run.events) s.run.events = s.run.shots.flatMap((x) => x.events);
  // clock track
  const clock = (plan.clock || []).map((k, i) => {
    const t = k.from0 ? 0 : R(k.at, k.beat ?? 0, `(clock ${i})`) - lead(k);
    return Object.assign({}, k, { t, roll: k.rollFrom ? R(k.rollFrom, k.beat ?? 0, `(clock ${i})`) : null });
  });
  // Example tag: from frame 0 to the lesson beat (or plan.example.until)
  // the lesson beat says "lesson:" with its colon; a story may use the plain word earlier (a driving lesson)
  const isLesson = (w) => /^(lesson|leçon):$/i.test(String(w.w).trim());
  let lessonBeat = tl.beats.findIndex((b, i) => tl.words.some((w) => w.beat === i && isLesson(w)));
  const lessonAny = lessonBeat < 0;
  if (lessonAny) lessonBeat = tl.beats.findIndex((b, i) => tl.words.some((w) => w.beat === i && ['lesson', 'leon'].includes(norm(w.w))));
  const exUntil = plan.example && plan.example.until ? R(plan.example.until, plan.example.beat ?? 0, '(example)') : tl.beats[lessonBeat >= 0 ? lessonBeat : tl.beats.length - 2].start;
  // lesson words: everything after "lesson:" in the lesson beat
  let lessonWords = [];
  if (lessonBeat >= 0) {
    const bw = tl.words.filter((w) => w.beat === lessonBeat);
    const li = bw.findIndex((w) => (lessonAny ? ['lesson', 'leon'].includes(norm(w.w)) : isLesson(w)));
    lessonWords = bw.slice(li + 1).map((w) => ({ w: w.w, t: w.start }));
    for (const br of (plan.lesson && plan.lesson.breakBefore) || []) { const k = lessonWords.findIndex((w) => norm(w.w).replace(/[.']/g, '') === br.toLowerCase()); if (k < 0) throw new Error(`lesson break word not found: ${br}`); lessonWords[k].br = true; }
  }
  const url = (() => { const lb = tl.beats.length - 1; try { return R('busier.ca', lb, '(lockup)'); } catch (e) { return R('busierca', lb, '(lockup)'); } })();
  return { shots, cast, clock, exUntil, lessonBeat, lessonWords, url, duration: tl.duration };
}

// ------------------------------------------------------------------ runtime
let W = 1080, H = 1920, S0 = 1, CP = null, PLAN = null, RJ = null, TL = null, canvas = null, ctx0 = null, buf = null, bctx = null;

function sinceFn(events, t) {
  return (name) => {
    let best = null;
    for (const e of events) if (e.name === name && e.t <= t && (best === null || e.t > best)) best = e.t;
    return best === null ? -1 : t - best;
  };
}
function camAt(sh, t, extra) {
  const cam = sh.cam || {};
  const from = cam.from || [0, 0, 1], to = cam.to || from;
  const ease = E[cam.ease || 'inOut'] || E.inOut;
  const d = Math.max(0.01, sh.t1 - sh.t0 + (sh.in.type === 'cut' ? 0 : 0));
  const k = ease(clamp((t - sh.t0) / d));
  let x = lerp(from[0], to[0], k), y = lerp(from[1], to[1], k), z = lerp(from[2], to[2], k);
  // keyed moves: each eases from the current pose to its target
  for (const m of sh.moves) {
    const p = (E[m.ease || 'inOut'] || E.inOut)(clamp((t - m.t) / (m.dur || 0.8)));
    if (p <= 0) continue;
    x = lerp(x, m.to[0], p); y = lerp(y, m.to[1], p); z = lerp(z, m.to[2] ?? z, p);
  }
  // handheld drift and shake
  const sk = cam.shake ?? (PLAN.handheld || 3);
  x += noise1(t * 0.6, 1) * sk * 2 + noise1(t * 2.3, 5) * sk * 0.4;
  y += noise1(t * 0.5, 2) * sk * 2 + noise1(t * 2.1, 7) * sk * 0.4;
  for (const e of sh.events) if (e.name === 'kick' && t >= e.t && t < e.t + 0.6) { const q = t - e.t; x += Math.sin(q * 70) * 10 * Math.exp(-q * 9); y += Math.cos(q * 55) * 8 * Math.exp(-q * 9); }
  return { x: x + (extra ? extra.x : 0), y: y + (extra ? extra.y : 0), zoom: z * (extra ? extra.zoom || 1 : 1) };
}
const todVal = (v, ctx) => { const x = typeof v === 'string' ? TOD[v] : v ?? 0; if (x === undefined) throw new Error(`unknown time of day: "${v}" ${ctx || ''}`); return x; };
function todAt(sh, t) {
  let tod = todVal((sh.set || {}).tod);
  for (const k of sh.todKeysT || []) tod = lerp(tod, k.tod, E.inOut(clamp((t - k.t) / (k.dur || 1.2))));
  return tod;
}

// draw the world of one shot (places plus cast), with an optional extra camera offset (transitions)
function drawWorld(sh, t, extra) {
  const since = sinceFn(sh.events, t);
  const S = { t, since };
  const cam = camAt(sh, t, extra);
  const layers = [];
  const P = { t, set: sh.set || {}, S, tod: todAt(sh, t), layer: (z, fn) => layers.push({ z, fn, o: layers.length }) };
  PLACES[sh.place](P);
  for (const p of sh.people) {
    let cur = p.poses[0];
    for (const ps of p.poses) if (ps.t <= t) cur = ps;
    let x = p.x ?? 400, y = p.y ?? 1330;
    // one move or a list of moves in order; a walk to the left turns the figure
    let walking = false, flip = p.flip || 1;
    for (const m of p.move || []) {
      const k = (E[m.ease || 'inOut'] || E.inOut)(clamp((t - m.t) / (m.dur || 1)));
      if (t > m.t && t < m.t + (m.dur || 1)) { walking = true; if (m.to[0] < x) flip = -1; else flip = 1; }
      x = lerp(x, m.to[0], k); y = lerp(y, m.to[1] ?? y, k);
    }
    layers.push({
      z: p.z ?? 1, o: layers.length, fn: () => {
        if (cur.pose === 'asleep') sleeper(p.look, { x, y, scale: p.scale || 1, t });
        else figure(p.look, { x, y, scale: p.scale || 1, flip, pose: walking ? 'walk' : cur.pose, t, phase: p.phase || 0, eyes: cur.eyes || p.eyes, mouth: cur.mouth || p.mouth, react: p.reactT != null ? t - p.reactT : -1, glow: p.glow });
      },
    });
  }
  layers.sort((a, b) => a.z - b.z || a.o - b.o);
  for (const L of layers) {
    const k = 1 + (cam.zoom - 1) * L.z;
    c.setTransform(S0 * k, 0, 0, S0 * k, S0 * (540 - k * (540 + cam.x * L.z)), S0 * (960 - k * (960 + cam.y * L.z)));
    c.save(); L.fn(); c.restore();
  }
  c.setTransform(S0, 0, 0, S0, 0, 0);
  return cam;
}

// the phone of a shot's insert, with entrance and exit and screen slides inside a run
function insertGeom(ins) { return { x: ins.x ?? 565, y: ins.y ?? 800, scale: ins.scale ?? 0.94, tilt: ins.tilt ?? -0.02 }; }
function drawScreen(sh, t) {
  const ins = sh.insert;
  const since = sinceFn(sh.run.events, t);
  SCREENS[ins.screen]({ t, since }, ins);
}
function drawInsert(sh, t, cam) {
  const run = sh.run, ins = sh.insert;
  const g = insertGeom(ins);
  const enter = ins.enter === 'cut' || run.first !== sh.idx && run.shots[0].insert.enter === 'cut' ? 1 : spring(t - run.t0 + 0.04, 1.6, 0.62);
  const exitK = 0;
  const yOff = (1 - enter) * 1300;
  const drift = { x: -(cam ? cam.x : 0) * 0.08 + Math.sin(t * 0.7) * 4, y: Math.sin(t * 0.9) * 6 };
  // screen slide when the screen changes inside the run
  const prev = run.first < sh.idx ? CP.shots[sh.idx - 1] : null;
  const slideD = 0.4, sp = prev ? E.inOut(clamp((t - sh.t0) / slideD)) : 1;
  const look = ins.hand && CP.cast[ins.hand];
  phoneBody(() => {
    if (sp < 1 && prev && ins.slide !== 'none' && (prev.insert.screen !== ins.screen || ins.slide === 'force')) {
      c.save(); c.translate(-SW * sp, 0); drawScreen(prev, t); c.restore();
      c.save(); c.translate(SW * (1 - sp), 0); drawScreen(sh, t); c.restore();
    } else drawScreen(sh, t);
  }, { x: g.x + drift.x, y: g.y + drift.y + yOff, scale: g.scale, tilt: g.tilt * (1 + (1 - enter) * 4), skin: look ? look.skin : '#e8b48f', hand: ins.hand !== false && !!look, sleeve: look ? look.top : null, nails: ins.nails, chip: ins.chip });
}
function drawExitingInsert(t) {
  // a run that ended within the last 0.45 s slides down over the new shot
  for (const sh of CP.shots) {
    if (!sh.run || sh.run.last !== sh.idx) continue;
    const d = t - sh.run.t1;
    if (d < 0 || d > 0.45) continue;
    const nx = CP.shots[sh.idx + 1];
    if (nx && nx.run && nx.insert.phone === sh.insert.phone && !nx.insert.fresh) continue;
    const ins = sh.insert, g = insertGeom(ins), look = ins.hand && CP.cast[ins.hand];
    const k = E.in(clamp(d / 0.45));
    phoneBody(() => drawScreen(sh, sh.run.t1), { x: g.x, y: g.y + k * 1300, scale: g.scale, tilt: g.tilt - k * 0.1, skin: look ? look.skin : '#e8b48f', hand: !!look, sleeve: look ? look.top : null, nails: sh.insert.nails, chip: sh.insert.chip });
  }
}
// everything that belongs to a shot: world, insert, label, card (lockup and lesson)
function drawShot(sh, t, extra) {
  const cam = drawWorld(sh, t, extra);
  if (sh.dim) { c.fillStyle = rgba('#070b1c', sh.dim); c.fillRect(0, 0, 1080, 1920); }
  if (sh.insert) {
    if (sh.insert.scrim !== false) {
      const g = c.createLinearGradient(0, 0, 0, 1920);
      g.addColorStop(0, rgba('#070b1c', 0.0)); g.addColorStop(0.5, rgba('#070b1c', sh.insert.scrim ?? 0.28)); g.addColorStop(1, rgba('#070b1c', 0.1));
      const k = clamp((t - sh.run.t0) / 0.4);
      c.save(); c.globalAlpha = k; c.fillStyle = g; c.fillRect(0, 0, 1080, 1920); c.restore();
    }
    drawInsert(sh, t, cam);
  }
  if (sh.label) {
    const nx = CP.shots[sh.idx + 1];
    const keep = nx && nx.label && nx.label.text === sh.label.text;
    featureLabel(sh.label.text, t - sh.label.t, { out: keep ? -1 : t - sh.t1, y: sh.label.y || 330, size: sh.label.size || 54 });
  }
  if (sh.stamp) stamp(sh.stamp, t - sh.stamp.t, t);
  for (const q of sh.stamps || []) stamp(q, t - q.t, t);
  if (sh.card && sh.card.type === 'lesson') lessonCard({ t0: sh.card.t, words: CP.lessonWords, accent: PLAN.accent, key: sh.card.key, size: sh.card.size }, t);
  if (sh.card && sh.card.type === 'lockup') lockup(t - (CP.url - 2 / FPS), t, sh.card);
}

function shotAt(t) {
  let k = 0;
  for (let i = 0; i < CP.shots.length; i++) if (CP.shots[i].t0 <= t) k = i;
  return CP.shots[k];
}

// one frame's content at time t (handles the transition into the current shot)
function content(t) {
  const sh = shotAt(t);
  const prev = sh.idx > 0 ? CP.shots[sh.idx - 1] : null;
  const tr = sh.in, d = tr.dur;
  const p = (t - sh.t0) / d;
  if (!prev || tr.type === 'cut' || p >= 1 || p < 0) { drawShot(sh, t); drawExitingInsert(t); return; }
  if (tr.type === 'rewind') {
    // the film runs backward from this shot's cue to the rewind target, then cuts to this shot
    const k = E.inOut(clamp(p));
    const tb = lerp(sh.t0 - 1 / FPS, tr.to, k);
    content(tb);
    rewindFx(Math.sin(Math.PI * clamp(p)) * 0.6 + 0.4, t, W, H, S0);
    return;
  }
  if (tr.type === 'pan' || tr.type === 'whip' || tr.type === 'tilt') {
    const e = (tr.type === 'whip' ? E.inOutQuint : E.inOut)(clamp(p));
    const dir = tr.dir || 1, vert = tr.type === 'tilt';
    const span = tr.span || (vert ? 1920 : 1080);
    const offPrev = e * span * dir, offNext = -(1 - e) * span * dir;
    const seam = vert ? (dir > 0 ? 1920 * (1 - e) : 1920 * e) : (dir > 0 ? 1080 * (1 - e) : 1080 * e);
    c.save(); c.beginPath();
    if (vert) { if (dir > 0) c.rect(0, 0, 1080, seam); else c.rect(0, seam, 1080, 1920 - seam); }
    else { if (dir > 0) c.rect(0, 0, seam, 1920); else c.rect(seam, 0, 1080 - seam, 1920); }
    c.clip(); drawShot(prev, t, vert ? { x: 0, y: offPrev } : { x: offPrev, y: 0 }); c.restore();
    c.save(); c.beginPath();
    if (vert) { if (dir > 0) c.rect(0, seam, 1080, 1920 - seam); else c.rect(0, 0, 1080, seam); }
    else { if (dir > 0) c.rect(seam, 0, 1080 - seam, 1920); else c.rect(0, 0, seam, 1920); }
    c.clip(); drawShot(sh, t, vert ? { x: 0, y: offNext } : { x: offNext, y: 0 }); c.restore();
    wiper(tr, seam, vert, e, t);
    if (tr.type === 'whip') streaks(e, vert, t);
    return;
  }
  // dissolve and push use the buffer
  const k = E.inOut(clamp(p));
  if (tr.type === 'push') {
    const f = tr.focus || [540, 900];
    const z = 1 + E.in(clamp(p)) * 1.6;
    drawShot(prev, t, { x: (f[0] - 540) * (z - 1) / z, y: (f[1] - 960) * (z - 1) / z, zoom: z });
  } else drawShot(prev, t);
  setCtx(bctx); bctx.setTransform(S0, 0, 0, S0, 0, 0); bctx.clearRect(0, 0, 1080, 1920);
  drawShot(sh, t, tr.type === 'push' ? { x: 0, y: 0, zoom: lerp(1.12, 1, E.out(clamp(p))) } : null);
  setCtx(ctx0);
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = tr.type === 'push' ? E.out(clamp(p * 1.4)) : k; c.drawImage(buf, 0, 0); c.restore();
  c.setTransform(S0, 0, 0, S0, 0, 0);
}
// a foreground occluder that hides the seam of a pan (a wall edge, a post, a dark plant)
function wiper(tr, seam, vert, e, t) {
  const kind = tr.wiper || 'wall';
  if (kind === 'none') return;
  c.save();
  if (vert) {
    const g = c.createLinearGradient(0, seam - 160, 0, seam + 160);
    const col = tr.wiperColor || '#0b1022';
    g.addColorStop(0, rgba(col, 0)); g.addColorStop(0.3, rgba(col, 1)); g.addColorStop(0.7, rgba(col, 1)); g.addColorStop(1, rgba(col, 0));
    c.fillStyle = g; c.fillRect(0, seam - 160, 1080, 320);
  } else {
    const col = tr.wiperColor || '#0b1022';
    const w = tr.wiperW || 220;
    if (kind === 'post') {
      c.fillStyle = col; c.fillRect(seam - 34, 0, 68, 1920);
      c.fillStyle = rgba('#ffffff', 0.06); c.fillRect(seam - 34, 0, 14, 1920);
    } else if (kind === 'leaf') {
      c.fillStyle = col;
      for (let i = 0; i < 12; i++) { const y = i * 170 + Math.sin(i * 3.1) * 40; c.beginPath(); c.ellipse(seam + Math.sin(i * 1.7) * 60, y, 150, 70, Math.sin(i) * 0.6, 0, Math.PI * 2); c.fill(); }
    } else {
      const g = c.createLinearGradient(seam - w, 0, seam + w, 0);
      g.addColorStop(0, rgba(col, 0)); g.addColorStop(0.32, rgba(col, 1)); g.addColorStop(0.68, rgba(col, 1)); g.addColorStop(1, rgba(col, 0));
      c.fillStyle = g; c.fillRect(seam - w, 0, w * 2, 1920);
      if (tr.wiperEdge) { c.fillStyle = tr.wiperEdge; c.fillRect(seam - w * 0.36, 0, 6, 1920); }
    }
  }
  c.restore();
}
function streaks(e, vert, t) {
  const k = Math.sin(Math.PI * e);
  if (k <= 0.05) return;
  c.save(); c.globalAlpha = 0.25 * k; c.fillStyle = '#ffffff';
  for (let i = 0; i < 26; i++) {
    const a = (i * 73) % 1920, len = 200 + (i * 37) % 400;
    if (vert) c.fillRect((i * 131) % 1080, a - len / 2, 3, len); else c.fillRect(((i * 211 + t * 3000) % 1400) - 200, a, len, 3);
  }
  c.restore();
}

function overlays(t) {
  // Example tag
  const exA = t < CP.exUntil ? 1 : 1 - clamp((t - CP.exUntil) / 0.3);
  // clock
  let ck = null;
  for (const k of CP.clock) if (k.t <= t) ck = k;
  if (ck && !ck.hide) {
    const nxt = CP.clock[CP.clock.indexOf(ck) + 1];
    const out = nxt && nxt.hide ? 1 - clamp((t - nxt.t + 0.25) / 0.25) : 1;
    let roll = 0;
    if (ck.roll != null) roll = 1 - clamp((t - ck.roll) / 0.6);
    const sh = shotAt(t);
    const dark = ck.dark ?? (sh.set && (sh.set.tod === undefined || sh.set.tod === 'night' || sh.set.tod === 0));
    clockStamp({ text: ck.text, a: (ck.from0 ? 1 : clamp((t - ck.t) / 0.2)) * out, pop: ck.from0 ? 1 : clamp((t - ck.t) / 0.35), roll: t < ck.t + 0.0 ? 0 : roll, dark, icon: ck.icon }, t);
  }
  exampleTag(exA, t);
}

function grade(i, t) {
  const m = MOOD[RJ.mood] || MOOD.warm;
  c.save(); c.setTransform(S0, 0, 0, S0, 0, 0);
  c.globalCompositeOperation = 'soft-light'; c.fillStyle = rgba(m.tint, m.a * 4); c.fillRect(0, 0, 1080, 1920);
  c.globalCompositeOperation = 'source-over';
  const g = c.createRadialGradient(500, 820, 520, 500, 860, 1300);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, rgba('#03050f', m.vig));
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  c.restore();
  grain(i, W, H, 1);
}

function render(i, t) {
  setCtx(ctx0);
  c.setTransform(S0, 0, 0, S0, 0, 0);
  c.fillStyle = '#0b1022'; c.fillRect(0, 0, 1080, 1920);
  content(t);
  c.setTransform(S0, 0, 0, S0, 0, 0);
  overlays(t);
  grade(i, t);
}

// ------------------------------------------------------------------ boot
async function loadFonts() {
  const faces = [new FontFace('Inst', 'url(/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2)', { weight: '400 700' })];
  for (const w of [400, 500, 600, 700]) faces.push(new FontFace('InterUI', `url(/harness/node_modules/@fontsource/inter/files/inter-latin-${w}-normal.woff2)`, { weight: String(w) }));
  for (const f of faces) { await f.load(); document.fonts.add(f); }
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
    TL = tl; PLAN = plan; RJ = rj || { mood: 'warm' };
    setLang(script.lang);
    setNarration(tl.words.map((w) => w.w));
    makeGrain();
    CP = compile(plan, tl);
    dryRun();
    window.KF = { width: W, height: H, fps: FPS, duration: tl.duration, canvas, render: (i, t) => render(i, t), marks: marks(), plan: CP };
    render(0, 0);
    window.KF_READY = true;
  } catch (e) {
    console.error('afterhours boot failed:', e && e.stack ? e.stack : e);
    document.body.setAttribute('data-error', String(e && e.message));
    throw e;
  }
}

// render every shot at its start, middle and end, and every event, on a tiny canvas: any unknown component or
// any on-screen word the narration does not say throws here, at load, with its name
function dryRun() {
  const keep = { W, H, S0 };
  const small = document.createElement('canvas'); small.width = 54; small.height = 96;
  const sctx = small.getContext('2d');
  const saved = ctx0; ctx0 = sctx; W = 54; H = 96; S0 = 54 / 1080;
  const sb = buf, sbc = bctx; buf = document.createElement('canvas'); buf.width = 54; buf.height = 96; bctx = buf.getContext('2d');
  try {
    const times = new Set();
    for (const s of CP.shots) {
      times.add(s.t0 + 0.01); times.add((s.t0 + s.t1) / 2); times.add(s.t1 - 0.02);
      for (const e of s.events) { times.add(e.t + 0.05); times.add(e.t + 0.6); }
    }
    times.add(CP.duration - 0.02);
    for (const t of times) if (t >= 0 && t < CP.duration) render(Math.round(t * FPS), t);
  } finally { ctx0 = saved; W = keep.W; H = keep.H; S0 = keep.S0; buf = sb; bctx = sbc; }
}

function marks() {
  const m = [{ name: 'frame0', t: 0 }];
  TL.beats.forEach((b, i) => { m.push({ name: `b${i}-start`, t: b.start + 0.1 }); m.push({ name: `b${i}-mid`, t: (b.start + b.end) / 2 }); });
  for (const s of CP.shots) if (s.label) m.push({ name: `feature-${s.idx}`, t: Math.min(s.t1 - 0.05, s.label.t + 0.6) });
  m.push({ name: 'lockup', t: CP.url + 1.2 });
  m.push({ name: 'last', t: CP.duration - 1 / FPS });
  return m.sort((a, b) => a.t - b.t);
}
