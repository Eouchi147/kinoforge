// stage.js: the paper kitchen. Every element is its own cut piece on its own depth, so the lamp separates them.
// Coordinates are stage px (y down, floor at y = 1600). True z is the depth the lamp sees (shadows); the camera
// sees a remapped depth (see camZ in main.js), so near layers stay registered while far layers get real parallax.
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, painted, kraft, newsprint, stripes, dots, gingham, stars, starPath, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect, noise1 } from './paper.js';

export const FLOOR = 1600;
export const ST = {}; // stocks
export function buildStocks() {
  ST.wall = painted([56, 100, 106], 11, { dir: 1.45, strokes: 90, contrast: 0.1, wid: [14, 60] });
  ST.wallpaper = dots(ST.wall, [92, 138, 136], { pitch: 46, r: 3.2, a: 0.55 });
  ST.navy = painted([40, 54, 74], 12, { dir: 1.5, contrast: 0.12 });
  ST.navy2 = painted([48, 66, 88], 13, { dir: 1.4, contrast: 0.12 });
  ST.night = painted([30, 36, 78], 14, { dir: 0.3, contrast: 0.16, strokes: 90 });
  ST.sky2 = painted([44, 54, 100], 15, { dir: 0.2 });
  ST.dark = painted([22, 26, 46], 16, { dir: 0.8 });
  ST.cream = painted([232, 222, 198], 17, { dir: 0.1, contrast: 0.06 });
  ST.cream2 = kraft([226, 214, 186], 18, { fib: 260 });
  ST.white = kraft([240, 236, 226], 19, { fib: 160, laid: 0.02 });
  ST.kraft = kraft([198, 156, 108], 20);
  ST.kraftD = kraft([150, 108, 70], 21);
  ST.wood = painted([210, 156, 92], 22, { dir: 0.04, spread: 0.05, contrast: 0.14, strokes: 110, wid: [6, 26], len: [260, 520] });
  ST.woodD = painted([168, 112, 62], 23, { dir: 1.55, spread: 0.05, contrast: 0.14, strokes: 100, wid: [6, 22] });
  ST.woodDk = painted([116, 80, 52], 24, { dir: 1.55, spread: 0.06, contrast: 0.14 });
  ST.mint = painted([166, 198, 180], 25, { dir: 1.5, contrast: 0.07 });
  ST.mustard = painted([228, 172, 58], 26, { dir: 0.5, contrast: 0.1 });
  ST.red = painted([200, 62, 48], 27, { dir: 0.3, contrast: 0.12 });
  ST.redD = painted([160, 46, 40], 28, { dir: 1.2, contrast: 0.12 });
  ST.blue = painted([44, 84, 160], 29, { dir: 0.4, contrast: 0.12 });
  ST.blueD = painted([30, 50, 110], 30, { dir: 1.0, contrast: 0.14 });
  ST.green = painted([52, 104, 72], 31, { dir: 0.9, contrast: 0.16, strokes: 90 });
  ST.greenD = painted([30, 70, 56], 32, { dir: 0.6, contrast: 0.16 });
  ST.greenL = painted([110, 150, 84], 33, { dir: 1.1, contrast: 0.14 });
  ST.teal = painted([78, 122, 120], 34, { dir: 0.2, contrast: 0.1 });
  ST.tileA = painted([74, 98, 102], 35, { dir: 0.7, contrast: 0.1 });
  ST.tileB = painted([172, 164, 140], 36, { dir: 2.2, contrast: 0.08 });
  ST.terra = painted([196, 112, 76], 37, { dir: 0.4, contrast: 0.12 });
  ST.news = newsprint(38);
  ST.news2 = newsprint(39, [214, 206, 188]);
  ST.grey = painted([120, 126, 130], 40, { dir: 0.2, contrast: 0.1 });
  ST.greyD = painted([62, 66, 74], 41, { dir: 1.3, contrast: 0.12 });
  ST.black = painted([30, 28, 32], 42, { dir: 0.5, contrast: 0.2 });
  ST.pink = painted([226, 150, 140], 43, { dir: 0.3, contrast: 0.08 });
  ST.rugStripe = stripes(ST.red, [232, 216, 180], { pitch: 46, w: 10, angle: 1, a: 0.92 });
  ST.starBlue = stars(ST.blueD, [240, 236, 226], { pitch: 44, R: 7 });
  ST.redStripe = stripes(ST.cream, [196, 56, 46], { pitch: 30, w: 15, angle: 1, a: 0.95 });
  ST.yellow = painted([244, 206, 96], 44, { dir: 0.2, contrast: 0.08 });
  ST.glass = painted([150, 190, 196], 45, { dir: 1.3, contrast: 0.08 });
}

export function buildStage(S) { // S = { layer(group, z), G: {bg, mid, fg} }
  const H = {}; // handles for animation
  const add = (L, m, x, y, rot = 0, dz = 0, sx = 1, sy = 1) => { put(m, x, y, rot, dz, sx, sy); m.renderOrder = L.userData.z + dz; L.add(m); return m; };
  const R = rng(4242);

  // ================================================================ BACK: wall, window, counter, TV, shelf, fridge
  const Lwall = S.layer(S.G.bg, -130), Ldec = S.layer(S.G.bg, -124), Lcab = S.layer(S.G.bg, -106), Ltv = S.layer(S.G.bg, -98);
  add(Lwall, piece({ d: rect(-420, -260, 1920, 2200), stock: ST.wallpaper, edge: 'none', coreW: 0, res: 1, prot: 0, shadow: false }), 0, 0);
  // ceiling band and picture rail
  add(Lwall, piece({ d: rect(-420, -260, 1920, 500), stock: ST.dark, edge: 'cut', res: 1, cutOpts: { amp: 1.4 } }), 0, 0, 0, 0.5);
  add(Lwall, piece({ d: rect(-420, 240, 1920, 26), stock: ST.cream, res: 1, cutOpts: { amp: 1.2 } }), 0, 0, 0.004, 1);
  // backsplash: a strip of little tiles behind the counter
  add(Ldec, piece({ d: rect(-400, 940, 1900, 170), stock: ST.tileA, res: 1.5, cutOpts: { amp: 1.0 }, paint: (g) => {
    const r = rng(77); for (let y = 944; y < 1110; y += 41) for (let x = -400 + ((y / 41 | 0) % 2) * 20; x < 1500; x += 41) {
      const k = r(); const col = k < 0.07 ? [196, 112, 76] : k < 0.15 ? [206, 196, 166] : k < 0.21 ? [214, 164, 70] : mixc([58, 96, 104], [84, 122, 122], r());
      g.fillStyle = rgb(col, k < 0.21 ? 0.85 : 0.6); g.save(); g.translate(x + 19, y + 19); g.rotate((r() - 0.5) * 0.05); g.fillRect(-18, -18, 36.5, 36.5); g.restore();
    }
  } }), 0, 0, 0, 0);

  // ---- window (left): night city
  const wx = 40, wy = 600, ww = 250, wh = 330;
  add(Ldec, piece({ d: rect(wx, wy, ww, wh), stock: ST.night, res: 1.5, coreW: 0, prot: 0.2 }), 0, 0, 0, 0.2);
  add(Ldec, piece({ d: circle(wx + 176, wy + 74, 30), fill: [246, 238, 208], res: 2, paint: (g) => { g.fillStyle = 'rgba(214,200,160,0.5)'; g.beginPath(); g.arc(wx + 168, wy + 66, 7, 0, 7); g.arc(wx + 186, wy + 84, 5, 0, 7); g.fill(); } }), 0, 0, 0, 0.5);
  H.stars = []; for (let k = 0; k < 9; k++) { const sx = wx + 20 + R() * 210, sy = wy + 18 + R() * 120; if (Math.hypot(sx - wx - 176, sy - wy - 74) < 44) continue; H.stars.push(add(Ldec, piece({ d: circle(sx, sy, 2.2 + R() * 1.6, 8), fill: [250, 240, 200], res: 3, coreW: 0, shadow: false }), 0, 0, 0, 0.45)); }
  const sky = (pts, st, dz) => add(Ldec, piece({ d: poly(pts), stock: st, res: 1.5, coreW: 0.7, core: [120, 130, 180] }), 0, 0, 0, dz);
  sky([[wx, wy + wh], [wx, wy + 190], [wx + 30, wy + 190], [wx + 30, wy + 150], [wx + 70, wy + 150], [wx + 70, wy + 205], [wx + 110, wy + 205], [wx + 110, wy + 120], [wx + 128, wy + 100], [wx + 146, wy + 120], [wx + 146, wy + 215], [wx + 196, wy + 215], [wx + 196, wy + 165], [wx + 250, wy + 165], [wx + 250, wy + wh]], ST.sky2, 0.8);
  sky([[wx, wy + wh], [wx, wy + 250], [wx + 48, wy + 250], [wx + 48, wy + 212], [wx + 96, wy + 212], [wx + 96, wy + 262], [wx + 160, wy + 262], [wx + 160, wy + 228], [wx + 214, wy + 228], [wx + 214, wy + 196], [wx + 250, wy + 196], [wx + 250, wy + wh]], ST.dark, 1.2);
  H.cityLights = [];
  for (const [lx, ly, on] of [[wx + 40, wy + 164, 1], [wx + 52, wy + 176, 1], [wx + 118, wy + 140, 1], [wx + 130, wy + 164, 0], [wx + 206, wy + 180, 1], [wx + 226, wy + 180, 1], [wx + 60, wy + 228, 1], [wx + 74, wy + 244, 0], [wx + 110, wy + 278, 1], [wx + 176, wy + 244, 1], [wx + 190, wy + 262, 1], [wx + 228, wy + 214, 1], [wx + 20, wy + 268, 1]]) {
    const m = add(Ldec, piece({ d: rect(lx, ly, 7.5, 9), fill: [248, 204, 104], res: 3, coreW: 0, shadow: false, cutOpts: { amp: 0.2 } }), 0, 0, 0, 1.4); m.userData.on = on; H.cityLights.push(m);
  }
  // frame: four strips, a cross, a sill
  const fr = (x, y, w, h, dz = 2) => add(Ldec, piece({ d: rect(x, y, w, h), stock: ST.cream, res: 1.5, cutOpts: { amp: 0.8 } }), 0, 0, 0, dz);
  fr(wx - 16, wy - 16, ww + 32, 20); fr(wx - 16, wy + wh - 4, ww + 32, 20); fr(wx - 16, wy - 16, 20, wh + 32, 2.2); fr(wx + ww - 4, wy - 16, 20, wh + 32, 2.2);
  fr(wx + ww / 2 - 5, wy, 10, wh, 1.8); fr(wx, wy + 150, ww, 10, 1.9);
  add(Ldec, piece({ d: rect(wx - 34, wy + wh + 14, ww + 68, 18), stock: ST.wood, res: 1.5 }), 0, 0, 0, 2.6);
  // a cactus on the sill
  add(Ldec, piece({ d: 'M -15 0 L -20 -34 L 20 -34 L 15 0 Z', stock: ST.terra, res: 2.5 }), wx + 44, wy + wh + 14, 0, 3.2);
  add(Ldec, piece({ d: 'M -11 0 Q -15 -62 0 -66 Q 15 -62 11 0 Z M 10 -30 Q 26 -30 25 -52 Q 18 -56 16 -44 L 10 -40 Z', stock: ST.green, res: 2.5, paint: (g) => { g.strokeStyle = 'rgba(210,230,180,0.5)'; g.lineWidth = 1; for (let k = -2; k <= 2; k++) { g.beginPath(); g.moveTo(k * 3.6, -4); g.lineTo(k * 3.2, -60); g.stroke(); } } }), wx + 44, wy + wh - 38, 0, 3.0);

  // ---- wall shelf (right) with jars and a trailing plant
  const shx = 650, shy = 770;
  add(Ldec, piece({ d: rect(shx, shy, 300, 15), stock: ST.wood, res: 1.5 }), 0, 0, 0, 3);
  for (const bx of [shx + 34, shx + 250]) add(Ldec, piece({ d: poly([[bx, shy + 15], [bx + 14, shy + 15], [bx + 14, shy + 26], [bx + 4, shy + 52], [bx, shy + 52]]), stock: ST.woodDk, res: 2 }), 0, 0, 0, 2.6);
  const jar = (x, w, h, st, lid, dz, lab = null) => {
    add(Ldec, piece({ d: rrect(x, shy - h, w, h, 9), stock: st, res: 2, paint: lab }), 0, 0, 0, dz);
    add(Ldec, piece({ d: rrect(x - 3, shy - h - 11, w + 6, 14, 4), stock: lid, res: 2 }), 0, 0, 0, dz + 0.4);
  };
  jar(shx + 22, 46, 70, ST.glass, ST.red, 3.6, (g) => { g.fillStyle = rgb([226, 180, 96], 0.9); g.fillRect(shx + 22, shy - 44, 46, 44); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(shx + 28, shy - 64, 5, 52); });
  jar(shx + 78, 40, 52, ST.glass, ST.mustard, 3.5, (g) => { g.fillStyle = rgb([150, 92, 60], 0.9); g.fillRect(shx + 78, shy - 30, 40, 30); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(shx + 84, shy - 46, 4, 36); });
  add(Ldec, piece({ d: 'M -34 0 Q -30 -30 0 -32 Q 30 -30 34 0 Z', stock: ST.cream, res: 2 }), shx + 160, shy, 0, 3.5); // stacked bowls
  add(Ldec, piece({ d: 'M -30 0 Q -26 -24 0 -26 Q 26 -24 30 0 Z', stock: ST.teal, res: 2 }), shx + 160, shy - 20, 0, 3.7);
  add(Ldec, piece({ d: 'M -22 0 L -27 -40 L 27 -40 L 22 0 Z', stock: ST.terra, res: 2 }), shx + 240, shy, 0, 3.5);
  H.vines = [];
  const leaf = (st, s = 1) => piece({ d: `M 0 0 Q ${14 * s} ${-12 * s} ${10 * s} ${-34 * s} Q ${-12 * s} ${-22 * s} 0 0 Z`, stock: st, res: 3, cutOpts: { step: 2 } });
  for (const [vx, len, ph, st] of [[shx + 262, 5, 0, ST.green], [shx + 250, 3, 1.3, ST.greenL], [shx + 228, 4, 2.4, ST.green], [shx + 216, 2, 0.7, ST.greenL]]) {
    const v = []; for (let k = 0; k < len; k++) v.push(add(Ldec, leaf(st, 0.9 + 0.3 * R()), 0, 0, 0, 4 + k * 0.1)); H.vines.push({ x: vx, y: shy - 36, leaves: v, ph, len });
  }
  for (let k = 0; k < 5; k++) add(Ldec, leaf(k % 2 ? ST.greenL : ST.green, 1.2), shx + 222 + k * 9, shy - 38, -0.9 + k * 0.45, 3.9 + k * 0.05);

  // ---- clock above the shelf (tick marks only, no numerals)
  const ckx = 880, cky = 610;
  add(Ldec, piece({ d: circle(ckx, cky, 50), stock: ST.mustard, res: 2 }), 0, 0, 0, 3);
  add(Ldec, piece({ d: circle(ckx, cky, 41), stock: ST.cream, res: 2.5, paint: (g) => { g.strokeStyle = 'rgba(50,40,36,0.9)'; g.lineCap = 'round'; for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.lineWidth = k % 3 ? 1.6 : 3.2; g.beginPath(); g.moveTo(ckx + Math.cos(a) * 30, cky + Math.sin(a) * 30); g.lineTo(ckx + Math.cos(a) * 36, cky + Math.sin(a) * 36); g.stroke(); } } }), 0, 0, 0, 3.4);
  H.clockH = add(Ldec, piece({ d: rrect(-3, -22, 6, 26, 2), stock: ST.black, res: 3, coreW: 0 }), ckx, cky, -0.35, 3.8);
  H.clockM = add(Ldec, piece({ d: rrect(-2.2, -33, 4.4, 38, 2), stock: ST.black, res: 3, coreW: 0 }), ckx, cky, 4.2, 3.9);
  H.clockS = add(Ldec, piece({ d: rrect(-1, -35, 2, 44, 1), stock: ST.red, res: 3, coreW: 0 }), ckx, cky, 0, 4.0);
  H.clock = [ckx, cky];
  add(Ldec, brad(3.4), ckx, cky, 0, 4.2);

  // ---- counter: cabinet doors, worktop, things on it
  add(Lcab, piece({ d: rect(-420, 1100, 1920, 620), stock: ST.navy, res: 1, prot: 1.5, cutOpts: { amp: 1 } }), 0, 0, 0, 0);
  const doorX = [-150, 30, 210, 390, 570, 750];
  doorX.forEach((dx, k) => {
    add(Lcab, piece({ d: rrect(dx + 8, 1132, 164, 440, 5), stock: k % 2 ? ST.navy2 : ST.navy, res: 1.25, core: [130, 150, 170], prot: 1.5 + k * 0.02, paint: (g) => { g.strokeStyle = 'rgba(16,24,36,0.35)'; g.lineWidth = 3; g.strokeRect(dx + 26, 1150, 128, 404); } }), 0, 0, (R() - 0.5) * 0.006, 1);
    add(Lcab, brad(5), dx + (k % 2 ? 26 : 154), 1180, 0.5, 1.6);
  });
  add(Lcab, piece({ d: rect(-420, 1078, 1920, 26), stock: ST.wood, res: 1.25, prot: 0, cutOpts: { amp: 0.9 } }), 0, 0, 0, 2);
  // kettle (left) and a bread bin, a fruit bowl (right): mostly behind the founders, they fill the gaps
  add(Lcab, piece({ d: 'M -36 0 L -30 -58 Q 0 -74 30 -58 L 36 0 Z M 30 -50 Q 58 -52 60 -34 L 52 -32 Q 50 -42 32 -40 Z M -30 -52 Q -52 -64 -58 -50 L -34 -40 Z', stock: ST.red, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,230,210,0.3)'; g.fillRect(-22, -56, 6, 46); } }), 150, 1078, 0, 3);
  add(Lcab, piece({ d: rrect(-10, -80, 20, 12, 4), stock: ST.black, res: 2 }), 150, 1078, 0, 3.3);
  add(Lcab, piece({ d: 'M -52 0 Q -56 -38 0 -40 Q 56 -38 52 0 Z', stock: ST.teal, res: 2 }), 800, 1078, 0, 3);
  for (const [fx, fy, st] of [[784, 1038, ST.mustard], [812, 1034, ST.red], [826, 1046, ST.greenL]]) add(Lcab, piece({ d: circle(0, 0, 17), stock: st, res: 2 }), fx, fy, 0, 2.8 - (fx - 780) * 0.002);

  // ---- the TV: a small set with rabbit ears; its screen is redrawn every other frame
  const tx = 510, ty = 1078, tw = 190, th = 146; H.tv = { x: tx, y: ty - th / 2 - 4, w: 138, h: 104 };
  add(Ltv, piece({ d: 'M -3 0 L 3 0 L -46 -86 L -50 -84 Z', stock: ST.grey, res: 2, coreW: 0.5 }), tx - 8, ty - th + 2, 0, 0.1);
  add(Ltv, piece({ d: 'M -3 0 L 3 0 L 52 -74 L 48 -77 Z', stock: ST.grey, res: 2, coreW: 0.5 }), tx + 8, ty - th + 2, 0, 0.15);
  add(Ltv, piece({ d: rrect(-tw / 2, -th, tw, th, 16), stock: ST.woodDk, res: 2.5, prot: 0.02 }), tx, ty - 6, 0, 0.5);
  add(Ltv, piece({ d: rect(-tw / 2 + 22, -6, 16, 8) + rect(tw / 2 - 38, -6, 16, 8), stock: ST.black, res: 2, coreW: 0 }), tx, ty, 0, 0.3);
  add(Ltv, piece({ d: rrect(-tw / 2 + 10, -th + 10, 154, th - 20, 12), stock: ST.greyD, res: 2.5 }), tx, ty - 6, 0, 0.9);
  for (const ky of [-112, -84]) add(Ltv, piece({ d: circle(0, 0, 8.5), stock: ST.cream, res: 3, paint: (g) => { g.strokeStyle = 'rgba(60,50,40,0.8)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, 0); g.lineTo(4, -6); g.stroke(); } }), tx + tw / 2 - 16, ty + ky, 0, 1.2);
  for (let k = 0; k < 4; k++) add(Ltv, piece({ d: rect(-9, 0, 18, 2.6), fill: [30, 26, 24], res: 3, coreW: 0, shadow: false }), tx + tw / 2 - 16, ty - 58 + k * 8, 0, 1.0);
  const scr = piece({ d: rrect(-69, -52, 138, 104, 13), fill: [20, 30, 60], edge: 'none', coreW: 0, res: 6, dynamic: true, shadow: false, paint: (g, sh, st) => { if (st) st.draw(g); } });
  H.screen = add(Ltv, scr, tx - 11, ty - th / 2 - 6, 0, 1.3);
  H.screen.material = glowMaterial(scr.userData.tex); // the tube glows: it is not lit by the lamp

  // ---- fridge (right edge)
  add(Lcab, piece({ d: rrect(905, 700, 330, 900, 16), stock: ST.mint, res: 1.25, prot: 1.5 }), 0, 0, 0, 2.5);
  add(Lcab, piece({ d: rect(905, 978, 330, 5), fill: [96, 128, 116], res: 1.5, coreW: 0, shadow: false }), 0, 0, 0, 2.7);
  add(Lcab, piece({ d: rrect(922, 880, 13, 74, 6) + rrect(922, 1006, 13, 110, 6), stock: ST.cream, res: 2 }), 0, 0, 0, 3.2);
  for (const [mx, my, st, rr] of [[990, 780, ST.red, 9], [1030, 824, ST.mustard, 8], [972, 852, ST.blue, 7]]) add(Lcab, piece({ d: circle(0, 0, rr), stock: st, res: 3 }), mx, my, 0, 3.4);
  add(Lcab, piece({ d: rect(-26, -4, 52, 62), stock: ST.news, res: 2, edge: 'torn' }), 1016, 790, 0.06, 3.0);

  // ================================================================ MIDDLE: floor, rug, lamp, table, seats
  const M = S.layer(S.G.mid, 0); H.M = M; H.add = (m, x, y, rot, z, sx, sy) => add(M, m, x, y, rot, z, sx, sy);
  add(M, piece({ d: rect(-420, FLOOR - 60, 1920, 760), stock: ST.tileA, res: 1, coreW: 0, prot: 0.7, cutOpts: { amp: 1.2 }, paint: (g) => {
    const r = rng(5), vx = 505, vy = FLOOR - 520, y0 = FLOOR - 60; let y = y0, row = 0, h = 34;
    while (y < FLOOR + 700) { const xa = (k, yy) => vx + k * 92 * (yy - vy) / (y0 - vy);
      for (let k = -14; k < 14; k++) if ((k + row) & 1) { g.fillStyle = rgb(mixc([182, 172, 146], [156, 150, 128], r()), 0.92); const e = 1.2; g.beginPath(); g.moveTo(xa(k, y) + e, y + e); g.lineTo(xa(k + 1, y) - e, y + e); g.lineTo(xa(k + 1, y + h) - e, y + h - e); g.lineTo(xa(k, y + h) + e, y + h - e); g.closePath(); g.fill(); }
      y += h; h *= 1.24; row++; }
  } }), 0, 0, 0, -30);
  add(M, piece({ d: rect(-420, FLOOR - 84, 1920, 30), stock: ST.cream, res: 1, cutOpts: { amp: 1 } }), 0, 0, 0, -29.5); // skirting board
  add(M, piece({ d: ellipse(505, FLOOR + 62, 400, 74), stock: ST.rugStripe, edge: 'torn', res: 1.5, prot: 0.03, core: [236, 224, 196] }), 0, 0, 0, -28.6);

  // ---- hanging lamp (pendulum from the ceiling): cord, shade, bulb. Its pool of light is a real point light.
  H.lamp = { x: 505, y: 300, len: 388, parts: [] };
  const lampPart = (m, ox, oy, dz) => { M.add(m); m.userData.off = [ox, oy]; m.position.z = dz; m.renderOrder = dz; H.lamp.parts.push(m); return m; };
  lampPart(piece({ d: rect(-2.2, -460, 4.4, 790), stock: ST.black, res: 2, coreW: 0 }), 0, 0, -25);
  lampPart(piece({ d: circle(0, 0, 22), fill: [255, 244, 200], res: 2, coreW: 0, shadow: false }), 0, 384, -25.2);
  lampPart(piece({ d: 'M -20 -52 L 20 -52 L 30 -34 Q 78 -22 96 26 L -96 26 Q -78 -22 -30 -34 Z', stock: ST.mustard, res: 2.5, paint: (g) => { const gr = g.createLinearGradient(0, -52, 0, 26); gr.addColorStop(0, 'rgba(90,50,10,0.38)'); gr.addColorStop(0.55, 'rgba(120,70,10,0.12)'); gr.addColorStop(1, 'rgba(255,236,170,0.3)'); g.fillStyle = gr; g.fillRect(-100, -56, 200, 84); g.fillStyle = 'rgba(120,70,10,0.3)'; g.fillRect(-100, 17, 200, 11); g.fillStyle = 'rgba(255,244,210,0.34)'; g.beginPath(); g.ellipse(-40, -6, 9, 24, 0.95, 0, 7); g.fill(); } }), 0, 388 - 26, -24);
  lampPart(piece({ d: rrect(-12, -66, 24, 18, 4), stock: ST.black, res: 2.5 }), 0, 388 - 26, -23.6);
  H.lamp.bulb = H.lamp.parts[1];
  H.lamp.bulb.material = glowMaterial(H.lamp.bulb.userData.tex);

  // ---- table
  const T = H.table = { x0: 345, x1: 665, yb: 1218, yf: 1302, cx: 505 };
  for (const lx of [T.x0 + 26, T.x1 - 26]) add(M, piece({ d: poly([[-12, 0], [12, 0], [9, 270], [-9, 270]]), stock: ST.woodDk, res: 1.5, prot: 0 }), lx, 1318, 0, -20); // back legs
  for (const lx of [T.x0 + 2, T.x1 - 2]) add(M, piece({ d: poly([[-15, 0], [15, 0], [11, 286], [-11, 286]]), stock: ST.woodD, res: 1.5, prot: 0 }), lx, 1318, 0, -8.6);
  add(M, piece({ d: poly([[T.x0 - 8, T.yf - 4], [T.x1 + 8, T.yf - 4], [T.x1 + 4, T.yf + 36], [T.x0 - 4, T.yf + 36]]), stock: ST.woodD, res: 1.5, prot: 1.57 }), 0, 0, 0, -8.2);
  add(M, piece({ d: poly([[T.x0 + 14, T.yb], [T.x1 - 14, T.yb], [T.x1 + 20, T.yf], [T.x1 + 18, T.yf + 12], [T.x0 - 18, T.yf + 12], [T.x0 - 20, T.yf]]), stock: ST.wood, res: 2, prot: 0, paint: (g) => { g.fillStyle = 'rgba(110,64,24,0.45)'; g.fillRect(T.x0 - 30, T.yf - 1, 400, 16); g.fillStyle = 'rgba(255,236,190,0.25)'; g.fillRect(T.x0 - 30, T.yf - 3, 400, 2.4); } }), 0, 0, 0, -7);

  // ---- seats: a stool for the tall one, a chair for the short one
  const stool = (x, y, st, back) => {
    add(M, piece({ d: poly([[-9, 0], [9, 0], [14, FLOOR - y - 4], [0, FLOOR - y - 4]]), stock: st, res: 1.5, prot: 0 }), x + 30, y + 8, 0, -22.4);
    add(M, piece({ d: poly([[-9, 0], [9, 0], [0, FLOOR - y - 4], [-14, FLOOR - y - 4]]), stock: st, res: 1.5, prot: 0 }), x - 34, y + 8, 0, -22.4);
    add(M, piece({ d: rect(-36, 0, 68, 9), stock: st, res: 1.5 }), x, y + 96, 0, -22.6);
    if (back) add(M, piece({ d: 'M -8 0 L 8 0 L 5 -210 Q 0 -222 -12 -214 Z', stock: st, res: 1.5 }), x + back * 46, y + 14, back * 0.05, -22.5);
    if (back) add(M, piece({ d: rrect(-12, -200, 22, 70, 8), stock: ST.woodD, res: 1.5 }), x + back * 48, y + 14, back * 0.05, -22.2);
    add(M, piece({ d: rrect(-56, 0, 112, 18, 8), stock: back ? ST.woodD : ST.red, res: 2 }), x, y, 0, -22);
  };
  H.seatA = [262, 1420]; H.seatB = [748, 1440];
  stool(H.seatA[0] - 6, H.seatA[1] + 20, ST.woodDk, 0); stool(H.seatB[0] + 8, H.seatB[1] + 18, ST.woodDk, 1);

  // ================================================================ FRONT: leaves close to the lens, out of focus
  const F = S.layer(S.G.fg, 130); H.F = F; H.fgLeaves = [];
  const bigLeaf = (st, s, seed) => piece({ d: `M 0 0 Q ${78 * s} ${-70 * s} ${62 * s} ${-200 * s} Q ${36 * s} ${-262 * s} 0 ${-300 * s} Q ${-40 * s} ${-250 * s} ${-62 * s} ${-186 * s} Q ${-74 * s} ${-64 * s} 0 0 Z`, stock: st, res: 1.25, seed, paint: (g) => { g.strokeStyle = 'rgba(170,205,150,0.42)'; g.lineCap = 'round'; g.lineWidth = 3.2 * s; g.beginPath(); g.moveTo(0, -4); g.lineTo(0, -280 * s); g.stroke(); g.lineWidth = 1.8 * s; for (let k = 1; k < 6; k++) { const y = -k * 46 * s; g.beginPath(); g.moveTo(0, y); g.quadraticCurveTo(26 * s, y - 20 * s, 52 * s * (1 - k * 0.1), y - 44 * s); g.moveTo(0, y); g.quadraticCurveTo(-26 * s, y - 20 * s, -52 * s * (1 - k * 0.1), y - 44 * s); g.stroke(); } } });
  for (const [lx, ly, rot, s, st, ph] of [[1010, 1960, -0.5, 1.5, ST.greenD, 0], [1100, 1900, -0.15, 1.7, ST.green, 1.1], [900, 2010, -0.95, 1.25, ST.green, 2.3], [1130, 1700, 0.25, 1.3, ST.greenD, 3.1], [-40, 2000, 0.5, 1.4, ST.greenD, 4.0], [60, 2040, 0.95, 1.1, ST.green, 5.2]]) {
    const m = add(F, bigLeaf(st, s, 300 + ph * 10 | 0), lx, ly, rot, ph * 0.3); m.userData.base = [lx, ly, rot, ph]; H.fgLeaves.push(m);
  }
  return H;
}

// ------------------------------------------------------------------ what is on the TV (no person, ever: a podium, flags, bunting, the year)
export function tvProgram(g, f, mode, fonts) { // local screen space: x -69..69, y -52..52. f = frame on twos
  const bunting = (y, n, amp) => { for (let k = 0; k < n; k++) { const x = -72 + k * (144 / n), sag = amp * Math.sin((k + 0.5) / n * Math.PI); g.fillStyle = ['#c8382e', '#f1ead8', '#2f55a4'][k % 3]; g.beginPath(); g.moveTo(x, y + sag); g.lineTo(x + 144 / n, y + amp * Math.sin((k + 1.5) / n * Math.PI)); g.lineTo(x + 72 / n, y + sag + 15); g.closePath(); g.fill(); } };
  if (mode === 0) { // title card: ELECTION 2008
    g.fillStyle = '#1d3a86'; g.fillRect(-70, -53, 140, 106);
    g.fillStyle = '#c8382e'; g.fillRect(-70, 26, 140, 27); g.fillStyle = '#f1ead8'; g.fillRect(-70, 22, 140, 5); g.fillRect(-70, 36, 140, 4);
    g.fillStyle = '#f1ead8'; for (let k = 0; k < 5; k++) { starPath(g, -44 + k * 22, -37 + 1.2 * Math.sin(f * 0.4 + k), 5.2); g.fill(); }
    g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = `400 16px "Bebas Neue"`; g.letterSpacing = '3px'; g.fillText('ELECTION', 1.5, -15);
    g.letterSpacing = '1px'; g.font = `400 43px "Bebas Neue"`; g.fillStyle = '#ffffff'; g.fillText('2008', 0.5, 19);
    g.fillStyle = '#f1ead8'; for (let k = 0; k < 6; k++) { starPath(g, -55 + k * 22, 46, 3.2); g.fill(); }
  } else { // the podium: flags, bunting, balloons going up
    g.fillStyle = '#243f8c'; g.fillRect(-70, -53, 140, 106);
    g.fillStyle = '#1a2f6e'; for (let k = 0; k < 8; k++) g.fillRect(-70 + k * 18 + 4, -53, 8, 80);
    for (let k = 0; k < 7; k++) { const u = ((f * 0.9 + k * 23) % 120) / 120, x = -60 + (k * 37 % 120) + 3 * Math.sin(f * 0.2 + k), y = 40 - u * 100; g.fillStyle = ['#d8493c', '#f1ead8', '#5c86d6'][k % 3]; g.beginPath(); g.ellipse(x, y, 5.5, 7, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(240,235,220,0.6)'; g.lineWidth = 0.6; g.beginPath(); g.moveTo(x, y + 7); g.lineTo(x + 1.5, y + 17); g.stroke(); }
    for (const s of [-1, 1]) { // two flags on poles, waving
      g.fillStyle = '#d7c79a'; g.fillRect(s * 44 - 1, -30, 2, 62);
      for (let r = 0; r < 6; r++) { g.fillStyle = r % 2 ? '#f1ead8' : '#c8382e'; g.beginPath(); for (let k = 0; k <= 8; k++) { const x = s * 44 + s * k * 3.3, y = -30 + r * 3.6 + 1.6 * Math.sin(k * 0.8 + f * 0.5 + (s > 0 ? 1 : 0)) * (k / 8); g[k ? 'lineTo' : 'moveTo'](x, y); } for (let k = 8; k >= 0; k--) { const x = s * 44 + s * k * 3.3, y = -30 + (r + 1) * 3.6 + 1.6 * Math.sin(k * 0.8 + f * 0.5 + (s > 0 ? 1 : 0)) * (k / 8); g.lineTo(x, y); } g.fill(); }
      g.fillStyle = '#243f8c'; g.fillRect(s > 0 ? 44 : -44 - 11, -30, 11, 10.8);
    }
    g.fillStyle = '#8a5a32'; g.beginPath(); g.moveTo(-17, 2); g.lineTo(17, 2); g.lineTo(13, 34); g.lineTo(-13, 34); g.closePath(); g.fill(); // podium
    g.fillStyle = '#a8703f'; g.fillRect(-20, -3, 40, 6); g.fillStyle = '#f1ead8'; starPath(g, 0, 17, 6.5); g.fill();
    g.strokeStyle = '#15151c'; g.lineWidth = 1.3; g.beginPath(); g.moveTo(-5, -3); g.lineTo(-7, -14); g.moveTo(5, -3); g.lineTo(8, -13); g.stroke(); g.fillStyle = '#15151c'; g.beginPath(); g.arc(-7, -15, 2.4, 0, 7); g.arc(8, -14, 2.4, 0, 7); g.fill();
    g.fillStyle = '#16255a'; g.fillRect(-70, 34, 140, 19);
    bunting(-53, 9, 5);
    g.fillStyle = '#c8382e'; g.fillRect(-70, 36, 140, 13); g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `400 11.5px "Bebas Neue"`; g.letterSpacing = '1.6px'; g.fillText('ELECTION 2008', 1, 43.2);
  }
  g.letterSpacing = '0px';
  // tube: scanlines, a rolling bright band, corner falloff
  g.fillStyle = 'rgba(0,0,10,0.16)'; for (let y = -52; y < 52; y += 2.4) g.fillRect(-70, y, 140, 0.9);
  const by = -60 + ((f * 5) % 150); const gr = g.createLinearGradient(0, by - 12, 0, by + 12); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(0.5, 'rgba(255,255,255,0.10)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(-70, by - 12, 140, 24);
  const vg = g.createRadialGradient(0, 0, 40, 0, 0, 92); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,20,0.5)'); g.fillStyle = vg; g.fillRect(-70, -53, 140, 106);
  g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); g.ellipse(-36, -34, 26, 8, -0.5, 0, 7); g.fill();
}
