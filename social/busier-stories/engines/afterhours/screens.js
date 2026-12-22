// screens.js: the phone insert (a big readable phone held in a hand) and its screens.
// Screens draw in screen-local units (0..SW by 0..SH). Each reads its parameters (o) and its events through S
// (S.since(name) = seconds since the event, or -1 before it). Every word on a screen goes through text(), which
// throws on any word the narration does not say (plus the brief's allowed interface labels).
import {
  c, TAU, clamp, lerp, mix, rgba, shade, rr, fillRR, poly, circle, ellipse, line, vgrad, softShadow, glow,
  text, tw, bars, rng, wob, spring, E, FONT, L,
} from './core.js';

export const PH = { w: 480, h: 950, r: 66, bez: 16 };
export const SW = PH.w - PH.bez * 2, SH = PH.h - PH.bez * 2;
const UI = { bg: '#f7f5f0', ink: '#16192a', sub: '#6b6f80', line: '#e3e0d8', card: '#ffffff', blue: '#2f6bd8', green: '#23a26b', red: '#e0483d' };

// ------------------------------------------------------------------ icons (drawn, never imported)
export function icon(name, x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s / 40, s / 40);
  c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 4; c.lineCap = 'round'; c.lineJoin = 'round';
  if (name === 'phone') {
    c.beginPath(); c.moveTo(-12, -16); c.quadraticCurveTo(-18, -10, -14, 0); c.quadraticCurveTo(-6, 14, 8, 18); c.quadraticCurveTo(16, 20, 18, 12);
    c.lineTo(10, 6); c.lineTo(4, 10); c.quadraticCurveTo(-4, 6, -8, -4); c.lineTo(-4, -10); c.closePath(); c.fill();
  } else if (name === 'check') { c.lineWidth = 6; c.beginPath(); c.moveTo(-12, 0); c.lineTo(-3, 9); c.lineTo(14, -10); c.stroke(); }
  else if (name === 'pin') { c.beginPath(); c.arc(0, -6, 12, Math.PI * 0.85, Math.PI * 0.15); c.lineTo(0, 16); c.closePath(); c.fill(); circle(0, -6, 5, '#ffffff'); }
  else if (name === 'search') { c.lineWidth = 5; c.beginPath(); c.arc(-3, -3, 10, 0, TAU); c.stroke(); line(5, 5, 14, 14, col, 5); }
  else if (name === 'voicemail') { c.lineWidth = 5; c.beginPath(); c.arc(-10, 0, 8, 0, TAU); c.stroke(); c.beginPath(); c.arc(10, 0, 8, 0, TAU); c.stroke(); line(-10, 8, 10, 8, col, 5); }
  else if (name === 'mail') { c.lineWidth = 4; rr(-16, -11, 32, 22, 4); c.stroke(); c.beginPath(); c.moveTo(-15, -9); c.lineTo(0, 3); c.lineTo(15, -9); c.stroke(); }
  else if (name === 'cal') { c.lineWidth = 4; rr(-15, -12, 30, 28, 4); c.stroke(); line(-15, -3, 15, -3, col, 4); line(-8, -17, -8, -9, col, 4); line(8, -17, 8, -9, col, 4); }
  else if (name === 'scissors') { c.lineWidth = 4; c.beginPath(); c.arc(-8, 10, 6, 0, TAU); c.stroke(); c.beginPath(); c.arc(8, 10, 6, 0, TAU); c.stroke(); line(-4, 5, 10, -16, col, 4); line(4, 5, -10, -16, col, 4); }
  else if (name === 'wrench') { c.lineWidth = 7; line(-12, 12, 6, -6, col, 7); c.lineWidth = 5; c.beginPath(); c.arc(9, -9, 8, 2.6, 0.9 + TAU); c.stroke(); }
  else if (name === 'sandwich') { c.beginPath(); c.moveTo(-16, -2); c.quadraticCurveTo(0, -18, 16, -2); c.closePath(); c.fill(); fillRR(-17, 2, 34, 5, 2, col); fillRR(-16, 9, 32, 6, 3, col); }
  else if (name === 'moon') { c.beginPath(); c.arc(0, 0, 14, 0, TAU); c.fill(); c.globalCompositeOperation = 'destination-out'; c.beginPath(); c.arc(7, -6, 12, 0, TAU); c.fill(); c.globalCompositeOperation = 'source-over'; }
  else if (name === 'sun') { circle(0, 0, 8, col); for (let i = 0; i < 8; i++) { const a = (i / 8) * TAU; line(Math.cos(a) * 13, Math.sin(a) * 13, Math.cos(a) * 18, Math.sin(a) * 18, col, 3.5); } }
  else if (name === 'chat') { c.beginPath(); rr(-16, -14, 32, 22, 8); c.fill(); poly([-8, 6, -12, 16, 2, 7], col); }
  else if (name === 'bag') { fillRR(-13, -6, 26, 22, 4, col); c.lineWidth = 3.5; c.beginPath(); c.arc(0, -6, 7, Math.PI, 0); c.stroke(); }
  else if (name === 'up') { c.lineWidth = 5; c.beginPath(); c.moveTo(-10, 6); c.lineTo(0, -6); c.lineTo(10, 6); c.stroke(); }
  else if (name === 'bolt') { poly([4, -18, -10, 3, 0, 3, -4, 18, 10, -3, 0, -3], col); }
  else if (name === 'globe') { c.lineWidth = 3.5; c.beginPath(); c.arc(0, 0, 14, 0, TAU); c.stroke(); c.beginPath(); c.ellipse(0, 0, 6, 14, 0, 0, TAU); c.stroke(); line(-14, 0, 14, 0, col, 3); }
  else if (name === 'doc') { c.lineWidth = 4; c.beginPath(); c.moveTo(-11, -16); c.lineTo(5, -16); c.lineTo(12, -9); c.lineTo(12, 16); c.lineTo(-11, 16); c.closePath(); c.stroke(); line(-5, -3, 6, -3, col, 3.5); line(-5, 5, 6, 5, col, 3.5); }
  else if (name === 'user') { circle(0, -7, 8, col); c.beginPath(); c.arc(0, 18, 16, Math.PI, 0); c.closePath(); c.fill(); }
  else if (name === 'star') { c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 7.5 : 17; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.fill(); }
  else if (name === 'lock') { fillRR(-13, -2, 26, 20, 5, col); c.lineWidth = 4.5; c.beginPath(); c.arc(0, -3, 8, Math.PI, 0); c.stroke(); }
  else if (name === 'key') { c.lineWidth = 4.5; c.beginPath(); c.arc(-8, 0, 7, 0, TAU); c.stroke(); line(-1, 0, 16, 0, col, 4.5); line(10, 0, 10, 7, col, 4); line(16, 0, 16, 6, col, 4); }
  else throw new Error(`unknown icon: ${name}`);
  c.restore();
}

function statusBar(dark) {
  const col = dark ? '#ffffff' : UI.ink;
  // signal bars, wifi arc, battery (no clock: no invented time)
  for (let i = 0; i < 4; i++) fillRR(SW - 150 + i * 11, 40 - i * 4, 7, 10 + i * 4, 2, col);
  rr(SW - 92, 30, 44, 22, 6); c.strokeStyle = col; c.lineWidth = 2.5; c.stroke(); fillRR(SW - 88, 34, 30, 14, 3, col); fillRR(SW - 46, 37, 4, 8, 2, col);
  fillRR(30, 34, 64, 16, 8, rgba(col, 0.0));
}
function header(title, sub, o = {}) {
  const col = o.color || UI.ink;
  if (o.icon) { circle(62, 132, 30, o.iconBg || rgba(UI.blue, 0.12)); icon(o.icon, 62, 132, 30, o.iconCol || UI.blue); }
  const x = o.icon ? 108 : 34;
  if (title) text(title, x, sub ? 126 : 144, { size: 36, weight: 700, color: col });
  if (sub) text(sub, x, 164, { size: 24, weight: 500, color: o.subCol || UI.sub });
  line(0, 200, SW, 200, o.lineCol || UI.line, 2, 'butt');
}
function button(x, y, w, h, label, bg, fg, press = 0) {
  const s = 1 - 0.06 * Math.sin(Math.PI * clamp(press));
  c.save(); c.translate(x + w / 2, y + h / 2); c.scale(s, s);
  fillRR(-w / 2, -h / 2, w, h, h / 2, bg);
  if (label) text(label, 0, 11, { size: 30, weight: 700, color: fg, align: 'center' });
  c.restore();
}
function ripple(x, y, T, col = '#ffffff') {
  if (T < 0 || T > 0.7) return;
  const k = T / 0.7;
  circle(x, y, 20 + k * 90, rgba(col, 0.35 * (1 - k)));
  circle(x, y, 26 * (1 - k * 0.5), rgba('#0e1230', 0.25 * (1 - k)));
}
// a fingertip that taps at time T (comes in 0.3 s before, lifts after)
function finger(x, y, T, skin = '#e8b48f') {
  if (T < -0.35 || T > 0.6) return;
  const k = T < 0 ? E.out(clamp((T + 0.35) / 0.35)) : 1 - E.inOut(clamp((T - 0.25) / 0.35));
  const press = T >= 0 && T < 0.18 ? 1 : 0;
  c.save(); c.translate(x + 30 * (1 - k), y + 60 * (1 - k) + (press ? 4 : 0)); c.globalAlpha = k;
  softShadow(8, 18, 46, 14, 0.25);
  rr(-24, -10, 48, 300, 24); c.fillStyle = skin; c.fill();
  ellipse(0, 6, 15, 18, rgba('#ffffff', 0.35));
  c.restore();
}
function bubble(x, y, w, h, side, col, a = 1) {
  c.save(); c.globalAlpha *= a;
  fillRR(x, y, w, h, 26, col);
  if (side === 'me') poly([x + w - 18, y + h - 16, x + w + 8, y + h + 2, x + w - 34, y + h - 2], col);
  else poly([x + 18, y + h - 16, x - 8, y + h + 2, x + 34, y + h - 2], col);
  c.restore();
}
function typingDots(x, y, t, col) { for (let i = 0; i < 3; i++) circle(x + i * 26, y - Math.max(0, Math.sin(t * 9 - i * 0.9)) * 8, 8, col); }
function pop(T, d = 0.32) { return T < 0 ? 0 : spring(T, 2.6, 0.5); }
function wave(x, y, w, h, t, col, n = 21, amp = 1) {
  for (let i = 0; i < n; i++) {
    const p = i / (n - 1), env = Math.sin(p * Math.PI);
    const hh = Math.max(6, h * env * (0.3 + 0.7 * Math.abs(Math.sin(t * 7 + i * 0.8) * Math.sin(t * 3.1 + i * 0.37))) * amp);
    fillRR(x + p * w - 5, y - hh / 2, 10, hh, 5, col);
  }
}
function avatar(x, y, r, o) {
  circle(x, y, r, o.bg || '#2f6bd8');
  if (o.icon) icon(o.icon, x, y, r * 1.1, o.fg || '#ffffff');
}

// ------------------------------------------------------------------ the screens
// search: o.query, o.results [{title, color}], o.tap (index); events type, results, tap
function search(S, o, k) {
  const t = S.t, tyT = S.since('type'), rsT = S.since('results'), tapT = S.since('tap');
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  // search field
  fillRR(24, 84, SW - 48, 78, 39, '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(24, 84, SW - 48, 78, 39); c.stroke();
  icon('search', 66, 123, 30, UI.sub);
  const q = o.query || '';
  const n = o.typed === false ? q.length : tyT < 0 ? (o.pretyped ? q.length : 0) : Math.min(q.length, Math.floor(tyT / 0.06) + 1);
  const shown = q.slice(0, n);
  if (shown) {
    // only whole narration words are checked; partial typing is drawn letter by letter from the checked word
    if (n === q.length) text(q, 98, 134, { size: 32, weight: 500, color: UI.ink });
    else { text(q, -9999, 0, { size: 1 }); c.font = `500 32px ${FONT.ui}`; c.fillStyle = UI.ink; c.textAlign = 'left'; c.fillText(shown, 98, 134); }
  }
  if (Math.floor(t * 2.2) % 2 === 0 && n < q.length + 1) fillRR(100 + tw(shown, 32, 500), 104, 3, 38, 1, UI.blue);
  // map strip
  const mapK = rsT < 0 ? (o.results0 ? 1 : 0) : E.out(clamp(rsT / 0.4));
  c.save(); c.globalAlpha = mapK;
  c.save(); rr(24, 186, SW - 48, 210, 22); c.clip();
  c.fillStyle = '#e4efe6'; c.fillRect(24, 186, SW - 48, 210);
  c.strokeStyle = '#ffffff'; c.lineWidth = 16; line(24, 300, SW, 250, '#ffffff', 16); line(150, 186, 210, 400, '#ffffff', 12); line(300, 186, 360, 400, '#ffffff', 10);
  c.fillStyle = '#bfdcc8'; ellipse(90, 230, 60, 30); c.fill();
  c.fillStyle = '#c9dff0'; ellipse(SW - 60, 370, 90, 40); c.fill();
  c.restore();
  (o.results || []).forEach((r, i) => { const pk = pop(rsT - 0.12 - i * 0.12); icon('pin', 130 + i * 160, 300 - 20 * pk, 40 * pk + 0.01, r.color || UI.red); });
  c.restore();
  // results
  (o.results || []).forEach((r, i) => {
    const appear = rsT < 0 ? (o.results0 ? 1 : 0) : E.out(clamp((rsT - 0.18 - i * 0.14) / 0.35));
    if (appear <= 0) return;
    const y = 422 + i * 200 + (1 - appear) * 40;
    c.save(); c.globalAlpha = appear;
    const tapped = o.tap === i && tapT >= 0;
    fillRR(24, y, SW - 48, 180, 24, tapped ? mix('#ffffff', r.color || UI.blue, 0.12) : '#ffffff');
    c.strokeStyle = tapped ? (r.color || UI.blue) : UI.line; c.lineWidth = tapped ? 4 : 2; rr(24, y, SW - 48, 180, 24); c.stroke();
    circle(78, y + 62, 28, rgba(r.color || UI.blue, 0.16)); icon(r.icon || 'wrench', 78, y + 62, 30, r.color || UI.blue);
    text(r.title, 122, y + 72, { size: Math.min(34, Math.floor(34 * (SW - 256) / tw(r.title, 34, 700))), weight: 700, color: UI.ink }); // a long title shrinks to fit
    bars(122, y + 96, [200, 150], 12, 14, '#dcd8ce');
    if (r.label) text(r.label, 122, y + 158, { size: 22, weight: 600, color: r.labelCol || UI.sub });
    // call button
    circle(SW - 84, y + 90, 36, r.color || UI.green); icon('phone', SW - 84, y + 90, 30, '#ffffff');
    if (tapped) ripple(SW - 84, y + 90, tapT);
    c.restore();
  });
  if (o.tap != null) finger(SW - 84, 422 + o.tap * 200 + 110, tapT, o.skin);
}

// call: o.name, o.icon; events voicemail, hangup; o.state 'ringing'|'voicemail'
function call(S, o, k) {
  const t = S.t, vmT = S.since('voicemail'), huT = S.since('hangup');
  const vm = o.state === 'voicemail' || vmT >= 0;
  const bg = vgrad(0, SH, ['#1f2742', '#0f1426']);
  c.fillStyle = bg; c.fillRect(0, 0, SW, SH); statusBar(true);
  text(vm ? L('Voicemail') : L('Calling'), SW / 2, 170, { size: 30, weight: 500, color: vm ? '#ffb4a8' : '#a9b4d0', align: 'center' });
  text(o.name || '', SW / 2, 236, { size: 50, weight: 700, color: '#ffffff', align: 'center' });
  const ay = 470;
  if (!vm) {
    for (let i = 0; i < 3; i++) { const ph = (t * 0.9 + i / 3) % 1; circle(SW / 2, ay, 90 + ph * 120, rgba('#9fb6ff', 0.22 * (1 - ph))); }
  } else {
    const kk = E.out(clamp(vmT / 0.4));
    circle(SW / 2, ay, 130, rgba('#e0483d', 0.15 * kk));
  }
  avatar(SW / 2, ay, 90, { bg: vm ? '#5a3a46' : (o.color || '#3a4a7a'), icon: o.icon || 'wrench' });
  if (vm) {
    const kk = pop(vmT);
    c.save(); c.translate(SW / 2, ay + 175); c.scale(kk, kk);
    fillRR(-120, -40, 240, 80, 40, '#e0483d'); icon('voicemail', 0, 0, 52, '#ffffff'); c.restore();
  } else {
    // a ring count in dots, no numbers
    for (let i = 0; i < 3; i++) circle(SW / 2 - 30 + i * 30, ay + 175, 8, rgba('#ffffff', 0.25 + 0.6 * (Math.floor(t * 2.5) % 3 === i)));
  }
  // controls
  for (let i = 0; i < 3; i++) circle(SW / 2 - 120 + i * 120, 760, 42, rgba('#ffffff', 0.12));
  const press = huT >= 0 ? clamp(huT / 0.25) : 0;
  button(SW / 2 - 56, 820, 112, 112, '', '#e0483d', '#fff', press);
  c.save(); c.translate(SW / 2, 876); c.rotate(2.36); icon('phone', 0, 0, 52, '#ffffff'); c.restore();
  if (o.hangTap) finger(SW / 2, 876, huT, o.skin);
  if (huT > 0.25) { c.fillStyle = rgba('#000', clamp((huT - 0.25) / 0.4) * 0.5); c.fillRect(0, 0, SW, SH); }
}

// ai: the AI receptionist answers a call. o.name (business), o.lines [{ev, who:'ai'|'me', text?, bars?, flag?}]
// events: answer (avatar wakes), each line's ev, transfer (put straight through to the owner)
function ai(S, o, k) {
  const t = S.t, anT = o.answered ? 9 : S.since('answer'), trT = S.since('transfer');
  const acc = o.accent || '#2f6bd8';
  c.fillStyle = vgrad(0, SH, ['#14204a', '#0c1230']); c.fillRect(0, 0, SW, SH); statusBar(true);
  const live = anT >= 0;
  text(live ? L('AI receptionist') : L('Calling'), SW / 2, 150, { size: 28, weight: 600, color: live ? '#9cc4ff' : '#a9b4d0', align: 'center' });
  text(o.name || '', SW / 2, 210, { size: o.nameSize || 44, weight: 700, color: '#ffffff', align: 'center' });
  const compact = (o.lines || []).some((l) => S.since(l.ev) >= 0) || trT >= 0;
  const ay = lerp(430, 320, E.inOut(clamp(compact ? 1 : 0)));
  const ar = compact ? 64 : 92;
  if (live) {
    const kk = E.out(clamp(anT / 0.4));
    glow(SW / 2, ay, 200, acc, 0.5 * kk);
    for (let i = 0; i < 2; i++) { const ph = (t * 0.7 + i / 2) % 1; c.strokeStyle = rgba('#9cc4ff', 0.5 * (1 - ph) * kk); c.lineWidth = 3; c.beginPath(); c.arc(SW / 2, ay, ar + 10 + ph * 70, 0, TAU); c.stroke(); }
  } else for (let i = 0; i < 3; i++) { const ph = (t * 0.9 + i / 3) % 1; circle(SW / 2, ay, ar + ph * 110, rgba('#9fb6ff', 0.2 * (1 - ph))); }
  avatar(SW / 2, ay, ar, { bg: live ? acc : '#3a4a7a', icon: o.icon || 'phone' });
  if (live && !compact) wave(60, 640, SW - 120, 110, t, rgba('#9cc4ff', 0.9), 23);
  if (live && compact) wave(90, ay + ar + 50, SW - 180, 46, t, rgba('#9cc4ff', 0.8), 19, trT >= 0 ? 0.4 : 1);
  // transcript lines
  let y = ay + ar + 100;
  for (const l of o.lines || []) {
    const T = S.since(l.ev);
    if (T < 0) continue;
    const a = E.out(clamp(T / 0.3));
    const me = l.who === 'me';
    const ic = l.icon ? 46 : 0;
    const w = l.text ? Math.min(SW - 70, tw(l.text, 30, 600) + 56 + ic) : (l.w || 260);
    const x = me ? SW - 30 - w : 30, h = 76;
    c.save(); c.translate(0, (1 - a) * 24); c.globalAlpha = a;
    bubble(x, y, w, h, me ? 'me' : 'them', me ? '#ffffff' : rgba('#ffffff', 0.14));
    if (l.icon) icon(l.icon, x + 46, y + h / 2, 30, me ? UI.ink : '#9cc4ff');
    if (l.text) text(l.text, x + 28 + ic, y + 49, { size: 30, weight: 600, color: me ? UI.ink : '#ffffff' });
    else bars(x + 26, y + 32, [w - 52], 12, 0, me ? '#d7d3ca' : rgba('#ffffff', 0.4));
    if (l.flag) {
      // the key word, flagged: a highlighted chip
      const fT = l.flagEv ? S.since(l.flagEv) : T;
      const fw = tw(l.flag, 32, 700) + 44, fx = me ? x + 26 : x + 26;
      const pk = pop(fT);
      c.save(); c.translate(fx + fw / 2, y + h / 2); c.scale(lerp(0.6, 1, pk), lerp(0.6, 1, pk));
      fillRR(-fw / 2, -26, fw, 52, 26, l.flagCol || '#e0483d');
      text(l.flag, 0, 11, { size: 32, weight: 700, color: '#ffffff', align: 'center' });
      c.restore();
      if (l.tag) { const tg = E.out(clamp((fT - 0.15) / 0.3)); c.globalAlpha = a * tg; const tw2 = tw(l.tag, 24, 700) + 36; fillRR(x + w - tw2 - 8, y - 22, tw2, 40, 20, '#ffcf4a'); text(l.tag, x + w - 8 - tw2 / 2, y + 6, { size: 24, weight: 700, color: '#3a2a10', align: 'center' }); }
    }
    c.restore();
    y += h + 26;
  }
  // put through: a line from the receptionist to the owner card
  if (trT >= 0) {
    const kk = E.inOut(clamp(trT / 0.6));
    const cy = SH - 170;
    c.strokeStyle = rgba('#9cc4ff', 0.9); c.lineWidth = 5; c.setLineDash([12, 12]); c.lineDashOffset = -t * 60;
    line(SW / 2, y - 6, SW / 2, lerp(y, cy - 60, kk), rgba('#9cc4ff', 0.9), 5); c.setLineDash([]);
    const pk = pop(trT - 0.35);
    c.save(); c.translate(SW / 2, cy); c.scale(pk, pk);
    fillRR(-180, -60, 360, 120, 30, '#23a26b');
    icon('phone', -112, 0, 44, '#ffffff');
    text(o.toLabel || L('Owner'), 20, 12, { size: 34, weight: 700, color: '#ffffff', align: 'center' });
    c.restore();
  }
}

// chat: o.title, o.sub, o.msgs [{ev, who:'me'|'them', text, kind:'slots', day, pick, others}], events per msg, typing
function chat(S, o, k) {
  const t = S.t;
  const acc = o.accent || '#c8507a';
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  header(o.title, o.sub || L('Chat'), { icon: o.icon || 'chat', iconBg: rgba(acc, 0.15), iconCol: acc });
  let y = 236;
  const msgs = o.msgs || [];
  for (const m of msgs) {
    const T = m.ev ? S.since(m.ev) : 9;
    if (T < 0) continue;
    if (m.typingEv) {
      const tyT = S.since(m.typingEv);
      // typing dots show from typingEv until the message itself
    }
    const a = E.out(clamp(T / 0.3));
    c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 30);
    if (m.kind === 'slots') {
      const h = slotsCard(S, m, 30, y, SW - 60, acc);
      y += h + 22;
    } else if (m.kind === 'number') {
      // a phone number handed over at once: no digits, a Call button (`text` label, `tapEv`)
      const h = 196, tp = m.tapEv ? S.since(m.tapEv) : -1;
      fillRR(30, y, SW - 60, h, 26, '#ffffff'); c.strokeStyle = acc; c.lineWidth = 3; rr(30, y, SW - 60, h, 26); c.stroke();
      circle(84, y + 56, 30, rgba(acc, 0.16)); icon('phone', 84, y + 56, 30, acc);
      if (m.text) text(m.text, 128, y + 48, { size: 27, weight: 700, color: UI.ink });
      [0, 1, 2].forEach((i) => fillRR(128 + i * 78, y + 64, i === 2 ? 86 : 64, 14, 7, '#3a3f4a'));
      button(48, y + 106, SW - 96, 70, L('Call'), '#23a26b', '#ffffff', tp >= 0 ? clamp(1 - tp / 0.3) : 0);
      ripple(SW / 2, y + 141, tp);
      y += h + 22;
    } else {
      const me = m.who === 'me';
      const lines = wrap(m.text, SW - 140, 31, 600);
      const w = Math.min(SW - 80, Math.max.apply(null, lines.map((l) => tw(l, 31, 600))) + 54), h = 28 + lines.length * 42;
      const x = me ? SW - 26 - w : 26;
      bubble(x, y, w, h, me ? 'me' : 'them', me ? acc : '#ffffff');
      if (!me) { c.strokeStyle = UI.line; c.lineWidth = 2; rr(x, y, w, h, 26); c.stroke(); }
      lines.forEach((l, i) => text(l, x + 27, y + 50 + i * 42, { size: 31, weight: 600, color: me ? '#ffffff' : UI.ink }));
      y += h + 22;
    }
    c.restore();
  }
  // typing indicator for the next message whose typingEv has started
  for (const m of msgs) {
    if (!m.typingEv) continue;
    const ty = S.since(m.typingEv), T = S.since(m.ev);
    if (ty >= 0 && T < 0) {
      const a = E.out(clamp(ty / 0.2));
      c.save(); c.globalAlpha = a;
      bubble(26, y, 130, 66, 'them', '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(26, y, 130, 66, 26); c.stroke();
      typingDots(64, y + 34, t, '#9aa0b0');
      c.restore();
    }
  }
  // input bar
  fillRR(20, SH - 110, SW - 40, 76, 38, '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(20, SH - 110, SW - 40, 76, 38); c.stroke();
  const draft = o.draft ? S.since(o.draft.ev) : -1;
  if (o.draft && draft >= 0 && S.since(o.draft.send) < 0) {
    const n = Math.min(o.draft.text.length, Math.floor(draft / 0.05) + 1);
    text(o.draft.text, -9999, 0, { size: 1 });
    c.font = `500 28px ${FONT.ui}`; c.fillStyle = UI.ink; c.textAlign = 'left';
    const sh = o.draft.text.slice(0, n); c.fillText(sh, 48, SH - 62); fillRR(50 + c.measureText(sh).width, SH - 92, 3, 36, 1, acc);
  } else bars(48, SH - 78, [160], 12, 0, '#e3e0d8');
  circle(SW - 64, SH - 72, 30, acc); icon('up', SW - 64, SH - 72, 30, '#ffffff');
}
function wrap(s, maxW, size, weight) {
  const words = s.split(' '), out = []; let cur = '';
  for (const w of words) { const n = cur ? cur + ' ' + w : w; if (tw(n, size, weight) > maxW && cur) { out.push(cur); cur = w; } else cur = n; }
  if (cur) out.push(cur); return out;
}
// a card of open times: day label, a grid of slot pills (abstract, no times) and one named slot
function slotsCard(S, m, x, y, w, acc) {
  const pickT = m.pickEv ? S.since(m.pickEv) : -1, tapT = m.tapEv ? S.since(m.tapEv) : -1, bkT = m.bookedEv ? S.since(m.bookedEv) : -1;
  const h = 300;
  fillRR(x, y, w, h, 26, '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(x, y, w, h, 26); c.stroke();
  icon('cal', x + 44, y + 50, 30, acc);
  if (m.day) text(m.day, x + 76, y + 61, { size: 32, weight: 700, color: UI.ink });
  const cols = 3, sw = (w - 48 - 2 * 14) / cols, shh = 64;
  const n = 6, pi = m.pickIndex ?? 4;
  for (let i = 0; i < n; i++) {
    const cx = x + 24 + (i % cols) * (sw + 14), cy = y + 100 + Math.floor(i / cols) * (shh + 16);
    const taken = (m.taken || [1, 3]).includes(i);
    const isPick = i === pi;
    const hl = isPick ? (pickT >= 0 ? E.out(clamp(pickT / 0.3)) : 0) : 0;
    const booked = isPick && bkT >= 0;
    const bg = booked ? '#23a26b' : taken ? '#efece5' : mix(mix('#ffffff', acc, 0.12), acc, hl);
    const glowK = isPick && hl > 0 ? 0.5 + 0.5 * Math.sin(S.t * 6) : 0;
    if (glowK && !booked) { fillRR(cx - 5, cy - 5, sw + 10, shh + 10, 26, rgba(acc, 0.25 * glowK)); }
    c.save(); const sc = isPick ? 1 + 0.08 * wob(tapT, 18, 6) : 1; c.translate(cx + sw / 2, cy + shh / 2); c.scale(sc, sc);
    fillRR(-sw / 2, -shh / 2, sw, shh, 22, bg);
    if (isPick && m.pick) text(booked ? L('Booked') : m.pick, 0, 11, { size: booked ? 26 : 30, weight: 700, color: hl > 0.5 || booked ? '#ffffff' : acc, align: 'center' });
    else bars(-sw * 0.28, -6, [sw * 0.56], 12, 0, taken ? '#d9d5cb' : rgba(acc, 0.45));
    c.restore();
    if (isPick) { ripple(cx + sw / 2, cy + shh / 2, tapT); if (m.tapFinger) finger(cx + sw / 2, cy + shh / 2 + 10, tapT, m.skin); }
  }
  return h;
}

// booking: o.title, o.day, o.pick (the named slot), o.label; events pick, tap, booked
function booking(S, o, k) {
  const acc = o.accent || '#2f6bd8';
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  header(o.title, o.sub || L('Book'), { icon: o.icon || 'cal', iconBg: rgba(acc, 0.15), iconCol: acc });
  // day strip: pills, the chosen one named
  const days = 5, dw = (SW - 48 - 4 * 10) / days;
  const pickT = S.since('pick'), tapT = S.since('tap'), bkT = S.since('booked');
  for (let i = 0; i < days; i++) {
    const x = 24 + i * (dw + 10), sel = i === (o.dayIndex ?? 2);
    fillRR(x, 228, dw, 96, 22, sel ? acc : '#ffffff');
    if (!sel) { c.strokeStyle = UI.line; c.lineWidth = 2; rr(x, 228, dw, 96, 22); c.stroke(); }
    bars(x + dw * 0.25, 260, [dw * 0.5, dw * 0.3], 10, 12, sel ? rgba('#ffffff', 0.7) : '#dcd8ce');
  }
  if (o.day) text(o.day, 24, 382, { size: 34, weight: 700, color: UI.ink });
  // open times: three columns of slots; taken ones greyed; the named one is picked, tapped, booked
  const cols = 2, sw = (SW - 48 - 16) / cols, sh = 80;
  const n = o.slots || 8, pi = o.pickIndex ?? 5;
  const openK = o.openEv ? E.out(clamp(S.since(o.openEv) / 0.5)) : 1;
  for (let i = 0; i < n; i++) {
    const x = 24 + (i % cols) * (sw + 16), y = 410 + Math.floor(i / cols) * (sh + 16);
    const taken = (o.taken || [1, 2, 6]).includes(i), isPick = i === pi;
    const hl = isPick ? (pickT >= 0 ? E.out(clamp(pickT / 0.3)) : o.picked ? 1 : 0) : 0;
    const booked = isPick && (bkT >= 0 || o.booked);
    const pulse = !taken ? openK : 0;
    c.save(); const sc = isPick ? 1 + 0.07 * wob(tapT, 18, 6) : 1; c.translate(x + sw / 2, y + sh / 2); c.scale(sc, sc);
    const bg = booked ? '#23a26b' : taken ? '#ece9e2' : mix(mix('#ffffff', acc, 0.1 * pulse), acc, hl);
    fillRR(-sw / 2, -sh / 2, sw, sh, 24, bg);
    if (!taken && !hl && !booked) { c.strokeStyle = rgba(acc, 0.4 * pulse + 0.1); c.lineWidth = 2.5; rr(-sw / 2, -sh / 2, sw, sh, 24); c.stroke(); }
    if (isPick && o.pick) text(booked ? L('Booked') : o.pick, booked ? 18 : 0, 11, { size: 30, weight: 700, color: hl > 0.5 || booked ? '#ffffff' : acc, align: 'center' });
    else bars(-sw * 0.25, -6, [sw * 0.5], 12, 0, taken ? '#d6d2c8' : rgba(acc, 0.5));
    if (booked) icon('check', -sw / 2 + 40, 0, 30, '#ffffff');
    c.restore();
    if (isPick) { ripple(x + sw / 2, y + sh / 2, tapT); if (o.finger !== false) finger(x + sw / 2, y + sh / 2 + 12, tapT, o.skin); }
  }
  // the Booked stamp
  if (bkT >= 0 || o.booked) {
    const pk = o.booked ? 1 : pop(bkT);
    c.save(); c.translate(SW / 2, SH - 150); c.scale(pk, pk);
    fillRR(-170, -54, 340, 108, 54, '#23a26b'); icon('check', -96, 0, 44, '#ffffff');
    text(L('Booked'), 22, 13, { size: 40, weight: 700, color: '#ffffff', align: 'center' });
    c.restore();
  }
}

// form: a booking half filled in. o.title, o.fields (words), o.dayIndex; events pick (a day), f0, f1 (each field is
// typed), save (a "saved" chip), dead (the battery dies: the screen goes black)
function form(S, o, k) {
  const acc = o.accent || '#2f6bd8', t = S.t;
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  header(o.title, o.sub || L('Book'), { icon: o.icon || 'cal', iconBg: rgba(acc, 0.15), iconCol: acc });
  const days = 5, dw = (SW - 48 - 4 * 10) / days, pkT = o.picked ? 9 : S.since('pick');
  for (let i = 0; i < days; i++) {
    const x = 24 + i * (dw + 10), sel = i === (o.dayIndex ?? 3) && pkT >= 0, hl = sel ? E.out(clamp(pkT / 0.25)) : 0;
    fillRR(x, 228, dw, 96, 22, mix('#ffffff', acc, hl));
    if (!sel) { c.strokeStyle = UI.line; c.lineWidth = 2; rr(x, 228, dw, 96, 22); c.stroke(); }
    bars(x + dw * 0.25, 260, [dw * 0.5, dw * 0.3], 10, 12, sel ? rgba('#ffffff', 0.7) : '#dcd8ce');
  }
  ripple(24 + (o.dayIndex ?? 3) * (dw + 10) + dw / 2, 276, o.picked ? -1 : pkT);
  const fields = o.fields || [];
  let full = 0;
  fields.forEach((f, i) => {
    const y = 380 + i * 150, T = o.typed ? 9 : S.since('f' + i), kk = T >= 0 ? clamp(T / 0.7) : 0;
    text(f, 28, y + 26, { size: 26, weight: 600, color: UI.sub });
    fillRR(24, y + 40, SW - 48, 84, 20, '#ffffff'); c.strokeStyle = kk > 0 && kk < 1 ? acc : UI.line; c.lineWidth = kk > 0 && kk < 1 ? 4 : 2; rr(24, y + 40, SW - 48, 84, 20); c.stroke();
    const w = [200, 250][i % 2];
    if (kk > 0) fillRR(48, y + 72, w * kk, 20, 8, '#3a3f4a');
    if (kk > 0 && kk < 1 && Math.sin(t * 16) > 0) fillRR(52 + w * kk, y + 62, 5, 40, 2, acc);
    full += kk >= 1 ? 1 : 0;
  });
  const by = 380 + fields.length * 150 + 30;
  button(24, by, SW - 48, 96, L('Book'), full === fields.length && fields.length ? acc : '#d8d4ca', '#ffffff');
  const svT = o.saved ? 9 : S.since('save');
  if (svT >= 0) { const pk = pop(svT); c.save(); c.translate(SW / 2, by + 170); c.scale(pk, pk); const w = tw(o.savedLabel || 'saved', 34, 700) + 110; fillRR(-w / 2, -40, w, 80, 40, '#23a26b'); icon('check', -w / 2 + 44, 0, 32, '#ffffff'); text(o.savedLabel || 'saved', 22, 12, { size: 34, weight: 700, color: '#ffffff', align: 'center' }); c.restore(); }
  const dT = S.since('dead');
  if (dT >= 0) {
    c.fillStyle = rgba('#05060a', clamp(dT / 0.12)); c.fillRect(0, 0, SW, SH);
    const a = clamp((dT - 0.2) / 0.2) * (0.5 + 0.5 * Math.abs(Math.sin(dT * 4)));
    c.strokeStyle = rgba('#e0483d', a); c.lineWidth = 6; rr(SW / 2 - 60, SH / 2 - 30, 110, 60, 12); c.stroke(); fillRR(SW / 2 + 54, SH / 2 - 12, 10, 24, 4, rgba('#e0483d', a)); fillRR(SW / 2 - 50, SH / 2 - 20, 16, 40, 5, rgba('#e0483d', a));
  }
}

// order: an order ahead ticket arriving on the owner's phone. o.title (shop), o.items count; events arrive, confirm
function order(S, o, k) {
  const t = S.t, arT = o.arrived ? 9 : S.since('arrive'), cfT = S.since('confirm');
  const acc = o.accent || '#d9624a';
  c.fillStyle = vgrad(0, SH, [o.wall1 || '#ffe2b8', o.wall2 || '#ffb38a']); c.fillRect(0, 0, SW, SH); statusBar(false);
  // lock screen wallpaper: a soft sun
  glow(SW * 0.7, 240, 260, '#fff4d6', 0.6, 'source-over');
  if (arT < 0) return;
  const a = spring(arT, 2.2, 0.6);
  const y = lerp(-420, 150, a);
  c.save(); c.translate(0, y);
  softShadow(SW / 2, 420, 200, 30, 0.25);
  fillRR(22, 0, SW - 44, 520, 34, '#ffffff');
  circle(78, 62, 30, rgba(acc, 0.15)); icon('bag', 78, 62, 32, acc);
  text(o.title || 'Order', 122, 58, { size: 30, weight: 700, color: UI.ink });
  text(L('Order'), 122, 92, { size: 24, weight: 500, color: UI.sub });
  fillRR(SW - 170, 40, 128, 44, 22, rgba(acc, 0.14)); text(L('Pickup'), SW - 106, 70, { size: 24, weight: 700, color: acc, align: 'center' });
  line(44, 128, SW - 44, 128, UI.line, 2);
  for (let i = 0; i < (o.items || 2); i++) {
    const iy = 158 + i * 92;
    fillRR(44, iy, 70, 70, 18, '#fbf1e2'); if (o.kind === 'cup') cupIcon(79, iy + 40, 0.5, acc); else if (o.kind === 'roast' || o.kind === 'loaf') foodIcon(79, iy + 36, 0.52, o.kind); else icon('sandwich', 79, iy + 36, 40, '#d9a54f');
    bars(134, iy + 16, [180, 120], 12, 14, '#dcd8ce');
  }
  const done = cfT >= 0.18;
  button(44, 380, SW - 88, 96, done ? L('Confirmed') : L('Confirm'), done ? '#23a26b' : acc, '#ffffff', cfT >= 0 ? clamp(cfT / 0.3) : 0);
  if (done) icon('check', 110, 428, 34, '#ffffff');
  ripple(SW / 2, 428, cfT);
  c.restore();
  finger(SW / 2 + 40, y + 440, cfT, o.skin);
}

// urgent: the urgent call put through to the owner (incoming). o.from, o.word; events accept
function urgent(S, o, k) {
  const t = S.t, acT = S.since('accept');
  c.fillStyle = vgrad(0, SH, ['#3a1420', '#160a14']); c.fillRect(0, 0, SW, SH); statusBar(true);
  const kk = acT >= 0 ? 1 : 0.5 + 0.5 * Math.sin(t * 8);
  fillRR(SW / 2 - 110, 110, 220, 56, 28, rgba('#e0483d', 0.9));
  text(o.tag || 'urgent', SW / 2, 148, { size: 30, weight: 700, color: '#ffffff', align: 'center' });
  text(o.from || L('AI receptionist'), SW / 2, 230, { size: 34, weight: 600, color: '#ffc9c0', align: 'center' });
  if (o.word) text(o.word, SW / 2, 300, { size: 64, weight: 700, color: '#ffffff', align: 'center' });
  const ay = 500;
  for (let i = 0; i < 3; i++) { const ph = (t * 1.3 + i / 3) % 1; circle(SW / 2, ay, 80 + ph * 140, rgba('#ff7a6a', 0.25 * (1 - ph) * (acT >= 0 ? 0.3 : 1))); }
  avatar(SW / 2, ay, 86, { bg: '#e0483d', icon: o.icon || 'bolt' });
  if (acT >= 0) wave(70, 720, SW - 140, 90, t, rgba('#ffd2c8', 0.9), 21);
  else {
    const sh = Math.sin(t * 40) * 3;
    button(60 + sh, 800, 120, 120, '', '#e0483d', '#fff'); c.save(); c.translate(120 + sh, 860); c.rotate(2.36); icon('phone', 0, 0, 50, '#ffffff'); c.restore();
    button(SW - 180 + sh, 800, 120, 120, '', '#23a26b', '#fff'); icon('phone', SW - 120 + sh, 860, 50, '#ffffff');
  }
}

// email: inbox with a confirmation arriving. o.from, o.subject, o.badge; events arrive
function email(S, o, k) {
  const arT = S.since('arrive');
  const acc = o.accent || '#c8507a';
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  header(L('Inbox'), null, { icon: 'mail', iconBg: rgba(acc, 0.15), iconCol: acc });
  const a = arT < 0 ? 0 : E.out(clamp(arT / 0.45));
  const push = a * 196;
  for (let i = 0; i < 4; i++) {
    const y = 226 + i * 176 + push;
    fillRR(24, y, SW - 48, 160, 22, '#ffffff');
    circle(76, y + 54, 26, '#e6e2d9'); bars(118, y + 34, [180, 260, 210], 12, 16, '#e1ddd3');
  }
  if (arT >= 0) {
    const y = 226 - (1 - a) * 200;
    c.save(); c.globalAlpha = a;
    fillRR(24, y, SW - 48, 176, 22, '#ffffff'); c.strokeStyle = acc; c.lineWidth = 3; rr(24, y, SW - 48, 176, 22); c.stroke();
    circle(76, y + 56, 28, acc); icon(o.icon || 'scissors', 76, y + 56, 30, '#ffffff');
    text(o.from || '', 118, y + 52, { size: 30, weight: 700, color: UI.ink });
    text(o.subject || 'confirmation', 118, y + 94, { size: 28, weight: 600, color: acc });
    const bw = tw(o.badge || L('Booked'), 26, 700) + 64;
    fillRR(118, y + 116, bw, 44, 22, '#23a26b'); icon('check', 144, y + 138, 24, '#ffffff'); text(o.badge || L('Booked'), 162, y + 147, { size: 26, weight: 700, color: '#ffffff' });
    circle(SW - 60, y + 46, 9, acc);
    c.restore();
  }
}

// calendar: a day with the new entry. o.day, o.entry, o.sub; events add
function calendar(S, o, k) {
  const adT = o.added ? 9 : S.since('add');
  const acc = o.accent || '#c8507a';
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  header(L('Calendar'), null, { icon: 'cal', iconBg: rgba(acc, 0.15), iconCol: acc });
  if (o.day) text(o.day, 34, 270, { size: 40, weight: 700, color: UI.ink });
  for (let i = 0; i < 8; i++) { const y = 310 + i * 76; line(80, y, SW - 24, y, UI.line, 2, 'butt'); bars(26, y - 6, [36], 10, 0, '#dcd8ce'); }
  // other entries (abstract)
  fillRR(96, 314, SW - 140, 64, 14, '#e8eef8'); bars(116, 340, [150], 12, 0, '#b9c6dc');
  if (!o.entry2) { fillRR(96, 698, SW - 140, 64, 14, '#e8f2ea'); bars(116, 724, [120], 12, 0, '#b4cdb9'); }
  if (adT >= 0) {
    const pk = pop(adT);
    c.save(); c.translate(96 + (SW - 140) / 2, 470 + 70); c.scale(lerp(0.85, 1, pk), lerp(0.85, 1, pk)); c.globalAlpha = clamp(adT / 0.2);
    fillRR(-(SW - 140) / 2, -70, SW - 140, 140, 18, acc);
    fillRR(-(SW - 140) / 2, -70, 10, 140, 5, shade(acc, -0.3));
    text(o.entry || L('Booked'), -(SW - 140) / 2 + 30, -14, { size: 34, weight: 700, color: '#ffffff' });
    if (o.sub) text(o.sub, -(SW - 140) / 2 + 30, 30, { size: 26, weight: 600, color: rgba('#ffffff', 0.85) });
    c.restore();
  }
  // a second entry lower in the day (`entry2`, `sub2`, event `add2`)
  const ad2 = o.entry2 ? (o.added2 ? 9 : S.since('add2')) : -1;
  if (ad2 >= 0) {
    const pk = pop(ad2);
    c.save(); c.translate(96 + (SW - 140) / 2, 778 + 70); c.scale(lerp(0.85, 1, pk), lerp(0.85, 1, pk)); c.globalAlpha = clamp(ad2 / 0.2);
    fillRR(-(SW - 140) / 2, -70, SW - 140, 140, 18, o.accent2 || shade(acc, -0.25));
    fillRR(-(SW - 140) / 2, -70, 10, 140, 5, shade(acc, -0.5));
    text(o.entry2, -(SW - 140) / 2 + 30, -14, { size: 34, weight: 700, color: '#ffffff' });
    if (o.sub2) text(o.sub2, -(SW - 140) / 2 + 30, 30, { size: 26, weight: 600, color: rgba('#ffffff', 0.85) });
    c.restore();
  }
}

// lock: the lock screen in the morning with notifications. o.notes [{ev, icon, title, sub, color}]
function lock(S, o, k) {
  const t = S.t;
  c.fillStyle = vgrad(0, SH, [o.wall1 || '#ffd9a8', o.wall2 || '#f49a8a']); c.fillRect(0, 0, SW, SH); statusBar(true);
  glow(SW * 0.5, 330, 300, '#fff4d6', 0.7, 'source-over');
  circle(SW * 0.5, 330, 60, rgba('#fff7e0', 0.95));
  if (o.big) text(o.big, SW / 2, 200, { size: 44, weight: 700, color: '#ffffff', align: 'center' });
  let y = 470;
  for (const n of o.notes || []) {
    const T = n.ev ? S.since(n.ev) : 9;
    if (T < 0) continue;
    const a = spring(T, 2.4, 0.6);
    c.save(); c.translate(0, (1 - a) * -60); c.globalAlpha = clamp(T / 0.2);
    fillRR(22, y, SW - 44, 132, 30, rgba('#ffffff', 0.92));
    circle(78, y + 66, 30, n.color || '#23a26b'); icon(n.icon || 'check', 78, y + 66, 30, '#ffffff');
    text(n.title, 124, y + 58, { size: 32, weight: 700, color: UI.ink });
    if (n.sub) text(n.sub, 124, y + 98, { size: 26, weight: 500, color: UI.sub });
    c.restore();
    y += 150;
  }
}

// website: a shop's own site. o.title, o.trade, o.cta; events chat (the chat bubble pops up)
function website(S, o, k) {
  const t = S.t, chT = S.since('chat');
  const acc = o.accent || '#c8507a';
  c.fillStyle = '#fffaf4'; c.fillRect(0, 0, SW, SH); statusBar(false);
  // address bar
  fillRR(24, 76, SW - 48, 56, 28, '#efebe3'); icon('globe', 56, 104, 26, UI.sub); bars(84, 98, [150], 12, 0, '#cfc9bd');
  if (o.soon) {
    // an unfinished site: two words and nothing else
    c.fillStyle = '#f4f1ea'; c.fillRect(0, 150, SW, SH - 150);
    text(o.soon, SW / 2, SH * 0.46, { size: 60, weight: 700, color: UI.ink, fam: FONT.display, align: 'center' });
    bars(SW / 2 - 60, SH * 0.5, [120], 10, 0, '#d8d2c6');
    return;
  }
  if (o.blank) {
    // a broken site: a white page with one grey line of error
    c.fillStyle = '#ffffff'; c.fillRect(0, 150, SW, SH - 150);
    c.save(); c.translate(52, 214); c.fillStyle = '#b9b4a8'; c.beginPath(); c.moveTo(0, -16); c.lineTo(18, 14); c.lineTo(-18, 14); c.closePath(); c.fill(); fillRR(-2, -5, 4, 10, 2, '#ffffff'); circle(0, 9, 2.4, '#ffffff'); c.restore();
    bars(84, 206, [250], 14, 0, '#cfc9bd');
    return;
  }
  if (o.loading) {
    // a heavy page that never finishes: a grey video block, a ring that keeps turning, a loading bar stuck near the start
    c.fillStyle = '#f1eee8'; c.fillRect(0, 150, SW, SH - 150);
    fillRR(24, 134, SW - 48, 6, 3, '#e1dbd0'); fillRR(24, 134, (SW - 48) * (0.16 + 0.05 * Math.abs(Math.sin(t * 0.7))), 6, 3, acc);
    fillRR(24, 162, SW - 48, 420, 26, '#d9d4ca');
    c.save(); c.translate(SW / 2, 372); c.strokeStyle = rgba('#ffffff', 0.55); c.lineWidth = 14; c.beginPath(); c.arc(0, 0, 58, 0, TAU); c.stroke();
    c.rotate(t * 4.2); c.strokeStyle = '#6b6f80'; c.lineCap = 'round'; c.beginPath(); c.arc(0, 0, 58, 0, 1.5); c.stroke(); c.restore();
    bars(34, 630, [SW - 160, SW - 240], 20, 22, '#e4dfd5'); bars(34, 760, [SW - 68, SW - 120, SW - 90], 12, 18, '#e9e4da');
    return;
  }
  if (o.draft) {
    // a site builder, nearly empty: events template (a hero block drops in), write (one line is typed)
    const tpT = S.since('template'), wrT = S.since('write');
    c.strokeStyle = '#cfc9bd'; c.lineWidth = 4; c.setLineDash([16, 12]); rr(24, 152, SW - 48, 300, 26); c.stroke();
    for (let i = 0; i < 2; i++) { rr(24 + i * (SW / 2 - 12), 640, SW / 2 - 36, 180, 20); c.stroke(); }
    c.setLineDash([]);
    if (tpT >= 0) { const a2 = pop(tpT); c.save(); c.globalAlpha = clamp(tpT / 0.2); c.translate(SW / 2, 302); c.scale(lerp(0.9, 1, a2), lerp(0.9, 1, a2)); fillRR(-(SW - 48) / 2, -150, SW - 48, 300, 26, o.heroBg || '#d9e4ee'); circle(110, -60, 34, rgba('#ffffff', 0.8)); poly([-(SW - 48) / 2, 150, -60, -20, 40, 80, 110, 20, (SW - 48) / 2, 150], rgba('#ffffff', 0.5)); c.restore(); }
    const k2 = wrT >= 0 ? clamp(wrT / 0.9) : 0;
    if (k2 > 0) fillRR(34, 506, 330 * k2, 22, 8, '#3a3f4a');
    if (Math.sin(t * 7) > 0 || (k2 > 0 && k2 < 1)) fillRR(38 + 330 * k2, 498, 5, 38, 2, acc);
    return;
  }
  if (o.template) {
    // a stock template: a blue banner, three boxes and a photo of a handshake; events banner, boxes, shake (`full: true` shows all at once)
    const on = (ev) => (o.full ? 9 : S.since(ev)), bT = on('banner'), xT = on('boxes'), hT = on('shake');
    c.fillStyle = '#f3f4f7'; c.fillRect(0, 150, SW, SH - 150);
    if (bT >= 0) { const a = E.out(clamp(bT / 0.3)); fillRR(24, 162, (SW - 48) * a, 150, 10, '#2f5fb8'); if (a >= 1) bars(48, 214, [200, 130], 16, 22, rgba('#ffffff', 0.85)); }
    if (xT >= 0) for (let i = 0; i < 3; i++) { const a = pop(xT - i * 0.12); if (a <= 0) continue; const bw = (SW - 72) / 3, x = 24 + i * (bw + 12);
      c.save(); c.translate(x + bw / 2, 400); c.scale(a, a); fillRR(-bw / 2, -66, bw, 132, 8, '#ffffff'); c.strokeStyle = '#d5dae6'; c.lineWidth = 3; rr(-bw / 2, -66, bw, 132, 8); c.stroke(); circle(0, -24, 18, '#c9d3e8'); bars(-bw / 2 + 14, 14, [bw - 28, bw - 50], 8, 14, '#d5dae6'); c.restore(); }
    if (hT >= 0) { const a = E.out(clamp(hT / 0.3)), cx = SW / 2, cy = 618; c.save(); c.globalAlpha = a; fillRR(24, 490, SW - 48, 256, 10, '#dfe5f0'); rr(24, 490, SW - 48, 256, 10); c.clip();
      c.save(); c.translate(cx, cy); c.rotate(-0.1); fillRR(-270, -38, 184, 76, 10, '#2b3a5c'); fillRR(-100, -34, 26, 68, 6, '#ffffff'); fillRR(-78, -28, 104, 56, 24, '#e2b592'); c.restore();
      c.save(); c.translate(cx, cy); c.rotate(0.1); fillRR(86, -38, 184, 76, 10, '#6b7280'); fillRR(74, -34, 26, 68, 6, '#ffffff'); fillRR(-26, -28, 104, 56, 24, '#c99a78'); for (let i = 0; i < 4; i++) fillRR(-26 + i * 21, -34, 17, 34, 8, '#c99a78'); c.restore();
      c.restore(); }
    bars(34, 778, [SW - 120, SW - 200], 10, 16, '#d5dae6');
    if (o.struck) { c.fillStyle = rgba('#ffffff', 0.45); c.fillRect(0, 150, SW, SH - 150); line(60, 250, SW - 60, 760, UI.red, 16); line(SW - 60, 250, 60, 760, UI.red, 16); } // `struck: true`: crossed out
    return;
  }
  if (o.door) {
    // a custom page: a blank page with a cursor, event `door` brings a dark page with a locked door, `knock` opens it a crack (`open: true` starts on the door)
    const dT = o.open ? 9 : S.since('door'), kT = S.since('knock'), a = dT >= 0 ? E.out(clamp(dT / 0.6)) : 0;
    c.fillStyle = '#ffffff'; c.fillRect(0, 150, SW, SH - 150);
    if (a < 1 && Math.sin(t * 7) > 0) fillRR(40, 190, 5, 44, 2, acc);
    if (a > 0) { c.save(); c.globalAlpha = a; c.fillStyle = vgrad(150, SH, ['#14121f', '#2a1f38']); c.fillRect(0, 150, SW, SH - 150);
      const cx = SW / 2, dw = 190, dh = 360, dy = 250, kk = kT >= 0 ? E.out(clamp(kT / 0.5)) : 0, lw = dw * (1 - 0.3 * kk);
      glow(cx, dy + dh / 2, 320, '#ffb45e', 0.14 + 0.34 * kk);
      fillRR(cx - dw / 2 - 16, dy - 16, dw + 32, dh + 16, 10, '#0c0a14');
      if (kk > 0) fillRR(cx - dw / 2, dy, dw, dh, 4, '#ffcf80');
      fillRR(cx - dw / 2, dy, lw, dh, 4, '#6a4430'); fillRR(cx - dw / 2 + 18, dy + 22, lw - 36, 130, 4, '#553524'); fillRR(cx - dw / 2 + 18, dy + 178, lw - 36, 156, 4, '#553524');
      const kx = cx - dw / 2 + lw - 26; circle(kx, dy + 196, 11, '#f2c94c'); fillRR(kx - 4, dy + 196, 8, 24, 2, '#f2c94c'); circle(kx, dy + 196, 4, '#14121f');
      if (o.title) text(o.title, cx, dy + dh + 96, { size: 46, weight: 700, color: '#f4ecd6', fam: FONT.display, align: 'center' });
      bars(cx - 90, dy + dh + 130, [180], 10, 0, rgba('#ffffff', 0.25));
      c.restore(); }
    return;
  }
  // hero illustration
  c.save(); rr(24, 152, SW - 48, 300, 26); c.clip();
  c.fillStyle = o.heroBg || '#f3c9c2'; c.fillRect(24, 152, SW - 48, 300);
  if (o.trade === 'salon') {
    circle(SW * 0.62, 260, 80, '#fff1e4'); circle(SW * 0.62, 260, 64, '#bcd3df');
    fillRR(SW * 0.62 - 60, 330, 120, 80, 30, acc); fillRR(SW * 0.62 - 70, 300, 140, 40, 20, shade(acc, 0.15));
    plant(SW * 0.2, 430, 0.7);
  } else if (o.trade === 'mover') {
    fillRR(SW * 0.36, 250, 230, 130, 18, '#fbf6ec'); poly([SW * 0.36 + 230, 290, SW * 0.36 + 290, 290, SW * 0.36 + 320, 340, SW * 0.36 + 320, 380, SW * 0.36 + 230, 380], '#fbf6ec'); c.fillStyle = acc; c.fillRect(SW * 0.36, 330, 320, 18);
    for (const wx of [SW * 0.36 + 60, SW * 0.36 + 250]) circle(wx, 386, 26, '#22314f');
    fillRR(50, 320, 86, 70, 4, '#c99a62'); fillRR(64, 262, 66, 58, 4, '#d8ad76');
  } else if (o.trade === 'cafe') {
    for (let i = 0; i < 2; i++) { const x = SW * 0.3 + i * 150, cw = 84 + i * 14; fillRR(x - cw / 2, 400 - cw, cw, cw, 14, '#fbf6ec'); c.strokeStyle = '#fbf6ec'; c.lineWidth = 10; c.beginPath(); c.arc(x + cw / 2 + 4, 400 - cw / 2, cw * 0.22, -1.3, 1.3); c.stroke(); c.fillStyle = '#7a4e34'; ellipse(x, 400 - cw + 10, cw / 2 - 10, 7); c.fill(); }
  } else if (o.trade === 'heating') {
    // a radiator under a window, warm air rising
    fillRR(SW * 0.5 - 150, 196, 300, 90, 10, '#fbf6ec'); fillRR(SW * 0.5 - 138, 208, 276, 66, 6, '#bcd3df'); line(SW * 0.5, 208, SW * 0.5, 274, '#fbf6ec', 8);
    for (let i = 0; i < 7; i++) fillRR(SW * 0.5 - 140 + i * 41, 320, 32, 110, 14, '#fbf6ec');
    fillRR(SW * 0.5 - 150, 344, 300, 12, 6, '#e6dfd2'); fillRR(SW * 0.5 - 150, 396, 300, 12, 6, '#e6dfd2');
    c.strokeStyle = rgba(acc, 0.55); c.lineWidth = 7; c.lineCap = 'round';
    for (let i = 0; i < 3; i++) { const x = SW * 0.5 - 90 + i * 90; c.beginPath(); c.moveTo(x, 310); c.quadraticCurveTo(x - 16, 296, x, 282); c.stroke(); }
  } else if (o.trade === 'garden') {
    // pots of plants on a bench
    fillRR(60, 410, SW - 120, 18, 6, '#a67c52');
    for (let i = 0; i < 4; i++) { const x = 110 + i * 82, g = ['#4fa35a', '#3f8a4f', '#5ab56a', '#4a9a58'][i]; poly([x - 26, 350, x + 26, 350, x + 20, 410, x - 20, 410], '#c9714f'); fillRR(x - 30, 342, 60, 14, 4, '#d98a5f'); circle(x, 300, 38, g); circle(x - 22, 320, 24, shade(g, 0.08)); circle(x + 22, 322, 22, shade(g, -0.06)); if (i % 2 === 0) { circle(x - 8, 290, 9, '#f6d36b'); circle(x + 14, 304, 9, '#e86a8a'); } }
  } else if (o.trade === 'chair') {
    // an armchair
    c.save(); c.translate(SW / 2, 424);
    fillRR(-92, -30, 14, 30, 3, '#7a5a44'); fillRR(78, -30, 14, 30, 3, '#7a5a44');
    fillRR(-90, -232, 180, 172, 34, acc); fillRR(-72, -216, 144, 126, 24, shade(acc, 0.1));
    fillRR(-116, -142, 44, 118, 18, shade(acc, -0.1)); fillRR(72, -142, 44, 118, 18, shade(acc, -0.1));
    fillRR(-82, -94, 164, 50, 18, shade(acc, 0.18)); fillRR(-102, -50, 204, 24, 8, shade(acc, -0.2)); c.restore();
  } else if (o.trade === 'stone') {
    // a river stone fireplace: rounded stones, a dark firebox, a small fire (`old: true` a grey, faded photo with no fire)
    const r = rng(5), cols = o.old ? ['#b9b6b0', '#c6c3bd', '#aeaba5', '#bfbcb5'] : ['#9a958c', '#b8ad9c', '#857f78', '#a69480'];
    for (let yy = 156; yy < 452; yy += 44) { let x = SW / 2 - 160 - r() * 30; while (x < SW / 2 + 150) { const w = 44 + r() * 40; fillRR(x, yy, Math.min(w - 5, SW / 2 + 160 - x), 38, 16, cols[Math.floor(r() * 4)]); x += w; } }
    fillRR(SW / 2 - 74, 322, 148, 130, 20, o.old ? '#8f8c86' : '#2b211c');
    if (!o.old) { glow(SW / 2, 426, 100, '#ff9a3a', 0.6); poly([SW / 2 - 34, 452, SW / 2 - 18, 396 + Math.sin(t * 9) * 5, SW / 2, 428, SW / 2 + 16, 384 + Math.cos(t * 7) * 6, SW / 2 + 36, 452], '#ffb347'); }
    fillRR(SW / 2 - 176, 300, 352, 20, 6, o.old ? '#a8a49c' : '#6a4a34');
  } else if (o.trade === 'window') {
    // a window, two panes, the sky in it
    fillRR(SW / 2 - 130, 204, 260, 220, 10, '#fbf6ec'); fillRR(SW / 2 - 114, 220, 106, 188, 4, '#bfe0f2'); fillRR(SW / 2 + 8, 220, 106, 188, 4, '#bfe0f2'); line(SW / 2 - 100, 380, SW / 2 - 30, 240, rgba('#ffffff', 0.7), 8); fillRR(SW / 2 - 144, 420, 288, 14, 6, '#e6dfd2');
  } else if (o.trade === 'floor') {
    // sample planks, side by side
    ['#c9a06a', '#a8743f', '#e0c08e', '#7a5236', '#b98a52'].forEach((col, i) => { fillRR(SW / 2 - 190 + i * 78, 214 + (i % 2) * 22, 68, 196, 8, col); line(SW / 2 - 180 + i * 78, 300 + (i % 2) * 40, SW / 2 - 132 + i * 78, 300 + (i % 2) * 40, shade(col, -0.16), 3); });
  } else if (o.trade === 'icecream') {
    // three cones
    ['#f4a6b8', '#f2e2b0', '#9ad4c0'].forEach((sc, i) => { const x = SW / 2 - 130 + i * 130; poly([x - 36, 306, x + 36, 306, x, 430], '#d9a25f'); circle(x, 276, 46, sc); circle(x - 14, 262, 10, '#ffffff'); });
  } else if (o.trade === 'bike') {
    // a bicycle
    c.save(); c.translate(SW / 2, 418); c.strokeStyle = '#2b2f3c'; c.lineWidth = 12;
    for (const wx of [-120, 120]) { c.beginPath(); c.arc(wx, -76, 70, 0, TAU); c.stroke(); circle(wx, -76, 8, '#2b2f3c'); }
    c.strokeStyle = acc; c.lineWidth = 13; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(-120, -76); c.lineTo(-42, -166); c.lineTo(76, -166); c.lineTo(-8, -76); c.closePath(); c.stroke();
    c.beginPath(); c.moveTo(-42, -166); c.lineTo(-8, -76); c.moveTo(76, -166); c.lineTo(120, -76); c.moveTo(76, -166); c.lineTo(66, -198); c.stroke();
    fillRR(-82, -200, 64, 14, 7, '#2b2f3c'); line(-42, -166, -50, -190, '#2b2f3c', 8); line(48, -200, 92, -200, '#2b2f3c', 9); c.restore();
  } else if (o.trade === 'barber') {
    // set 16: a pole, a comb and scissors
    fillRR(SW * 0.2, 186, 60, 236, 28, '#fbf6ec'); c.save(); rr(SW * 0.2 + 8, 210, 44, 188, 8); c.clip(); for (let k = -2; k < 8; k++) { const y0 = 210 + k * 40 + (t * 30) % 40; poly([SW * 0.2 + 8, y0, SW * 0.2 + 52, y0 - 26, SW * 0.2 + 52, y0 - 8, SW * 0.2 + 8, y0 + 18], k % 2 ? '#c8453a' : '#3d64b5'); } c.restore();
    icon('scissors', SW * 0.62, 280, 150, '#fbf6ec'); fillRR(SW * 0.42, 392, 220, 18, 6, '#22314f'); for (let i = 0; i < 14; i++) fillRR(SW * 0.42 + 6 + i * 15, 406, 7, 26, 2, '#22314f');
  } else if (o.trade === 'flowers') {
    for (let b = 0; b < 3; b++) { const x = 100 + b * 126; for (let i = 0; i < 6; i++) { const a = i * 1.05 + b, r = i ? 34 : 0; for (let q = 0; q < 5; q++) circle(x + Math.cos(a) * r + Math.cos(q * 1.256) * 13, 260 + Math.sin(a) * r + Math.sin(q * 1.256) * 13, 11, ['#e86a8a', '#f2b134', '#b9a6f0', '#d9483b', '#fbf6ec'][(i + b) % 5]); circle(x + Math.cos(a) * r, 260 + Math.sin(a) * r, 8, '#f6d36b'); } poly([x - 38, 312, x + 38, 312, x + 16, 424, x - 16, 424], '#fbf6ec'); }
  } else if (o.trade === 'photo') {
    fillRR(SW / 2 - 130, 230, 260, 176, 26, '#22283a'); fillRR(SW / 2 - 46, 200, 92, 44, 12, '#22283a'); circle(SW / 2, 318, 68, '#5b6472'); circle(SW / 2, 318, 46, '#a9d3e6'); circle(SW / 2 - 14, 302, 14, '#ffffff'); circle(SW / 2 + 98, 256, 12, '#e0483d');
  } else if (o.trade === 'detailer') {
    c.save(); c.translate(SW / 2, 410); c.scale(0.62, 0.62); c.fillStyle = acc; c.beginPath(); c.moveTo(-300, -40); c.lineTo(-300, -130); c.quadraticCurveTo(-292, -176, -236, -184); c.lineTo(-156, -272); c.quadraticCurveTo(-136, -294, -104, -294); c.lineTo(108, -294); c.quadraticCurveTo(140, -294, 166, -268); c.lineTo(238, -184); c.quadraticCurveTo(306, -172, 306, -112); c.lineTo(306, -40); c.closePath(); c.fill(); poly([-140, -264, -22, -264, -22, -186, -208, -186], '#dff0f7'); poly([4, -264, 110, -264, 186, -186, 4, -186], '#dff0f7'); for (const wx of [-184, 192]) { circle(wx, -32, 56, '#1b1b22'); circle(wx, -32, 23, '#cfd6dc'); } c.restore();
    for (let i = 0; i < 7; i++) { const k = 0.6 + 0.4 * Math.sin(t * 2 + i); circle(70 + i * 56, 214 + (i % 3) * 26, 12 + (i % 3) * 6, rgba('#ffffff', 0.7 * k)); }
  } else if (o.trade === 'tailor') {
    line(SW / 2, 430, SW / 2, 380, '#7a5a44', 10); poly([SW / 2 - 60, 380, SW / 2 - 74, 240, SW / 2 - 34, 200, SW / 2 + 34, 200, SW / 2 + 74, 240, SW / 2 + 60, 380], '#fbf6ec'); circle(SW / 2, 186, 13, '#b9a98c'); c.strokeStyle = '#e2ad4b'; c.lineWidth = 9; c.beginPath(); c.moveTo(SW / 2 - 40, 204); c.quadraticCurveTo(SW / 2 - 8, 300, SW / 2 - 56, 372); c.stroke();
    for (let i = 0; i < 4; i++) { const x = i < 2 ? 60 + i * 60 : SW - 140 + (i - 2) * 60; fillRR(x, 340, 40, 70, 6, ['#d9624a', '#3f8a96', '#e2ad4b', '#c8507a'][i]); fillRR(x - 6, 332, 52, 10, 4, '#d9cbb4'); fillRR(x - 6, 408, 52, 10, 4, '#d9cbb4'); }
  } else if (o.trade === 'sandwich') {
    for (let i = 0; i < 3; i++) { const x = 90 + i * 130; c.fillStyle = '#e6b866'; ellipse(x, 300, 56, 26); c.fill(); c.fillStyle = '#7bbf6a'; ellipse(x, 312, 58, 8); c.fill(); c.fillStyle = '#d9624a'; ellipse(x, 322, 54, 7); c.fill(); c.fillStyle = '#d9a54f'; ellipse(x, 336, 56, 14); c.fill(); }
  }
  c.restore();
  text(o.title || '', 34, 520, { size: 48, weight: 700, color: UI.ink, fam: FONT.display });
  if (!o.chips) bars(34, 548, [300, 240], 14, 16, '#e1dbd0');
  // `chips: [words]`: plain facts under the title (hours, address); `ctaW` widens the button; event `cta` presses it
  if (o.chips) { let cx = 34; for (const w of o.chips) { const ww = tw(w, 30, 700) + 44; fillRR(cx, 548, ww, 54, 27, '#efebe3'); text(w, cx + ww / 2, 585, { size: 30, weight: 700, color: UI.ink, align: 'center' }); cx += ww + 14; } }
  const ctaT = S.since('cta');
  if (o.cta) { button(34, 620, o.ctaW || 220, 80, o.cta, acc, '#ffffff', ctaT >= 0 ? clamp(ctaT / 0.25) : 0); ripple(34 + (o.ctaW || 220) / 2, 660, ctaT); }
  bars(34, 740, [SW - 68, SW - 120, SW - 90], 12, 18, '#ebe6dc');
  // chat launcher pops up
  if (chT >= 0) {
    const pk = pop(chT);
    c.save(); c.translate(SW - 90, SH - 110); c.scale(pk, pk);
    softShadow(0, 46, 60, 14, 0.25);
    circle(0, 0, 54, acc); icon('chat', 0, 2, 44, '#ffffff');
    c.restore();
    const bT = chT - 0.25;
    if (bT > 0) {
      const a = E.out(clamp(bT / 0.3));
      c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 20);
      const label = o.chatLabel || L('Chat');
      const w = tw(label, 30, 700) + 50;
      bubble(SW - 150 - w, SH - 200, w, 70, 'me', '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(SW - 150 - w, SH - 200, w, 70, 26); c.stroke();
      text(label, SW - 150 - w / 2, SH - 154, { size: 30, weight: 700, color: acc, align: 'center' });
      c.restore();
    }
  }
}
function plant(x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 6; i++) { c.save(); c.rotate(-0.8 + i * 0.32); c.fillStyle = i % 2 ? '#4f9a6a' : '#3f8a5a'; ellipse(0, -60, 18, 60); c.fill(); c.restore(); }
  poly([-36, -6, 36, -6, 28, 50, -28, 50], '#f0e6da'); c.restore();
}

// a paper cup with a sleeve and a lid (the cafe's menu and order ticket)
function cupIcon(x, y, k, col) {
  c.save(); c.translate(x, y); c.scale(k, k);
  poly([-30, -44, 30, -44, 23, 40, -23, 40], '#ffffff'); c.strokeStyle = '#e2d9c8'; c.lineWidth = 3; c.stroke();
  poly([-28, -20, 28, -20, 25, 16, -25, 16], col); fillRR(-34, -56, 68, 14, 6, '#e9dfcc'); fillRR(-24, -64, 48, 10, 5, '#e9dfcc');
  c.restore();
}
// menu: the shop's own website with its menu; o.title, o.items; events add, order (placed)
// a roast on a plate (`kind: "roast"`) or a loaf (`kind: "loaf"`) for the menu and the order ticket
function foodIcon(x, y, s, kind) {
  c.save(); c.translate(x, y); c.scale(s, s);
  if (kind === 'loaf') { fillRR(-46, -28, 92, 54, 27, '#d9a25f'); for (const d of [-22, 0, 22]) line(d - 6, -20, d + 6, -2, '#b9844a', 5); }
  else { c.fillStyle = '#e6dfd2'; ellipse(0, 22, 54, 10); c.fill(); c.fillStyle = '#c9803f'; ellipse(-4, -4, 40, 26); c.fill(); c.fillStyle = '#dba05c'; ellipse(-14, -12, 16, 9); c.fill(); line(30, -6, 48, -24, '#c9803f', 12); circle(50, -26, 7, '#fbf6ec'); }
  c.restore();
}
function menu(S, o, k) {
  const t = S.t, adT = S.since('add'), orT = S.since('order');
  const acc = o.accent || '#d9624a';
  c.fillStyle = '#fffaf4'; c.fillRect(0, 0, SW, SH); statusBar(false);
  fillRR(24, 76, SW - 48, 56, 28, '#efebe3'); icon('globe', 56, 104, 26, UI.sub); bars(84, 98, [150], 12, 0, '#cfc9bd');
  text(o.title || '', 34, 200, { size: 44, weight: 700, color: UI.ink, fam: FONT.display });
  fillRR(34, 226, 140, 48, 24, acc); text(L('Menu'), 104, 259, { size: 26, weight: 700, color: '#ffffff', align: 'center' });
  fillRR(186, 226, 150, 48, 24, rgba(acc, 0.12)); text(L('Pickup'), 261, 259, { size: 26, weight: 700, color: acc, align: 'center' });
  const n = o.items || 3;
  for (let i = 0; i < n; i++) {
    const y = 300 + i * 170;
    fillRR(24, y, SW - 48, 150, 24, '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(24, y, SW - 48, 150, 24); c.stroke();
    fillRR(40, y + 16, 118, 118, 20, '#fbf1e2');
    if (o.kind === 'cup') cupIcon(99, y + 84, 0.7 + i * 0.12, acc); else if (o.kind === 'roast' || o.kind === 'loaf') foodIcon(99, y + 78, 0.9, o.kind); else {
      c.fillStyle = '#e6b866'; ellipse(99, y + 66, 44, 20); c.fill(); c.fillStyle = '#7bbf6a'; ellipse(99, y + 76, 46, 6); c.fill(); c.fillStyle = ['#d9624a', '#f2d36b', '#c9805a'][i % 3]; ellipse(99, y + 84, 42, 6); c.fill(); c.fillStyle = '#d9a54f'; ellipse(99, y + 96, 44, 11); c.fill();
    }
    bars(178, y + 40, [150, 110], 12, 16, '#dcd8ce');
    const added = i === (o.pickIndex ?? 0) && adT >= 0;
    const pk = added ? 1 + 0.15 * wob(adT, 18, 6) : 1;
    c.save(); c.translate(SW - 80, y + 75); c.scale(pk, pk);
    circle(0, 0, 32, added ? '#23a26b' : rgba(acc, 0.14));
    if (added) icon('check', 0, 0, 30, '#ffffff'); else { line(-12, 0, 12, 0, acc, 5); line(0, -12, 0, 12, acc, 5); }
    c.restore();
    if (i === (o.pickIndex ?? 0)) { ripple(SW - 80, y + 75, adT); finger(SW - 80, y + 85, adT, o.skin); }
  }
  // order bar
  const placed = orT >= 0.15;
  if (adT >= 0) {
    const a = E.out(clamp(adT / 0.35));
    c.save(); c.translate(0, (1 - a) * 160);
    button(24, SH - 140, SW - 48, 100, L('Order'), placed ? '#23a26b' : acc, '#ffffff', orT >= 0 ? clamp(orT / 0.3) : 0);
    if (placed) icon('check', 90, SH - 90, 36, '#ffffff');
    icon('bag', SW - 90, SH - 90, 34, '#ffffff');
    ripple(SW / 2, SH - 90, orT);
    c.restore();
    finger(SW / 2 + 60, SH - 80, orT, o.skin);
  }
}

// profile: a plain "Google profile" style card (the words are plain, no logo, no stars, no counts)
function profile(S, o, k) {
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  fillRR(24, 90, SW - 48, 300, 26, o.heroBg || '#d6e4ec');
  text(o.title || '', 34, 460, { size: 44, weight: 700, color: UI.ink });
  if (o.facts) { profileFacts(S, o); return; }
  bars(34, 490, [260, 200], 14, 16, '#dcd8ce');
  const btn = ['phone', 'pin', 'globe'];
  btn.forEach((b, i) => { circle(90 + i * 130, 640, 44, rgba(o.accent || UI.blue, 0.14)); icon(b, 90 + i * 130, 640, 36, o.accent || UI.blue); });
}

// profile with `facts: true` (set 16): `photos: true` three bouquets in the header (else a grey box with a cross), `hoursText`
// the hours in words (else a dashed blank with a cross); events `photos`, `hours` bring each one in, `miss` shakes the gap
function profileFacts(S, o) {
  const pT = o.shown ? 9 : S.since('photos'), hT = o.shown ? 9 : S.since('hours'), mT = S.since('miss'), acc = o.accent || UI.blue, sx = Math.sin(mT * 50) * 9 * (mT >= 0 ? Math.exp(-mT * 6) : 0);
  const cross = (x, y, r) => { circle(x, y, r + 12, UI.red); line(x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5, '#ffffff', 8); line(x + r * 0.5, y - r * 0.5, x - r * 0.5, y + r * 0.5, '#ffffff', 8); };
  if (o.photos) { const k = pop(pT); if (pT >= 0) for (let i = 0; i < 3; i++) { const x = 40 + i * ((SW - 80) / 3), w = (SW - 80) / 3 - 10; c.save(); c.translate(x + w / 2, 240); c.scale(k, k); fillRR(-w / 2, -130, w, 260, 18, ['#fbe3df', '#e3eef7', '#f7edcf'][i]); for (let j = 0; j < 7; j++) { const a = j * 0.9 + i, r = j ? 36 : 0; for (let q = 0; q < 5; q++) circle(Math.cos(a) * r + Math.cos(q * 1.256) * 13, -34 + Math.sin(a) * r + Math.sin(q * 1.256) * 13, 11, ['#e86a8a', '#f2b134', '#b9a6f0', '#d9483b', '#ff8a5c'][(j + i) % 5]); circle(Math.cos(a) * r, -34 + Math.sin(a) * r, 8, '#f6d36b'); } poly([-38, 12, 38, 12, 14, 104, -14, 104], '#cdb58a'); c.restore(); } }
  else { c.save(); c.translate(o.missing === 'photos' ? sx : 0, 0); c.strokeStyle = '#b9b4a8'; c.lineWidth = 5; c.setLineDash([16, 12]); rr(44, 110, SW - 88, 260, 20); c.stroke(); c.setLineDash([]); if (o.missing === 'photos') cross(SW / 2, 240, 34); else { circle(SW * 0.3, 210, 26, '#ffffff'); poly([70, 350, SW * 0.36, 230, SW * 0.55, 310, SW * 0.7, 250, SW - 70, 350], '#ffffff'); } c.restore(); }
  bars(34, 490, [220], 14, 16, '#dcd8ce');
  c.save(); c.translate(o.missing === 'hours' ? sx : 0, 0); fillRR(24, 548, SW - 48, 120, 24, '#ffffff'); c.strokeStyle = UI.line; c.lineWidth = 2; rr(24, 548, SW - 48, 120, 24); c.stroke(); circle(82, 608, 32, rgba(acc, 0.14)); c.strokeStyle = acc; c.lineWidth = 5; c.beginPath(); c.arc(82, 608, 18, 0, TAU); c.stroke(); line(82, 608, 82, 596, acc, 5); line(82, 608, 91, 612, acc, 5);
  if (o.hoursText) { if (hT >= 0) { const k = pop(hT); c.save(); c.translate(134, 608); c.scale(k, k); text(o.hoursText, 0, 14, { size: 40, weight: 700, color: '#23a26b' }); c.restore(); } }
  else if (o.missing === 'hours') { for (let i = 0; i < 6; i++) fillRR(136 + i * 36, 602, 20, 10, 5, '#b9b4a8'); cross(SW - 80, 608, 24); } else bars(136, 594, [170], 14, 12, '#dcd8ce');
  c.restore();
  ['phone', 'pin', 'globe'].forEach((b, i) => { circle(90 + i * 130, 760, 44, rgba(acc, 0.14)); icon(b, 90 + i * 130, 760, 36, acc); });
}

// video (set 16): a how-to video playing: somebody trims a neat head of hair with one easy snip; no words
function video(S, o) {
  const t = S.t; c.fillStyle = '#0f1118'; c.fillRect(0, 0, SW, SH); statusBar(true);
  fillRR(0, 150, SW, 470, 0, o.bg || '#e2ad4b'); c.save(); c.beginPath(); c.rect(0, 150, SW, 470); c.clip();
  fillRR(SW / 2 - 130, 520, 260, 200, 70, '#fbf6ec'); fillRR(SW / 2 - 30, 470, 60, 80, 20, '#c98f6a'); ellipse(SW / 2, 400, 82, 92, '#dba583'); c.fillStyle = '#22160f'; c.beginPath(); c.arc(SW / 2, 384, 90, Math.PI, 0); c.quadraticCurveTo(SW / 2 + 40, 350, SW / 2 - 90, 384); c.fill();
  for (const d of [-28, 28]) circle(SW / 2 + d, 406, 7, '#22160f'); c.strokeStyle = '#6b3028'; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.arc(SW / 2, 428, 26, 0.3, Math.PI - 0.3); c.stroke();
  c.save(); c.translate(SW / 2 + 118, 330 + Math.sin(t * 3) * 12); c.rotate(-1.2 + Math.sin(t * 8) * 0.08); icon('scissors', 0, 0, 90, '#c8453a'); c.restore(); c.restore();
  const k = (0.2 + t * 0.03) % 1; fillRR(24, 650, SW - 48, 12, 6, '#3a3f50'); fillRR(24, 650, (SW - 48) * k, 12, 6, '#e0483d'); circle(24 + (SW - 48) * k, 656, 14, '#e0483d');
  circle(SW / 2, 740, 48, '#ffffff'); fillRR(SW / 2 - 18, 720, 12, 40, 3, '#0f1118'); fillRR(SW / 2 + 6, 720, 12, 40, 3, '#0f1118'); bars(34, 840, [SW - 160, SW - 240], 16, 18, '#3a3f50');
}

// ---- owner tools (set 6): hours, invoice, customers, review, report, scan, list, locked
function page(o, ic, acc) {
  c.fillStyle = UI.bg; c.fillRect(0, 0, SW, SH); statusBar(false);
  header(o.title, o.sub, { icon: o.icon || ic, iconBg: rgba(acc, 0.15), iconCol: acc });
}
function pill(label, y, T, col = '#23a26b') {
  if (T < 0) return;
  const pk = pop(T), w = tw(label, 34, 700) + 110;
  c.save(); c.translate(SW / 2, y); c.scale(pk, pk); fillRR(-w / 2, -40, w, 80, 40, col); icon('check', -w / 2 + 44, 0, 32, '#ffffff'); text(label, 22, 12, { size: 34, weight: 700, color: '#ffffff', align: 'center' }); c.restore();
}
// hours: the owner's own hours page. o.title, o.sub, o.row (the day that flips), o.rowLabel, o.closed, o.savedLabel; events flip, save
function hours(S, o, k) {
  const acc = o.accent || '#2f6bd8', fT = o.closed ? 9 : S.since('flip'), svT = o.closed ? 9 : S.since('save');
  page(o, 'cal', acc);
  for (let i = 0; i < 5; i++) {
    const y = 226 + i * 104, me = i === (o.row ?? 0), kk = me && fT >= 0 ? E.out(clamp(fT / 0.25)) : 0, sx = SW - 150;
    fillRR(24, y, SW - 48, 90, 22, '#ffffff');
    if (me && o.rowLabel) text(o.rowLabel, 48, y + 56, { size: 32, weight: 700, color: UI.ink }); else bars(48, y + 38, [150 + (i % 3) * 30], 16, 0, '#dcd8ce');
    fillRR(sx, y + 22, 102, 46, 23, mix('#23a26b', '#c9c5bb', kk)); circle(sx + 79 - 56 * kk, y + 45, 18, '#ffffff');
    if (me) { text(kk > 0.5 ? L('Closed') : L('Open'), sx - 18, y + 55, { size: 26, weight: 700, color: kk > 0.5 ? UI.red : '#23a26b', align: 'right' }); if (!o.closed) { ripple(sx + 51, y + 45, fT); finger(sx + 70, y + 60, fT, o.skin); } }
  }
  pill(o.savedLabel || L('Confirmed'), 226 + 5 * 104 + 60, svT);
}
// invoice: an invoice made on the phone. o.title, o.sub, o.lines, o.sentLabel, o.paidLabel, o.sent, o.paid; events l0.., total, send, paid
function invoice(S, o, k) {
  const acc = o.accent || '#2f6bd8', done = o.sent || o.paid, n = o.lines ?? 2;
  page(o, 'doc', acc);
  fillRR(24, 226, SW - 48, 300 + n * 74, 22, '#ffffff');
  bars(48, 258, [170], 18, 0, '#3a3f4a'); bars(48, 296, [240, 200], 10, 12, '#dcd8ce'); line(48, 356, SW - 48, 356, UI.line, 2, 'butt');
  for (let i = 0; i < n; i++) {
    const T = done ? 9 : S.since('l' + i), kk = T < 0 ? 0 : clamp(T / 0.5), y = 386 + i * 74;
    if (kk > 0) { fillRR(48, y, 210 * kk, 16, 8, '#3a3f4a'); fillRR(48, y + 28, 140 * kk, 10, 5, '#dcd8ce'); }
    if (kk >= 1) fillRR(SW - 48 - 70, y, 70, 16, 8, '#6b6f80');
    if (kk > 0 && kk < 1 && Math.sin(S.t * 16) > 0) fillRR(52 + 210 * kk, y - 8, 5, 32, 2, acc);
  }
  const yT = 386 + n * 74 + 30, tT = done ? 9 : S.since('total');
  line(48, yT - 20, SW - 48, yT - 20, UI.line, 2, 'butt'); fillRR(48, yT + 8, 90, 20, 8, UI.ink);
  if (tT >= 0) { const pk = pop(tT); fillRR(SW - 48 - 130 * pk, yT, 130 * pk, 34, 12, acc); }
  const sdT = done ? 9 : S.since('send'), sent = sdT >= 0.25, by = yT + 110, lab = sent ? (o.sentLabel || '') : '';
  button(24, by, SW - 48, 96, lab, sent ? '#23a26b' : acc, '#ffffff', sdT >= 0 ? clamp(sdT / 0.3) : 0);
  icon(sent ? 'check' : 'up', sent && lab ? SW / 2 - tw(lab, 30, 700) / 2 - 34 : SW / 2, by + 48, 34, '#ffffff');
  if (!done) { ripple(SW / 2, by + 48, sdT); finger(SW / 2 + 40, by + 70, sdT, o.skin); }
  const pdT = o.paid ? 9 : S.since('paid');
  if (pdT >= 0) {
    const pk = pop(pdT), lb = o.paidLabel || 'paid', w = tw(lb, 64, 800) + 60;
    c.save(); c.translate(SW / 2 + 40, 470); c.rotate(-0.16); c.scale(lerp(1.6, 1, clamp(pdT / 0.18)) * (pk > 0 ? 1 : 0), lerp(1.6, 1, clamp(pdT / 0.18))); c.globalAlpha = clamp(pdT / 0.12);
    fillRR(-w / 2, -54, w, 108, 18, rgba('#ffffff', 0.9)); c.strokeStyle = '#23a26b'; c.lineWidth = 8; rr(-w / 2, -54, w, 108, 18); c.stroke(); text(lb, 0, 22, { size: 64, weight: 800, color: '#23a26b', align: 'center' }); c.restore();
    if (!o.paid) ripple(SW / 2, 470, pdT, '#23a26b');
  }
}
// customers: one list of customers. o.title, o.sub, o.rows [{icon, ev, isNew}], o.old (rows already there); events: each row's ev, call
function customers(S, o, k) {
  const acc = o.accent || '#2f6bd8', rows = o.rows || [], clT = S.since('call');
  page(o, 'user', acc);
  const total = rows.length + (o.old ?? 2);
  for (let i = 0; i < total; i++) {
    const r = rows[i], y = 226 + i * 138, T = r && r.ev ? S.since(r.ev) : 9;
    if (T < 0) continue;
    const a = E.out(clamp(T / 0.4));
    c.save(); c.globalAlpha = a; c.translate((1 - a) * -80, 0);
    fillRR(24, y, SW - 48, 122, 22, '#ffffff'); if (r && r.isNew) { c.strokeStyle = acc; c.lineWidth = 3; rr(24, y, SW - 48, 122, 22); c.stroke(); }
    circle(78, y + 61, 30, r ? rgba(acc, 0.16) : '#e6e2d9'); if (r) icon(r.icon || 'user', 78, y + 61, 30, acc);
    bars(124, y + 36, [150 + (i % 2) * 40, 210 - (i % 3) * 30], 13, 18, r ? '#3a3f4a' : '#dcd8ce');
    if (r && r.isNew) { const w = tw(L('New'), 22, 700) + 28; fillRR(44, y - 16, w, 34, 17, acc); text(L('New'), 58, y + 9, { size: 22, weight: 700, color: '#ffffff' }); }
    if (r) { circle(SW - 76, y + 61, 30, i === 0 && clT >= 0 ? '#23a26b' : rgba('#23a26b', 0.14)); icon('phone', SW - 76, y + 61, 28, i === 0 && clT >= 0 ? '#ffffff' : '#23a26b'); }
    c.restore();
  }
  ripple(SW - 76, 226 + 61, clT); finger(SW - 56, 226 + 80, clT, o.skin);
}
// review: the review request a customer gets. o.title, o.sub, o.reviewLabel, o.privateLabel, o.typed; events private, type, send
function review(S, o, k) {
  const acc = o.accent || '#2f6bd8', pvT = o.opened ? 9 : S.since('private'), tyT = S.since('type'), sdT = S.since('send');
  page(o, 'mail', acc);
  fillRR(24, 226, SW - 48, 420, 22, '#ffffff');
  const rtT = S.since('rate'), low = rtT >= 0 ? E.out(clamp(rtT / 0.3)) : 0;
  for (let i = 0; i < 5; i++) icon('star', SW / 2 - 124 + i * 62, 296, 44, i ? mix('#e9c46a', '#dedad0', low) : mix('#e9c46a', '#e0483d', low));
  bars(74, 350, [SW - 148], 12, 0, '#e1ddd3'); bars(114, 376, [SW - 228], 12, 0, '#e1ddd3');
  button(48, 420, SW - 96, 86, o.reviewLabel || '', acc, '#ffffff');
  if (o.single) return;
  const hl = pvT >= 0 ? E.out(clamp(pvT / 0.25)) : 0;
  fillRR(48, 530, SW - 96, 86, 43, mix('#ffffff', UI.ink, hl)); c.strokeStyle = UI.ink; c.lineWidth = 3; rr(48, 530, SW - 96, 86, 43); c.stroke();
  text(o.privateLabel || '', SW / 2, 584, { size: 28, weight: 700, color: mix(UI.ink, '#ffffff', hl), align: 'center' });
  ripple(SW / 2, 573, pvT); finger(SW / 2 + 60, 596, pvT, o.skin);
  if (pvT >= 0.3) {
    const a = E.out(clamp((pvT - 0.3) / 0.35)), sent = sdT >= 0.2;
    c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 40);
    fillRR(24, 676, SW - 48, 150, 22, '#ffffff'); c.strokeStyle = sent ? '#23a26b' : UI.ink; c.lineWidth = 3; rr(24, 676, SW - 48, 150, 22); c.stroke();
    const full = o.typed || '', n = tyT < 0 ? 0 : Math.min(full.length, Math.floor(tyT * 16)), shown = full.slice(0, n);
    if (n === full.length) text(full, 48, 742, { size: 32, weight: 600, color: UI.ink });
    else if (n) { text(full, -9999, 0, { size: 1 }); c.font = `600 32px ${FONT.ui}`; c.fillStyle = UI.ink; c.textAlign = 'left'; c.fillText(shown, 48, 742); }
    if (tyT >= 0 && n < full.length && Math.sin(S.t * 16) > 0) fillRR(52 + tw(shown, 32, 600), 712, 4, 40, 2, acc);
    circle(SW - 76, 782, 28, sent ? '#23a26b' : acc); icon(sent ? 'check' : 'up', SW - 76, 782, 28, '#ffffff'); ripple(SW - 76, 782, sdT);
    c.restore();
  }
}
// report: the one page monthly report. o.title, o.sub, o.stats [{big, label, ev}] (up to 3), o.bars, o.late (bars lit with the second stat)
function report(S, o, k) {
  const acc = o.accent || '#2f6bd8', st = o.stats || [], T = (i) => (st[i] ? (st[i].ev ? S.since(st[i].ev) : 9) : -1);
  page(o, 'doc', acc);
  fillRR(24, 226, SW - 48, SH - 270, 22, '#ffffff');
  if (T(0) >= 0) { const pk = pop(T(0)); c.save(); c.translate(52, 350); c.scale(pk, pk); text(st[0].big, 0, 0, { size: 104, weight: 800, color: acc }); const bw0 = tw(st[0].big, 104, 800) + 18, av = SW - 100 - bw0, L = st[0].label, sp = L.indexOf(' ');
    if (tw(L, 36, 700) <= av || sp < 0) text(L, bw0, 0, { size: Math.min(36, 36 * av / Math.max(1, tw(L, 36, 700))), weight: 700, color: UI.ink });
    else { const l1 = L.slice(0, sp), l2 = L.slice(sp + 1), ls = Math.min(32, 32 * av / Math.max(1, tw(l1, 32, 700), tw(l2, 32, 700))); // a long label takes two lines beside the number
      text(l1, bw0, -40, { size: ls, weight: 700, color: UI.ink }); text(l2, bw0, 0, { size: ls, weight: 700, color: UI.ink }); }
    c.restore(); }
  const nb = o.bars ?? 12, late = o.late ?? 8, bw = (SW - 104) / nb, gT = T(0);
  for (let i = 0; i < nb; i++) {
    const h = (30 + ((i * 37) % 50) + (i >= nb - late ? 60 : 0)) * (gT < 0 ? 0 : E.out(clamp((gT - 0.2 - i * 0.03) / 0.4))), lit = i >= nb - late && T(1) >= 0 ? E.out(clamp(T(1) / 0.3)) : 0;
    fillRR(52 + i * bw, 560 - h, bw - 8, h, 6, mix('#d5dae6', acc, lit));
  }
  line(52, 562, SW - 52, 562, UI.line, 2, 'butt');
  [1, 2].forEach((i) => {
    if (T(i) < 0) return; const pk = pop(T(i)), y = 668 + (i - 1) * 110, col = i === 2 ? '#23a26b' : acc;
    c.save(); c.translate(52, y); c.scale(pk, pk); text(st[i].big, 0, 0, { size: 72, weight: 800, color: col }); const bwi = tw(st[i].big, 72, 800) + 16, under = bwi + tw(st[i].label, 32, 700) > SW - 100; // a long pair stacks: the label goes under the big word
    text(st[i].label, under ? 2 : bwi, under ? 46 : -4, { size: under ? 30 : 32, weight: 700, color: UI.ink }); c.restore();
  });
}
// scan: the phone camera over a printed code card. o.label; events found
function scan(S, o, k) {
  const fT = S.since('found'), f = fT >= 0 ? E.out(clamp(fT / 0.25)) : 0, x0 = 109, y0 = 300, m = 14, n = 15;
  c.fillStyle = '#14161d'; c.fillRect(0, 0, SW, SH); statusBar(true);
  c.fillStyle = '#3a3128'; c.fillRect(0, 150, SW, 620);
  c.save(); c.translate(SW / 2, 420); c.rotate(Math.sin(S.t * 1.3) * 0.012); c.translate(-SW / 2, -420);
  fillRR(74, 236, 300, 400, 18, '#f6f1e6');
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const corner = (i < 5 && j < 5) || (i < 5 && j >= n - 5) || (i >= n - 5 && j < 5);
    if (!corner && ((i * 7 + j * 13 + i * j * 3 + (i ^ j)) % 5 < 2)) fillRR(x0 + j * m, y0 + i * m, m, m, 2, '#16192a');
  }
  [[0, 0], [0, n - 5], [n - 5, 0]].forEach(([i, j]) => { fillRR(x0 + j * m, y0 + i * m, 5 * m, 5 * m, 8, '#16192a'); fillRR(x0 + (j + 1) * m, y0 + (i + 1) * m, 3 * m, 3 * m, 5, '#f6f1e6'); fillRR(x0 + (j + 1.6) * m, y0 + (i + 1.6) * m, 1.8 * m, 1.8 * m, 3, '#16192a'); });
  bars(144, 560, [160, 110], 12, 14, '#cfc6b4');
  c.restore();
  const col = mix('#ffffff', '#3ddc84', f), b = 40, L = x0 - 26 + (1 - f) * -10, Tp = y0 - 26 - (1 - f) * 10, Rr = x0 + n * m + 26 + (1 - f) * 10, B = y0 + n * m + 26 + (1 - f) * 10;
  [[L, Tp, 1, 1], [Rr, Tp, -1, 1], [L, B, 1, -1], [Rr, B, -1, -1]].forEach(([x, y, dx, dy]) => { line(x, y, x + b * dx, y, col, 7); line(x, y, x, y + b * dy, col, 7); });
  if (fT < 0) { const yy = y0 + (0.5 + 0.5 * Math.sin(S.t * 3)) * n * m; line(x0 - 10, yy, x0 + n * m + 10, yy, rgba('#ffffff', 0.7), 4); }
  pill(o.label || L('Open'), 820, fT);
}
// list: a short page whose lines get a check. o.title, o.sub, o.icon, o.rows [{label, ev}]
function list(S, o, k) {
  const acc = o.accent || '#2f6bd8';
  page(o, 'doc', acc);
  (o.rows || []).forEach((r, i) => {
    // `bad: true` marks the row in red with a bar instead of a green check; a long label shrinks to fit the row
    const y = 236 + i * 136, T = r.ev ? S.since(r.ev) : 9, pk = T < 0 ? 0 : pop(T), col = r.bad ? UI.red : '#23a26b';
    fillRR(24, y, SW - 48, 118, 22, '#ffffff'); if (pk > 0) { c.strokeStyle = rgba(col, clamp(pk)); c.lineWidth = 3; rr(24, y, SW - 48, 118, 22); c.stroke(); }
    circle(78, y + 59, 28, '#e6e2d9'); if (pk > 0) { c.save(); c.translate(78, y + 59); c.scale(pk, pk); circle(0, 0, 28, col); if (r.bad) { fillRR(-4, -15, 8, 19, 3, '#ffffff'); circle(0, 12, 4.5, '#ffffff'); } else icon('check', 0, 0, 30, '#ffffff'); c.restore(); }
    if (r.label) { const sz = Math.min(34, Math.floor(34 * (SW - 164) / tw(r.label, 34, 700))); text(r.label, 124, y + 59 + sz * 0.35, { size: sz, weight: 700, color: UI.ink }); } else bars(124, y + 40, [220, 160], 13, 16, '#dcd8ce');
  });
}
// locked: a login that will not open. o.title; events try (the field shakes and turns red)
function locked(S, o, k) {
  const acc = o.accent || '#2f6bd8', tT = S.since('try'), sh = tT >= 0 && tT < 0.5 ? Math.sin(tT * 40) * 14 * (1 - tT / 0.5) : 0, bad = tT >= 0;
  c.fillStyle = '#ece8df'; c.fillRect(0, 0, SW, SH); statusBar(false);
  if (o.title) text(o.title, SW / 2, 190, { size: 40, weight: 700, color: UI.ink, align: 'center', fam: FONT.display });
  circle(SW / 2, 360, 84, bad ? rgba(UI.red, 0.14) : '#ffffff'); icon('lock', SW / 2, 356, 92, bad ? UI.red : '#6b6f80');
  c.save(); c.translate(sh, 0);
  fillRR(40, 500, SW - 80, 92, 22, '#ffffff'); c.strokeStyle = bad ? UI.red : UI.line; c.lineWidth = bad ? 4 : 2; rr(40, 500, SW - 80, 92, 22); c.stroke();
  for (let i = 0; i < 7; i++) circle(78 + i * 30, 546, 8, '#3a3f4a');
  c.restore();
  button(40, 624, SW - 80, 92, '', bad ? '#b9b4a8' : acc, '#ffffff', tT >= 0 ? clamp(tT / 0.3) : 0); icon('key', SW / 2, 670, 40, '#ffffff');
  ripple(SW / 2, 670, tT);
}

// transcript: the written record of one call. o.title, o.lines: [{ev, text, who: "ai"|"caller", mark}]; each line
// appears on its event; `mark: true` runs a highlighter under it
function transcript(S, o, k) {
  const acc = o.accent || '#2f6bd8';
  page(o, 'doc', acc);
  fillRR(24, 226, SW - 48, 96, 22, '#ffffff'); icon('phone', 74, 274, 34, acc);
  for (let i = 0; i < 22; i++) { const hh = 10 + Math.abs(Math.sin(i * 1.7) * Math.sin(i * 0.6 + 1)) * 50; fillRR(116 + i * 17, 274 - hh / 2, 8, hh, 4, i < 22 * clamp(S.t / 2 % 1.4) ? acc : '#d8d3c8'); }
  let y = 356;
  (o.lines || []).forEach((r) => {
    const T = r.ev ? S.since(r.ev) : 9; if (T < 0) return;
    const a = clamp(T / 0.25), me = r.who !== 'ai', big = r.size || 56, h = r.text ? (r.text2 ? 150 : 100) : 80;
    c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 16);
    if (r.text) {
      // a line of the caller's own words: the key word large with a highlighter run under it, the rest below
      fillRR(24, y, SW - 48, h, 22, '#ffffff'); fillRR(24, y + 18, 8, h - 36, 4, me ? '#cfc9bd' : acc);
      if (r.mark) { const mk = clamp((T - 0.25) / 0.45); fillRR(50, y + 28, (tw(r.text, big, 700) + 20) * mk, big * 0.86, 10, rgba(o.markColor || '#ffd84a', 0.8)); }
      text(r.text, 60, y + 24 + big * 0.74, { size: big, weight: 700, color: UI.ink });
      if (r.text2) text(r.text2, 60, y + 124, { size: 34, weight: 600, color: UI.sub });
    } else { circle(58, y + h / 2, 22, me ? '#e6e2d9' : acc); if (!me) icon('chat', 58, y + h / 2, 24, '#ffffff'); bars(104, y + h / 2 - 16, [r.w || 300, (r.w || 300) * 0.6], 12, 20, '#dcd8ce'); }
    c.restore(); y += h + 14;
  });
}
// money: the owner's money page, no amounts: three lines with bars. o.title, o.inLabel, o.outLabel, o.leftLabel; events in, out, left
function money(S, o, k) {
  const acc = o.accent || '#2f6bd8';
  page(o, 'doc', acc);
  const rows = [[o.inLabel, 'in', '#23a26b', 0.82, 1], [o.outLabel, 'out', UI.red, 0.56, -1], [o.leftLabel, 'left', acc, 0.3, 0]];
  rows.forEach(([label, ev, col, len, dir], i) => {
    const y = 236 + i * 186, T = S.since(ev), a = T < 0 ? 0 : clamp(T / 0.25), g = T < 0 ? 0 : E.out(clamp((T - 0.1) / 0.6));
    fillRR(24, y, SW - 48, 166, 22, '#ffffff'); if (i === 2 && a > 0) { c.strokeStyle = rgba(col, a); c.lineWidth = 4; rr(24, y, SW - 48, 166, 22); c.stroke(); }
    c.save(); c.globalAlpha = 0.25 + 0.75 * a;
    circle(74, y + 54, 28, rgba(col, 0.16)); c.strokeStyle = col; c.lineWidth = 6; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath();
    if (dir) { c.moveTo(74, y + 54 + 13 * dir); c.lineTo(74, y + 54 - 13 * dir); c.moveTo(63, y + 54 - 3 * dir); c.lineTo(74, y + 54 - 14 * dir); c.lineTo(85, y + 54 - 3 * dir); } else { c.moveTo(62, y + 48); c.lineTo(86, y + 48); c.moveTo(62, y + 60); c.lineTo(86, y + 60); }
    c.stroke();
    if (label) text(label, 120, y + 68, { size: 40, weight: 700, color: UI.ink });
    c.restore();
    fillRR(44, y + 112, SW - 88, 26, 13, '#ece8df'); if (g > 0) fillRR(44, y + 112, (SW - 88) * len * g, 26, 13, col);
  });
}
export const SCREENS = { video, money, transcript, search, call, ai, chat, booking, form, order, urgent, email, calendar, lock, website, menu, profile, hours, invoice, customers, review, report, scan, list, locked };

// ------------------------------------------------------------------ the phone body and the hand holding it
export function phoneBody(draw, o) {
  // o: x, y (centre), scale, tilt, skin (hand), hand: true|false, glow colour
  const s = o.scale || 1;
  c.save(); c.translate(o.x, o.y); c.rotate(o.tilt || 0); c.scale(s, s);
  const W = PH.w, H = PH.h;
  softShadow(30, H / 2 + 20, W * 0.62, 40, 0.35);
  if (o.hand !== false) handBack(o.skin || '#e8b48f', W, H, o.sleeve);
  // a long soft shadow to the lower right (lit from the upper left)
  c.save(); c.globalAlpha = 0.22; c.translate(26, 34); fillRR(-W / 2, -H / 2, W, H, PH.r, '#05070f'); c.restore();
  fillRR(-W / 2, -H / 2, W, H, PH.r, o.body || '#16161c');
  fillRR(-W / 2 + 3, -H / 2 + 3, W - 6, H - 6, PH.r - 3, shade(o.body || '#16161c', 0.12));
  fillRR(-W / 2 + 6, -H / 2 + 6, W - 12, H - 12, PH.r - 6, o.body || '#16161c');
  c.save(); c.translate(-SW / 2, -SH / 2);
  rr(0, 0, SW, SH, PH.r - PH.bez); c.clip();
  draw();
  c.restore();
  // island and glass sheen
  fillRR(-60, -H / 2 + 30, 120, 34, 17, '#0b0b10');
  c.save(); rr(-SW / 2, -SH / 2, SW, SH, PH.r - PH.bez); c.clip();
  c.fillStyle = rgba('#ffffff', 0.06); poly([-SW / 2, -SH / 2, -SW / 2 + 160, -SH / 2, -SW / 2 - 100, SH / 2, -SW / 2 - 260, SH / 2]);
  c.restore();
  if (o.hand !== false) handFront(o.skin || '#e8b48f', W, H, o.nails, o.chip);
  c.restore();
}
function handBack(skin, W, H, sleeve) {
  // the palm and wrist sit behind the phone; the wrist leaves the frame at the bottom
  const dk = shade(skin, -0.1);
  c.fillStyle = dk;
  c.beginPath();
  c.moveTo(-W / 2 + 10, H / 2 - 150);
  c.quadraticCurveTo(-W / 2 - 40, H / 2 + 40, -W / 2 + 60, H / 2 + 130);
  c.quadraticCurveTo(-80, H / 2 + 260, -70, H / 2 + 700);
  c.lineTo(230, H / 2 + 700);
  c.quadraticCurveTo(220, H / 2 + 200, W / 2 - 10, H / 2 + 60);
  c.lineTo(W / 2 - 10, H / 2 - 150); c.closePath(); c.fill();
  c.fillStyle = rgba('#000', 0.1); c.beginPath(); c.ellipse(60, H / 2 + 40, 200, 40, 0, 0, TAU); c.fill();
  if (sleeve) {
    c.fillStyle = sleeve; rr(-110, H / 2 + 330, 380, 500, 50); c.fill();
    c.fillStyle = shade(sleeve, -0.18); rr(-110, H / 2 + 330, 380, 34, 17); c.fill();
  }
}
function handFront(skin, W, H, nails, chip) {
  // thumb on the left edge, three finger tips round the right edge; `nails` paints them, `chip: true` chips the thumb's
  c.save(); c.translate(-W / 2 + 8, H / 2 - 140); c.rotate(-0.75);
  rr(-34, -150, 68, 230, 34); c.fillStyle = skin; c.fill();
  if (nails) {
    rr(-22, -146, 44, 58, 20); c.fillStyle = nails; c.fill();
    ellipse(-6, -128, 7, 14, rgba('#ffffff', 0.45));
    if (chip) { c.fillStyle = skin; c.beginPath(); c.moveTo(4, -147); c.lineTo(24, -147); c.lineTo(24, -112); c.lineTo(14, -120); c.lineTo(17, -131); c.lineTo(6, -136); c.closePath(); c.fill(); }
  } else ellipse(0, -112, 20, 26, rgba('#ffffff', 0.28));
  c.restore();
  for (let i = 0; i < 3; i++) {
    const y = H / 2 - 360 + i * 78;
    rr(W / 2 - 22, y, 56, 64, 28); c.fillStyle = i === 2 ? skin : shade(skin, -0.06); c.fill();
    if (nails) { rr(W / 2 + 10, y + 10, 22, 44, 11); c.fillStyle = nails; c.fill(); }
    c.fillStyle = rgba('#000', 0.08); c.fillRect(W / 2 - 22, y + 56, 40, 6);
  }
}
