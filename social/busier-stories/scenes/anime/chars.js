// chars.js: the two founders, drawn with anime construction in "head units" (cranium radius = 100, origin at the
// cranium centre, three-quarter view facing screen right; the caller flips with scale(-1,1) to face left).
// Original, generic designs: A is tall, dark shaggy hair, hoodie. B is shorter, short chestnut hair, shirt and loose tie.
import { P, fs, union, inside, lock, limb, layer, lerp, clamp, noise1, TAU, rgba, mix, pen } from './kit.js';

export const LINE = '#2a1b30';
export const A = {
  id: 'A', skin: '#f3c9a8', skinSh: '#c48a80', skinDk: '#8f5f6c', skinHi: '#ffe8cf',
  hair: '#2b3352', hairSh: '#15182b', hairHi: '#7187bd', brow: '#1b1e33',
  iris: '#4f86cc', irisDk: '#16264f', irisLt: '#a8dcff', white: '#f4f0ea',
  cloth: '#2f7772', clothSh: '#1a4850', clothHi: '#5cae9c', cord: '#ece6d4',
  eyeH: 21, eyeTilt: .16, nearW: 23.5, farW: 15.5,
  face: 'M-72,-40 C-74,0 -72,40 -64,70 C-60,88 -52,102 -38,112 C-14,128 8,142 28,150 C38,153 50,151 58,143 C68,128 80,96 87,66 C89,54 86,40 84,28 C83,18 89,10 89,-2 C90,-30 84,-60 66,-88 L-40,-95 Z',
};
export const B = {
  id: 'B', skin: '#f6d2b3', skinSh: '#c99686', skinDk: '#966770', skinHi: '#ffecd6',
  hair: '#8f5c3a', hairSh: '#553226', hairHi: '#e0ac6c', brow: '#5a3524',
  iris: '#b26f2e', irisDk: '#472010', irisLt: '#ffcd80', white: '#f4f0ea',
  cloth: '#eeeae4', clothSh: '#b3b1cc', clothHi: '#ffffff', tie: '#3d3c6c', tieSh: '#27264c',
  eyeH: 25, eyeTilt: .02, nearW: 23, farW: 15.5,
  face: 'M-72,-40 C-74,0 -73,40 -66,70 C-62,90 -52,106 -34,117 C-12,130 10,140 28,144 C40,146 52,143 59,135 C70,120 82,94 88,66 C90,54 86,40 84,28 C83,18 89,10 89,-2 C90,-30 84,-60 66,-88 L-40,-95 Z',
};
const st = (g, p, w, col = LINE, a = 1) => { g.save(); g.globalAlpha *= a; g.strokeStyle = col; g.lineWidth = w * pen.k; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(p); g.restore(); };

// ---------- hair ----------
function hairPaths(ch, t, wind = 1, drop = 0) {
  const s = (k, amp = 1) => (noise1(t * 1.1 + k * 7.7, k) * 3.0 + Math.sin(t * 2.3 + k * 1.9) * 1.5) * amp * wind;
  const d = drop;
  if (ch.id === 'A') {
    return {
      back: [
        P(`M86,-56 C84,-112 32,-138 -20,-136 C-82,-134 -124,-90 -124,-28 C-124,10 -118,44 -108,70 L${-116 + s(1)},94 L-98,78 L${-94 + s(2)},106 L-80,82 L${-70 + s(3)},102 L-58,74 C-62,40 -70,0 -62,-40 Z`),
        lock([-88, -108], [-58, -128], [-96 + s(4), -134], .25), lock([-123, -44], [-121, -76], [-136 + s(5), -52], .12), lock([-110, -80], [-98, -100], [-122 + s(6), -98], .12),
      ],
      front: [
        P('M-93,-50 C-99,-98 -52,-139 0,-137 C52,-135 95,-102 94,-48 L62,-58 L-62,-58 Z'),
        lock([-93, -74], [-68, -106], [-94 + s(7) * .5, 6 + d], .10),
        lock([-74, -100], [-40, -118], [-80 + s(8) * .6, 34 + d], .16),
        lock([-50, -116], [-20, -120], [-56 + s(9), 4 + d * 1.2], .18),
        lock([-32, -120], [4, -122], [-12 + s(10), 13 + d * 1.5], -.14),
        lock([-6, -122], [32, -118], [28 + s(11), 5 + d * 1.5], -.16),
        lock([24, -118], [58, -106], [58 + s(12), 9 + d * 1.3], -.16),
        lock([50, -110], [82, -86], [88 + s(13), 4 + d], -.12),
        lock([72, -94], [94, -56], [97 + s(14) * .5, -8 + d * .6], -.10),
      ],
      strands: [P('M-36,-116 C-52,-80 -58,-40 -56,-14'), P('M-20,-118 C-18,-80 -14,-40 -12,-6'), P('M14,-118 C24,-84 28,-44 28,-14'), P('M42,-110 C54,-80 58,-44 58,-14'), P('M-62,-104 C-76,-64 -80,-20 -80,10')],
      hiY: (x) => -100 + x * x / 230,
    };
  }
  return {
    back: [P(`M88,-52 C86,-108 36,-134 -16,-132 C-78,-130 -119,-88 -117,-28 C-116,6 -108,36 -98,56 L${-92 + s(8) * .3},70 L-84,54 L${-76 + s(9) * .3},66 L-66,50 C-64,26 -70,-6 -62,-40 Z`)],
    front: [
      P('M-91,-44 C-101,-98 -52,-137 0,-135 C54,-133 97,-98 94,-46 L74,-54 L-64,-56 Z'),
      lock([-70, -100], [-26, -124], [-2 + s(1), -30 + d], -.3),
      lock([-36, -118], [20, -128], [40 + s(2), -34 + d], -.28),
      lock([6, -126], [54, -116], [72 + s(3), -30 + d], -.26),
      lock([42, -118], [86, -84], [93 + s(4) * .6, -18 + d], -.14),
      lock([-92, -58], [-60, -98], [-72 + s(5) * .4, -6 + d], .12),
      lock([-93, -40], [-78, -66], [-80, 22 + d * .5], .05),
      lock([-56, -120], [-28, -131], [-52 + s(6), -143], .3),
    ],
    strands: [P('M-34,-114 C-22,-90 -14,-64 -12,-40'), P('M0,-122 C16,-98 26,-70 30,-44'), P('M34,-118 C50,-96 58,-68 62,-42'), P('M-60,-96 C-70,-70 -72,-40 -72,-18')],
    hiY: (x) => -102 + x * x / 250,
  };
}
function hairHi(g, ch, hp) { // thin jagged highlight ring following the dome, broken where locks overlap
  g.fillStyle = ch.hairHi; const seg = (a, b) => { g.beginPath(); const xs = []; for (let x = a; x <= b; x += 6) xs.push(x);
    xs.forEach((x, i) => { const y = hp.hiY(x) + (i % 2 ? -3.5 : 1.5); i ? g.lineTo(x, y) : g.moveTo(x, y + 4); });
    for (let i = xs.length - 1; i >= 0; i--) { const x = xs[i]; g.lineTo(x + 2, hp.hiY(x) + 7 + (i % 2 ? 5 : -1) + (i % 3 === 0 ? 4 : 0)); } g.closePath(); g.fill(); };
  seg(-80, -46); seg(-38, 14); seg(22, 58); seg(66, 84);
}

// ---------- eye ----------
function eye(g, ch, cx, cy, hw, o) {
  const H = ch.eyeH, op = o.open, s = o.side, X = (u) => cx + s * u * hw, k = pen.k;
  const tilt = ch.eyeTilt * H, yi = cy + .20 * H, yo = cy - .02 * H - tilt;
  const top = cy - .66 * H * op, bot = cy + .52 * H * op;
  g.lineCap = 'round'; g.lineJoin = 'round';
  if (op < .14) { // closed: a heavy lash line that sags, plus lashes
    const sag = o.tight ? -.08 : .3;
    st(g, P(`M${X(-1)},${yi} Q${X(0)},${cy + sag * H * 1.5} ${X(1.04)},${yo + .2 * H}`), 3.2);
    st(g, P(`M${X(.96)},${yo + .2 * H} L${X(1.22)},${yo + .34 * H} M${X(.6)},${cy + sag * H * 1.0} L${X(.72)},${cy + sag * H + .3 * H}`), 1.5);
    if (o.tight) st(g, P(`M${X(-.95)},${yi - 4} L${X(-.5)},${yi - 8} M${X(1.0)},${yo + 2} L${X(1.32)},${yo - 3} M${X(-.3)},${cy + 6} L${X(.3)},${cy + 7}`), 1.3);
    return;
  }
  const upC = `C${X(-.74)},${lerp(yi, top, .98)} ${X(.2)},${top - .12 * H * op} ${X(1.03)},${yo}`;
  const open = P(`M${X(-1)},${yi} ${upC} C${X(.92)},${lerp(yo, bot, .9)} ${X(.34)},${bot + .06 * H * op} ${X(-.42)},${bot} C${X(-.8)},${lerp(bot, yi, .4)} ${X(-.96)},${lerp(bot, yi, .8)} ${X(-1)},${yi} Z`);
  const upLine = P(`M${X(-1)},${yi} ${upC}`);
  const ir = H * .62 * (o.irisScale || 1), icx = cx + (o.look?.[0] || 0) * hw * .40 + (o.far ? -1.5 : 0), icy = cy - .05 * H + (o.look?.[1] || 0) * H * .26;
  const rx = ir * (o.far ? .76 : .9), ry = ir;
  inside(g, open, () => {
    g.fillStyle = ch.white; g.fillRect(cx - hw * 2, cy - H * 2, hw * 4, H * 4);
    st(g, upLine, H * .36 / k, 'rgba(92,80,140,.45)'); // lid shadow on the white
    const gr = g.createLinearGradient(0, icy - ry, 0, icy + ry); gr.addColorStop(0, ch.irisDk); gr.addColorStop(.45, ch.iris); gr.addColorStop(1, ch.irisLt);
    g.fillStyle = gr; g.beginPath(); g.ellipse(icx, icy, rx, ry, 0, 0, TAU); g.fill();
    if (o.detail) { g.save(); g.beginPath(); g.ellipse(icx, icy, rx, ry, 0, 0, TAU); g.clip(); g.strokeStyle = rgba(ch.irisDk, .5); g.lineWidth = ir * .03;
      for (let q = 0; q < 52; q++) { const a = q / 52 * TAU + (q % 3) * .04, r0 = .36 + (q % 4) * .05; g.beginPath(); g.moveTo(icx + Math.cos(a) * rx * r0, icy + Math.sin(a) * ry * r0); g.lineTo(icx + Math.cos(a) * rx * .97, icy + Math.sin(a) * ry * .97); g.stroke(); } g.restore(); }
    g.strokeStyle = mix(ch.irisDk, '#06060e', .4); g.lineWidth = Math.max(1.2 * k, ir * .11); g.beginPath(); g.ellipse(icx, icy, rx, ry, 0, 0, TAU); g.stroke();
    g.fillStyle = rgba(ch.irisLt, .5); g.beginPath(); g.ellipse(icx, icy + ry * .56, rx * .5, ry * .26, 0, 0, TAU); g.fill();
    const pr = ir * .42 * (o.pupil ?? 1); g.fillStyle = mix(ch.irisDk, '#05050c', .75); g.beginPath(); g.ellipse(icx, icy, pr * (o.far ? .8 : .92), pr, 0, 0, TAU); g.fill();
    st(g, upLine, H * .34 / k, 'rgba(12,8,36,.55)'); // lid shadow over the top of the iris
    const tr = o.tremble || 0, tt = o.tt || 0, jx = Math.sin(tt * 61) * tr * ir * .06, jy = Math.cos(tt * 47) * tr * ir * .06, hs = 1 + tr * .14 * Math.sin(tt * 53);
    g.fillStyle = '#fff'; g.save(); g.translate(icx - rx * .36 + jx, icy - ry * .36 + jy); g.rotate(-.5); g.beginPath(); g.ellipse(0, 0, ir * .26 * hs, ir * .17 * hs, 0, 0, TAU); g.fill(); g.restore();
    g.beginPath(); g.arc(icx + rx * .42 - jx, icy + ry * .42 - jy, ir * .09 * hs, 0, TAU); g.fill();
    if (o.spark) { g.globalAlpha = o.spark; g.beginPath(); g.arc(icx + rx * .08, icy - ry * .6, ir * .07, 0, TAU); g.fill(); g.beginPath(); g.arc(icx - rx * .5, icy + ry * .3, ir * .05, 0, TAU); g.fill(); g.globalAlpha = 1; }
  });
  // upper lash: a tapered wedge, heavier at the outer corner, with a flick
  const th = H * .22;
  fs(g, P(`M${X(-1.06)},${yi + 1} ${upC} L${X(1.26)},${yo - .2 * H} C${X(.5)},${top - .12 * H * op - th * 1.5} ${X(-.6)},${lerp(yi, top, .98) - th * 1.0} ${X(-1.06)},${yi - .1 * H} Z`), LINE);
  st(g, P(`M${X(1.0)},${yo + 1} C${X(.92)},${lerp(yo, bot, .9)} ${X(.5)},${bot + .05 * H * op} ${X(.0)},${bot + .02 * H}`), 1.4); // lower lid, outer half
  st(g, P(`M${X(-.72)},${top - .2 * H} Q${X(.2)},${top - .5 * H} ${X(.98)},${yo - .42 * H}`), 1.1, LINE, .5); // crease
  if (o.tired) st(g, P(`M${X(-.7)},${bot + .34 * H} Q${X(.1)},${bot + .52 * H} ${X(.8)},${bot + .3 * H}`), 1.1, ch.skinDk, .7 * o.tired);
  if (o.detail) for (const u of [.78, .56, .34]) st(g, P(`M${X(u)},${bot + .05 * H * (1 - u)} L${X(u + .07)},${bot + .2 * H}`), 1.2);
}
function brow(g, ch, x0, y0, x1, y1, th, arch) { // inner end (x0,y0) to outer (x1,y1)
  const mx = lerp(x0, x1, .55), my = lerp(y0, y1, .55);
  fs(g, P(`M${x0},${y0 + th * .5} Q${mx},${my - arch + th * .2} ${x1},${y1} Q${mx},${my - arch - th * .9} ${x0},${y0 - th * .5} Z`), ch.brow);
}
function mouth(g, ch, mx, my, m) {
  const w = m.w ?? 14, wl = w, wr = w * .72, c = m.curve ?? 0, op = m.open ?? 0;
  if (m.type === 'grit') {
    const sh = P(`M${mx - wl},${my} Q${mx},${my - 3 - op * 2} ${mx + wr},${my - 1} Q${mx + wr * .7},${my + 8 + op * 6} ${mx},${my + 9 + op * 6} Q${mx - wl * .8},${my + 8 + op * 6} ${mx - wl},${my} Z`);
    fs(g, sh, '#efe9e3', LINE, 1.8); inside(g, sh, () => { const q = new Path2D(); q.moveTo(mx - wl, my + 3.5 + op * 2); q.quadraticCurveTo(mx, my + 4.5 + op * 3, mx + wr, my + 2.5 + op * 2);
      for (let j = -2; j <= 2; j++) { q.moveTo(mx + j * w * .3, my - 4); q.lineTo(mx + j * w * .3, my + 14 + op * 6); } st(g, q, 1.1, LINE, .8); });
  } else if (m.type === 'open') {
    const ry = 4 + op * 11, sh = P(`M${mx - wl * .62},${my} Q${mx},${my - ry * .7} ${mx + wr * .62},${my} Q${mx + wr * .5},${my + ry * 1.5} ${mx},${my + ry * 1.5} Q${mx - wl * .5},${my + ry * 1.5} ${mx - wl * .62},${my} Z`);
    fs(g, sh, '#5c1f30'); inside(g, sh, () => { g.fillStyle = '#d0626a'; g.beginPath(); g.ellipse(mx, my + ry * 1.5, wl * .4, ry * .55, 0, 0, TAU); g.fill(); g.fillStyle = '#f4efe9'; g.fillRect(mx - w, my - ry, w * 2, ry * .72); });
    fs(g, sh, null, LINE, 1.8);
  } else if (m.type === 'grin') {
    const dp = 8 + op * 19, sh = P(`M${mx - wl},${my - 3 - c * 3} Q${mx},${my + 3} ${mx + wr},${my - 5 - c * 3} Q${mx + wr * .75},${my + dp} ${mx + 1},${my + dp + 2} Q${mx - wl * .78},${my + dp} ${mx - wl},${my - 3 - c * 3} Z`);
    fs(g, sh, '#5c1f30'); inside(g, sh, () => { g.fillStyle = '#d8686c'; g.beginPath(); g.ellipse(mx - 1, my + dp + 3, wl * .5, dp * .42, 0, 0, TAU); g.fill();
      g.fillStyle = '#f6f1eb'; g.beginPath(); g.moveTo(mx - w, my - 12); g.lineTo(mx + w, my - 12); g.lineTo(mx + w, my + 1 + op * 3); g.quadraticCurveTo(mx, my + 7 + op * 4, mx - w, my + 2 + op * 3); g.closePath(); g.fill(); });
    fs(g, sh, null, LINE, 1.9);
    st(g, P(`M${mx - wl - 3},${my - 7 - c * 3} L${mx - wl + 1},${my - 2 - c * 3}`), 1.3);
  } else { // line: neutral, frown (curve < 0), smile (curve > 0)
    st(g, P(`M${mx - wl},${my - c * 5} Q${mx + 1},${my + c * 7 + 1} ${mx + wr},${my - c * 5 - 1}`), 2);
    st(g, P(`M${mx - 4},${my + 8} Q${mx + 1},${my + 10} ${mx + 6},${my + 8}`), 1.2, LINE, .45);
  }
}

// ---------- head ----------
// o: pitch (-1 up .. 1 down), turn (small feature slide), look [x,y], open (number or [near, far]), pupil, irisScale,
//    brow {raise, inner (inner end lift: + sad, - angry), outer}, mouth {type, w, curve, open}, t (time for hair), wind,
//    shadowEyes (0..1 the eyes sink into shadow under the fringe), tight, tremble, spark, detail, tired,
//    sweat (0..1), blush, rims (rim lights for the hair layers)
export function head(g, ch, o = {}) {
  const p = o.pitch || 0, fy = 13 * p, tx = (o.turn || 0) * 6, t = o.t || 0;
  const hp = hairPaths(ch, t, o.wind ?? 1, Math.max(0, p) * 9 + (o.hairDrop || 0));
  const openN = Array.isArray(o.open) ? o.open[0] : (o.open ?? 1), openF = Array.isArray(o.open) ? o.open[1] : (o.open ?? 1);
  const face = new Path2D(); face.addPath(P(ch.face), new DOMMatrix().translate(0, p > 0 ? 3 * p : 0).scale(1, 1 - .05 * Math.max(0, p)));
  // back hair
  layer(g, (h) => { union(h, hp.back, ch.hair, LINE, 2); }, { atop: (h) => { const gr = h.createLinearGradient(0, -40, 0, 100); gr.addColorStop(0, rgba(ch.hairSh, 0)); gr.addColorStop(1, rgba(ch.hairSh, 1)); h.fillStyle = gr; h.fillRect(-180, -160, 360, 320); }, rims: o.rims });
  // under-jaw plane when the chin lifts
  if (p < 0) { const uj = new Path2D(); uj.addPath(P(ch.face), new DOMMatrix().translate(4 * p, -9 * p)); fs(g, uj, ch.skinSh, LINE, 2); }
  // face
  fs(g, face, ch.skin, LINE, 2.1);
  inside(g, face, () => {
    g.fillStyle = ch.skinSh;
    g.fill(P('M-100,-80 L-46,-70 C-54,-10 -52,44 -40,82 C-30,104 -12,122 6,138 L-40,170 L-110,110 Z')); // side plane
    for (const b of hp.front.slice(1)) { const q = new Path2D(); q.addPath(b, new DOMMatrix().translate(4, 9)); g.fill(q); } // fringe shadow
    g.fill(P(`M${58 + tx},${70 + fy} L${51 + tx},${88 + fy} L${62 + tx},${88 + fy} Z`)); // nose shadow
    g.fill(P(`M${26 + tx},${127 + fy} Q${40 + tx},${134 + fy} ${52 + tx},${126 + fy} Q${40 + tx},${130 + fy} ${26 + tx},${127 + fy} Z`)); // under lip
    if (o.blush) { g.fillStyle = rgba('#e8756a', .2 * o.blush); g.beginPath(); g.ellipse(-22 + tx, 68 + fy, 20, 9, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(70 + tx, 66 + fy, 11, 8, 0, 0, TAU); g.fill(); }
  });
  // ear
  fs(g, P('M-62,6 C-84,-6 -99,20 -93,46 C-89,66 -75,76 -64,64 Z'), ch.skinSh, LINE, 2);
  st(g, P('M-70,18 C-82,16 -88,30 -83,46 M-78,34 C-74,38 -74,46 -78,52'), 1.3, LINE, .75);
  // features
  const ex = -12 + tx, ey = 32 + fy, fx = 60 + tx * .8, fyy = 31 + fy;
  const eo = { look: o.look, pupil: o.pupil, irisScale: o.irisScale, tremble: o.tremble, tt: o.tt, spark: o.spark, detail: o.detail, tight: o.tight, tired: o.tired };
  const sE = o.shadowEyes || 0;
  if (sE < .98) { eye(g, ch, ex, ey, ch.nearW, { ...eo, open: openN, side: -1 }); eye(g, ch, fx, fyy, ch.farW, { ...eo, open: openF, side: 1, far: true }); }
  // nose: a short bridge on the far side, the tip and the underside
  st(g, P(`M${62 + tx},${66 + fy} C${64 + tx},${72 + fy} ${66 + tx},${77 + fy} ${68 + tx},${82 + fy} L${58 + tx},${88 + fy}`), 1.8);
  st(g, P(`M${50 + tx},${88 + fy} Q${52 + tx},${91 + fy} ${55 + tx},${89 + fy}`), 1.2, LINE, .7);
  mouth(g, ch, 40 + tx, 114 + fy * .8, o.mouth || { type: 'line' });
  // the shadow that swallows the eyes (defeat): hard edged, from the fringe to the nose bridge
  if (sE > 0) inside(g, face, () => { g.fillStyle = rgba(mix(ch.skinDk, '#2a2050', .55), sE); g.fill(P(`M-110,-100 L110,-100 L110,${50 + fy} C70,${56 + fy} 40,${52 + fy} 10,${58 + fy} C-20,${62 + fy} -50,${56 + fy} -110,${62 + fy} Z`)); });
  // brows
  const br = o.brow || {}, rz = br.raise || 0, inr = br.inner || 0, ou = br.outer || 0;
  const brows = (gg) => { brow(gg, ch, 14 + tx, 15 + fy - rz - inr, -42 + tx, 8 + fy - rz - ou, 5.6, 4 + rz * .2); brow(gg, ch, 43 + tx, 15 + fy - rz - inr, 80 + tx, 11 + fy - rz - ou, 4.8, 3.5 + rz * .2); };
  if (sE < .98) brows(g);
  // front hair with highlight ring, strand lines and a core shadow
  layer(g, (h) => { union(h, hp.front, ch.hair, LINE, 2); },
    { atop: (h) => { const gr = h.createLinearGradient(0, -140, 0, 30); gr.addColorStop(0, rgba(ch.hairHi, .22)); gr.addColorStop(.4, rgba(ch.hairHi, 0)); gr.addColorStop(.55, rgba(ch.hairSh, 0)); gr.addColorStop(1, rgba(ch.hairSh, .75)); h.fillStyle = gr; h.fillRect(-180, -180, 360, 360);
      hairHi(h, ch, hp); for (const s of hp.strands) st(h, s, 1.3, ch.hairSh, .9); },
      shade: [{ dx: 4 * (o.px || 1), dy: -6 * (o.px || 1), color: ch.hairSh, a: .85 }], rims: o.rims });
  if (sE < .98) { g.save(); g.globalAlpha = .35; brows(g); g.restore(); }
  // sweat drop on the near temple
  if (o.sweat) { const sy = -6 + o.sweat * 46; g.save(); g.globalAlpha = Math.min(1, o.sweat * 4) * (o.sweat > .9 ? (1 - o.sweat) * 10 : 1);
    fs(g, P(`M-52,${sy - 12} C-60,${sy} -58,${sy + 9} -52,${sy + 9} C-46,${sy + 9} -44,${sy} -52,${sy - 12} Z`), '#d6f0ff', rgba(LINE, .8), 1.2); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(-54, sy + 3, 1.6, 3, .3, 0, TAU); g.fill(); g.restore(); }
}

// ---------- hands (head units, origin at the wrist, fingers toward -y; thumb on +x) ----------
export function fist(g, ch, o = {}) { // back of a fist: knuckles up, thumb folded across the front
  const body = P('M-33,8 C-41,-22 -44,-52 -37,-70 Q-30,-84 -19,-76 Q-9,-88 2,-78 Q13,-88 23,-77 Q33,-82 37,-68 C45,-50 41,-20 33,8 Z');
  fs(g, body, ch.skin, LINE, 2);
  inside(g, body, () => { g.fillStyle = ch.skinSh; g.fill(P('M-50,20 L-48,-90 L-24,-80 C-30,-44 -28,-10 -20,20 Z')); g.fill(P('M-40,-6 C-10,-14 20,-12 40,-4 L40,20 L-40,20 Z')); });
  st(g, P('M-19,-76 C-21,-64 -21,-56 -19,-48 M2,-78 C0,-66 0,-58 2,-50 M23,-77 C21,-66 21,-58 23,-50'), 1.4);
  st(g, P('M-32,-46 C-10,-40 16,-40 36,-46'), 1.3, LINE, .7);
  if (o.thumb !== false) { const th = P('M37,-30 C47,-46 41,-62 28,-58 C12,-54 -4,-46 -14,-36 C-17,-26 -8,-21 4,-25 C14,-29 27,-28 37,-30 Z'); fs(g, th, ch.skin, LINE, 1.9); st(g, P('M-10,-33 C-6,-30 -4,-28 -4,-25'), 1.1, LINE, .7); }
}
export function openHand(g, ch, o = {}) { // open hand: spread s (0..1), curl c (0..1), thumb angle ta
  const s = o.spread ?? .5, c = o.curl ?? 0, parts = [P('M-30,6 C-36,-20 -44,-50 -40,-86 L38,-88 C44,-60 40,-24 30,6 Z')];
  const fx = [-30, -10, 10, 29], fl = [56, 72, 78, 70], seams = new Path2D();
  fx.forEach((x, i) => { const a = (-.34 + i * .2) * s * 1.5 - .02, L = fl[i], a2 = a + c * 1.5 * (i < 2 ? -1 : -1) * 0 + c * .0;
    const mx = x + Math.sin(a) * L * .52, my = -86 - Math.cos(a) * L * .52, k2 = 1 - c * .75, ex = mx + Math.sin(a + c * .5) * L * .48 * k2, ey = my - Math.cos(a + c * .5) * L * .48 * k2;
    parts.push(limb(x, -84, 10.5, mx, my, 9.2), limb(mx, my, 9.2, ex, ey, 7.6)); if (i) { seams.moveTo(x - 10, -86); seams.lineTo(x - 10.5, -74); } });
  const ta = o.ta ?? (1.0 + s * .3), tx = 34 + Math.sin(ta) * 40, ty = -34 - Math.cos(ta) * 40;
  parts.push(limb(30, -30, 15, tx, ty, 10.5), limb(tx, ty, 10.5, tx + Math.sin(ta - .35) * 30, ty - Math.cos(ta - .35) * 30, 8.6));
  union(g, parts, ch.skin, LINE, 2); st(g, seams, 1.2, LINE, .7);
}

// ---------- bodies (head units, origin = cranium centre of an upright head) ----------
function neck(g, ch, hx = 0, hy = 0) {
  const n = P(`M${-50 + hx},${76 + hy} C${-52 + hx * .5},130 -54,170 -58,214 L30,220 C24,196 20,170 ${22 + hx},${130 + hy} Z`);
  fs(g, n, ch.skin, LINE, 2.1);
  inside(g, n, () => { g.fillStyle = ch.skinSh; g.fill(P(`M${-80 + hx},${60 + hy} L${60 + hx},${124 + hy} C${40 + hx},${166 + hy} ${-10 + hx},${182 + hy} ${-70 + hx},${156 + hy} Z`)); g.fill(P('M-80,90 L-44,90 C-42,150 -44,190 -48,240 L-90,240 Z')); });
  st(g, P(`M${-6 + hx * .6},${168 + hy * .5} C-10,184 -14,196 -20,208`), 1.2, LINE, .5);
}
// hoodie bust. o: t, wind, slump (0..1), hx/hy (head offset so the neck follows)
export function hoodie(g, ch, o = {}) {
  const t = o.t || 0, w = o.wind ?? 1, drop = (o.slump || 0) * 22, sw = (q) => (Math.sin(t * 1.7 + q * 2.1) * 5 + noise1(t * .9 + q * 3, q + 20) * 4) * w;
  const C = ch.cloth, S = ch.clothSh, Hi = ch.clothHi;
  if (o.arms) arm(g, ch, [142, 276 + drop], [152, 450 + drop], [150, 640 + drop], { r0: 38, r1: 33, r2: 30 });
  fs(g, P(`M-104,${150 + drop * .4} C-134,160 -136,200 -108,216 L62,222 C92,208 92,172 64,158 C30,178 -50,178 -104,${150 + drop * .4} Z`), S, LINE, 2.2); // hood resting behind the neck
  neck(g, ch, o.hx || 0, o.hy || 0);
  const body = P(`M-66,196 C-112,${204 + drop * .5} -180,${222 + drop} -204,${264 + drop} C-226,${324 + drop} -230,460 -226,820 L180,820 C182,460 180,${324 + drop} 162,${264 + drop} C144,${228 + drop} 98,${210 + drop * .5} 36,204 C10,238 -36,238 -66,196 Z`);
  fs(g, body, C, LINE, 2.3);
  inside(g, body, () => {
    g.fillStyle = S;
    g.fill(P(`M-240,${264 + drop} C-188,${300 + drop} -168,420 -172,820 L-240,820 Z`));
    g.fill(P(`M-62,204 C-36,250 6,252 36,210 C34,280 10,306 -16,312 C-44,300 -62,262 -62,204 Z`));
    g.fillStyle = Hi; g.globalAlpha = .5; g.fill(P(`M-112,${222 + drop} C-80,${210 + drop * .5} -70,${218} -92,${244 + drop} C-126,${252 + drop} -156,${262 + drop} -186,${282 + drop} C-166,${246 + drop} -140,${232 + drop} -112,${222 + drop} Z`)); g.globalAlpha = 1;
  });
  fs(g, P('M-74,186 C-56,228 -24,246 -12,248 C8,242 34,226 44,196 C52,212 46,246 18,270 C0,282 -28,282 -48,266 C-70,248 -80,214 -74,186 Z'), mix(C, Hi, .22), LINE, 2.1); // hood opening
  st(g, P(`M-150,${300 + drop} C-134,${350 + drop} -134,410 -144,470 M108,${300 + drop} C98,${350 + drop} 102,400 110,450 M-36,330 C-28,380 -32,430 -40,480`), 1.4, LINE, .5);
  if (o.arms) arm(g, ch, [-178, 284 + drop], [-194, 460 + drop], [-192, 660 + drop], { r0: 44, r1: 37, r2: 33, shSide: -1 });
  for (const [x0, q] of [[-36, 1], [8, 2]]) { // drawstrings swaying in the draft
    const y0 = 270, L = 104 + q * 10, ex = x0 + sw(q) * 1.6, ey = y0 + L, c = P(`M${x0},${y0} C${x0 + sw(q) * .2},${y0 + L * .4} ${ex - sw(q + 5) * .6},${y0 + L * .7} ${ex},${ey}`);
    st(g, c, 6.4 / pen.k); st(g, c, 3.2 / pen.k, ch.cord);
    fs(g, limb(ex, ey, 3.6, ex + sw(q) * .12, ey + 15, 3.6), '#cfc8b4', LINE, 1.5);
  }
}
// shirt and loose tie bust
export function shirt(g, ch, o = {}) {
  const t = o.t || 0, w = o.wind ?? 1, drop = (o.slump || 0) * 20, sw = (q) => (Math.sin(t * 1.5 + q * 2.3) * 4 + noise1(t * .8 + q * 3, q + 40) * 3) * w;
  const C = ch.cloth, S = ch.clothSh;
  if (o.arms) arm(g, ch, [124, 276 + drop], [134, 450 + drop], [132, 640 + drop], { r0: 34, r1: 29, r2: 26 });
  neck(g, ch, o.hx || 0, o.hy || 0);
  const body = P(`M-60,200 C-104,${208 + drop * .5} -162,${224 + drop} -184,${264 + drop} C-204,${322 + drop} -208,460 -206,820 L160,820 C162,460 160,${322 + drop} 144,${264 + drop} C128,${230 + drop} 90,${214 + drop * .5} 34,206 L-12,252 Z`);
  fs(g, body, C, LINE, 2.3);
  inside(g, body, () => {
    g.fillStyle = S;
    g.fill(P(`M-220,${264 + drop} C-170,${300 + drop} -152,420 -156,820 L-220,820 Z`));
    g.fill(P('M-58,204 L-12,256 L34,208 C38,250 26,286 8,312 L-36,312 C-54,284 -62,246 -58,204 Z'));
  });
  const kx = -12 + sw(1) * .2, ky = 282, bx = -18 + sw(1), by = 540; // tie: loosened knot below the open collar
  const blade = P(`M${kx - 10},${ky + 20} L${kx + 10},${ky + 20} L${bx + 22},${by - 24} L${bx},${by} L${bx - 22},${by - 24} Z`);
  fs(g, blade, ch.tie, LINE, 1.9); inside(g, blade, () => { g.fillStyle = ch.tieSh; g.fill(P(`M${kx - 14},${ky + 20} L${kx},${ky + 20} L${bx},${by} L${bx - 30},${by - 24} Z`)); });
  fs(g, P(`M${kx - 14},${ky - 8} L${kx + 14},${ky - 8} L${kx + 10},${ky + 20} L${kx - 10},${ky + 20} Z`), ch.tie, LINE, 1.9);
  fs(g, P('M-58,178 C-64,200 -70,222 -76,242 L-24,268 L-12,236 C-32,224 -48,206 -58,178 Z'), C, LINE, 2.1);
  fs(g, P('M30,190 C38,208 44,228 48,242 L0,268 L-12,236 C8,228 20,212 30,190 Z'), mix(C, S, .35), LINE, 2.1);
  st(g, P(`M-134,${300 + drop} C-120,${350 + drop} -122,410 -130,470 M96,${300 + drop} C88,${350 + drop} 92,400 98,450 M-12,318 L-16,820`), 1.4, LINE, .45);
  fs(g, P(`M40,${352 + drop} L96,${350 + drop} L94,${408 + drop} L68,${420 + drop} L42,${410 + drop} Z`), null, rgba(LINE, .5), 1.4); // chest pocket
  if (o.arms) arm(g, ch, [-160, 284 + drop], [-174, 460 + drop], [-172, 660 + drop], { r0: 40, r1: 34, r2: 30, shSide: -1 });
}
// sleeve arm: shoulder s -> elbow e -> wrist w. Radii in head units.
export function arm(g, ch, s, e, w, o = {}) {
  const r0 = o.r0 || 40, r1 = o.r1 || 32, r2 = o.r2 || 25, C = o.color || ch.cloth, S = o.shade || ch.clothSh;
  const up = limb(s[0], s[1], r0, e[0], e[1], r1), fo = limb(e[0], e[1], r1, w[0], w[1], r2);
  if (o.fore) { fs(g, fo, o.fore, LINE, 2.2); fs(g, up, C, LINE, 2.2); } else union(g, [up, fo], C, LINE, 2.2);
  const sh = (a, b, ra, rb) => { const an = Math.atan2(b[1] - a[1], b[0] - a[0]), nx = -Math.sin(an), ny = Math.cos(an), q = o.shSide || 1; return limb(a[0] + nx * ra * .5 * q, a[1] + ny * ra * .5 * q, ra * .62, b[0] + nx * rb * .5 * q, b[1] + ny * rb * .5 * q, rb * .62); };
  inside(g, up, () => fs(g, sh(s, e, r0, r1), S)); inside(g, fo, () => fs(g, sh(e, w, r1, r2), o.fore ? (o.foreSh || S) : S));
  if (o.fore) { const a2 = Math.atan2(e[1] - s[1], e[0] - s[0]); g.save(); g.translate(e[0], e[1]); g.rotate(a2); fs(g, P(`M-16,${-r1 - 3} L8,${-r1 - 4} L8,${r1 + 4} L-16,${r1 + 3} Z`), C, LINE, 2); g.restore(); }
  const an = Math.atan2(w[1] - e[1], w[0] - e[0]);
  st(g, P(`M${e[0] - Math.sin(an) * r1 * .7},${e[1] + Math.cos(an) * r1 * .7} L${e[0] + Math.cos(an) * r1 * .5},${e[1] + Math.sin(an) * r1 * .5}`), 1.3, LINE, .55);
  if (o.cuff) { g.save(); g.translate(w[0] - Math.cos(an) * 4, w[1] - Math.sin(an) * 4); g.rotate(an); fs(g, P(`M-9,${-r2 - 3} L9,${-r2 - 2} L9,${r2 + 2} L-9,${r2 + 3} Z`), o.cuff, LINE, 1.9); g.restore(); }
}
