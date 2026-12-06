// set_shop.js: B7, the Busier beat. A street map of a town today unfolds over the diner; a present-day pizzeria
// pops up on it; a pin finds it, a path reaches it; three stations pop up, joined by one ribbon (one system):
// the menu online, a pickup order sent to the owner's phone, a chat that answers questions day and night.
// Then a cream sheet unfolds over everything with the Busier lockup. All in the front layer (one paper sheet).
import * as THREE from 'three';
import { piece, put, brad, rng, rgb, circle, ellipse, poly, rect, rrect, lerp, clamp } from './paper.js';
import { ST, makeSet, addTo, text, creases, makePin, makeTag, makePizza, makeRing, paintLockup, unlit } from './sets.js';

export const TW = { shop: [470, 700], cust: [170, 1060], st: [[220, 1290], [470, 1290], [720, 1290]], lock: [470, 800] };
// a pop-up group: its origin sits on its base line; update with pop(g, u) (scale on y from the base, with a lean)
const popG = (cont, x, y, z) => { const g = new THREE.Group(); cont.add(g); g.position.set(x, -y, z); g.userData.z = z; return g; };
export function buildTown() {
  const s = makeSet('town', [540, -60]), H = s.h, F = s.w.front.inner;
  // the street map: blocks, streets, a park, a river
  addTo(F, piece({ d: rect(-340, -80, 1760, 2160), stock: ST.street, edge: 'none', coreW: 0, res: 0.45, shadow: false, paint: (g) => {
    g.fillStyle = g.createPattern(ST.block, 'repeat'); const r = rng(8);
    for (let y = -60; y < 2080; y += 190) for (let x = -320; x < 1420; x += 230) { if (r() < 0.12) continue; g.beginPath(); g.roundRect(x + 22, y + 22, 186, 146, 10); g.fill(); }
    const r2 = rng(19);
    for (let y = -60; y < 2080; y += 190) for (let x = -320; x < 1420; x += 230) { const k = r2(); if (k < 0.45) { for (let j = 0; j < 3; j++) { g.fillStyle = 'rgba(160,140,110,0.55)'; g.beginPath(); g.roundRect(x + 34 + j * 58, y + 36 + (j % 2) * 50, 46, 40, 4); g.fill(); g.fillStyle = 'rgba(196,90,70,0.6)'; g.fillRect(x + 34 + j * 58, y + 36 + (j % 2) * 50, 46, 9); } }
      else if (k < 0.75) { for (let j = 0; j < 5; j++) { g.fillStyle = 'rgba(90,150,90,0.75)'; g.beginPath(); g.arc(x + 44 + j * 36, y + 40 + (j % 2) * 90, 15, 0, 7); g.fill(); g.fillStyle = 'rgba(60,110,70,0.6)'; g.beginPath(); g.arc(x + 48 + j * 36, y + 44 + (j % 2) * 90, 8, 0, 7); g.fill(); } } }
    g.fillStyle = g.createPattern(ST.park, 'repeat'); g.beginPath(); g.roundRect(-110, 130, 416, 336, 24); g.fill();
    g.fillStyle = 'rgba(40,90,60,0.5)'; for (let k = 0; k < 14; k++) { g.beginPath(); g.arc(-60 + (k % 5) * 80 + r() * 20, 190 + Math.floor(k / 5) * 90 + r() * 20, 22, 0, 7); g.fill(); }
    g.fillStyle = g.createPattern(ST.lake, 'repeat'); g.beginPath(); g.moveTo(1420, 1300); g.bezierCurveTo(1100, 1420, 1000, 1700, 700, 2100); g.lineTo(880, 2100); g.bezierCurveTo(1120, 1760, 1200, 1520, 1420, 1450); g.fill();
    g.strokeStyle = 'rgba(250,246,236,0.95)'; g.lineWidth = 34; g.beginPath(); g.moveTo(-340, 1900); g.lineTo(1420, 300); g.stroke();
    g.strokeStyle = 'rgba(200,170,120,0.5)'; g.lineWidth = 3; g.setLineDash([16, 14]); g.beginPath(); g.moveTo(-340, 1900); g.lineTo(1420, 300); g.stroke(); g.setLineDash([]);
  } }), 0, 0, 0, 0);
  // the pizzeria today (pops up): brick, a striped awning, a window with a pizza sign (a drawing, no words), a door
  H.shop = popG(F, TW.shop[0], TW.shop[1], 6); const P = H.shop;
  const A = (m, x, y, z) => { put(m, x, y, 0, z); P.add(m); return m; };
  A(piece({ d: 'M -18 0 L 318 0 L 300 30 L 0 30 Z', fill: [0, 0, 0], res: 0.5, coreW: 0, shadow: false, edge: 'none' }), -150, 0, -0.5).material.opacity = 0.2;
  A(piece({ d: rect(-150, -280, 300, 280), stock: ST.brick, res: 1.5 }), 0, 0, 0);
  A(piece({ d: rect(-162, -300, 324, 28), stock: ST.cream, res: 2 }), 0, 0, 0.2);
  A(piece({ d: (() => { let p = 'M -158 -236 L 158 -236 L 170 -176 '; for (let x = 170; x > -170; x -= 34) p += `Q ${x - 17} -158 ${x - 34} -176 `; return p + 'Z'; })(), stock: ST.awning, res: 2, prot: 0 }), 0, 0, 0.6);
  H.shopWin = A(piece({ d: rect(-128, -160, 150, 120), fill: [255, 226, 170], res: 2, paint: (g) => { g.fillStyle = 'rgb(255,232,186)'; g.fillRect(-128, -160, 150, 120); g.fillStyle = 'rgba(150,70,50,0.5)'; g.fillRect(-128, -70, 150, 30); } }), 0, 0, 0.3);
  const sign = makePizza(34, 71); sign.position.set(-53, 104, 0.5); P.add(sign); const sr = makeRing(11, 72); put(sr, 6, -4, 0, 1.2); sign.add(sr);
  A(piece({ d: rect(46, -170, 82, 170), fill: [60, 50, 50], res: 2, paint: (g) => { g.fillStyle = 'rgb(255,224,170)'; g.fillRect(56, -160, 62, 70); g.fillStyle = 'rgb(200,170,90)'; g.beginPath(); g.arc(110, -84, 5, 0, 7); g.fill(); } }), 0, 0, 0.3);
  for (const [x, y, w, h] of [[-134, -166, 162, 8], [-134, -46, 162, 8], [-134, -166, 8, 128], [20, -166, 8, 128]]) A(piece({ d: rect(x, y, w, h), fill: [40, 40, 46], res: 2 }), 0, 0, 0.4);
  // the customer: a little paper figure on the map, and the dashed path that reaches the door
  H.cust = popG(F, TW.cust[0], TW.cust[1], 7);
  const cb = piece({ d: 'M -26 0 L 26 0 L 22 -70 Q 0 -86 -22 -70 Z', fill: [46, 140, 140], res: 3 }); put(cb, 0, 0, 0, 0); H.cust.add(cb);
  const chd = piece({ d: circle(0, -100, 22, 24), fill: [214, 170, 130], res: 3, paint: (g) => { g.fillStyle = 'rgb(60,40,30)'; g.beginPath(); g.arc(0, -108, 22, 3.3, 6.1); g.fill(); } }); put(chd, 0, 0, 0, 0.2); H.cust.add(chd);
  H.path = []; const pA = [TW.cust[0] + 30, TW.cust[1] - 10], pB = [TW.shop[0] + 87, TW.shop[1] + 6], pc = [260, 820];
  H.pathAt = (u) => { const m = 1 - u; return [m * m * pA[0] + 2 * m * u * pc[0] + u * u * pB[0], m * m * pA[1] + 2 * m * u * pc[1] + u * u * pB[1]]; };
  for (let k = 0; k < 22; k++) { const u = (k + 0.5) / 22, p = H.pathAt(u), q = H.pathAt(u + 0.01); const m = piece({ d: rrect(-10, -4, 20, 8, 4), fill: [47, 125, 246], res: 3, coreW: 0 }); addTo(F, m, p[0], p[1], Math.atan2(q[1] - p[1], q[0] - p[0]), 3); m.userData.u = u; H.path.push(m); }
  // the search pin that finds the shop, and its ripple
  H.pin = makePin(2.2, [47, 125, 246]); addTo(F, H.pin, 0, 0, 0, 12);
  H.ripple = addTo(F, piece({ d: ellipse(0, 0, 120, 36, 0, 60) + ellipse(0, 0, 108, 28, 0, 60), rule: 'evenodd', fill: [47, 125, 246], res: 2, coreW: 0, shadow: false }), TW.shop[0], TW.shop[1] + 10, 0, 2); H.ripple.material.transparent = true;
  // one system: a ribbon from the shop down to the three stations
  H.ribbon = []; const rib = [[TW.shop[0], TW.shop[1] + 30], [TW.shop[0], 1040], [TW.st[0][0], 1040], [TW.st[0][0], 1090], [TW.st[2][0], 1040], [TW.st[2][0], 1090], [TW.st[1][0], 1090]];
  const segs = [[TW.shop[0], TW.shop[1] + 30, TW.shop[0], 1040], [TW.st[0][0], 1040, TW.st[2][0], 1040], [TW.st[0][0], 1040, TW.st[0][0], 1092], [TW.st[1][0], 1040, TW.st[1][0], 1092], [TW.st[2][0], 1040, TW.st[2][0], 1092]];
  for (const [x0, y0, x1, y1] of segs) { const m = piece({ d: x0 === x1 ? rect(-5, 0, 10, y1 - y0) : rect(0, -5, x1 - x0, 10), fill: [47, 125, 246], res: 2, coreW: 0 }); addTo(F, m, x0, y0, 0, 2.5); m.userData.v = x0 === x1; H.ribbon.push(m); }
  void rib;
  // three stations (pop-ups on round plinths)
  H.st = TW.st.map(([x, y], k) => { const g = popG(F, x, y, 8 + k * 0.5); const pl = piece({ d: ellipse(0, 0, 110, 26) + rect(-110, -6, 220, 6), fill: [250, 246, 236], res: 2, paint: (gg) => { gg.fillStyle = 'rgba(47,125,246,0.9)'; gg.fillRect(-110, -6, 220, 10); } }); put(pl, 0, 0, 0, -0.5); g.add(pl); return g; });
  H.cont = H.st.map((g) => { const c = new THREE.Group(); g.add(c); return c; });
  // station 1: the menu online: a paper tablet with the pizzeria's menu (drawn rows, no copy)
  const t1 = H.cont[0];
  const tab = piece({ d: rrect(-100, -250, 200, 236, 18), fill: [36, 38, 46], res: 3, paint: (g) => {
    g.fillStyle = 'rgb(250,248,242)'; g.beginPath(); g.roundRect(-88, -238, 176, 212, 10); g.fill();
    g.fillStyle = 'rgb(196,42,50)'; g.fillRect(-88, -238, 176, 40); g.fillStyle = 'rgba(255,255,255,0.9)'; g.fillRect(-70, -224, 70, 10);
    for (let k = 0; k < 3; k++) { const y = -184 + k * 50; g.fillStyle = 'rgb(214,156,86)'; g.beginPath(); g.arc(-62, y + 16, 17, 0, 7); g.fill(); g.fillStyle = 'rgb(248,214,128)'; g.beginPath(); g.arc(-62, y + 16, 13, 0, 7); g.fill(); g.fillStyle = 'rgb(248,196,60)'; g.beginPath(); g.arc(-64, y + 13, 5, 0, 7); g.fill();
      g.fillStyle = 'rgba(40,40,50,0.6)'; g.fillRect(-36, y + 6, [90, 74, 96][k], 8); g.fillStyle = 'rgba(40,40,50,0.3)'; g.fillRect(-36, y + 20, [60, 80, 50][k], 7); }
  } }); put(tab, 0, 0, 0, 0); t1.add(tab);
  H.tagMenu = makeTag('menu online', { font: '600 40px "Instrument Sans"', h: 70, fill: [252, 250, 244], ink: 'rgb(30,40,60)', border: 'rgba(47,125,246,0.8)' }); put(H.tagMenu, 0, -340, 0, 0.6); t1.add(H.tagMenu);
  // station 2: the owner's phone; a pickup order slip flies in and lands on its screen
  const t2 = H.cont[1];
  const ph = piece({ d: rrect(-74, -290, 148, 276, 24), fill: [30, 32, 40], res: 3 }); put(ph, 0, 0, 0, 0); t2.add(ph);
  H.screen2 = piece({ d: rrect(-64, -278, 128, 252, 14), fill: [246, 244, 238], res: 3.5, edge: 'none', coreW: 0, dynamic: true, shadow: false, paint: (g, sh, e) => phoneScreen(g, e || { mode: 0, u: 0 }) }); put(H.screen2, 0, 0, 0, 0.3); unlit(H.screen2); t2.add(H.screen2);
  H.tagPick = makeTag('pickup orders', { font: '600 40px "Instrument Sans"', h: 70, fill: [252, 250, 244], ink: 'rgb(30,40,60)', border: 'rgba(47,125,246,0.8)' }); put(H.tagPick, 0, -380, 0, 0.6); t2.add(H.tagPick);
  H.slip = piece({ d: 'M -40 -50 L 40 -50 L 40 42 L 30 50 L 20 42 L 10 50 L 0 42 L -10 50 L -20 42 L -30 50 L -40 42 Z', fill: [255, 252, 244], res: 4, paint: (g) => { g.fillStyle = 'rgb(214,156,86)'; g.beginPath(); g.arc(0, -14, 20, 0, 7); g.fill(); g.fillStyle = 'rgb(248,214,128)'; g.beginPath(); g.arc(0, -14, 15, 0, 7); g.fill(); g.fillStyle = 'rgb(248,196,60)'; g.beginPath(); g.arc(-4, -18, 5, 0, 7); g.fill(); g.beginPath(); g.arc(6, -8, 4, 0, 7); g.fill(); g.fillStyle = 'rgba(60,60,70,0.45)'; g.fillRect(-28, 16, 56, 6); g.fillRect(-28, 28, 36, 6); } });
  addTo(F, H.slip, 0, 0, 0, 14);
  // station 3: the chat: a question bubble, an answer bubble that types and fills, and a sun and moon disc above
  const t3 = H.cont[2];
  H.qB = piece({ d: 'M -80 -60 L 80 -60 Q 96 -60 96 -44 L 96 20 Q 96 36 80 36 L -20 36 L -52 62 L -44 36 L -80 36 Q -96 36 -96 20 L -96 -44 Q -96 -60 -80 -60 Z', fill: [252, 250, 244], res: 3, paint: (g) => { text(g, '?', 0, 22, { font: '700 76px "Playfair Display"', fill: 'rgb(30,40,60)' }); } });
  H.qBg = new THREE.Group(); H.qBg.add(H.qB); put(H.qB, 0, 0, 0, 0); H.qBg.position.set(-20, 230, 0.4); t3.add(H.qBg);
  H.aB = piece({ d: 'M -96 -62 L 96 -62 Q 112 -62 112 -46 L 112 26 Q 112 42 96 42 L 50 42 L 40 70 L 22 42 L -96 42 Q -112 42 -112 26 L -112 -46 Q -112 -62 -96 -62 Z', fill: [47, 125, 246], res: 3, dynamic: true, paint: (g, sh, e) => answerBubble(g, e || { mode: 0, f: 0 }) });
  H.aBg = new THREE.Group(); H.aBg.add(H.aB); put(H.aB, 0, 0, 0, 0); H.aBg.position.set(14, 104, 0.6); t3.add(H.aBg);
  H.tagChat = makeTag('chat', { font: '600 40px "Instrument Sans"', h: 70, fill: [252, 250, 244], ink: 'rgb(30,40,60)', border: 'rgba(47,125,246,0.8)' }); put(H.tagChat, 0, -400, 0, 0.6); t3.add(H.tagChat);
  H.disc = new THREE.Group(); H.disc.position.set(76, 330, 0.8); t3.add(H.disc);
  H.sun = piece({ d: (() => { let p = ''; for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8, r = k % 2 ? 30 : 42; p += (k ? 'L ' : 'M ') + (Math.cos(a) * r).toFixed(1) + ' ' + (Math.sin(a) * r).toFixed(1) + ' '; } return p + 'Z'; })(), fill: [250, 196, 60], res: 3, paint: (g) => { g.fillStyle = 'rgb(255,220,110)'; g.beginPath(); g.arc(0, 0, 24, 0, 7); g.fill(); } }); put(H.sun, 0, 0, 0, 0); H.disc.add(H.sun);
  H.moon = piece({ d: circle(0, 0, 34, 40) + circle(16, -10, 30, 40), rule: 'evenodd', fill: [60, 70, 130], res: 3, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.8)'; for (const [x, y] of [[-34, -30], [30, 20], [-10, 38]]) { g.beginPath(); g.arc(x, y, 2.5, 0, 7); g.fill(); } } }); put(H.moon, 0, 0, 0, 0.05); H.disc.add(H.moon);
  H.creases = creases(F, -340, -80, 1760, 2160, 8, 30, 5);
  return s;
}
// the owner's phone: mode 0 idle (a quiet home screen), 1 the order card arrived (pizza, two lines, a tick)
export function phoneScreen(g, e) {
  const { mode, u = 0 } = e;
  g.fillStyle = 'rgb(236,240,248)'; g.fillRect(-70, -284, 140, 264);
  g.fillStyle = 'rgba(47,125,246,0.18)'; for (let k = 0; k < 6; k++) { g.beginPath(); g.roundRect(-52 + (k % 3) * 38, -250 + Math.floor(k / 3) * 40, 26, 26, 7); g.fill(); }
  if (mode >= 1) {
    const y = -170 + 14 * (1 - u);
    g.fillStyle = `rgba(255,255,255,${0.6 + 0.4 * u})`; g.beginPath(); g.roundRect(-58, y, 116, 120, 12); g.fill(); g.strokeStyle = 'rgb(47,125,246)'; g.lineWidth = 4; g.stroke();
    g.fillStyle = 'rgb(214,156,86)'; g.beginPath(); g.arc(-26, y + 36, 18, 0, 7); g.fill(); g.fillStyle = 'rgb(248,214,128)'; g.beginPath(); g.arc(-26, y + 36, 13, 0, 7); g.fill(); g.fillStyle = 'rgb(248,196,60)'; g.beginPath(); g.arc(-29, y + 33, 4.5, 0, 7); g.fill();
    g.fillStyle = 'rgba(40,40,50,0.6)'; g.fillRect(2, y + 24, 44, 7); g.fillStyle = 'rgba(40,40,50,0.35)'; g.fillRect(2, y + 40, 30, 6); g.fillRect(-46, y + 70, 92, 6);
    if (mode >= 2) { g.fillStyle = 'rgb(46,160,92)'; g.beginPath(); g.arc(0, y + 160, 26, 0, 7); g.fill(); g.strokeStyle = 'rgb(255,255,255)'; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(-11, y + 160); g.lineTo(-3, y + 168); g.lineTo(12, y + 151); g.stroke(); }
  }
}
// the answer bubble: mode 0 empty, 1 typing dots, 2 the answer (lines) with a tick
export function answerBubble(g, e) {
  const { mode, f } = e;
  g.fillStyle = 'rgb(47,125,246)'; g.fillRect(-120, -70, 240, 150);
  g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(-110, -62, 220, 30);
  if (mode === 1) { for (let k = 0; k < 3; k++) { const b = Math.max(0, Math.sin(f * 0.5 - k * 0.9)); g.fillStyle = `rgba(255,255,255,${0.55 + 0.45 * b})`; g.beginPath(); g.arc(-34 + k * 34, -10 - 7 * b, 11, 0, 7); g.fill(); } }
  else if (mode === 2) { g.fillStyle = 'rgba(255,255,255,0.95)'; for (const [x, y, w] of [[-90, -40, 150], [-90, -16, 120], [-90, 8, 90]]) { g.beginPath(); g.roundRect(x, y, w, 11, 5.5); g.fill(); }
    g.strokeStyle = 'rgb(255,255,255)'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.moveTo(44, 10); g.lineTo(58, 22); g.lineTo(84, -4); g.stroke(); }
}
// ================================================================ the lockup sheet: cream paper that unfolds down over the map
export function buildLock() {
  const s = makeSet('lock', [540, -60]), H = s.h, F = s.w.front.inner;
  addTo(F, piece({ d: rect(-340, -80, 1760, 2160), stock: ST.cream, edge: 'none', coreW: 0, res: 0.45, shadow: false, paint: (g) => { const gr = g.createRadialGradient(TW.lock[0], TW.lock[1], 100, TW.lock[0], TW.lock[1], 1200); gr.addColorStop(0, 'rgba(255,253,246,0.7)'); gr.addColorStop(1, 'rgba(200,186,160,0.3)'); g.fillStyle = gr; g.fillRect(-340, -80, 1760, 2160); } }), 0, 0, 0, 40);
  H.card = addTo(F, piece({ d: rect(-340, -150, 680, 420), fill: [250, 247, 240], res: 3, edge: 'none', coreW: 0, shadow: false, paint: (g) => { g.clearRect(-360, -170, 720, 460); paintLockup(g, 0, 0, 1.04); } }), TW.lock[0], TW.lock[1], 0, 40.5); unlit(H.card);
  // a small pineapple ring and a pizza at the foot of the sheet, as a sign-off from the story (drawn, no words)
  H.ring = makeRing(46, 301); addTo(F, H.ring, TW.lock[0] - 70, TW.lock[1] + 330, 0.3, 41);
  H.pz = makePizza(62, 302); H.pz.position.set(TW.lock[0] + 40, -(TW.lock[1] + 330), 41); F.add(H.pz); const r2 = makeRing(18, 303); put(r2, 8, -6, 0, 1.2); H.pz.add(r2);
  H.creases = creases(F, -340, -80, 1760, 2160, 8, 40.2, 7);
  return s;
}
