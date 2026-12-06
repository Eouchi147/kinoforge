// set_diner.js: the Satellite Restaurant at dusk (B2) and, inside, the counter and the kitchen pass (B3, B4, B6).
import * as THREE from 'three';
import { piece, put, brad, rng, rgb, circle, ellipse, poly, rect, rrect, lerp } from './paper.js';
import { FLOOR, ST, makeSet, addTo, flap, hang, text, makePizza, makeRing, makeSlice, makeCan, makeTag, unlit } from './sets.js';

// ================================================================ the restaurant front, 1962, at dusk
export function buildDiner() {
  const s = makeSet('diner'), H = s.h, back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner, F = s.w.front.inner;
  addTo(back, piece({ d: rect(-500, -300, 2100, 2400), stock: ST.skyDusk, edge: 'none', coreW: 0, res: 0.5, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 0, 0, 1300); gr.addColorStop(0, 'rgba(40,50,110,0.85)'); gr.addColorStop(0.55, 'rgba(160,90,130,0.35)'); gr.addColorStop(1, 'rgba(255,190,130,0.5)'); g.fillStyle = gr; g.fillRect(-500, -300, 2100, 2400);
    const r = rng(5); g.fillStyle = 'rgba(255,246,220,0.9)'; for (let k = 0; k < 50; k++) { g.beginPath(); g.arc(-400 + r() * 1900, -200 + r() * 800, 1.2 + r() * 2.2, 0, 7); g.fill(); } } }), 0, 0, 0, 0);
  H.moon = addTo(back, piece({ d: circle(0, 0, 46, 40) + circle(20, -12, 40, 40), rule: 'evenodd', fill: [250, 240, 214], res: 2, shadow: false }), 860, 330, 0, 1); unlit(H.moon);
  // the town behind: rooftops, a water tower, poles and wires
  addTo(deco, piece({ d: 'M -500 1400 L -500 1150 L -380 1150 L -380 1080 L -300 1040 L -220 1080 L -220 1150 L -60 1150 L -60 1110 L 60 1110 L 60 1160 L 980 1160 L 980 1090 L 1060 1050 L 1140 1090 L 1140 1130 L 1300 1130 L 1300 1080 L 1420 1080 L 1420 1150 L 1600 1150 L 1600 1400 Z', stock: ST.teal, res: 0.8, coreW: 0.6, paint: (g) => { g.fillStyle = 'rgba(30,40,70,0.45)'; g.fillRect(-500, 1040, 2100, 400); } }), 0, 0, 0, 0);
  H.townLights = []; for (let k = 0; k < 9; k++) H.townLights.push(addTo(deco, piece({ d: rect(0, 0, 12, 14), fill: [255, 214, 140], res: 3, coreW: 0, shadow: false }), [-340, -260, -150, 20, 1000, 1080, 1180, 1330, 1380][k], [1100, 1120, 1170, 1130, 1110, 1150, 1100, 1110, 1120][k], 0, 0.5));
  H.townLights.forEach(unlit);
  addTo(deco, piece({ d: 'M -20 0 L 20 0 L 14 -120 L 50 -150 L 50 -210 Q 0 -240 -50 -210 L -50 -150 L -14 -120 Z', fill: [70, 80, 100], res: 1.5 }), -140, 1150, 0, 0.3);
  addTo(cab, piece({ d: (() => { let p = ''; for (const x of [-200, 1280]) p += rect(x, 700, 12, 900); return p + 'M -200 730 Q 540 800 1290 730 L 1290 734 Q 540 804 -200 734 Z'; })(), fill: [50, 44, 50], res: 1 }), 0, 0, 0, 0);
  // the lot: asphalt with painted lines, grass verge
  addTo(cab, piece({ d: rect(-500, 1500, 2100, 400), stock: ST.asphalt, res: 0.6, paint: (g) => { g.fillStyle = 'rgba(240,230,200,0.5)'; for (let x = -460; x < 1600; x += 220) g.fillRect(x, 1540, 100, 8); } }), 0, 0, 0, 1);
  // ---- the building (pops up from the lot)
  H.bld = flap(s, 'mid', 1580); const B = H.bld.inner;
  addTo(B, piece({ d: rect(100, 1000, 880, 580), stock: ST.mint, res: 0.9, paint: (g) => { g.fillStyle = g.createPattern(ST.cherry, 'repeat'); g.fillRect(100, 1400, 880, 180); g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(100, 1000, 880, 14); } }), 0, 0, 0, -30);
  addTo(B, piece({ d: rect(70, 960, 940, 54), stock: ST.cream, res: 1.2, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(70, 1006, 940, 8); } }), 0, 0, 0, -28);
  addTo(B, piece({ d: rect(100, 1388, 880, 16) + rect(100, 1432, 880, 8), stock: ST.chrome, res: 1.5 }), 0, 0, 0, -27.6);
  // windows with the warm room behind (people at the counter as silhouettes)
  H.winGlow = [];
  for (const [x0, w] of [[130, 300], [650, 300]]) {
    addTo(B, piece({ d: rect(x0, 1060, w, 300), fill: [255, 214, 150], res: 1, paint: (g) => { g.fillStyle = 'rgb(236,196,140)'; g.fillRect(x0, 1060, w, 300); g.fillStyle = 'rgba(160,70,50,0.55)'; g.fillRect(x0, 1270, w, 90); g.fillStyle = 'rgba(70,40,40,0.45)'; for (let k = 0; k < 3; k++) { const cx = x0 + 50 + k * 100; g.beginPath(); g.arc(cx, 1200, 22, 0, 7); g.fill(); g.fillRect(cx - 26, 1222, 52, 60); } g.fillStyle = 'rgba(196,42,50,0.8)'; g.fillRect(x0, 1060, w, 12); } }), 0, 0, 0, -27.8);
    for (const [x, y, ww, hh] of [[x0 - 10, 1050, w + 20, 14], [x0 - 10, 1356, w + 20, 16], [x0 - 10, 1050, 14, 320], [x0 + w - 4, 1050, 14, 320], [x0 + w / 2 - 4, 1060, 8, 300]]) addTo(B, piece({ d: rect(x, y, ww, hh), stock: ST.chrome, res: 1.5 }), 0, 0, 0, -27.4);
  }
  // the door
  addTo(B, piece({ d: rect(470, 1080, 140, 500), fill: [255, 220, 160], res: 1, paint: (g) => { g.fillStyle = 'rgb(232,192,136)'; g.fillRect(470, 1080, 140, 500); g.fillStyle = 'rgba(150,60,50,0.4)'; g.fillRect(470, 1380, 140, 200); } }), 0, 0, 0, -27.8);
  for (const [x, y, ww, hh] of [[460, 1070, 160, 14], [460, 1070, 14, 510], [606, 1070, 14, 510], [474, 1300, 132, 10]]) addTo(B, piece({ d: rect(x, y, ww, hh), stock: ST.chrome, res: 1.5 }), 0, 0, 0, -27.4);
  // the sign on its pylon: the restaurant's name in two lines, a rim of bulbs, the satellite on top
  H.signF = flap(s, 'mid', 970); const SG = H.signF.inner;
  addTo(SG, piece({ d: rect(520, 720, 40, 250), stock: ST.steel, res: 1.5 }), 0, 0, 0, -32);
  H.sign = addTo(SG, piece({ d: rrect(220, 520, 640, 230, 26), fill: [250, 242, 222], res: 2, prot: 0, paint: (g) => {
    g.fillStyle = 'rgb(250,242,222)'; g.fillRect(220, 520, 640, 230); g.strokeStyle = 'rgb(196,42,50)'; g.lineWidth = 8; g.beginPath(); g.roundRect(236, 536, 608, 198, 18); g.stroke();
    text(g, 'Satellite', 540, 640, { font: '400 112px "Bebas Neue"', fill: 'rgb(196,42,50)', ls: 6 });
    text(g, 'Restaurant', 540, 714, { font: '700 52px "Oswald"', fill: 'rgb(30,92,96)', ls: 10 }); } }), 0, 0, 0, -31.5);
  H.signGlow = addTo(SG, piece({ d: rrect(220, 520, 640, 230, 26), fill: [255, 240, 210], res: 0.4, edge: 'none', coreW: 0, shadow: false }), 0, 0, 0, -31.4); unlit(H.signGlow); H.signGlow.material.opacity = 0;
  H.bulbs = [];
  for (let k = 0; k < 26; k++) { const u = k / 26, per = 2 * (640 + 230), d = u * per; let x, y; if (d < 640) { x = 220 + d; y = 512; } else if (d < 870) { x = 868; y = 520 + (d - 640); } else if (d < 1510) { x = 860 - (d - 870); y = 758; } else { x = 212; y = 750 - (d - 1510); }
    const b = addTo(SG, piece({ d: circle(0, 0, 9, 14), fill: [255, 226, 150], res: 3, coreW: 0, shadow: false }), x, y, 0, -31.2); unlit(b); H.bulbs.push(b); }
  // the satellite: a ball with four antennas and an orbit ring, spinning slowly on a mast
  addTo(SG, piece({ d: rect(536, 420, 8, 100), stock: ST.steel, res: 2 }), 0, 0, 0, -32.2);
  H.sat = new THREE.Group(); SG.add(H.sat); H.sat.position.set(540, -400, -31);
  for (let k = 0; k < 4; k++) { const a = piece({ d: 'M -3 0 L 3 0 L 1.5 96 L -1.5 96 Z', fill: [200, 206, 214], res: 3 }); put(a, 0, 0, 0.5 + k * Math.PI / 2, -0.1); H.sat.add(a); const tip = piece({ d: circle(0, 0, 7, 12), fill: [255, 214, 120], res: 3, coreW: 0 }); put(tip, -Math.sin(0.5 + k * Math.PI / 2) * -96, Math.cos(0.5 + k * Math.PI / 2) * 96, 0, 0.05); H.sat.add(tip); }
  const ball = piece({ d: circle(0, 0, 40, 40), stock: ST.chrome, res: 3, paint: (g) => { const gr = g.createRadialGradient(-12, -14, 4, 0, 0, 40); gr.addColorStop(0, 'rgba(255,255,255,0.8)'); gr.addColorStop(1, 'rgba(60,70,80,0.4)'); g.fillStyle = gr; g.fillRect(-42, -42, 84, 84); } }); put(ball, 0, 0, 0, 0.2); H.sat.add(ball);
  H.orbit = piece({ d: ellipse(0, 0, 80, 20, 0, 60) + ellipse(0, 0, 72, 14, 0, 60), rule: 'evenodd', fill: [196, 42, 50], res: 3 }); put(H.orbit, 0, 0, -0.3, 0.3); H.sat.add(H.orbit);
  // the road sign: Chatham (folds up from the verge)
  H.roadF = flap(s, 'mid', 1590, 300); const RS = H.roadF.inner;
  addTo(RS, piece({ d: rect(295, 860, 10, 730), stock: ST.steel, res: 2 }), 0, 0, 0, 20);
  H.road = addTo(RS, piece({ d: rrect(170, 740, 260, 120, 10), fill: [46, 110, 80], res: 3, prot: 0, paint: (g) => { g.strokeStyle = 'rgb(240,240,230)'; g.lineWidth = 4; g.beginPath(); g.roundRect(180, 750, 240, 100, 8); g.stroke(); text(g, 'Chatham', 300, 822, { font: '700 54px "Oswald"', fill: 'rgb(246,244,236)', ls: 1 }); } }), 0, 0, 0, 20.2);
  // front: torn paper hedges, out of focus
  for (const [x, sc] of [[-80, 1.2], [1080, 1.4]]) addTo(F, piece({ d: ellipse(0, 0, 200 * sc, 120 * sc), stock: ST.grass, edge: 'torn', res: 0.5 }), x, 1780, 0, 0);
  return s;
}

// ================================================================ inside: the counter and the kitchen pass
export const CT = { top: 1330, end: 470, samX: 790, pizza: [585, 1316], can: [700, 1245], stoolW: 220, stoolM: 368, oldX: 84, seat: 1420, ring: 1548 };
export function buildCounter() {
  const s = makeSet('counter'), H = s.h, back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner, F = s.w.front.inner;
  // the back wall: cream upper, mint tile lower, a red stripe
  addTo(back, piece({ d: rect(-500, -300, 2100, 2400), stock: ST.cream, edge: 'none', coreW: 0, res: 0.5, shadow: false, paint: (g) => { g.fillStyle = g.createPattern(ST.tile, 'repeat'); g.fillRect(-500, 960, 2100, 1400); g.fillStyle = 'rgb(196,42,50)'; g.fillRect(-500, 940, 2100, 26); g.fillStyle = 'rgba(120,90,60,0.15)'; g.fillRect(-500, 966, 2100, 10); } }), 0, 0, 0, 0);
  // paper bunting along the wall
  H.bunting = [];
  for (let k = 0; k < 22; k++) { const x = -420 + k * 92, y = 600 + 26 * Math.sin((k % 11) / 10 * Math.PI); const m = addTo(back, piece({ d: 'M -34 0 L 34 0 L 0 52 Z', fill: [[196, 42, 50], [250, 206, 70], [96, 164, 150], [246, 240, 228]][k % 4], res: 2 }), x, y, 0, 2.4 + k * 0.001); H.bunting.push(m); }
  addTo(back, piece({ d: (() => { let p = 'M -470 596 '; for (let k = 0; k <= 22; k++) p += `L ${-420 + k * 92} ${598 + 26 * Math.sin((k % 11) / 10 * Math.PI)} `; for (let k = 22; k >= 0; k--) p += `L ${-420 + k * 92} ${602 + 26 * Math.sin((k % 11) / 10 * Math.PI)} `; return p + 'Z'; })(), fill: [80, 60, 50], res: 1, coreW: 0 }), 0, 0, 0, 2.3);
  // the pass-through to the kitchen: a warm opening, the oven glow, a shelf
  addTo(back, piece({ d: rect(820, 560, 420, 330), fill: [80, 50, 40], res: 1, paint: (g) => { const gr = g.createRadialGradient(1020, 820, 20, 1020, 820, 300); gr.addColorStop(0, 'rgb(255,170,90)'); gr.addColorStop(0.5, 'rgb(170,80,50)'); gr.addColorStop(1, 'rgb(70,40,36)'); g.fillStyle = gr; g.fillRect(820, 560, 420, 330); g.fillStyle = 'rgba(40,30,30,0.8)'; g.fillRect(900, 700, 260, 190); g.fillStyle = 'rgba(255,190,100,0.9)'; g.beginPath(); g.roundRect(950, 760, 160, 70, 30); g.fill(); g.fillStyle = 'rgb(120,120,130)'; g.fillRect(840, 600, 380, 8); for (let k = 0; k < 4; k++) { g.fillStyle = 'rgb(160,160,170)'; g.beginPath(); g.arc(880 + k * 60, 640, 22, 0, Math.PI); g.fill(); } } }), 0, 0, 0, 1);
  for (const [x, y, w, h] of [[806, 548, 448, 18], [806, 548, 18, 350], [1236, 548, 18, 350]]) addTo(back, piece({ d: rect(x, y, w, h), stock: ST.chrome, res: 1.5 }), 0, 0, 0, 1.4);
  H.oven = addTo(back, piece({ d: rrect(950, 760, 160, 70, 30), fill: [255, 190, 100], res: 1, coreW: 0, shadow: false, edge: 'none' }), 0, 0, 0, 1.2); unlit(H.oven);
  H.order = []; for (let k = 0; k < 3; k++) H.order.push(addTo(back, piece({ d: rect(-22, 0, 44, 66), fill: [252, 248, 236], res: 3, paint: (g) => { g.fillStyle = 'rgba(60,60,70,0.45)'; for (let j = 0; j < 5; j++) g.fillRect(-14, 10 + j * 10, 20 + (j * 7) % 10, 3); } }), 860 + k * 60, 568, 0, 2));
  // the menu board (greeked letters only), a clock, a calendar nail
  addTo(back, piece({ d: rect(120, 320, 400, 300), fill: [36, 34, 40], res: 1.4, paint: (g) => { g.fillStyle = 'rgb(36,34,40)'; g.fillRect(120, 320, 400, 300); g.strokeStyle = 'rgba(255,255,255,0.08)'; g.lineWidth = 1; for (let y = 330; y < 620; y += 8) { g.beginPath(); g.moveTo(120, y); g.lineTo(520, y); g.stroke(); } const r = rng(3); g.fillStyle = 'rgba(246,244,236,0.85)'; for (let y = 360; y < 600; y += 34) { let x = 150; const end = 330 + r() * 120; while (x < end) { const w = 10 + r() * 22; g.fillRect(x, y, w, 12); x += w + 6; } g.fillRect(450, y, 40, 12); } } }), 0, 0, 0, 1);
  addTo(back, piece({ d: rect(110, 310, 420, 320), stock: ST.woodD, res: 1, rule: 'evenodd', d: rect(110, 310, 420, 320) + rect(120, 320, 400, 300) }), 0, 0, 0, 1.2);
  H.clock = addTo(back, piece({ d: circle(0, 0, 60, 40), fill: [250, 246, 236], res: 2, paint: (g) => { g.strokeStyle = 'rgb(196,42,50)'; g.lineWidth = 8; g.beginPath(); g.arc(0, 0, 56, 0, 7); g.stroke(); g.fillStyle = 'rgb(40,40,46)'; for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.fillRect(Math.cos(a) * 42 - 2, Math.sin(a) * 42 - 2, 4, 4); } } }), 660, 400, 0, 1.4);
  H.hand1 = addTo(back, piece({ d: rect(-2.5, -40, 5, 44), fill: [30, 30, 36], res: 3, coreW: 0 }), 660, 400, 0, 1.6);
  H.hand2 = addTo(back, piece({ d: rect(-3, -28, 6, 32), fill: [30, 30, 36], res: 3, coreW: 0 }), 660, 400, 0, 1.65);
  // the calendar page that drops on "1962" (hung)
  H.cal = hang(M, piece({ d: rect(-120, 0, 240, 250), fill: [252, 248, 238], res: 3, prot: 0, paint: (g) => { g.fillStyle = 'rgb(196,42,50)'; g.fillRect(-120, 0, 240, 40); g.fillStyle = 'rgba(255,255,255,0.8)'; for (let k = 0; k < 6; k++) { g.beginPath(); g.arc(-90 + k * 36, 20, 6, 0, 7); g.fill(); } text(g, '1962', 0, 140, { font: '400 120px "Bebas Neue"', fill: 'rgb(30,40,60)', ls: 4 });
    g.fillStyle = 'rgba(60,60,70,0.35)'; for (let r = 0; r < 3; r++) for (let c = 0; c < 7; c++) g.fillRect(-100 + c * 29, 170 + r * 24, 16, 12); } }), [[-80, 0], [80, 0]], -25);
  // the back counter: shakes machine, a pie stand, coffee urns
  addTo(cab, piece({ d: rect(-500, 1080, 2100, 520), stock: ST.woodD, res: 0.6, paint: (g) => { g.fillStyle = g.createPattern(ST.formica, 'repeat'); g.fillRect(-500, 1060, 2100, 34); g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(-500, 1094, 2100, 10); } }), 0, 0, 0, 0);
  addTo(cab, piece({ d: 'M -40 0 L 40 0 L 30 -90 Q 0 -110 -30 -90 Z', stock: ST.chrome, res: 2 }), 1000, 1064, 0, 1);
  addTo(cab, piece({ d: 'M -40 0 L 40 0 L 30 -90 Q 0 -110 -30 -90 Z', stock: ST.chrome, res: 2 }), 1100, 1064, 0, 1);
  addTo(cab, piece({ d: rect(-50, -150, 100, 150), stock: ST.mint, res: 2, paint: (g) => { g.fillStyle = 'rgb(176,184,192)'; g.fillRect(-40, -110, 80, 10); for (let k = 0; k < 3; k++) { g.fillStyle = 'rgb(200,206,214)'; g.fillRect(-36 + k * 26, -100, 18, 60); } } }), 300, 1064, 0, 1);
  addTo(cab, piece({ d: 'M -70 0 L 70 0 L 70 -10 L 6 -10 L 6 -60 L 50 -60 Q 0 -150 -50 -60 L -6 -60 L -6 -10 L -70 -10 Z', fill: [236, 240, 246], res: 2, paint: (g) => { g.fillStyle = 'rgba(214,150,80,0.9)'; g.beginPath(); g.moveTo(-40, -62); g.lineTo(40, -62); g.lineTo(20, -90); g.lineTo(-20, -90); g.fill(); } }), 460, 1064, 0, 1);
  // the steam over the pass
  H.steam = []; for (let k = 0; k < 3; k++) { const m = addTo(back, piece({ d: 'M 0 0 Q 14 -20 0 -40 Q -14 -60 0 -80 L 6 -80 Q -8 -60 6 -40 Q 20 -20 6 0 Z', fill: [255, 255, 255], res: 2, coreW: 0, shadow: false }), 900, 540, 0, 2.2 + k * 0.01); m.material.transparent = true; H.steam.push(m); }
  // the sweet and sour dishes slide along the pass shelf, a tag on strings
  H.bowls = [];
  for (const col of [[230, 120, 70], [200, 60, 50]]) { const g0 = new THREE.Group(); back.add(g0); const b = piece({ d: 'M -60 0 L 60 0 Q 50 50 0 54 Q -50 50 -60 0 Z', fill: [250, 248, 240], res: 2.5, paint: (g) => { g.fillStyle = 'rgb(46,120,96)'; g.fillRect(-60, 10, 120, 6); } }); put(b, 0, 0, 0, 0.2); const f = piece({ d: 'M -54 2 Q -40 -26 0 -28 Q 40 -26 54 2 Z', fill: col, res: 2.5, edge: 'torn', paint: (g) => { g.fillStyle = 'rgba(255,230,120,0.8)'; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(-34 + k * 17, -10 - (k % 2) * 8, 6, 0, 7); g.fill(); } } }); put(f, 0, 0, 0, 0.1); g0.add(b, f); g0.position.z = 2.6; H.bowls.push(g0); }
  H.tagSS = hang(M, makeTag('sweet and sour', { font: '700 44px "Playfair Display"', h: 80 }), [[-120, 0], [120, 0]], -1);
  // ---- the counter (mid): formica top with a chrome edge, cherry front, chrome bands
  addTo(M, piece({ d: rect(CT.end, CT.top - 6, 1100, 40), stock: ST.formica, res: 1.2, prot: 0 }), 0, 0, 0, 20);
  addTo(M, piece({ d: rect(CT.end - 6, CT.top + 30, 1110, 14), stock: ST.chrome, res: 1.5 }), 0, 0, 0, 20.2);
  addTo(M, piece({ d: rect(CT.end, CT.top + 44, 1100, 400), stock: ST.cherry, res: 0.8, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.12)'; for (let x = CT.end + 40; x < CT.end + 1100; x += 120) g.fillRect(x, CT.top + 44, 6, 400); } }), 0, 0, 0, 20.1);
  addTo(M, piece({ d: rect(CT.end, CT.top + 200, 1100, 12) + rect(CT.end, CT.top + 230, 1100, 6), stock: ST.chrome, res: 1.5 }), 0, 0, 0, 20.3);
  // the floor: checker, receding
  addTo(M, piece({ d: rect(-500, FLOOR - 40, 2100, 500), stock: ST.checker, res: 0.6, prot: 0, coreW: 0 }), 0, 0, 0, -45);
  // stools for the two seated customers
  H.stools = [];
  for (const x of [CT.stoolW, CT.stoolM]) { addTo(M, piece({ d: rect(x - 6, CT.seat + 20, 12, FLOOR - CT.seat - 20) + ellipse(x, FLOOR - 8, 50, 10), stock: ST.chrome, res: 2 }), 0, 0, 0, 2); addTo(M, piece({ d: rrect(x - 60, CT.seat - 4, 120, 34, 14), stock: ST.cherry, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.25)'; g.fillRect(x - 50, CT.seat, 100, 6); } }), 0, 0, 0, 3); addTo(M, piece({ d: ellipse(x, CT.ring, 46, 6), stock: ST.chrome, res: 2 }), 0, 0, 0, 2.2); }
  // a small side counter for the customers' end: a narrow shelf under their hands
  addTo(M, piece({ d: rect(CT.end - 6, CT.top - 6, 8, 360), stock: ST.chrome, res: 1.5 }), 0, 0, 0, 20.4);
  // the pizza on its board (squashed disc: seen from above at an angle)
  H.board = addTo(M, piece({ d: ellipse(0, 0, 190, 64) + rect(170, -14, 90, 28), stock: ST.wood, res: 1.5 }), CT.pizza[0], CT.pizza[1] + 6, 0, 24);
  H.pizza = makePizza(160, 21); H.pizza.position.set(CT.pizza[0], -CT.pizza[1], 24.5); H.pizza.scale.set(1, 0.36, 1); M.add(H.pizza);
  H.rings = []; for (const [x, y, a] of [[-80, -50, 0.4], [40, -86, 1.3], [92, 16, 2.1], [-14, 18, 0.8], [-96, 64, 1.9], [36, 92, 2.7]]) { const r = makeRing(30, 120 + H.rings.length); put(r, x, y, a, 1.2 + H.rings.length * 0.01); H.pizza.add(r); r.userData.home = [x, y, a]; H.rings.push(r); }
  H.fly = []; for (let k = 0; k < 6; k++) { const r = makeRing(30, 120 + k); addTo(M, r, 0, 0, 0, 40); H.fly.push(r); }
  H.gapW = piece({ d: (() => { const r = 150, a0 = 2.9, a1 = 3.5; let p = 'M 0 0 '; for (let k = 0; k <= 8; k++) { const a = a0 + (a1 - a0) * k / 8; p += `L ${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)} `; } return p + 'Z'; })(), fill: [150, 100, 60], res: 2, paint: (g) => { g.fillStyle = 'rgba(60,30,10,0.35)'; g.fillRect(-160, -60, 160, 120); } });
  put(H.gapW, 0, 0, 0, 1.6); H.pizza.add(H.gapW);
  H.slice = makeSlice(120, false, 31); addTo(M, H.slice, 0, 0, 0, 40); H.sliceB = makeSlice(120, true, 31); addTo(M, H.sliceB, 0, 0, 0, 40);
  H.can = makeCan(140, 170); M.add(H.can); H.can.position.set(CT.can[0], -CT.can[1], 26);
  // the balance: sweet with savory (hung on strings)
  H.bal = hang(M, new THREE.Group(), [[0, 0]], 42); H.bal.children[0].scale.set(1.3, 1.3, 1); const bal = H.bal.children[0];
  H.beam = new THREE.Group(); bal.add(H.beam); H.beam.position.set(0, -120, 0);
  const beamP = piece({ d: rrect(-230, -8, 460, 16, 8), stock: ST.chrome, res: 2 }); put(beamP, 0, 0, 0, 0); H.beam.add(beamP);
  const hub = brad(14); put(hub, 0, 0, 0, 0.6); H.beam.add(hub);
  H.pans = [];
  for (const sx of [-1, 1]) { const pg = new THREE.Group(); bal.add(pg); const strs = piece({ d: 'M -2 0 L 2 0 L -88 150 L -92 150 Z M -2 0 L 2 0 L 92 150 L 88 150 Z', fill: [200, 196, 186], res: 2, coreW: 0 }); put(strs, 0, 0, 0, -0.2); pg.add(strs); const pan = piece({ d: 'M -110 150 L 110 150 Q 90 190 0 192 Q -90 190 -110 150 Z', stock: ST.chrome, res: 2 }); put(pan, 0, 0, 0, 0.3); pg.add(pan); pg.userData.sx = sx; H.pans.push(pg); }
  const ring = makeRing(52, 141); put(ring, 0, 120, 0.3, 0.2); H.pans[0].add(ring);
  const sl = makeSlice(120, false, 142); put(sl, 0, 140, -1.57 + 0.2, 0.2, 1, 1); sl.rotation.z = Math.PI / 2 + 0.15; sl.position.set(-60, -128, 0.2); H.pans[1].add(sl);
  H.tagSw = makeTag('sweet', { font: '700 54px "Playfair Display"', h: 76 }); put(H.tagSw, 0, 200, 0, 0.5); H.pans[0].add(H.tagSw);
  H.tagSv = makeTag('savory', { font: '700 54px "Playfair Display"', h: 76 }); put(H.tagSv, 0, 200, 0, 0.5); H.pans[1].add(H.tagSv);
  // squiggles of doubt over the customers' heads (no words)
  H.doubt = [];
  for (let k = 0; k < 3; k++) { const m = piece({ d: (() => { let p = 'M 0 0 '; for (let j = 1; j <= 24; j++) { const a = j * 0.55, r = 4 + j * 1.4; p += `L ${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)} `; } for (let j = 24; j >= 0; j--) { const a = j * 0.55, r = 4 + j * 1.4 + 5; p += `L ${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)} `; } return p + 'Z'; })(), fill: [60, 50, 60], res: 3, coreW: 0 }); addTo(M, m, 0, 0, 0, 45); H.doubt.push(m); }
  H.pop = []; for (let k = 0; k < 6; k++) { const m = piece({ d: 'M -4 0 L 4 0 L 2 -34 L -2 -34 Z', fill: [255, 200, 60], res: 3, coreW: 0 }); addTo(M, m, 0, 0, 0, 45); H.pop.push(m); }
  // front: the near end of the counter top with a napkin box and shakers, out of focus
  addTo(F, piece({ d: rect(-500, 1830, 2100, 300), stock: ST.formica, res: 0.4, paint: (g) => { g.fillStyle = g.createPattern(ST.chrome, 'repeat'); g.fillRect(-500, 1830, 2100, 22); } }), 0, 0, 0, -20);
  addTo(F, piece({ d: rrect(-70, -120, 140, 120, 10), stock: ST.chrome, res: 1 }), 1010, 1840, 0, -19);
  addTo(F, piece({ d: 'M -24 0 L 24 0 L 20 -90 Q 0 -104 -20 -90 Z', fill: [240, 240, 246], res: 1.5 }), 900, 1840, 0, -19);
  return s;
}
