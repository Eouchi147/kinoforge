// "Ninety came back" (a Maine hunting boot, 1912): words on screen, canvas 2D.
// Visual grammar: the screen is the boot. The upper half is tan leather with the words branded into it, the lower half
// is the dark rubber sole with the words in cream, and one stitched seam joins them. The seam moves from beat to beat,
// lines leave by sinking into it, it comes apart on "came apart" and is sewn again on "fixed the boot". No camera,
// no cuts. Every cue is a word lookup in ../timeline.json.
import {
  c, C, setCtx, setSC, clamp, lerp, P, E, spring, dsin, smooth, rng, rgba, mix, rr, shadow, font, txt, tw, ring, disc, odoDigit,
} from './kit.js';

const q = new URLSearchParams(location.search);
const WIDTH = +(q.get('w') || 1080), HEIGHT = +(q.get('h') || 1920);
const canvas = document.createElement('canvas');
canvas.width = WIDTH; canvas.height = HEIGHT;
document.body.appendChild(canvas);
setCtx(canvas.getContext('2d'));
const S0 = WIDTH / 1080;
const CX = 480;                 // the centre of the safe area (x 119 to 842)
const GUP = 86, GDN = 100;      // how far the leather lifts and the rubber drops when the seam is open
let K = null, TL = null, FIT = {};

// ------------------------------------------------------------------ timeline keys (looked up by word, never by second)
const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
function buildKeys(tl) {
  const W = (t0, beat, n = 0) => {
    const m = tl.words.filter((w) => w.beat === beat && norm(w.w) === norm(t0));
    if (!m[n]) throw new Error(`TIMELINE: word not found: "${t0}" (#${n}) in beat ${beat}`);
    return m[n];
  };
  const s = (a, b, n) => W(a, b, n).start;
  if (tl.beats.length !== 8) throw new Error('TIMELINE: expected 8 beats');
  const k = { b: tl.beats.map((b) => b.start), dur: tl.duration };
  Object.assign(k, {
    n100: s('100', 0), n90: s('90', 0),
    wet: s('wet', 1), feet: s('feet', 1),
    mailed: s('mailed', 2), with2: s('with', 2), promise2: s('promise', 2), satisfaction: s('satisfaction', 2),
    or2: s('or', 2), your2: s('your', 2), money2: s('money', 2), back2: s('back', 2),
    apart: s('apart', 3),
    refunded: s('refunded', 4), one4: s('one', 4), and4: s('and', 4), fixed: s('fixed', 4), boot: s('boot', 4),
    came5: s('came', 5), all5: s('all', 5), hours5: s('hours', 5), bean5: s('bean', 5), answered: s('answered', 5),
    doorbell: s('doorbell', 5), that5: s('that', 5), day5: s('day', 5), night5: s('night', 5),
    promise6: s('promise', 6),
    door7: s('door', 7), hours7: s('hours', 7), for7: s('for', 7, 0), online: s('online', 7), booking: s('booking', 7),
    real: s('real', 7), times: s('times', 7), a7chat: s('a', 7, 1), chat: s('chat', 7), that7: s('that', 7), answers7: s('answers', 7, 1),
    day7: s('day', 7), night7: s('night', 7), review: s('review', 7), say: s('say', 7), you7: s('you', 7), url: s('busierca', 7),
  });
  for (const [name, v] of Object.entries(k)) if (typeof v === 'number' && !Number.isFinite(v)) throw new Error(`TIMELINE: bad key ${name}`);
  const run = (beat, a, b, na = 0, nb = 0) => { const ws = tl.words.filter((w) => w.beat === beat); const i = ws.indexOf(W(a, beat, na)), j = ws.indexOf(W(b, beat, nb)); if (j < i) throw new Error('TIMELINE: run order'); return ws.slice(i, j + 1); };
  k.R = {
    in0: run(0, 'in', 'sold'), n100: run(0, '100', '100'), pairs: run(0, 'pairs', 'boots'), mail: run(0, 'by', 'mail'), n90: run(0, '90', '90'), came0: run(0, 'came', 'back'),
    his: run(1, 'his', 'was'), leon: run(1, 'leon', 'leon'), leonwood: run(1, 'leonwood', 'leonwood'), bean: run(1, 'bean', 'bean'), and1: run(1, 'and', 'of'), wet: run(1, 'wet', 'feet'),
    he2: run(2, 'he', 'offer'), to2: run(2, 'to', 'hunters'), from2: run(2, 'from', 'state'), with2: run(2, 'with', 'promise'), sat: run(2, 'satisfaction', 'satisfaction'), or2: run(2, 'or', 'back'),
    then: run(3, 'then', 'the'), tops: run(3, 'leather', 'tops'), came3: run(3, 'came', 'apart'), from3: run(3, 'from', 'the', 0, 1), soles: run(3, 'rubber', 'soles'),
    kept: run(4, 'he', 'kept'), prom4: run(4, 'the', 'promise'), ref: run(4, 'he', 'refunded', 1, 0), every: run(4, 'every', 'one'), borrowed: run(4, 'borrowed', 'money'), fixed: run(4, 'fixed', 'boot', 0, 0),
    cust: run(5, 'customers', 'customers'), came5: run(5, 'came', 'back'), atall: run(5, 'at', 'hours'), bean5: run(5, 'bean', 'answered'), door: run(5, 'the', 'doorbell'),
    that: run(5, 'that', 'open'), day: run(5, 'day', 'day'), and5: run(5, 'and', 'and'), night: run(5, 'night', 'night'),
    lesson: run(6, 'the', 'lesson'), keep: run(6, 'keep', 'the', 0, 1), prom6: run(6, 'promise', 'promise'), even: run(6, 'even', 'you'), people: run(6, 'people', 'people'), remember: run(6, 'remember', 'remember'),
    who: run(7, 'who', 'answers'), yourdoor: run(7, 'your', 'door'), atall7: run(7, 'at', 'hours'), fora: run(7, 'for', 'shop'), sys: run(7, 'busier', 'system'),
    f1: run(7, 'online', 'booking'), f1b: run(7, 'with', 'real'), f1c: run(7, 'open', 'times'), f2: run(7, 'a', 'answers', 1, 1), f2b: run(7, 'day', 'night'),
    f3: run(7, 'review', 'requests'), f3b: run(7, 'so', 'customers'), f3c: run(7, 'say', 'you'),
  };
  return k;
}

// ------------------------------------------------------------------ small helpers
const sp = (t, ts, f = 2.6, z = 0.5) => spring(t - ts, f, z);
const clean = (s) => s.replace(/[.,:]+$/, '');
const shown = (ws, o = {}) => ws.map((w, i) => { let s = o.keep ? w.w : clean(w.w); if (o.cap && i === 0) s = s[0].toUpperCase() + s.slice(1); return s; });
const gapOf = (px, o) => px * (o.gap ?? ((o.fam || 'Play') === 'Elite' ? 0.52 : 0.27));
function lineW(ws, px, o = {}) { const ss = shown(ws, o); font(o.w || 800, px, o.fam || 'Play'); return ss.reduce((a, s) => a + c.measureText(s).width, 0) + gapOf(px, o) * (ss.length - 1); }
function fit(ws, maxW, px, o = {}) { while (px > 12 && lineW(ws, px, o) > maxW) px -= 2; return px; }

// one word, set in the material it sits on: branded into the leather (dark, a lit lower edge) or raised on the rubber
// (cream, a shadow under it). mode: 'rise' out of a mask, 'type' letter by letter, 'burn' a ghost that is branded in on its word.
function word(s, x, y, px, t, w, o) {
  const onLea = o.on !== 'rub', col = o.col || (onLea ? C.ink : C.cream), ts = w.start - 0.07, mode = o.mode || 'rise';
  c.save(); c.textAlign = 'left'; c.textBaseline = 'alphabetic'; font(o.w || 800, px, o.fam || 'Play');
  const draw = (str, a, dy = 0) => {
    if (a <= 0.003) return;
    const a0 = c.globalAlpha, off = Math.max(2, px * 0.02);
    if (!o.flat) { c.globalAlpha = a0 * a * (onLea ? 0.5 : 0.6); c.fillStyle = onLea ? C.hi : '#000000'; c.fillText(str, x, y + dy + off); }
    c.globalAlpha = a0 * a * (onLea ? 0.95 : 1); c.fillStyle = col; c.fillText(str, x, y + dy);
    c.globalAlpha = a0;
  };
  if (mode === 'rise') {
    const p = E.outExpo(P(t, ts, 0.42));
    if (p > 0) { const wdt = c.measureText(s).width; c.beginPath(); c.rect(x - 30, y - px * 1.05, wdt + 60, px * 1.42); c.clip(); draw(s, 1, (1 - p) * px * 1.25); }
  } else if (mode === 'type') {
    const d = Math.min(0.3, Math.max(0.1, (w.end - w.start) * 0.7)), k = Math.ceil(clamp((t - ts) / d) * s.length);
    if (t >= ts && k > 0) draw(s.slice(0, k), 1);
  } else if (mode === 'burn') {
    const p = P(t, ts, 0.34), g = o.ghost ?? 0;
    if (p <= 0) draw(s, g);
    else {
      const wdt = c.measureText(s).width, k = 1 + (o.punch ? 0.09 : 0.04) * (1 - E.outExpo(p));
      c.translate(x + wdt / 2, y - px * 0.35); c.scale(k, k); c.translate(-(x + wdt / 2), -(y - px * 0.35));
      draw(s, 1);
      if (p < 1) { c.globalAlpha *= (1 - p) * 0.6; c.fillStyle = onLea ? C.brassL : '#ffffff'; c.fillText(s, x, y); }
    }
  } else draw(s, 1);
  c.restore();
}
function line(ws, x, y, px, t, o = {}) {
  const ss = shown(ws, o); font(o.w || 800, px, o.fam || 'Play');
  const gap = gapOf(px, o), wd = ss.map((s) => c.measureText(s).width), total = wd.reduce((a, b) => a + b, 0) + gap * (ss.length - 1);
  let xx = o.align === 'left' ? x : o.align === 'right' ? x - total : x - total / 2;
  ws.forEach((w, i) => { word(ss[i], xx, y, px, t, w, o); xx += wd[i] + gap; });
  return total;
}
// a staging leaves by sinking toward the seam: dir +1 for the leather (down), -1 for the rubber (up)
function leave(t, te, dir) { const x = E.in(P(t, te - 0.36, 0.3)); if (x >= 1) return false; if (x > 0) { c.translate(0, dir * x * 230); c.globalAlpha *= 1 - x; } return true; }

// ------------------------------------------------------------------ the two materials (drawn once)
let LEA = null, LEAN = null, RUB = null, RUBN = null;
function makeLeather(night) {
  const cv = document.createElement('canvas'); cv.width = Math.round(1160 * S0); cv.height = Math.round(2000 * S0);
  const x = cv.getContext('2d'); x.scale(S0, S0);
  const r = rng(night ? 7 : 3);
  x.fillStyle = night ? C.night : C.lea; x.fillRect(0, 0, 1160, 2000);
  const g = x.createRadialGradient(280, 360, 60, 280, 360, 1650);   // the light comes from the upper left
  g.addColorStop(0, night ? rgba('#2c4272', 0.6) : rgba(C.leaL, 0.8)); g.addColorStop(1, night ? rgba('#0a1122', 0.55) : rgba(C.leaD, 0.6));
  x.fillStyle = g; x.fillRect(0, 0, 1160, 2000);
  for (let i = 0; i < 46; i++) {   // mottling
    const br = 160 + r() * 300, bx = r() * 1160, by = r() * 2000, gg = x.createRadialGradient(bx, by, 4, bx, by, br), dark = r() < 0.55;
    gg.addColorStop(0, night ? rgba(dark ? '#0a1120' : '#22355c', 0.14) : rgba(dark ? C.leaD : C.leaL, 0.13)); gg.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = gg; x.fillRect(bx - br, by - br, br * 2, br * 2);
  }
  for (let i = 0; i < 9000; i++) {   // pores
    const px = r() * 1160, py = r() * 2000, s = 0.8 + r() * 1.6;
    x.fillStyle = r() < 0.6 ? `rgba(0,0,0,${0.05 + r() * 0.09})` : (night ? `rgba(150,185,255,${0.03 + r() * 0.05})` : `rgba(255,236,200,${0.04 + r() * 0.07})`);
    x.beginPath(); x.ellipse(px, py, s * 1.4, s, r() * 3, 0, 7); x.fill();
  }
  x.lineCap = 'round';
  for (let i = 0; i < 70; i++) {   // fine creases
    const px = r() * 1160, py = r() * 2000, l = 30 + r() * 120, a = r() * 6.3;
    x.strokeStyle = `rgba(0,0,0,${0.04 + r() * 0.05})`; x.lineWidth = 1 + r() * 1.5;
    x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px + Math.cos(a) * l * 0.5 + (r() - 0.5) * 30, py + Math.sin(a) * l * 0.5 + (r() - 0.5) * 30, px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke();
  }
  return cv;
}
function makeRubber(night) {
  const cv = document.createElement('canvas'); cv.width = Math.round(1160 * S0); cv.height = Math.round(2000 * S0);
  const x = cv.getContext('2d'); x.scale(S0, S0);
  const r = rng(night ? 19 : 11);
  x.fillStyle = night ? C.night2 : C.rub; x.fillRect(0, 0, 1160, 2000);
  const ridge = night ? '#152039' : C.rub2, hi = night ? '#24365f' : C.rub3;
  for (let row = 0; row * 46 < 2040; row++) for (let col = -1; col * 62 < 1220; col++) {   // the chain tread of the sole
    const cx = col * 62 + (row & 1 ? 31 : 0), cy = 22 + row * 46, a = (row & 1 ? -1 : 1) * 0.42;
    x.save(); x.translate(cx, cy); x.rotate(a);
    x.fillStyle = 'rgba(0,0,0,0.3)'; x.beginPath(); x.roundRect(-20, -5, 44, 16, 8); x.fill();
    x.fillStyle = ridge; x.beginPath(); x.roundRect(-22, -8, 44, 16, 8); x.fill();
    x.strokeStyle = hi; x.lineWidth = 1.6; x.beginPath(); x.moveTo(-13, -6.4); x.lineTo(13, -6.4); x.stroke();
    x.restore();
  }
  for (let i = 0; i < 5000; i++) { x.fillStyle = r() < 0.5 ? `rgba(0,0,0,${0.06 + r() * 0.1})` : `rgba(255,255,255,${0.02 + r() * 0.035})`; x.fillRect(r() * 1160, r() * 2000, 1.6, 1.6); }
  const g = x.createLinearGradient(0, 0, 0, 2000); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.32)'); x.fillStyle = g; x.fillRect(0, 0, 1160, 2000);
  return cv;
}

// ------------------------------------------------------------------ the seam: where it is, whether it is open, its stitches
let SEAM = [];
function seamY(t) { let y = SEAM[0][1]; for (let k = 1; k < SEAM.length; k++) { const [ts, yy] = SEAM[k]; if (t <= ts) break; y = lerp(y, yy, spring(t - ts, 1.5, 0.74)); } return y; }
const gapAt = (t) => (t < K.apart ? 0 : spring(t - K.apart, 2.2, 0.5) * (1 - E.inOut(P(t, K.and4 - 0.02, 0.28))));
const nightAt = (t) => E.inOut(P(t, K.b[7] - 0.32, 0.62));
const IMPACTS = [];
function shake(t) {
  let x = 0, y = 0;
  for (const im of IMPACTS) { const d = t - im.t; if (d > 0 && d < 0.6) { const a = im.amp * Math.exp(-d * 10); x += a * Math.sin(d * 67 + im.t); y += a * Math.cos(d * 53 + im.t * 2); } }
  return [x, y];
}
function dash(x0, y, len, col, a = 1) {   // one stitch: two needle holes, the thread and its shadow
  if (a <= 0.01) return;
  c.save(); c.globalAlpha *= a;
  c.fillStyle = 'rgba(0,0,0,0.5)'; c.beginPath(); c.arc(x0, y, 3.4, 0, 7); c.arc(x0 + 26, y, 3.4, 0, 7); c.fill();
  if (len > 0.5) {
    c.lineCap = 'round';
    c.strokeStyle = 'rgba(0,0,0,0.35)'; c.lineWidth = 6; c.beginPath(); c.moveTo(x0, y + 3); c.lineTo(x0 + len, y + 3); c.stroke();
    c.strokeStyle = col; c.lineWidth = 5; c.beginPath(); c.moveTo(x0, y); c.lineTo(x0 + len, y); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(x0 + 2, y - 1.4); c.lineTo(x0 + len - 2, y - 1.4); c.stroke();
  }
  c.restore();
}
let HOLES = [];
function holeAt(t, x0) {   // a word that straddles the seam takes the place of the stitches under it
  let a = 0; for (const h of HOLES) if (x0 + 26 > h.x0 && x0 < h.x1) a = Math.max(a, P(t, h.t0, 0.15) * (1 - P(t, h.t1, 0.3)));
  return 1 - a;
}
const popAt = (x) => K.apart + 0.02 + Math.abs(x - CX) / 600 * 0.2;
const sewAt = (x) => lerp(K.fixed - 0.06, K.boot + 0.42, clamp((x + 40) / 1160));
function seam(t, sy, up, dn, nt) {
  const ey = sy - up, thread = mix(C.thread, C.blue2, nt);
  const g = c.createLinearGradient(0, ey, 0, ey + 36); g.addColorStop(0, 'rgba(0,0,0,0.6)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(-40, ey, 1160, 36);
  c.fillStyle = mix(C.edge, '#0a1224', nt); c.fillRect(-40, ey - 7, 1160, 7);            // the cut edge of the leather
  c.fillStyle = nt > 0.5 ? 'rgba(160,195,255,0.16)' : 'rgba(255,226,170,0.3)'; c.fillRect(-40, ey - 9, 1160, 2);
  if (up + dn > 1) { c.fillStyle = 'rgba(255,255,255,0.1)'; c.fillRect(-40, sy + dn, 1160, 3); }
  const open = t >= K.apart && t < K.boot + 0.6;
  for (let r = 0; r < 2; r++) for (let j = 0; j < 30; j++) {
    const x0 = -34 + j * 40 + r * 20, y = ey - 26 - r * 22, ha = holeAt(t, x0);
    if (ha <= 0.01) continue;
    c.save(); c.globalAlpha *= ha;
    if (!open) { dash(x0, y, 26, thread); c.restore(); continue; }
    const tp = popAt(x0 + 13), ts = sewAt(x0);
    if (t < tp) dash(x0, y, 26, thread);
    else if (t >= ts) dash(x0, y, 26 * E.out(P(t, ts, 0.12)), thread);
    else {
      dash(x0, y, 0, thread);   // the holes stay
      const d = t - tp;
      if (d < 0.9) {            // the stitch flies off
        const rr0 = rng(100 + j * 2 + r), vx = (rr0() - 0.5) * 520, vy = -260 - rr0() * 300, w = (rr0() - 0.5) * 22;
        c.save(); c.globalAlpha *= 1 - smooth(0.5, 0.9, d); c.translate(x0 + 13 + vx * d, y + vy * d + 0.5 * 1900 * d * d); c.rotate(w * d);
        c.strokeStyle = thread; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(-13, 0); c.quadraticCurveTo(0, -7, 13, 0); c.stroke(); c.restore();
      }
    }
    c.restore();
  }
  if (open && up > 4) {         // broken threads hang from the leather while the seam is open
    c.save(); c.strokeStyle = thread; c.lineWidth = 3; c.lineCap = 'round';
    for (let j = 0; j < 30; j++) {
      const rr0 = rng(300 + j); if (rr0() < 0.45) continue;
      const x0 = -14 + j * 40 + (rr0() - 0.5) * 22, ts = sewAt(x0); if (t >= ts || t < popAt(x0)) continue;
      const len = (12 + rr0() * rr0() * 96) * clamp(up / GUP), sw = Math.sin(t * 2.1 + j) * 7 + dsin(t - popAt(x0), 14, 3) * 16;
      c.beginPath(); c.moveTo(x0, ey - 3); c.quadraticCurveTo(x0 + sw * 0.4, ey + len * 0.55, x0 + sw, ey + len); c.stroke();
    }
    c.restore();
  }
  if (t > K.fixed - 0.06 && t < K.boot + 0.46) {   // the needle on its way across
    const u = P(t, K.fixed - 0.06, K.boot + 0.48 - K.fixed), nx = -40 + u * 1160, ny = ey - 37;
    c.save(); c.translate(nx, ny); c.rotate(-0.5 + Math.sin(t * 26) * 0.16);
    c.strokeStyle = '#e9eef2'; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(-30, 0); c.lineTo(34, 0); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(-20, -1.5); c.lineTo(24, -1.5); c.stroke();
    c.restore();
  }
}
function stitchRow(y, t, ts, col, a = 1) {   // a plain row of stitches that sews itself from left to right
  if (a <= 0.01 || t < ts) return;
  for (let j = 0; j < 30; j++) { const x0 = -34 + j * 40, tj = ts + (j / 30) * 0.55; if (t >= tj) dash(x0, y, 26 * E.out(P(t, tj, 0.1)), col, a); }
}

// ------------------------------------------------------------------ the cast: seal, envelope, doorbell, small pictures
function arcText(str, R, px, top, p, col) {
  font(800, px, 'Play'); c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  const chs = [...str], ws = chs.map((ch) => c.measureText(ch).width + px * 0.17), tot = ws.reduce((a, b) => a + b, 0);
  let ang = -tot / 2 / R;
  chs.forEach((ch, i) => {
    const a = ang + ws[i] / 2 / R; ang += ws[i] / R;
    const k = clamp(p * chs.length - i); if (k <= 0) return;
    c.save(); c.globalAlpha *= k;
    if (top) { c.translate(R * Math.sin(a), -R * Math.cos(a)); c.rotate(a); } else { c.translate(R * Math.sin(a), R * Math.cos(a)); c.rotate(-a); }
    c.fillText(ch, 0, 0); c.restore();
  });
}
function seal(cx, cy, R, t, ts, o = {}) {   // the promise, branded into the leather
  const p = P(t, ts, 0.16); if (p <= 0) return;
  const k = 1 + 0.45 * (1 - E.out(p)), col = o.col || C.ink;
  for (const [dy, cl, al] of [[R * 0.014 + 1.5, C.hi, 0.42], [0, col, 0.93]]) {
    c.save(); c.translate(cx, cy + dy); c.rotate(-0.1); c.scale(k, k); c.globalAlpha *= Math.min(1, p * 1.6) * al;
    ring(0, 0, R, cl, R * 0.05); ring(0, 0, R * 0.925, cl, R * 0.012); ring(0, 0, R * 0.6, cl, R * 0.018);
    arcText('SATISFACTION', R * 0.765, R * 0.186, true, o.top ?? 1, cl);
    arcText('OR YOUR MONEY BACK', R * 0.765, R * 0.142, false, o.bot ?? 1, cl);
    disc(-R * 0.765, 0, R * 0.028, cl); disc(R * 0.765, 0, R * 0.028, cl);
    c.textBaseline = 'alphabetic'; txt('1912', 0, R * 0.125, R * 0.36, { w: 800, fam: 'Play', col: cl });
    c.fillStyle = cl; c.fillRect(-R * 0.3, R * 0.24, R * 0.6, R * 0.014); c.fillRect(-R * 0.3, -R * 0.26, R * 0.6, R * 0.014);
    c.restore();
  }
}
function envelope(t) {
  const pin = spring(t - (K.mailed - 0.14), 1.7, 0.72); if (pin <= 0.001) return;
  const pout = E.in(P(t, K.with2 - 0.34, 0.4)); if (pout >= 1) return;
  for (let g = 0; g >= 0; g--) {
    const po = pout;
    c.save();
    c.translate(lerp(-520, CX, pin) + po * 1050, 650 - po * 130); c.rotate(lerp(-0.34, -0.045, pin) + po * 0.22 + Math.sin(t * 1.3) * 0.006);
    shadow(true, 0.6, 'rgba(40,20,0,0.5)'); rr(-290, -168, 580, 336, 10); c.fillStyle = C.cream; c.fill(); shadow(false);
    c.strokeStyle = rgba(C.ink, 0.12); c.lineWidth = 3; rr(-278, -156, 556, 312, 6); c.stroke();
    // a stamp and its postmark
    c.fillStyle = C.brass; rr(190, -144, 76, 92, 4); c.fill();
    c.fillStyle = C.cream; for (let k = 0; k < 6; k++) { c.beginPath(); c.arc(190 + 6 + k * 12.8, -144, 4, 0, 7); c.arc(190 + 6 + k * 12.8, -52, 4, 0, 7); c.fill(); }
    for (let k = 0; k < 7; k++) { c.beginPath(); c.arc(190, -138 + k * 13.4, 4, 0, 7); c.arc(266, -138 + k * 13.4, 4, 0, 7); c.fill(); }
    c.strokeStyle = C.brassD; c.lineWidth = 3; rr(202, -132, 52, 68, 3); c.stroke(); disc(228, -98, 14, C.brassD);
    c.strokeStyle = rgba(C.ink, 0.5); c.lineWidth = 3; c.beginPath(); c.arc(132, -96, 44, 0, 7); c.stroke(); c.beginPath(); c.arc(132, -96, 32, 0, 7); c.stroke();
    for (let k = 0; k < 4; k++) { c.beginPath(); for (let xx = -70; xx <= 84; xx += 6) { const yy = -120 + k * 16 + Math.sin(xx * 0.09) * 4; if (xx === -70) c.moveTo(xx, yy); else c.lineTo(xx, yy); } c.stroke(); }
    if (!g) {   // the address, typed
      line(K.R.to2, -244, 34, 50, t, { fam: 'Elite', w: 400, mode: 'type', align: 'left', flat: 1 });
      line(K.R.from2, -244, 104, 46, t, { fam: 'Elite', w: 400, mode: 'type', align: 'left', flat: 1, keep: 1 });
    }
    c.restore();
  }
}
function bell(x, y, s, t, o = {}) {   // a brass doorbell: plate, groove, button
  if (s <= 0.01) return;
  c.save(); c.translate(x, y); c.scale(s, s);
  if (o.glow > 0.01) { const g = c.createRadialGradient(0, 0, 30, 0, 0, 340); g.addColorStop(0, rgba(C.brassL, 0.4 * o.glow * (0.9 + 0.1 * Math.sin(t * 3.1)))); g.addColorStop(1, rgba(C.brassL, 0)); c.fillStyle = g; c.fillRect(-340, -340, 680, 680); }
  shadow(true, 0.45, 'rgba(0,0,0,0.6)'); disc(0, 0, 96, C.brassD); shadow(false);
  const g2 = c.createLinearGradient(-80, -80, 80, 80); g2.addColorStop(0, C.brassL); g2.addColorStop(0.5, C.brass); g2.addColorStop(1, C.brassD);
  c.fillStyle = g2; c.beginPath(); c.arc(0, 0, 91, 0, 7); c.fill();
  ring(0, 0, 68, 'rgba(60,35,0,0.45)', 6); ring(0, 0, 72, 'rgba(255,240,200,0.4)', 2);
  for (const sx of [-80, 80]) { disc(sx, 0, 5.5, C.brassD); c.strokeStyle = 'rgba(60,35,0,0.6)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(sx - 3.5, -2); c.lineTo(sx + 3.5, 2); c.stroke(); }
  const pr = 1 - 0.09 * (o.press || 0), lit = o.glow > 0.5;
  disc(0, 4, 57 * pr, 'rgba(0,0,0,0.4)');
  const g3 = c.createRadialGradient(-16, -18, 4, 0, 0, 62); g3.addColorStop(0, lit ? '#fffbe9' : '#fbf1d8'); g3.addColorStop(1, lit ? C.brassL : '#cdbd97');
  c.fillStyle = g3; c.beginPath(); c.arc(0, 0, 54 * pr, 0, 7); c.fill();
  c.restore();
}
function pulses(x, y, t, times, col = C.brassL) { for (const tm of times) { const p = P(t, tm, 0.95); if (p > 0 && p < 1) ring(x, y, 100 + 210 * E.out(p), col, 7 * (1 - p) + 1, (1 - p) * 0.85); } }
function star5(x, y, R, o = {}) {
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.beginPath();
  for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k & 1 ? R * 0.46 : R; if (k) c.lineTo(Math.cos(a) * r, Math.sin(a) * r); else c.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  c.closePath(); if (o.fill) { c.fillStyle = o.fill; c.fill(); } if (o.stroke) { c.strokeStyle = o.stroke; c.lineWidth = o.lw || 3; c.lineJoin = 'round'; c.stroke(); } c.restore();
}
function check(x, y, s, col, p) { if (p <= 0) return; c.save(); c.strokeStyle = col; c.lineWidth = s * 0.42; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(x - s, y); c.lineTo(x - s * 0.3, y + s * 0.7 * Math.min(1, p * 2)); if (p > 0.5) c.lineTo(x - s * 0.3 + s * 1.3 * (p - 0.5) * 2, y + s * 0.7 - s * 1.5 * (p - 0.5) * 2); c.stroke(); c.restore(); }
function bubble(x, y, w, h, col, side, p, bars = 2, barCol = 'rgba(255,255,255,0.8)') {   // x, y: top left; the tail is on side -1 left, 1 right
  if (p <= 0) return;
  c.save(); c.translate(x + (side < 0 ? 0 : w), y + h); c.scale(p, p); c.translate(-(side < 0 ? 0 : w), -h);
  c.fillStyle = col; rr(0, 0, w, h, 18); c.fill();
  c.beginPath(); if (side < 0) { c.moveTo(14, h - 4); c.lineTo(4, h + 14); c.lineTo(34, h - 2); } else { c.moveTo(w - 14, h - 4); c.lineTo(w - 4, h + 14); c.lineTo(w - 34, h - 2); } c.closePath(); c.fill();
  c.fillStyle = barCol; for (let k = 0; k < bars; k++) { rr(18, 16 + k * 16, (w - 36) * (k === bars - 1 && bars > 1 ? 0.62 : 1), 8, 4); c.fill(); }
  c.restore();
}

// ------------------------------------------------------------------ the beats. lea: on the leather, rub: on the rubber, gap: inside the open seam, top: over both
const B = [];
// 0 the hook: the whole sentence as a finished poster on frame 0; it dims to a ghost and is branded in word by word
B[0] = {
  lea(t, sy) {
    c.save(); if (leave(t, K.b[1], 1)) { const g = lerp(1, 0.3, E.inOut(P(t, 0.17, 0.26)));
      c.translate(0, (sy - 860) * 0.5);   // the block stays in the middle of the leather while the seam is low
      line(K.R.in0, CX, 356, 42, t, { fam: 'Elite', w: 400, mode: 'burn', ghost: g, keep: 1 });
      line(K.R.n100, CX, 622, 330, t, { mode: 'burn', ghost: g, punch: 1 });
      line(K.R.pairs, CX, 706, FIT.pairs, t, { w: 'italic 800', mode: 'burn', ghost: g });
      line(K.R.mail, CX, 778, 46, t, { fam: 'Elite', w: 400, mode: 'burn', ghost: g, keep: 1 });
    } c.restore();
  },
  rub(t, sy) {
    c.save(); if (leave(t, K.b[1], -1)) { const g = 1 - P(t, 0.15, 0.22);
      line(K.R.n90, CX, sy + 268, 300, t, { on: 'rub', col: C.brass, mode: 'burn', ghost: g, punch: 1 });
      line(K.R.came0, CX, sy + 372, 86, t, { on: 'rub', w: 'italic 800', mode: 'burn', ghost: g, keep: 1 });
    } c.restore();
  },
};
// 1 the name, and wet feet that drip
B[1] = {
  lea(t) {
    c.save(); if (leave(t, K.b[2], 1)) {
      line(K.R.his, CX, 376, 44, t, { fam: 'Elite', w: 400, mode: 'type' });
      line(K.R.leon, CX, 540, FIT.name, t, {}); line(K.R.leonwood, CX, 696, FIT.name, t, {}); line(K.R.bean, CX, 852, FIT.name, t, { keep: 1 });
    } c.restore();
  },
  rub(t, sy) {
    c.save(); if (leave(t, K.b[2], -1)) {
      line(K.R.and1, CX, sy + 82, 42, t, { fam: 'Elite', w: 400, mode: 'type', on: 'rub' });
      const px = 136, y = sy + 222, tot = lineW(K.R.wet, px, { w: 'italic 800', keep: 1 }), x0 = CX - tot / 2;
      c.save(); c.translate(0, Math.sin(t * 2.2) * 2.5); line(K.R.wet, CX, y, px, t, { on: 'rub', w: 'italic 800', keep: 1 }); c.restore();
      // drops gather under the letters, fall, and ring where they land
      for (let i = 0; i < 7; i++) {
        const dx = x0 + tot * (0.07 + 0.86 * i / 6), t0 = (i < 3 ? K.wet : K.feet) + 0.3 + i * 0.13, d = t - t0; if (d < 0) continue;
        const ph = d % 1.45, yl = 1548 + (i % 3) * 22;
        c.fillStyle = rgba(C.cream, 0.9);
        if (ph < 0.55) { const r0 = 8 * E.out(ph / 0.55); c.beginPath(); c.ellipse(dx, y + 10 + r0, r0 * 0.8, r0 * 1.15, 0, 0, 7); c.fill(); }
        else if (ph < 1.02) { const yy = Math.min(yl, y + 20 + 0.5 * 2900 * (ph - 0.55) ** 2); if (yy < yl) { c.beginPath(); c.ellipse(dx, yy, 6, 11, 0, 0, 7); c.fill(); } }
        const hit = 0.55 + Math.sqrt((yl - y - 20) / 1450), rp = (ph - hit) / 0.42;
        if (rp > 0 && rp < 1) { c.save(); c.strokeStyle = rgba(C.cream, 0.7 * (1 - rp)); c.lineWidth = 3; c.beginPath(); c.ellipse(dx, yl, 12 + 62 * E.out(rp), 3 + 15 * E.out(rp), 0, 0, 7); c.stroke(); c.restore(); }
      }
    } c.restore();
  },
};
// 2 the offer in the mail, and the promise as a seal
B[2] = {
  lea(t) {
    c.save(); if (leave(t, K.b[3], 1)) {
      line(K.R.he2, CX, 384, FIT.he2, t, {});
      envelope(t);
      line(K.R.with2, CX, 462, 46, t, { fam: 'Elite', w: 400, mode: 'type', keep: 1 });
      const ws = K.R.or2, cuts = [2, 7, 13, 18]; let pb = 0, prev = 0;
      ws.forEach((w, i) => { pb += (cuts[i] - prev) / 18 * P(t, w.start - 0.05, 0.24); prev = cuts[i]; });
      seal(CX, 738, 236, t, K.promise2 - 0.02, { top: P(t, K.satisfaction - 0.05, 0.5), bot: pb });
    } c.restore();
  },
  rub(t, sy) {
    c.save(); if (leave(t, K.b[3], -1)) {
      line(K.R.sat, CX, sy + 96, 82, t, { on: 'rub', w: 'italic 800', keep: 1 });
      line(K.R.or2, CX, sy + 164, 44, t, { fam: 'Elite', w: 400, mode: 'type', on: 'rub', keep: 1 });
    } c.restore();
  },
};
// 3 the word itself straddles the seam, and the seam opens
// a word set across the seam, over the stitching: its upper half belongs to the leather and its lower half to the rubber
function straddle(ws, t, sy, up, dn, px, te, o = {}) {
  for (const on of ['lea', 'rub']) {
    c.save(); c.beginPath(); if (on === 'lea') c.rect(-40, -40, 1160, sy - up + 40); else c.rect(-40, sy + dn, 1160, 2000); c.clip();
    c.translate(0, on === 'lea' ? -up : dn);
    if (leave(t, te, on === 'lea' ? 1 : -1)) line(ws, CX, sy + px * (o.k ?? 0.2), px, t, { on, w: 'italic 800', ...o });
    c.restore();
  }
}
B[3] = {
  lea(t, sy) {
    c.save(); if (leave(t, K.b[4], 1)) {
      line(K.R.then, CX, 478, 46, t, { fam: 'Elite', w: 400, mode: 'type' });
      line(K.R.tops, CX, 648, FIT.tops, t, {});
    } c.restore();
  },
  rub(t, sy) {
    c.save(); if (leave(t, K.b[4], -1)) {
      line(K.R.from3, CX, sy + 156, 44, t, { fam: 'Elite', w: 400, mode: 'type', on: 'rub' });
      line(K.R.soles, CX, sy + 270, FIT.tops, t, { on: 'rub', keep: 1 });
    } c.restore();
  },
  top(t, sy, up, dn) { straddle(K.R.came3, t, sy, up, dn, FIT.came3, K.b[4]); },
};
// 4 the promise kept in the open seam, then the boot fixed: the seam closes and is sewn
B[4] = {
  lea(t, sy) {
    c.save(); if (leave(t, K.b[5], 1)) {
      line(K.R.kept, CX, 520, 124, t, { cap: 1 });
      line(K.R.prom4, CX, 660, FIT.prom4, t, { keep: 1 });
    } c.restore();
  },
  gap(t, sy, up, dn) {
    const cy = sy + (dn - up) / 2, a = P(t, K.refunded - 0.12, 0.2); if (a <= 0) return;
    const v = 90 * E.inOut(P(t, K.refunded, K.one4 + 0.3 - K.refunded)), ones = v % 10, tens = Math.floor(v / 10) + smooth(9, 10, ones);
    const mov = v > 0.5 && v < 89.5 ? 0.5 : 0;
    odoDigit(196, cy + 46, tens, 132, C.brass, { fam: 'Play', weight: 800, a, blur: mov, w: 76, blank0: true });
    odoDigit(276, cy + 46, ones, 132, C.brass, { fam: 'Play', weight: 800, a, blur: mov, w: 76 });
    line(K.R.ref, 346, cy - 12, 46, t, { fam: 'Elite', w: 400, mode: 'type', on: 'rub', align: 'left' });
    line(K.R.every, 346, cy + 56, 66, t, { on: 'rub', col: C.brass, w: 'italic 800', align: 'left', keep: 1 });
  },
  rub(t, sy) {
    c.save(); if (leave(t, K.b[5], -1)) {
      line(K.R.borrowed, CX, sy + 132, 46, t, { fam: 'Elite', w: 400, mode: 'type', on: 'rub', keep: 1 });
    } c.restore();
  },
  top(t, sy, up, dn) { straddle(K.R.fixed, t, sy, up, dn, FIT.fixed, K.b[5], { keep: 1, k: 0.24 }); },
};
// 5 the doorbell on the seam: customers at all hours, the answer, then day on the leather and night on the rubber
B[5] = {
  lea(t) {
    c.save(); if (leave(t, K.bean5 - 0.02, 1)) {
      line(K.R.cust, CX, 480, FIT.cust, t, {}); line(K.R.came5, CX, 598, 104, t, { w: 'italic 800', keep: 1 });
      line(K.R.atall, CX, 678, 50, t, { fam: 'Elite', w: 400, mode: 'type', keep: 1 });
    } c.restore();
    c.save(); if (leave(t, K.that5 - 0.02, 1)) {
      line(K.R.bean5.slice(0, 2), CX, 500, FIT.bean5, t, {}); line(K.R.bean5.slice(2), CX, 626, FIT.bean5, t, { w: 'italic 800' });
    } c.restore();
    const da = E.out(P(t, K.day5 - 0.1, 0.5));
    if (da > 0) { const g = c.createRadialGradient(CX, 180, 40, CX, 180, 900); g.addColorStop(0, rgba('#fff2c4', 0.3 * da)); g.addColorStop(1, rgba('#fff2c4', 0)); c.fillStyle = g; c.fillRect(-40, -40, 1160, 1300); }
    c.save(); if (leave(t, K.b[6], 1)) {
      line(K.R.that.slice(0, 2), CX, 400, FIT.that, t, { cap: 1 }); line(K.R.that.slice(2), CX, 400 + FIT.that * 1.14, FIT.that, t, {});
      line(K.R.day, CX, 742, 210, t, {});
    } c.restore();
  },
  rub(t, sy) {
    const na = E.out(P(t, K.night5 - 0.1, 0.5)) * (1 - P(t, K.b[6] - 0.3, 0.3));
    if (na > 0) {
      c.fillStyle = `rgba(4,6,14,${0.34 * na})`; c.fillRect(-40, sy, 1160, 1100);
      const r = rng(55); for (let i = 0; i < 22; i++) { const x = 60 + r() * 960, y = sy + 150 + r() * 820, ph = r() * 6; disc(x, y, 2.2 + r() * 2.2, C.cream, na * (0.35 + 0.4 * (0.5 + 0.5 * Math.sin(t * 2.3 + ph)))); }
    }
    c.save(); if (leave(t, K.that5 - 0.02, -1)) line(K.R.door, CX, sy + 262, FIT.door, t, { on: 'rub', keep: 1 }); c.restore();
    c.save(); if (leave(t, K.b[6], -1)) {
      line(K.R.and5, CX, sy + 150, 44, t, { fam: 'Elite', w: 400, mode: 'type', on: 'rub' });
      line(K.R.night, CX, sy + 336, 210, t, { on: 'rub', keep: 1 });
    } c.restore();
  },
  top(t, sy) {
    const s = sp(t, K.b[5] - 0.12, 2.4, 0.55) * (1 - E.in(P(t, K.b[6] - 0.36, 0.26))); if (s <= 0.01) return;
    const lit = E.out(P(t, K.answered, 0.25)), press = P(t, K.answered - 0.04, 0.08) * (1 - P(t, K.answered + 0.12, 0.18));
    // twelve hour marks and a hand that goes once round: at all hours
    const ha = P(t, K.all5 - 0.05, 0.3) * (1 - P(t, K.bean5 - 0.3, 0.25));
    if (ha > 0) {
      c.save(); c.translate(CX, sy); c.lineCap = 'round';
      for (let k = 0; k < 12; k++) { const a = -Math.PI / 2 + k * Math.PI / 6, p = P(t, K.all5 + k * 0.035, 0.15) * ha; if (p <= 0) continue; c.strokeStyle = Math.sin(a) < -0.05 ? rgba(C.ink, 0.9 * p) : rgba(C.cream, 0.95 * p); c.lineWidth = k % 3 ? 5 : 8; c.beginPath(); c.moveTo(Math.cos(a) * 128, Math.sin(a) * 128); c.lineTo(Math.cos(a) * (k % 3 ? 150 : 158), Math.sin(a) * (k % 3 ? 150 : 158)); c.stroke(); }
      const hp = E.inOut(P(t, K.hours5 - 0.05, 0.85)), an = -Math.PI / 2 + hp * Math.PI * 2;
      c.strokeStyle = rgba(C.brassL, ha); c.lineWidth = 7; c.beginPath(); c.moveTo(Math.cos(an) * 104, Math.sin(an) * 104); c.lineTo(Math.cos(an) * 150, Math.sin(an) * 150); c.stroke();
      c.restore();
    }
    pulses(CX, sy, t, [K.came5, K.all5 + 0.02, K.doorbell, K.doorbell + 0.3]);
    bell(CX, sy, s * (1 + 0.05 * dsin(t - K.doorbell, 24, 6)), t, { glow: lit, press });
  },
};
// 6 the lesson, with the seal under it
B[6] = {
  lea(t) {
    c.save(); if (leave(t, K.b[7], 1)) {
      line(K.R.lesson, CX, 372, 46, t, { fam: 'Elite', w: 400, mode: 'type', keep: 1, cap: 1 });
      line(K.R.keep, CX, 508, 124, t, { cap: 1 }); line(K.R.prom6, CX, 634, 124, t, { keep: 1 });
      line(K.R.even, CX, 718, FIT.even, t, { w: 'italic 800', keep: 1 });
      seal(CX, 856, 102, t, K.promise6 + 0.3);
    } c.restore();
  },
  rub(t, sy) {
    c.save(); if (leave(t, K.b[7], -1)) {
      line(K.R.people, CX, sy + 112, 112, t, { on: 'rub', cap: 1 }); line(K.R.remember, CX, sy + 226, 112, t, { on: 'rub', keep: 1 });
    } c.restore();
  },
};
// 7 the same boot in Busier's navy: the question, then one stitched row for each feature the narration names, then the mark
function vBooking(t, y0) {
  const p = sp(t, K.online - 0.06); if (p <= 0.001) return;
  const closed = [0, 3, 8, 11], opens = [1, 2, 4, 5, 6, 7, 9, 10];
  c.save(); c.translate(725, y0 + 172); c.scale(0.6 + 0.4 * p, 0.6 + 0.4 * p); c.globalAlpha *= clamp(p * 2.5);
  shadow(true, 0.4, 'rgba(0,0,0,0.5)'); rr(-115, -78, 230, 156, 20); c.fillStyle = C.night3; c.fill(); shadow(false); c.strokeStyle = C.nline; c.lineWidth = 3; c.stroke();
  for (let d = 0; d < 4; d++) { rr(-99 + d * 52, -62, 42, 8, 4); c.fillStyle = rgba(C.blue2, 0.5); c.fill(); }
  for (let r = 0; r < 3; r++) for (let k = 0; k < 4; k++) {
    const i = r * 4 + k, x = -99 + k * 52, y = -42 + r * 38;
    rr(x, y, 42, 30, 8);
    if (closed.includes(i)) { c.strokeStyle = rgba(C.blue2, 0.2); c.lineWidth = 2; c.stroke(); continue; }
    const picked = i === 6 ? E.out(P(t, K.booking - 0.05, 0.25)) : 0;
    c.fillStyle = mix('#3a5088', C.blue, picked); c.fill();
    const f = P(t, lerp(K.real, K.times + 0.2, opens.indexOf(i) / 7), 0.55); if (f > 0 && f < 1) { rr(x - 3, y - 3, 48, 36, 10); c.strokeStyle = rgba(C.blue2, 1 - f); c.lineWidth = 3; c.stroke(); }
    if (picked > 0.5) check(x + 22, y + 12, 8, '#ffffff', P(t, K.booking + 0.1, 0.22));
  }
  c.restore();
  const b = E.outBack(P(t, K.booking + 0.1, 0.34)); if (b > 0) { c.save(); c.translate(764, y0 + 86); c.rotate(0.05); c.scale(b, b); shadow(true, 0.3, 'rgba(0,0,0,0.5)'); rr(-74, -25, 148, 50, 25); c.fillStyle = C.blue; c.fill(); shadow(false); txt('Booked', 0, 11, 32, { w: 700, col: '#ffffff' }); c.restore(); }
}
function vChat(t, y0) {
  bubble(610, y0 + 98, 160, 52, C.night3, -1, E.outBack(P(t, K.chat - 0.06, 0.32)), 2, rgba(C.cream, 0.75));
  const tp = E.outBack(P(t, K.that7 - 0.05, 0.3)), ans = P(t, K.answers7 - 0.04, 0.2);
  if (tp > 0) {
    if (ans <= 0) { bubble(724, y0 + 168, 114, 54, C.blue, 1, tp, 0); for (let k = 0; k < 3; k++) disc(757 + k * 24, y0 + 195 - Math.max(0, Math.sin(t * 9 - k * 0.9)) * 7, 6.5, '#ffffff', tp); }
    else bubble(650, y0 + 168, 188, 70, C.blue, 1, 0.9 + 0.1 * E.outBack(ans), 3);
  }
  // the sun on "day" gives way to the moon on "night": the reply is there either way
  const dp = E.outBack(P(t, K.day7 - 0.05, 0.3)), np = E.out(P(t, K.night7 - 0.05, 0.3));
  if (dp > 0) {
    c.save(); c.translate(808, y0 + 124 + Math.sin(t * 1.6) * 2);
    if (np < 1) { c.save(); c.globalAlpha *= 1 - np; disc(0, 0, 15 * dp, C.brassL); c.strokeStyle = C.brassL; c.lineWidth = 3.4; c.lineCap = 'round'; for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4 + t * 0.6; c.beginPath(); c.moveTo(Math.cos(a) * 21, Math.sin(a) * 21); c.lineTo(Math.cos(a) * 28 * dp, Math.sin(a) * 28 * dp); c.stroke(); } c.restore(); }
    if (np > 0) { c.globalAlpha *= np; c.fillStyle = C.cream; c.beginPath(); c.arc(0, 0, 18, 0.5, Math.PI * 2 - 1.1); c.arc(8, -7, 15, Math.PI * 2 - 1.5, 0.9, true); c.closePath(); c.fill(); disc(-28, -14, 2.4, C.cream, 0.6 + 0.4 * Math.sin(t * 4)); disc(24, 18, 2, C.cream, 0.6 + 0.4 * Math.sin(t * 3 + 2)); }
    c.restore();
  }
}
function vReview(t, y0) {
  const p = sp(t, K.review - 0.06, 2.2, 0.6); if (p <= 0.001) return;
  c.save(); c.translate(lerp(-200, 0, Math.min(1, p)), 0); c.globalAlpha *= clamp(p * 2.5);
  shadow(true, 0.4, 'rgba(0,0,0,0.5)'); rr(610, y0 + 100, 230, 78, 18); c.fillStyle = C.night3; c.fill(); shadow(false); c.strokeStyle = C.nline; c.lineWidth = 3; c.stroke();
  for (let k = 0; k < 5; k++) {
    const pk = E.outBack(P(t, K.review + 0.12 + k * 0.07, 0.25)), sh = P(t, lerp(K.say, K.you7 + 0.2, k / 4), 0.5);
    if (pk > 0) star5(642 + k * 41.5, y0 + 140, 15 * pk * (1 + 0.22 * (sh > 0 && sh < 1 ? Math.sin(sh * Math.PI) : 0)), { stroke: sh > 0 && sh < 1 ? '#ffffff' : C.blue2, lw: 3 });
  }
  c.restore();
  bubble(702, y0 + 194, 138, 52, C.cream, 1, E.outBack(P(t, K.say - 0.05, 0.32)), 2, rgba(C.night, 0.7));
}
const ROW = [426, 700, 990];
const rowsOut = (t) => E.in(P(t, K.url - 0.34, 0.3));
B[7] = {
  lea(t) {
    c.save(); if (leave(t, K.for7 - 0.02, 1)) {
      line(K.R.who, CX, 506, FIT.who, t, { col: C.cream, on: 'rub' }); line(K.R.yourdoor, CX, 628, FIT.who, t, { col: C.cream, on: 'rub' });
      line(K.R.atall7, CX, 748, 96, t, { col: C.brassL, on: 'rub', w: 'italic 800', keep: 1 });
    } c.restore();
    const o = rowsOut(t); if (o >= 1 || t < K.for7 - 0.1) return;
    c.save(); c.globalAlpha *= 1 - o; c.translate(0, o * 60);
    const I = (ws, x, y, px, w, col, oo = {}) => line(ws, x, y, px, t, { fam: 'Inst', w, col, on: 'rub', flat: 1, gap: 0.27, ...oo });
    const sub = rgba(C.cream, 0.86);
    const ho = E.in(P(t, K.online - 0.5, 0.22)), hd = E.out(P(t, K.online - 0.28, 0.26));   // the big headline leaves upward, then the header of the list comes in
    if (ho < 1) { c.save(); c.globalAlpha *= 1 - ho; c.translate(0, -ho * 150);
      I(K.R.fora, CX, 470, 58, 500, C.blue2, { keep: 1, cap: 1 }); I(K.R.sys.slice(0, 2), CX, 600, FIT.big, 700, C.cream); I(K.R.sys.slice(2), CX, 600 + FIT.big * 1.12, FIT.big, 700, C.cream, { keep: 1 });
      c.restore(); }
    if (hd > 0) { c.save(); c.globalAlpha *= hd; c.translate(0, (1 - hd) * 60);
      c.textBaseline = 'alphabetic'; txt(shown(K.R.fora, { keep: 1, cap: 1 }).join(' '), CX, 330, 40, { w: 500, col: C.blue2 }); txt(shown(K.R.sys, { keep: 1 }).join(' '), CX, 396, FIT.sys, { w: 700, col: C.cream });
      c.restore(); }
    I(K.R.f1, 126, ROW[0] + 72, FIT.f, 700, C.cream, { align: 'left', cap: 1 }); I(K.R.f1b, 126, ROW[0] + 130, 44, 500, sub, { align: 'left' }); I(K.R.f1c, 126, ROW[0] + 182, 44, 500, sub, { align: 'left', keep: 1 });
    vBooking(t, ROW[0]);
    stitchRow(694, t, K.a7chat - 0.35, C.blue2, 0.85);
    I(K.R.f2, 126, ROW[1] + 72, FIT.f, 700, C.cream, { align: 'left', cap: 1 }); I(K.R.f2b, 126, ROW[1] + 130, 44, 500, sub, { align: 'left', keep: 1 });
    vChat(t, ROW[1]);
    c.restore();
  },
  rub(t) {
    const o = rowsOut(t); if (o >= 1 || t < K.review - 0.2) return;
    c.save(); c.globalAlpha *= 1 - o; c.translate(0, -o * 60);
    const I = (ws, x, y, px, w, col, oo = {}) => line(ws, x, y, px, t, { fam: 'Inst', w, col, on: 'rub', flat: 1, gap: 0.27, ...oo });
    const sub = rgba(C.cream, 0.86);
    I(K.R.f3, 126, ROW[2] + 72, FIT.f, 700, C.cream, { align: 'left', cap: 1, keep: 1 }); I(K.R.f3b, 126, ROW[2] + 130, 44, 500, sub, { align: 'left', cap: 1 }); I(K.R.f3c, 126, ROW[2] + 182, 44, 500, sub, { align: 'left', keep: 1 });
    vReview(t, ROW[2]);
    c.restore();
  },
  top(t, sy) {
    const s = sp(t, K.b[7] - 0.05, 2.4, 0.55) * (1 - E.in(P(t, K.for7 - 0.3, 0.26))); if (s <= 0.01) return;
    pulses(CX, sy, t, [K.door7, K.hours7], C.brassL);
    bell(CX, sy, s, t, { glow: 1 });
  },
};

// ------------------------------------------------------------------ the Busier mark
let LK = null;
function layoutLockup() {
  const D = 200, st = D * 0.18, Rc = (D - st) / 2;
  let wp = 146, ww = tw('Busier', wp, 600, 'Inst');
  while (D + 34 + ww > 660) { wp -= 2; ww = tw('Busier', wp, 600, 'Inst'); }
  const total = D + 34 + ww, left = CX - total / 2;
  LK = { D, st, Rc, wp, ww, mx: left + D / 2, my: 720, wx: left + D + 34 };
  LK.nx = LK.mx + Rc * Math.cos(-Math.PI / 4); LK.ny = LK.my + Rc * Math.sin(-Math.PI / 4); LK.nr = st * 0.62;
}
function lockup(t) {
  const rp = E.inOut(P(t, K.url - 0.04, 0.4));
  if (rp <= 0) return;
  const fl = Math.sin(t * 1.3) * 3, my = LK.my + fl;
  const glow = c.createRadialGradient(LK.mx, my, 10, LK.mx, my, 340);
  glow.addColorStop(0, rgba(C.blue, (0.3 + 0.06 * Math.sin(t * 2)) * rp)); glow.addColorStop(1, rgba(C.blue, 0));
  c.fillStyle = glow; c.fillRect(LK.mx - 350, my - 350, 700, 700);
  const wp = E.outExpo(P(t, K.url + 0.18, 0.62));
  if (wp > 0) { c.save(); c.beginPath(); c.rect(LK.mx + LK.D / 2 - 6, 0, 1080, 1920); c.clip(); txt('Busier', lerp(LK.mx - LK.ww * 0.5, LK.wx, wp), my + LK.wp * 0.35, LK.wp, { w: 600, col: C.cream, align: 'left' }); c.restore(); }
  c.save(); c.strokeStyle = C.blue; c.lineWidth = LK.st; c.lineCap = rp < 1 ? 'round' : 'butt';
  c.beginPath(); if (rp >= 0.999) c.arc(LK.mx, my, LK.Rc, 0, Math.PI * 2); else c.arc(LK.mx, my, LK.Rc, -Math.PI / 4, -Math.PI / 4 + Math.PI * 2 * rp); c.stroke(); c.restore();
  if (rp >= 1) { const ha = t * 1.1; c.save(); c.strokeStyle = rgba(C.blue2, 0.35); c.lineWidth = LK.st * 0.34; c.lineCap = 'round'; c.beginPath(); c.arc(LK.mx, my, LK.Rc, ha, ha + 0.6); c.stroke(); c.restore(); }
  const nt = E.outBack(P(t, K.url + 0.1, 0.35));
  if (nt > 0) {
    const nx = LK.nx, ny = LK.ny + fl;
    for (let k = 0; k < 3; k++) { const tp = K.url + 0.8 + k * 1.5, p = P(t, tp, 1.1); if (p > 0 && p < 1) ring(nx, ny, LK.nr + p * 60, C.blue2, 4 * (1 - p), 1 - p); }
    disc(nx, ny, LK.nr * nt, C.blue2);
  }
  const ta = E.out(P(t, K.url + 0.45, 0.5)), ua = E.out(P(t, K.url + 0.62, 0.5));
  if (ta > 0) txt('More booked customers.', CX, my + 190 + (1 - ta) * 30, 50, { w: 500, col: C.cream, a: ta * 0.94 });
  if (ua > 0) txt('busier.ca', CX, my + 262 + (1 - ua) * 30, 50, { w: 600, col: C.blue2, a: ua });
}

// ------------------------------------------------------------------ the frame
const GRAIN = [];
function makeGrain() {
  for (let g = 0; g < 4; g++) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const x = cv.getContext('2d'); const id = x.createImageData(256, 256); const r = rng(91 + g);
    for (let p = 0; p < id.data.length; p += 4) { const v = r() < 0.5 ? 0 : 255; id.data[p] = id.data[p + 1] = id.data[p + 2] = v; id.data[p + 3] = Math.floor(r() * 15); }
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
const live = (k, t) => (k === 0 || t >= K.b[k] - 0.15) && t < (k < 7 ? K.b[k + 1] + 0.05 : 1e9);
function render(i, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; shadow(false);
  c.fillStyle = C.void; c.fillRect(0, 0, WIDTH, HEIGHT);
  const [dx, dy] = shake(t);
  c.setTransform(S0, 0, 0, S0, S0 * dx, S0 * dy); setSC(S0);
  const sy = seamY(t), g = gapAt(t), up = g * GUP, dn = g * GDN, nt = nightAt(t);
  // inside the open seam
  if (up + dn > 0.5) {
    c.save(); c.beginPath(); c.rect(-40, sy - up, 1160, up + dn); c.clip();
    const gg = c.createLinearGradient(0, sy - up, 0, sy + dn); gg.addColorStop(0, '#060403'); gg.addColorStop(0.5, '#1c130d'); gg.addColorStop(1, '#0d0806'); c.fillStyle = gg; c.fillRect(-40, sy - up, 1160, up + dn);
    c.globalAlpha = clamp((up + dn) / (GUP + GDN));
    for (let k = 0; k < 8; k++) if (B[k].gap && live(k, t)) B[k].gap(t, sy, up, dn);
    c.restore();
  }
  // the rubber sole
  c.save(); c.beginPath(); c.rect(-40, sy + dn, 1160, 2000); c.clip();
  if (nt < 1) c.drawImage(RUB, -40, sy + dn, 1160, 2000);
  if (nt > 0) { c.globalAlpha = nt; c.drawImage(RUBN, -40, sy + dn, 1160, 2000); c.globalAlpha = 1; }
  const base = mix(C.rub, C.night2, nt), wg = c.createLinearGradient(0, sy + dn, 0, sy + dn + 120);   // the smooth band of rubber under the seam
  wg.addColorStop(0, base); wg.addColorStop(1, mix(C.rub, C.night2, nt).replace('rgb', 'rgba').replace(')', ',0)')); c.fillStyle = wg; c.fillRect(-40, sy + dn, 1160, 120);
  const sx = 300 + Math.sin(t * 0.21) * 260, sg = c.createRadialGradient(sx, 1640, 20, sx, 1640, 520);                 // a slow sheen low on the sole
  sg.addColorStop(0, 'rgba(255,255,255,0.07)'); sg.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = sg; c.fillRect(-40, 1100, 1160, 900);
  c.translate(0, dn);
  for (let k = 0; k < 8; k++) if (B[k].rub && live(k, t)) B[k].rub(t, sy);
  c.restore();
  // the leather upper
  c.save(); c.beginPath(); c.rect(-40, -40, 1160, sy - up + 40); c.clip();
  if (nt < 1) c.drawImage(LEA, -40, -40 - up, 1160, 2000);
  if (nt > 0) { c.globalAlpha = nt; c.drawImage(LEAN, -40, -40 - up, 1160, 2000); c.globalAlpha = 1; }
  const lx = ((t * 85) % 2600) - 700;   // a soft band of light that crosses the leather
  c.save(); c.translate(lx, 0); c.transform(1, 0, -0.45, 1, 0, 0); const lg = c.createLinearGradient(0, 0, 420, 0); lg.addColorStop(0, 'rgba(255,240,205,0)'); lg.addColorStop(0.5, `rgba(255,240,205,${0.1 * (1 - nt * 0.5)})`); lg.addColorStop(1, 'rgba(255,240,205,0)'); c.fillStyle = lg; c.fillRect(0, -60, 420, 2100); c.restore();
  c.translate(0, -up);
  for (let k = 0; k < 8; k++) if (B[k].lea && live(k, t)) B[k].lea(t, sy);
  c.restore();
  seam(t, sy, up, dn, nt);
  for (let k = 0; k < 8; k++) if (B[k].top && live(k, t)) B[k].top(t, sy, up, dn);
  lockup(t);
  c.setTransform(S0, 0, 0, S0, 0, 0);
  const v = c.createRadialGradient(540, 860, 520, 540, 860, 1280); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.3)'); c.fillStyle = v; c.fillRect(0, 0, 1080, 1920);
  grain(i);
}

async function init() {
  const F = '/harness/node_modules/@fontsource';
  const fonts = [
    new FontFace('Inst', 'url(/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2)', { weight: '400 700' }),
    new FontFace('Play', `url(${F}/playfair-display/files/playfair-display-latin-800-normal.woff2)`, { weight: '800', style: 'normal' }),
    new FontFace('Play', `url(${F}/playfair-display/files/playfair-display-latin-800-italic.woff2)`, { weight: '800', style: 'italic' }),
    new FontFace('Elite', `url(${F}/special-elite/files/special-elite-latin-400-normal.woff2)`, { weight: '400' }),
  ];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await document.fonts.ready;
  TL = await (await fetch('../timeline.json')).json();
  K = buildKeys(TL);
  const R = K.R;
  SEAM = [[0, 860], [0.18, 1210], [K.n90 - 0.3, 860], [K.b[1] - 0.3, 960], [K.b[2] - 0.3, 1060], [K.b[3] - 0.3, 880], [K.b[5] - 0.3, 900], [K.b[6] - 0.3, 1020], [K.b[7] - 0.3, 990], [K.url - 0.3, 1130]];
  FIT = {
    pairs: fit(R.pairs, 690, 66, { w: 'italic 800' }), name: Math.min(fit(R.leonwood, 700, 156), 156), he2: fit(R.he2, 690, 80),
    tops: Math.min(fit(R.tops, 690, 124), fit(R.soles, 690, 124, { keep: 1 })), came3: fit(R.came3, 700, 156, { w: 'italic 800' }),
    prom4: fit(R.prom4, 690, 124, { keep: 1 }), fixed: fit(R.fixed, 700, 140, { w: 'italic 800', keep: 1 }),
    cust: fit(R.cust, 690, 124), that: Math.min(fit(R.that.slice(0, 2), 690, 88), fit(R.that.slice(2), 690, 88)), bean5: fit(R.bean5.slice(0, 2), 690, 118), door: fit(R.door, 690, 116, { keep: 1 }), even: fit(R.even, 690, 60, { w: 'italic 800', keep: 1 }),
    who: Math.min(fit(R.who, 690, 112), fit(R.yourdoor, 690, 112)), sys: fit(R.sys, 690, 58, { fam: 'Inst', w: 700, keep: 1, gap: 0.27 }), big: Math.min(fit(R.sys.slice(0, 2), 690, 124, { fam: 'Inst', w: 700, gap: 0.27 }), fit(R.sys.slice(2), 690, 124, { fam: 'Inst', w: 700, keep: 1, gap: 0.27 })),
    f: Math.min(...[R.f1, R.f2, R.f3].map((ws) => fit(ws, 600, 56, { fam: 'Inst', w: 700, keep: 1, gap: 0.27 }))),
  };
  const hw3 = lineW(R.came3, FIT.came3, { w: 'italic 800' }) / 2 + 14, hw4 = lineW(R.fixed, FIT.fixed, { w: 'italic 800', keep: 1 }) / 2 + 14;
  HOLES = [{ x0: CX - hw3, x1: CX + hw3, t0: R.came3[0].start - 0.14, t1: K.b[4] - 0.36 }, { x0: CX - hw4, x1: CX + hw4, t0: R.fixed[0].start - 0.14, t1: K.b[5] - 0.36 }];
  makeGrain(); LEA = makeLeather(false); LEAN = makeLeather(true); RUB = makeRubber(false); RUBN = makeRubber(true); layoutLockup();
  IMPACTS.push({ t: K.n100, amp: 5 }, { t: K.n90, amp: 9 }, { t: K.promise2, amp: 10 }, { t: K.apart, amp: 12 }, { t: K.and4 + 0.24, amp: 6 }, { t: K.answered, amp: 4 }, { t: K.promise6 + 0.32, amp: 7 });
  window.KF = { width: WIDTH, height: HEIGHT, fps: 30, duration: TL.duration, canvas, marks: TL.beats.map((b, i) => ({ name: 'b' + i, t: b.start + 0.5 })), render: (i, t) => render(i, t) };
  render(0, 0);
  window.KF_READY = true;
}
init().catch((e) => { console.error('init failed', e && e.stack ? e.stack : e); document.body.setAttribute('data-error', String(e && e.message ? e.message : e)); });
