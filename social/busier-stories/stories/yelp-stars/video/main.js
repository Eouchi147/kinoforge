// "One more star" (Michael Luca, restaurant ratings and revenue in Seattle): motion graphics in canvas 2D.
// Visual grammar: a folded paper star is the main shape. It becomes a magnifying lens, the stars of a ratings
// ledger, the extra star that lifts an independent restaurant, the stars that spread over a street, and a plate on
// a restaurant's website. Beats open with a shop awning that rolls down over the frame (scalloped edge).
// Every cue is a word lookup in ../timeline.json, never a typed-in second.
import {
  c, C, setCtx, setSC, clamp, lerp, P, E, spring, dsin, smooth, rng, mix, rgba, rr, shadow, font, txt, tw,
  charRun, maskWord, ring, disc, bubblePath, rays, makeBurst, drawBurst, starPath, facetStar, starSlot,
} from './kit.js';

const q = new URLSearchParams(location.search);
const WIDTH = +(q.get('w') || 1080), HEIGHT = +(q.get('h') || 1920);
const canvas = document.createElement('canvas');
canvas.width = WIDTH; canvas.height = HEIGHT;
document.body.appendChild(canvas);
setCtx(canvas.getContext('2d'));
const S0 = WIDTH / 1080;
let K = null;

// ------------------------------------------------------------------ timeline keys (looked up by word, never by second)
function buildKeys(tl) {
  const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
  const W = (t0, beat, n = 0) => {
    const m = tl.words.filter((w) => w.beat === beat && norm(w.w) === norm(t0));
    if (!m[n]) { const msg = `TIMELINE: word not found: "${t0}" (#${n}) in beat ${beat}`; console.error(msg); throw new Error(msg); }
    return m[n];
  };
  const s = (a, b, n) => W(a, b, n).start;
  if (tl.beats.length !== 8) throw new Error('TIMELINE: expected 8 beats');
  const k = { b: tl.beats.map((b) => b.start), dur: tl.duration };
  Object.assign(k, {
    one0: s('one', 0), more0: s('more', 0, 0), star0: s('star', 0), yelp0: s('yelp', 0), meant: s('meant', 0),
    five0: s('five', 0), nine0: s('nine', 0), percent0: s('percent', 0), revenue0: s('revenue', 0),
    independent0: s('independent', 0), restaurant0: s('restaurant', 0),
    harvard: s('harvard', 1), business1: s('business', 1), school: s('school', 1), professor: s('professor', 1),
    michael: s('michael', 1), luca: s('luca', 1), studied: s('studied', 1), restaurants1: s('restaurants', 1), seattle: s('seattle', 1),
    matched: s('matched', 2), yelp2: s('yelp', 2), ratings2: s('ratings', 2), with2: s('with', 2), washington: s('washington', 2),
    state: s('state', 2), revenue2: s('revenue', 2), data: s('data', 2), from2: s('from', 2), y2003: s('2003', 2), to2: s('to', 2), y2009: s('2009', 2),
    extra: s('extra', 3), star3: s('star', 3), went: s('went', 3), pct3: s('5 to 9 percent', 3), more3: s('more', 3), revenue3: s('revenue', 3),
    only: s('only', 4), independent4: s('independent', 4), restaurants4: s('restaurants', 4), for4: s('for', 4, 1), chains4: s('chains', 4),
    ratings4: s('ratings', 4), barely: s('barely', 4), mattered: s('mattered', 4),
    yelp5: s('yelp', 5), spread: s('spread', 5), demand: s('demand', 5), shifting: s('shifting', 5), away: s('away', 5),
    chains5: s('chains', 5), toward: s('toward', 5), independents: s('independents', 5),
    the6: s('the', 6), lesson: s('lesson', 6), find6: s('find', 6), online: s('online', 6), decides: s('decides', 6),
    who: s('who', 6), walks: s('walks', 6), in6: s('in', 6),
    when: s('when', 7), look: s('look', 7), up: s('up', 7), tonight: s('tonight', 7), what7: s('what', 7, 0), find7: s('find', 7),
    busier: s('busier', 7), one7: s('one', 7), system: s('system', 7), builds: s('builds', 7), see: s('see', 7),
    website: s('website', 7), google: s('google', 7), profile: s('profile', 7), review: s('review', 7), requests: s('requests', 7),
    so: s('so', 7), best: s('best', 7), speak: s('speak', 7), you7: s('you', 7, 1), url: s('busierca', 7),
  });
  for (const [name, v] of Object.entries(k)) if (typeof v === 'number' && !Number.isFinite(v)) throw new Error(`TIMELINE: bad key ${name}`);
  const b6 = tl.words.filter((w) => w.beat === 6);
  const fi = b6.findIndex((w) => norm(w.w) === 'for');
  if (fi < 0 || b6.length - fi !== 13) throw new Error('TIMELINE: lesson words changed');
  k.lessonWords = b6.slice(fi);
  return k;
}

// ------------------------------------------------------------------ helpers
const sp = (t, ts, f = 2.6, z = 0.5) => spring(t - ts, f, z);
function fitPx(s, maxW, px, w = 700, fam = 'Inst') { while (px > 10 && tw(s, px, w, fam) > maxW) px -= 2; return px; }
function pill(s, x, y, px, p, o = {}) {
  if (p <= 0.01) return;
  const w = tw(s, px, 700) + px * 1.2, h = px * 1.75;
  c.save(); c.translate(x, y); c.scale(p, p); c.globalAlpha *= clamp(p * 1.6);
  if (o.shadow !== false) shadow(true, 0.35, 'rgba(0,0,0,0.4)');
  rr(-w / 2, -h / 2, w, h, h / 2); c.fillStyle = o.bg || C.blue; c.fill(); shadow(false);
  txt(s, 0, px * 0.36, px, { col: o.col || '#ffffff', w: 700 });
  c.restore();
}
const MOTES = (() => { const r = rng(5); return Array.from({ length: 40 }, () => ({ x: r() * 1080, y: r() * 1300, v: 8 + r() * 18, p: r() * 6, s: 1.4 + r() * 2.6 })); })();
const TWINK = (() => { const r = rng(31); return Array.from({ length: 46 }, () => ({ x: 40 + r() * 1000, y: 60 + r() * 1150, p: r() * 6, s: 3 + r() * 5, f: 1 + r() * 2 })); })();

// ------------------------------------------------------------------ backgrounds (every field stands on a dark ground band)
const GROUND = 1262;
function motes(t, col, a) {
  c.save(); c.fillStyle = col;
  for (const m of MOTES) {
    const y = ((m.y - t * m.v) % 1300 + 1300) % 1300, x = m.x + Math.sin(t * 0.5 + m.p) * 18;
    c.globalAlpha = a * (0.4 + 0.6 * Math.sin(t * 1.3 + m.p) ** 2); c.beginPath(); c.arc(x, y, m.s, 0, Math.PI * 2); c.fill();
  }
  c.restore();
}
function street(t, o = {}) {
  // pavement under every scene: kerb, paving joints drifting slowly, warm lamp pools
  const top = GROUND;
  let g = c.createLinearGradient(0, top, 0, 1920);
  g.addColorStop(0, o.g0 || C.esp3); g.addColorStop(1, o.g1 || C.ink);
  c.fillStyle = g; c.fillRect(0, top, 1080, 1920 - top);
  c.save();
  c.fillStyle = rgba(C.bone, 0.13); c.fillRect(0, top, 1080, 5);
  c.strokeStyle = rgba(C.bone, 0.075); c.lineWidth = 2; c.beginPath();
  const off = (t * 6) % 180;
  for (let r = 0; r < 6; r++) {
    const y = top + 40 + r * (60 + r * 14);
    c.moveTo(0, y); c.lineTo(1080, y);
    const step = 180 + r * 40;
    for (let x = ((r % 2) * step) / 2 - off; x < 1100; x += step) { c.moveTo(x, y); c.lineTo(x - 30 - r * 12, y + 60 + r * 14); }
  }
  c.stroke();
  for (const [lx, ph] of [[230, 0], [860, 2]]) {
    const fl = 0.85 + 0.15 * Math.sin(t * 3.1 + ph) * Math.sin(t * 1.7 + ph);
    g = c.createRadialGradient(lx, top + 120, 0, lx, top + 120, 420);
    g.addColorStop(0, rgba(o.lamp || C.goldL, 0.16 * fl)); g.addColorStop(1, rgba(o.lamp || C.goldL, 0));
    c.fillStyle = g; c.fillRect(lx - 430, top, 860, 700);
  }
  c.restore();
}
function vignette(a) {
  const g = c.createRadialGradient(480, 820, 420, 480, 820, 1400);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(6,3,1,${a})`);
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
}
function bgEsp(t) {
  c.fillStyle = C.esp; c.fillRect(0, 0, 1080, 1920);
  // two pendant lamps sway above the frame: warm pools of light
  for (const [x0, ph, a] of [[300, 0, 0.3], [840, 1.7, 0.2]]) {
    const x = x0 + Math.sin(t * 0.7 + ph) * 26, y = 230 + Math.cos(t * 0.7 + ph) * 6;
    const g = c.createRadialGradient(x, y, 0, x, y, 900);
    g.addColorStop(0, rgba('#ffb45a', a)); g.addColorStop(0.45, rgba('#c86a2a', a * 0.3)); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.fillRect(0, 0, 1080, 1400);
  }
  // faint ledger rulings and a margin rule
  c.save(); c.strokeStyle = C.bone; c.globalAlpha = 0.035; c.lineWidth = 2; c.beginPath();
  const oy = (t * 4) % 64;
  for (let y = oy; y < GROUND; y += 64) { c.moveTo(0, y); c.lineTo(1080, y); }
  c.stroke();
  c.globalAlpha = 0.07; c.strokeStyle = C.gold; c.beginPath(); c.moveTo(92, 0); c.lineTo(92, GROUND); c.moveTo(100, 0); c.lineTo(100, GROUND); c.stroke();
  c.restore();
  motes(t, C.goldL, 0.22);
  street(t);
  vignette(0.5);
}
let PAPER = null;
function makePaper() {
  const cv = document.createElement('canvas'); cv.width = cv.height = 512;
  const x = cv.getContext('2d'); const r = rng(404);
  for (let k = 0; k < 2600; k++) {
    x.strokeStyle = `rgba(110,80,40,${0.02 + r() * 0.05})`; x.lineWidth = 0.6 + r() * 1.2;
    const px = r() * 512, py = r() * 512, an = r() * Math.PI, L = 4 + r() * 16;
    x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(an) * L, py + Math.sin(an) * L); x.stroke();
  }
  PAPER = cv;
}
function bgPaper(t) {
  // a dark desk, and a ledger sheet that bleeds off the sides and ends above the caption band
  c.fillStyle = C.ink; c.fillRect(0, 0, 1080, 1920);
  street(t, { g0: '#2a1c12', g1: '#0e0805', lamp: '#ffcf8a' });
  c.save();
  c.translate(540, 640); c.rotate(-0.006 + Math.sin(t * 0.3) * 0.002); c.translate(-540, -640);
  shadow(true, 1.2, 'rgba(0,0,0,0.6)');
  c.fillStyle = C.paper; c.fillRect(-60, -60, 1200, GROUND + 32 + 60); shadow(false);
  c.save(); c.beginPath(); c.rect(-60, -60, 1200, GROUND + 92); c.clip();
  c.fillStyle = c.createPattern(PAPER, 'repeat'); c.fillRect(-60, -60, 1200, GROUND + 92);
  let g = c.createRadialGradient(330, 420, 60, 330, 420, 1200);
  g.addColorStop(0, 'rgba(255,255,255,0.55)'); g.addColorStop(1, 'rgba(150,110,60,0.18)');
  c.fillStyle = g; c.fillRect(-60, -60, 1200, GROUND + 92);
  c.strokeStyle = rgba('#5b8fa8', 0.16); c.lineWidth = 2; c.beginPath();
  for (let y = 300; y < GROUND + 20; y += 48) { c.moveTo(-60, y); c.lineTo(1140, y); }
  c.stroke();
  c.strokeStyle = rgba(C.goldD, 0.4); c.beginPath(); c.moveTo(96, -60); c.lineTo(96, GROUND + 40); c.moveTo(104, -60); c.lineTo(104, GROUND + 40); c.stroke();
  // a big watermark star turning very slowly in the corner
  c.globalAlpha = 0.06; starPath(930, 250, 190, { rot: t * 0.05 }); c.fillStyle = C.goldD; c.fill();
  c.restore();
  // bottom edge shade
  g = c.createLinearGradient(0, GROUND - 40, 0, GROUND + 32);
  g.addColorStop(0, 'rgba(120,80,30,0)'); g.addColorStop(1, 'rgba(120,80,30,0.25)');
  c.fillStyle = g; c.fillRect(-60, GROUND - 40, 1200, 72);
  c.restore();
}
function bgGold(t) {
  c.fillStyle = C.gold; c.fillRect(0, 0, 1080, 1920);
  const g = c.createRadialGradient(330, 380, 0, 330, 380, 1200);
  g.addColorStop(0, 'rgba(255,240,200,0.55)'); g.addColorStop(1, 'rgba(160,90,10,0.25)');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  // a halftone of tiny stars drifting diagonally
  c.save(); c.fillStyle = C.goldD; c.globalAlpha = 0.16;
  const ox = (t * 10) % 80, oy = (t * 6) % 80;
  for (let y = -80 + oy; y < GROUND; y += 80) for (let x = -80 + ox + ((Math.round((y - oy) / 80) % 2) * 40); x < 1100; x += 80) {
    const s = 5 + 3 * Math.sin(x * 0.01 + y * 0.013 + t * 0.8);
    starPath(x, y, s, { rot: 0.3 }); c.fill();
  }
  c.restore();
  street(t, { g0: C.esp2, g1: C.ink });
  vignette(0.28);
}
function bgNight(t) {
  const g = c.createLinearGradient(0, 0, 0, GROUND);
  g.addColorStop(0, C.night); g.addColorStop(1, '#2a2230');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  c.save(); c.fillStyle = C.bone;
  for (const s of TWINK) {
    if (s.x > 200 && s.x < 780 && s.y > 620 && s.y < 1080) continue; // keep the lockup clean
    const a = 0.25 + 0.55 * Math.max(0, Math.sin(t * s.f + s.p));
    c.globalAlpha = a * 0.7; starPath(s.x, s.y, s.s * (0.7 + 0.3 * a), { rot: s.p }); c.fill();
  }
  c.restore();
  motes(t, C.blue2, 0.12);
  street(t, { g0: '#241d22', g1: '#07080d', lamp: '#ffd08a' });
  vignette(0.5);
}

// ------------------------------------------------------------------ camera and grain (engine from the Mailchimp film)
const IMPACTS = [];
function applyCam(t) {
  let x = Math.sin(t * 0.29) * 5 + Math.sin(t * 0.77 + 1) * 2, y = Math.cos(t * 0.23) * 6, s = 1 + 0.012 * Math.sin(t * 0.33);
  for (const im of IMPACTS) {
    const d = t - im.t;
    if (d > 0 && d < 0.7) { const a = im.amp * Math.exp(-d * 9); x += a * Math.sin(d * 67 + im.t); y += a * Math.cos(d * 53 + im.t * 2); }
  }
  const px = 480, py = 780;
  c.setTransform(S0 * s, 0, 0, S0 * s, S0 * (px * (1 - s) + x), S0 * (py * (1 - s) + y));
  setSC(S0 * s);
}
const GRAIN = [];
function makeGrain() {
  for (let g = 0; g < 4; g++) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const x = cv.getContext('2d'); const id = x.createImageData(256, 256); const r = rng(91 + g);
    for (let p = 0; p < id.data.length; p += 4) { const v = r() < 0.5 ? 0 : 255; id.data[p] = id.data[p + 1] = id.data[p + 2] = v; id.data[p + 3] = Math.floor(r() * 18); }
    x.putImageData(id, 0, 0); GRAIN.push(cv);
  }
}
function grain(i) {
  const r = rng(2000 + (i >> 1));
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.save(); c.translate(-r() * 256, -r() * 256);
  c.fillStyle = c.createPattern(GRAIN[(i >> 1) % 4], 'repeat'); c.fillRect(0, 0, WIDTH + 256, HEIGHT + 256);
  c.restore();
}

// ------------------------------------------------------------------ the cast: independent shops, chain shops, diners
function awning(w, top, hgt, col, t, sway = 0) {
  const sw = Math.sin(t * 1.6 + sway) * 2;
  c.save();
  c.beginPath(); c.moveTo(-w / 2 - 4, top); c.lineTo(w / 2 + 4, top); c.lineTo(w / 2 + 12 + sw, top + hgt); c.lineTo(-w / 2 - 12 + sw, top + hgt); c.closePath();
  c.fillStyle = col; c.fill();
  c.save(); c.clip();
  const n = 7, stw = (w + 30) / n; c.fillStyle = rgba(C.paper, 0.85);
  for (let k = 0; k < n; k += 2) { c.beginPath(); c.moveTo(-w / 2 - 4 + k * stw * (w + 8) / (w + 30), top); c.lineTo(-w / 2 - 4 + (k + 1) * stw * (w + 8) / (w + 30), top); c.lineTo(-w / 2 - 12 + sw + (k + 1) * stw, top + hgt); c.lineTo(-w / 2 - 12 + sw + k * stw, top + hgt); c.closePath(); c.fill(); }
  c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(-w, top, w * 2, hgt * 0.3);
  c.restore();
  // scalloped valance
  const r = (w + 24) / 14;
  for (let k = 0; k < 7; k++) {
    const cx = -w / 2 - 12 + sw + r + k * 2 * r;
    c.beginPath(); c.arc(cx, top + hgt, r, 0, Math.PI); c.fillStyle = k % 2 ? rgba(C.paper, 0.92) : col; c.fill();
  }
  c.restore();
}
// x is the centre of the front, foot the pavement line
function indieShop(x, foot, w, h, o = {}) {
  const s = o.s ?? 1; if (s <= 0.01 || (o.a ?? 1) <= 0.01) return;
  const t = o.t || 0, awn = o.awn || C.sage, body = o.body || C.bone2, light = o.light ?? 0.7;
  c.save(); c.translate(x, foot); c.scale(s, s); c.globalAlpha *= o.a ?? 1;
  c.fillStyle = 'rgba(0,0,0,0.35)'; c.beginPath(); c.ellipse(4, 3, w * 0.62, 9, 0, 0, Math.PI * 2); c.fill();
  if (o.glow > 0) {
    const g = c.createRadialGradient(0, -h * 0.4, 10, 0, -h * 0.4, w * 1.4);
    g.addColorStop(0, rgba(C.goldL, 0.35 * o.glow)); g.addColorStop(1, rgba(C.goldL, 0));
    c.fillStyle = g; c.fillRect(-w * 1.5, -h * 1.6, w * 3, h * 2);
  }
  rr(-w / 2, -h, w, h, 5); c.fillStyle = body; c.fill();
  c.save(); c.clip(); c.fillStyle = 'rgba(40,20,5,0.13)'; c.fillRect(w * 0.26, -h, w, h);
  c.fillStyle = 'rgba(40,20,5,0.06)'; for (let y = -h + 10; y < 0; y += 14) c.fillRect(-w / 2, y, w, 2);
  c.restore();
  rr(-w / 2 - 6, -h - 10, w + 12, 16, 4); c.fillStyle = mix(body, C.esp, 0.45); c.fill();
  // sign board with a small plate and fork mark (no words)
  const sy = -h + 14, sh = Math.max(14, h * 0.13);
  rr(-w * 0.34, sy, w * 0.68, sh, 4); c.fillStyle = C.esp2; c.fill();
  ring(0, sy + sh / 2, sh * 0.3, awn, Math.max(1.5, sh * 0.09));
  c.strokeStyle = awn; c.lineWidth = Math.max(1.5, sh * 0.08); c.lineCap = 'round';
  c.beginPath(); c.moveTo(-sh * 0.62, sy + sh * 0.22); c.lineTo(-sh * 0.62, sy + sh * 0.78); c.moveTo(sh * 0.62, sy + sh * 0.22); c.lineTo(sh * 0.62, sy + sh * 0.78); c.stroke();
  // window with warm light and two tables
  const wx = -w / 2 + w * 0.08, wy = -h * 0.5, ww = w * 0.56, wh = h * 0.42;
  rr(wx, wy, ww, wh, 4);
  const g = c.createLinearGradient(0, wy, 0, wy + wh);
  g.addColorStop(0, mix('#5a3a22', '#ffd58a', light)); g.addColorStop(1, mix('#2a1a10', '#f0a24a', light));
  c.fillStyle = g; c.fill();
  c.save(); c.clip();
  c.fillStyle = rgba(C.esp, 0.55);
  for (const fx of [0.28, 0.72]) { const tx = wx + ww * fx; rr(tx - ww * 0.14, wy + wh * 0.62, ww * 0.28, wh * 0.06, 2); c.fill(); c.fillRect(tx - 1.5, wy + wh * 0.66, 3, wh * 0.34); disc(tx, wy + wh * 0.56, ww * 0.04, rgba(C.paper, 0.7 * light)); }
  c.fillStyle = 'rgba(255,255,255,0.18)'; c.beginPath(); c.moveTo(wx + ww * 0.55, wy); c.lineTo(wx + ww * 0.75, wy); c.lineTo(wx + ww * 0.35, wy + wh); c.lineTo(wx + ww * 0.15, wy + wh); c.closePath(); c.fill();
  c.restore();
  rr(wx, wy, ww, wh, 4); c.strokeStyle = mix(body, C.esp, 0.5); c.lineWidth = 3; c.stroke();
  // door
  const dw = w * 0.22, dx = w / 2 - w * 0.08 - dw;
  rr(dx, -h * 0.54, dw, h * 0.54, [dw / 2, dw / 2, 0, 0]); c.fillStyle = mix(awn, C.esp, 0.45); c.fill();
  rr(dx + dw * 0.2, -h * 0.46, dw * 0.6, h * 0.2, [dw * 0.3, dw * 0.3, 2, 2]); c.fillStyle = mix('#3a2614', '#ffcf7a', light * (o.door ?? 0.6)); c.fill();
  disc(dx + dw * 0.78, -h * 0.24, Math.max(1.5, dw * 0.07), C.goldL);
  awning(w, -h * 0.66, h * 0.13, awn, t, x * 0.01);
  c.restore();
}
function chainShop(x, foot, w, h, o = {}) {
  const s = o.s ?? 1; if (s <= 0.01 || (o.a ?? 1) <= 0.01) return;
  const light = o.light ?? 0.6;
  c.save(); c.translate(x, foot); c.scale(s, s); c.globalAlpha *= o.a ?? 1;
  c.fillStyle = 'rgba(0,0,0,0.35)'; c.beginPath(); c.ellipse(4, 3, w * 0.62, 9, 0, 0, Math.PI * 2); c.fill();
  c.fillStyle = C.slate; c.fillRect(-w / 2, -h, w, h);
  c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(w * 0.26, -h, w * 0.24, h);
  c.fillStyle = C.slateD; c.fillRect(-w / 2 - 4, -h - 8, w + 8, 12);
  // the same sign band on every unit: a plain square and two bars
  c.fillStyle = C.slateD; c.fillRect(-w / 2 + 8, -h + 14, w - 16, h * 0.17);
  rr(-w / 2 + 16, -h + 20, h * 0.17 - 12, h * 0.17 - 12, 3); c.fillStyle = C.slateL; c.fill();
  c.fillStyle = rgba(C.slateL, 0.7); c.fillRect(-w / 2 + 16 + h * 0.17, -h + 24, w * 0.4, 6); c.fillRect(-w / 2 + 16 + h * 0.17, -h + 36, w * 0.26, 5);
  // a flat glass front with mullions, cold light
  const wy = -h * 0.62, wh = h * 0.62;
  c.fillStyle = mix('#3a4652', '#d9e4ee', light); c.fillRect(-w / 2 + 8, wy, w - 16, wh);
  c.strokeStyle = C.slateD; c.lineWidth = 4; c.beginPath();
  for (let k = 1; k < 4; k++) { const xx = -w / 2 + 8 + ((w - 16) * k) / 4; c.moveTo(xx, wy); c.lineTo(xx, 0); }
  c.moveTo(-w / 2 + 8, wy + wh * 0.4); c.lineTo(w / 2 - 8, wy + wh * 0.4); c.stroke();
  c.fillStyle = 'rgba(255,255,255,0.12)'; c.fillRect(-w / 2 + 8, wy, w - 16, wh * 0.12);
  c.restore();
}
function diner(x, foot, s, col, o = {}) {
  const a = o.a ?? 1; if (a <= 0.01 || s <= 0.01) return;
  const ph = o.ph || 0, walk = o.walk || 0;
  c.save(); c.translate(x, foot); c.scale(s * (o.flip || 1), s); c.globalAlpha *= a;
  const bob = walk * Math.abs(Math.sin(ph)) * 7;
  c.fillStyle = 'rgba(0,0,0,0.3)'; c.beginPath(); c.ellipse(0, 2, 24, 6, 0, 0, Math.PI * 2); c.fill();
  c.strokeStyle = mix(col, C.ink, 0.5); c.lineWidth = 11; c.lineCap = 'round';
  const sw = Math.sin(ph) * walk * 0.55;
  for (const sd of [-1, 1]) { c.beginPath(); c.moveTo(sd * 7, -34 - bob); c.lineTo(sd * 7 + Math.sin(sw * sd) * 26, -5); c.stroke(); }
  rr(-20, -88 - bob, 40, 58, [19, 19, 10, 10]); c.fillStyle = col; c.fill();
  c.save(); c.clip(); c.fillStyle = 'rgba(0,0,0,0.14)'; c.fillRect(6, -100, 30, 80); c.restore();
  disc(0, -106 - bob, 17, o.head || C.bone2);
  if (o.smile) {
    c.strokeStyle = C.esp; c.lineWidth = 3; c.lineCap = 'round';
    c.beginPath(); c.arc(0, -105 - bob, 8, 0.2 * Math.PI, 0.8 * Math.PI); c.stroke();
    disc(-6, -110 - bob, 2.3, C.esp); disc(6, -110 - bob, 2.3, C.esp);
  }
  if (o.phone) { rr(16, -78 - bob, 14, 24, 3); c.fillStyle = C.esp; c.fill(); rr(18, -76 - bob, 10, 20, 2); c.fillStyle = mix('#33405a', C.blue2, o.phone); c.fill(); }
  c.restore();
}

// ================================================================== SEG 0 (espresso): hook and the professor
const HK = { x: 480, y: 440, R: 132 };
const HSHOP = { x: 480, foot: 1240, w: 330, h: 250 };
const BLK = [
  { x: 205, w: 130, h: 168, awn: C.sage, body: '#e8d6b8' },
  { x: 345, w: 140, h: 206, awn: C.plum, body: '#d9c3a2' },
  { x: 487, w: 150, h: 192, awn: C.apricot, body: C.bone2 },
  { x: 630, w: 135, h: 214, awn: C.sage, body: '#e6cfa9' },
  { x: 768, w: 136, h: 176, awn: C.plum, body: '#dcc8aa' },
];
const LENS = { x: 640, y: 760, R: 58 };
let NUMPX = 220;
function shopMorph(t) { return E.inOut(P(t, K.b[1] - 0.3, 0.75)); }
function heroStar(t) {
  const a = K.b[1] - 0.32, p = E.inOut(P(t, a, 0.78));
  return {
    p, x: lerp(HK.x, LENS.x, p), y: lerp(HK.y, LENS.y, p) - Math.sin(p * Math.PI) * 130, R: lerp(HK.R, LENS.R, p),
    m: E.inOut(P(t, a + 0.12, 0.6)), rot: Math.sin(t * 0.9) * 0.06 * (1 - p) + p * Math.PI * 0.4,
  };
}
function lensPos(t) {
  const d1 = E.inOut(P(t, K.studied - 0.14, 0.62));
  const sweep = E.inOut(P(t, K.restaurants1 + 0.05, Math.max(0.3, K.b[2] - K.restaurants1 + 0.1)));
  const x = d1 < 1 ? lerp(LENS.x, 300, d1) : lerp(300, 690, sweep);
  const y = lerp(LENS.y, 1100, d1) + Math.sin(t * 2.2) * 5 - Math.sin(d1 * Math.PI) * 60;
  return { x, y, R: lerp(LENS.R, 80, d1), d1 };
}
function skyline(t) {
  const rise = E.out(P(t, K.seattle - 0.1, 0.6));
  if (rise <= 0) return;
  c.save(); c.globalAlpha *= rise; c.fillStyle = C.esp3;
  const base = 1240, lift = (1 - rise) * 120;
  const B = [[130, 90, 250], [215, 70, 320], [300, 110, 220], [420, 80, 300], [510, 100, 260], [700, 90, 230], [800, 70, 280]];
  for (const [x, w, h] of B) { c.fillRect(x - w / 2, base - h + lift, w, h); }
  // a slender tower with a disc top, the city's landmark, as a plain silhouette
  const tx = 610, th = 470;
  c.beginPath(); c.moveTo(tx - 22, base + lift); c.lineTo(tx - 6, base - th + lift); c.lineTo(tx + 6, base - th + lift); c.lineTo(tx + 22, base + lift); c.closePath(); c.fill();
  c.beginPath(); c.ellipse(tx, base - th + lift, 54, 14, 0, 0, Math.PI * 2); c.fill();
  c.fillRect(tx - 3, base - th - 60 + lift, 6, 60);
  c.fillStyle = rgba(C.goldL, 0.5);
  const r = rng(8);
  for (const [x, w, h] of B) for (let k = 0; k < 6; k++) { const wx = x - w / 2 + 10 + r() * (w - 24), wy = base - h + 20 + r() * (h - 60); if (Math.sin(t * 0.8 + k + x) > -0.6) c.fillRect(wx, wy + lift, 6, 9); }
  c.restore();
}
function drawBlock(t, mag) {
  const sm = shopMorph(t);
  const pr = K.restaurants1 - 0.1;
  for (let k = 0; k < BLK.length; k++) {
    const B = BLK[k];
    if (k === 2) {
      indieShop(lerp(HSHOP.x, B.x, sm), 1240, lerp(HSHOP.w, B.w, sm), lerp(HSHOP.h, B.h, sm),
        { awn: B.awn, body: B.body, t, light: lerp(0.62 + 0.35 * E.out(P(t, K.restaurant0 - 0.05, 0.4)), 0.8, sm), glow: (1 - sm) * 0.6 * E.out(P(t, K.restaurant0, 0.4)) });
      continue;
    }
    const s = sp(t, pr + Math.abs(k - 2) * 0.09, 2.4, 0.55);
    indieShop(B.x, 1240, B.w, B.h, { s, awn: B.awn, body: B.body, t, light: 0.7 + 0.1 * Math.sin(t * 2 + k) });
  }
  void mag;
}
function professor(t) {
  const s = sp(t, K.professor - 0.12, 2.2, 0.55);
  if (s <= 0.01) return;
  const x = 735, foot = 905, d1 = lensPos(t).d1;
  c.save(); c.translate(x, foot); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,0.35)'; c.beginPath(); c.ellipse(0, 3, 80, 12, 0, 0, Math.PI * 2); c.fill();
  const br = Math.sin(t * 2.1) * 2;
  // jacket (generic figure, no likeness)
  c.beginPath(); c.moveTo(-62, 0); c.lineTo(-48, -150 - br); c.quadraticCurveTo(0, -176 - br, 48, -150 - br); c.lineTo(62, 0); c.closePath();
  c.fillStyle = C.sageD; c.fill();
  c.save(); c.clip(); c.fillStyle = 'rgba(0,0,0,0.16)'; c.fillRect(10, -190, 80, 200); c.restore();
  c.beginPath(); c.moveTo(-14, -160 - br); c.lineTo(0, -110 - br); c.lineTo(14, -160 - br); c.closePath(); c.fillStyle = C.paper; c.fill();
  disc(0, -205 - br, 40, C.bone2);
  c.save(); c.beginPath(); c.arc(0, -205 - br, 40, 0, Math.PI * 2); c.clip(); disc(22, -205 - br, 40, 'rgba(0,0,0,0.1)'); c.restore();
  ring(-15, -207 - br, 11, C.esp, 4); ring(15, -207 - br, 11, C.esp, 4);
  c.strokeStyle = C.esp; c.lineWidth = 4; c.beginPath(); c.moveTo(-4, -207 - br); c.lineTo(4, -207 - br); c.stroke();
  // arm reaching toward the lens while he holds it; it relaxes once the lens drifts to the block
  const reach = 1 - d1;
  c.strokeStyle = C.sageD; c.lineWidth = 24; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-40, -135 - br); c.quadraticCurveTo(-70, -80 + 30 * (1 - reach), lerp(-40, -84, reach), lerp(-40, -150, reach)); c.stroke();
  disc(lerp(-40, -84, reach), lerp(-40, -150, reach), 13, C.bone2);
  c.restore();
}
function sceneHook(t) {
  const t1 = K.b[1], outS = t1 - 0.34;
  if (t > t1 + 0.4) return;
  // street lamp at the left of the shop
  const la = 1 - E.inBack(P(t, outS, 0.3));
  if (la > 0.01) {
    c.save(); c.globalAlpha *= clamp(la);
    const lx = 205, fl = 0.85 + 0.15 * Math.sin(t * 7.3) * Math.sin(t * 2.9);
    const g = c.createRadialGradient(lx, 1000, 0, lx, 1000, 220); g.addColorStop(0, rgba(C.goldL, 0.32 * fl)); g.addColorStop(1, rgba(C.goldL, 0));
    c.fillStyle = g; c.fillRect(lx - 230, 780, 460, 470);
    c.fillStyle = C.esp4; c.fillRect(lx - 5, 1000, 10, 240); rr(lx - 18, 1232, 36, 10, 3); c.fill();
    rr(lx - 20, 980, 40, 26, [12, 12, 4, 4]); c.fillStyle = C.esp4; c.fill(); disc(lx, 1008, 9, mix('#ffb45a', C.goldL, fl));
    c.restore();
  }
  // revenue bars by the shop; they grow on "revenue"
  const rv = E.outBack(P(t, K.revenue0 - 0.06, 0.45));
  for (let k = 0; k < 3; k++) {
    const sh = 1 - E.inBack(P(t, outS + k * 0.04, 0.28));
    if (sh <= 0.01) continue;
    const bx = 700 + k * 46, bh = (70 + k * 38) * (1 + 0.45 * rv * (k === 2 ? 1.6 : 0.6)) * sh + Math.sin(t * 2 + k) * 2;
    rr(bx, 1240 - bh, 32, bh, [6, 6, 0, 0]); c.fillStyle = k === 2 ? C.gold : mix(C.gold, C.esp, 0.45); c.fill();
  }
  if (rv > 0) {
    const ap = clamp(rv) * (1 - E.in(P(t, outS, 0.25)));
    c.save(); c.globalAlpha *= ap; c.strokeStyle = C.goldL; c.lineWidth = 6; c.lineCap = 'round'; c.lineJoin = 'round';
    const ay = 1240 - (70 + 2 * 38) * 1.72 - 26;
    c.beginPath(); c.moveTo(808, ay + 20); c.lineTo(808, ay - 30); c.moveTo(792, ay - 14); c.lineTo(808, ay - 30); c.lineTo(824, ay - 14); c.stroke(); c.restore();
  }
  // the number, set from frame 0, punched on its words; it slides out left at the end of the beat
  const ex = (i) => P(t, outS - 0.06 + (i >= 6 ? 0.05 : 0), 0.3);
  const fx = (i0) => (i) => { const e = ex(i + i0); return { dx: -E.inBack(e) * 260, a: 1 - E.in(e) }; };
  const pk = 1 + 0.07 * dsin(t - K.five0 + 0.04, 18, 7) + 0.07 * dsin(t - K.nine0 + 0.04, 18, 7);
  c.save(); c.translate(480, 780); c.scale(pk, pk); c.translate(-480, -780);
  charRun([{ s: '5', col: C.gold }, { s: ' to ', col: C.bone }, { s: '9', col: C.gold }], 480, 862, NUMPX, 700, fx(0), 'center', 'Osw');
  c.restore();
  const pp = 1 + 0.08 * dsin(t - K.percent0 + 0.04, 18, 7);
  c.save(); c.translate(480, 922); c.scale(pp, pp); c.translate(-480, -922);
  charRun([{ s: 'percent ', col: C.bone }, { s: 'more revenue', col: C.goldL }], 480, 940, 54, 600, fx(6), 'center');
  c.restore();
  // "on Yelp", plain words in our own type, on its word
  const yp = E.outBack(P(t, K.yelp0 - 0.06, 0.35)) * (1 - E.in(P(t, outS - 0.1, 0.25)));
  if (yp > 0.01) { maskWord('on Yelp', 480, 660, 40, yp, { w: 600, col: rgba(C.bone, 0.85) }); }
  // the star: punches on "One", echoes on "more", bursts on "star"; then flies off to become a lens
  const hs = heroStar(t);
  if (hs.p <= 0) {
    for (let k = 0; k < 3; k++) {
      const ph = ((t * 0.55 + k / 3) % 1);
      starSlot(HK.x, HK.y, HK.R * (1.1 + ph * 1.1), C.gold, 3, 0.22 * (1 - ph), Math.sin(t * 0.9) * 0.06);
    }
    const em = P(t, K.more0 - 0.04, 0.7);
    if (em > 0 && em < 1) starSlot(HK.x, HK.y, HK.R * (1 + E.out(em) * 0.9), C.goldL, 8 * (1 - em), 1 - em, Math.sin(t * 0.9) * 0.06);
    const bt = t - (K.star0 - 0.03);
    if (bt > 0 && bt < 0.6) rays(HK.x, HK.y, 10, HK.R * (1.15 + bt * 1.2), HK.R * (1.35 + bt * 1.8), 9, C.goldL, 1 - bt / 0.6, Math.PI / 10 - Math.PI / 2);
  }
}
function heroStarDraw(t) {
  if (t > K.b[2] + 0.6) return;
  const hs = heroStar(t);
  if (hs.p < 1) {
    const kick = 1 + 0.12 * dsin(t - K.one0 + 0.05, 16, 6) + 0.09 * dsin(t - K.star0 + 0.03, 16, 6);
    const R = hs.R * kick * (1 + 0.015 * Math.sin(t * 2.4));
    if (hs.m <= 0.01) facetStar(hs.x, hs.y, R, { rot: hs.rot, glow: 1 - hs.p, shadow: 1 });
    else {
      c.save(); starPath(hs.x, hs.y, R, { m: hs.m, rot: hs.rot });
      c.fillStyle = rgba(C.gold, 1 - smooth(0.55, 1, hs.m) * 0.85); c.fill();
      c.lineWidth = lerp(2, 11, hs.m); c.strokeStyle = C.gold; c.stroke(); c.restore();
    }
    return;
  }
  // the magnifying lens: a ring of the star's gold with a handle; the block shows magnified inside it
  const L = lensPos(t);
  c.save(); c.beginPath(); c.arc(L.x, L.y, L.R, 0, Math.PI * 2); c.clip();
  c.fillStyle = C.esp; c.fillRect(L.x - L.R, L.y - L.R, L.R * 2, L.R * 2);
  c.translate(L.x, L.y); c.scale(1.7, 1.7); c.translate(-L.x, -L.y);
  if (L.d1 > 0) { skyline(t); drawBlock(t, true); } else { c.fillStyle = C.esp2; c.fillRect(L.x - L.R, L.y - L.R, L.R * 2, L.R * 2); }
  c.restore();
  c.save(); c.beginPath(); c.arc(L.x, L.y, L.R, 0, Math.PI * 2); c.fillStyle = 'rgba(255,240,210,0.08)'; c.fill();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 4; c.beginPath(); c.arc(L.x, L.y, L.R * 0.72, -2.6, -1.8); c.stroke(); c.restore();
  c.save(); c.strokeStyle = C.esp4; c.lineWidth = 18; c.lineCap = 'round';
  const hx = L.x + Math.cos(Math.PI * 0.25) * L.R, hy = L.y + Math.sin(Math.PI * 0.25) * L.R;
  c.beginPath(); c.moveTo(hx + 4, hy + 4); c.lineTo(hx + 62, hy + 62); c.stroke(); c.restore();
  ring(L.x, L.y, L.R, C.gold, 11);
}
function sceneProfessor(t) {
  if (t < K.b[1] - 0.2 || t > K.b[2] + 0.6) return;
  skyline(t);
  // text block, left aligned: who studied what
  const words = [['Harvard', K.harvard], ['Business', K.business1], ['School', K.school]];
  let x = 130;
  for (const [w, ws] of words) { maskWord(w, x, 380, 46, E.outBack(P(t, ws - 0.07, 0.36)), { w: 600, col: C.bone, align: 'left' }); x += tw(w + ' ', 46, 600); }
  maskWord('professor', 130, 440, 40, E.outBack(P(t, K.professor - 0.07, 0.36)), { w: 500, col: C.gold, align: 'left' });
  const npx = fitPx('Michael Luca', 690, 132, 600, 'Osw');
  maskWord('Michael', 130, 580, npx, E.outBack(P(t, K.michael - 0.07, 0.4)), { w: 600, col: C.bone, align: 'left', fam: 'Osw' });
  maskWord('Luca', 130 + tw('Michael ', npx, 600, 'Osw'), 580, npx, E.outBack(P(t, K.luca - 0.07, 0.4)), { w: 600, col: C.bone, align: 'left', fam: 'Osw' });
  const sp2 = E.outBack(P(t, K.seattle - 0.07, 0.4));
  maskWord('Seattle', 130, 805, 112, sp2, { w: 600, col: C.gold, align: 'left', fam: 'Osw' });
  if (sp2 > 0) { const ul = E.outExpo(P(t, K.seattle + 0.1, 0.5)); rr(132, 828, tw('Seattle', 112, 600, 'Osw') * ul, 8, 4); c.fillStyle = C.gold; c.fill(); }
  professor(t);
}
function sceneBlockLayer(t) { if (t > K.b[2] + 0.6) return; drawBlock(t, false); }

// ================================================================== SEG 1 (paper ledger): the data, then one extra star
const ROWS = [3, 2, 4.5, 3.5, 1.5, 4];
const ROWY = (i) => 552 + i * 94;
const HERO = { sy: 560, sR: 52, sx: (j) => 200 + j * 128, by: 800, bh: 64, bx: 130, bl: 470, ext: 120 };
const COLA = 118, COLB = 484;
let PCTPX = 120;
function barLen(i, yr) { return (100 + ROWS[i] * 52) * (1 + 0.07 * Math.sin(yr * 1.9 + i * 2.1)); }
function sceneLedger(t) {
  if (t < K.b[2] - 0.3) return;
  const zoom = E.inOut(P(t, K.b[3] - 0.22, 0.6));
  const ink = C.esp;
  // headers
  const hA = 1 - zoom;
  if (hA > 0.01) {
    c.save(); c.globalAlpha *= hA;
    maskWord('Yelp', 130, 452, 42, E.outBack(P(t, K.yelp2 - 0.07, 0.35)), { w: 700, col: ink, align: 'left' });
    maskWord('ratings', 130 + tw('Yelp ', 42, 700), 452, 42, E.outBack(P(t, K.ratings2 - 0.07, 0.35)), { w: 700, col: ink, align: 'left' });
    maskWord('Washington', 500, 404, 31, E.outBack(P(t, K.washington - 0.07, 0.35)), { w: 600, col: C.sageD, align: 'left' });
    maskWord('State', 500 + tw('Washington ', 31, 600), 404, 31, E.outBack(P(t, K.state - 0.07, 0.35)), { w: 600, col: C.sageD, align: 'left' });
    maskWord('revenue', 500, 452, 42, E.outBack(P(t, K.revenue2 - 0.07, 0.35)), { w: 700, col: ink, align: 'left' });
    maskWord('data', 500 + tw('revenue ', 42, 700), 452, 42, E.outBack(P(t, K.data - 0.07, 0.35)), { w: 700, col: ink, align: 'left' });
    // the two column frames slide together on "matched" and click at the centre rule
    const mz = E.outBack(P(t, K.matched - 0.04, 0.5), 1.2);
    c.strokeStyle = rgba(ink, 0.22); c.lineWidth = 3;
    rr(COLA - (1 - mz) * 500, 478, 350, 590, 14); c.stroke();
    rr(COLB + (1 - mz) * 500, 478, 362, 590, 14); c.stroke();
    const ck = P(t, K.matched + 0.4, 0.5);
    if (ck > 0 && ck < 1) { ring(476, 772, 20 + ck * 80, C.gold, 5 * (1 - ck), 1 - ck); }
    // the years: a ruler from 2003 to 2009 with a playhead
    const rl = E.outExpo(P(t, K.from2 - 0.06, 0.5));
    if (rl > 0) {
      c.strokeStyle = rgba(ink, 0.55); c.lineWidth = 4; c.beginPath(); c.moveTo(150, 1150); c.lineTo(150 + 670 * rl, 1150); c.stroke();
      for (let k = 0; k < 7; k++) { const tx = 150 + (670 * k) / 6; if (tx <= 150 + 670 * rl) { c.beginPath(); c.moveTo(tx, 1136); c.lineTo(tx, 1164); c.stroke(); } }
    }
    const yr = 6 * E.inOut(P(t, K.to2 - 0.1, K.y2009 - K.to2 + 0.25));
    if (rl > 0) {
      rr(150, 1142, 670 * (yr / 6), 16, 8); c.fillStyle = C.gold; c.fill();
      const hx = 150 + 670 * (yr / 6);
      facetStar(hx, 1150, 22 * E.outBack(P(t, K.y2003 - 0.05, 0.35)), { rot: yr * 0.6 });
    }
    maskWord('2003', 130, 1232, 62, E.outBack(P(t, K.y2003 - 0.07, 0.38)), { w: 600, col: ink, align: 'left', fam: 'Osw' });
    maskWord('2009', 842 - tw('2009', 62, 600, 'Osw'), 1232, 62, E.outBack(P(t, K.y2009 - 0.07, 0.38)), { w: 600, col: ink, align: 'left', fam: 'Osw' });
    c.restore();
  }
  // rows: a shop, its stars and its revenue bar; row 0 becomes the hero row
  const yr = 6 * E.inOut(P(t, K.to2 - 0.1, K.y2009 - K.to2 + 0.25));
  for (let i = 0; i < ROWS.length; i++) {
    const y = ROWY(i), hero = i === 0;
    const ra = hero ? 1 : 1 - E.in(P(t, K.b[3] - 0.25 + i * 0.03, 0.35));
    const dx = hero ? 0 : E.in(P(t, K.b[3] - 0.25 + i * 0.03, 0.35)) * 300;
    if (ra <= 0.01) continue;
    c.save(); c.globalAlpha *= ra; c.translate(dx, 0);
    const z = hero ? zoom : 0;
    const shopIn = sp(t, K.b[2] + 0.05 + i * 0.05, 2.4, 0.55);
    if (z < 1) indieShop(160, y + 24, 46, 48, { s: shopIn * (1 - z), awn: [C.sage, C.plum, C.apricot][i % 3], t, light: 0.7, a: 1 - z });
    // stars fill on "Yelp ratings", sweeping across the rows
    for (let j = 0; j < 5; j++) {
      const sx = lerp(222 + j * 44, HERO.sx(j), z), sy = lerp(y, HERO.sy, z), R = lerp(17, HERO.sR, z);
      starSlot(sx, sy, R, rgba(ink, 0.3), lerp(2.5, 5, z));
      const fillT = K.yelp2 - 0.05 + i * 0.07 + j * 0.05;
      const frac = clamp(ROWS[i] - j), ap = E.outBack(P(t, fillT, 0.3));
      if (frac > 0.01 && ap > 0.01) {
        c.save(); c.beginPath(); c.rect(sx - R * 1.1, sy - R * 1.2, R * 2.2 * (frac < 1 ? 0.5 : 1.1), R * 2.4); c.clip();
        facetStar(sx, sy, R * ap, { rot: 0 });
        c.restore();
      }
    }
    // revenue bar
    const bl0 = barLen(i, yr) * E.out(P(t, K.revenue2 - 0.05 + i * 0.05, 0.5));
    const bx = lerp(500, HERO.bx, z), by = lerp(y, HERO.by, z), bh = lerp(28, HERO.bh, z), bl = lerp(bl0, HERO.bl, z);
    if (bl > 1) { rr(bx, by - bh / 2, bl, bh, bh / 2); c.fillStyle = hero ? mix(C.sageD, C.sageD, 0) : mix(C.sageD, C.esp, 0.2); c.fill(); rr(bx, by - bh / 2, bl, bh * 0.4, [bh / 2, bh / 2, 0, 0]); c.fillStyle = 'rgba(255,255,255,0.14)'; c.fill(); }
    // matched: a dotted connector from stars to bar, row by row
    const cn = E.out(P(t, K.with2 - 0.1 + i * 0.06, 0.35)) * (1 - z);
    if (cn > 0) {
      c.save(); c.strokeStyle = C.goldD; c.lineWidth = 3; c.setLineDash([6, 7]); c.lineDashOffset = -t * 30;
      c.beginPath(); c.moveTo(418, y); c.lineTo(418 + (488 - 418) * cn, y); c.stroke(); c.restore();
      disc(418, y, 6 * cn, C.goldD); disc(488, y, 6 * clamp(cn * 2 - 1), C.goldD);
    }
    c.restore();
  }
  sceneExtra(t);
}
let BURST_STAR = null;
function sceneExtra(t) {
  if (t < K.b[3] - 0.3) return;
  // the empty fourth slot glows on "extra"
  const gl = E.out(P(t, K.extra - 0.05, 0.3)) * (1 - E.out(P(t, K.star3, 0.2)));
  if (gl > 0.01) { const sx = HERO.sx(3); for (let k = 0; k < 2; k++) starSlot(sx, HERO.sy, HERO.sR * (1.1 + 0.15 * k + 0.08 * Math.sin(t * 9)), C.gold, 5, gl * (0.8 - k * 0.3)); }
  // one extra star drops into the slot on "star"
  const land = K.star3 - 0.02, fa = K.extra - 0.06;
  if (t >= fa) {
    const sx = HERO.sx(3);
    if (t < land) {
      const p = E.in(P(t, fa, land - fa));
      const y = lerp(-140, HERO.sy, p);
      for (let k = 1; k < 5; k++) facetStar(sx, y - k * 26 * p, HERO.sR * (1 - k * 0.12), { a: 0.18 * (1 - k / 5), rot: p * 2 });
      facetStar(sx, y, HERO.sR * 1.05, { rot: (1 - p) * 2.5, shadow: 0.6 });
    } else {
      const sq = 1 + 0.22 * dsin(t - land, 20, 7);
      c.save(); c.translate(sx, HERO.sy); c.scale(1 / sq, sq); facetStar(0, 0, HERO.sR, { glow: 0.9 + 0.2 * Math.sin(t * 3), shadow: 0.5 }); c.restore();
      drawBurst(BURST_STAR, sx, HERO.sy, t - land, 1.0, 400);
      const rp = P(t, land, 0.6); if (rp < 1) rays(sx, HERO.sy, 10, HERO.sR * (1.3 + rp), HERO.sR * (1.6 + rp * 1.6), 8, C.goldD, 1 - rp, -Math.PI / 2 + Math.PI / 10);
    }
  }
  // the star connects to the end of the bar, which grows by a hatched gold segment
  const cn = E.outExpo(P(t, K.went - 0.05, 0.4));
  const bxE = HERO.bx + HERO.bl;
  if (cn > 0) {
    c.save(); c.strokeStyle = C.goldD; c.lineWidth = 4; c.setLineDash([8, 8]); c.lineDashOffset = -t * 40;
    c.beginPath(); c.moveTo(HERO.sx(3), HERO.sy + HERO.sR * 1.1); c.lineTo(HERO.sx(3), lerp(HERO.sy + HERO.sR * 1.1, HERO.by - HERO.bh / 2 - 8, cn)); c.stroke(); c.restore();
  }
  const ex = E.outBack(P(t, K.pct3 - 0.12, 0.5), 1.1);
  if (ex > 0) {
    const L = HERO.ext * ex;
    rr(bxE - 30, HERO.by - HERO.bh / 2, L + 30, HERO.bh, [0, HERO.bh / 2, HERO.bh / 2, 0]); c.fillStyle = C.gold; c.fill();
    c.save(); c.clip(); c.strokeStyle = rgba(C.goldD, 0.6); c.lineWidth = 6;
    c.beginPath(); for (let x = bxE - 40 + ((t * 30) % 20); x < bxE + L + 60; x += 20) { c.moveTo(x, HERO.by + 40); c.lineTo(x + 40, HERO.by - 40); } c.stroke(); c.restore();
    // bracket under the new segment, leading down to the figure
    const bk = E.outExpo(P(t, K.pct3, 0.4));
    if (bk > 0) {
      c.save(); c.strokeStyle = C.esp; c.lineWidth = 4; c.lineCap = 'round';
      const y0 = HERO.by + HERO.bh / 2 + 16;
      c.beginPath(); c.moveTo(bxE, y0); c.lineTo(bxE, y0 + 14); c.lineTo(bxE + HERO.ext, y0 + 14); c.lineTo(bxE + HERO.ext, y0);
      c.moveTo(bxE + HERO.ext / 2, y0 + 14); c.lineTo(bxE + HERO.ext / 2, y0 + 14 + 60 * bk); c.stroke(); c.restore();
    }
  }
  const lp = (i, n) => { const e = P(t, K.pct3 - 0.08 + i * 0.03, 0.3); return { dy: (1 - E.outBack(e)) * 60, a: clamp(e * 2) }; };
  if (t > K.pct3 - 0.1) charRun([{ s: '5', col: C.esp }, { s: ' to ', col: C.esp }, { s: '9', col: C.esp }, { s: ' percent', col: C.esp }], 130, 1040, PCTPX, 700, lp, 'left', 'Osw');
  maskWord('more', 130, 1116, 56, E.outBack(P(t, K.more3 - 0.07, 0.35)), { w: 600, col: C.sageD, align: 'left' });
  maskWord('revenue', 130 + tw('more ', 56, 600), 1116, 56, E.outBack(P(t, K.revenue3 - 0.07, 0.35)), { w: 600, col: C.sageD, align: 'left' });
}

// ================================================================== SEG 2 (espresso street): independents vs chains, demand shifts
const IND = [
  { x: 210, w: 150, h: 196, awn: C.sage, body: '#e8d6b8' },
  { x: 392, w: 156, h: 222, awn: C.apricot, body: C.bone2 },
  { x: 572, w: 150, h: 192, awn: C.plum, body: '#dcc4a4' },
  { x: 752, w: 150, h: 212, awn: C.sage, body: '#e6cfa9' },
];
const IFOOT = 770, CFOOT = 1205, CX = [210, 392, 572, 752];
let DINERS = null;
function liftAmt(t) { return 86 * E.outBack(P(t, K.restaurants4 + 0.12, 0.7), 1.3); }
function sceneStreet(t) {
  if (t < K.b[4] - 0.3) return;
  const lf = liftAmt(t);
  // labels
  const lab1 = E.outBack(P(t, K.independent4 - 0.07, 0.38));
  const swap = E.inOut(P(t, K.independents - 0.12, 0.4));
  const lpx = fitPx('independent restaurants', 712, 50, 700);
  if (swap < 1) {
    c.save(); c.beginPath(); c.rect(100, 300, 800, 74); c.clip();
    c.translate(0, -swap * 70);
    maskWord('independent', 130, 360, lpx, lab1, { w: 700, col: C.gold, align: 'left' });
    maskWord('restaurants', 130 + tw('independent ', lpx, 700), 360, lpx, E.outBack(P(t, K.restaurants4 - 0.07, 0.38)), { w: 700, col: C.gold, align: 'left' });
    c.restore();
  }
  if (swap > 0) { c.save(); c.beginPath(); c.rect(100, 300, 800, 74); c.clip(); c.translate(0, (1 - swap) * 70); txt('independents', 130, 360, lpx, { w: 700, col: C.gold, align: 'left' }); c.restore(); }
  const cl = E.outBack(P(t, K.chains4 - 0.07, 0.38));
  maskWord('chains', 130, 900, 50, cl, { w: 700, col: C.slateL, align: 'left' });
  // spread: little stars fly from the lifted shop to every roof
  const spT = K.spread - 0.1;
  // demand shift brightens and dims windows
  const away = E.inOut(P(t, K.away - 0.1, 1.2)), toward = E.inOut(P(t, K.toward - 0.1, 1.2));
  // the independent row
  for (let k = 0; k < IND.length; k++) {
    const B = IND[k];
    const s = sp(t, K.independent4 - 0.1 + k * 0.08, 2.4, 0.55);
    const up = k === 1 ? lf : 0;
    if (k === 1 && up > 0.5) {
      // the lift: a gold column grows under the shop
      rr(B.x - B.w * 0.42, IFOOT - up, B.w * 0.84, up + 4, 6); c.fillStyle = C.goldD; c.fill();
      rr(B.x - B.w * 0.42, IFOOT - up, B.w * 0.84, 12, 6); c.fillStyle = C.gold; c.fill();
      c.save(); c.globalAlpha *= 0.35; c.fillStyle = C.goldL; for (let y = IFOOT - up + 26; y < IFOOT; y += 22) c.fillRect(B.x - B.w * 0.36, y, B.w * 0.72, 4); c.restore();
    }
    indieShop(B.x, IFOOT - up, B.w, B.h, { s, awn: B.awn, body: B.body, t, light: 0.6 + 0.35 * toward + 0.06 * Math.sin(t * 2 + k), glow: (k === 1 ? E.out(P(t, K.restaurants4 + 0.1, 0.5)) * 0.8 : 0) + toward * 0.5 });
  }
  // one star drops onto the second shop and lifts it
  const dropT = K.restaurants4 - 0.05, landT = K.restaurants4 + 0.14;
  if (t > dropT) {
    const B = IND[1], p = E.in(P(t, dropT, landT - dropT));
    const y = lerp(260, IFOOT - B.h - 46, p) - (t > landT ? lf : 0);
    const sq = t > landT ? 1 + 0.2 * dsin(t - landT, 20, 7) : 1;
    c.save(); c.translate(B.x, y); c.scale(1 / sq, sq); facetStar(0, 0, 36, { glow: 0.8, rot: (1 - p) * 2 + Math.sin(t * 1.4) * 0.08, shadow: 0.4 }); c.restore();
  }
  // the chain row: identical units, sliding in in lockstep
  const ci = E.out(P(t, K.for4 - 0.1, 0.55));
  for (let k = 0; k < 4; k++) {
    if (ci <= 0) break;
    chainShop(CX[k] + (1 - ci) * 900, CFOOT, 150, 200, { light: 0.62 - 0.4 * away });
  }
  // the flat line over the chain roofs: ratings come down and barely move it
  const fl = E.outExpo(P(t, K.barely - 0.06, 0.6));
  if (fl > 0) {
    c.save(); c.strokeStyle = C.slateL; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath();
    for (let x = 130; x <= 130 + 712 * fl; x += 6) {
      let y = 970;
      for (let k = 0; k < 4; k++) { const ht = K.ratings4 + 0.12 + k * 0.1, d = Math.abs(x - CX[k]); if (d < 30) y -= 4 * dsin(t - ht, 18, 5) * (1 - d / 30); }
      if (x === 130) c.moveTo(x, y); else c.lineTo(x, y);
    }
    c.stroke(); c.restore();
  }
  for (let k = 0; k < 4; k++) {
    const ht = K.ratings4 + 0.12 + k * 0.1, d0 = ht - 0.32;
    if (t < d0 || ci <= 0) continue;
    const x0 = CX[k];
    if (t < ht) { const p = E.in(P(t, d0, ht - d0)); facetStar(x0, lerp(820, 985 - 30, p), 22, { rot: p * 2 }); }
    else {
      // bounce off flat, then settle dim above the roof
      const u = t - ht, bounce = Math.abs(Math.sin(u * 7)) * 30 * Math.exp(-u * 4);
      const dim = smooth(0.2, 0.9, u);
      if (t < spT + 0.3 || true) facetStar(x0, 955 - bounce, 22, { a: 1 - 0.55 * dim, col: mix(C.gold, C.slateL, dim), rot: Math.sin(u * 3) * 0.2 * Math.exp(-u * 2) });
    }
  }
  // "As Yelp spread": stars spread from the lifted shop to every independent roof
  for (let k = 0; k < IND.length; k++) {
    if (k === 1) continue;
    const B = IND[k], ts = spT + Math.abs(k - 1) * 0.12, p = E.inOut(P(t, ts, 0.55));
    if (p <= 0) continue;
    const sx = IND[1].x, sy = IFOOT - IND[1].h - 46 - lf, ex = B.x, ey = IFOOT - B.h - 40;
    const x = lerp(sx, ex, p), y = lerp(sy, ey, p) - Math.sin(p * Math.PI) * 120;
    facetStar(x, y + Math.sin(t * 2 + k) * 3 * p, lerp(14, 26, p), { glow: 0.5 * p, rot: p * 4 + Math.sin(t * 1.3 + k) * 0.08 });
  }
  // diners leave the chain row and drift to the independents
  for (const D of DINERS) {
    const appear = sp(t, K.demand - 0.1 + D.i * 0.03, 2.6, 0.55);
    if (appear <= 0.01) continue;
    const st = K.shifting - 0.05 + D.i * 0.11, p = E.inOut(P(t, st, D.dur));
    const x0 = D.x0, y0 = CFOOT + 8, x1 = D.x1, y1 = IFOOT + 4;
    const cxm = lerp(x0, x1, 0.5) + D.bend;
    const u = p;
    const x = (1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * cxm + u * u * x1, y = lerp(y0, y1, u);
    const fadeIn = 1 - E.in(P(t, K.b[6] - 0.5, 0.3));
    // the route, dotted, appears as they walk
    if (p > 0 && p < 1) {
      c.save(); c.globalAlpha *= 0.28 * (1 - p); c.fillStyle = C.goldL;
      for (let v = 0; v < u; v += 0.06) { const xx = (1 - v) * (1 - v) * x0 + 2 * (1 - v) * v * cxm + v * v * x1, yy = lerp(y0, y1, v); disc(xx, yy - 4, 3.5, C.goldL); }
      c.restore();
    }
    diner(x, y, 0.8 * appear * lerp(1, 0.85, u), D.col, { walk: p > 0 && p < 1 ? 1 : 0, ph: t * 11 + D.i, a: fadeIn, flip: x1 < x0 ? -1 : 1 });
  }
}

// ================================================================== SEG 3 (gold): the lesson
let LES = null;
function layoutLesson() {
  const px = 72, maxW = 712, sp0 = tw(' ', px, 700);
  let x = 130, y = 480; const out = [];
  for (const w of K.lessonWords) {
    const ww = tw(w.w, px, 700);
    if (x + ww > 130 + maxW) { x = 130; y += 88; }
    out.push({ w: w.w, x, y, t: w.start, ww }); x += ww + sp0;
  }
  LES = { px, words: out };
}
function sceneLesson(t) {
  if (t < K.b[6] - 0.3) return;
  maskWord('The', 130, 380, 44, E.outBack(P(t, K.the6 - 0.07, 0.35)), { w: 700, col: C.esp, align: 'left' });
  maskWord('lesson:', 130 + tw('The ', 44, 700), 380, 44, E.outBack(P(t, K.lesson - 0.07, 0.35)), { w: 700, col: C.esp, align: 'left' });
  const n = LES.words.length;
  // "who walks in." sits on an espresso bar that sweeps in on "who"
  const hb = E.outExpo(P(t, K.who - 0.08, 0.5));
  if (hb > 0) {
    const hw = LES.words.slice(n - 3);
    const lines = {};
    for (const w of hw) { (lines[w.y] ||= []).push(w); }
    for (const y of Object.keys(lines)) {
      const L = lines[y], x0 = L[0].x - 9, x1 = L[L.length - 1].x + L[L.length - 1].ww + 12;
      rr(x0, +y - LES.px * 0.86, (x1 - x0) * hb, LES.px * 1.12, 12); c.fillStyle = C.esp; c.fill();
    }
  }
  LES.words.forEach((w, i) => {
    const hi = i >= n - 3;
    maskWord(w.w, w.x, w.y, LES.px, E.outBack(P(t, w.t - 0.07, 0.35)), { w: 700, col: hi ? C.gold : C.esp, align: 'left' });
  });
  // what people find online decides who walks in: a phone, a path, a door
  const ph = sp(t, K.find6 - 0.15, 2.4, 0.55);
  const PX = 245, PY = 1050, PW = 190, PH = 340;
  if (ph > 0.01) {
    c.save(); c.translate(PX, PY); c.scale(ph, ph); c.rotate(-0.06 + Math.sin(t * 1.2) * 0.015);
    shadow(true, 0.8, 'rgba(60,30,0,0.45)'); rr(-PW / 2, -PH / 2, PW, PH, 28); c.fillStyle = C.esp; c.fill(); shadow(false);
    const lit = E.out(P(t, K.online - 0.08, 0.4));
    rr(-PW / 2 + 10, -PH / 2 + 10, PW - 20, PH - 20, 20); c.fillStyle = mix('#3a2a1e', C.paper, lit); c.fill();
    if (lit > 0.05) {
      c.save(); c.globalAlpha *= lit;
      rr(-PW / 2 + 22, -PH / 2 + 40, PW - 44, 22, 11); c.fillStyle = rgba(C.esp, 0.12); c.fill();
      // a result card: a small shop picture and blank lines
      rr(-PW / 2 + 22, -PH / 2 + 80, PW - 44, 150, 12); c.fillStyle = '#ffffff'; c.fill();
      c.save(); rr(-PW / 2 + 22, -PH / 2 + 80, PW - 44, 92, [12, 12, 0, 0]); c.clip(); c.fillStyle = '#3a2a1e'; c.fillRect(-PW, -PH, PW * 2, PH * 2);
      indieShop(0, -PH / 2 + 172, 90, 74, { awn: C.apricot, t, light: 0.9 }); c.restore();
      rr(-PW / 2 + 34, -PH / 2 + 186, 90, 10, 5); c.fillStyle = rgba(C.esp, 0.6); c.fill();
      rr(-PW / 2 + 34, -PH / 2 + 206, 60, 8, 4); c.fillStyle = rgba(C.esp, 0.3); c.fill();
      for (let k = 0; k < 2; k++) { rr(-PW / 2 + 22, -PH / 2 + 246 + k * 34, PW - 44, 24, 8); c.fillStyle = rgba(C.esp, 0.08); c.fill(); }
      c.restore();
    }
    c.restore();
  }
  const DX = 690;
  const ds = sp(t, K.find6 - 0.05, 2.4, 0.55);
  indieShop(DX, GROUND - 4, 280, 300, { s: ds, awn: C.sage, body: C.bone, t, light: 0.75 + 0.25 * E.out(P(t, K.in6, 0.4)), door: 0.6 + 0.4 * E.out(P(t, K.in6 - 0.05, 0.3)), glow: 0.3 + 0.7 * E.out(P(t, K.in6, 0.5)) });
  // the path from the phone to the door, drawn on "decides"
  const pa = E.inOut(P(t, K.decides - 0.08, 0.6));
  const p0 = [PX + 70, PY + 120], p1 = [DX + 60, GROUND - 16], pc = [470, 1300];
  const bez = (u) => [(1 - u) * (1 - u) * p0[0] + 2 * (1 - u) * u * pc[0] + u * u * p1[0], (1 - u) * (1 - u) * p0[1] + 2 * (1 - u) * u * pc[1] + u * u * p1[1]];
  if (pa > 0) { for (let v = 0; v <= pa; v += 0.04) { const [x, y] = bez(v); disc(x, y, 5, C.esp, 0.6); } }
  // a diner appears on "who", walks on "walks" and goes in on "in"
  const da = sp(t, K.who - 0.06, 2.6, 0.55);
  if (da > 0.01) {
    const wp = E.inOut(P(t, K.walks - 0.08, K.in6 - K.walks + 0.2));
    const [x, y] = bez(wp);
    diner(x, y + 6, 0.85 * da, C.apricot, { walk: wp > 0 && wp < 1 ? 1 : 0, ph: t * 11, a: 1 - smooth(0.9, 1, wp), smile: true });
  }
}

// ================================================================== SEG 4 (night): the Busier beat and the lockup
const WEB = { x: 280, y: 640, w: 300, h: 560 };
const GP = { x: 655, y: 515, w: 370, h: 300 };
const RQ = { x: 655, y: 860, w: 370, h: 290 };
const SHOP7 = { x: 480, foot: 1238, w: 250, h: 170 };
let LK = null;
function layoutLockup() {
  const D = 200, st = D * 0.18, Rc = (D - st) / 2;
  let wp = 146; let ww = tw('Busier', wp, 600);
  while (D + 34 + ww > 660) { wp -= 2; ww = tw('Busier', wp, 600); }
  const total = D + 34 + ww, left = 480 - total / 2;
  LK = { D, st, Rc, wp, ww, mx: left + D / 2, my: 720, wx: left + D + 34 };
  LK.nx = LK.mx + Rc * Math.cos(-Math.PI / 4); LK.ny = LK.my + Rc * Math.sin(-Math.PI / 4); LK.nr = st * 0.62;
}
function phoneBody(x, y, w, h, o = {}) {
  shadow(true, 0.9, 'rgba(0,0,0,0.55)'); rr(x - w / 2, y - h / 2, w, h, w * 0.13); c.fillStyle = '#0d0f17'; c.fill(); shadow(false);
  rr(x - w / 2 + 2, y - h / 2 + 2, w - 4, h - 4, w * 0.12); c.strokeStyle = 'rgba(255,255,255,0.12)'; c.lineWidth = 2; c.stroke();
  const m = w * 0.045;
  rr(x - w / 2 + m, y - h / 2 + m, w - 2 * m, h - 2 * m, w * 0.1); c.fillStyle = o.screen || C.paper; c.fill();
}
function card(R, a) {
  shadow(true, 0.8, 'rgba(0,0,0,0.5)'); rr(R.x - R.w / 2, R.y - R.h / 2, R.w, R.h, 26); c.fillStyle = C.paper; c.globalAlpha *= a; c.fill(); shadow(false);
}
function sceneBusier(t) {
  if (t < K.b[7] - 0.3) return;
  const gone = E.inBack(P(t, K.url - 0.38, 0.36));
  const sys = E.inOut(P(t, K.busier - 0.1, 0.6));          // the phone moves into the website slot
  const frm = E.inOut(P(t, K.system - 0.08, 0.6));         // the one-system frame draws
  // moon on "tonight"
  const mo = sp(t, K.tonight - 0.1, 2, 0.6) * (1 - gone);
  if (mo > 0.01) {
    const mx = 935, my = 200 + (1 - mo) * 80;
    c.save(); c.globalAlpha *= clamp(mo * 1.5);
    const g = c.createRadialGradient(mx, my, 20, mx, my, 160); g.addColorStop(0, rgba(C.bone, 0.25)); g.addColorStop(1, rgba(C.bone, 0)); c.fillStyle = g; c.fillRect(mx - 170, my - 170, 340, 340);
    c.beginPath(); c.arc(mx, my, 42, 0, Math.PI * 2); c.clip();
    c.beginPath(); c.rect(mx - 60, my - 60, 120, 120); c.arc(mx + 20, my - 12, 36, 0, Math.PI * 2, true); c.fillStyle = C.bone; c.fill('evenodd'); c.restore();
  }
  c.save();
  if (gone > 0) { c.translate(480, 760); const s = 1 - 0.3 * gone; c.scale(s, s); c.translate(-480, -760); c.globalAlpha *= 1 - gone; }
  if (gone < 1) {
    // the owner's restaurant at the foot of the system
    const ss = sp(t, K.one7 - 0.1, 2.4, 0.55);
    indieShop(SHOP7.x, SHOP7.foot, SHOP7.w, SHOP7.h, { s: ss, awn: C.apricot, body: C.bone2, t, light: 0.9, glow: 0.4 });
    // the one-system frame with a node at the upper right
    if (frm > 0) {
      c.save(); c.strokeStyle = C.blue; c.lineWidth = 6; c.lineCap = 'round';
      const x0 = 112, y0 = 300, x1 = 848, y1 = 1250, r = 34, per = 2 * ((x1 - x0) + (y1 - y0));
      c.setLineDash([per * frm, per]); rr(x0, y0, x1 - x0, y1 - y0, r); c.stroke(); c.restore();
      disc(x1 - 10, y0 + 10, 14 * E.outBack(P(t, K.system + 0.35, 0.35)), C.blue2);
    }
    // connectors from the restaurant to each part, on "builds"
    const bl = E.inOut(P(t, K.builds - 0.06, 0.5));
    if (bl > 0) {
      c.save(); c.strokeStyle = rgba(C.blue2, 0.55); c.lineWidth = 3; c.setLineDash([8, 9]); c.lineDashOffset = -t * 40;
      for (const [tx, ty] of [[WEB.x, WEB.y + WEB.h / 2], [RQ.x, RQ.y + RQ.h / 2]]) {
        const sx = SHOP7.x, sy = SHOP7.foot - SHOP7.h - 10;
        c.beginPath(); c.moveTo(sx, sy); c.lineTo(lerp(sx, tx, bl), lerp(sy, ty, bl)); c.stroke();
      }
      c.restore();
    }
    // slot placeholders shimmer on "see"
    const ph = E.out(P(t, K.see - 0.1, 0.4)) * (1 - E.out(P(t, K.google - 0.2, 0.3)));
    for (const R of [GP, RQ]) {
      if (ph <= 0.01) continue;
      c.save(); c.globalAlpha *= ph * 0.6; c.strokeStyle = C.blue2; c.lineWidth = 3; c.setLineDash([12, 10]); c.lineDashOffset = -t * 30;
      rr(R.x - R.w / 2, R.y - R.h / 2, R.w, R.h, 26); c.stroke(); c.restore();
    }
    googleCard(t);
    reviewCard(t);
    phoneScene(t, sys);
    speakFlights(t);
  }
  c.restore();
  lockup(t);
}
function phoneScene(t, sys) {
  // phase A: a customer's phone searches at night; phase B: it becomes the restaurant's website
  const A = { x: 480, y: 770, w: 360, h: 660 };
  const x = lerp(A.x, WEB.x, sys), y = lerp(A.y, WEB.y, sys), w = lerp(A.w, WEB.w, sys), h = lerp(A.h, WEB.h, sys);
  const ent = sp(t, K.b[7] + 0.05, 2.2, 0.6);
  c.save(); c.translate(x, y + (1 - ent) * 260); c.rotate((1 - ent) * 0.2 + Math.sin(t * 1.1) * 0.01 * (1 - sys));
  const glow = c.createRadialGradient(0, 0, w * 0.2, 0, 0, w * 1.3);
  glow.addColorStop(0, rgba(sys > 0.5 ? C.blue : C.bone, 0.18)); glow.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = glow; c.fillRect(-w * 1.4, -h, w * 2.8, h * 2);
  phoneBody(0, 0, w, h, { screen: mix('#e9e3d6', C.paper, sys) });
  const sw = w * 0.91, sx = -sw / 2, sy = -h / 2 + w * 0.045;
  const web = E.out(P(t, K.website - 0.12, 0.4));
  // search phase content (fades as the website builds)
  const sa = 1 - web;
  if (sa > 0.01) {
    c.save(); c.globalAlpha *= sa;
    const k = w / 360;
    rr(sx + 24 * k, sy + 60 * k, sw - 48 * k, 54 * k, 27 * k); c.fillStyle = '#ffffff'; c.fill(); c.strokeStyle = rgba(C.esp, 0.15); c.lineWidth = 2; c.stroke();
    ring(sx + 56 * k, sy + 87 * k, 11 * k, rgba(C.esp, 0.5), 3.5 * k);
    c.strokeStyle = rgba(C.esp, 0.5); c.lineWidth = 3.5 * k; c.beginPath(); c.moveTo(sx + 64 * k, sy + 95 * k); c.lineTo(sx + 72 * k, sy + 103 * k); c.stroke();
    // typing on "look you up"
    const ty = clamp((t - K.look) / 0.6);
    const nb = Math.floor(ty * 5);
    for (let j = 0; j < nb; j++) { rr(sx + (88 + j * 34) * k, sy + 81 * k, 26 * k, 12 * k, 6 * k); c.fillStyle = rgba(C.esp, 0.55); c.fill(); }
    if (Math.floor(t * 2.4) % 2 === 0) { c.fillStyle = C.blue2; c.fillRect(sx + (88 + nb * 34) * k, sy + 74 * k, 3 * k, 26 * k); }
    // results: blank skeleton rows, then a big question mark on "what do they find?"
    const rs = E.out(P(t, K.up, 0.4));
    for (let j = 0; j < 4; j++) {
      const ra = clamp(rs * 4 - j);
      if (ra <= 0) continue;
      c.save(); c.globalAlpha *= ra * (0.55 + 0.45 * Math.sin(t * 4 + j) ** 2);
      rr(sx + 24 * k, sy + (150 + j * 96) * k, sw - 48 * k, 76 * k, 14 * k); c.fillStyle = rgba(C.esp, 0.07); c.fill();
      rr(sx + 40 * k, sy + (168 + j * 96) * k, 150 * k, 13 * k, 6 * k); c.fillStyle = rgba(C.esp, 0.16); c.fill();
      rr(sx + 40 * k, sy + (194 + j * 96) * k, 100 * k, 10 * k, 5 * k); c.fillStyle = rgba(C.esp, 0.1); c.fill();
      c.restore();
    }
    const qm = E.outBack(P(t, K.find7 - 0.1, 0.4)) * (1 - E.in(P(t, K.busier - 0.1, 0.3)));
    if (qm > 0.01) {
      c.save(); c.translate(0, 70 * k); c.scale(qm, qm); disc(0, 0, 110 * k, C.gold); disc(0, 0, 110 * k, 'rgba(0,0,0,0)');
      txt('?', 0, 58 * k, 170 * k, { col: C.esp, w: 700 }); c.restore();
    }
    c.restore();
  }
  // the website, on "website": a header bar, a hero where the star turns into a plate, menu lines, a button
  if (web > 0.01) {
    c.save(); c.globalAlpha *= web;
    c.save(); rr(sx, sy, sw, h - w * 0.09, w * 0.1); c.clip();
    c.fillStyle = C.esp2; c.fillRect(sx, sy, sw, 230);
    indieShop(0, sy + 214, 150, 118, { awn: C.apricot, t, light: 0.95 });
    c.fillStyle = C.esp; c.fillRect(sx, sy, sw, 44);
    disc(sx + 30, sy + 22, 9, C.gold);
    for (let j = 0; j < 3; j++) { rr(sx + sw - 110 + j * 30, sy + 19, 20, 6, 3); c.fillStyle = rgba(C.bone, 0.6); c.fill(); }
    c.restore();
    // a star drops in and turns into a plate (a dish on the menu)
    const pm = E.inOut(P(t, K.website + 0.15, 0.55));
    const px = 0, py = sy + 300;
    if (pm < 1) { facetStar(px, py, 40, { rot: pm * 2, glow: 0.4 }); }
    c.save(); c.globalAlpha *= pm;
    starPath(px, py, 46, { m: 1 }); c.fillStyle = '#ffffff'; shadow(true, 0.3, 'rgba(0,0,0,0.25)'); c.fill(); shadow(false);
    ring(px, py, 34, rgba(C.esp, 0.1), 3);
    disc(px - 8, py - 4, 13, C.apricot); disc(px + 10, py + 6, 10, C.sage); disc(px + 6, py - 12, 7, C.gold);
    c.restore();
    for (let j = 0; j < 3; j++) {
      const ly = sy + 370 + j * 34, la = E.out(P(t, K.website + 0.2 + j * 0.08, 0.3));
      rr(sx + 26, ly, 110 * la, 10, 5); c.fillStyle = rgba(C.esp, 0.55); c.fill();
      c.fillStyle = rgba(C.esp, 0.25); for (let d = 0; d < 6 * la; d++) disc(sx + 150 + d * 12, ly + 6, 2, rgba(C.esp, 0.3));
      rr(sx + sw - 64, ly, 38 * la, 10, 5); c.fillStyle = rgba(C.esp, 0.4); c.fill();
    }
    const bt = E.outBack(P(t, K.website + 0.35, 0.35));
    if (bt > 0.01) { c.save(); c.translate(0, sy + 488); c.scale(bt, bt); rr(-90, -24, 180, 48, 24); c.fillStyle = C.blue; c.fill(); rr(-40, -4, 80, 8, 4); c.fillStyle = 'rgba(255,255,255,0.9)'; c.fill(); c.restore(); }
    c.restore();
  }
  c.restore();
  // label on "website"
  pill('your website', WEB.x, WEB.y - WEB.h / 2 - 8, 33, sp(t, K.website - 0.08, 2.6, 0.55) * clamp(sys * 3));
}
function googleCard(t) {
  const s = sp(t, K.google - 0.1, 2.4, 0.6);
  if (s <= 0.01) return;
  const R = GP;
  c.save(); c.translate(R.x, R.y); c.scale(s, s); c.translate(-R.x, -R.y);
  card(R, 1);
  const x0 = R.x - R.w / 2, y0 = R.y - R.h / 2;
  // map tile with streets and a pin that drops on "profile"
  c.save(); rr(x0, y0, R.w, 130, [26, 26, 0, 0]); c.clip();
  c.fillStyle = '#dfe7da'; c.fillRect(x0, y0, R.w, 130);
  c.strokeStyle = '#ffffff'; c.lineWidth = 12; c.beginPath(); c.moveTo(x0 - 10, y0 + 80); c.lineTo(x0 + R.w + 10, y0 + 50); c.moveTo(x0 + 120, y0 - 10); c.lineTo(x0 + 160, y0 + 140); c.moveTo(x0 + 260, y0 - 10); c.lineTo(x0 + 240, y0 + 140); c.stroke();
  c.fillStyle = '#c9dcc0'; rr(x0 + 20, y0 + 10, 80, 44, 8); c.fill(); rr(x0 + 280, y0 + 74, 70, 50, 8); c.fill();
  c.fillStyle = '#bcd3e6'; rr(x0 + 175, y0 + 86, 50, 40, 8); c.fill();
  const pd = E.outBack(P(t, K.profile - 0.1, 0.45));
  if (pd > 0) {
    const px = x0 + 200, py = y0 + 70 - (1 - pd) * 60;
    c.fillStyle = 'rgba(0,0,0,0.2)'; c.beginPath(); c.ellipse(px, y0 + 72, 12 * pd, 4 * pd, 0, 0, Math.PI * 2); c.fill();
    c.save(); c.translate(px, py); c.scale(0.5, 0.5);
    c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-18, -34, -44, -56, -44, -86); c.arc(0, -86, 44, Math.PI, 0); c.bezierCurveTo(44, -56, 18, -34, 0, 0); c.closePath();
    c.fillStyle = C.blue; c.fill(); disc(0, -86, 17, '#ffffff'); c.restore();
    const rp = P(t, K.profile + 0.25, 0.7); if (rp > 0 && rp < 1) { c.save(); c.globalAlpha *= 1 - rp; c.strokeStyle = C.blue; c.lineWidth = 3; c.beginPath(); c.ellipse(px, y0 + 72, 12 + rp * 50, 4 + rp * 16, 0, 0, Math.PI * 2); c.stroke(); c.restore(); }
  }
  c.restore();
  // name, a small shop thumbnail, an hours row, and three action buttons (blank, no figures)
  c.save(); rr(x0 + 20, y0 + 146, 64, 64, 12); c.clip(); c.fillStyle = C.esp2; c.fillRect(x0 + 20, y0 + 146, 64, 64); indieShop(x0 + 52, y0 + 206, 46, 42, { awn: C.apricot, t, light: 0.9 }); c.restore();
  rr(x0 + 100, y0 + 154, 170, 16, 8); c.fillStyle = rgba(C.esp, 0.75); c.fill();
  rr(x0 + 100, y0 + 180, 120, 11, 5.5); c.fillStyle = rgba(C.esp, 0.3); c.fill();
  ring(x0 + 107, y0 + 204, 7, C.sageD, 2.5); rr(x0 + 122, y0 + 200, 90, 9, 4.5); c.fillStyle = rgba(C.sageD, 0.6); c.fill();
  for (let j = 0; j < 3; j++) {
    const bx = x0 + 70 + j * 115, by = y0 + 256, ba = E.outBack(P(t, K.profile + 0.05 + j * 0.07, 0.35));
    if (ba <= 0) continue;
    c.save(); c.translate(bx, by); c.scale(ba, ba);
    ring(0, 0, 22, C.blue, 3);
    c.strokeStyle = C.blue; c.fillStyle = C.blue; c.lineWidth = 3; c.lineCap = 'round';
    if (j === 0) { c.beginPath(); c.arc(0, 0, 9, 0.8, 2.4); c.stroke(); disc(-6, 7, 3, C.blue); disc(6, 7, 3, C.blue); }
    else if (j === 1) { c.beginPath(); c.moveTo(-8, 8); c.lineTo(0, -10); c.lineTo(8, 8); c.lineTo(0, 3); c.closePath(); c.fill(); }
    else { ring(0, 0, 9, C.blue, 3); c.beginPath(); c.moveTo(-9, 0); c.lineTo(9, 0); c.moveTo(0, -9); c.quadraticCurveTo(-6, 0, 0, 9); c.moveTo(0, -9); c.quadraticCurveTo(6, 0, 0, 9); c.stroke(); }
    c.restore();
  }
  c.restore();
  pill('your Google profile', R.x - 6, R.y - R.h / 2 - 6, 31, sp(t, K.google - 0.06, 2.6, 0.55));
}
const OWN = { x: 540, y: 880 }, CUST = { x: 770, foot: 985 };
function reqArc(u) { const x0 = OWN.x + 20, y0 = OWN.y - 40, x1 = CUST.x - 34, y1 = CUST.foot - 96, cx = (x0 + x1) / 2, cy = y0 - 110; return [(1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) * (1 - u) * y0 + 2 * (1 - u) * u * cy + u * u * y1]; }
function reviewCard(t) {
  const s = sp(t, K.review - 0.12, 2.4, 0.6);
  if (s <= 0.01) return;
  const R = RQ;
  c.save(); c.translate(R.x, R.y); c.scale(s, s); c.translate(-R.x, -R.y);
  card(R, 1);
  // the owner's phone
  c.save(); c.translate(OWN.x, OWN.y); rr(-40, -72, 80, 144, 14); c.fillStyle = '#0d0f17'; c.fill(); rr(-35, -66, 70, 132, 10); c.fillStyle = '#eef3fb'; c.fill();
  rr(-26, -50, 52, 26, 10); c.fillStyle = C.blue; c.fill(); rr(-18, -40, 30, 6, 3); c.fillStyle = 'rgba(255,255,255,0.9)'; c.fill();
  rr(-26, -14, 40, 8, 4); c.fillStyle = rgba(C.esp, 0.25); c.fill(); rr(-26, 2, 50, 8, 4); c.fill();
  c.restore();
  // the happy customer with a phone that lights up when the request arrives
  const land = K.requests + 0.35;
  const got = E.out(P(t, land, 0.3));
  diner(CUST.x, CUST.foot, 0.95, C.sage, { smile: true, phone: got, ph: 0 });
  const hp = P(t, land + 0.1, 1.0);
  if (hp > 0 && hp < 1) { c.save(); c.globalAlpha *= 1 - smooth(0.6, 1, hp); const hx = CUST.x + 26, hy = CUST.foot - 150 - hp * 50; c.fillStyle = C.apricot; c.beginPath(); c.moveTo(hx, hy + 8); c.bezierCurveTo(hx - 16, hy - 4, hx - 8, hy - 16, hx, hy - 7); c.bezierCurveTo(hx + 8, hy - 16, hx + 16, hy - 4, hx, hy + 8); c.fill(); c.restore(); }
  // the request travels as a blue bubble on an arc
  const fl = E.inOut(P(t, K.review + 0.05, land - K.review - 0.05));
  if (fl > 0 && fl < 1) {
    for (let k = 4; k >= 0; k--) {
      const [bx, by] = reqArc(Math.max(0, fl - k * 0.03));
      c.save(); c.globalAlpha *= k === 0 ? 1 : 0.18 * (1 - k / 5);
      c.fillStyle = C.blue; bubblePath(bx, by, 76, 44, 18, 1, -1); c.fill();
      rr(bx - 22, by - 5, 44, 8, 4); c.fillStyle = 'rgba(255,255,255,0.9)'; c.fill(); c.restore();
    }
  }
  if (fl >= 1) {
    const bp = 1 + 0.15 * dsin(t - land, 18, 6);
    const [bx, by] = reqArc(1);
    c.save(); c.translate(bx - 10, by - 18); c.scale(bp, bp); c.fillStyle = C.blue; bubblePath(0, 0, 76, 44, 18, 1, 1); c.fill();
    rr(-22, -5, 44, 8, 4); c.fillStyle = 'rgba(255,255,255,0.9)'; c.fill(); c.restore();
  }
  // a dashed trail of the arc
  if (fl > 0) { c.save(); c.strokeStyle = rgba(C.blue, 0.3); c.lineWidth = 3; c.setLineDash([6, 8]); c.beginPath(); for (let u = 0; u <= fl; u += 0.05) { const [x, y] = reqArc(u); if (u === 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); c.restore(); }
  c.restore();
  pill('review requests', R.x, R.y - R.h / 2 - 6, 32, sp(t, K.review - 0.06, 2.6, 0.55));
}
function speakFlights(t) {
  // "so your best customers speak for you": the happy customer glows, more customers join, and their voices
  // (speech bubbles with no words) travel up to the profile and the website
  const best = E.out(P(t, K.best - 0.1, 0.4));
  if (best > 0) {
    c.save(); c.globalAlpha *= best;
    const g = c.createRadialGradient(CUST.x, CUST.foot - 60, 10, CUST.x, CUST.foot - 60, 120);
    g.addColorStop(0, rgba(C.goldL, 0.4)); g.addColorStop(1, rgba(C.goldL, 0)); c.fillStyle = g; c.fillRect(CUST.x - 130, CUST.foot - 190, 260, 260);
    c.restore();
  }
  const targets = [[GP.x + 60, GP.y + 20], [WEB.x + 40, WEB.y + 120], [GP.x - 80, GP.y + 30]];
  for (let k = 0; k < 3; k++) {
    const ts = K.speak - 0.1 + k * 0.22, p = E.inOut(P(t, ts, 0.75));
    if (p <= 0) continue;
    const x0 = CUST.x - 10, y0 = CUST.foot - 150, [x1, y1] = targets[k];
    const x = lerp(x0, x1, p), y = lerp(y0, y1, p) - Math.sin(p * Math.PI) * 90;
    const a = 1 - smooth(0.85, 1, p);
    c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(lerp(0.6, 1, Math.sin(p * Math.PI)), lerp(0.6, 1, Math.sin(p * Math.PI)));
    c.fillStyle = C.bone; shadow(true, 0.3, 'rgba(0,0,0,0.3)'); bubblePath(0, 0, 70, 42, 16, 1, 1); c.fill(); shadow(false);
    for (let d = 0; d < 3; d++) disc(-16 + d * 16, 0, 4, C.esp);
    c.restore();
    if (p >= 1) { const rp = P(t, ts + 0.75, 0.5); if (rp < 1) ring(x1, y1, 10 + rp * 40, C.gold, 4 * (1 - rp), 1 - rp); }
  }
}
function lockup(t) {
  const rp = E.inOut(P(t, K.url - 0.2, 0.42));
  if (rp <= 0) return;
  const fl = Math.sin(t * 1.3) * 3, my = LK.my + fl;
  const glow = c.createRadialGradient(LK.mx, my, 10, LK.mx, my, 340);
  glow.addColorStop(0, rgba(C.blue, (0.3 + 0.06 * Math.sin(t * 2)) * rp)); glow.addColorStop(1, rgba(C.blue, 0));
  c.fillStyle = glow; c.fillRect(LK.mx - 350, my - 350, 700, 700);
  const wp = E.outExpo(P(t, K.url + 0.18, 0.62));
  if (wp > 0) {
    c.save(); c.beginPath(); c.rect(LK.mx + LK.D / 2 - 6, 0, 1080, 1920); c.clip();
    txt('Busier', lerp(LK.mx - LK.ww * 0.5, LK.wx, wp), my + LK.wp * 0.35, LK.wp, { w: 600, col: C.bone, align: 'left' });
    c.restore();
  }
  c.save(); c.strokeStyle = C.blue; c.lineWidth = LK.st; c.lineCap = rp < 1 ? 'round' : 'butt';
  c.beginPath(); if (rp >= 0.999) c.arc(LK.mx, my, LK.Rc, 0, Math.PI * 2); else c.arc(LK.mx, my, LK.Rc, -Math.PI / 4, -Math.PI / 4 + Math.PI * 2 * rp); c.stroke(); c.restore();
  if (rp >= 1) {
    const ha = t * 1.1;
    c.save(); c.strokeStyle = rgba(C.blue2, 0.35); c.lineWidth = LK.st * 0.34; c.lineCap = 'round';
    c.beginPath(); c.arc(LK.mx, my, LK.Rc, ha, ha + 0.6); c.stroke(); c.restore();
  }
  const nt = E.outBack(P(t, K.url + 0.1, 0.35));
  if (nt > 0) {
    const nx = LK.nx, ny = LK.ny + fl;
    for (let k = 0; k < 3; k++) { const tp = K.url + 0.8 + k * 1.5, p = P(t, tp, 1.1); if (p > 0 && p < 1) ring(nx, ny, LK.nr + p * 60, C.blue2, 4 * (1 - p), 1 - p); }
    disc(nx, ny, LK.nr * nt, C.blue2);
  }
  const ta = E.out(P(t, K.url + 0.45, 0.5)), ua = E.out(P(t, K.url + 0.62, 0.5));
  if (ta > 0) txt('More booked customers.', 480, my + 190 + (1 - ta) * 30, 50, { w: 500, col: C.bone, a: ta * 0.94 });
  if (ua > 0) txt('busier.ca', 480, my + 262 + (1 - ua) * 30, 50, { w: 600, col: C.blue2, a: ua });
}

// ------------------------------------------------------------------ segments and the awning wipe
let SEGS, WIPES;
const BGS = [bgEsp, bgPaper, bgEsp, bgGold, bgNight];
function drawSeg(k, t) {
  c.setTransform(S0, 0, 0, S0, 0, 0); setSC(S0);
  BGS[k](t);
  applyCam(t);
  for (const f of SEGS[k]) { c.save(); f(t); c.restore(); }
  if (k !== 1) reflect();
}
// wet pavement: a short, fading, mirrored strip of whatever stands on the kerb (shop fronts, never the type above)
function reflect() {
  const H = 132, y0 = Math.round((GROUND - H) * S0), hs = Math.round(H * S0), strips = 6;
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  for (let j = 0; j < strips; j++) {
    const sh = Math.ceil(hs / strips), sy = y0 + hs - (j + 1) * sh, dy = Math.round(GROUND * S0) + 4 * S0 + j * sh;
    c.globalAlpha = 0.16 * (1 - j / strips);
    c.save(); c.translate(0, dy + sh); c.scale(1, -1); c.drawImage(canvas, 0, sy, WIDTH, sh, 0, 0, WIDTH, sh); c.restore();
  }
  c.restore();
}
function scallopClip(edge, r) {
  c.beginPath(); c.moveTo(-20, -20); c.lineTo(1100, -20); c.lineTo(1100, edge);
  for (let cx = 1080 + r; cx > -r * 2; cx -= 2 * r) c.arc(cx - r, edge, r, 0, Math.PI, false);
  c.lineTo(-20, edge); c.closePath();
}
function render(i, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; shadow(false);
  let k = 0, active = null;
  for (let j = 0; j < WIPES.length; j++) { const w = WIPES[j]; if (t >= w.t0 + w.d) k = j + 1; else if (t >= w.t0) { active = w; k = j; break; } else break; }
  drawSeg(k, t);
  if (active) {
    const p = E.inOut(P(t, active.t0, active.d)), edge = lerp(-130, 2060, p), r = 30;
    c.save(); c.setTransform(S0, 0, 0, S0, 0, 0);
    // the awning's shadow falls on the outgoing frame
    const g = c.createLinearGradient(0, edge, 0, edge + 110); g.addColorStop(0, 'rgba(0,0,0,0.45)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.fillRect(0, edge, 1080, 110);
    scallopClip(edge, r); c.clip();
    drawSeg(k + 1, t);
    c.setTransform(S0, 0, 0, S0, 0, 0);
    // the striped awning band at the leading edge
    const bh = 120, [c1, c2] = active.cols, sw = 60, off = (t * 40) % (sw * 2);
    c.beginPath(); c.rect(-20, edge - bh, 1120, bh + r + 2); c.clip();
    for (let x = -sw * 2 - off; x < 1100; x += sw) { c.fillStyle = Math.round((x + off) / sw) % 2 ? c1 : c2; c.fillRect(x, edge - bh, sw, bh + r + 2); }
    const sg = c.createLinearGradient(0, edge - bh, 0, edge + r);
    sg.addColorStop(0, 'rgba(0,0,0,0.35)'); sg.addColorStop(0.3, 'rgba(0,0,0,0)'); sg.addColorStop(0.75, 'rgba(255,255,255,0.12)'); sg.addColorStop(1, 'rgba(0,0,0,0.25)');
    c.fillStyle = sg; c.fillRect(-20, edge - bh, 1120, bh + r + 2);
    c.restore();
  }
  grain(i);
}

async function init() {
  const fonts = [
    new FontFace('Inst', 'url(/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2)', { weight: '400 700' }),
    new FontFace('Osw', 'url(/harness/node_modules/@fontsource/oswald/files/oswald-latin-600-normal.woff2)', { weight: '600' }),
    new FontFace('Osw', 'url(/harness/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2)', { weight: '700' }),
  ];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await document.fonts.ready;
  const tl = await (await fetch('../timeline.json')).json();
  K = buildKeys(tl);
  makeGrain(); makePaper(); layoutLockup(); layoutLesson();
  NUMPX = fitPx('5 to 9', 640, 236, 700, 'Osw');
  PCTPX = fitPx('5 to 9 percent', 712, 128, 700, 'Osw');
  BURST_STAR = makeBurst(13, 26, { a0: -Math.PI, spread: Math.PI, v0: 260, dv: 420, cols: [C.gold, C.goldL, C.goldD, C.sage], s0: 10, ds: 12 });
  const r = rng(77);
  DINERS = Array.from({ length: 12 }, (_, i) => {
    const from = i % 4, to = [0, 2, 3, 1, 3, 0, 2, 1, 0, 3, 2, 1][i];
    return { i, x0: CX[from] - 40 + (i >> 2) * 40, x1: IND[to].x - 30 + r() * 60, bend: (r() - 0.5) * 220, dur: 1.4 + r() * 0.5, col: [C.apricot, C.plum, C.sage, C.bone2, C.gold][i % 5] };
  });
  IMPACTS.push({ t: K.star3 - 0.02, amp: 12 }, { t: K.restaurants4 + 0.14, amp: 8 }, { t: K.one0 - 0.02, amp: 5 }, { t: K.star0, amp: 6 });
  SEGS = [[sceneHook, sceneProfessor, sceneBlockLayer, heroStarDraw], [sceneLedger], [sceneStreet], [sceneLesson], [sceneBusier]];
  WIPES = [
    { t0: K.b[2] - 0.2, d: 0.5, cols: [C.paper, C.sage] },
    { t0: K.b[4] - 0.2, d: 0.5, cols: [C.esp3, C.apricot] },
    { t0: K.b[6] - 0.2, d: 0.5, cols: [C.gold, C.esp] },
    { t0: K.b[7] - 0.2, d: 0.5, cols: [C.night2, C.bone] },
  ];
  window.KF = { width: WIDTH, height: HEIGHT, fps: 30, duration: tl.duration, canvas, render: (i, t) => render(i, t) };
  render(0, 0);
  window.KF_READY = true;
}
init().catch((e) => { console.error('init failed', e && e.stack ? e.stack : e); });
