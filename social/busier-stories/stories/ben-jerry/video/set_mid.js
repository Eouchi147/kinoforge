// set_mid.js: set 3 (the street: bagels, the machine, ice cream), set 4 (the money) and set 5 (the gas station in
// Burlington, Vermont, a pop-up that unfolds from the stage).
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, rng, rgb, mixc, circle, ellipse, poly, rect, rrect, starPath } from './paper.js';
import { FLOOR, ST, makeSet, addTo, flap, hang, text, makeCone, makeScoop, makeCard } from './sets.js';

// ================================================================ the street at dusk
export function buildStreet() {
  const s = makeSet('street'), H = s.h, R = rng(31);
  const back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner;
  addTo(back, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.dusk, edge: 'none', coreW: 0, res: 0.8, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 0, 0, 1300); gr.addColorStop(0, 'rgba(60,40,90,0.85)'); gr.addColorStop(0.55, 'rgba(150,70,100,0.35)'); gr.addColorStop(1, 'rgba(255,190,120,0.3)'); g.fillStyle = gr; g.fillRect(-420, -260, 1920, 2200); } }), 0, 0);
  H.stars = []; for (let k = 0; k < 14; k++) H.stars.push(addTo(back, piece({ d: circle(0, 0, 3 + R() * 2.5, 8), fill: [255, 240, 210], res: 3, coreW: 0, shadow: false }), -100 + R() * 1300, 300 + R() * 380, 0, 1));
  addTo(deco, piece({ d: 'M -420 1200 L -420 980 L -300 980 L -300 900 L -180 900 L -180 1010 L -40 1010 L -40 940 L 60 940 L 60 860 L 90 840 L 120 860 L 120 1000 L 300 1000 L 300 930 L 460 930 L 460 1020 L 640 1020 L 640 900 L 720 900 L 720 980 L 900 980 L 900 880 L 1040 880 L 1040 990 L 1200 990 L 1200 920 L 1500 920 L 1500 1300 L -420 1300 Z', stock: ST.plum, res: 1, coreW: 0.7, core: [140, 110, 150] }), 0, 0, 0, 1);
  // a water tower on the skyline
  addTo(deco, piece({ d: 'M -50 0 L 50 0 L 44 -90 Q 0 -120 -44 -90 Z', stock: ST.plum, res: 1.5 }), 760, 900, 0, 0.8);
  for (const x of [720, 800]) addTo(deco, piece({ d: rect(-4, 0, 8, 100), stock: ST.plum, res: 1.5 }), x, 900, 0, 0.7);
  H.winLights = []; for (let k = 0; k < 10; k++) H.winLights.push(addTo(deco, piece({ d: rect(0, 0, 9, 12), fill: [250, 206, 120], res: 3, coreW: 0, shadow: false }), -200 + R() * 1400, 960 + R() * 120, 0, 1.4));
  // two empty shopfronts (left and right) with a lane between
  const shop = (x0, w, awn) => {
    addTo(cab, piece({ d: rect(x0, 720, w, 880), stock: ST.brick, res: 1, prot: 0 }), 0, 0, 0, 0);
    addTo(cab, piece({ d: rect(x0 - 10, 700, w + 20, 34), stock: ST.cream, res: 1.2 }), 0, 0, 0, 1);
    addTo(cab, piece({ d: rect(x0 + 40, 1090, w - 170, 300), stock: ST.night, res: 1.2, paint: (g) => { g.fillStyle = 'rgba(255,200,140,0.12)'; g.fillRect(x0 + 40, 1090, w - 170, 300); g.fillStyle = 'rgba(255,255,255,0.12)'; g.beginPath(); g.moveTo(x0 + 60, 1100); g.lineTo(x0 + 110, 1100); g.lineTo(x0 + 70, 1380); g.lineTo(x0 + 50, 1380); g.fill(); } }), 0, 0, 0, 0.5);
    addTo(cab, piece({ d: rect(x0 + 40, 1090, w - 170, 120), stock: ST.cream2, res: 1.2, edge: 'torn' }), 0, 0, 0, 1.3); // a blind half down
    for (const [xx, yy, ww, hh] of [[x0 + 30, 1080, w - 150, 14], [x0 + 30, 1384, w - 150, 18], [x0 + 30, 1080, 14, 322], [x0 + w - 134, 1080, 14, 322]]) addTo(cab, piece({ d: rect(xx, yy, ww, hh), stock: ST.cream, res: 1.2 }), 0, 0, 0, 1.6);
    addTo(cab, piece({ d: rect(x0 + w - 110, 1160, 80, 420), stock: ST.woodDk, res: 1.2 }), 0, 0, 0, 1);
    addTo(cab, piece({ d: (() => { let p = `M ${x0} 980 L ${x0 + w} 980 L ${x0 + w + 20} 1060 `; for (let x = x0 + w + 20; x > x0 - 20; x -= 50) p += `Q ${x - 25} 1086 ${x - 50} 1060 `; return p + 'Z'; })(), stock: awn, res: 1.2 }), 0, 0, 0, 2);
  };
  shop(-260, 560, ST.green); shop(700, 600, ST.awning);
  addTo(cab, piece({ d: rect(300, 900, 400, 700), stock: ST.plum, res: 1, coreW: 0 }), 0, 0, 0, -0.5); // the lane
  // street lamp
  addTo(cab, piece({ d: rect(-6, 0, 12, 760), stock: ST.black, res: 1.5 }), 640, 840, 0, 3);
  H.lampGlow = addTo(cab, piece({ d: circle(0, 0, 26), fill: [255, 230, 170], res: 2, coreW: 0, shadow: false }), 640, 840, 0, 3.4); H.lampGlow.material = glowMaterial(H.lampGlow.userData.tex);
  addTo(cab, piece({ d: 'M -40 0 L 40 0 L 24 -30 L -24 -30 Z', stock: ST.black, res: 2 }), 640, 826, 0, 3.6);
  // sidewalk and curb on the boards
  addTo(M, piece({ d: rect(-420, 1490, 1920, 80), stock: ST.grey, res: 1, cutOpts: { amp: 1 }, paint: (g) => { g.fillStyle = 'rgba(40,40,50,0.3)'; for (let x = -420; x < 1500; x += 160) g.fillRect(x, 1490, 3, 80); } }), 0, 0, 0, -33);
  addTo(M, piece({ d: rect(-420, 1566, 1920, 24), stock: ST.greyD, res: 1 }), 0, 0, 0, -32.5);
  // the bagel, flown in on two strings
  H.bagel = hang(M, piece({ d: circle(0, 120, 120, 64) + circle(0, 120, 42, 32), rule: 'evenodd', stock: ST.mustard, res: 2.5, paint: (g) => {
    const gr = g.createRadialGradient(-30, 90, 10, 0, 120, 125); gr.addColorStop(0, 'rgba(255,230,170,0.45)'); gr.addColorStop(0.6, 'rgba(200,120,40,0.1)'); gr.addColorStop(1, 'rgba(120,60,20,0.45)'); g.fillStyle = gr; g.fillRect(-130, -10, 260, 260);
    const r = rng(3); g.fillStyle = 'rgb(250,240,210)'; for (let k = 0; k < 40; k++) { const a = r() * 6.28, rr = 52 + r() * 60; g.save(); g.translate(Math.cos(a) * rr, 120 + Math.sin(a) * rr); g.rotate(r() * 3); g.beginPath(); g.ellipse(0, 0, 4.5, 2.2, 0, 0, 7); g.fill(); g.restore(); }
  } }), [[-70, 20], [70, 20]], 26);
  // the machine: a big steel bagel oven and mixer on a rail wagon (its group slides on x)
  const mc = H.machine = new THREE.Group(); M.add(mc); mc.userData.z = 0;
  const mp = (m, x, y, rot, z) => { put(m, x, y, rot, z); mc.add(m); return m; };
  mp(piece({ d: rect(-190, -540, 380, 520), stock: ST.steel, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(20,24,30,0.45)'; g.fillRect(-150, -300, 300, 150); g.fillStyle = 'rgba(255,120,40,0.5)'; g.fillRect(-140, -290, 280, 130); g.strokeStyle = 'rgba(30,30,40,0.6)'; g.lineWidth = 3; for (let x = -130; x < 140; x += 22) { g.beginPath(); g.moveTo(x, -290); g.lineTo(x, -160); g.stroke(); } g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(-180, -530, 18, 500); } }), 0, 0, 0, 2);
  mp(piece({ d: 'M -120 0 L 120 0 L 60 -150 L -60 -150 Z', stock: ST.greyD, res: 1.5 }), 0, -540, 0, 1.8); // hopper
  mp(piece({ d: rect(-26, -330, 52, 330), stock: ST.greyD, res: 1.5 }), 120, -560, 0, 1.6); // chimney
  mp(piece({ d: rect(-40, -20, 80, 24), stock: ST.black, res: 1.5 }), 120, -890, 0, 1.7);
  for (const [x, y] of [[-110, -440], [-10, -440]]) { mp(piece({ d: circle(0, 0, 40), stock: ST.cream, res: 2.5, paint: (g) => { g.strokeStyle = 'rgba(40,30,30,0.8)'; g.lineWidth = 2; for (let k = 0; k < 9; k++) { const a = Math.PI * (0.8 + k * 0.175); g.beginPath(); g.moveTo(Math.cos(a) * 30, Math.sin(a) * 30); g.lineTo(Math.cos(a) * 36, Math.sin(a) * 36); g.stroke(); } g.fillStyle = 'rgba(200,40,30,0.8)'; g.beginPath(); g.arc(0, 0, 36, -0.5, 0.1); g.lineTo(0, 0); g.fill(); } }), x, y, 0, 2.4); mp(brad(4), x, y, 0, 2.8); }
  H.needles = [-110, -10].map((x) => mp(piece({ d: 'M -2.5 0 L 2.5 0 L 0.8 -32 L -0.8 -32 Z', fill: [30, 26, 30], res: 3, coreW: 0, pivot: [0, 0] }), x, -440, -0.6, 2.6));
  H.wheel = mp(piece({ d: circle(0, 0, 70, 40) + circle(0, 0, 52, 30), rule: 'evenodd', stock: ST.red, res: 2, paint: (g) => { g.fillStyle = 'rgb(160,40,36)'; for (let k = 0; k < 6; k++) { g.save(); g.rotate(k * Math.PI / 3); g.fillRect(-4, 0, 8, 56); g.restore(); } } }), 200, -330, 0, 1.4);
  H.wheelSpokes = mp(piece({ d: circle(0, 0, 54, 30), fill: [0, 0, 0], res: 2, coreW: 0, paint: (g) => { g.clearRect(-60, -60, 120, 120); g.fillStyle = 'rgb(170,44,38)'; for (let k = 0; k < 6; k++) { g.save(); g.rotate(k * Math.PI / 3); g.fillRect(-4, 0, 8, 54); g.restore(); } g.beginPath(); g.arc(0, 0, 10, 0, 7); g.fill(); } }), 200, -330, 0, 1.45);
  for (const [x, y] of [[-170, -520], [170, -520], [-170, -40], [170, -40], [-170, -280], [170, -280]]) mp(brad(5), x, y, 0, 2.9);
  mp(piece({ d: rect(-230, -24, 460, 30), stock: ST.woodDk, res: 1.5 }), 0, 0, 0, 3); // wagon bed
  H.wheels = [-150, 150].map((x) => mp(piece({ d: circle(0, 0, 30, 24), stock: ST.black, res: 2, paint: (g) => { g.strokeStyle = 'rgba(200,200,200,0.6)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-24, 0); g.lineTo(24, 0); g.moveTo(0, -24); g.lineTo(0, 24); g.stroke(); } }), x, 22, 0, 3.2));
  H.puffs = []; for (let k = 0; k < 4; k++) H.puffs.push(mp(piece({ d: circle(0, 0, 30 + k * 4, 20), stock: ST.grey, res: 1.5, edge: 'torn' }), 120, -900, 0, 1.2 + k * 0.01));
  // the cross-out: two strips of torn red paper
  H.x1 = mp(piece({ d: rect(-300, -30, 600, 60), stock: ST.red, res: 1.5, edge: 'torn' }), 0, -320, 0.85, 4);
  H.x2 = mp(piece({ d: rect(-300, -30, 600, 60), stock: ST.red, res: 1.5, edge: 'torn' }), 0, -320, -0.85, 4.1);
  // the cone, flown down to Ben, and the scoop that drops onto it
  const cn = makeCone(); H.coneHang = hang(M, cn.cone, [[-36, 0]], 24); put(cn.cone, 0, 80, 0, 24, 1.3, 1.3);
  H.cone = cn.cone; H.scoop = addTo(M, makeScoop([246, 214, 150]), 0, 0, 0, 24.2, 1.35, 1.35);
  return s;
}

// ================================================================ the money
function stackPiece(seed, n = 8) {
  return piece({ d: 'M -70 0 L 70 0 L 70 -56 L 86 -70 L -54 -70 L -70 -56 Z', stock: ST.money, res: 3, seed, prot: 0, paint: (g) => {
    g.fillStyle = 'rgb(214,226,196)'; g.beginPath(); g.moveTo(-70, -56); g.lineTo(70, -56); g.lineTo(86, -70); g.lineTo(-54, -70); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(40,80,56,0.7)'; g.lineWidth = 1.4; g.beginPath(); g.ellipse(8, -63, 16, 4.5, 0, 0, 7); g.stroke();
    g.fillStyle = 'rgba(40,80,56,0.4)'; for (let k = 0; k < n; k++) g.fillRect(-70, -52 + k * 6.6, 140, 1.4);
    g.fillStyle = 'rgb(200,160,100)'; g.fillRect(-14, -70, 30, 70); g.fillStyle = 'rgba(120,80,40,0.35)'; g.fillRect(-14, -70, 3, 70); g.fillStyle = 'rgb(220,180,120)'; g.fillRect(-14 + 14, -70, 2, 14);
    g.fillStyle = 'rgba(30,60,40,0.3)'; g.fillRect(70, -56, 16, 56);
  } });
}
export function buildMoney() {
  const s = makeSet('money'), H = s.h, R = rng(41);
  const back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner;
  addTo(back, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.sage, edge: 'none', coreW: 0, res: 0.8, shadow: false, paint: (g) => { g.fillStyle = 'rgba(70,100,80,0.25)'; for (let x = -420; x < 1500; x += 70) g.fillRect(x, -260, 22, 2200); } }), 0, 0);
  addTo(back, piece({ d: rect(-420, -260, 1920, 420), stock: ST.sageD, res: 1, cutOpts: { amp: 1.4 } }), 0, 0, 0, 0.5);
  addTo(back, piece({ d: rect(-420, 150, 1920, 22), stock: ST.cream, res: 1 }), 0, 0, 0, 0.8);
  // a tall window with blinds
  addTo(deco, piece({ d: rect(40, 420, 250, 560), stock: ST.sky, res: 1.2 }), 0, 0, 0, 0);
  for (let y = 430; y < 820; y += 26) addTo(deco, piece({ d: rect(36, y, 258, 18), stock: ST.cream, res: 1.2, cutOpts: { amp: 0.5 } }), 0, 0, (R() - 0.5) * 0.01, 1 + y * 0.0001);
  for (const [x, y, w, h] of [[26, 406, 278, 18], [26, 970, 278, 20], [26, 406, 18, 582], [286, 406, 18, 582]]) addTo(deco, piece({ d: rect(x, y, w, h), stock: ST.walnutL, res: 1.2 }), 0, 0, 0, 1.6);
  // a wall clock and a framed landscape
  addTo(deco, piece({ d: circle(860, 520, 54), stock: ST.walnut, res: 2 }), 0, 0, 0, 1);
  addTo(deco, piece({ d: circle(860, 520, 44), stock: ST.cream, res: 2.5, paint: (g) => { g.strokeStyle = 'rgba(40,30,30,0.9)'; g.lineCap = 'round'; for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.lineWidth = k % 3 ? 1.6 : 3; g.beginPath(); g.moveTo(860 + Math.cos(a) * 33, 520 + Math.sin(a) * 33); g.lineTo(860 + Math.cos(a) * 39, 520 + Math.sin(a) * 39); g.stroke(); } } }), 0, 0, 0, 1.3);
  H.clockM = addTo(deco, piece({ d: rrect(-2.4, -34, 4.8, 38, 2), stock: ST.black, res: 3, coreW: 0 }), 860, 520, 0, 1.8);
  addTo(deco, piece({ d: rrect(-3, -24, 6, 28, 2), stock: ST.black, res: 3, coreW: 0 }), 860, 520, 2.2, 1.7);
  addTo(deco, piece({ d: rect(560, 380, 200, 150), stock: ST.walnutL, res: 1.5 }), 0, 0, 0, 1);
  addTo(deco, piece({ d: rect(574, 394, 172, 122), stock: ST.sky, res: 1.5, paint: (g) => { g.fillStyle = 'rgb(110,150,90)'; g.beginPath(); g.moveTo(574, 470); g.quadraticCurveTo(640, 430, 746, 460); g.lineTo(746, 516); g.lineTo(574, 516); g.fill(); g.fillStyle = 'rgb(240,210,110)'; g.beginPath(); g.arc(700, 424, 14, 0, 7); g.fill(); } }), 0, 0, 0, 1.2);
  // wainscot
  addTo(cab, piece({ d: rect(-420, 1120, 1920, 520), stock: ST.walnut, res: 1, prot: 1.5 }), 0, 0, 0, 0);
  addTo(cab, piece({ d: rect(-420, 1104, 1920, 22), stock: ST.walnutL, res: 1 }), 0, 0, 0, 0.5);
  for (let x = -380; x < 1400; x += 200) addTo(cab, piece({ d: rect(x, 1160, 160, 380), stock: ST.walnutL, res: 1, prot: 1.5 }), 0, 0, 0, 0.8);
  addTo(cab, piece({ d: 'M -40 0 L 40 0 L 32 -80 L -32 -80 Z', stock: ST.terra, res: 2 }), 980, 1104, 0, 2);
  for (let k = 0; k < 7; k++) addTo(cab, piece({ d: `M 0 0 Q 16 -60 ${-20 + k * 7} -150 Q -14 -70 0 0 Z`, stock: k % 2 ? ST.green : ST.greenL, res: 2 }), 980 + (k - 3) * 6, 1030, (k - 3) * 0.22, 2.2 + k * 0.01);
  // the desk: puppets stand behind it; its front hides their legs; its top carries the money
  H.deskTop = addTo(M, piece({ d: rect(240, 1206, 660, 40), stock: ST.wood, res: 1.5, prot: 0, paint: (g) => { g.fillStyle = 'rgba(110,64,24,0.4)'; g.fillRect(240, 1236, 660, 10); } }), 0, 0, 0, 29);
  addTo(M, piece({ d: rect(256, 1240, 628, 400), stock: ST.walnut, res: 1, prot: 1.5, paint: (g) => { g.strokeStyle = 'rgba(40,20,10,0.4)'; g.lineWidth = 3; g.strokeRect(286, 1272, 260, 300); g.strokeRect(594, 1272, 260, 300); g.fillStyle = 'rgba(255,230,190,0.15)'; g.fillRect(256, 1240, 628, 4); } }), 0, 0, 0, 30);
  for (const x of [416, 724]) addTo(M, brad(6), x, 1300, 0, 30.5);
  // banker's lamp at the right end of the desk
  addTo(M, piece({ d: rect(-4, -110, 8, 110), stock: ST.mustard, res: 2 }), 850, 1210, 0, 28.2);
  addTo(M, piece({ d: 'M -40 0 L 40 0 L 30 -10 L -30 -10 Z', stock: ST.mustard, res: 2 }), 850, 1212, 0, 28.4);
  addTo(M, piece({ d: 'M -64 0 Q -60 -38 0 -40 Q 60 -38 64 0 Z', stock: ST.green, res: 2.5, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.25)'; g.beginPath(); g.ellipse(-26, -22, 8, 14, 0.9, 0, 7); g.fill(); } }), 850, 1100, 0, 28.6);
  H.lampGlow = addTo(M, piece({ d: ellipse(0, 0, 56, 7), fill: [255, 230, 170], res: 2, coreW: 0, shadow: false }), 850, 1101, 0, 28.7); H.lampGlow.material = glowMaterial(H.lampGlow.userData.tex);
  // three stacks
  H.stacks = [stackPiece(1), stackPiece(2), stackPiece(3)].map((m) => addTo(M, m, 0, 0, 0, 29.4));
  // the little pop-up bank on the desk
  H.bankF = flap(s, 'mid', 1214, 570);
  const bk = H.bankF.inner, BX = 570, BY = 1214;
  addTo(bk, piece({ d: rect(BX - 120, BY - 26, 240, 26), stock: ST.cream, res: 2 }), 0, 0, 0, 29.2);
  addTo(bk, piece({ d: rect(BX - 110, BY - 44, 220, 20), stock: ST.cream2, res: 2 }), 0, 0, 0, 29.1);
  addTo(bk, piece({ d: rect(BX - 100, BY - 170, 200, 128), stock: ST.cream2, res: 2, paint: (g) => { g.fillStyle = 'rgb(40,36,44)'; g.fillRect(BX - 26, BY - 120, 52, 76); } }), 0, 0, 0, 28.9);
  for (let k = 0; k < 4; k++) { const x = BX - 84 + k * 56 + (k > 1 ? 0 : 0); if (k === 1 || k === 2) { addTo(bk, piece({ d: rect(x - 9 + (k === 1 ? -20 : 20), BY - 170, 18, 126), stock: ST.white, res: 2, paint: (g) => { g.fillStyle = 'rgba(120,110,90,0.3)'; g.fillRect(x - 4 + (k === 1 ? -20 : 20), BY - 170, 2, 126); } }), 0, 0, 0, 29.0); } else addTo(bk, piece({ d: rect(x - 9, BY - 170, 18, 126), stock: ST.white, res: 2, paint: (g) => { g.fillStyle = 'rgba(120,110,90,0.3)'; g.fillRect(x - 4, BY - 170, 2, 126); } }), 0, 0, 0, 29.0); }
  addTo(bk, piece({ d: rect(BX - 112, BY - 192, 224, 24), stock: ST.cream, res: 2 }), 0, 0, 0, 29.05);
  addTo(bk, piece({ d: `M ${BX - 120} ${BY - 190} L ${BX + 120} ${BY - 190} L ${BX} ${BY - 252} Z`, stock: ST.cream, res: 2, paint: (g) => { g.fillStyle = 'rgba(150,130,100,0.5)'; g.beginPath(); g.moveTo(BX - 80, BY - 198); g.lineTo(BX + 80, BY - 198); g.lineTo(BX, BY - 238); g.fill(); } }), 0, 0, 0, 29.06);
  // the cards
  H.card1 = hang(M, makeCard(['Twelve thousand dollars'], { w: 600, h: 112, font: '900 50px "Playfair Display"', fill: 'rgb(36,62,44)', y0: 74 }), [[-260, 0], [260, 0]], 34);
  H.card2 = hang(M, makeCard(['four thousand each'], { w: 430, h: 96, font: '700 44px "Playfair Display"', y0: 64 }), [[-180, 0], [180, 0]], 34.5);
  H.card3 = hang(M, makeCard(['a four thousand dollar', 'bank loan'], { w: 470, h: 150, font: ['700 40px "Playfair Display"', '900 46px "Playfair Display"'], lh: 52, y0: 64 }), [[-200, 0], [200, 0]], 34.6);
  return s;
}

// ================================================================ the gas station in Burlington, Vermont
export function buildStation() {
  const s = makeSet('station'), H = s.h, R = rng(51);
  const back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner;
  addTo(back, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.skyDay, edge: 'none', coreW: 0, res: 0.8, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 200, 0, 1300); gr.addColorStop(0, 'rgba(70,110,180,0.3)'); gr.addColorStop(1, 'rgba(255,240,210,0.55)'); g.fillStyle = gr; g.fillRect(-420, -260, 1920, 2200); } }), 0, 0);
  for (const [x, y, sc] of [[140, 470, 0.9], [880, 380, 1.1]]) addTo(back, piece({ d: `M ${-90 * sc} 0 Q ${-96 * sc} ${-40 * sc} ${-50 * sc} ${-44 * sc} Q ${-30 * sc} ${-84 * sc} ${10 * sc} ${-70 * sc} Q ${40 * sc} ${-96 * sc} ${70 * sc} ${-56 * sc} Q ${104 * sc} ${-50 * sc} ${96 * sc} 0 Z`, stock: ST.white, edge: 'torn', res: 1.5 }), x, y, 0, 1);
  H.sun = hang(back, piece({ d: circle(0, 0, 64, 40), stock: ST.yellow, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,250,220,0.5)'; g.beginPath(); g.arc(-16, -16, 24, 0, 7); g.fill(); } }), [[0, -64]], 2, [220, 200, 150]);
  // snowy hills in three layers, each a flap that folds up from its foot
  const range = (k, d, st, snowD, z, py) => { const f = flap(s, 'deco', py); addTo(f.inner, piece({ d, stock: st, res: 1, edge: 'torn' }), 0, 0, 0, z); if (snowD) addTo(f.inner, piece({ d: snowD, stock: ST.snow, res: 1.2, edge: 'torn' }), 0, 0, 0, z + 0.2); return f; };
  H.hills = [
    range(0, 'M -420 1300 L -260 900 L -120 1040 L 60 780 L 220 980 L 380 860 L 560 1060 L 760 760 L 940 960 L 1080 840 L 1300 1080 L 1500 920 L 1500 1500 L -420 1500 Z', ST.mtn,
      'M -306 1014 L -260 900 L -214 954 L -240 948 L -262 980 L -284 964 Z M 14 846 L 60 780 L 120 860 L 92 850 L 70 878 L 44 858 Z M 330 902 L 380 860 L 436 922 L 404 914 L 380 940 L 356 920 Z M 702 842 L 760 760 L 826 840 L 790 832 L 766 866 L 740 846 Z M 1030 890 L 1080 840 L 1140 900 L 1110 894 L 1084 920 L 1060 902 Z', 0, 1500),
    range(1, 'M -420 1340 Q -200 1060 60 1140 Q 300 1220 520 1070 Q 760 940 1000 1100 Q 1200 1200 1500 1060 L 1500 1520 L -420 1520 Z', ST.mtnD,
      'M -40 1110 Q 60 1080 160 1130 Q 100 1124 60 1140 Q 20 1124 -40 1110 Z M 440 1100 Q 520 1062 600 1090 Q 560 1092 520 1110 Q 480 1096 440 1100 Z M 900 1050 Q 1000 1040 1080 1090 Q 1030 1084 990 1100 Q 950 1072 900 1050 Z', 1, 1520),
    range(2, 'M -420 1380 Q -100 1240 240 1300 Q 560 1350 840 1250 Q 1140 1160 1500 1290 L 1500 1540 L -420 1540 Z', ST.sageD, null, 2, 1540),
  ];
  H.pines = flap(s, 'deco', 1540);
  for (let k = 0; k < 14; k++) { const x = -200 + k * 110 + R() * 40, y = 1320 + R() * 70, sc = 0.6 + R() * 0.5; addTo(H.pines.inner, piece({ d: `M 0 0 L ${-40 * sc} 0 L ${-12 * sc} ${-60 * sc} L ${-30 * sc} ${-60 * sc} L 0 ${-170 * sc} L ${30 * sc} ${-60 * sc} L ${12 * sc} ${-60 * sc} L ${40 * sc} 0 Z`, stock: ST.pine, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(250,250,250,0.85)'; g.beginPath(); g.moveTo(0, -170 * sc); g.lineTo(-12 * sc, -130 * sc); g.lineTo(12 * sc, -130 * sc); g.fill(); } }), x, y, 0, 3 + k * 0.01); }
  H.castF = flap(s, 'mid', 1600);
  // the road on the boards
  addTo(M, piece({ d: rect(-420, 1500, 1920, 110), stock: ST.greyD, res: 1, paint: (g) => { g.fillStyle = 'rgba(240,220,120,0.85)'; for (let x = -400; x < 1500; x += 120) g.fillRect(x, 1560, 60, 7); } }), 0, 0, 0, -34);
  // ---- the station: building, canopy, pumps; each a flap on the floor line so the set unfolds like a pop-up book
  const PY = 1530;
  H.bld = flap(s, 'mid', PY);
  const b = H.bld.inner;
  addTo(b, piece({ d: rect(430, 940, 530, PY - 940), stock: ST.clap, res: 1.2, prot: 0 }), 0, 0, 0, -24);
  H.fascia = addTo(b, piece({ d: rect(414, 900, 562, 56), stock: ST.red, res: 1.5 }), 0, 0, 0, -23.6);
  addTo(b, piece({ d: rect(404, 888, 582, 16), stock: ST.cream, res: 1.5 }), 0, 0, 0, -23.5);
  addTo(b, piece({ d: rect(462, 1170, 250, PY - 1170), stock: ST.cream2, res: 1.5, paint: (g) => { g.strokeStyle = 'rgba(120,100,70,0.6)'; g.lineWidth = 3; for (let y = 1170; y < PY; y += 72) { g.beginPath(); g.moveTo(462, y); g.lineTo(712, y); g.stroke(); } g.fillStyle = 'rgba(60,90,120,0.75)'; for (let k = 0; k < 4; k++) g.fillRect(476 + k * 60, 1190, 46, 40); } }), 0, 0, 0, -23.4);
  addTo(b, piece({ d: rect(454, 1160, 266, 14), stock: ST.red, res: 1.5 }), 0, 0, 0, -23.3);
  addTo(b, piece({ d: rect(760, 1270, 110, PY - 1270), stock: ST.green, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(255,230,170,0.55)'; g.fillRect(774, 1286, 82, 90); g.strokeStyle = 'rgba(20,50,30,0.5)'; g.lineWidth = 3; g.strokeRect(774, 1396, 82, 110); g.fillStyle = 'rgb(220,180,80)'; g.beginPath(); g.arc(780, 1410, 6, 0, 7); g.fill(); } }), 0, 0, 0, -23.4);
  addTo(b, piece({ d: rect(750, 1258, 130, 14), stock: ST.cream, res: 1.5 }), 0, 0, 0, -23.3);
  addTo(b, piece({ d: rect(890, 1060, 52, 100), stock: ST.night, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(255,230,170,0.45)'; g.fillRect(890, 1060, 52, 100); } }), 0, 0, 0, -23.4);
  // canopy over the pumps
  H.can = flap(s, 'mid', PY);
  for (const x of [170, 390]) addTo(H.can.inner, piece({ d: rect(x - 8, 1040, 16, PY - 1040), stock: ST.cream, res: 1.5 }), 0, 0, 0, -22);
  addTo(H.can.inner, piece({ d: rect(120, 990, 330, 56), stock: ST.cream, res: 1.5, paint: (g) => { g.fillStyle = 'rgb(200,62,48)'; g.fillRect(120, 1024, 330, 14); } }), 0, 0, 0, -21.8);
  H.pumps = flap(s, 'mid', PY);
  for (const [x, col] of [[226, ST.red], [336, ST.red]]) {
    addTo(H.pumps.inner, piece({ d: rrect(x - 30, 1380, 60, PY - 1380, 6), stock: col, res: 2, paint: (g) => { g.fillStyle = 'rgb(240,232,210)'; g.fillRect(x - 20, 1400, 40, 30); g.fillStyle = 'rgba(40,30,30,0.7)'; for (let k = 0; k < 3; k++) g.fillRect(x - 14 + k * 10, 1408, 6, 14); } }), 0, 0, 0, -20);
    addTo(H.pumps.inner, piece({ d: circle(x, 1360, 26), stock: ST.cream, res: 2.5, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.4)'; g.beginPath(); g.arc(x - 8, 1352, 8, 0, 7); g.fill(); } }), 0, 0, 0, -19.8);
    addTo(H.pumps.inner, piece({ d: `M ${x + 30} 1440 Q ${x + 56} 1470 ${x + 40} 1520 L ${x + 34} 1518 Q ${x + 48} 1472 ${x + 26} 1448 Z`, stock: ST.black, res: 2 }), 0, 0, 0, -19.9);
  }
  // the road sign: Burlington, Vermont
  H.sign = flap(s, 'mid', 1590);
  for (const x of [190, 410]) addTo(H.sign.inner, piece({ d: rect(x - 6, 1240, 12, 350), stock: ST.grey, res: 1.5 }), 0, 0, 0, 32);
  addTo(H.sign.inner, piece({ d: rrect(140, 1150, 320, 120, 12), stock: ST.green, res: 3, prot: 0, paint: (g) => { g.strokeStyle = 'rgba(240,240,230,0.95)'; g.lineWidth = 4; g.strokeRect(150, 1160, 300, 100); text(g, 'Burlington,', 300, 1203, { font: '500 40px "Oswald"', fill: 'rgb(246,246,238)' }); text(g, 'Vermont', 300, 1248, { font: '500 40px "Oswald"', fill: 'rgb(246,246,238)' }); } }), 0, 0, 0, 32.4);
  // calendar page: May fifth, 1978
  H.cal1 = hang(M, piece({ d: rect(-150, 0, 300, 250), stock: ST.white, res: 3, prot: 0, paint: (g) => { g.fillStyle = 'rgb(200,62,48)'; g.fillRect(-150, 0, 300, 48); for (const x of [-100, -40, 40, 100]) { g.fillStyle = 'rgb(60,40,40)'; g.beginPath(); g.arc(x, 14, 6, 0, 7); g.fill(); } text(g, 'May fifth,', 0, 130, { font: '900 54px "Playfair Display"', fill: 'rgb(40,30,30)' }); text(g, '1978', 0, 218, { font: '400 92px "Bebas Neue"', fill: 'rgb(200,62,48)', ls: 3 }); } }), [[-100, 0], [100, 0]], 36);
  // a rain cloud on strings (doubt)
  const cl = piece({ d: 'M -150 0 Q -170 -60 -100 -70 Q -80 -130 -10 -110 Q 40 -160 100 -110 Q 170 -110 160 -40 Q 190 0 140 20 L -130 20 Q -180 20 -150 0 Z', stock: ST.greyD, res: 1.5, edge: 'torn' });
  H.cloud = hang(M, cl, [[-80, -90], [80, -100]], 37); put(cl, 0, 140, 0, 37);
  H.drops = []; for (let k = 0; k < 5; k++) { const dr = piece({ d: 'M 0 -14 Q 9 2 0 8 Q -9 2 0 -14 Z', fill: [120, 160, 220], res: 3 }); put(dr, -100 + k * 50, 190 + (k % 2) * 30, 0, 36.8); H.cloud.add(dr); H.drops.push(dr); }
  // banner: Free ice cream (unrolls across the fascia)
  H.banner = addTo(M, piece({ d: 'M 0 0 L 480 0 L 460 40 L 480 80 L 0 80 L 20 40 Z', stock: ST.cream2, res: 3, prot: 0, pivot: [0, 40], paint: (g) => { g.strokeStyle = 'rgba(200,62,48,0.8)'; g.lineWidth = 3; g.strokeRect(28, 8, 424, 64); text(g, 'Free ice cream', 238, 58, { font: '400 44px "Permanent Marker"', fill: 'rgb(200,62,48)' }); } }), 0, 0, 0, 33);
  H.roll = addTo(M, piece({ d: rrect(-12, -46, 24, 92, 10), stock: ST.cream2, res: 2.5, paint: (g) => { g.fillStyle = 'rgba(120,90,60,0.3)'; g.fillRect(-12, -46, 6, 92); } }), 0, 0, 0, 33.2);
  // calendar page with a cone and a candle: first anniversary
  H.cal2 = hang(M, piece({ d: rect(-140, 0, 280, 260), stock: ST.white, res: 3, prot: 0, paint: (g) => { g.fillStyle = 'rgb(44,84,160)'; g.fillRect(-140, 0, 280, 44); for (const x of [-90, -30, 30, 90]) { g.fillStyle = 'rgb(40,40,60)'; g.beginPath(); g.arc(x, 13, 6, 0, 7); g.fill(); } text(g, 'first', 0, 96, { font: '700 40px "Playfair Display"', fill: 'rgb(40,30,30)' }); text(g, 'anniversary', 0, 140, { font: '700 40px "Playfair Display"', fill: 'rgb(40,30,30)' });
    g.save(); g.translate(0, 168); g.fillStyle = 'rgb(226,176,92)'; g.beginPath(); g.moveTo(-20, 30); g.lineTo(0, 86); g.lineTo(20, 30); g.fill(); g.fillStyle = 'rgb(240,170,176)'; g.beginPath(); g.arc(0, 26, 24, Math.PI, 0); g.fill(); g.fillStyle = 'rgb(250,240,220)'; g.fillRect(-3, -14, 6, 20); g.fillStyle = 'rgb(250,190,60)'; g.beginPath(); g.ellipse(0, -20, 5, 8, 0, 0, 7); g.fill(); g.restore(); } }), [[-90, 0], [90, 0]], 36.5);
  return s;
}
