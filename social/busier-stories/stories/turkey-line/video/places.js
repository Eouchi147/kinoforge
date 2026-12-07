// places.js: the seven places of the film, all in one world and joined by phone cords. Each place has its own four
// depth layers (back, deco, mid, fg) with the pivot at its own centre; it is authored in its own 1080 by 1920 px.
//   room (0, 0) the 1981 phone room      town (0, 2040) the night town under the floor
//   kitchen (1360, 0), drive (2510, 0), patio (3660, 0): the three small rooms on the last cord
//   stage (-3000, 0) the bare stage of the lesson     shop (-3000, 2000) the shop at night
import * as THREE from 'three';
import { piece, ellipse, circle, rrect, poly, rect } from './paper.js';
import { ST, C, art, lay, pat, add, grp, dup, word, cord, glowDot, rng, rgb, shade, mixc, lerp, put } from './kit.js';
import { bust, CAST, mini, phoneBase, handset, ringMarks, slip, turkey, cakeStand } from './cast.js';

export const SEATS = [92, 236, 380, 700, 844, 988], TABLE = 1040, FS = 0.97, NECK = TABLE - Math.round(168 * FS / 0.9 * 0.9);
export const O = { room: [0, 0], town: [0, 2040], kitchen: [1360, 0], drive: [2510, 0], patio: [3660, 0], stage: [-3000, 0], shop: [-3000, 2000] };
const flat = (x, y, w, h, stock, o = {}) => piece({ d: rect(x, y, w, h), stock, edge: 'none', coreW: 0, res: 1, prot: 0, ...o });
function makePlace(env, name, cx = 540) {
  const [ox, oy] = O[name], P = { name, o: [ox, oy], L: [] };
  for (const [k, par, z] of [['back', env.G.bg, -130], ['deco', env.G.bg, -112], ['mid', env.G.mid, 0], ['fg', env.G.fg, 130]]) { const L = env.layer(par, z, ox + cx, oy + 1000); P[k] = grp(L, ox, oy, 0); P.L.push(L); }
  P.show = (v) => { for (const L of P.L) L.visible = v; };
  return P;
}
const stars = (g, x0, y0, w, h, n, seed) => { const r = rng(seed); for (let k = 0; k < n; k++) { const x = x0 + r() * w, y = y0 + r() * h, s = 1 + r() * 2.2; g.fillStyle = `rgba(246,236,210,${0.35 + 0.5 * r()})`; g.beginPath(); g.arc(x, y, s, 0, 7); g.fill(); } };
// a paper house, origin at the middle of its base. returns a group with .glow (the lit window)
function house(w, h, wall, roof, seed, { win = [0.6, 0.46, 0.3, 0.3], caller = 0 } = {}) {
  const g = new THREE.Group(), rh = w * 0.42, wx = -w / 2 + win[0] * w - win[2] * w / 2, wy = -h + win[1] * h - win[3] * h / 2, ww = win[2] * w, wh = win[3] * h, dk = shade(roof, 0.7);
  add(g, art([-w / 2 - 28, -h - rh - 34, w / 2 + 28, 6], (c) => {
    lay(c, rect(w * 0.2, -h - rh * 0.86, w * 0.13, rh * 0.8), dk, { off: 1.4 }); lay(c, rect(w * 0.18, -h - rh * 0.9, w * 0.17, 9), shade(roof, 0.55), { off: 1 });
    lay(c, rect(-w / 2, -h, w, h), wall, { sh: 0.34 }); c.fillStyle = 'rgba(40,20,50,0.1)'; for (let y = -h + 14; y < 0; y += 16) c.fillRect(-w / 2, y, w, 2);
    const rp = lay(c, poly([[-w / 2 - 20, -h + 6], [0, -h - rh], [w / 2 + 20, -h + 6]]), roof, { sh: 0.4 }); c.save(); c.clip(rp); c.strokeStyle = 'rgba(20,10,30,0.22)'; c.lineWidth = 2; for (let y = -h - rh + 22; y < -h + 6; y += 20) { c.beginPath(); c.moveTo(-w, y); c.lineTo(w, y); c.stroke(); } c.restore();
    lay(c, circle(0, -h - rh * 0.34, w * 0.07, 20), [236, 226, 204], { off: 1 }); c.fillStyle = 'rgb(30,24,48)'; c.beginPath(); c.arc(0, -h - rh * 0.34, w * 0.045, 0, 7); c.fill();
    lay(c, rrect(-w * 0.36, -h * 0.4, w * 0.2, h * 0.4, 5), dk, { off: 1.2 }); lay(c, circle(-w * 0.2, -h * 0.2, 3.4, 12), ST.gold, { off: 0.6, core: 0 }); lay(c, rect(-w * 0.4, -3, w * 0.28, 5), [236, 226, 204], { off: 0.8 });
    lay(c, rect(wx - 6, wy - 6, ww + 12, wh + 12), [236, 226, 204], { off: 1 }); c.fillStyle = 'rgb(30,24,48)'; c.fillRect(wx, wy, ww, wh); c.fillStyle = 'rgba(236,226,204,0.9)'; c.fillRect(wx + ww / 2 - 1.5, wy, 3, wh); c.fillRect(wx, wy + wh / 2 - 1.5, ww, 3); lay(c, rect(wx - 10, wy + wh + 5, ww + 20, 6), [236, 226, 204], { off: 1 });
  }, { res: 2 }), 0, 0, 0, 0);
  g.glow = add(g, art([wx, wy, wx + ww, wy + wh], (c) => { const gr = c.createLinearGradient(0, wy, 0, wy + wh); gr.addColorStop(0, 'rgb(255,222,140)'); gr.addColorStop(1, 'rgb(246,176,84)'); c.fillStyle = gr; c.fillRect(wx, wy, ww, wh); if (!caller) { c.fillStyle = 'rgba(120,70,30,0.55)'; c.fillRect(wx + ww / 2 - 1.5, wy, 3, wh); c.fillRect(wx, wy + wh / 2 - 1.5, ww, 3); } }, { res: 2, glow: true }), 0, 0, 0, 0.5);
  if (caller) g.caller = add(g, mini(caller, { res: 3, glow: true }), wx + ww / 2, wy + wh - 62 * (wh / 150), 0, 0.8, wh / 150, wh / 150);
  g.glow.visible = false; if (g.caller) g.caller.visible = false; g.apex = [0, -h - rh]; g.win = [wx + ww / 2, wy + wh / 2];
  return g;
}
const hinge = (cont, x, y, z, m) => { const h = grp(cont, x, y, z); h.add(m); return h; };

// ------------------------------------------------------------------ the 1981 phone room
export function buildRoom(env) {
  const P = makePlace(env, 'room'), H = P.h = {};
  add(P.back, flat(-520, -520, 1824, 1720, ST.wallNow, { res: 0.5 }), 0, 0, 0, 0);
  H.strips = []; for (let k = 0; k < 7; k++) { const x = -484 + k * 256, h = grp(P.back, x, 1160, 2); add(h, flat(0, -1680, 258, 1680, ST.mauve, { res: 1.2 }), 0, 0, 0, 0);
    const roll = add(P.back, art([-6, -30, 264, 34], (g) => { lay(g, rrect(0, -22, 258, 48, 22), [226, 212, 190], { sh: 0.4, off: 3 }); const gr = g.createLinearGradient(0, -22, 0, 26); gr.addColorStop(0, 'rgba(255,255,255,0.35)'); gr.addColorStop(0.5, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(60,30,40,0.3)'); g.fillStyle = gr; g.fillRect(0, -22, 258, 48); }, { res: 1 }), x, 0, 0, 4); roll.visible = false; H.strips.push({ h, roll, x }); }
  add(P.deco, flat(-520, 1104, 1824, 60, ST.walnutD, { res: 1 }), 0, 0, 0, 3);
  // the words on the wall
  H.year = word(P.deco, '1981', 540, 520, 240, { z: 6 });
  H.n11 = word(P.deco, '11,000', 540, 520, 200, { z: 7 });
  H.nov = word(P.deco, 'November', 540, 480, 150, { z: 6, stock: ST.plumL, edge: 'rgba(255,240,230,0.25)' });
  H.n100 = word(P.deco, '100,000', 540, 270, 176, { z: 8, stock: ST.plumL, edge: 'rgba(255,240,230,0.25)' });
  // question slips on the wallpaper
  H.slips = []; const r = rng(77), s0 = slip(1), s1 = slip(2), s2 = slip(3);
  for (let k = 0; k < 40; k++) { let x, y; do { x = 50 + r() * 980; y = 150 + r() * 560; } while (x > 150 && x < 930 && y > 320 && y < 570); const m = dup([s0, s1, s2][k % 3]); add(P.deco, m, x, y, (r() - 0.5) * 0.5, 4 + k * 0.02); m.visible = false; H.slips.push({ m, x, y, rot: m.rotation.z, k: r() }); }
  // pendant lamps (they are lifted away with the wallpaper)
  H.lamps = grp(P.mid, 0, 0, 30); for (const x of [150, 930]) { add(H.lamps, flat(x - 2, -400, 4, 610, ST.plum), 0, 0, 0, 0); add(H.lamps, art([-90, -10, 90, 130], (g) => { lay(g, 'M -34 0 L 34 0 L 80 110 L -80 110 Z', ST.gold, { sh: 0.36 }); g.fillStyle = 'rgba(255,236,170,0.5)'; g.fillRect(-80, 96, 160, 14); lay(g, rrect(-16, -8, 32, 14, 5), ST.walnutD, { off: 1 }); }, { res: 2 }), x, 210, 0, 0.5);
    add(H.lamps, glowDot(210, [255, 214, 140], 0.26), x, 350, 0, -0.5); }
  // the floor: a carpet with a torn far edge, where the cords go down to the town
  add(P.mid, piece({ d: rect(-520, 1150, 1880, 860), stock: ST.carpet, edge: 'torn', res: 1, core: [222, 200, 196] }), 0, 0, 0, 1);
  // tiers of experts (they rise behind the six, forty years later)
  H.tiers = [[676, 0.8, 8], [536, 0.68, 9], [408, 0.58, 10]].map(([y, s, n], j) => { const t = grp(P.mid, 540, y, 6 - j); t.scale.set(s, s, 1);
    for (let k = 0; k < n; k++) add(t, mini(100 + j * 20 + k), -500 + (k + 0.5) * 1000 / n, -56, 0, 0.2 + k * 0.01);
    add(t, art([-524, -6, 524, 70], (g) => { lay(g, rect(-516, 0, 1032, 62), ST.cream2, { sh: 0.34 }); lay(g, rect(-520, -4, 1040, 13), ST.walnut, { off: 1.4 }); }, { res: 1.6 }), 0, 0, 0, 1);
    return { g: t, y, s, n, marks: Array.from({ length: n }, (_, k) => { const m = add(t, RM.clone(), -500 + (k + 0.5) * 1000 / n, -100, 0, 2, 0.5, 0.5); m.visible = false; return m; }) }; });
  // bubbles for text and chat (forty years later)
  H.bub = [];
  const bubble = (kind, flipx) => art([-78, -52, 78, 66], (g) => { const d = rrect(-70, -44, 140, 82, 22) + (flipx ? 'M 20 34 L 52 62 L 44 30 Z' : 'M -20 34 L -52 62 L -44 30 Z'); lay(g, d, kind ? ST.plumL : ST.gold, { sh: 0.36 });
    if (kind) { g.fillStyle = rgb(C.cream); for (const x of [-30, 0, 30]) { g.beginPath(); g.arc(x, -3, 9, 0, 7); g.fill(); } } else { g.fillStyle = rgb(C.plum, 0.7); g.fillRect(-48, -24, 96, 9); g.fillRect(-48, -6, 78, 9); g.fillRect(-48, 12, 56, 9); } }, { res: 2 });
  for (const [x, y, kind] of [[128, 330, 0], [84, 490, 0], [150, 640, 0], [952, 330, 1], [996, 490, 1], [930, 640, 1]]) { const b = hinge(P.mid, x, y + 96, 9, bubble(kind, x > 540)); b.children[0].position.y = 96; b.children[0].scale.set(1.45, 1.45, 1); b.visible = false; H.bub.push(b); }
  // the six, their phones, the table, the turkey
  H.six = CAST.map((S, k) => add(P.mid, bust(S), SEATS[k], NECK, 0, 10 + (2.5 - Math.abs(k - 2.5)) * 0.2, FS, FS));
  add(P.mid, art([0, TABLE - 10, 1080, 1346], (g) => { lay(g, rect(14, TABLE + 34, 1052, 1334 - TABLE - 34), ST.cream, { sh: 0.4, off: 3 }); g.strokeStyle = 'rgba(120,96,70,0.13)'; g.lineWidth = 5; for (let x = 60; x < 1060; x += 86) { g.beginPath(); g.moveTo(x, TABLE + 46); g.lineTo(x + 6, 1330); g.stroke(); }
    g.fillStyle = rgb(C.gold, 0.75); g.fillRect(14, 1300, 1052, 6); g.fillRect(14, 1312, 1052, 3); lay(g, rect(6, TABLE - 2, 1068, 40), ST.white, { sh: 0.36 }); }, { res: 1.6 }), 0, 0, 0, 20);
  H.butter = word(P.mid, 'Butterball', 540, 1252, 128, { z: 21.5, stock: ST.walnut, ls: 2, edge: 'rgba(255,236,214,0.22)' });
  add(P.mid, cakeStand(), 540, TABLE - 50, 0, 22, 0.8, 0.56);
  H.raw = add(P.mid, turkey('raw', 3), 540, TABLE - 112, 0, 23, 0.78, 0.78); H.gold = add(P.mid, turkey('gold', 3), 540, TABLE - 112, 0, 23, 0.78, 0.78); H.gold.visible = false;
  H.ph = SEATS.map((x, k) => { const b = add(P.mid, phoneBase(k === 3 ? 3 : 2), x, TABLE + 4, 0, 24, 0.86, 0.86), hs = add(P.mid, handset(k === 3 ? 3 : 2), x, TABLE - 53, 0, 26, 0.86, 0.86), mk = add(P.mid, RM.clone(), x, TABLE - 40, 0, 27); mk.visible = false;
    const coil = add(P.mid, cord([[0, 0], [0, 50], [0, 100]], { amp: 4, pitch: 7, w: 2.4, res: 2 }), x, TABLE, 0, 25.5); coil.visible = false; return { b, hs, mk, coil, x }; });
  return P;
}
const RM_ = { m: null }; const RM = { clone: () => dup(RM_.m || (RM_.m = ringMarks())) };

// ------------------------------------------------------------------ the night town under the floor
export const HOUSES = [[130, 724, 0.6], [392, 700, 0.6], [684, 708, 0.6], [956, 730, 0.6], [228, 952, 0.84], [566, 930, 0.84], [906, 958, 0.84], [396, 1264, 1.3], [836, 1272, 1.1]];
export function buildTown(env) {
  const P = makePlace(env, 'town'), H = P.h = {};
  add(P.back, piece({ d: rect(-520, -400, 2200, 2700), stock: ST.night, edge: 'none', coreW: 0, res: 0.5, paint: (g) => { const gr = g.createLinearGradient(0, 200, 0, 1300); gr.addColorStop(0, 'rgba(20,14,40,0.5)'); gr.addColorStop(1, 'rgba(150,96,130,0.38)'); g.fillStyle = gr; g.fillRect(-520, -400, 2200, 2700); stars(g, -500, -300, 2100, 1100, 150, 5); } }), 0, 0, 0, 0);
  add(P.deco, glowDot(230, [255, 236, 190], 0.4), 868, 330, 0, 1); add(P.deco, art([-70, -70, 70, 70], (g) => { lay(g, circle(0, 0, 60, 60), [248, 238, 208], { sh: 0.3 }); g.fillStyle = 'rgba(190,170,150,0.3)'; for (const [x, y, q] of [[-18, -14, 12], [20, 10, 16], [-8, 26, 8]]) { g.beginPath(); g.arc(x, y, q, 0, 7); g.fill(); } }, { res: 2, glow: true }), 868, 330, 0, 2);
  const ridge = (y, amp, seed, st, z) => { const r = rng(seed), pts = [[-520, 2400], [-520, y]]; for (let x = -520; x <= 1680; x += 110) pts.push([x, y - amp * Math.sin((x + seed * 90) / 330) - r() * 14]); pts.push([1680, 2400]); add(P.mid, piece({ d: poly(pts), stock: st, res: 1, edge: 'torn', core: [120, 100, 150] }), 0, 0, 0, z); };
  ridge(748, 30, 1, ST.hill[0], 2); ridge(980, 26, 2, ST.hill[1], 6); ridge(1296, 22, 3, ST.hill[2], 10);
  const tree = (x, y, s, z, k) => add(P.mid, art([-60, -170, 60, 6], (g) => { lay(g, rect(-6, -70, 12, 72), [70, 46, 60], { off: 1.2 }); const col = [[70, 96, 110], [86, 78, 126], [60, 84, 96]][k % 3]; for (const [cx, cy, q] of [[-22, -84, 34], [24, -90, 30], [0, -124, 38]]) lay(g, circle(cx, cy, q, 30), col, { sh: 0.3, off: 1.6, core: 0.16 }); }, { res: 2 }), x, y, 0, z, s, s);
  [[270, 742, 0.5, 2.5], [540, 728, 0.55, 2.5], [826, 738, 0.5, 2.5], [60, 972, 0.8, 6.5], [404, 968, 0.74, 6.5], [742, 962, 0.8, 6.5], [1040, 980, 0.86, 6.5], [110, 1296, 1.2, 10.5], [640, 1290, 1.1, 10.5], [1030, 1300, 1.25, 10.5]].forEach(([x, y, s, z], k) => tree(x, y, s, z, k));
  const WALL = [[226, 210, 190], [196, 150, 140], [214, 178, 120], [170, 150, 190], [232, 222, 204], [200, 160, 110], [186, 140, 150], [240, 228, 204], [206, 170, 150]], ROOF = [[120, 60, 70], [70, 56, 100], [130, 80, 50], [90, 50, 70], [110, 70, 110], [70, 56, 100], [120, 60, 70], [150, 70, 60], [80, 60, 110]];
  H.houses = HOUSES.map(([x, y, s], k) => { const hero = k === 7, hs = house(hero ? 250 : 200 + (k % 3) * 20, hero ? 230 : 190 + (k % 2) * 26, WALL[k], ROOF[k], k + 1, hero ? { win: [0.62, 0.46, 0.4, 0.44], caller: 9 } : {});
    const h = hinge(P.mid, x, y, k < 4 ? 3 : k < 7 ? 7 : 11, hs); h.scale.set(s, s, 1); return { h, hs, x, y, s, apex: [x + hs.apex[0] * s, y + hs.apex[1] * s], win: [x + hs.win[0] * s, y + hs.win[1] * s] }; });
  // the street in front: a paper fence, two lamps, and the dark roofs of the nearest row
  add(P.mid, art([-60, 1500, 1140, 1600], (g) => { for (let x = -40; x < 1130; x += 44) lay(g, 'M ' + x + ' 1594 L ' + x + ' 1532 L ' + (x + 13) + ' 1516 L ' + (x + 26) + ' 1532 L ' + (x + 26) + ' 1594 Z', [92, 76, 122], { sh: 0.3, off: 1.2, core: 0.14 }); lay(g, rect(-60, 1548, 1200, 9), [80, 64, 110], { off: 1 }); }, { res: 1.6 }), 0, 0, 0, 12);
  for (const x of [196, 906]) { add(P.mid, art([-30, -250, 30, 6], (g) => { lay(g, rect(-4, -210, 8, 214), [50, 40, 70], { off: 1.2 }); lay(g, 'M -18 -214 L 18 -214 L 12 -244 L -12 -244 Z', [60, 48, 84], { off: 1 }); }, { res: 2 }), x, 1596, 0, 12.5); add(P.mid, glowDot(120, [255, 214, 130], 0.7), x, 1396, 0, 12.6); add(P.mid, art([-12, -12, 12, 12], (g) => { g.fillStyle = 'rgb(255,232,170)'; g.beginPath(); g.arc(0, 0, 10, 0, 7); g.fill(); }, { res: 2, glow: true }), x, 1396, 0, 12.7); }
  add(P.fg, art([-300, 1560, 1380, 2300], (g) => { for (const [x, w, y] of [[-80, 420, 1700], [390, 360, 1746], [800, 460, 1690]]) { lay(g, rect(x + w * 0.62, y - 150, 46, 150), [30, 22, 46], { off: 1.4, core: 0 }); lay(g, poly([[x - 30, y], [x + w / 2, y - 120], [x + w + 30, y]]), [44, 32, 62], { sh: 0.4, core: 0.12 }); lay(g, rect(x, y, w, 700), [36, 27, 54], { sh: 0.3, core: 0 }); } }, { res: 1.2 }), 0, 0, 0, 0);
  return P;
}

// ------------------------------------------------------------------ three small rooms on the last cord
const wallEdge = (P, x) => add(P.fg, flat(x - 60, -500, 120, 2900, ST.plum, { res: 0.6 }), 0, 0, 0, 0);
export function buildKitchen(env) {
  const P = makePlace(env, 'kitchen', 575), H = P.h = {};
  add(P.back, flat(-60, -500, 1270, 1700, ST.mustard, { res: 0.6 }), 0, 0, 0, 3); add(P.back, flat(-60, 700, 1270, 420, ST.tile, { res: 0.8 }), 0, 0, 0, 3.5);
  // shelf with jars, and the clock
  add(P.deco, art([120, 380, 470, 640], (g) => { lay(g, rect(130, 600, 330, 22), ST.walnut, { sh: 0.36 }); for (const [x, w, h, st] of [[160, 70, 120, ST.cream], [250, 60, 90, ST.gold], [330, 86, 150, ST.plumL]]) { lay(g, rrect(x, 600 - h, w, h, 12), st, { sh: 0.3 }); lay(g, rrect(x + 6, 600 - h - 14, w - 12, 18, 5), ST.walnutD, { off: 1 }); } }, { res: 2 }), 0, 0, 0, 3);
  add(P.deco, art([-110, -110, 110, 110], (g) => { lay(g, circle(0, 0, 100, 70), ST.walnut, { sh: 0.4, off: 3 }); lay(g, circle(0, 0, 84, 64), ST.white, { off: 1.4 }); g.fillStyle = rgb(C.plum); for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.save(); g.translate(Math.cos(a) * 68, Math.sin(a) * 68); g.rotate(a); g.fillRect(-7, -2.5, 14, 5); g.restore(); } }, { res: 2 }), 850, 440, 0, 3);
  H.hr = add(P.deco, art([-8, -50, 8, 10], (g) => lay(g, rrect(-5, -46, 10, 54, 4), ST.plum, { off: 1 }), { res: 2 }), 850, 440, 0, 3.6); H.mn = add(P.deco, art([-6, -72, 6, 10], (g) => lay(g, rrect(-3.5, -70, 7, 78, 3), ST.plum, { off: 1 }), { res: 2 }), 850, 440, 0, 3.8);
  add(P.deco, art([-12, -12, 12, 12], (g) => lay(g, circle(0, 0, 8, 16), ST.gold, { off: 1 }), { res: 2 }), 850, 440, 0, 4);
  // floor, counter, the frozen turkey
  add(P.mid, flat(0, 1396, 1150, 700, ST.walnutD, { res: 0.7 }), 0, 0, 0, 1);
  add(P.mid, art([-10, 1070, 1160, 1410], (g) => { lay(g, rect(0, 1112, 1150, 290), ST.walnut, { sh: 0.4, off: 3 }); for (let x = 40; x < 1100; x += 268) { lay(g, rrect(x, 1140, 244, 236, 8), ST.walnutD, { sh: 0.25, off: 1.4, core: 0.16 }); lay(g, circle(x + 214, 1258, 9, 16), ST.gold, { off: 1 }); } lay(g, rect(-6, 1078, 1162, 40), ST.cream2, { sh: 0.36 }); }, { res: 1.6 }), 0, 0, 0, 12);
  H.puddle = add(P.mid, art([-330, -22, 330, 22], (g) => { g.fillStyle = 'rgba(150,196,220,0.85)'; g.beginPath(); g.ellipse(0, 0, 320, 15, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.5)'; g.beginPath(); g.ellipse(-80, -4, 120, 4, 0, 0, 7); g.fill(); }, { res: 1.6, shadow: false }), 575, 1098, 0, 13);
  add(P.mid, art([-290, -20, 290, 26], (g) => lay(g, rrect(-280, -12, 560, 30, 12), ST.steel, { sh: 0.36 }), { res: 1.6 }), 575, 1070, 0, 14);
  H.tk = add(P.mid, turkey('frozen', 2.4), 575, 968, 0, 15, 1.5, 1.5);
  H.frost = add(P.mid, turkey('frost', 2.4), 575, 968, 0, 15.5, 1.5, 1.5); H.frost.castShadow = false;
  H.frost.material.alphaTest = 0;
  const fl = art([-9, -9, 9, 9], (g) => { g.strokeStyle = 'rgb(246,251,255)'; g.lineWidth = 2.4; g.lineCap = 'round'; for (let k = 0; k < 3; k++) { const a = k * Math.PI / 3; g.beginPath(); g.moveTo(-7 * Math.cos(a), -7 * Math.sin(a)); g.lineTo(7 * Math.cos(a), 7 * Math.sin(a)); g.stroke(); } }, { res: 2, shadow: false });
  H.flakes = Array.from({ length: 14 }, (_, k) => { const m = add(P.mid, dup(fl), 0, 0, 0, 16); m.visible = false; return m; });
  const dr = art([-9, -16, 9, 12], (g) => lay(g, 'M 0 -14 C 4 -6 8 0 8 4 C 8 9 4 11 0 11 C -4 11 -8 9 -8 4 C -8 0 -4 -6 0 -14 Z', [150, 196, 220], { sh: 0.2, off: 1, core: 0.5 }), { res: 2 });
  H.drops = [430, 590, 700].map((x) => { const m = add(P.mid, dup(dr), x, 1120, 0, 13.5); m.visible = false; return { m, x }; });
  wallEdge(P, 0);
  return P;
}
export function buildDrive(env) {
  const P = makePlace(env, 'drive', 575), H = P.h = {};
  add(P.back, piece({ d: rect(-60, -500, 1270, 1700), stock: ST.night, edge: 'none', coreW: 0, res: 0.6, paint: (g) => stars(g, -60, -400, 1270, 900, 90, 9) }), 0, 0, 0, 4);
  H.moonG = grp(P.deco, 0, 0, 1); add(H.moonG, glowDot(190, [255, 236, 190], 0.4), 0, 0, 0, 0); add(H.moonG, art([-58, -58, 58, 58], (g) => { lay(g, circle(0, 0, 50, 50), [248, 238, 208], { sh: 0.3 }); g.fillStyle = 'rgba(190,170,150,0.3)'; for (const [x, y, q] of [[-14, -12, 10], [16, 8, 13]]) { g.beginPath(); g.arc(x, y, q, 0, 7); g.fill(); } }, { res: 2, glow: true }), 0, 0, 0, 1);
  // the house wall and its garage door, the driveway
  add(P.deco, art([-60, 500, 1212, 1160], (g) => { lay(g, poly([[-56, 1160], [-56, 640], [575, 520], [1208, 640], [1208, 1160]]), ST.plumL, { sh: 0.3 }); lay(g, rect(250, 720, 650, 440), ST.cream2, { sh: 0.3 }); g.strokeStyle = 'rgba(90,70,60,0.35)'; g.lineWidth = 4; for (let y = 800; y < 1160; y += 88) { g.beginPath(); g.moveTo(250, y); g.lineTo(900, y); g.stroke(); } }, { res: 1.4 }), 0, 0, 0, 4);
  add(P.mid, flat(0, 1150, 1150, 950, ST.road, { res: 0.7 }), 0, 0, 0, 1);
  // the car: a 1981 wagon seen from the side. Windows are holes; the turkey sits belted in the front seat
  const WIN = [rrect(402, 986, 150, 112, 12), rrect(574, 986, 150, 112, 12), 'M 746 986 L 880 986 Q 896 986 900 1004 L 912 1098 L 746 1098 Z', 'M 384 990 L 384 1098 L 322 1098 Q 340 1020 384 990 Z'];
  add(P.mid, art([300, 960, 940, 1120], (g) => { g.fillStyle = 'rgb(26,22,40)'; g.fillRect(310, 970, 620, 140); lay(g, rrect(418, 1000, 120, 110, 16), ST.plumL, { off: 1 }); lay(g, rrect(590, 1000, 120, 110, 16), ST.plumL, { off: 1 }); }, { res: 2, shadow: false }), 0, 0, 0, 20);
  H.dome = add(P.mid, art([300, 960, 940, 1120], (g) => { const gr = g.createRadialGradient(560, 980, 10, 560, 1040, 330); gr.addColorStop(0, 'rgba(255,214,130,0.62)'); gr.addColorStop(1, 'rgba(255,190,100,0.0)'); g.fillStyle = gr; g.fillRect(310, 970, 620, 140); }, { res: 1, glow: true }), 0, 0, 0, 20.2);
  H.tk = add(P.mid, turkey('frozen', 3), 478, 1078, 0, 20.5, 0.48, 0.48);
  H.belt = add(P.mid, art([430, 980, 560, 1110], (g) => lay(g, poly([[440, 986], [462, 986], [552, 1104], [528, 1104]]), [232, 222, 200], { sh: 0.4, off: 1.4 }), { res: 3 }), 0, 0, 0, 20.8);
  H.frost = add(P.mid, art([310, 970, 930, 1110], (g) => { const r = rng(41); for (const d of WIN) { g.save(); g.clip(new Path2D(d)); g.fillStyle = 'rgba(232,242,250,0.42)'; g.fillRect(300, 960, 640, 160); for (let k = 0; k < 420; k++) { const x = 310 + r() * 620, y = 970 + r() * 140, e = Math.min(1, Math.abs(y - 1040) / 60 + 0.25); g.fillStyle = `rgba(255,255,255,${0.7 * e * r()})`; g.beginPath(); g.arc(x, y, 1 + r() * 4, 0, 7); g.fill(); } g.restore(); } }, { res: 2, shadow: false }), 0, 0, 0, 21);
  H.frost.material.alphaTest = 0;
  add(P.mid, art([170, 940, 1040, 1350], (g) => {
    const body = new Path2D('M 196 1250 L 196 1150 Q 200 1118 240 1110 L 322 1098 Q 350 990 392 966 Q 400 960 420 960 L 884 960 Q 906 960 912 984 L 930 1098 L 992 1106 Q 1012 1110 1012 1136 L 1012 1250 Q 1012 1270 992 1270 L 216 1270 Q 196 1270 196 1250 Z');
    for (const d of WIN) body.addPath(new Path2D(d));
    g.save(); g.shadowColor = 'rgba(10,6,20,0.45)'; g.shadowBlur = 8 * g.R; g.shadowOffsetY = 4 * g.R; g.fillStyle = pat(g, ST.car); g.fill(body, 'evenodd'); g.restore();
    g.save(); g.clip(body, 'evenodd'); lay(g, rect(196, 1150, 816, 62), ST.walnut, { sh: 0.2, off: 1, core: 0.2 }); g.strokeStyle = 'rgba(60,40,30,0.4)'; g.lineWidth = 2.4; for (const x of [396, 562, 734]) { g.beginPath(); g.moveTo(x, 984); g.lineTo(x, 1262); g.stroke(); }
    g.strokeStyle = 'rgba(255,250,236,0.6)'; g.lineWidth = 2; for (const d of WIN) g.stroke(new Path2D(d)); g.restore();
    lay(g, rrect(184, 1232, 60, 26, 8), ST.steel, { off: 1.2 }); lay(g, rrect(966, 1232, 60, 26, 8), ST.steel, { off: 1.2 }); lay(g, rrect(198, 1160, 16, 34, 5), [250, 236, 180], { off: 1 }); lay(g, rrect(996, 1160, 14, 40, 5), ST.red, { off: 1 }); lay(g, rrect(512, 1124, 30, 9, 4), ST.steel, { off: 0.8 }); lay(g, rrect(684, 1124, 30, 9, 4), ST.steel, { off: 0.8 });
    for (const x of [348, 866]) { lay(g, circle(x, 1272, 64, 50), [30, 26, 36], { sh: 0.4 }); lay(g, circle(x, 1272, 34, 34), ST.steel, { off: 1 }); lay(g, circle(x, 1272, 12, 18), ST.cream2, { off: 0.8 }); }
  }, { res: 2 }), 0, 0, 0, 22);
  wallEdge(P, 0);
  return P;
}
export function buildPatio(env) {
  const P = makePlace(env, 'patio', 575), H = P.h = {};
  add(P.back, flat(-60, -500, 1560, 1700, ST.sky, { res: 0.6 }), 0, 0, 0, 5);
  H.sunG = grp(P.deco, 0, 0, 1); add(H.sunG, glowDot(260, [255, 226, 150], 0.55), 0, 0, 0, 0); H.sun = add(H.sunG, art([-130, -130, 130, 130], (g) => { for (let k = 0; k < 12; k++) { g.save(); g.rotate(k * Math.PI / 6); lay(g, 'M -11 -78 L 11 -78 L 0 -122 Z', ST.goldL, { sh: 0.2, off: 1 }); g.restore(); } lay(g, circle(0, 0, 66, 60), ST.gold, { sh: 0.3 }); }, { res: 2 }), 0, 0, 0, 1);
  add(P.deco, art([-60, 440, 1500, 1160], (g) => { for (const [x, q] of [[120, 120], [330, 90], [860, 110], [1060, 130]]) lay(g, circle(x, 640, q, 60), [150, 166, 120], { sh: 0.25 }); lay(g, rect(-56, 620, 1556, 540), ST.fence, { sh: 0.34, off: 3 }); lay(g, rect(-56, 640, 1556, 26), ST.cream2, { off: 1.4 }); }, { res: 1.2 }), 0, 0, 0, 5);
  add(P.mid, flat(0, 1150, 1500, 950, ST.deck, { res: 0.8 }), 0, 0, 0, 1);
  add(P.mid, art([200, 1040, 960, 1350], (g) => { for (const x of [262, 868]) lay(g, rect(x, 1090, 30, 250), ST.walnutD, { sh: 0.3 }); lay(g, rect(214, 1060, 732, 36), ST.walnut, { sh: 0.4, off: 3 }); lay(g, 'M 330 1052 L 800 1052 L 800 1210 Q 760 1224 720 1210 Q 680 1196 640 1210 Q 600 1224 560 1210 Q 520 1196 480 1210 Q 440 1224 400 1210 Q 366 1198 330 1210 Z', ST.towel, { sh: 0.36 }); }, { res: 1.8 }), 0, 0, 0, 12);
  add(P.mid, art([330, 990, 800, 1070], (g) => { lay(g, 'M 352 1000 L 778 1000 L 756 1060 L 374 1060 Z', ST.steel, { sh: 0.36 }); lay(g, rrect(336, 994, 458, 14, 6), [150, 154, 168], { off: 1.2 }); }, { res: 2 }), 0, 0, 0, 15);
  H.tk = add(P.mid, turkey('raw', 2.4), 565, 936, 0, 14, 1.22, 1.22);
  H.splat = add(P.mid, art([-34, -16, 34, 18], (g) => lay(g, 'M -28 0 C -30 -12 -8 -14 2 -12 C 16 -16 30 -8 28 2 C 30 12 10 16 0 13 C -12 17 -28 12 -28 0 Z', [252, 246, 226], { sh: 0.25, off: 1, core: 0 }), { res: 2 }), 600, 866, 0, 14.6); H.splat.visible = false;
  H.drop = add(P.mid, art([-10, -12, 10, 12], (g) => lay(g, circle(0, 0, 8, 16), [252, 246, 226], { sh: 0.25, off: 1, core: 0 }), { res: 2 }), 0, 0, 0, 17); H.drop.visible = false;
  // the plain bottle (no label, a small paper sun), and the basting brush
  H.bottle = hinge(P.mid, 880, 1052, 16, art([-48, -190, 48, 6], (g) => { lay(g, rrect(-14, -186, 28, 30, 6), ST.gold, { off: 1.2 }); lay(g, 'M -30 0 L -36 -120 Q -36 -160 -14 -164 L 14 -164 Q 36 -160 36 -120 L 30 0 Z', [240, 150, 90], { sh: 0.36 }); lay(g, circle(0, -80, 20, 24), ST.goldL, { off: 1 }); g.fillStyle = 'rgba(255,255,255,0.25)'; g.fillRect(-26, -150, 9, 130); }, { res: 2 }));
  H.brush = hinge(P.mid, 0, 0, 18, art([-20, -200, 20, 40], (g) => { lay(g, rrect(-8, -196, 16, 170, 7), ST.walnut, { sh: 0.34 }); lay(g, rrect(-12, -40, 24, 20, 3), ST.steel, { off: 1 }); lay(g, 'M -13 -22 L 13 -22 L 17 32 Q 0 40 -17 32 Z', ST.cream, { sh: 0.3 }); g.strokeStyle = 'rgba(160,130,90,0.5)'; g.lineWidth = 1.4; for (let x = -9; x < 12; x += 5) { g.beginPath(); g.moveTo(x, -18); g.lineTo(x * 1.2, 30); g.stroke(); } }, { res: 2 })); H.brush.visible = false;
  wallEdge(P, 0); wallEdge(P, 1150);
  return P;
}

// ------------------------------------------------------------------ the bare stage of the lesson
export function buildStage(env) {
  const P = makePlace(env, 'stage'), H = P.h = {};
  add(P.back, flat(-520, -500, 2200, 2500, ST.plum, { res: 0.5 }), 0, 0, 0, 0);
  H.spotW = add(P.deco, glowDot(640, [255, 226, 180], 0.2), 560, 860, 0, 1);
  add(P.mid, flat(-520, 1250, 2200, 750, ST.plum, { res: 0.5 }), 0, 0, 0, 1);
  H.spotF = add(P.mid, art([-560, -90, 560, 90], (g) => { const gr = g.createRadialGradient(0, 0, 10, 0, 0, 540); gr.addColorStop(0, 'rgba(255,226,180,0.34)'); gr.addColorStop(1, 'rgba(255,226,180,0)'); g.save(); g.scale(1, 0.16); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, 540, 0, 7); g.fill(); g.restore(); }, { res: 1, glow: true }), 560, 1290, 0, 2); H.spotF.material.alphaTest = 0; H.spotF.material.depthWrite = false;
  H.house = house(250, 230, [240, 228, 204], [150, 70, 60], 77, { win: [0.62, 0.46, 0.4, 0.44], caller: 9 }); const hh = hinge(P.mid, 270, 1250, 6, H.house); hh.scale.set(1.12, 1.12, 1);
  H.apex = [270 + H.house.apex[0] * 1.12, 1250 + H.house.apex[1] * 1.12]; H.win = [270 + H.house.win[0] * 1.12, 1250 + H.house.win[1] * 1.12];
  H.halo = add(P.mid, glowDot(200, [255, 206, 120], 0.6), H.win[0], H.win[1], 0, 5); H.halo.visible = false;
  // the round side table, the phone, the home economist
  H.she = add(P.mid, bust({ ...CAST[3], res: 2.5 }), 780, 1076 - (TABLE - NECK), 0, 10, FS, FS);
  add(P.mid, art([600, 1060, 960, 1300], (g) => { lay(g, 'M 630 1090 L 930 1090 L 950 1296 L 610 1296 Z', ST.cream, { sh: 0.4, off: 3 }); g.strokeStyle = 'rgba(120,96,70,0.13)'; g.lineWidth = 5; for (let x = 660; x < 930; x += 62) { g.beginPath(); g.moveTo(x, 1100); g.lineTo(x - (780 - x) * 0.06, 1292); g.stroke(); } lay(g, rrect(622, 1068, 316, 28, 14), ST.white, { sh: 0.36 }); }, { res: 2 }), 0, 0, 0, 20);
  H.b = add(P.mid, phoneBase(2.5), 780, 1080, 0, 24, 0.86, 0.86); H.hs = add(P.mid, handset(2.5), 780, 1023, 0, 26, 0.86, 0.86); H.mk = add(P.mid, RM.clone(), 780, 1036, 0, 27); H.mk.visible = false;
  H.coil = add(P.mid, cord([[0, 0], [0, 50], [0, 100]], { amp: 4, pitch: 7, w: 2.4, res: 2 }), 780, 1076, 0, 25.5); H.coil.visible = false;
  H.cord = add(P.mid, cord([H.apex, [430, 800], [610, 880], [742, 1052]]), 0, 0, 0, 8);
  H.pulse = add(P.mid, glowDot(46, [255, 236, 190], 0.95), 0, 0, 0, 9); H.pulse.visible = false; H.warm = add(P.mid, glowDot(70, [255, 196, 110], 0.9), 0, 0, 0, 9); H.warm.visible = false;
  return P;
}

// ------------------------------------------------------------------ the shop at night (the last beat)
export const LAP = [177, 772, 306, 216], PHN = [735, 806, 130, 218];
const sans = (w, s) => `${w} ${s}px "Instrument Sans"`;
export function emblem(g, x, y, s) {   // the shop's own sign: a paper tulip on a cream disc
  g.save(); g.translate(x, y); g.scale(s, s); lay(g, circle(0, 0, 60, 50), ST.cream, { sh: 0.34 }); g.strokeStyle = rgb(C.gold); g.lineWidth = 3; g.beginPath(); g.arc(0, 0, 52, 0, 7); g.stroke();
  lay(g, 'M -3 8 L 3 8 L 3 42 L -3 42 Z', [110, 140, 96], { off: 0.8, core: 0 }); lay(g, 'M 2 34 C 20 30 26 16 24 8 C 12 12 4 22 2 34 Z', [110, 140, 96], { off: 0.8, core: 0 });
  lay(g, 'M -20 -30 C -24 -6 -12 12 0 12 C 12 12 24 -6 20 -30 C 12 -24 8 -20 0 -34 C -8 -20 -12 -24 -20 -30 Z', ST.gold, { off: 1 }); g.restore();
}
export function paintLockup(g, cx0, cy0, scale = 1) {
  g.save(); g.translate(cx0, cy0); g.scale(scale, scale); g.textBaseline = 'alphabetic';
  g.font = sans(600, 128); g.letterSpacing = '-2px'; const tw = g.measureText('Busier').width;
  const D = 112, gap = 30, total = D + gap + tw, x0 = -total / 2, cx = x0 + D / 2, sw = 0.18 * D, Rm = D / 2 - sw / 2;
  g.strokeStyle = '#2f7df6'; g.lineWidth = sw; g.beginPath(); g.arc(cx, 0, Rm, 0, Math.PI * 2); g.stroke();
  const a = -Math.PI / 4, nx = cx + Rm * Math.cos(a), ny = Rm * Math.sin(a);
  g.fillStyle = 'rgb(250,248,242)'; g.beginPath(); g.arc(nx, ny, sw * 1.05, 0, 7); g.fill(); g.fillStyle = '#79b4ff'; g.beginPath(); g.arc(nx, ny, sw * 0.78, 0, 7); g.fill();
  g.textAlign = 'left'; g.fillStyle = 'rgb(18,28,52)'; g.fillText('Busier', x0 + D + gap, 45); g.letterSpacing = '0px';
  g.textAlign = 'center'; g.font = sans(500, 42); g.fillStyle = 'rgb(40,48,66)'; g.fillText('More booked customers.', 0, 134); g.font = sans(600, 42); g.fillStyle = '#2f7df6'; g.fillText('busier.ca', 0, 196);
  g.restore();
}
const bars = (g, x, y, w, n, col, u = 1, h = 7, gapY = 13) => { g.fillStyle = col; for (let k = 0; k < n; k++) { const ww = w * [1, 0.86, 0.62, 0.9][k % 4] * Math.max(0, Math.min(1, u * n - k)); if (ww > 1) g.fillRect(x, y + k * gapY, ww, h); } };
export function buildShop(env) {
  const P = makePlace(env, 'shop'), H = P.h = {};
  add(P.back, flat(-520, -500, 2200, 2900, ST.shop, { res: 0.5 }), 0, 0, 0, 0);
  // the window: its sky slides from day to night
  H.sky = add(P.mid, art([150, 330, 510, 640], (g, e) => { const u = e || 0, gr = g.createLinearGradient(0, 330, 0, 640); gr.addColorStop(0, rgb(mixc([150, 200, 226], [22, 22, 54], u))); gr.addColorStop(1, rgb(mixc([246, 226, 186], [70, 56, 110], u))); g.fillStyle = gr; g.fillRect(150, 330, 360, 310);
    g.fillStyle = rgb([255, 214, 120], 1 - u); g.beginPath(); g.arc(250, 430 + 330 * u, 40, 0, 7); g.fill(); g.fillStyle = rgb([248, 238, 208], u); g.beginPath(); g.arc(410, 760 - 330 * u, 34, 0, 7); g.fill(); if (u > 0.5) { g.globalAlpha = (u - 0.5) * 2; stars(g, 150, 330, 360, 220, 26, 12); g.globalAlpha = 1; }
    g.fillStyle = 'rgb(30,26,52)'; g.beginPath(); g.moveTo(150, 640); for (const [x, y] of [[150, 590], [210, 590], [210, 560], [280, 560], [280, 600], [350, 600], [350, 574], [430, 574], [430, 596], [510, 596], [510, 640]]) g.lineTo(x, y); g.fill(); }, { res: 2, glow: true, dynamic: true }), 0, 0, 0, 2);
  add(P.mid, art([130, 310, 530, 664], (g) => { const f = new Path2D(rect(140, 320, 380, 334)); f.addPath(new Path2D(rect(158, 338, 344, 294))); g.save(); g.shadowColor = 'rgba(8,6,24,0.5)'; g.shadowBlur = 8 * g.R; g.shadowOffsetY = 3 * g.R; g.fillStyle = pat(g, ST.cream2); g.fill(f, 'evenodd'); g.restore(); lay(g, rect(324, 338, 12, 294), ST.cream2, { off: 1 }); lay(g, rect(128, 646, 404, 18), ST.cream2, { off: 1.4 }); }, { res: 2 }), 0, 0, 0, 3);
  // the shop's own sign
  add(P.mid, art([700, 366, 900, 574], (g) => { lay(g, rect(796, 366, 8, 30), ST.steel, { off: 1 }); emblem(g, 800, 470, 1.5); }, { res: 2.4 }), 0, 0, 0, 3);
  // the counter, tulips at both ends
  add(P.mid, flat(-520, 1690, 2200, 700, ST.plum, { res: 0.5 }), 0, 0, 0, 1);
  add(P.mid, art([-30, 1040, 1110, 1710], (g) => { lay(g, rect(-20, 1082, 1120, 620), ST.walnut, { sh: 0.4, off: 3 }); for (let x = 20; x < 1060; x += 262) lay(g, rrect(x, 1120, 240, 540, 8), ST.walnutD, { sh: 0.25, off: 1.4, core: 0.16 }); lay(g, rect(-26, 1048, 1132, 38), ST.cream2, { sh: 0.36 }); }, { res: 1.4 }), 0, 0, 0, 12);
  const vase = (x, seed) => add(P.mid, art([-70, -230, 70, 6], (g) => { const r = rng(seed); for (let k = 0; k < 5; k++) { const tx = -44 + k * 22 + r() * 8, ty = -150 - r() * 60; g.strokeStyle = 'rgb(110,140,96)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-10 + k * 5, -70); g.quadraticCurveTo(tx * 0.6, -110, tx, ty); g.stroke(); g.save(); g.translate(tx, ty); g.scale(0.62, 0.62); lay(g, 'M -20 -30 C -24 -6 -12 12 0 12 C 12 12 24 -6 20 -30 C 12 -24 8 -20 0 -34 C -8 -20 -12 -24 -20 -30 Z', [ST.gold, ST.cream, ST.mauveP][k % 3], { off: 1 }); g.restore(); } lay(g, 'M -30 -84 L 30 -84 L 22 0 L -22 0 Z', ST.shopL, { sh: 0.36 }); }, { res: 2 }), x, 1050, 0, 14);
  vase(40, 3); vase(1040, 4);
  // the laptop (screen is drawn live) and the phone on its stand
  add(P.mid, art([130, 750, 530, 1056], (g) => { lay(g, rrect(165, 760, 330, 252, 12), [52, 50, 66], { sh: 0.4, off: 3 }); lay(g, 'M 140 1048 L 150 1014 L 510 1014 L 520 1048 Z', [206, 204, 212], { sh: 0.36 }); g.fillStyle = 'rgba(40,40,56,0.5)'; g.fillRect(290, 1024, 80, 6); }, { res: 2.4 }), 0, 0, 0, 16);
  const [lx, ly, lw, lh] = LAP;
  H.lap = add(P.mid, art([lx, ly, lx + lw, ly + lh], (g, e) => { e = e || { on: 0 }; g.fillStyle = 'rgb(18,18,30)'; g.fillRect(lx, ly, lw, lh); if (e.on <= 0) return; g.globalAlpha = e.on;
    g.fillStyle = 'rgb(250,247,240)'; g.fillRect(lx, ly, lw, lh); g.fillStyle = 'rgb(236,228,212)'; g.fillRect(lx, ly, lw, 26); emblem(g, lx + 18, ly + 13, 0.16); bars(g, lx + 150, ly + 10, 36, 1, 'rgba(60,50,70,0.6)'); bars(g, lx + 198, ly + 10, 36, 1, 'rgba(60,50,70,0.6)'); bars(g, lx + 246, ly + 10, 36, 1, 'rgba(60,50,70,0.6)');
    g.fillStyle = 'rgb(224,206,214)'; g.fillRect(lx + 14, ly + 40, 132, 96); emblem(g, lx + 80, ly + 88, 0.6); bars(g, lx + 14, ly + 150, 130, 4, 'rgba(60,50,70,0.4)', 1, 6, 12);
    const o = e.open || 0; if (o > 0) { const px = lx + 160, pw = 136, ph = 172 * o, py = ly + lh - 8 - ph; g.save(); g.shadowColor = 'rgba(20,20,60,0.35)'; g.shadowBlur = 8 * g.R; g.fillStyle = '#fff'; g.beginPath(); g.roundRect(px, py, pw, ph, 10); g.fill(); g.restore(); g.save(); g.beginPath(); g.roundRect(px, py, pw, ph, 10); g.clip(); g.fillStyle = '#2f7df6'; g.fillRect(px, py, pw, 24); g.fillStyle = '#fff'; g.beginPath(); g.arc(px + 14, py + 12, 5, 0, 7); g.fill(); bars(g, px + 26, py + 9, 50, 1, 'rgba(255,255,255,0.9)');
        if (e.q > 0) { g.globalAlpha = e.on * e.q; g.fillStyle = 'rgb(232,232,238)'; g.beginPath(); g.roundRect(px + 44, py + 34, 84, 34, 9); g.fill(); bars(g, px + 52, py + 43, 50, 2, 'rgba(60,60,80,0.6)', 1, 5, 10); g.font = sans(600, 17); g.fillStyle = 'rgb(60,60,80)'; g.fillText('?', px + 110, py + 58); g.globalAlpha = e.on; }
        if (e.a > 0) { const ah = 46 + 22 * (e.cards || 0); g.fillStyle = '#2f7df6'; g.beginPath(); g.roundRect(px + 8, py + 78, 106, ah, 9); g.fill(); bars(g, px + 16, py + 88, 86, 3, 'rgba(255,255,255,0.92)', e.a, 5, 11);
          for (let k = 0; k < 3; k++) if ((e.cards || 0) > k / 3 + 0.01) { g.fillStyle = 'rgb(250,244,228)'; g.beginPath(); g.roundRect(px + 16 + k * 30, py + 124, 24, 16, 3); g.fill(); g.fillStyle = rgb(C.gold); g.beginPath(); g.arc(px + 28 + k * 30, py + 132, 4, 0, 7); g.fill(); }
          if (e.tick > 0) { g.strokeStyle = '#fff'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(px + 92, py + 132); g.lineTo(px + 98, py + 138); g.lineTo(px + 98 + 10 * e.tick, py + 138 - 12 * e.tick); g.stroke(); } }
        g.restore(); }
    else { g.fillStyle = '#2f7df6'; g.beginPath(); g.arc(lx + lw - 26, ly + lh - 26, 15, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.roundRect(lx + lw - 34, ly + lh - 33, 16, 12, 4); g.fill(); }
    g.globalAlpha = 1; }, { res: 3.4, glow: true, dynamic: true }), 0, 0, 0, 16.5);
  add(P.mid, art([700, 780, 900, 1056], (g) => { lay(g, 'M 760 1048 L 772 1010 L 828 1010 L 840 1048 Z', ST.steel, { sh: 0.36 }); lay(g, rrect(725, 790, 150, 250, 22), [44, 42, 58], { sh: 0.4, off: 3 }); }, { res: 2.4 }), 0, 0, 0, 16);
  const [qx, qy, qw, qh] = PHN;
  H.phn = add(P.mid, art([qx, qy, qx + qw, qy + qh], (g, e) => { e = e || { on: 0 }; g.fillStyle = 'rgb(18,18,30)'; g.beginPath(); g.roundRect(qx, qy, qw, qh, 12); g.fill(); if (e.on <= 0) return; g.save(); g.beginPath(); g.roundRect(qx, qy, qw, qh, 12); g.clip(); g.globalAlpha = e.on;
    const gr = g.createLinearGradient(0, qy, 0, qy + qh); gr.addColorStop(0, 'rgb(30,44,92)'); gr.addColorStop(1, 'rgb(20,24,54)'); g.fillStyle = gr; g.fillRect(qx, qy, qw, qh); const cx = qx + qw / 2;
    if (e.call > 0) { for (let k = 0; k < 3; k++) { const q = (e.ph + k / 3) % 1; g.strokeStyle = `rgba(121,180,255,${(1 - q) * 0.8 * (1 - (e.ans || 0))})`; g.lineWidth = 3; g.beginPath(); g.arc(cx, qy + 76, 22 + q * 40, 0, 7); g.stroke(); }
      g.fillStyle = e.ans ? '#2f7df6' : 'rgb(72,196,128)'; g.beginPath(); g.arc(cx, qy + 76, 24, 0, 7); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.arc(cx, qy + 84, 12, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
      if (e.ans > 0) { g.fillStyle = 'rgba(255,255,255,0.92)'; for (let k = 0; k < 11; k++) { const h = (6 + 26 * Math.abs(Math.sin(e.ph * 9 + k * 1.3)) * (0.4 + 0.6 * Math.abs(Math.sin(k * 0.9 + e.ph * 4)))) * e.ans; g.fillRect(qx + 16 + k * 9.4, qy + 150 - h / 2, 5, h); } }
      else bars(g, cx - 32, qy + 128, 64, 2, 'rgba(255,255,255,0.75)', 1, 6, 13); }
    else { bars(g, cx - 34, qy + 60, 68, 1, 'rgba(255,255,255,0.8)', 1, 12); for (let k = 0; k < 6; k++) { g.fillStyle = 'rgba(255,255,255,0.16)'; g.beginPath(); g.roundRect(qx + 16 + (k % 3) * 36, qy + 110 + (k / 3 | 0) * 38, 26, 26, 7); g.fill(); } }
    g.restore(); }, { res: 3.4, glow: true, dynamic: true }), 0, 0, 0, 16.5);
  H.mk = add(P.mid, ringMarks(92, C.gold), 800, 900, 0, 17); H.mk.visible = false; H.mkB = add(P.mid, ringMarks(92, C.blueL), 800, 900, 0, 17); H.mkB.visible = false;
  // question slips that pile up, the cards of the shop's own information, the reply that carries the shop's sign
  H.slips = Array.from({ length: 7 }, (_, k) => { const m = add(P.mid, slip(20 + k), 0, 0, 0, 18 + k * 0.1); m.visible = false; return m; });
  H.cards = [0, 1, 2].map((k) => { const m = add(P.mid, art([-34, -44, 34, 44], (g) => { lay(g, rrect(-28, -38, 56, 76, 6), ST.cream, { sh: 0.36 }); g.strokeStyle = rgb(C.plum); g.fillStyle = rgb(C.plum); g.lineWidth = 3.4; g.lineCap = 'round';
      if (k === 0) { g.beginPath(); g.arc(0, -6, 15, 0, 7); g.stroke(); g.beginPath(); g.moveTo(0, -15); g.lineTo(0, -6); g.lineTo(7, -1); g.stroke(); }
      if (k === 1) { g.beginPath(); g.moveTo(0, 10); g.bezierCurveTo(-18, -8, -12, -24, 0, -24); g.bezierCurveTo(12, -24, 18, -8, 0, 10); g.fill(); g.fillStyle = rgb(C.cream); g.beginPath(); g.arc(0, -11, 5, 0, 7); g.fill(); }
      if (k === 2) { g.beginPath(); g.moveTo(-14, -18); g.lineTo(2, -18); g.lineTo(16, -4); g.lineTo(2, 10); g.lineTo(-14, -6); g.closePath(); g.stroke(); g.beginPath(); g.arc(-6, -10, 2.6, 0, 7); g.fill(); }
      g.fillStyle = rgb(C.plum, 0.45); g.fillRect(-16, 20, 32, 5); }, { res: 3 }), 0, 0, 0, 19 + k * 0.1); return m; });
  H.reply = hinge(P.mid, 690, 950, 19, art([-104, -128, 60, 14], (g) => { lay(g, rrect(-96, -120, 140, 110, 26) + 'M 30 -40 L 54 -6 L 14 -16 Z', '#2f7df6', { sh: 0.4, off: 3, core: 0.2 }); emblem(g, -26, -65, 0.74); }, { res: 3 })); H.reply.visible = false;
  H.lab1 = word(P.mid, 'a chat on your website', 340, 730, 41, { font: '600 {s}px "Instrument Sans"', z: 30, gap: 0.022, res: 3.4, edge: 'rgba(255,255,255,0.0)' });
  H.lab2 = word(P.mid, 'AI receptionist', 800, 668, 44, { font: '600 {s}px "Instrument Sans"', z: 30, gap: 0.026, res: 3.4, edge: 'rgba(255,255,255,0.0)' });
  H.lab3 = word(P.mid, 'in your business’s name', 780, 730, 36, { font: '600 {s}px "Instrument Sans"', z: 30, gap: 0.02, res: 3.4, edge: 'rgba(255,255,255,0.0)' });
  // the lockup card, hinged on the counter
  H.lock = hinge(P.mid, 540, 1050, 40, art([-392, -474, 392, 6], (g) => { lay(g, rrect(-380, -462, 760, 462, 18), [250, 247, 240], { sh: 0.45, off: 4, core: 0 }); paintLockup(g, 0, -262, 1.1); }, { res: 2.6 })); H.lock.visible = false;
  return P;
}
