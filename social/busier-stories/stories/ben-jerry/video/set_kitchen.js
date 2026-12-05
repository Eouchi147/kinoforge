// set_kitchen.js: set 1 (the hook: a 1970s kitchen table at night) and set 2 (a porch and a mailbox, morning).
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, rng, rgb, mixc, circle, ellipse, poly, rect, rrect } from './paper.js';
import { FLOOR, ST, makeSet, A, addTo, flap, hang, text, makeCone, makeBooklet, makeEnvelope, makeBillHalves, makeCard } from './sets.js';

export function buildKitchen() {
  const s = makeSet('kitchen'), H = s.h, R = rng(4242);
  const back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner;
  addTo(back, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.wallpaper, edge: 'none', coreW: 0, res: 1, prot: 0, shadow: false }), 0, 0);
  addTo(back, piece({ d: rect(-420, -260, 1920, 500), stock: ST.dark, res: 1, cutOpts: { amp: 1.4 } }), 0, 0, 0, 0.5);
  addTo(back, piece({ d: rect(-420, 240, 1920, 26), stock: ST.cream, res: 1, cutOpts: { amp: 1.2 } }), 0, 0, 0.004, 1);
  addTo(deco, piece({ d: rect(-400, 940, 1900, 170), stock: ST.avocado, res: 1.5, cutOpts: { amp: 1.0 }, paint: (g) => {
    const r = rng(77); for (let y = 944; y < 1110; y += 41) for (let x = -400 + ((y / 41 | 0) % 2) * 20; x < 1500; x += 41) {
      const k = r(); const col = k < 0.1 ? [212, 102, 44] : k < 0.2 ? [236, 222, 180] : mixc([120, 130, 56], [150, 156, 76], r());
      g.fillStyle = rgb(col, k < 0.2 ? 0.85 : 0.6); g.save(); g.translate(x + 19, y + 19); g.rotate((r() - 0.5) * 0.05); g.fillRect(-18, -18, 36.5, 36.5); g.restore(); }
  } }), 0, 0, 0, 0);
  // window: a night sky over small-town roofs
  const wx = 40, wy = 600, ww = 250, wh = 330;
  addTo(deco, piece({ d: rect(wx, wy, ww, wh), stock: ST.night, res: 1.5, coreW: 0, prot: 0.2 }), 0, 0, 0, 0.2);
  addTo(deco, piece({ d: circle(wx + 176, wy + 74, 30), fill: [246, 238, 208], res: 2, paint: (g) => { g.fillStyle = 'rgba(214,200,160,0.5)'; g.beginPath(); g.arc(wx + 168, wy + 66, 7, 0, 7); g.arc(wx + 186, wy + 84, 5, 0, 7); g.fill(); } }), 0, 0, 0, 0.5);
  H.stars = []; for (let k = 0; k < 9; k++) { const sx = wx + 20 + R() * 210, sy = wy + 18 + R() * 120; if (Math.hypot(sx - wx - 176, sy - wy - 74) < 44) continue; H.stars.push(addTo(deco, piece({ d: circle(sx, sy, 2.2 + R() * 1.6, 8), fill: [250, 240, 200], res: 3, coreW: 0, shadow: false }), 0, 0, 0, 0.45)); }
  const roofs = (pts, st, dz) => addTo(deco, piece({ d: poly(pts), stock: st, res: 1.5, coreW: 0.7, core: [120, 130, 180] }), 0, 0, 0, dz);
  roofs([[wx, wy + wh], [wx, wy + 220], [wx + 40, wy + 180], [wx + 80, wy + 220], [wx + 80, wy + 200], [wx + 130, wy + 160], [wx + 180, wy + 200], [wx + 180, wy + 190], [wx + 215, wy + 160], [wx + 250, wy + 190], [wx + 250, wy + wh]], ST.sky2, 0.8);
  roofs([[wx, wy + wh], [wx, wy + 262], [wx + 60, wy + 240], [wx + 120, wy + 262], [wx + 170, wy + 236], [wx + 250, wy + 258], [wx + 250, wy + wh]], ST.dark, 1.2);
  H.lights = [];
  for (const [lx, ly] of [[wx + 44, wy + 214], [wx + 120, wy + 196], [wx + 150, wy + 210], [wx + 208, wy + 200], [wx + 70, wy + 274], [wx + 190, wy + 270]]) H.lights.push(addTo(deco, piece({ d: rect(lx, ly, 8, 10), fill: [248, 204, 104], res: 3, coreW: 0, shadow: false, cutOpts: { amp: 0.2 } }), 0, 0, 0, 1.4));
  const fr = (x, y, w, h, dz = 2) => addTo(deco, piece({ d: rect(x, y, w, h), stock: ST.cream, res: 1.5, cutOpts: { amp: 0.8 } }), 0, 0, 0, dz);
  fr(wx - 16, wy - 16, ww + 32, 20); fr(wx - 16, wy + wh - 4, ww + 32, 20); fr(wx - 16, wy - 16, 20, wh + 32, 2.2); fr(wx + ww - 4, wy - 16, 20, wh + 32, 2.2);
  fr(wx + ww / 2 - 5, wy, 10, wh, 1.8); fr(wx, wy + 150, ww, 10, 1.9);
  // orange curtains, tied back
  for (const [x0, sgn] of [[wx - 40, 1], [wx + ww + 40, -1]]) addTo(deco, piece({ d: `M ${x0} ${wy - 40} L ${x0 + sgn * 70} ${wy - 40} Q ${x0 + sgn * 40} ${wy + 180} ${x0 + sgn * 10} ${wy + 230} Q ${x0 + sgn * 40} ${wy + 300} ${x0 + sgn * 34} ${wy + wh + 30} L ${x0} ${wy + wh + 30} Z`, stock: ST.orange, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(120,40,10,0.25)'; for (let k = 0; k < 3; k++) g.fillRect(x0 + sgn * (12 + k * 18), wy - 40, 5, 400); } }), 0, 0, 0, 2.8);
  addTo(deco, piece({ d: rect(wx - 34, wy + wh + 14, ww + 68, 18), stock: ST.wood, res: 1.5 }), 0, 0, 0, 2.6);
  addTo(deco, piece({ d: 'M -15 0 L -20 -34 L 20 -34 L 15 0 Z', stock: ST.terra, res: 2.5 }), wx + 44, wy + wh + 14, 0, 3.2);
  addTo(deco, piece({ d: 'M -11 0 Q -15 -62 0 -66 Q 15 -62 11 0 Z M 10 -30 Q 26 -30 25 -52 Q 18 -56 16 -44 L 10 -40 Z', stock: ST.green, res: 2.5 }), wx + 44, wy + wh - 38, 0, 3.0);
  // shelf with jars, a trailing plant, a clock
  const shx = 650, shy = 770;
  addTo(deco, piece({ d: rect(shx, shy, 300, 15), stock: ST.wood, res: 1.5 }), 0, 0, 0, 3);
  for (const bx of [shx + 34, shx + 250]) addTo(deco, piece({ d: poly([[bx, shy + 15], [bx + 14, shy + 15], [bx + 14, shy + 26], [bx + 4, shy + 52], [bx, shy + 52]]), stock: ST.woodDk, res: 2 }), 0, 0, 0, 2.6);
  const jar = (x, w, h, st, lid, dz, fillc) => { addTo(deco, piece({ d: rrect(x, shy - h, w, h, 9), stock: st, res: 2, paint: (g) => { g.fillStyle = rgb(fillc, 0.9); g.fillRect(x, shy - h * 0.62, w, h); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x + 6, shy - h + 6, 5, h - 16); } }), 0, 0, 0, dz); addTo(deco, piece({ d: rrect(x - 3, shy - h - 11, w + 6, 14, 4), stock: lid, res: 2 }), 0, 0, 0, dz + 0.4); };
  jar(shx + 22, 46, 70, ST.glass, ST.orange, 3.6, [236, 214, 170]); jar(shx + 78, 40, 52, ST.glass, ST.avocado, 3.5, [120, 76, 50]); jar(shx + 128, 36, 60, ST.glass, ST.mustard, 3.5, [210, 150, 80]);
  addTo(deco, piece({ d: 'M -22 0 L -27 -40 L 27 -40 L 22 0 Z', stock: ST.terra, res: 2 }), shx + 240, shy, 0, 3.5);
  H.vines = [];
  const leaf = (st, sc = 1) => piece({ d: `M 0 0 Q ${14 * sc} ${-12 * sc} ${10 * sc} ${-34 * sc} Q ${-12 * sc} ${-22 * sc} 0 0 Z`, stock: st, res: 3, cutOpts: { step: 2 } });
  for (const [vx, len, ph, st] of [[shx + 262, 5, 0, ST.green], [shx + 250, 3, 1.3, ST.greenL], [shx + 228, 4, 2.4, ST.green], [shx + 216, 2, 0.7, ST.greenL]]) { const v = []; for (let k = 0; k < len; k++) v.push(addTo(deco, leaf(st, 0.9 + 0.3 * R()), 0, 0, 0, 4 + k * 0.1)); H.vines.push({ x: vx, y: shy - 36, leaves: v, ph }); }
  for (let k = 0; k < 5; k++) addTo(deco, leaf(k % 2 ? ST.greenL : ST.green, 1.2), shx + 222 + k * 9, shy - 38, -0.9 + k * 0.45, 3.9 + k * 0.05);
  const ckx = 880, cky = 610;
  addTo(deco, piece({ d: circle(ckx, cky, 50), stock: ST.orange, res: 2 }), 0, 0, 0, 3);
  addTo(deco, piece({ d: circle(ckx, cky, 41), stock: ST.cream, res: 2.5, paint: (g) => { g.strokeStyle = 'rgba(50,40,36,0.9)'; g.lineCap = 'round'; for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.lineWidth = k % 3 ? 1.6 : 3.2; g.beginPath(); g.moveTo(ckx + Math.cos(a) * 30, cky + Math.sin(a) * 30); g.lineTo(ckx + Math.cos(a) * 36, cky + Math.sin(a) * 36); g.stroke(); } } }), 0, 0, 0, 3.4);
  addTo(deco, piece({ d: rrect(-3, -22, 6, 26, 2), stock: ST.black, res: 3, coreW: 0 }), ckx, cky, 0.6, 3.8);
  addTo(deco, piece({ d: rrect(-2.2, -33, 4.4, 38, 2), stock: ST.black, res: 3, coreW: 0 }), ckx, cky, 3.4, 3.9);
  H.clockS = addTo(deco, piece({ d: rrect(-1, -35, 2, 44, 1), stock: ST.red, res: 3, coreW: 0 }), ckx, cky, 0, 4.0); H.clock = [ckx, cky];
  addTo(deco, brad(3.4), ckx, cky, 0, 4.2);
  // counter: walnut doors, orange worktop, an avocado kettle, a radio, a fruit bowl, a harvest gold fridge
  addTo(cab, piece({ d: rect(-420, 1100, 1920, 620), stock: ST.walnut, res: 1, prot: 1.5, cutOpts: { amp: 1 } }), 0, 0, 0, 0);
  [-150, 30, 210, 390, 570, 750].forEach((dx, k) => {
    addTo(cab, piece({ d: rrect(dx + 8, 1132, 164, 440, 5), stock: k % 2 ? ST.walnutL : ST.walnut, res: 1.25, core: [190, 150, 110], prot: 1.5 + k * 0.02, paint: (g) => { g.strokeStyle = 'rgba(40,20,10,0.35)'; g.lineWidth = 3; g.strokeRect(dx + 26, 1150, 128, 404); } }), 0, 0, (R() - 0.5) * 0.006, 1);
    addTo(cab, brad(5), dx + (k % 2 ? 26 : 154), 1180, 0.5, 1.6);
  });
  addTo(cab, piece({ d: rect(-420, 1078, 1920, 26), stock: ST.orange, res: 1.25, prot: 0, cutOpts: { amp: 0.9 } }), 0, 0, 0, 2);
  addTo(cab, piece({ d: 'M -36 0 L -30 -58 Q 0 -74 30 -58 L 36 0 Z M 30 -50 Q 58 -52 60 -34 L 52 -32 Q 50 -42 32 -40 Z M -30 -52 Q -52 -64 -58 -50 L -34 -40 Z', stock: ST.avocado, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,240,210,0.3)'; g.fillRect(-22, -56, 6, 46); } }), 150, 1078, 0, 3);
  addTo(cab, piece({ d: rrect(-10, -80, 20, 12, 4), stock: ST.black, res: 2 }), 150, 1078, 0, 3.3);
  // the radio (where the sample kitchen had a TV): walnut box, speaker cloth, a dial
  addTo(cab, piece({ d: rrect(-80, -96, 160, 96, 12), stock: ST.walnutL, res: 2.5, paint: (g) => { g.fillStyle = 'rgb(226,206,160)'; g.fillRect(-66, -82, 76, 68); g.fillStyle = 'rgba(120,90,50,0.6)'; for (let y = -78; y < -16; y += 6) for (let x = -62; x < 8; x += 6) { g.beginPath(); g.arc(x, y, 1.6, 0, 7); g.fill(); } g.fillStyle = 'rgb(240,228,190)'; g.fillRect(20, -80, 46, 26); g.fillStyle = 'rgba(60,40,30,0.8)'; for (let k = 0; k < 9; k++) g.fillRect(24 + k * 5, -70, 1.4, k % 2 ? 6 : 10); g.fillStyle = 'rgb(200,60,40)'; g.fillRect(44, -78, 2, 22); } }), 520, 1078, 0, 3);
  for (const kx of [-24, 18]) addTo(cab, piece({ d: circle(0, 0, 10), stock: ST.cream, res: 3 }), 520 + 42 + kx * 0.5, 1078 - 30, 0, 3.5);
  addTo(cab, piece({ d: 'M -3 0 L 3 0 L -30 -80 L -34 -78 Z', stock: ST.grey, res: 2, coreW: 0.5 }), 580, 1078 - 96, 0, 2.6);
  addTo(cab, piece({ d: 'M -52 0 Q -56 -38 0 -40 Q 56 -38 52 0 Z', stock: ST.orange, res: 2 }), 790, 1078, 0, 3);
  for (const [fx, fy, st] of [[774, 1038, ST.mustard], [802, 1034, ST.red], [816, 1046, ST.greenL]]) addTo(cab, piece({ d: circle(0, 0, 17), stock: st, res: 2 }), fx, fy, 0, 2.8 - (fx - 770) * 0.002);
  addTo(cab, piece({ d: rrect(905, 700, 330, 900, 16), stock: ST.mustard, res: 1.25, prot: 1.5 }), 0, 0, 0, 2.5);
  addTo(cab, piece({ d: rect(905, 978, 330, 5), fill: [150, 100, 40], res: 1.5, coreW: 0, shadow: false }), 0, 0, 0, 2.7);
  addTo(cab, piece({ d: rrect(922, 880, 13, 74, 6) + rrect(922, 1006, 13, 110, 6), stock: ST.cream, res: 2 }), 0, 0, 0, 3.2);
  for (const [mx, my, st, rr] of [[990, 780, ST.red, 9], [1030, 824, ST.avocado, 8], [972, 852, ST.blue, 7]]) addTo(cab, piece({ d: circle(0, 0, rr), stock: st, res: 3 }), mx, my, 0, 3.4);
  addTo(cab, piece({ d: rect(-26, -4, 52, 62), stock: ST.news, res: 2, edge: 'torn' }), 1016, 790, 0.06, 3.0);
  // ---- middle: kitchen floor, rug, hanging lamp, table, seats
  addTo(M, piece({ d: rect(-420, FLOOR - 60, 1920, 330), stock: ST.cream2, res: 1, coreW: 0, prot: 0.7, cutOpts: { amp: 1.2 }, paint: (g) => {
    const r = rng(5), vx = 505, vy = FLOOR - 520, y0 = FLOOR - 60; let y = y0, row = 0, h = 34;
    while (y < FLOOR + 270) { const xa = (k, yy) => vx + k * 92 * (yy - vy) / (y0 - vy);
      for (let k = -14; k < 14; k++) if ((k + row) & 1) { g.fillStyle = rgb(mixc([150, 120, 70], [126, 100, 60], r()), 0.85); const e = 1.2; g.beginPath(); g.moveTo(xa(k, y) + e, y + e); g.lineTo(xa(k + 1, y) - e, y + e); g.lineTo(xa(k + 1, y + h) - e, y + h - e); g.lineTo(xa(k, y + h) + e, y + h - e); g.closePath(); g.fill(); }
      y += h; h *= 1.24; row++; }
  } }), 0, 0, 0, -30);
  addTo(M, piece({ d: rect(-420, FLOOR - 84, 1920, 30), stock: ST.walnutL, res: 1, cutOpts: { amp: 1 } }), 0, 0, 0, -29.5);
  addTo(M, piece({ d: ellipse(512, FLOOR + 62, 400, 74), stock: ST.rugStripe, edge: 'torn', res: 1.5, prot: 0.03, core: [236, 224, 196] }), 0, 0, 0, -28.6);
  H.lamp = { x: 512, y: 300, len: 388, parts: [] };
  const lampPart = (m, ox, oy, dz) => { M.add(m); m.userData.off = [ox, oy]; m.position.z = dz; m.renderOrder = dz; H.lamp.parts.push(m); return m; };
  lampPart(piece({ d: rect(-2.2, -460, 4.4, 790), stock: ST.black, res: 2, coreW: 0 }), 0, 0, -25);
  lampPart(piece({ d: circle(0, 0, 22), fill: [255, 244, 200], res: 2, coreW: 0, shadow: false }), 0, 384, -25.2);
  lampPart(piece({ d: 'M -20 -52 L 20 -52 L 30 -34 Q 78 -22 96 26 L -96 26 Q -78 -22 -30 -34 Z', stock: ST.orange, res: 2.5, paint: (g) => { const gr = g.createLinearGradient(0, -52, 0, 26); gr.addColorStop(0, 'rgba(90,40,10,0.38)'); gr.addColorStop(0.55, 'rgba(120,60,10,0.12)'); gr.addColorStop(1, 'rgba(255,226,170,0.3)'); g.fillStyle = gr; g.fillRect(-100, -56, 200, 84); g.fillStyle = 'rgba(120,50,10,0.3)'; g.fillRect(-100, 17, 200, 11); g.fillStyle = 'rgba(255,234,200,0.34)'; g.beginPath(); g.ellipse(-40, -6, 9, 24, 0.95, 0, 7); g.fill(); } }), 0, 388 - 26, -24);
  lampPart(piece({ d: rrect(-12, -66, 24, 18, 4), stock: ST.black, res: 2.5 }), 0, 388 - 26, -23.6);
  H.lamp.bulb = H.lamp.parts[1]; H.lamp.bulb.material = glowMaterial(H.lamp.bulb.userData.tex);
  const T = H.table = { x0: 352, x1: 672, yb: 1218, yf: 1302, cx: 512 };
  for (const lx of [T.x0 + 26, T.x1 - 26]) addTo(M, piece({ d: poly([[-12, 0], [12, 0], [9, 270], [-9, 270]]), stock: ST.woodDk, res: 1.5, prot: 0 }), lx, 1318, 0, -20);
  for (const lx of [T.x0 + 2, T.x1 - 2]) addTo(M, piece({ d: poly([[-15, 0], [15, 0], [11, 286], [-11, 286]]), stock: ST.woodD, res: 1.5, prot: 0 }), lx, 1318, 0, -8.6);
  addTo(M, piece({ d: poly([[T.x0 - 8, T.yf - 4], [T.x1 + 8, T.yf - 4], [T.x1 + 4, T.yf + 36], [T.x0 - 4, T.yf + 36]]), stock: ST.woodD, res: 1.5, prot: 1.57 }), 0, 0, 0, -8.2);
  addTo(M, piece({ d: poly([[T.x0 + 14, T.yb], [T.x1 - 14, T.yb], [T.x1 + 20, T.yf], [T.x1 + 18, T.yf + 12], [T.x0 - 18, T.yf + 12], [T.x0 - 20, T.yf]]), stock: ST.wood, res: 2, prot: 0, paint: (g) => { g.fillStyle = 'rgba(110,64,24,0.45)'; g.fillRect(T.x0 - 30, T.yf - 1, 400, 16); g.fillStyle = 'rgba(255,236,190,0.25)'; g.fillRect(T.x0 - 30, T.yf - 3, 400, 2.4); } }), 0, 0, 0, -7);
  const stool = (x, y, st, back) => {
    addTo(M, piece({ d: poly([[-9, 0], [9, 0], [14, FLOOR - y - 4], [0, FLOOR - y - 4]]), stock: st, res: 1.5, prot: 0 }), x + 30, y + 8, 0, -22.4);
    addTo(M, piece({ d: poly([[-9, 0], [9, 0], [0, FLOOR - y - 4], [-14, FLOOR - y - 4]]), stock: st, res: 1.5, prot: 0 }), x - 34, y + 8, 0, -22.4);
    addTo(M, piece({ d: rect(-36, 0, 68, 9), stock: st, res: 1.5 }), x, y + 96, 0, -22.6);
    if (back) addTo(M, piece({ d: 'M -8 0 L 8 0 L 5 -230 Q 0 -242 -12 -234 Z', stock: st, res: 1.5 }), x + back * 46, y + 14, back * 0.05, -22.5);
    if (back) addTo(M, piece({ d: rrect(-12, -220, 22, 80, 8), stock: ST.orange, res: 1.5 }), x + back * 48, y + 14, back * 0.05, -22.2);
    addTo(M, piece({ d: rrect(-56, 0, 112, 18, 8), stock: back ? ST.orange : ST.avocado, res: 2 }), x, y, 0, -22);
  };
  H.seatB = [276, 1452]; H.seatA = [762, 1436];
  stool(H.seatB[0] - 6, H.seatB[1], ST.woodDk, 0); stool(H.seatA[0] + 8, H.seatA[1], ST.woodDk, 1);
  // ---- table props: the course booklet open on a little stand, a cone in a glass, two mugs, the envelope
  const bk = makeBooklet(); H.book = bk;
  const BX = 512, BY = 1196; H.bookAt = [BX, BY];
  addTo(M, piece({ d: 'M -70 0 L 70 0 L 60 12 L -60 12 Z', stock: ST.woodDk, res: 2 }), BX, BY + 46, 0, -6.4); // stand ledge
  addTo(M, piece({ d: 'M -3 0 L 3 0 L 26 104 L 20 104 Z', stock: ST.woodDk, res: 2 }), BX, BY - 50, 0, -6.6);
  H.bookR = addTo(M, bk.right, BX + 2, BY - 2, 0, -6.0, 0.86, 0.86);
  H.bookIn = addTo(M, bk.inside, BX - 2, BY - 2, 0, -5.9, -0.86, 0.86);
  H.bookCover = addTo(M, bk.cover, BX - 2, BY - 2, 0, -5.8, -0.86, 0.86); H.bookCover.visible = false;
  H.pageFlip = addTo(M, makeBooklet().right, BX + 2, BY - 2, 0, -5.7, 0.86, 0.86); // a loose page that turns
  // the cone in a short glass
  const cn = makeCone(); H.cone = cn;
  H.coneAt = [592, 1210];
  H.glass = addTo(M, piece({ d: 'M -22 -40 L 22 -40 L 18 0 L -18 0 Z', stock: ST.glass, res: 3, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.4)'; g.fillRect(-14, -36, 5, 32); } }), H.coneAt[0], H.coneAt[1] + 40, 0, -4.5);
  H.coneM = addTo(M, cn.cone, H.coneAt[0], H.coneAt[1] + 18, 0, -4.8, 1.1, 1.1);
  H.scoopM = addTo(M, cn.scoop, H.coneAt[0], H.coneAt[1] - 52, 0, -4.7, 0.9, 0.9);
  H.mugs = [addTo(M, piece({ d: 'M -18 -42 L 18 -42 L 15 0 L -15 0 Z M 16 -34 Q 34 -34 32 -20 Q 30 -8 15 -10 L 15 -15 Q 25 -14 26 -22 Q 26 -29 16 -28 Z', stock: ST.avocado, res: 3, paint: (g) => { g.fillStyle = 'rgba(240,236,220,0.9)'; g.fillRect(-20, -30, 40, 5); } }), 400, 1262, 0, -5.2)];
  H.env = addTo(M, makeEnvelope(), 436, 1272, 0.12, -4.2, 0.62, 0.42);
  H.steam = []; for (let k = 0; k < 3; k++) { const m = addTo(M, piece({ d: 'M -3 0 Q -12 -12 -2 -22 Q 8 -32 -1 -44 Q 2 -46 4 -44 Q 14 -32 4 -22 Q -6 -12 3 0 Z', fill: [240, 240, 236], res: 3, coreW: 0, shadow: false, seed: 800 + k }), 0, 0, 0, -5.25 + k * 0.01); m.material.opacity = 0.4; H.steam.push(m); }
  return s;
}

export function buildPorch() {
  const s = makeSet('porch'), H = s.h, R = rng(77);
  const back = s.w.back.inner, deco = s.w.deco.inner, cab = s.w.cab.inner, M = s.w.mid.inner;
  addTo(back, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.sky, edge: 'none', coreW: 0, res: 0.8, prot: 0, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 300, 0, 1300); gr.addColorStop(0, 'rgba(80,120,190,0.25)'); gr.addColorStop(1, 'rgba(255,230,190,0.5)'); g.fillStyle = gr; g.fillRect(-420, -260, 1920, 2200); } }), 0, 0);
  for (const [x, y, sc] of [[150, 520, 1], [760, 430, 1.2], [1000, 650, 0.8], [420, 700, 0.7]]) addTo(back, piece({ d: `M ${-90 * sc} 0 Q ${-96 * sc} ${-40 * sc} ${-50 * sc} ${-44 * sc} Q ${-30 * sc} ${-84 * sc} ${10 * sc} ${-70 * sc} Q ${40 * sc} ${-96 * sc} ${70 * sc} ${-56 * sc} Q ${104 * sc} ${-50 * sc} ${96 * sc} 0 Z`, stock: ST.white, edge: 'torn', res: 1.5 }), x, y, 0, 1);
  // the sun, on a string (it rises at the top of the beat)
  H.sun = hang(deco, piece({ d: circle(0, 0, 70, 40), stock: ST.yellow, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,250,220,0.5)'; g.beginPath(); g.arc(-18, -18, 26, 0, 7); g.fill(); } }), [[0, -70]], -1, [220, 200, 150]);
  // hills and trees in layers
  addTo(deco, piece({ d: 'M -420 1200 Q -100 960 240 1060 Q 520 1140 760 990 Q 1000 880 1500 1060 L 1500 1700 L -420 1700 Z', stock: ST.sage, res: 1, edge: 'torn' }), 0, 0, 0, 2);
  addTo(deco, piece({ d: 'M -420 1300 Q 0 1120 380 1220 Q 700 1300 1000 1160 Q 1240 1080 1500 1180 L 1500 1700 L -420 1700 Z', stock: ST.greenL, res: 1, edge: 'torn' }), 0, 0, 0, 3);
  for (let k = 0; k < 9; k++) { const x = -60 + k * 150 + R() * 40, y = 1180 + R() * 60, sc = 0.7 + R() * 0.5; addTo(deco, piece({ d: `M 0 0 L ${-34 * sc} 0 L 0 ${-150 * sc} L ${34 * sc} 0 Z`, stock: ST.pine, res: 1.5 }), x, y, 0, 2.5 + k * 0.01); }
  // house at the left: clapboard, a window, the door, porch roof, steps
  addTo(cab, piece({ d: rect(-300, 640, 560, 980), stock: ST.clapY, res: 1, prot: 0 }), 0, 0, 0, 0);
  addTo(cab, piece({ d: 'M -340 640 L 300 640 L 260 560 L -300 560 Z', stock: ST.redD, res: 1.2 }), 0, 0, 0, 1);
  addTo(cab, piece({ d: rect(40, 760, 150, 180), stock: ST.night, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(255,220,150,0.45)'; g.fillRect(40, 760, 150, 180); } }), 0, 0, 0, 0.5);
  for (const [x, y, w, h] of [[32, 752, 166, 14], [32, 934, 166, 16], [32, 752, 14, 196], [184, 752, 14, 196], [110, 760, 8, 180]]) addTo(cab, piece({ d: rect(x, y, w, h), stock: ST.white, res: 1.5 }), 0, 0, 0, 1.2);
  addTo(cab, piece({ d: `M 34 760 L 90 760 Q 70 860 44 940 L 34 940 Z M 196 760 L 140 760 Q 160 860 186 940 L 196 940 Z`, stock: ST.orange, res: 1.5 }), 0, 0, 0, 1.4);
  addTo(cab, piece({ d: rect(-200, 1080, 150, 440), stock: ST.green, res: 1.5, paint: (g) => { g.strokeStyle = 'rgba(20,50,30,0.5)'; g.lineWidth = 3; g.strokeRect(-182, 1100, 114, 160); g.strokeRect(-182, 1290, 114, 210); } }), 0, 0, 0, 1);
  addTo(cab, piece({ d: rect(-420, 1010, 720, 40), stock: ST.cream, res: 1.2 }), 0, 0, 0, 2);
  for (const x of [-110, 240]) addTo(cab, piece({ d: rect(x, 1048, 22, 520), stock: ST.cream, res: 1.2 }), 0, 0, 0, 2.2);
  // ---- middle: grass on the boards, a fence, the mailbox on its post
  addTo(M, piece({ d: 'M -420 1500 Q 200 1470 600 1490 Q 1000 1506 1500 1480 L 1500 1700 L -420 1700 Z', stock: ST.grass, res: 1, edge: 'torn' }), 0, 0, 0, -32);
  addTo(M, piece({ d: rect(-420, 1546, 1920, 60), stock: ST.kraft, res: 1, edge: 'torn' }), 0, 0, 0, -31.5);
  for (let k = 0; k < 13; k++) { const x = 300 + k * 64; addTo(M, piece({ d: 'M -18 0 L 18 0 L 18 -150 L 0 -172 L -18 -150 Z', stock: ST.white, res: 1.5 }), x, 1510, (R() - 0.5) * 0.03, -28 + k * 0.01); }
  for (const y of [1390, 1460]) addTo(M, piece({ d: rect(270, y, 900, 16), stock: ST.cream, res: 1.2 }), 0, 0, 0, -27);
  for (let k = 0; k < 5; k++) addTo(M, piece({ d: ellipse(0, 0, 60 + R() * 30, 40 + R() * 16), stock: k % 2 ? ST.green : ST.greenD, res: 1.5, edge: 'torn' }), 880 + k * 70, 1470 - R() * 40, 0, -26 + k * 0.05);
  const MX = 540, MY = 1120; H.mail = [MX, MY];
  addTo(M, piece({ d: rect(-12, 0, 24, FLOOR - MY - 10), stock: ST.woodDk, res: 1.5 }), MX, MY + 40, 0, -6);
  addTo(M, piece({ d: rrect(-90, -60, 180, 120, 12), stock: ST.greyD, res: 2 }), MX, MY - 6, 0, -5.4); // the box behind its face (the opening)
  // the face of the mailbox: an arch with a door that folds down toward us
  H.mailDoorF = flap(s, 'mid', MY + 56, MX);
  H.mailDoor = addTo(H.mailDoorF.inner, piece({ d: `M ${MX - 80} ${MY + 56} L ${MX - 80} ${MY - 30} Q ${MX - 80} ${MY - 86} ${MX} ${MY - 88} Q ${MX + 80} ${MY - 86} ${MX + 80} ${MY - 30} L ${MX + 80} ${MY + 56} Z`, stock: ST.blue, res: 2, paint: (g) => { g.strokeStyle = 'rgba(20,30,60,0.5)'; g.lineWidth = 3; g.beginPath(); g.moveTo(MX - 70, MY + 40); g.lineTo(MX + 70, MY + 40); g.stroke(); g.fillStyle = 'rgba(255,255,255,0.18)'; g.fillRect(MX - 64, MY - 60, 10, 100); } }), 0, 0, 0, 2);
  H.mailKnob = addTo(H.mailDoorF.inner, brad(6), MX, MY - 50, 0, 2.4);
  H.mailIn = addTo(M, piece({ d: `M ${MX - 70} ${MY + 50} L ${MX - 70} ${MY - 26} Q ${MX - 70} ${MY - 76} ${MX} ${MY - 78} Q ${MX + 70} ${MY - 76} ${MX + 70} ${MY - 26} L ${MX + 70} ${MY + 50} Z`, fill: [24, 26, 34], res: 2, coreW: 0 }), 0, 0, 0, 1.0);
  H.flag = addTo(M, piece({ d: 'M -4 0 L 4 0 L 4 -84 L 36 -84 L 36 -56 L 4 -56 Z', stock: ST.red, res: 2.5, pivot: [0, 0] }), MX + 92, MY + 20, 0, 1.6);
  addTo(M, brad(4.5), MX + 92, MY + 16, 0, 1.8);
  // name cards, the bill, the booklet, the test sheet
  H.cardBen = hang(M, makeCard(['Ben Cohen'], { w: 260, h: 88, font: '700 42px "Playfair Display"', lh: 0 }), [[-110, 0], [110, 0]], 30);
  H.cardJerry = hang(M, makeCard(['Jerry Greenfield'], { w: 350, h: 88, font: '700 42px "Playfair Display"', lh: 0 }), [[-150, 0], [150, 0]], 30.5);
  H.bill = makeBillHalves(); addTo(M, H.bill.L, 0, 0, 0, 23.6); addTo(M, H.bill.R, 0, 0, 0, 23.6);
  const bk = makeBooklet(); H.book = bk;
  H.bookG = new THREE.Group(); M.add(H.bookG);
  for (const [m, z] of [[bk.right, 25], [bk.inside, 25.2], [bk.cover, 25.4]]) { put(m, 0, 0, 0, z); H.bookG.add(m); }
  H.spring = addTo(M, piece({ d: rect(-24, -150, 48, 150), fill: [0, 0, 0], res: 3, coreW: 0, edge: 'none', pivot: [0, 0], paint: (g) => { g.clearRect(-30, -160, 60, 170); g.strokeStyle = 'rgb(186,146,96)'; g.lineWidth = 6; g.lineJoin = 'round'; g.beginPath(); g.moveTo(0, -2); for (let k = 1; k <= 10; k++) g.lineTo(k % 2 ? 18 : -18, -k * 14.6); g.lineTo(0, -148); g.stroke(); g.strokeStyle = 'rgba(110,80,50,0.6)'; g.lineWidth = 1.5; g.stroke(); } }), 0, 0, 0, 1.2);
  H.test = addTo(M, piece({ d: rect(-62, -80, 124, 160), stock: ST.white, res: 3.5, prot: 0, paint: (g) => { g.fillStyle = 'rgba(96,140,200,0.2)'; for (let y = -60; y < 78; y += 14) g.fillRect(-62, y, 124, 1.2); const r = rng(8); for (let k = 0; k < 5; k++) { const y = -52 + k * 27; g.fillStyle = 'rgba(60,58,64,0.55)'; let x = -50; while (x < 24) { const w = 6 + r() * 14; g.fillRect(x, y, w, 2.6); x += w + 3; } g.strokeStyle = 'rgb(200,40,36)'; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(32, y - 2); g.lineTo(38, y + 5); g.lineTo(50, y - 10); g.stroke(); } } }), 0, 0, 0, 23.2);
  return s;
}
