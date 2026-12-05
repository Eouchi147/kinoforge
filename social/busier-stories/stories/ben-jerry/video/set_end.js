// set_end.js: set 6 (the shop door, close: the lesson) and set 7 (a present-day cafe, a paper street map with a pin, a paper phone,
// the sun and moon on their wheel, and the Busier card).
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, rng, rgb, mixc, circle, ellipse, poly, rect, rrect } from './paper.js';
import { FLOOR, ST, makeSet, addTo, flap, hang, text, makeBooklet } from './sets.js';

// ================================================================ the door
export function buildDoor() {
  const s = makeSet('door'), H = s.h, M = s.w.mid.inner;
  const hl = H.halfL = new THREE.Group(), hr = H.halfR = new THREE.Group(); M.add(hl, hr);
  // left flat: wall, a lit window, the sconce, a plant
  addTo(hl, piece({ d: rect(-420, -300, 950, 1900), stock: ST.clap, res: 0.8, prot: 0 }), 0, 0, 0, -20);
  addTo(hl, piece({ d: rect(90, 760, 220, 260), stock: ST.night, res: 1.2, paint: (g) => { g.fillStyle = 'rgba(255,214,140,0.75)'; g.fillRect(90, 760, 220, 260); g.fillStyle = 'rgba(160,90,40,0.5)'; g.fillRect(90, 930, 220, 90); } }), 0, 0, 0, -19.8);
  for (const [x, y, w, h] of [[80, 750, 240, 16], [80, 1010, 240, 20], [80, 750, 16, 280], [304, 750, 16, 280], [196, 760, 8, 250]]) addTo(hl, piece({ d: rect(x, y, w, h), stock: ST.white, res: 1.5 }), 0, 0, 0, -19.6);
  H.sconce = addTo(hl, piece({ d: ellipse(0, 0, 26, 34), fill: [255, 226, 160], res: 2, coreW: 0, shadow: false }), 440, 830, 0, -19.5); H.sconce.material = glowMaterial(H.sconce.userData.tex);
  addTo(hl, piece({ d: 'M -30 -40 L 30 -40 L 22 20 L -22 20 Z', stock: ST.black, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,220,150,0.5)'; g.fillRect(-20, -32, 40, 46); } }), 440, 850, 0, -19.4);
  addTo(hl, piece({ d: rect(-24, 0, 48, 10), stock: ST.black, res: 2 }), 440, 878, 0, -19.4);
  addTo(hl, piece({ d: 'M -46 0 L 46 0 L 36 -90 L -36 -90 Z', stock: ST.terra, res: 2 }), 200, 1580, 0, -19);
  for (let k = 0; k < 7; k++) addTo(hl, piece({ d: `M 0 0 Q 20 -70 ${-24 + k * 8} -170 Q -16 -80 0 0 Z`, stock: k % 2 ? ST.green : ST.greenL, res: 2 }), 200 + (k - 3) * 7, 1494, (k - 3) * 0.22, -19.2 + k * 0.01);
  addTo(hl, piece({ d: rect(-420, 1560, 950, 60), stock: ST.woodD, res: 1 }), 0, 0, 0, -18.8);
  // right flat: wall with the doorway cut out, the interior behind it, the door on its hinge
  addTo(hr, piece({ d: rect(480, -300, 1020, 1900) + rect(530, 760, 280, 800), rule: 'evenodd', stock: ST.clap, res: 0.8, prot: 0 }), 0, 0, 0, -19.9);
  H.inside = addTo(hr, piece({ d: rect(520, 750, 300, 820), stock: ST.cream, res: 1.2, paint: (g) => {
    g.fillStyle = 'rgb(246,214,150)'; g.fillRect(520, 750, 300, 820);
    g.fillStyle = 'rgb(200,62,48)'; g.fillRect(520, 1240, 300, 320); g.fillStyle = 'rgb(240,232,210)'; g.fillRect(520, 1230, 300, 18);
    g.fillStyle = 'rgba(180,220,230,0.8)'; g.fillRect(540, 1140, 260, 90); const cols = ['rgb(240,170,176)', 'rgb(250,240,214)', 'rgb(150,100,70)', 'rgb(160,210,150)']; for (let k = 0; k < 4; k++) { g.fillStyle = cols[k]; g.beginPath(); g.ellipse(580 + k * 60, 1200, 24, 14, 0, 0, 7); g.fill(); }
    g.fillStyle = 'rgb(50,50,50)'; g.fillRect(560, 860, 220, 150); g.strokeStyle = 'rgb(240,240,230)'; g.lineWidth = 3; for (let k = 0; k < 3; k++) { const x = 600 + k * 70; g.beginPath(); g.moveTo(x - 14, 930); g.lineTo(x, 975); g.lineTo(x + 14, 930); g.closePath(); g.stroke(); g.beginPath(); g.arc(x, 922, 15, Math.PI, 0); g.stroke(); }
    g.fillStyle = 'rgba(255,250,220,0.9)'; g.beginPath(); g.arc(670, 800, 16, 0, 7); g.fill(); g.fillStyle = 'rgb(40,40,40)'; g.fillRect(668, 750, 4, 36);
  } }), 0, 0, 0, -20.4);
  H.insideGlow = addTo(hr, piece({ d: rect(530, 760, 280, 800), fill: [255, 220, 150], res: 0.5, coreW: 0, shadow: false, edge: 'none' }), 0, 0, 0, -20.2); H.insideGlow.material = glowMaterial(H.insideGlow.userData.tex); H.insideGlow.material.opacity = 0.0;
  for (const [x, y, w, h] of [[512, 742, 316, 22], [512, 742, 22, 830], [806, 742, 22, 830]]) addTo(hr, piece({ d: rect(x, y, w, h), stock: ST.white, res: 1.5 }), 0, 0, 0, -19.3);
  H.door = addTo(hr, piece({ d: rect(532, 762, 276, 798), stock: ST.green, res: 1.5, pivot: [808, 1160], paint: (g) => {
    g.fillStyle = 'rgba(255,224,160,0.55)'; for (let k = 0; k < 4; k++) g.fillRect(556 + (k % 2) * 118, 790 + (k >> 1) * 140, 108, 128);
    g.strokeStyle = 'rgba(20,50,30,0.55)'; g.lineWidth = 4; g.strokeRect(556, 1100, 226, 190); g.strokeRect(556, 1310, 226, 220);
    g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(540, 770, 10, 780);
  } }), 808, 1160, 0, -19.6);
  H.knob = addTo(hr, brad(9), 0, 0, 0, -19.1);
  H.spill = addTo(M, piece({ d: poly([[530, 1556], [810, 1556], [930, 1660], [430, 1660]]), fill: [255, 220, 150], res: 0.6, coreW: 0, shadow: false, edge: 'torn' }), 0, 0, 0, 31.6); H.spill.material = glowMaterial(H.spill.userData.tex);
  H.mat = addTo(hr, piece({ d: rect(540, 1562, 260, 26), stock: ST.kraftD, res: 1.5 }), 0, 0, 0, -18.6);
  H.wedge = addTo(M, piece({ d: 'M -34 0 L 34 0 L 34 -26 Z', stock: ST.kraft, res: 2.5 }), 0, 0, 0, 31.8);
  H.book = makeBooklet().cover; addTo(M, H.book, 0, 0, 0, 33.3);
  return s;
}

// ================================================================ the present-day cafe
export function buildShop() {
  const s = makeSet('shop'), H = s.h, R = rng(61);
  const back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner;
  addTo(back, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.skyDay, edge: 'none', coreW: 0, res: 0.8, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 200, 0, 1300); gr.addColorStop(0, 'rgba(60,110,190,0.3)'); gr.addColorStop(1, 'rgba(255,244,220,0.5)'); g.fillStyle = gr; g.fillRect(-420, -260, 1920, 2200); } }), 0, 0);
  H.clouds = []; for (const [x, y, sc] of [[160, 520, 0.9], [900, 420, 1.1], [600, 640, 0.6]]) H.clouds.push(addTo(back, piece({ d: `M ${-90 * sc} 0 Q ${-96 * sc} ${-40 * sc} ${-50 * sc} ${-44 * sc} Q ${-30 * sc} ${-84 * sc} ${10 * sc} ${-70 * sc} Q ${40 * sc} ${-96 * sc} ${70 * sc} ${-56 * sc} Q ${104 * sc} ${-50 * sc} ${96 * sc} 0 Z`, stock: ST.white, edge: 'torn', res: 1.5 }), x, y, 0, 1));
  // the night sky: a flat that is flown in in front of the day sky
  H.night = hang(back, piece({ d: rect(-420, -1700, 1920, 1700), stock: ST.skyNight, res: 0.6, edge: 'cut', cutOpts: { amp: 1.4 }, paint: (g) => { const r = rng(4); g.fillStyle = 'rgba(255,246,210,0.95)'; for (let k = 0; k < 70; k++) { g.beginPath(); g.arc(-400 + r() * 1880, -1680 + r() * 1300, 1.5 + r() * 2.5, 0, 7); g.fill(); } } }), [[-200, -1700], [1300, -1700]], 2);
  // the sun and moon on a wheel behind the roofs
  const wh = H.wheel = new THREE.Group(); deco.add(wh); wh.position.set(560, -1420, 0);
  const sun = piece({ d: circle(0, 0, 70, 40), stock: ST.yellow, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,250,220,0.5)'; g.beginPath(); g.arc(-18, -18, 26, 0, 7); g.fill(); } });
  const moon = piece({ d: circle(0, 0, 60, 40) + circle(26, -16, 52, 40), rule: 'evenodd', stock: ST.cream, res: 2 });
  const arm = piece({ d: rect(-5, -760, 10, 1520), stock: ST.woodDk, res: 1 });
  put(arm, 0, 0, 0, 0.5); wh.add(arm); put(sun, 0, -740, 0, 1); wh.add(sun); put(moon, 0, 740, Math.PI, 1); wh.add(moon);
  const hub = brad(14); put(hub, 0, 0, 0, 1.2); wh.add(hub);
  addTo(deco, piece({ d: 'M -420 1500 L -420 1180 L -260 1180 L -260 1100 L -120 1100 L -120 1200 L 60 1200 L 60 1140 L 200 1140 L 200 1220 L 900 1220 L 900 1120 L 1060 1120 L 1060 1190 L 1500 1190 L 1500 1500 Z', stock: ST.sageD, res: 1, coreW: 0.6 }), 0, 0, 0, 3);
  H.roofLights = []; for (let k = 0; k < 8; k++) H.roofLights.push(addTo(deco, piece({ d: rect(0, 0, 10, 12), fill: [250, 210, 130], res: 3, coreW: 0, shadow: false }), [-340, -200, -80, 100, 160, 940, 1000, 1200][k], [1220, 1140, 1240, 1180, 1250, 1160, 1230, 1220][k], 0, 3.2));
  // the street on the boards
  addTo(M, piece({ d: rect(-420, 1540, 1920, 70), stock: ST.grey, res: 1, paint: (g) => { g.fillStyle = 'rgba(40,40,50,0.3)'; for (let x = -420; x < 1500; x += 140) g.fillRect(x, 1540, 3, 70); } }), 0, 0, 0, -34);
  // ---- the cafe front (pops up)
  const PY = 1560; H.shopF = flap(s, 'mid', PY); const sh = H.shopF.inner;
  addTo(sh, piece({ d: rect(300, 830, 580, PY - 830), stock: ST.tealD, res: 1.2, prot: 1.5 }), 0, 0, 0, -26);
  addTo(sh, piece({ d: rect(284, 812, 612, 30), stock: ST.cream, res: 1.5 }), 0, 0, 0, -25.8);
  addTo(sh, piece({ d: rrect(420, 858, 340, 76, 10), stock: ST.cream2, res: 2, paint: (g) => { g.strokeStyle = 'rgb(44,92,100)'; g.lineWidth = 3; g.strokeRect(430, 868, 320, 56); g.save(); g.translate(590, 896); g.fillStyle = 'rgb(44,92,100)'; g.beginPath(); g.moveTo(-18, -14); g.lineTo(18, -14); g.lineTo(14, 14); g.lineTo(-14, 14); g.fill(); g.lineWidth = 4; g.strokeStyle = 'rgb(44,92,100)'; g.beginPath(); g.arc(20, -2, 8, -1.4, 1.4); g.stroke(); g.lineWidth = 2; for (const x of [-8, 0, 8]) { g.beginPath(); g.moveTo(x, -20); g.quadraticCurveTo(x + 5, -26, x, -32); g.stroke(); } g.restore(); } }), 0, 0, 0, -25.6);
  H.win = addTo(sh, piece({ d: rect(330, 1080, 290, 330), stock: ST.cream, res: 1.2, paint: (g) => {
    g.fillStyle = 'rgb(232,206,160)'; g.fillRect(330, 1080, 290, 330); g.fillStyle = 'rgb(130,84,56)'; g.fillRect(330, 1300, 290, 110); g.fillStyle = 'rgb(240,232,214)'; g.fillRect(330, 1292, 290, 12);
    g.fillStyle = 'rgb(70,70,76)'; g.fillRect(360, 1220, 80, 72); g.fillStyle = 'rgb(200,200,206)'; g.fillRect(372, 1232, 56, 12);
    for (let k = 0; k < 5; k++) { g.fillStyle = ['rgb(240,236,226)', 'rgb(200,62,48)', 'rgb(44,92,100)', 'rgb(240,236,226)', 'rgb(214,160,64)'][k]; g.fillRect(470 + k * 26, 1268, 18, 24); }
    g.fillStyle = 'rgb(110,70,46)'; g.fillRect(460, 1180, 140, 8); for (let k = 0; k < 4; k++) { g.fillStyle = 'rgb(240,236,226)'; g.fillRect(468 + k * 34, 1156, 20, 24); }
    for (const x of [400, 540]) { g.fillStyle = 'rgb(40,40,40)'; g.fillRect(x - 1, 1080, 2, 50); g.fillStyle = 'rgb(214,160,64)'; g.beginPath(); g.moveTo(x - 22, 1150); g.lineTo(x + 22, 1150); g.lineTo(x + 10, 1128); g.lineTo(x - 10, 1128); g.fill(); }
  } }), 0, 0, 0, -25.4);
  H.winGlow = addTo(sh, piece({ d: rect(330, 1080, 290, 330), fill: [255, 214, 140], res: 0.5, coreW: 0, shadow: false, edge: 'none' }), 0, 0, 0, -25.3); H.winGlow.material = glowMaterial(H.winGlow.userData.tex);
  addTo(sh, piece({ d: rect(330, 1080, 290, 330), fill: [255, 255, 255], res: 0.8, coreW: 0, shadow: false, edge: 'none', paint: (g) => { g.clearRect(320, 1070, 310, 350); g.fillStyle = 'rgba(255,255,255,0.22)'; g.beginPath(); g.moveTo(350, 1080); g.lineTo(420, 1080); g.lineTo(360, 1410); g.lineTo(340, 1410); g.fill(); } }), 0, 0, 0, -25.2);
  for (const [x, y, w, h] of [[320, 1070, 310, 14], [320, 1404, 310, 18], [320, 1070, 14, 350], [616, 1070, 14, 350]]) addTo(sh, piece({ d: rect(x, y, w, h), stock: ST.cream, res: 1.5 }), 0, 0, 0, -25.1);
  // the doorway, with the door swung open and wedged
  addTo(sh, piece({ d: rect(670, 1090, 150, PY - 1090), stock: ST.cream, res: 1.2, paint: (g) => { g.fillStyle = 'rgb(232,200,150)'; g.fillRect(670, 1090, 150, PY - 1090); g.fillStyle = 'rgb(130,84,56)'; g.fillRect(670, 1350, 150, 210); } }), 0, 0, 0, -25.4);
  H.doorGlow = addTo(sh, piece({ d: rect(670, 1090, 150, PY - 1090), fill: [255, 214, 140], res: 0.5, coreW: 0, shadow: false, edge: 'none' }), 0, 0, 0, -25.3); H.doorGlow.material = glowMaterial(H.doorGlow.userData.tex);
  addTo(sh, piece({ d: poly([[820, 1090], [870, 1070], [870, 1580], [820, PY]]), stock: ST.mustard, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(255,240,200,0.4)'; g.fillRect(826, 1110, 36, 200); } }), 0, 0, 0, -24.8);
  addTo(sh, piece({ d: 'M -22 0 L 22 0 L 22 -18 Z', stock: ST.kraft, res: 2.5 }), 846, PY + 4, 0, -24.6);
  for (const [x, y, w, h] of [[660, 1080, 170, 14], [660, 1080, 12, PY - 1080], [818, 1080, 12, PY - 1080]]) addTo(sh, piece({ d: rect(x, y, w, h), stock: ST.cream, res: 1.5 }), 0, 0, 0, -25.0);
  // awning and string lights
  addTo(sh, piece({ d: (() => { let p = 'M 296 960 L 884 960 L 904 1040 '; for (let x = 904; x > 276; x -= 52.3) p += `Q ${x - 26} 1068 ${x - 52.3} 1040 `; return p + 'Z'; })(), stock: ST.awning, res: 1.2, prot: 0 }), 0, 0, 0, -24.4);
  H.bulbs = []; for (let k = 0; k < 11; k++) { const x = 300 + k * 58, y = 1084 + 14 * Math.sin((k / 10) * Math.PI); const b = addTo(sh, piece({ d: circle(0, 0, 7, 12), fill: [255, 226, 150], res: 3, coreW: 0, shadow: false }), x, y, 0, -24.2); b.material = glowMaterial(b.userData.tex); H.bulbs.push(b); }
  addTo(sh, piece({ d: (() => { let p = 'M 300 1080 '; for (let k = 1; k <= 10; k++) p += `L ${300 + k * 58} ${1084 + 14 * Math.sin((k / 10) * Math.PI)} `; for (let k = 10; k >= 0; k--) p += `L ${300 + k * 58} ${1081 + 14 * Math.sin((k / 10) * Math.PI)} `; return p + 'Z'; })(), fill: [40, 40, 40], res: 1.5, coreW: 0 }), 0, 0, 0, -24.3);
  // planters
  for (const x of [270, 910]) { addTo(sh, piece({ d: 'M -40 0 L 40 0 L 32 -70 L -32 -70 Z', stock: ST.terra, res: 2 }), x, PY + 6, 0, -23.6); for (let k = 0; k < 6; k++) addTo(sh, piece({ d: ellipse(0, 0, 26, 34), stock: k % 2 ? ST.green : ST.greenL, res: 2, edge: 'torn' }), x - 30 + k * 12, PY - 90 - (k % 3) * 18, (k - 3) * 0.3, -23.7 - k * 0.01); }
  // ---- the paper phone on a plinth (the phone folds up from the plinth top)
  H.plinthF = flap(s, 'mid', 1600); const pl = H.plinthF.inner;
  addTo(pl, piece({ d: rect(200, 1260, 180, 340), stock: ST.cream, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(120,100,70,0.25)'; g.fillRect(200, 1260, 180, 14); g.strokeStyle = 'rgba(120,100,70,0.4)'; g.lineWidth = 3; g.strokeRect(222, 1300, 136, 260); } }), 0, 0, 0, 22);
  addTo(pl, piece({ d: rect(186, 1246, 208, 22), stock: ST.woodD, res: 1.5 }), 0, 0, 0, 22.2);
  H.phoneF = flap(s, 'mid', 1250, 290);
  addTo(H.phoneF.inner, piece({ d: 'M 250 1250 L 330 1250 L 316 1232 L 264 1232 Z', stock: ST.black, res: 2 }), 0, 0, 0, 22.4);
  addTo(H.phoneF.inner, piece({ d: rrect(196, 870, 188, 368, 30), stock: ST.black, res: 2.5 }), 0, 0, 0, 22.5);
  H.screen = addTo(H.phoneF.inner, piece({ d: rrect(208, 896, 164, 318, 18), fill: [240, 238, 230], res: 3.5, edge: 'none', coreW: 0, dynamic: true, shadow: false, paint: (g, sh, e) => phoneScreen(g, e || { mode: 0, f: 0 }) }), 0, 0, 0, 22.6);
  H.screen.material = glowMaterial(H.screen.userData.tex);
  // ---- the paper street map (slides in on a rail from the left), with a pin that drops on the cafe on "found"
  H.map = new THREE.Group(); M.add(H.map);
  const mp = piece({ d: 'M -160 -136 L -80 -128 L 0 -136 L 80 -128 L 160 -136 L 160 136 L 80 128 L 0 136 L -80 128 L -160 136 Z', stock: ST.cream2, res: 3, prot: 0, paint: (g) => {
    g.fillStyle = 'rgb(236,232,214)'; g.fillRect(-170, -140, 340, 280);
    g.fillStyle = 'rgb(176,206,150)'; g.beginPath(); g.ellipse(-92, 64, 54, 40, 0.3, 0, 7); g.fill(); g.beginPath(); g.ellipse(104, -84, 40, 30, -0.4, 0, 7); g.fill();
    g.strokeStyle = 'rgb(120,170,214)'; g.lineWidth = 16; g.lineCap = 'round'; g.beginPath(); g.moveTo(-170, -40); g.bezierCurveTo(-90, -70, -40, 10, 30, 110); g.lineTo(60, 150); g.stroke();
    g.fillStyle = 'rgb(214,206,186)'; const R = rng(9); for (let k = 0; k < 16; k++) { const x = -150 + (k % 4) * 80 + R() * 20, y = -126 + Math.floor(k / 4) * 66 + R() * 14; g.fillRect(x, y, 34 + R() * 16, 24 + R() * 10); }
    g.strokeStyle = 'rgb(255,255,255)'; g.lineWidth = 9; g.lineCap = 'butt';
    for (const y of [-60, 10, 80]) { g.beginPath(); g.moveTo(-170, y); g.lineTo(170, y + 6); g.stroke(); }
    for (const x of [-110, -20, 70]) { g.beginPath(); g.moveTo(x, -140); g.lineTo(x + 8, 140); g.stroke(); }
    g.strokeStyle = 'rgb(240,190,90)'; g.lineWidth = 12; g.beginPath(); g.moveTo(-170, 120); g.lineTo(150, -140); g.stroke();
    g.setLineDash([10, 9]); g.strokeStyle = 'rgb(47,125,246)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-150, 124); g.lineTo(-20, 16); g.lineTo(28, 14); g.stroke(); g.setLineDash([]);
    for (const [x0, x1, k] of [[-160, -80, 0.10], [-80, 0, -0.06], [0, 80, 0.10], [80, 160, -0.06]]) { g.fillStyle = k > 0 ? `rgba(255,255,255,${k})` : `rgba(80,60,40,${-k})`; g.fillRect(x0, -140, x1 - x0, 280); }
    g.strokeStyle = 'rgba(120,100,70,0.35)'; g.lineWidth = 2; for (const x of [-80, 0, 80]) { g.beginPath(); g.moveTo(x, -136); g.lineTo(x, 136); g.stroke(); }
  } });
  put(mp, 0, 0, 0, 26); H.map.add(mp); H.mapCard = mp;
  // the drop shadow and the pin itself (its tip sits on the map at (30, 14))
  H.pinShadow = piece({ d: ellipse(0, 0, 16, 6), fill: [60, 40, 30], res: 3, coreW: 0, shadow: false, edge: 'none' }); put(H.pinShadow, 30, 14, 0, 26.2); H.pinShadow.material.transparent = true; H.map.add(H.pinShadow);
  H.pin = new THREE.Group(); H.map.add(H.pin);
  const pinP = piece({ d: 'M 0 0 C -6 -14 -30 -34 -30 -58 C -30 -98 30 -98 30 -58 C 30 -34 6 -14 0 0 Z', fill: [214, 64, 52], res: 4, prot: 0, paint: (g) => {
    g.fillStyle = 'rgb(255,250,240)'; g.beginPath(); g.arc(0, -58, 16, 0, 7); g.fill();
    g.fillStyle = 'rgb(44,92,100)'; g.beginPath(); g.moveTo(-8, -64); g.lineTo(8, -64); g.lineTo(6, -51); g.lineTo(-6, -51); g.fill(); g.strokeStyle = 'rgb(44,92,100)'; g.lineWidth = 2.5; g.beginPath(); g.arc(9, -58, 4, -1.4, 1.4); g.stroke();
    g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.ellipse(-14, -70, 6, 10, -0.5, 0, 7); g.fill();
  } });
  put(pinP, 0, 0, 0, 26.6); H.pin.add(pinP);
  // the Booked tags (on strings) and the Busier card
  const tag = () => piece({ d: 'M -84 -30 L 62 -30 L 84 0 L 62 30 L -84 30 Z', fill: [46, 150, 92], res: 4, prot: 0, paint: (g) => { g.fillStyle = 'rgb(240,246,240)'; g.beginPath(); g.arc(64, 0, 6, 0, 7); g.fill(); text(g, 'Booked', -10, 13, { font: '600 36px "Instrument Sans"', fill: 'rgb(255,255,255)' }); } });
  H.tag1 = hang(M, tag(), [[64, 0]], 34); H.tag1.children[0].position.set(-64, 0, 34);
  H.tag2 = hang(M, tag(), [[64, 0]], 34.5); H.tag2.children[0].position.set(-64, 0, 34.5);
  for (const tg of [H.tag1, H.tag2]) { const sstr = tg.children[1]; sstr.position.set(0, 0, 34); }
  H.lock = hang(M, lockupCard(), [[-240, 0], [240, 0]], 40, [200, 196, 186]);
  H.lock.children[0].material = glowMaterial(H.lock.children[0].userData.tex);
  return s;
}
export function phoneScreen(g, e) {
  const { mode, f } = e;
  g.fillStyle = 'rgb(244,242,236)'; g.fillRect(200, 890, 180, 330);
  g.fillStyle = 'rgb(44,92,100)'; g.fillRect(208, 896, 164, 110); g.fillStyle = 'rgb(196,60,50)'; for (let k = 0; k < 5; k++) g.fillRect(238 + k * 22, 930, 11, 14); g.fillStyle = 'rgb(240,236,226)'; g.fillRect(238, 944, 110, 46);
  g.fillStyle = 'rgba(60,60,70,0.45)'; for (let k = 0; k < 3; k++) g.fillRect(222, 1024 + k * 14, [120, 136, 90][k], 6);
  if (mode === 1) { // ringing: a green call circle and sound arcs
    const p = 1 + 0.08 * Math.sin(f * 1.3);
    g.fillStyle = 'rgb(46,170,90)'; g.beginPath(); g.arc(290, 1130, 34 * p, 0, 7); g.fill();
    g.save(); g.translate(290, 1130); g.rotate(-0.6); g.fillStyle = 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-18, -6, 36, 12, 6); g.fill(); g.fillRect(-18, -6, 9, 18); g.fillRect(9, -6, 9, 18); g.restore();
    g.strokeStyle = 'rgba(46,170,90,0.8)'; g.lineWidth = 4; for (let k = 1; k <= 2; k++) { g.beginPath(); g.arc(290, 1130, 34 + k * 14 + (f % 6), -0.9, 0.9); g.stroke(); g.beginPath(); g.arc(290, 1130, 34 + k * 14 + (f % 6), Math.PI - 0.9, Math.PI + 0.9); g.stroke(); }
  } else if (mode === 3) { // answered: the call is open, a voice line moves
    g.fillStyle = 'rgb(46,170,90)'; g.beginPath(); g.arc(290, 1092, 24, 0, 7); g.fill();
    g.save(); g.translate(290, 1092); g.rotate(-0.6); g.fillStyle = 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-13, -4, 26, 9, 4); g.fill(); g.fillRect(-13, -4, 7, 13); g.fillRect(6, -4, 7, 13); g.restore();
    g.fillStyle = 'rgb(46,150,92)'; for (let k = 0; k < 9; k++) { const h = 8 + 26 * Math.abs(Math.sin(f * 0.55 + k * 1.3) * Math.sin(f * 0.21 + k * 0.7)); g.beginPath(); g.roundRect(234 + k * 13, 1160 - h / 2, 7, h, 3.5); g.fill(); }
  } else if (mode === 2) { // booked
    g.fillStyle = 'rgb(46,150,92)'; g.beginPath(); g.roundRect(222, 1100, 136, 52, 26); g.fill();
    text(g, 'Booked', 290, 1136, { font: '600 26px "Instrument Sans"', fill: 'rgb(255,255,255)' });
    g.strokeStyle = 'rgb(46,150,92)'; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(272, 1178); g.lineTo(286, 1192); g.lineTo(312, 1166); g.stroke();
  } else { g.fillStyle = 'rgba(60,60,70,0.3)'; g.beginPath(); g.roundRect(222, 1110, 136, 40, 20); g.fill(); }
}
// the Busier lockup, set crisp on a cream card: ring #2f7df6 (stroke 18% of its diameter), node #79b4ff at the upper
// right, wordmark Instrument Sans 600, then "More booked customers." and "busier.ca"
export function lockupCard() {
  const Wc = 640, Hc = 400;
  return piece({ d: rrect(-Wc / 2, 0, Wc, Hc, 22), fill: [250, 247, 240], res: 4, prot: 0, edge: 'cut', cutOpts: { amp: 0.3, hf: 0.1, fib: 0.05 }, core: [255, 255, 255], paint: (g) => {
    const grd = g.createLinearGradient(0, 0, 0, Hc); grd.addColorStop(0, 'rgb(252,250,245)'); grd.addColorStop(1, 'rgb(244,240,231)'); g.fillStyle = grd; g.fillRect(-Wc / 2, 0, Wc, Hc);
    g.font = '600 128px "Instrument Sans"'; g.letterSpacing = '-2px'; const tw = g.measureText('Busier').width; g.letterSpacing = '0px';
    const D = 112, gap = 30, total = D + gap + tw, x0 = -total / 2, cy = 150;
    const cx = x0 + D / 2, sw = 0.18 * D, Rm = D / 2 - sw / 2;
    g.strokeStyle = '#2f7df6'; g.lineWidth = sw; g.beginPath(); g.arc(cx, cy, Rm, 0, Math.PI * 2); g.stroke();
    const a = -Math.PI / 4, nx = cx + Rm * Math.cos(a), ny = cy + Rm * Math.sin(a);
    g.fillStyle = 'rgb(250,248,242)'; g.beginPath(); g.arc(nx, ny, sw * 1.05, 0, 7); g.fill();
    g.fillStyle = '#79b4ff'; g.beginPath(); g.arc(nx, ny, sw * 0.78, 0, 7); g.fill();
    text(g, 'Busier', x0 + D + gap, cy + 45, { font: '600 128px "Instrument Sans"', fill: 'rgb(18,28,52)', align: 'left', ls: -2 });
    text(g, 'More booked customers.', 0, 284, { font: '500 42px "Instrument Sans"', fill: 'rgb(40,48,66)' });
    text(g, 'busier.ca', 0, 346, { font: '600 42px "Instrument Sans"', fill: '#2f7df6' });
  } });
}
