// january.js (set 16): places and props of the January stories. Same rules as places.js: every place draws depth
// layers through P.layer(z, fn), reads P.tod, P.set and P.S, and never draws words.
import {
  c, TAU, clamp, lerp, mix, rgba, shade, rr, fillRR, poly, circle, ellipse, line, vgrad, softShadow, glow, beam, rng, E,
} from './core.js';
import { tc, sky, skyline, flower } from './places.js';

const PETALS = ['#e86a8a', '#f2b134', '#f6f0e6', '#b9a6f0', '#ff8a5c', '#d9483b'];
const VEIL = (P, col, a) => P.layer(1.7, () => { c.fillStyle = rgba(col, a); c.fillRect(-900, -600, 2900, 3200); });
// boards running away from the camera
function boards(P, y0, a, b) {
  P.layer(0.97, () => {
    c.fillStyle = vgrad(y0, 1920, [a, b]); c.fillRect(-900, y0, 2900, 1100);
    for (let i = -14; i <= 14; i++) line(540 + i * 90, y0, 540 + i * 210, 2100, rgba('#000', 0.12), 4, 'butt');
    c.fillStyle = rgba('#ffffff', 0.08); c.fillRect(-900, y0, 2900, 8);
  });
}

// ---------------------------------------------------------------- props shared with the older places
// a cello standing on its spike; `bow` 0..1 is where the bow is on its stroke (leave it out for no bow)
export function cello(x, y, s = 1, o = {}) {
  c.save(); c.translate(x, y); c.rotate(o.tilt ?? -0.06); c.scale(s, s);
  const w = o.color || '#a8562a', d = shade(w, -0.3);
  line(0, 0, 0, -60, '#c9d2dc', 7);
  c.fillStyle = w; c.beginPath(); c.moveTo(0, -50); c.bezierCurveTo(-150, -50, -140, -210, -76, -236); c.bezierCurveTo(-50, -258, -60, -290, -80, -310);
  c.bezierCurveTo(-110, -390, -50, -420, 0, -420); c.bezierCurveTo(50, -420, 110, -390, 80, -310); c.bezierCurveTo(60, -290, 50, -258, 76, -236); c.bezierCurveTo(140, -210, 150, -50, 0, -50); c.fill();
  c.strokeStyle = d; c.lineWidth = 6; c.stroke();
  c.fillStyle = rgba('#ffffff', 0.12); ellipse(-52, -150, 22, 70); c.fill();
  for (const k of [-1, 1]) { c.strokeStyle = '#2a1510'; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(k * 40, -190); c.bezierCurveTo(k * 62, -220, k * 26, -240, k * 46, -272); c.stroke(); }
  fillRR(-15, -640, 30, 380, 8, '#2a1a16'); fillRR(-16, -150, 32, 74, 8, '#2a1a16'); fillRR(-34, -200, 68, 10, 3, '#e0bf90');
  circle(0, -652, 20, w); for (const k of [-1, 1]) { line(k * 12, -610, k * 36, -616, '#2a1a16', 9); line(k * 12, -586, k * 36, -590, '#2a1a16', 9); }
  for (const k of [-7, -2, 3, 8]) line(k, -630, k, -110, rgba('#f0e6d0', 0.75), 1.6);
  if (o.bow !== undefined) { const bx = lerp(-120, 60, o.bow); line(bx - 60, -222, bx + 250, -240, '#3a2018', 8); line(bx - 56, -212, bx + 246, -230, '#f4ecd6', 5); fillRR(bx + 214, -246, 30, 22, 5, '#1a1210'); }
  c.restore();
}
// flowers in a glass vase, standing on (x, y)
export function vase(x, y, s = 1, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const pts = [[-96, -250], [-52, -310], [0, -338], [54, -306], [98, -246], [-60, -226], [2, -258], [62, -222], [-24, -190], [28, -188]];
  pts.forEach(([fx, fy], i) => { const w = Math.sin(t * 0.9 + i) * 3; line(0, -60, fx + w, fy, '#4f9a5a', 6); });
  for (let i = 0; i < 8; i++) { c.save(); c.translate(0, -130); c.rotate(-1.4 + i * 0.4); ellipse(0, -74, 14, 48, i % 2 ? '#4f9a5a' : '#3a7a48'); c.restore(); }
  pts.forEach(([fx, fy], i) => flower(fx + Math.sin(t * 0.9 + i) * 3, fy, 32, PETALS[i % 6]));
  c.fillStyle = rgba('#d6ecf4', 0.88); poly([-46, -128, 46, -128, 36, 0, -36, 0]); fillRR(-52, -138, 104, 16, 8, '#eef7fa'); fillRR(-34, -62, 68, 58, 6, rgba('#8fc4d6', 0.55));
  c.restore();
}
// wavy lines of smell rising from (x, y)
function whiff(x, y, w, t, col, a = 0.7) {
  c.lineCap = 'round';
  for (let i = 0; i < 4; i++) { const ph = (t * 0.45 + i / 4) % 1, bx = x + (i - 1.5) * w / 3, by = y - ph * 190; c.strokeStyle = rgba(col, a * Math.sin(ph * Math.PI)); c.lineWidth = 11; c.beginPath(); for (let k = 0; k <= 10; k++) { const yy = by - k * 11, xx = bx + Math.sin(k * 0.8 + t * 3 + i) * 15; if (k) c.lineTo(xx, yy); else c.moveTo(xx, yy); } c.stroke(); }
}

// ---------------------------------------------------------------- street overlays (called from street)
// `drive: {ev, dur, x0, x1, done, car}`: a buried front yard: deep snow over the road, a car-shaped hump at `car: x`.
// Event `ev` (default `plow`) drives a truck with a blade across and the snow goes with it; event `dig` uncovers the car.
export function buriedDrive(P) {
  const q = P.set.drive, t = P.t, tod = P.tod, T = P.S.since(q.ev || 'plow'), dT = P.S.since('dig');
  const k = q.done ? 1 : T >= 0 ? E.inOut(clamp(T / (q.dur || 2.2))) : 0, x = lerp(q.x0 ?? -900, q.x1 ?? 2300, k), cut = x + 330;
  const sc = tc('#c3d0ec', '#ece6ee', '#fafcff', tod), sh = tc('#8c9cc8', '#c3b6cc', '#cfdcec', tod), carX = q.car ?? 640;
  const top = (px) => 1420 + Math.sin(px * 0.006 + 1) * 24 + Math.sin(px * 0.017) * 10;
  // the cleared drive, wet and dark
  P.layer(0.958, () => { c.save(); c.beginPath(); c.rect(-900, 1240, Math.max(0, cut + 900), 900); c.clip(); c.fillStyle = tc('#262d47', '#5d5560', '#83868e', tod); c.fillRect(-900, 1352, 2900, 800); for (let i = 0; i < 9; i++) line(-800 + i * 300, 1400 + (i % 3) * 120, -640 + i * 300, 1400 + (i % 3) * 120, rgba('#ffffff', 0.14), 8); c.restore(); });
  // the deep snow still lying to the right of the blade
  P.layer(1.115, () => {
    if (k < 1) {
      c.save(); c.beginPath(); c.rect(Math.max(-900, cut), 1000, 3200, 1200); c.clip();
      c.fillStyle = vgrad(1380, 1920, [sc, sh]); c.beginPath(); c.moveTo(-900, 2200); for (let px = -900; px <= 2300; px += 40) c.lineTo(px, top(px)); c.lineTo(2300, 2200); c.fill();
      c.strokeStyle = rgba('#ffffff', 0.5); c.lineWidth = 7; c.beginPath(); for (let px = -900; px <= 2300; px += 40) { if (px === -900) c.moveTo(px, top(px)); else c.lineTo(px, top(px)); } c.stroke();
      const r = rng(9); for (let i = 0; i < 40; i++) circle(-600 + r() * 2300, 1460 + r() * 400, 2 + r() * 3, rgba('#ffffff', 0.35 + 0.5 * Math.abs(Math.sin(t * 1.4 + i))));
      c.restore();
    }
    // the hump over the car: only the roof line and a mirror tell you that it is a car
    const g = q.done ? 1 : dT >= 0 ? E.in(clamp(dT / 0.55)) : 0;
    if (q.car !== undefined && g < 1) { c.save(); c.translate(carX, 1640 + 90 * g); c.scale(1 + 0.12 * g, 1 - g);
      c.fillStyle = vgrad(-350, 0, [sc, sh]); c.beginPath(); c.moveTo(-430, 20); c.bezierCurveTo(-380, -160, -300, -210, -220, -228); c.bezierCurveTo(-170, -350, -90, -356, 0, -352); c.bezierCurveTo(130, -354, 180, -330, 236, -232); c.bezierCurveTo(320, -214, 380, -150, 430, 20); c.closePath(); c.fill();
      c.strokeStyle = rgba('#ffffff', 0.7); c.lineWidth = 8; c.beginPath(); c.moveTo(-220, -228); c.bezierCurveTo(-170, -350, -90, -356, 0, -352); c.bezierCurveTo(130, -354, 180, -330, 236, -232); c.stroke();
      if (g < 0.1) { line(-120, -352, -140, -420, '#22283a', 6); fillRR(196, -262, 40, 26, 8, '#d9483b'); fillRR(296, -120, 26, 34, 6, '#fff3cf'); }
      c.restore(); }
    if (dT >= 0 && dT < 1) { const r = rng(12); for (let i = 0; i < 26; i++) circle(carX + (r() - 0.5) * 820, 1560 - r() * 260 * Math.sin(dT * 3.1) - 60, 12 + r() * 20, rgba('#ffffff', 0.8 * (1 - dT))); }
  });
  // the truck with its blade, throwing snow ahead of it
  if (T >= 0 && k < 1) P.layer(1.2, () => {
    const y = 1700, b = q.color || '#e07f3e', bob = Math.sin(t * 22) * 2.5; c.save(); c.translate(x, y + bob); c.scale(1.12, 1.12);
    softShadow(0, 0, 330, 26, 0.4);
    fillRR(-300, -170, 330, 120, 12, shade(b, -0.12)); fillRR(-310, -190, 350, 26, 8, shade(b, 0.08));
    poly([20, -290, 150, -290, 196, -180, 262, -170, 268, -50, 20, -50], b); poly([42, -270, 140, -270, 174, -182, 42, -182], tc('#2b3a5e', '#e8b48a', '#a9d3e6', tod));
    fillRR(60, -318, 60, 20, 8, '#ffb52e'); glow(90, -312, 190, '#ffb52e', 0.35 + 0.35 * Math.sin(t * 9));
    c.fillStyle = rgba('#000', 0.14); c.fillRect(-300, -74, 566, 20);
    for (const wx of [-200, 170]) { circle(wx, -34, 56, '#1b1b22'); circle(wx, -34, 23, '#9aa4ae'); }
    line(262, -80, 316, -70, '#3a4050', 16); c.fillStyle = '#ffd23f'; c.beginPath(); c.moveTo(312, -170); c.quadraticCurveTo(376, -86, 320, 6); c.lineTo(296, 6); c.quadraticCurveTo(340, -86, 288, -170); c.closePath(); c.fill();
    glow(266, -120, 200, '#fff3cf', 0.5 * (1 - clamp(tod * 1.6)));
    const r = rng(5); for (let i = 0; i < 34; i++) { const ph = (t * (1.4 + r()) + r()) % 1, a = -0.3 - r() * 1.1, v = 120 + r() * 220; circle(340 + Math.cos(a) * v * ph, -40 + Math.sin(a) * v * ph + 200 * ph * ph, 10 + 18 * r() * (1 - ph), rgba('#ffffff', 0.85 * (1 - ph * 0.7))); }
    c.restore();
  });
}
// `cardoor: {x, y, smell}`: the rear door of the parked car; events `door:open`, `door:shut` (the smell comes out)
export function carDoor(P) {
  const q = P.set.cardoor, S = P.S, t = P.t, oT = S.since('door:open'), sT = S.since('door:shut'), cr = P.set.car || {};
  let k = oT >= 0 ? E.out(clamp(oT / 0.4)) : 0; if (sT >= 0) k *= 1 - E.in(clamp(sT / 0.22));
  if (q.open) k = 1;
  P.layer((cr.z ?? 1.1) + 0.005, () => {
    if (k <= 0) return; c.save(); c.translate(q.x ?? cr.x ?? 500, q.y ?? cr.y ?? 1620);
    poly([-140, -270, -16, -270, -16, -58, -208, -58, -208, -186], '#171a26'); fillRR(-150, -130, 120, 52, 16, '#4a5064'); fillRR(-60, -214, 40, 130, 14, '#4a5064');
    const w = 150 * k; poly([-140, -272, -140 - w, -258, -208 - w, -170, -208 - w, -34, -208, -58, -208, -186], shade(cr.body || '#e9edf2', -0.08)); poly([-146, -258, -140 - w + 8, -246, -200 - w, -180, -206, -186], tc('#2b3a5e', '#e8b48a', '#a9d3e6', P.tod));
    c.restore();
    if (q.smell !== false) whiff((q.x ?? cr.x ?? 500) - 100, (q.y ?? cr.y ?? 1620) - 250, 190, t, '#a8c46a', 0.9 * k);
  });
}

// ---------------------------------------------------------------- places
// trunk: the open back of a car seen from behind. `milk: true` spilt already, event `tip` tips the jug and it spreads;
// `soda: true` the powder and its box; `smell: colour`; `clean: true` a spotless carpet with a shine
export function trunk(P) {
  const s = P.set, t = P.t, tod = P.tod, S = P.S, body = s.body || '#3f6fae', tT = S.since('tip');
  sky(P, { moonX: 860, moonY: 300 }); skyline(P, 760, { seed: 17 });
  P.layer(0.9, () => { c.fillStyle = vgrad(1200, 1920, [tc('#1c2340', '#6a5a68', '#9a9aa0', tod), tc('#12162a', '#463c4c', '#77777e', tod)]); c.fillRect(-900, 1130, 2900, 1200); });
  P.layer(0.96, () => {
    softShadow(540, 1560, 520, 40, 0.45);
    // the raised hatch, and the shell of the car
    poly([170, 330, 910, 330, 1000, 170, 80, 170], shade(body, -0.2)); poly([220, 312, 860, 312, 924, 196, 156, 196], tc('#26325a', '#d99a86', '#b9dcea', tod));
    line(140, 480, 196, 300, '#2b2f3c', 12); line(940, 480, 884, 300, '#2b2f3c', 12);
    c.fillStyle = body; c.beginPath(); c.moveTo(20, 1500); c.lineTo(20, 760); c.quadraticCurveTo(40, 420, 170, 330); c.lineTo(910, 330); c.quadraticCurveTo(1040, 420, 1060, 760); c.lineTo(1060, 1500); c.closePath(); c.fill();
    c.fillStyle = rgba('#ffffff', 0.12); c.fillRect(20, 1130, 1040, 12);
    for (const wx of [70, 850]) fillRR(wx, 1440, 160, 160, 26, '#17181f');
    // the cargo bay
    rr(140, 420, 800, 720, 46); c.fillStyle = '#1b1e2b'; c.fill();
    fillRR(176, 470, 728, 330, 30, '#3a4054'); for (let i = 0; i < 3; i++) { fillRR(196 + i * 236, 440, 216, 330, 34, '#4a5169'); fillRR(256 + i * 236, 410, 96, 66, 24, '#565e78'); fillRR(214 + i * 236, 520, 180, 14, 7, rgba('#ffffff', 0.08)); }
    poly([176, 800, 904, 800, 940, 1136, 140, 1136], s.clean ? '#5c647c' : '#4b5268'); glow(540, 520, 420, '#ffe2b0', 0.28);
    // tail lights, bumper, a blank plate
    for (const lx of [34, 976]) { fillRR(lx, 800, 70, 260, 26, '#c9352c'); fillRR(lx + 12, 830, 46, 70, 16, '#ff8a70'); glow(lx + 35, 900, 160, '#ff5a48', 0.25 * (1 - tod)); }
    fillRR(0, 1140, 1080, 150, 40, shade(body, -0.12)); fillRR(400, 1330, 280, 90, 12, '#eef0f2'); fillRR(430, 1366, 220, 18, 9, '#c3c9d2');
    // the milk
    const m = s.milk ? 1 : tT >= 0 ? clamp((tT - 0.25) / 2.6) : 0, jr = s.milk ? 1 : tT >= 0 ? E.in(clamp(tT / 0.35)) : 0;
    if (m > 0 && !s.clean) {
      c.fillStyle = '#fbfbf6'; const w = 120 + 330 * E.out(m); ellipse(560, 1010, w * 0.86, 30 + 60 * m); c.fill(); ellipse(430, 1050, w * 0.55, 24 + 44 * m); c.fill(); ellipse(720, 1060, w * 0.5, 20 + 46 * m); c.fill();
      c.fillStyle = rgba('#cfd8e4', 0.6); ellipse(600, 1030, w * 0.5, 14 * m + 6); c.fill();
      if (m > 0.35) for (let i = 0; i < 5; i++) { const dx = 330 + i * 104, L = (90 + (i * 53) % 120) * clamp((m - 0.35) / 0.5); fillRR(dx, 1110, 40, L + 26, 20, '#fbfbf6'); const ph = (t * 0.9 + i * 0.23) % 1; circle(dx + 20, 1140 + L + ph * ph * 300, 11 * (1 - ph * 0.4), '#fbfbf6'); }
    }
    if (!s.clean && !s.nojug) { c.save(); c.translate(330, 1086 - 76 * jr); c.rotate(jr * 1.52); c.translate(0, jr * -40);
      if (!jr) softShadow(0, 0, 110, 14, 0.4); fillRR(-90, -268, 180, 274, 38, '#aebccb'); fillRR(-84, -262, 168, 262, 34, '#eaf0f4'); poly([-60, -250, 60, -250, 34, -312, -34, -312], '#eaf0f4'); fillRR(-32, -340, 64, 36, 8, '#3d7ad0'); c.strokeStyle = '#dfe5e6'; c.lineWidth = 22; c.beginPath(); c.moveTo(48, -270); c.quadraticCurveTo(112, -214, 70, -130); c.stroke(); fillRR(-64, -170, 116, 96, 12, '#3d7ad0'); circle(-6, -122, 26, '#ffffff'); c.restore();
      if (jr > 0.7 && m < 0.95) { c.strokeStyle = '#fbfbf6'; c.lineWidth = 40; c.lineCap = 'round'; c.beginPath(); c.moveTo(640, 960); c.quadraticCurveTo(700, 980, 716 + Math.sin(t * 20) * 5, 1040); c.stroke(); } }
    if (s.soda) { const r = rng(6); for (let i = 0; i < 90; i++) circle(250 + r() * 600, 900 + r() * 200, 6 + r() * 14, rgba('#ffffff', 0.9)); c.save(); c.translate(790, 960); c.rotate(0.12); fillRR(-80, -210, 160, 210, 8, '#e98a3a'); fillRR(-80, -210, 160, 50, 8, '#f6d36b'); circle(0, -86, 44, '#fbf6ec'); c.restore(); }
    if (s.clean) for (let i = 0; i < 5; i++) { const k = 0.5 + 0.5 * Math.sin(t * 3 + i * 1.7), x = 270 + i * 132, y = 880 + (i % 2) * 130; c.fillStyle = rgba('#ffffff', 0.9 * k); c.beginPath(); for (let j = 0; j < 8; j++) { const a = j * Math.PI / 4, rr2 = j % 2 ? 5 : 26 * k + 6; c.lineTo(x + Math.cos(a) * rr2, y + Math.sin(a) * rr2); } c.fill(); }
  });
  if (s.smell) P.layer(1.02, () => { whiff(420, 900, 300, t, s.smell, 0.85); whiff(700, 960, 220, t + 1.3, s.smell, 0.7); });
}

// fridge: an open fridge in a dark kitchen with a single lemon on the shelf (`empty: true` no lemon)
export function fridge(P) {
  const s = P.set, t = P.t;
  P.layer(0.85, () => { c.fillStyle = vgrad(0, 1300, ['#1b2a3e', '#22384a']); c.fillRect(-900, -600, 2900, 1900); for (let i = -2; i < 7; i++) fillRR(-60 + i * 250, 60, 236, 330, 10, '#27455a'); fillRR(-900, 940, 1180, 360, 6, '#27455a'); fillRR(-900, 900, 1200, 44, 8, '#c7c3b8'); });
  boards(P, 1300, '#2a3a52', '#151d30');
  P.layer(0.95, () => {
    softShadow(620, 1312, 420, 24, 0.4); fillRR(330, 210, 560, 1100, 34, '#d9e0e6'); fillRR(366, 246, 488, 1020, 20, '#f2fbff');
    c.fillStyle = vgrad(246, 1266, ['#ffffff', '#d3ecf6']); rr(366, 246, 488, 1020, 20); c.fill();
    glow(610, 330, 420, '#e6f7ff', 0.7); fillRR(560, 262, 100, 18, 9, '#ffffff');
    for (const y of [520, 760, 990]) { fillRR(366, y, 488, 16, 4, '#a9cbd8'); c.fillStyle = rgba('#ffffff', 0.7); c.fillRect(366, y, 488, 4); }
    fillRR(386, 1050, 220, 190, 14, rgba('#8fc4d6', 0.5)); fillRR(618, 1050, 220, 190, 14, rgba('#8fc4d6', 0.5));
    if (!s.empty) { c.save(); c.translate(612, 726); c.rotate(-0.12); glow(0, 0, 150, '#ffe25a', 0.35); ellipse(0, 0, 56, 38, '#f7d22e'); ellipse(58, 2, 13, 9, '#e5bd1c'); ellipse(-57, -2, 9, 7, '#e5bd1c'); ellipse(-16, -14, 20, 9, rgba('#ffffff', 0.6)); c.restore(); }
    poly([890, 226, 1120, 150, 1120, 1400, 890, 1300], '#c3ced6'); poly([906, 262, 1096, 200, 1096, 1330, 906, 1258], '#eaf5fa'); for (const y of [480, 760, 1010]) poly([906, y, 1096, y - 20, 1096, y + 50, 906, y + 56], '#b8d6e2');
    beam(610, 300, 420, 1100, 1300, '#dff4ff', 0.14);
  });
  VEIL(P, '#0a1030', 0.06);
}

// tableplace: people sit behind a long table. `kind: "office"` a meeting room at noon (`food: n` sandwiches on boards);
// `kind: "breakfast"` a small kitchen table by a window with `flowers: true` and two cups
export function tableplace(P) {
  const s = P.set, t = P.t, tod = P.tod, br = s.kind === 'breakfast';
  const wall = s.wall || (br ? tc('#2b3a4a', '#e0b090', '#f6e6c6', tod) : tc('#26324a', '#b9a79a', '#dfe8e6', tod));
  sky(P, {}); skyline(P, 1000, { seed: s.seed || 27 });
  P.layer(0.88, () => {
    const wx = br ? 330 : 90, wy = br ? 300 : 260, ww = br ? 420 : 900, wh = br ? 460 : 470;
    c.fillStyle = wall; c.beginPath(); c.rect(-900, -600, 2900, 2000); c.rect(wx, wy, ww, wh); c.fill('evenodd');
    c.strokeStyle = '#fbf6ec'; c.lineWidth = 20; rr(wx, wy, ww, wh, 6); c.stroke(); for (let i = 1; i < (br ? 2 : 4); i++) line(wx + ww * i / (br ? 2 : 4), wy, wx + ww * i / (br ? 2 : 4), wy + wh, '#fbf6ec', 12, 'butt');
    if (br) { for (const [x, d] of [[290, 1], [790, -1]]) { c.fillStyle = s.curtain || '#e98a6a'; c.beginPath(); c.moveTo(x - 50, 250); c.lineTo(x + 50, 250); c.quadraticCurveTo(x + d * 10, 520, x + d * -20, 800); c.lineTo(x - d * 70, 800); c.closePath(); c.fill(); } fillRR(220, 236, 640, 20, 10, '#7a5a44'); line(540, -300, 540, 90, '#7a5a44', 6); poly([440, 170, 640, 170, 590, 80, 490, 80], '#e2ad4b'); glow(540, 190, 260, '#ffd98a', 0.3); fillRR(880, 420, 300, 16, 5, '#a67c52'); for (let i = 0; i < 3; i++) fillRR(900 + i * 70, 350, 50, 70, 12, ['#3f8a96', '#efe7d8', '#d9624a'][i]); }
    else { fillRR(-900, 1000, 2900, 40, 0, shade(wall, -0.12)); beam(540, 730, 800, 1300, 700, '#fff4d0', 0.14); }
  });
  boards(P, 1300, br ? '#d9b48a' : '#b9b2a8', br ? '#a87c56' : '#8d867e');
  // chair backs behind the sitters
  P.layer(0.94, () => { for (const x of s.chairs || []) { fillRR(x - 84, 800, 168, 420, 40, br ? '#8a5a3c' : '#3a4660'); fillRR(x - 62, 824, 124, 340, 28, br ? '#a8744e' : '#4a5a7a'); } });
  P.layer(1.0, () => {
    const y = 1130, tcx = s.table || (br ? '#c98a5a' : '#7a5236');
    softShadow(540, 1540, 560, 40, 0.3);
    if (br) { fillRR(110, y, 860, 46, 20, shade(tcx, 0.12)); fillRR(150, y + 46, 780, 40, 6, shade(tcx, -0.12)); for (const x of [190, 850]) fillRR(x, y + 80, 44, 380, 10, shade(tcx, -0.2)); }
    else { fillRR(-300, y, 1680, 54, 18, shade(tcx, 0.12)); c.fillStyle = tcx; c.fillRect(-280, y + 54, 1640, 330); c.fillStyle = rgba('#000', 0.12); for (let i = 0; i < 6; i++) c.fillRect(-240 + i * 290, y + 90, 230, 240); }
    if (br) { if (s.flowers) vase(s.vaseX ?? 540, y + 14, 1.25, t); for (const x of [290, 790]) { fillRR(x - 36, y - 66, 72, 72, 14, '#fbf6ec'); c.strokeStyle = '#fbf6ec'; c.lineWidth = 11; c.beginPath(); c.arc(x + (x < 540 ? 42 : -42), y - 30, 20, 0, TAU); c.stroke(); for (let i = 0; i < 2; i++) { const ph = (t * 0.5 + i * 0.5) % 1; c.strokeStyle = rgba('#ffffff', 0.6 * Math.sin(ph * Math.PI)); c.lineWidth = 6; c.beginPath(); c.moveTo(x - 12 + i * 24, y - 78 - ph * 40); c.quadraticCurveTo(x + i * 24, y - 100 - ph * 40, x - 12 + i * 24, y - 120 - ph * 40); c.stroke(); } } }
    const n = s.food || 0; if (n) { const per = Math.ceil(n / 2); for (let b = 0; b < 2; b++) { const bx = 300 + b * 480; ellipse(bx, y + 4, 226, 24, '#d9b98a'); ellipse(bx, y - 4, 216, 18, '#ecd3a8'); for (let i = 0; i < per; i++) { const row = i < Math.ceil(per / 2) ? 0 : 1, col = row ? i - Math.ceil(per / 2) : i, x = bx - 130 + col * 130 , yy = y - 26 - row * 66; fillRR(x - 56, yy, 112, 18, 9, '#d9a54f'); fillRR(x - 60, yy - 10, 120, 12, 6, '#7bbf6a'); fillRR(x - 54, yy - 19, 108, 11, 5, i % 2 ? '#d9624a' : '#f2d36b'); c.fillStyle = '#e6b866'; c.beginPath(); c.moveTo(x - 58, yy - 18); c.quadraticCurveTo(x, yy - 62, x + 58, yy - 18); c.fill(); } } }
  });
}

// shoot: a portrait studio: a paper sweep, two softboxes, a camera on its tripod in front; event `flash` lights it up
export function shoot(P) {
  const s = P.set, t = P.t, fT = P.S.since('flash'), sweep = s.sweep || '#e6b9a0';
  P.layer(0.85, () => { c.fillStyle = vgrad(-200, 1300, [s.wall || '#39455c', shade(s.wall || '#39455c', -0.2)]); c.fillRect(-900, -600, 2900, 1950); fillRR(-900, 1270, 2900, 30, 0, '#20283a'); });
  boards(P, 1300, '#8a6a52', '#5a4234');
  P.layer(0.93, () => { fillRR(40, 150, 1000, 40, 18, '#2b2f3c'); fillRR(70, 180, 940, 1060, 0, sweep); c.fillStyle = vgrad(1180, 1600, [sweep, shade(sweep, 0.12)]); c.beginPath(); c.moveTo(70, 1200); c.lineTo(1010, 1200); c.quadraticCurveTo(1030, 1420, 1120, 1580); c.lineTo(-40, 1580); c.quadraticCurveTo(50, 1420, 70, 1200); c.fill(); glow(540, 640, 620, '#fff4e0', 0.35); });
  P.layer(1.14, () => { for (const [x, d] of [[-40, 1], [1120, -1]]) { line(x, 1640, x, 520, '#1d212c', 14); c.save(); c.translate(x, 470); c.rotate(0.18 * d); fillRR(-120, -150, 240, 300, 16, '#1d212c'); fillRR(-102, -132, 204, 264, 10, '#fffaf0'); c.restore(); glow(x + 60 * d, 480, 420, '#fff3d6', 0.3); } });
  if (s.camera !== false) P.layer(1.3, () => { const x = s.cameraX ?? 540, y = 1660; for (const dx of [-130, 0, 130]) line(x, y + 60, x + dx, 2140, '#14161e', 20); fillRR(x - 130, y - 90, 260, 170, 26, '#1a1d28'); fillRR(x - 50, y - 124, 100, 44, 12, '#1a1d28'); fillRR(x - 96, y - 62, 192, 116, 10, '#8fb8cf'); fillRR(x - 80, y - 46, 160, 84, 6, sweep); for (let i = s.solo ? 2 : 0; i < (s.solo ? 3 : 5); i++) { circle(x - 52 + i * 26, y - 14, 9, ['#bf845a', '#f5d3b8', '#ebbd98', '#9a6342', '#d9a077'][i]); fillRR(x - 63 + i * 26, y - 4, 22, 32, 7, PETALS[i]); } circle(x + 110, y - 66, 9, '#e0483d'); });
  if (fT >= 0 && fT < 0.7) P.layer(1.8, () => { c.fillStyle = rgba('#ffffff', 0.92 * Math.exp(-fT * 7)); c.fillRect(-900, -600, 2900, 3200); });
}

// barbershop: two mirrors, a shelf of bottles, a turning pole and a chair at `chairX` (a figure with pose `rest` sits in it);
// the cape goes over whoever sits there (`cape: false` for none)
export function barbershop(P) {
  const s = P.set, t = P.t, tod = P.tod, x = s.chairX ?? 480, acc = s.accent || '#c8453a';
  P.layer(0.88, () => {
    const w = tc('#1f3a40', '#7f9a92', '#cfe0d6', tod); c.fillStyle = w; c.fillRect(-900, -600, 2900, 1950); c.fillStyle = tc('#17303a', '#4f7a78', '#5f9a94', tod); c.fillRect(-900, 900, 2900, 420); fillRR(-900, 888, 2900, 20, 0, '#f3ead6');
    for (const mx of [130, 830]) { fillRR(mx - 170, 260, 340, 540, 170, '#7a4e34'); fillRR(mx - 148, 282, 296, 496, 148, tc('#3a5560', '#c9dcdc', '#eaf6f6', tod)); poly([mx - 60, 330, mx + 10, 330, mx - 90, 640, mx - 130, 560], rgba('#ffffff', 0.4)); circle(mx, 236, 22, '#fff0c4'); glow(mx, 240, 220, '#ffe2a0', 0.4); }
    fillRR(-200, 836, 1400, 24, 6, '#7a4e34'); for (let i = 0; i < 9; i++) { const bx = -130 + i * 150; if (Math.abs(bx - x) < 120) continue; fillRR(bx, 836 - 74 - (i % 3) * 16, 40, 74 + (i % 3) * 16, 10, ['#3f8a96', '#e2ad4b', '#c8453a', '#5a9a6a'][i % 4]); fillRR(bx + 10, 836 - 92 - (i % 3) * 16, 20, 20, 5, '#2b2f3c'); }
    fillRR(462, 250, 52, 380, 26, '#f6f0e6'); c.save(); rr(466, 280, 44, 320, 10); c.clip(); for (let k = -4; k < 14; k++) { const yy = 280 + k * 44 + ((t * 40) % 44); poly([466, yy, 510, yy - 30, 510, yy - 12, 466, yy + 18], k % 2 ? '#c8453a' : '#3d64b5'); } c.restore();
  });
  P.layer(0.95, () => { c.fillStyle = tc('#262a38', '#8a8078', '#efe8da', tod); c.fillRect(-900, 1300, 2900, 1100); for (let j = 0; j < 6; j++) for (let i = -8; i < 16; i++) if ((i + j) % 2) { c.fillStyle = rgba('#22314f', 0.75); poly([540 + (i - 4) * (110 + j * 26), 1300 + j * 70, 540 + (i - 3) * (110 + j * 26), 1300 + j * 70, 540 + (i - 3) * (136 + j * 26), 1370 + j * 70, 540 + (i - 4) * (136 + j * 26), 1370 + j * 70]); } });
  if (s.chair !== false) P.layer(0.98, () => { softShadow(x, 1560, 210, 26, 0.4); fillRR(x - 26, 1390, 52, 150, 8, '#b7c0c9'); ellipse(x, 1545, 150, 26, '#8d97a3'); fillRR(x - 130, 900, 260, 420, 44, acc); fillRR(x - 104, 926, 208, 330, 32, shade(acc, 0.12)); fillRR(x - 70, 830, 140, 90, 30, shade(acc, -0.1)); fillRR(x - 170, 1270, 340, 130, 34, shade(acc, -0.1)); });
  if (s.chair !== false) P.layer(1.02, () => { if (s.cape !== false) { const cp = s.capeColor || '#22314f'; c.fillStyle = cp; c.beginPath(); c.moveTo(x - 40, 1000); c.quadraticCurveTo(x, 1020, x + 48, 1000); c.quadraticCurveTo(x + 170, 1060, x + 190, 1400); c.quadraticCurveTo(x, 1450, x - 190, 1400); c.quadraticCurveTo(x - 160, 1060, x - 40, 1000); c.fill(); fillRR(x - 46, 990, 98, 22, 10, '#fbf6ec'); c.strokeStyle = rgba('#ffffff', 0.14); c.lineWidth = 7; for (const k of [-90, 0, 90]) { c.beginPath(); c.moveTo(x + k * 0.4, 1040); c.quadraticCurveTo(x + k, 1200, x + k * 1.3, 1410); c.stroke(); } } fillRR(x - 214, 1200, 60, 40, 18, '#2b2f3c'); fillRR(x + 154, 1200, 60, 40, 18, '#2b2f3c'); });
}

// stage: a concert hall: curtains, a warm spotlight, the cello at `cello: x`, rows of heads in the dark; `cello: x` needs a
// seated figure with pose `cello` and a gown at the same x, `y: 1300`
export function stage(P) {
  const s = P.set, t = P.t, x = s.cello ?? 480;
  P.layer(0.85, () => { c.fillStyle = '#2a0f18'; c.fillRect(-900, -600, 2900, 2000); for (let i = -6; i < 20; i++) { const cx = i * 90; c.fillStyle = vgrad(0, 1200, ['#6a1a28', '#9a2a38', '#5a1622']); c.beginPath(); c.moveTo(cx, -600); c.quadraticCurveTo(cx + 22 + Math.sin(t * 0.5 + i) * 3, 500, cx, 1180); c.lineTo(cx + 62, 1180); c.quadraticCurveTo(cx + 46, 500, cx + 62, -600); c.fill(); } });
  boards(P, 1170, '#a8683c', '#4a2a1c');
  P.layer(0.96, () => { beam(x + 20, -200, 120, 760, 1560, '#ffe9b8', 0.32); ellipse(x + 20, 1330, 420, 70, rgba('#ffe9b8', 0.3)); glow(x, 760, 520, '#ffdf9a', 0.32); fillRR(x - 96, 1060, 190, 30, 10, '#1d1418'); for (const d of [-84, 72]) fillRR(x + d, 1080, 16, 250, 5, '#1d1418'); });
  P.layer(1.02, () => cello(x + 96, 1352, 0.98, { bow: 0.5 + 0.5 * Math.sin(t * 2.6), tilt: -0.16 }));
  P.layer(1.04, () => { for (let i = 0; i < 26; i++) { const a = t * 0.3 + i * 2.4, k = 0.5 + 0.5 * Math.sin(t + i); circle(x + Math.sin(a) * 300, 300 + ((i * 131 - t * 26) % 900 + 900) % 900, 2 + (i % 3), rgba('#ffe9b8', 0.4 * k)); } });
  for (let row = 0; row < 3; row++) P.layer(1.2 + row * 0.12, () => { const r = rng(30 + row), y = 1500 + row * 120; for (let i = -3; i < 14; i++) { const hx = i * 112 + (row % 2) * 56 + (r() - 0.5) * 20, R = 40 + r() * 8, col = shade('#1a0c14', 0.02 * row); circle(hx, y + r() * 16, R, col); fillRR(hx - 70, y + 34, 140, 260, 50, col); c.strokeStyle = rgba('#ffcf8a', 0.22 - row * 0.06); c.lineWidth = 4; c.beginPath(); c.arc(hx, y + 6, R, -2.5, -0.6); c.stroke(); } });
}

// pins: a dressing table seen close: two safety pins under a lamp, and nothing else
export function pins(P) {
  const t = P.t;
  P.layer(0.9, () => { c.fillStyle = '#33244a'; c.fillRect(-900, -600, 2900, 1300); fillRR(240, 60, 600, 620, 300, '#6a4a3a'); fillRR(268, 88, 544, 564, 272, '#4a4068'); poly([400, 160, 500, 130, 360, 520, 320, 420], rgba('#ffffff', 0.12)); glow(860, 420, 520, '#ffc978', 0.45); poly([780, 420, 960, 420, 920, 280, 820, 280], '#ffe2ae'); line(870, 420, 870, 700, '#c9b089', 16); });
  P.layer(1.0, () => {
    c.fillStyle = vgrad(690, 1920, ['#9a6a4a', '#5a3a2c']); c.fillRect(-900, 690, 2900, 1500); fillRR(-900, 676, 2900, 24, 0, '#b98a62'); ellipse(560, 1010, 420, 190, rgba('#ffd590', 0.2));
    const pin = (x, y, a, open) => { c.save(); c.translate(x, y); c.rotate(a); c.save(); c.translate(10, 22); c.globalAlpha = 0.3; c.strokeStyle = '#1a0f0a'; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(-190, 34); c.lineTo(150, 34); c.stroke(); c.restore();
      c.strokeStyle = '#d5dce4'; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(160, -34); c.lineTo(-180, -34); c.arc(-190, 0, 34, -Math.PI / 2, Math.PI / 2, true); c.lineTo(open ? 120 : 150, open ? 150 : 34); c.stroke(); if (open) poly([108, 152, 122, 140, 158, 168], '#d5dce4'); c.strokeStyle = '#ffffff'; c.lineWidth = 4; c.beginPath(); c.moveTo(150, -38); c.lineTo(-180, -38); c.stroke(); circle(-196, 0, 16, '#9a6a4a');
      fillRR(136, -58, 92, 116, 30, '#b9c4d0'); fillRR(150, -46, 30, 92, 14, '#e9eef4'); const k = 0.5 + 0.5 * Math.sin(t * 2.4 + x); glow(170, -40, 60, '#ffffff', 0.5 * k); c.restore(); };
    pin(430, 860, -0.22, true); pin(560, 1140, 0.1);
  });
}
