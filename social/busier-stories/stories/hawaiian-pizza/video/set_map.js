// set_map.js: the paper map of North America (B0 hook, B5 "caught on") and the crossing from Greece (B1).
// The map is a single sheet in the front layer: it covers the stage, folds up along its creases like a road map to
// reveal the set behind it, and unfolds down again to cover it. Places on it pop up (squash on y from their base).
import * as THREE from 'three';
import { piece, put, brad, rng, rgb, circle, ellipse, poly, rect, rrect, lerp } from './paper.js';
import { FLOOR, ST, makeSet, addTo, flap, hang, text, creases, makePizza, makeRing, makePin, makeTag, unlit } from './sets.js';

// key places on the map (stage px)
export const MAP = { hawaii: [196, 1236], chatham: [866, 884] };
const coastD = (() => {
  const P = [[-320, 330], [-120, 300], [40, 360], [130, 420], [190, 520], [260, 610], [300, 700], [330, 820], [352, 930], [390, 1040], [430, 1150], [490, 1240], [540, 1330], [600, 1420], [660, 1480], [700, 1520], [716, 1470], [690, 1420], [720, 1380], [790, 1350], [860, 1350], [910, 1380], [950, 1420], [962, 1500], [984, 1530], [1000, 1460], [990, 1390], [1010, 1300], [1040, 1210], [1070, 1140], [1110, 1080], [1170, 1030], [1250, 990], [1400, 960], [1400, -80], [-320, -80]];
  return 'M ' + P.map((p) => p.join(' ')).join(' L ') + ' Z ';
})();
const bayD = 'M 600 260 Q 700 230 780 280 Q 830 340 800 420 Q 760 470 700 450 Q 640 470 610 420 Q 580 360 600 260 Z ';
const LAKES = [
  { d: 'M 640 760 Q 690 730 760 742 Q 800 750 790 770 Q 740 776 700 792 Q 660 800 640 760 Z' },  // Superior
  { d: 'M 760 800 Q 776 798 778 830 Q 782 880 770 920 Q 758 930 752 910 Q 748 860 760 800 Z' },  // Michigan
  { d: 'M 800 790 Q 840 776 866 800 Q 880 830 860 858 Q 842 866 830 846 Q 812 830 800 790 Z' },  // Huron
  { d: 'M 868 912 Q 900 888 950 876 Q 966 880 956 896 Q 920 914 880 928 Q 862 930 868 912 Z' },  // Erie
  { d: 'M 958 846 Q 990 836 1020 842 Q 1028 852 1010 860 Q 980 866 960 862 Q 950 856 958 846 Z' }, // Ontario
];
export function buildMap() {
  const s = makeSet('map', [540, -60]), H = s.h, F = s.w.front.inner;
  // the sheet: the sea, with a faint printed grid
  addTo(F, piece({ d: rect(-340, -80, 1760, 2160), stock: ST.sea, edge: 'none', coreW: 0, res: 0.5, shadow: false, paint: (g) => {
    g.strokeStyle = 'rgba(230,244,250,0.18)'; g.lineWidth = 2; for (let x = -300; x < 1420; x += 150) { g.beginPath(); g.moveTo(x, -80); g.quadraticCurveTo(x + 40, 1000, x - 10, 2080); g.stroke(); } for (let y = 0; y < 2080; y += 150) { g.beginPath(); g.moveTo(-340, y); g.quadraticCurveTo(540, y - 50, 1420, y); g.stroke(); }
    g.strokeStyle = 'rgba(20,60,90,0.25)'; g.lineWidth = 3; for (let k = 0; k < 40; k++) { const r = rng(k + 3), x = -300 + r() * 1700, y = r() * 2000; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 14, y - 8, x + 28, y); g.quadraticCurveTo(x + 42, y + 8, x + 56, y); g.stroke(); }
  } }), 0, 0, 0, 0);
  // compass rose (drawn, no letters)
  addTo(F, piece({ d: circle(0, 0, 70, 40), fill: [236, 226, 200], res: 2, paint: (g) => { g.strokeStyle = 'rgba(90,60,40,0.6)'; g.lineWidth = 2; g.beginPath(); g.arc(0, 0, 60, 0, 7); g.stroke(); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, L = k % 2 ? 34 : 58; g.fillStyle = k % 2 ? 'rgb(90,110,130)' : (k === 6 ? 'rgb(190,50,40)' : 'rgb(60,50,44)'); g.beginPath(); g.moveTo(Math.cos(a) * L, Math.sin(a) * L); g.lineTo(Math.cos(a + 1.2) * 9, Math.sin(a + 1.2) * 9); g.lineTo(Math.cos(a - 1.2) * 9, Math.sin(a - 1.2) * 9); g.fill(); } } }), 180, 1640, 0.2, 0.6);
  // the land, torn, with forests and a darker relief
  addTo(F, piece({ d: coastD + bayD, rule: 'evenodd', stock: ST.land, edge: 'torn', res: 0.7, core: [250, 244, 230], paint: (g) => {
    const rr = rng(77), blob = (cx, cy, rx, ry, n = 22) => { g.beginPath(); for (let k = 0; k <= n; k++) { const a = k / n * 6.283, q = 1 + 0.22 * Math.sin(a * 3 + cx) + 0.12 * Math.sin(a * 7 + cy); const x = cx + Math.cos(a) * rx * q, y = cy + Math.sin(a) * ry * q; k ? g.lineTo(x, y) : g.moveTo(x, y); } g.closePath(); g.fill(); };
    g.fillStyle = g.createPattern(ST.landG, 'repeat');
    for (const [x, y, rx, ry] of [[160, 220, 200, 90], [520, 560, 150, 80], [880, 560, 200, 110], [1060, 700, 160, 90], [880, 1110, 120, 70], [640, 1000, 90, 50]]) blob(x, y, rx, ry);
    // little paper trees stamped over the forests
    for (const [x, y, rx, ry, n] of [[160, 220, 170, 70, 40], [520, 560, 120, 60, 26], [880, 560, 170, 90, 44], [1060, 700, 130, 70, 26], [880, 1110, 90, 50, 16]]) for (let k = 0; k < n; k++) { const a = rr() * 6.283, q = Math.sqrt(rr()), tx = x + Math.cos(a) * rx * q, ty = y + Math.sin(a) * ry * q; g.fillStyle = rr() < 0.5 ? 'rgba(52,100,60,0.85)' : 'rgba(80,128,70,0.85)'; g.beginPath(); g.moveTo(tx, ty - 16); g.lineTo(tx + 8, ty + 4); g.lineTo(tx - 8, ty + 4); g.fill(); g.fillStyle = 'rgba(90,60,30,0.7)'; g.fillRect(tx - 1.2, ty + 4, 2.4, 4); }
    // the mountains along the west, with snow caps
    for (let k = 0; k < 14; k++) { const t = k / 13, x = 360 + 90 * t + 20 * Math.sin(k * 1.7), y = 520 + 640 * t, h = 46 + 18 * Math.sin(k * 2.3); g.fillStyle = 'rgba(150,118,84,0.9)'; g.beginPath(); g.moveTo(x - h * 0.8, y); g.lineTo(x, y - h); g.lineTo(x + h * 0.8, y); g.fill(); g.fillStyle = 'rgba(110,84,60,0.6)'; g.beginPath(); g.moveTo(x, y - h); g.lineTo(x + h * 0.8, y); g.lineTo(x + h * 0.2, y); g.fill(); g.fillStyle = 'rgba(255,252,244,0.95)'; g.beginPath(); g.moveTo(x - h * 0.27, y - h * 0.66); g.lineTo(x, y - h); g.lineTo(x + h * 0.27, y - h * 0.66); g.lineTo(x + h * 0.08, y - h * 0.72); g.lineTo(x - h * 0.06, y - h * 0.64); g.fill(); }
    // rivers
    g.strokeStyle = 'rgba(80,140,190,0.85)'; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(764, 930); g.bezierCurveTo(740, 1060, 790, 1200, 772, 1360); g.stroke(); g.beginPath(); g.moveTo(470, 760); g.bezierCurveTo(560, 900, 680, 1000, 760, 1090); g.stroke(); g.lineWidth = 3; g.beginPath(); g.moveTo(1010, 860); g.bezierCurveTo(1060, 820, 1110, 790, 1180, 760); g.stroke();
    g.strokeStyle = 'rgba(120,90,60,0.3)'; g.setLineDash([10, 8]); g.lineWidth = 2.5; g.beginPath(); g.moveTo(330, 980); g.bezierCurveTo(600, 960, 760, 960, 870, 960); g.stroke(); g.setLineDash([]);
  } }), 0, 0, 0, 1);
  for (const L of LAKES) addTo(F, piece({ d: L.d, stock: ST.lake, edge: 'torn', res: 2, core: [240, 248, 250] }), 0, 0, 0, 1.6);
  // Hawaii: a chain of torn islands and two paper palms
  H.isles = [];
  for (const [x, y, r, k] of [[110, 1176, 14, 0], [140, 1192, 18, 1], [170, 1204, 13, 2], [198, 1222, 24, 3], [232, 1256, 34, 4]]) H.isles.push(addTo(F, piece({ d: ellipse(0, 0, r * 1.2, r * 0.9, k * 0.4), stock: ST.landG, edge: 'torn', res: 3, core: [250, 244, 230] }), x, y, 0, 1.2));
  H.palms = [];
  for (const [x, y, sc] of [[226, 1250, 1], [246, 1262, 0.8]]) {
    const g0 = new THREE.Group(); F.add(g0); g0.position.set(x, -y, 2);
    const trunk = piece({ d: 'M -3 0 Q -6 -30 2 -60 L 6 -60 Q 0 -30 3 0 Z', fill: [140, 96, 60], res: 3 }); put(trunk, 0, 0, 0, 0); g0.add(trunk);
    for (let k = 0; k < 5; k++) { const lf = piece({ d: 'M 0 0 Q 16 -10 34 4 Q 16 -2 0 4 Z', stock: ST.leaf, res: 3 }); put(lf, 3, -60, -0.9 + k * 0.62 - (k > 2 ? 3.14 - 1.8 : 0), 0.2); g0.add(lf); }
    g0.scale.set(sc, sc, 1); H.palms.push(g0);
  }
  // pins, tags, the cross over Hawaii, the route (dashes along a curve)
  H.pinH = makePin(1.1); addTo(F, H.pinH, MAP.hawaii[0], MAP.hawaii[1], 0, 6);
  H.pinC = makePin(1.25); addTo(F, H.pinC, MAP.chatham[0], MAP.chatham[1], 0, 6.2);
  H.tagH = makeTag('Hawaii', { font: '700 50px "Playfair Display"', h: 88 }); addTo(F, H.tagH, 0, 0, 0, 7);
  H.tagC = makeTag('Chatham, Ontario', { font: '700 46px "Playfair Display"', h: 84 }); addTo(F, H.tagC, 0, 0, 0, 7.2);
  H.cross = piece({ d: 'M -60 -46 L -46 -60 L 0 -14 L 46 -60 L 60 -46 L 14 0 L 60 46 L 46 60 L 0 14 L -46 60 L -60 46 L -14 0 Z', stock: ST.cherry, edge: 'torn', res: 3, core: [255, 236, 226] }); addTo(F, H.cross, 0, 0, 0, 8);
  H.route = [];
  const [ax, ay] = MAP.hawaii, [bx, by] = MAP.chatham, cx = 420, cy = 700;
  H.routeAt = (u) => { const m = 1 - u; return [m * m * ax + 2 * m * u * cx + u * u * bx, m * m * (ay - 30) + 2 * m * u * cy + u * u * (by - 30)]; };
  for (let k = 0; k < 34; k++) { const u = (k + 0.5) / 34, p = H.routeAt(u), q = H.routeAt(u + 0.01), a = Math.atan2(q[1] - p[1], q[0] - p[0]); const m = piece({ d: rrect(-9, -3.5, 18, 7, 3.5), fill: [196, 42, 50], res: 3, coreW: 0 }); addTo(F, m, p[0], p[1], a, 3); m.userData.u = u; H.route.push(m); }
  // the hero pizza (frame 0) and the little pizza tokens that spread across the map in B5
  H.pizza = makePizza(250, 11); F.add(H.pizza); H.pizza.position.z = 14; H.rings = [];
  for (const [x, y, a] of [[-100, -76, 0.2], [56, -118, 1.1], [128, 12, 2.2], [-12, 22, 0.6], [-128, 76, 1.7], [46, 128, 2.9], [-40, -164, 0.4]]) { const r = makeRing(44, 60 + H.rings.length); put(r, x, y, a, 1.2 + H.rings.length * 0.01); H.pizza.add(r); H.rings.push(r); }
  H.tokens = [];
  const spots = [[866, 884], [760, 1010], [960, 1000], [640, 900], [1020, 1180], [560, 1120], [880, 640], [430, 760], [700, 1300], [330, 560], [980, 1430], [480, 1260], [180, 420], [1060, 760], [620, 470], [196, 1236], [300, 980], [1120, 520]];
  for (const [x, y] of spots) { const g0 = new THREE.Group(); F.add(g0); g0.position.set(x, -y, 9); const pin = makePin(1.1, [230, 170, 40]); put(pin, 0, 0, 0, 0); g0.add(pin); const pz = makePizza(40, 40 + H.tokens.length); pz.position.set(0, 96, 0.4); g0.add(pz); const rr = makeRing(14, 80 + H.tokens.length); put(rr, 6, -100, 0.3, 1.6); g0.add(rr); g0.userData.d = Math.hypot(x - 866, y - 884); H.tokens.push(g0); }
  H.creases = creases(F, -340, -80, 1760, 2160, 8, 20, 3);
  return s;
}

// ================================================================ B1: the crossing from Greece
export function buildSea() {
  const s = makeSet('sea'), H = s.h, back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner, F = s.w.front.inner;
  addTo(back, piece({ d: rect(-500, -300, 2100, 2400), stock: ST.skyDawn, edge: 'none', coreW: 0, res: 0.5, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 0, 0, 1100); gr.addColorStop(0, 'rgba(110,150,200,0.55)'); gr.addColorStop(0.6, 'rgba(255,200,160,0.2)'); gr.addColorStop(1, 'rgba(255,226,180,0.6)'); g.fillStyle = gr; g.fillRect(-500, -300, 2100, 2400); } }), 0, 0, 0, 0);
  H.sun = addTo(back, piece({ d: circle(0, 0, 110, 50), fill: [255, 226, 160], res: 1.5, edge: 'torn', core: [255, 246, 220], shadow: false }), 820, 860, 0, 1); unlit(H.sun);
  H.clouds = [];
  for (const [x, y, sc] of [[140, 380, 1.1], [760, 300, 0.8], [500, 560, 0.6], [1000, 620, 0.9]]) H.clouds.push(addTo(back, piece({ d: `M ${-110 * sc} 0 Q ${-116 * sc} ${-40 * sc} ${-60 * sc} ${-46 * sc} Q ${-36 * sc} ${-90 * sc} ${12 * sc} ${-74 * sc} Q ${48 * sc} ${-100 * sc} ${84 * sc} ${-58 * sc} Q ${124 * sc} ${-52 * sc} ${116 * sc} 0 Z`, fill: [255, 236, 220], edge: 'torn', res: 1.2, core: [255, 250, 240] }), x, y, 0, 2));
  H.gulls = [];
  for (let k = 0; k < 4; k++) H.gulls.push(addTo(back, piece({ d: 'M -22 0 Q -11 -12 0 0 Q 11 -12 22 0 Q 11 -6 0 4 Q -11 -6 -22 0 Z', fill: [60, 60, 70], res: 3, coreW: 0 }), 300 + k * 140, 520 + (k % 2) * 60, 0, 3));
  // the far coast (Canada) folds up on the left on "Canada": torn land, firs, a lighthouse, and its word on a pennant
  H.coast = flap(s, 'deco', 1010, 100); const co = H.coast.inner;
  addTo(co, piece({ d: 'M -500 1010 L -500 900 Q -300 860 -160 880 Q 40 850 180 900 Q 260 930 320 1010 Z', stock: ST.landG, edge: 'torn', res: 1 }), 0, 0, 0, 0);
  for (let k = 0; k < 9; k++) addTo(co, piece({ d: 'M 0 0 L -14 0 L -2 -26 L -10 -26 L 0 -50 L 10 -26 L 2 -26 L 14 0 Z', fill: [44, 84, 66], res: 2 }), -300 + k * 50, 900 - (k % 3) * 8 + (k > 6 ? 20 : 0), 0, 0.4 + k * 0.01);
  addTo(co, piece({ d: 'M -12 0 L 12 0 L 8 -90 L -8 -90 Z', fill: [246, 240, 230], res: 2.5, paint: (g) => { g.fillStyle = 'rgb(196,42,50)'; g.fillRect(-14, -66, 28, 14); g.fillRect(-14, -36, 28, 14); } }), 230, 920, 0, 0.6);
  H.beam = addTo(co, piece({ d: 'M 0 0 L 160 -30 L 160 30 Z', fill: [255, 240, 190], res: 1, coreW: 0, shadow: false, edge: 'none' }), 230, 828, 0, 0.5); unlit(H.beam); H.beam.material.opacity = 0.5;
  addTo(co, piece({ d: 'M -14 -10 L 14 -10 L 10 -2 L -10 -2 Z', fill: [40, 40, 46], res: 3 }), 230, 828, 0, 0.7);
  
  // the sea: wave strips in depth, each rocks on its own phase
  H.waves = [];
  const waveD = (y0, amp, seed) => { let p = `M -600 ${y0} `; for (let x = -600; x < 1700; x += 120) p += `Q ${x + 60} ${y0 - amp} ${x + 120} ${y0} `; return p + `L 1700 ${y0 + 1400} L -600 ${y0 + 1400} Z`; };
  H.waves.push(addTo(deco, piece({ d: waveD(1000, 14, 1), stock: ST.wave1, edge: 'cut', res: 0.6, paint: (g) => { g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 3; for (let x = -600; x < 1700; x += 120) { g.beginPath(); g.moveTo(x + 30, 1004); g.quadraticCurveTo(x + 60, 990, x + 90, 1004); g.stroke(); } } }), 0, 0, 0, 1));
  H.waves.push(addTo(cab, piece({ d: waveD(1120, 22, 2), stock: ST.wave2, edge: 'cut', res: 0.6, paint: (g) => { g.strokeStyle = 'rgba(255,255,255,0.4)'; g.lineWidth = 4; for (let x = -600; x < 1700; x += 120) { g.beginPath(); g.moveTo(x + 24, 1126); g.quadraticCurveTo(x + 60, 1104, x + 96, 1126); g.stroke(); } } }), 0, 0, 0, 0));
  // the ship (its own group so it can bob): hull, deck rail, funnel, portholes, smoke
  const sh = H.ship = new THREE.Group(); M.add(sh); sh.position.set(0, 0, 0);
  const S = (m, x, y, r, z) => { put(m, x, y, r, z); sh.add(m); return m; };
  S(piece({ d: 'M -260 0 L 1260 0 L 1180 250 L -180 250 Z', stock: ST.hull, res: 1, paint: (g) => { g.fillStyle = 'rgb(40,44,60)'; g.fillRect(-300, 170, 1600, 100); g.fillStyle = 'rgb(196,42,50)'; g.fillRect(-300, 150, 1600, 22); for (let k = 0; k < 9; k++) { g.fillStyle = 'rgb(60,70,90)'; g.beginPath(); g.arc(-60 + k * 140, 80, 18, 0, 7); g.fill(); g.strokeStyle = 'rgb(176,184,192)'; g.lineWidth = 5; g.stroke(); } } }), 0, 1240, 0, -10);
  S(piece({ d: rect(380, -260, 520, 262), stock: ST.cream, res: 1, paint: (g) => { for (let k = 0; k < 5; k++) { g.fillStyle = 'rgb(60,70,90)'; g.fillRect(410 + k * 96, -200, 50, 60); } g.fillStyle = 'rgba(40,40,50,0.25)'; g.fillRect(380, -20, 520, 20); } }), 0, 1240, 0, -14);
  S(piece({ d: 'M 0 0 L 150 0 L 136 -230 L 14 -230 Z', stock: ST.cherry, res: 1.2, paint: (g) => { g.fillStyle = 'rgb(30,30,36)'; g.fillRect(0, -230, 160, 46); g.fillStyle = 'rgb(240,232,214)'; g.fillRect(0, -150, 160, 18); } }), 560, 980, 0, -15);
  H.smoke = []; for (let k = 0; k < 4; k++) H.smoke.push(S(piece({ d: circle(0, 0, 44, 30), fill: [236, 232, 226], edge: 'torn', res: 1.5, shadow: false, core: [255, 255, 255] }), 640, 700, 0, -16 - k * 0.01));
  // rail in front of Sam
  S(piece({ d: (() => { let p = rect(-260, 1150, 1500, 8) + rect(-260, 1190, 1500, 6); for (let x = -240; x < 1240; x += 60) p += rect(x, 1150, 6, 92); return p; })(), fill: [236, 232, 222], res: 1.2 }), 0, 0, 0, 30);
  // the suitcase with its tag and stamp
  H.case = new THREE.Group(); sh.add(H.case); H.case.position.set(720, -1236, 26); H.case.scale.set(1.45, 1.45, 1);
  const cs = piece({ d: rrect(-100, -130, 200, 130, 12), stock: ST.woodD, res: 2.5, paint: (g) => { g.fillStyle = 'rgba(70,40,20,0.6)'; g.fillRect(-100, -74, 200, 6); g.fillStyle = 'rgb(200,170,90)'; g.fillRect(-60, -130, 12, 130); g.fillRect(48, -130, 12, 130); g.fillStyle = 'rgb(200,170,90)'; g.fillRect(-6, -80, 12, 14); } });
  put(cs, 0, 0, 0, 0); H.case.add(cs);
  const handle = piece({ d: 'M -30 0 Q -30 -26 0 -26 Q 30 -26 30 0 L 22 0 Q 22 -18 0 -18 Q -22 -18 -22 0 Z', fill: [70, 44, 26], res: 3 }); put(handle, 0, -130, 0, -0.2); H.case.add(handle);
  H.tagG = makeTag('Greece', { font: '700 46px "Playfair Display"', h: 70, fill: [246, 236, 210] }); H.tagGg = new THREE.Group(); H.tagGg.add(H.tagG); put(H.tagG, 0, 26, 0, 1); H.case.add(H.tagGg); H.tagGg.position.set(118, 128, 1); H.tagGg.scale.set(0.72, 0.72, 1);
  const str = piece({ d: rect(-1.5, 0, 3, 28), fill: [230, 220, 200], res: 2, coreW: 0 }); put(str, 0, 0, 0, 0.9); H.tagGg.add(str);
  H.stamp = piece({ d: (() => { let p = ''; const w = 150, h = 92; for (let k = 0; k <= 10; k++) p += (k ? 'L ' : 'M ') + (-w / 2 + k * w / 10) + ' ' + (-h / 2 + (k % 2 ? 4 : 0)) + ' '; for (let k = 0; k <= 6; k++) p += `L ${w / 2 - (k % 2 ? 4 : 0)} ${-h / 2 + k * h / 6} `; for (let k = 10; k >= 0; k--) p += `L ${-w / 2 + k * w / 10} ${h / 2 - (k % 2 ? 4 : 0)} `; for (let k = 6; k >= 0; k--) p += `L ${-w / 2 + (k % 2 ? 4 : 0)} ${-h / 2 + k * h / 6} `; return p + 'Z'; })(), fill: [250, 244, 226], res: 4, paint: (g) => { g.strokeStyle = 'rgb(46,92,140)'; g.lineWidth = 3; g.strokeRect(-62, -36, 124, 72); text(g, '1954', 0, 16, { font: '400 52px "Bebas Neue"', fill: 'rgb(46,92,140)', ls: 2 }); } });
  put(H.stamp, -30, -62, -0.12, 2); H.case.add(H.stamp);
  // the name card and the Canada card on strings
  H.flagC = hang(M, makeTag('Canada', { font: '700 52px "Playfair Display"', h: 90 }), [[-80, 0], [80, 0]], 38);
  H.card = hang(M, makeTag('Sam Panopoulos', { font: '700 52px "Playfair Display"', h: 96 }), [[-150, 0], [150, 0]], 40);
  // near waves (front layer), out of focus
  H.near = [];
  for (const [y, st, k] of [[1500, ST.wave2, 0], [1600, ST.wave3, 1]]) H.near.push(addTo(F, piece({ d: waveD(y, 30, k + 4), stock: st, edge: 'cut', res: 0.4, paint: (g) => { g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 5; for (let x = -600; x < 1700; x += 120) { g.beginPath(); g.moveTo(x + 20, y + 8); g.quadraticCurveTo(x + 60, y - 18, x + 100, y + 8); g.stroke(); } } }), 0, 0, 0, k));
  return s;
}
