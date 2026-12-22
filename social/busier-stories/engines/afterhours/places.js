// places.js: the illustrated world. Every place draws itself as depth layers through P.layer(z, fn):
// z near 0 is far away (sky, barely moves), z = 1 is the focal plane, z > 1 is foreground (moves most).
// The engine sorts the layers with the cast by z and applies the parallax camera to each one.
// Every place reads P.tod (0 night, 0.5 dawn or dusk, 1 day), P.set (its parameters) and P.S (events, time).
import {
  c, TAU, clamp, lerp, mix, rgba, shade, rr, fillRR, poly, circle, ellipse, line, vgrad, softShadow, glow, beam,
  text, tw, bars, rng, noise1, wob, spring, E, P as prog, FONT,
} from './core.js';
import { trunk, fridge, tableplace, shoot, barbershop, stage, pins, buriedDrive, carDoor, cello } from './january.js';

// colour by time of day: night, dawn, day
export function tc(n, d, y, tod) {
  if (tod <= 0.5) return mix(n, d, tod * 2);
  return mix(d, y, (tod - 0.5) * 2);
}

// ------------------------------------------------------------------ shared scenery
export function sky(P, o = {}) {
  const tod = P.tod, t = P.t;
  P.layer(0.04, () => {
    c.fillStyle = vgrad(-200, 1500, [tc('#0b1430', '#3b3a6b', '#7fc0e6', tod), tc('#1f2d57', '#e88d7a', '#bfe2f2', tod), tc('#2f3f6e', '#ffc98e', '#f7ecd4', tod)]);
    c.fillRect(-600, -400, 2300, 2700);
    const night = 1 - clamp(tod * 2.2);
    if (night > 0) {
      const r = rng(5);
      for (let i = 0; i < 70; i++) {
        const x = r() * 2200 - 560, y = r() * 1100 - 200, s = 1.2 + r() * 2.4;
        const tw2 = 0.55 + 0.45 * Math.sin(t * (0.8 + r() * 2) + i);
        circle(x, y, s, rgba('#fff6e0', night * tw2 * 0.85));
      }
      const mx = o.moonX ?? 820, my = o.moonY ?? 300;
      glow(mx, my, 260, '#bcd2ff', 0.18 * night);
      circle(mx, my, 54, rgba('#f4ecd6', night));
      circle(mx + 20, my - 12, 46, rgba(tc('#0b1430', '#3b3a6b', '#7fc0e6', tod), night * 0.0));
      circle(mx - 14, my + 10, 9, rgba('#d9d0b8', night * 0.8)); circle(mx + 16, my - 16, 6, rgba('#d9d0b8', night * 0.8));
    }
    if (tod > 0.3) {
      const k = clamp((tod - 0.3) / 0.7);
      const sx = o.sunX ?? 300, sy = lerp(1200, o.sunY ?? 380, E.out(k));
      glow(sx, sy, 520, '#ffd58a', 0.45 * k);
      circle(sx, sy, 62, rgba('#fff1c4', k));
    }
    if (tod > 0.45) {
      const k = clamp((tod - 0.45) * 2);
      for (let i = 0; i < 4; i++) {
        const x = ((i * 520 + t * (8 + i * 3)) % 2400) - 600, y = 180 + i * 110;
        c.fillStyle = rgba('#ffffff', 0.7 * k);
        ellipse(x, y, 120, 30); c.fill(); ellipse(x + 70, y - 18, 80, 34); c.fill(); ellipse(x - 60, y - 6, 60, 22); c.fill();
      }
    }
  });
}
// distant city skyline (z 0.25): lit windows at night
export function skyline(P, baseY = 1150, o = {}) {
  const tod = P.tod;
  P.layer(o.z ?? 0.25, () => {
    const r = rng(o.seed || 21);
    const col = tc('#18224a', '#6a557a', '#a9c6d6', tod), lit = 1 - clamp(tod * 1.6);
    let x = -700;
    while (x < 1800) {
      const w = 120 + r() * 160, h = (220 + r() * 420) * (o.hmul || 1);
      c.fillStyle = col; c.fillRect(x, baseY - h, w, h + 400);
      if (r() < 0.4) { c.fillRect(x + w * 0.3, baseY - h - 40, w * 0.2, 40); }
      for (let wy = baseY - h + 30; wy < baseY - 20; wy += 46) for (let wx = x + 16; wx < x + w - 20; wx += 34) {
        if (r() < 0.33) { c.fillStyle = rgba('#ffd790', lit * (0.5 + r() * 0.5)); c.fillRect(wx, wy, 14, 20); }
      }
      x += w + 10 + r() * 30;
    }
  });
}
// interior floor plane with planks and the wall base
function floor(P, y0, cols, z = 0.98, pattern = 'planks') {
  P.layer(z, () => {
    c.fillStyle = vgrad(y0, 1920, cols); c.fillRect(-600, y0, 2300, 2000);
    if (pattern === 'checker') {
      // perspective checker tiles: rows get taller toward the camera
      c.fillStyle = rgba('#000000', 0.16);
      let y = y0, h = 34, row = 0;
      while (y < 2000) {
        const k0 = (y - y0) / 680, k1 = (y + h - y0) / 680;
        for (let i = -16; i <= 16; i++) {
          if ((i + row) % 2 === 0) continue;
          const xa = 540 + i * (70 + k0 * 160), xb = 540 + (i + 1) * (70 + k0 * 160), xc = 540 + (i + 1) * (70 + k1 * 160), xd = 540 + i * (70 + k1 * 160);
          poly([xa, y, xb, y, xc, y + h, xd, y + h]); c.fill();
        }
        y += h; h *= 1.28; row++;
      }
    } else if (pattern !== 'plain') {
      c.strokeStyle = rgba('#000000', 0.12); c.lineWidth = 3;
      for (let k = -14; k <= 14; k++) { c.beginPath(); c.moveTo(540 + k * 70, y0); c.lineTo(540 + k * 230, 1980); c.stroke(); }
    }
    c.fillStyle = rgba('#000000', 0.22); c.fillRect(-600, y0 - 6, 2300, 14);
  });
}
// a window cut into a wall showing the sky and the city at the place's time of day
function windowView(P, x, y, w, h, o = {}) {
  const tod = P.tod, t = P.t;
  c.save(); rr(x, y, w, h, 8); c.clip();
  c.fillStyle = vgrad(y, y + h, [tc('#0d1734', '#4b4475', '#8cc8ea', tod), tc('#26386a', '#f3a17f', '#d9eef5', tod)]);
  c.fillRect(x, y, w, h);
  const night = 1 - clamp(tod * 2.2);
  const r = rng(o.seed || 9);
  for (let i = 0; i < 18; i++) circle(x + r() * w, y + r() * h * 0.6, 1.5 + r() * 1.8, rgba('#fff6e0', (o.rain ? 0 : night) * (0.6 + 0.4 * Math.sin(t * 2 + i))));
  if (o.moon !== false && !o.rain && night > 0) { glow(x + w * 0.72, y + h * 0.26, 120, '#c8d8ff', 0.25 * night); circle(x + w * 0.72, y + h * 0.26, 26, rgba('#f4ecd6', night)); }
  if (tod > 0.3) { const k = clamp((tod - 0.3) / 0.7); const sy = lerp(y + h + 40, y + h * 0.35, E.out(k)); glow(x + w * 0.3, sy, 240, '#ffcf80', 0.6 * k); circle(x + w * 0.3, sy, 30, rgba('#fff2c8', k)); }
  // buildings outside
  const bc = tc('#121b3c', '#5b4a6e', '#9fb9c9', tod);
  let bx = x - 20;
  while (bx < x + w) { const bw = 50 + r() * 70, bh = h * (0.25 + r() * 0.35); c.fillStyle = bc; c.fillRect(bx, y + h - bh, bw, bh);
    for (let wy = y + h - bh + 14; wy < y + h - 8; wy += 26) for (let wx = bx + 8; wx < bx + bw - 10; wx += 20) if (r() < 0.35) { c.fillStyle = rgba('#ffd790', night * 0.8); c.fillRect(wx, wy, 8, 12); }
    bx += bw + 6; }
  if (o.rain) { c.fillStyle = rgba('#8a96aa', 0.22); c.fillRect(x, y, w, h); c.strokeStyle = rgba('#dfe8f4', 0.5); c.lineWidth = 3; c.lineCap = 'round';
    for (let i = 0; i < 16; i++) { const rx = x + ((i * 53) % w), ry = y + ((i * 97 + t * 520) % (h + 60)) - 30; c.beginPath(); c.moveTo(rx, ry); c.lineTo(rx - 7, ry + 30); c.stroke(); } }
  c.restore();
  // frame and sill
  c.strokeStyle = o.frame || '#e9e2d4'; c.lineWidth = 16; rr(x, y, w, h, 8); c.stroke();
  c.lineWidth = 10; line(x + w / 2, y, x + w / 2, y + h, o.frame || '#e9e2d4', 10); line(x, y + h * 0.5, x + w, y + h * 0.5, o.frame || '#e9e2d4', 8);
  fillRR(x - 26, y + h - 4, w + 52, 22, 6, shade(o.frame || '#e9e2d4', -0.1));
}
function moonBeam(P, x, y, w, h, tod, col = '#a8c4ff') {
  const night = 1 - clamp(tod * 2);
  if (night > 0) beam(x, y, w, w * 1.8, h, col, 0.08 * night);
}
function plant(x, y, s, col = '#3f8a5a', pot = '#c9714f') {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 7; i++) {
    const a = -Math.PI / 2 + (i - 3) * 0.32;
    c.save(); c.rotate(a + Math.PI / 2);
    c.fillStyle = i % 2 ? col : shade(col, -0.15);
    c.beginPath(); c.ellipse(0, -70, 22, 70, 0, 0, TAU); c.fill(); c.restore();
  }
  poly([-46, -10, 46, -10, 36, 70, -36, 70], pot);
  c.fillStyle = rgba('#000', 0.15); c.fillRect(-46, -10, 92, 12);
  c.restore();
}
function frameArt(x, y, w, h, a, b, tod) {
  fillRR(x - 10, y - 10, w + 20, h + 20, 4, tc('#c9b9a0', '#d9c6aa', '#efe2cc', tod));
  c.fillStyle = a; c.fillRect(x, y, w, h);
  circle(x + w * 0.65, y + h * 0.35, Math.min(w, h) * 0.18, b);
  poly([x, y + h, x + w * 0.4, y + h * 0.45, x + w * 0.7, y + h * 0.75, x + w, y + h * 0.5, x + w, y + h], shade(a, -0.25));
}
function pendant(P, x, y0, len, on, col = '#ffc978', shadeCol = '#2b2f3c') {
  line(x, y0, x, y0 + len, '#11131b', 4);
  poly([x - 70, y0 + len + 70, x + 70, y0 + len + 70, x + 30, y0 + len, x - 30, y0 + len], shadeCol);
  if (on > 0) { ellipse(x, y0 + len + 70, 66, 12, rgba(col, on)); beam(x, y0 + len + 72, 140, 1000, 1000, col, 0.2 * on); glow(x, y0 + len + 90, 520, col, 0.34 * on); glow(x, 1300, 420, col, 0.16 * on); }
}

// ------------------------------------------------------------------ room: kitchen, bedroom, living (a home at night)
const ROOM_WALL = {
  kitchen: ['#22385a', '#c98f7f', '#e9dccb'],
  bedroom: ['#2a2148', '#c88aa0', '#f0dcd2'],
  living: ['#233049', '#b98a76', '#eadfcd'],
  study: ['#27324a', '#b9937c', '#e6ddcb'],
  hall: ['#2c3350', '#c9a68e', '#efe6d6'],
  escape: ['#1b1828', '#2c2540', '#3a3150'],
  bathroom: ['#1f3a46', '#9fb8b4', '#dfe9e4'],
};
export function room(P) {
  const s = P.set, tod = P.tod, t = P.t, v = s.variant || 'kitchen';
  if (!ROOM_WALL[v]) throw new Error(`unknown room variant: ${v}`);
  const wc = s.wall || ROOM_WALL[v];
  const wall = tc(wc[0], wc[1], wc[2], tod);
  const floorY = 1240;
  sky(P, { moonX: 860, moonY: 420 });
  // back wall
  P.layer(0.9, () => {
    c.fillStyle = vgrad(-200, floorY, [shade(wall, 0.06), wall, shade(wall, -0.18)]);
    c.fillRect(-600, -400, 2300, floorY + 400);
    // subtle wallpaper stripes
    c.fillStyle = rgba('#ffffff', 0.025);
    for (let x = -600; x < 1700; x += 64) c.fillRect(x, -400, 22, floorY + 400);
    c.fillStyle = shade(wall, -0.3); c.fillRect(-600, floorY - 34, 2300, 34);
  });
  const fl = v === 'kitchen' ? [tc('#2a3a52', '#9a8a7e', '#e6ddd0', tod), tc('#1a2236', '#5e4e4a', '#c9bba8', tod)] : [tc('#2a2f48', '#7d5a4e', '#c7a27e', tod), tc('#161a2c', '#4e3a37', '#a57e5d', tod)];
  if (v === 'hall') floor(P, floorY, [tc('#3a4060', '#cdb9a6', s.carpet || '#e7ddcd', tod), tc('#22263c', '#9d8a7a', shade(s.carpet || '#e7ddcd', -0.14), tod)], 0.92, 'plain');
  else floor(P, floorY, fl, 0.92, v === 'kitchen' ? 'checker' : 'planks');
  if (v === 'kitchen') kitchen(P, wall, floorY);
  if (v === 'bedroom') bedroom(P, wall, floorY);
  if (v === 'living') living(P, wall, floorY);
  if (v === 'study') study(P, wall, floorY);
  if (v === 'hall') hall(P, wall, floorY);
  if (v === 'escape') escapeRoom(P, wall, floorY);
  if (v === 'bathroom') bathroom(P, wall, floorY);
  boxes(P);
  if (s.dust) dust(P);
  // ambient night tint over the whole room, lifted by lamps
  if (s.lamp !== undefined || v) {
    const night = 1 - clamp(tod * 1.7);
    P.layer(1.6, () => {
      if (night > 0) { c.fillStyle = rgba('#0a1030', 0.08 * night); c.fillRect(-600, -400, 2300, 2700); }
    });
  }
}

// a bathroom at night (set 15): wall tiles, a shower stall on the left with its head and falling water (`water: "on"`,
// `"cold"` pale blue with no steam, `"off"`), a curtain pulled back, a vanity and mirror on the right (`mirrorX`), a
// towel on a hook, and a water heater in an open closet (`heater: x`; `pilot: "off"` dark, event `pilot:off` puts the
// flame out). The figure stands in front of the stall at `x 330, y 1290`.
function bathroom(P, wall, floorY) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const tile = tc('#2a4a58', '#b9ccc8', '#eef3ef', tod), grout = rgba('#000', 0.12);
  P.layer(0.9, () => {
    c.fillStyle = tile; c.fillRect(-600, 380, 2300, floorY - 380);
    c.strokeStyle = grout; c.lineWidth = 2;
    for (let y = 380; y < floorY; y += 70) { c.beginPath(); c.moveTo(-600, y); c.lineTo(1700, y); c.stroke(); }
    for (let x = -600; x < 1700; x += 70) { c.beginPath(); c.moveTo(x, 380); c.lineTo(x, floorY); c.stroke(); }
    fillRR(-600, 370, 2300, 14, 4, shade(tile, -0.2));
    // the water heater closet
    if (s.heater !== undefined) {
      const hx = s.heater, pT = S.since('pilot:off'), on = s.pilot === 'off' ? 0 : pT >= 0 ? 1 - clamp(pT / 0.5) : 1;
      fillRR(hx - 150, 420, 300, floorY - 420, 8, '#0c121a'); fillRR(hx - 164, 406, 328, 18, 6, tc('#3a3f4a', '#c9c0b0', '#e8e1d2', tod));
      poly([hx + 150, 424, hx + 230, 396, hx + 230, floorY + 10, hx + 150, floorY - 4], tc('#2a3240', '#b5aa98', '#d9d0bf', tod));
      const tx = hx - 95, tw2 = 190, ty = 560;
      c.fillStyle = vgrad(ty, floorY, [tc('#5a6672', '#d6d9dc', '#eef0f2', tod), tc('#3a434d', '#a9afb5', '#c9ced3', tod)]);
      rr(tx, ty, tw2, floorY - ty - 20, 40); c.fill();
      fillRR(tx + 20, ty - 40, 30, 50, 6, '#8d97a3'); fillRR(tx + tw2 - 50, ty - 40, 30, 50, 6, '#b8a07a');
      line(tx + 35, ty - 40, tx + 35, 400, '#8d97a3', 14); line(tx + tw2 - 35, ty - 40, tx + tw2 - 35, 400, '#b8a07a', 14);
      fillRR(tx + 50, floorY - 170, 90, 70, 10, '#1a1f28');
      if (on > 0) { glow(hx, floorY - 135, 90, '#5aa0ff', 0.5 * on); poly([hx - 12, floorY - 112, hx + 12, floorY - 112, hx, floorY - 150 - 8 * Math.sin(t * 9)], rgba('#7fb8ff', on)); }
    }
    // the mirror and vanity on the right
    const mx = s.mirrorX ?? 820;
    fillRR(mx - 150, 470, 300, 340, 26, tc('#3a4a56', '#c9d6d6', '#eef4f2', tod));
    fillRR(mx - 136, 484, 272, 312, 20, tc('#24323e', '#9fb6be', '#cfe2e6', tod));
    c.fillStyle = rgba('#ffffff', 0.12); poly([mx - 120, 500, mx - 40, 500, mx - 120, 640]);
    fillRR(mx - 60, 420, 120, 18, 9, '#f3ead6'); glow(mx, 440, 220, '#ffe0a8', 0.18);
    fillRR(mx - 190, 880, 380, floorY - 900, 14, tc('#3b3446', '#b99a86', '#d9bea0', tod));
    fillRR(mx - 200, 866, 400, 26, 8, tc('#cfc9c0', '#f2ece2', '#fbf7f0', tod));
    c.strokeStyle = '#b7c0c9'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(mx, 866); c.lineTo(mx, 820); c.lineTo(mx + 40, 820); c.stroke();
    fillRR(mx - 120, 836, 36, 30, 8, '#7fb0a8'); fillRR(mx + 90, 828, 28, 38, 8, '#e2ad4b');
    // towel on a hook
    circle(mx + 230, 600, 9, '#8d97a3'); fillRR(mx + 190, 600, 80, 220, 14, s.towel || '#d65f86'); c.fillStyle = rgba('#ffffff', 0.18); c.fillRect(mx + 190, 760, 80, 14);
  });
  if (s.stall === false) { // set 16: only the mirror and the vanity; `clips: true` leaves hair on the floor
    if (s.clips) P.layer(0.99, () => { const r = rng(14); c.lineCap = 'round'; for (let i = 0; i < 22; i++) { const x = (s.clipsX ?? 480) + (r() - 0.5) * 420, y = 1290 + r() * 90, a = r() * 6; c.strokeStyle = s.hair || '#46291c'; c.lineWidth = 7; c.beginPath(); c.arc(x, y, 14 + r() * 10, a, a + 1.9); c.stroke(); } });
    return;
  }
  // the shower stall (z 0.94): tiled back, a pipe and head, the curtain pulled to the left, the water
  const sx = 120, sw = 420;
  P.layer(0.94, () => {
    fillRR(sx, 300, sw, floorY - 300, 6, shade(tile, -0.06));
    c.strokeStyle = grout; c.lineWidth = 2;
    for (let y = 320; y < floorY; y += 52) { c.beginPath(); c.moveTo(sx, y); c.lineTo(sx + sw, y); c.stroke(); }
    line(sx + sw / 2 + 60, 300, sx + sw / 2 + 60, 470, '#b7c0c9', 14);
    line(sx + sw / 2 + 60, 470, sx + sw / 2 + 10, 500, '#b7c0c9', 14);
    ellipse(sx + sw / 2 - 4, 512, 52, 18, '#d6dde3'); ellipse(sx + sw / 2 - 4, 518, 44, 10, '#8d97a3');
    fillRR(sx + sw - 40, 760, 30, 60, 10, '#b7c0c9');
    const w = s.water || 'cold';
    if (w !== 'off') {
      const col = w === 'cold' ? '#bfe4ff' : '#e6f2ff', r = rng(3);
      for (let i = 0; i < 16; i++) {
        const x0 = sx + sw / 2 - 40 + r() * 72, sp = 900 + r() * 300, ph = r();
        for (let k = 0; k < 4; k++) { const u = ((t * sp / 700) + ph + k / 4) % 1, y = 530 + u * (floorY - 560), x = x0 + (x0 - sx - sw / 2) * u * 0.8;
          line(x, y, x + (x0 - sx - sw / 2) * 0.03, y + 46, rgba(col, 0.75 * (1 - u * 0.4)), 3); }
      }
      if (w === 'cold') { glow(sx + sw / 2, 900, 360, '#8fd0ff', 0.16 + 0.03 * Math.sin(t * 4)); for (let i = 0; i < 6; i++) { const a = t * 0.8 + i, x = sx + sw / 2 + Math.sin(a * 1.7) * 140, y = 640 + ((i * 97 + t * 40) % 420); const k = 0.5 + 0.5 * Math.sin(t * 3 + i); star4(x, y, 7 + 5 * k, rgba('#e8f6ff', 0.7 * k)); } }
      else glow(sx + sw / 2, 700, 380, '#ffffff', 0.12);
      ellipse(sx + sw / 2, floorY - 12, 150, 16, rgba(col, 0.35));
    }
  });
  // the water also falls in front of the figure standing in the stall (z 1.02)
  if ((s.water || 'cold') !== 'off') P.layer(1.02, () => {
    const col = (s.water || 'cold') === 'cold' ? '#d6eeff' : '#eef6ff', r = rng(5);
    for (let i = 0; i < 12; i++) {
      const x0 = sx + sw / 2 - 70 + r() * 130, sp = 900 + r() * 300, ph = r();
      for (let k = 0; k < 3; k++) { const u = ((t * sp / 700) + ph + k / 3) % 1, y = 540 + u * 560, x = x0 + (x0 - sx - sw / 2) * u * 0.9;
        line(x, y, x + (x0 - sx - sw / 2) * 0.03, y + 40, rgba(col, 0.55 * (1 - u * 0.6)), 3); }
    }
    // curtain rail and the curtain pulled to the left
    fillRR(sx - 10, 286, sw + 20, 12, 6, '#b7c0c9');
    const cur = s.curtain || tc('#2f5a66', '#8fc1b5', '#a9d8cc', tod);
    c.fillStyle = cur; c.beginPath(); c.moveTo(sx - 10, 298); c.lineTo(sx + 110, 298);
    c.quadraticCurveTo(sx + 80 + Math.sin(t * 0.8) * 6, 800, sx + 130, floorY - 30); c.lineTo(sx - 20, floorY - 30); c.closePath(); c.fill();
    c.fillStyle = rgba('#000', 0.14); for (let i = 0; i < 3; i++) c.fillRect(sx + 6 + i * 34, 300, 8, floorY - 340);
  });
  // a bath mat in front
  P.layer(1.12, () => { fillRR(160, 1330, 420, 70, 30, s.mat || tc('#3a2f4a', '#c97b8e', '#e8a99a', tod)); c.fillStyle = rgba('#ffffff', 0.12); for (let i = 0; i < 8; i++) c.fillRect(190 + i * 48, 1342, 18, 46); });
}
// floating dust in the lamp light (`dust: true`)
function dust(P) {
  P.layer(1.2, () => { const r = rng(21); for (let i = 0; i < 46; i++) { const x = r() * 1180 - 50, y0 = r() * 1500, sp = 6 + r() * 14, y = (y0 + P.t * sp) % 1500 + 100, k = 0.4 + 0.6 * Math.sin(P.t * (1 + r()) + i); circle(x + Math.sin(P.t * 0.4 + i) * 20, y, 2 + r() * 3, rgba('#ffe9c0', 0.35 * k)); } });
}

function kitchen(P, wall, floorY) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const cab = s.cabinet || tc('#2f4f63', '#b9a08a', '#7fa8a2', tod);
  const top = tc('#c7c3b8', '#efe2cf', '#f4efe6', tod);
  P.layer(0.9, () => {
    windowView(P, 560, 380, 300, 340, { seed: 4 });
    moonBeam(P, 710, 720, 300, 600, tod);
    // upper cabinets
    for (const [x, w] of [[180, 340], [900, 340]]) {
      fillRR(x, 320, w, 290, 10, shade(cab, 0.05));
      c.strokeStyle = rgba('#000', 0.18); c.lineWidth = 3; line(x + w / 2, 330, x + w / 2, 600, rgba('#000', 0.2), 3);
      fillRR(x + w / 2 - 34, 560, 20, 8, 4, '#d6c7a4'); fillRR(x + w / 2 + 14, 560, 20, 8, 4, '#d6c7a4');
      c.fillStyle = rgba('#000', 0.25); c.fillRect(x, 610, w, 18);
    }
    // backsplash tiles
    c.fillStyle = shade(wall, 0.1); c.fillRect(150, 628, 1150, 262);
    c.strokeStyle = rgba('#000', 0.1); c.lineWidth = 2;
    for (let y = 628; y < 890; y += 44) { c.beginPath(); c.moveTo(150, y); c.lineTo(1300, y); c.stroke(); }
    for (let y = 628, r = 0; y < 890; y += 44, r++) for (let x = 150 + (r % 2) * 40; x < 1300; x += 80) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 44); c.stroke(); }
    // shelf with jars by the window
    fillRR(180, 760, 300, 12, 4, shade(cab, -0.2));
    for (let i = 0; i < 4; i++) { fillRR(200 + i * 70, 700, 46, 60, 10, ['#e2ad4b', '#d9624a', '#9fc7c0', '#efe7d8'][i]); fillRR(204 + i * 70, 692, 38, 12, 4, '#3a2f2a'); }
    // fridge on the right
    fillRR(1180, 360, 280, floorY - 360, 26, tc('#c9d2db', '#f0e3d4', '#f4f1ea', tod));
    c.fillStyle = rgba('#000', 0.12); c.fillRect(1180, 640, 280, 6);
    fillRR(1200, 470, 14, 120, 7, '#9aa4ae'); fillRR(1200, 700, 14, 160, 7, '#9aa4ae');
  });
  // counter run (z 0.97) with the sink and the open cabinet
  P.layer(0.97, () => {
    const x0 = 150, x1 = 1170, yT = 880;
    softShadow(660, floorY + 6, 560, 26, 0.35);
    c.fillStyle = cab; c.fillRect(x0, yT + 20, x1 - x0, floorY - yT - 20);
    c.fillStyle = rgba('#000', 0.28); c.fillRect(x0, floorY - 24, x1 - x0, 24);
    // doors
    const doors = [[170, 200], [380, 200], [820, 160], [990, 160]];
    for (const [x, w] of doors) {
      rr(x, yT + 40, w - 14, floorY - yT - 80, 8); c.strokeStyle = rgba('#000', 0.2); c.lineWidth = 4; c.stroke();
      fillRR(x + w / 2 - 30, yT + 66, 40, 8, 4, '#d6c7a4');
    }
    // the under-sink opening (doors swung open)
    const ox = 600, ow = 210;
    c.fillStyle = '#0b0f1a'; c.fillRect(ox, yT + 36, ow, floorY - yT - 70);
    // pipes: trap and supply lines
    c.strokeStyle = '#8d97a3'; c.lineWidth = 22; c.lineCap = 'round';
    c.beginPath(); c.moveTo(ox + 105, yT + 30); c.lineTo(ox + 105, yT + 130); c.quadraticCurveTo(ox + 105, yT + 190, ox + 150, yT + 190); c.quadraticCurveTo(ox + 190, yT + 190, ox + 190, yT + 140); c.lineTo(ox + 210, yT + 140); c.stroke();
    c.strokeStyle = '#b8a07a'; c.lineWidth = 10;
    c.beginPath(); c.moveTo(ox + 40, yT + 40); c.lineTo(ox + 40, yT + 250); c.stroke();
    // the open doors, swung toward camera
    const dOpen = s.doors === 'closed' ? 0 : 1;
    if (dOpen) {
      poly([ox, yT + 36, ox - 70, yT + 10, ox - 70, floorY - 10, ox, floorY - 34], shade(cab, 0.12));
      poly([ox + ow, yT + 36, ox + ow + 70, yT + 10, ox + ow + 70, floorY - 10, ox + ow, floorY - 34], shade(cab, -0.08));
    }
    // counter top
    fillRR(x0 - 20, yT, x1 - x0 + 40, 30, 6, top);
    c.fillStyle = rgba('#000', 0.15); c.fillRect(x0 - 20, yT + 24, x1 - x0 + 40, 6);
    // sink basin and faucet
    fillRR(600, yT - 6, 220, 14, 6, shade(top, -0.25));
    c.strokeStyle = '#b7c0c9'; c.lineWidth = 14; c.lineCap = 'round';
    c.beginPath(); c.moveTo(710, yT); c.lineTo(710, yT - 110); c.quadraticCurveTo(710, yT - 150, 670, yT - 150); c.lineTo(650, yT - 128); c.stroke();
    fillRR(740, yT - 46, 22, 46, 6, '#b7c0c9');
    // `dishes: true`: a week of dishes piled in and by the sink
    if (s.dishes) { const pc = ['#efe7d8', '#d9d4ca', '#9fc7c0', '#e2ad4b', '#efe7d8', '#c9714f'];
      for (let i = 0; i < 7; i++) { const x = 612 + i * 28, y = yT - 10 - i % 3 * 6; c.save(); c.translate(x, y); c.rotate(-0.5 + i * 0.16); fillRR(-12, -90, 24, 96, 10, pc[i % 6]); c.fillStyle = rgba('#000', 0.12); c.fillRect(-12, -24, 24, 4); c.restore(); }
      for (let j = 0; j < 5; j++) ellipse(890, yT - 8 - j * 14, 66, 12, pc[(j + 2) % 6]);
      fillRR(840, yT - 120, 50, 60, 10, '#9fc7c0'); fillRR(470, yT - 64, 70, 64, 12, '#c9714f'); line(470, yT - 64, 440, yT - 120, '#8d97a3', 8); }
    // items on the counter
    fillRR(250, yT - 90, 90, 90, 14, tc('#d9624a', '#e98a6a', '#e98a6a', tod)); fillRR(262, yT - 104, 66, 18, 8, '#2b2b33');
    fillRR(950, yT - 140, 60, 140, 20, '#efe7d8'); circle(980, yT - 150, 18, '#3f8a5a');
    plant(1080, yT - 70, 0.55, '#4f9a6a', '#d58b5c');
  });
  // pendant lamp over the counter (warm), and the foreground: a table edge and a chair back
  const lampOn = s.lamp === 'off' ? 0 : 1;
  P.layer(0.99, () => { pendant(P, s.lampX ?? 420, -60, 330, lampOn, '#ffc06a', '#e8e1d2'); });
  if (s.foreground !== false) P.layer(1.3, () => {
    const tcol = tc('#3a2a2a', '#7a4f3a', '#b07a52', tod);
    fillRR(-300, 1690, 1000, 60, 14, shade(tcol, 0.1)); c.fillStyle = tcol; c.fillRect(-300, 1740, 1000, 400);
    c.fillStyle = rgba('#ffc06a', 0.18 * lampOn); c.fillRect(-300, 1690, 1000, 10);
    fillRR(820, 1520, 300, 46, 20, shade(tcol, -0.15)); fillRR(850, 1560, 40, 400, 14, shade(tcol, -0.25)); fillRR(1050, 1560, 40, 400, 14, shade(tcol, -0.25));
    fillRR(830, 1600, 280, 30, 12, shade(tcol, -0.2));
    // a mug and a fruit bowl on the table, catching the lamp
    fillRR(80, 1630, 70, 66, 16, '#efe7d8'); c.strokeStyle = '#efe7d8'; c.lineWidth = 10; c.beginPath(); c.arc(156, 1662, 18, -1.3, 1.3); c.stroke();
    if (s.laptop) {
      // `laptop: true`: a laptop seen from behind, its light on whoever sits there (`laptop: "off"` is closed and dark)
      const on = s.laptop !== 'off';
      if (on) glow(520, 1560, 300, '#bcd8ff', 0.3);
      poly([560, 1668, 580, 1470, 840, 1470, 860, 1668], tc('#3a4050', '#7d8494', '#aab2c0', tod)); circle(710, 1570, 16, rgba('#ffffff', 0.55));
      if (on) { c.strokeStyle = rgba('#cfe4ff', 0.9); c.lineWidth = 5; c.beginPath(); c.moveTo(580, 1470); c.lineTo(840, 1470); c.stroke(); }
      fillRR(530, 1662, 360, 16, 6, tc('#2b3040', '#666e7e', '#8e97a6', tod));
    }
    if (s.cards) {
      // `cards: true`: business cards standing in a holder (a band in `cardColor`, lines for the name), a few loose beside it
      const cc = s.cardColor || '#b5542f';
      [[150, 1676, -0.3], [215, 1684, 0.12]].forEach(([px, py, a]) => { c.save(); c.translate(px, py); c.rotate(a); c.transform(1, 0, -0.3, 0.5, 0, 0); fillRR(-80, -48, 160, 96, 6, '#fbf6ec'); fillRR(-80, -48, 48, 96, 6, cc); bars(-16, -20, [80, 56], 9, 18, '#b9b0a0'); c.restore(); });
      for (let i = 4; i >= 1; i--) fillRR(330 - i * 7, 1500 - i * 6, 240, 150, 8, shade('#fbf6ec', -0.04 * i));
      fillRR(330, 1500, 240, 150, 8, '#fbf6ec'); fillRR(330, 1500, 76, 150, 8, cc); circle(368, 1575, 22, '#fbf6ec'); circle(368, 1575, 11, cc);
      bars(430, 1540, [112, 80, 96], 11, 24, '#4a4f5a');
      fillRR(300, 1640, 300, 34, 10, '#3a3f4a'); fillRR(300, 1640, 300, 8, 4, '#565c6a');
    }
    if (s.papers) {
      // `papers: true`: invoices and receipts spread on the table, a pen
      [[250, 1668, -0.12], [400, 1660, 0.08], [540, 1672, -0.04]].forEach(([px, py, a], i) => { c.save(); c.translate(px, py); c.rotate(a); c.transform(1, 0, -0.3, 0.42, 0, 0); fillRR(-80, -110, 160, 210, 6, i === 1 ? '#fbf6ec' : '#efe7d8'); bars(-60, -84, [90, 110, 70, 100], 10, 22, '#c9bfae'); fillRR(-60, 50, 60, 14, 5, '#3a3f4a'); c.restore(); });
      line(600, 1650, 668, 1676, '#22314f', 8);
    } else if (!s.laptop && !s.cards && !s.shoebox) { ellipse(380, 1690, 120, 26, shade(tcol, -0.3)); circle(330, 1660, 34, '#e2ad4b'); circle(392, 1652, 36, '#d9624a'); circle(450, 1664, 30, '#7bbf6a'); }
  });
  // `tin: true` a cash tin and a card reader on the table; `shoebox: true` a shoebox stuffed with receipts
  // (events `tin:glow`, `box:glow` light them)
  if (s.foreground !== false && (s.tin || s.shoebox)) P.layer(1.31, () => {
    if (s.tin) {
      const g = S.since('tin:glow'); if (g >= 0) glow(270, 1640, 190, '#8fe3a8', 0.5 * clamp(g / 0.3));
      fillRR(190, 1612, 170, 80, 10, '#5f8a7a'); fillRR(190, 1612, 170, 22, 8, '#7aa896'); c.strokeStyle = '#d9dee4'; c.lineWidth = 7; c.beginPath(); c.arc(275, 1612, 26, Math.PI, 0); c.stroke(); circle(275, 1654, 9, '#2b2f3c');
      c.save(); c.translate(420, 1650); c.rotate(-0.12); fillRR(-34, -58, 68, 100, 12, '#2b2f3c'); fillRR(-26, -50, 52, 34, 5, '#9fe0c0'); for (let i = 0; i < 6; i++) circle(-16 + (i % 3) * 16, 0 + Math.floor(i / 3) * 16, 5, '#5b6472'); c.restore();
    }
    if (s.shoebox) {
      const bx = s.shoeboxX ?? 520, g = S.since('box:glow'); if (g >= 0) glow(bx + 110, 1620, 220, '#ff9a7a', 0.45 * clamp(g / 0.3));
      const r = rng(19);
      for (let i = 0; i < 7; i++) { c.save(); c.translate(bx + 24 + i * 29, 1600); c.rotate((r() - 0.5) * 0.7); fillRR(-17, -76 - r() * 30, 34, 96, 3, i % 3 ? '#fbf6ec' : '#f1e6c8'); bars(-10, -64, [18, 14, 20], 4, 10, '#c9bfae'); c.restore(); }
      fillRR(bx, 1596, 220, 96, 6, '#b98f62'); fillRR(bx, 1596, 220, 14, 4, shade('#b98f62', -0.2)); fillRR(bx + 70, 1630, 80, 30, 4, '#f3ead6');
      c.save(); c.translate(bx + 236, 1690); c.rotate(-1.15); fillRR(0, -18, 220, 22, 5, shade('#b98f62', 0.12)); c.restore();
    }
  });
  // water: spray from the trap joint, puddle spreading on the floor
  const leak = s.leak; // 'spray' (from event spray or steady), 'drip', 'off'
  const sprayT = S.since('spray'), offT = S.since('off');
  const sprayOn = leak === 'spray' || sprayT >= 0;
  let k = leak === 'spray' ? 1 : sprayT >= 0 ? E.out(clamp(sprayT / 0.35)) : 0;
  if (offT >= 0) k *= 1 - E.out(clamp(offT / 0.5));
  const pud = s.puddle ?? (sprayOn ? 1 : 0);
  const pudK = sprayT >= 0 && leak !== 'spray' ? clamp(0.2 + sprayT / 3) : pud;
  P.layer(1.0, () => {
    const jx = 795, jy = 880 + 140;
    if (pudK > 0) {
      const w = 520 * pudK;
      c.fillStyle = rgba('#5cc9ec', 0.35); ellipse(720, floorY + 70, w, 46 * pudK); c.fill();
      c.fillStyle = rgba('#bfefff', 0.35); ellipse(700, floorY + 60, w * 0.6, 18 * pudK); c.fill();
      // reflection of the light
      for (let i = 0; i < 4; i++) { const ph = (t * 0.9 + i * 0.25) % 1; c.strokeStyle = rgba('#d9f6ff', 0.4 * (1 - ph) * pudK); c.lineWidth = 3; ellipse(760 - i * 60, floorY + 70, 40 + ph * 200, (8 + ph * 30) * pudK); c.stroke(); }
    }
    if (k > 0.01) {
      glow(jx, jy, 360, '#7fdcff', 0.32 * k);
      glow(jx - 120, floorY + 40, 300, '#7fdcff', 0.18 * k);
      // jets: arcs fanning out of the joint
      const r = rng(3);
      for (let i = 0; i < 22; i++) {
        const ang = -2.6 + r() * 2.2, v = (520 + r() * 640) * k;
        c.strokeStyle = rgba(i % 3 ? '#8fe3ff' : '#e6fbff', 0.55 + r() * 0.3);
        c.lineWidth = 5 + r() * 6;
        c.beginPath();
        for (let s2 = 0; s2 <= 10; s2++) {
          const tt = s2 * 0.045, wig = Math.sin(t * 30 + i * 2 + s2) * 3;
          const x = jx + Math.cos(ang) * v * tt + wig, y = jy + Math.sin(ang) * v * tt + 900 * tt * tt;
          if (s2 === 0) c.moveTo(x, y); else c.lineTo(x, y);
        }
        c.stroke();
      }
      // droplets
      for (let i = 0; i < 70; i++) {
        const life = 0.7 + r() * 0.5, ph = ((t + r() * 5) % life) / life;
        const ang = -2.8 + r() * 2.6, v = (600 + r() * 800) * k, tt = ph * 0.55;
        const x = jx + Math.cos(ang) * v * tt, y = jy + Math.sin(ang) * v * tt + 1200 * tt * tt;
        if (y > floorY + 90) continue;
        circle(x, y, (3 + r() * 6) * (1 - ph * 0.5), rgba('#c9f3ff', 0.85 - ph * 0.4));
      }
      // splashes where the water hits the floor
      for (let i = 0; i < 6; i++) {
        const sx = 520 + i * 70 + Math.sin(i * 2.3) * 30, ph = ((t * 2.2 + i * 0.17) % 1);
        c.strokeStyle = rgba('#d9f6ff', 0.7 * (1 - ph) * k); c.lineWidth = 4;
        c.beginPath(); c.ellipse(sx, floorY + 70, 10 + ph * 50, 3 + ph * 10, 0, Math.PI, 0); c.stroke();
        circle(sx - 10 + ph * 6, floorY + 60 - Math.sin(ph * Math.PI) * 50, 5, rgba('#e6fbff', 0.8 * (1 - ph) * k));
      }
    } else if (leak === 'drip') {
      const ph = (t * 0.8) % 1; circle(795, 1020 + ph * 230, 7, rgba('#bfefff', 0.8 * (1 - ph)));
    }
  });
}

function bedroom(P, wall, floorY) {
  if (P.set.cello) P.layer(1.05, () => { softShadow(P.set.cello, floorY + 100, 110, 14, 0.35); cello(P.set.cello, floorY + 100, 0.92, { tilt: 0.1 }); }); // set 16: a cello standing by the bed
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const blanket = s.blanket || '#e9a7a0';
  const lampOn = s.lamp === 'on' ? 1 : 0;
  P.layer(0.9, () => {
    windowView(P, 650, 330, 330, 460, { seed: 12, frame: tc('#d9cfe0', '#f2e3dc', '#f7efe6', tod) });
    // curtains
    const cur = tc('#3f2f66', '#c97b8e', '#e8a99a', tod);
    for (const [x, d] of [[600, 1], [1000, -1]]) {
      c.fillStyle = cur;
      c.beginPath(); c.moveTo(x - 40, 290); c.lineTo(x + 60, 290);
      c.quadraticCurveTo(x + 10 + d * 20 + Math.sin(t * 0.7) * 6, 700, x + 50 * d, floorY - 60);
      c.lineTo(x - 50 * d, floorY - 60); c.closePath(); c.fill();
      c.fillStyle = rgba('#000', 0.15); c.fillRect(x - 6, 290, 10, floorY - 350);
    }
    fillRR(560, 276, 480, 18, 9, '#2b2433');
    if (s.dress) {
      // a dress on a hanger, ready for the wedding
      const dx = s.dress.x ?? 300, dy = 330, col = s.dress.color || '#e8b04b';
      line(dx, dy - 40, dx, dy, '#c9b089', 5); c.strokeStyle = '#c9b089'; c.lineWidth = 6; c.beginPath(); c.moveTo(dx - 70, dy + 30); c.lineTo(dx, dy); c.lineTo(dx + 70, dy + 30); c.stroke();
      c.fillStyle = tc(shade(col, -0.35), shade(col, -0.05), col, tod);
      c.beginPath(); c.moveTo(dx - 40, dy + 24); c.lineTo(dx + 40, dy + 24); c.lineTo(dx + 34, dy + 150); c.quadraticCurveTo(dx + 120, dy + 380, dx + 140, dy + 520); c.quadraticCurveTo(dx, dy + 560, dx - 140, dy + 520); c.quadraticCurveTo(dx - 120, dy + 380, dx - 34, dy + 150); c.closePath(); c.fill();
      c.fillStyle = rgba('#ffffff', 0.12); c.beginPath(); c.moveTo(dx + 10, dy + 150); c.quadraticCurveTo(dx + 60, dy + 380, dx + 70, dy + 530); c.lineTo(dx + 110, dy + 525); c.quadraticCurveTo(dx + 90, dy + 360, dx + 34, dy + 150); c.fill();
      fillRR(dx - 36, dy + 140, 72, 16, 8, shade(col, 0.25));
    } else {
      frameArt(170, 420, 150, 190, tc('#5a4a8a', '#e3a07a', '#9fd0c8', tod), '#ffd790', tod);
      frameArt(360, 470, 110, 130, tc('#3f6a7a', '#e8c07a', '#f1c06f', tod), '#f4ecd6', tod);
    }
    // morning light beam across the wall
    if (tod > 0.35) { const k = clamp((tod - 0.35) / 0.65); beam(815, 790, 330, 900, 520, '#ffcf8a', 0.22 * k); glow(500, 760, 600, '#ffcf8a', 0.18 * k); }
    moonBeam(P, 815, 790, 330, 520, tod);
  });
  // bed: headboard, mattress (z 0.97); blanket in front of the sitter (z 1.03)
  const bx = 90, bw = 760, mattY = 1020;
  P.layer(0.96, () => {
    softShadow(bx + bw / 2, floorY + 30, bw * 0.62, 30, 0.4);
    fillRR(bx, 700, 70, floorY - 640, 18, tc('#3a2c4f', '#9e6f6a', '#b98a6a', tod));
    fillRR(bx, 700, bw * 0.95, 360, 40, tc('#4a3866', '#c08a7e', '#d6a88a', tod));
    c.fillStyle = rgba('#000', 0.15); for (let i = 1; i < 5; i++) c.fillRect(bx + i * bw * 0.19, 730, 6, 300);
    // nightstand on the right, by the window
    fillRR(860, 1010, 150, 230, 12, tc('#3b2e4a', '#a7766a', '#c49a7a', tod));
    fillRR(850, 1000, 170, 22, 8, tc('#4b3c5c', '#b9887a', '#d4ac8a', tod));
    c.fillStyle = rgba('#000', 0.18); c.fillRect(872, 1110, 126, 4);
    // lamp
    fillRR(915, 900, 14, 100, 6, '#c9b089'); poly([870, 900, 975, 900, 955, 830, 890, 830], tc('#e8d9c0', '#f5e2c8', '#f6ecd8', tod));
    if (lampOn) { glow(922, 880, 380, '#ffc978', 0.35); }
    // pillows and mattress
    fillRR(bx + 40, mattY - 30, bw - 60, 230, 30, tc('#d9d0e6', '#f3e1da', '#fbf3ea', tod));
    fillRR(bx + 60, mattY - 110, 250, 110, 50, tc('#e6e0f0', '#fbeee6', '#fffaf2', tod));
  });
  // the phone on the nightstand (lights and buzzes on event 'notify')
  const nT = S.since('notify');
  P.layer(0.97, () => {
    const buzz = nT >= 0 ? wob(nT, 60, 4) * 4 : 0;
    c.save(); c.translate(935 + buzz, 992);
    fillRR(-40, -12, 80, 14, 5, '#17161d');
    if (nT >= 0 || s.nightPhone === 'lit') { glow(0, -10, 160, '#a8d4ff', 0.4 * (nT >= 0 ? clamp(nT / 0.2) : 1)); fillRR(-34, -10, 68, 6, 3, '#d9ecff'); }
    c.restore();
  });
  P.layer(1.03, () => {
    const lump = s.sleeper ? 1 : 0;
    c.fillStyle = blanket;
    c.beginPath();
    c.moveTo(bx + 20, mattY + 20);
    if (lump) {
      const br = Math.sin(t * 1.2) * 4;
      c.quadraticCurveTo(bx + 260, mattY - 70 - br, bx + 480, mattY - 30 - br);
      c.quadraticCurveTo(bx + 640, mattY - 30, bx + bw - 30, mattY + 10);
    } else c.quadraticCurveTo(bx + bw * 0.5, mattY - 20, bx + bw - 30, mattY + 10);
    c.lineTo(bx + bw, floorY - 20); c.quadraticCurveTo(bx + bw / 2, floorY + 10, bx, floorY - 20); c.closePath(); c.fill();
    // fold and pattern
    c.fillStyle = shade(blanket, 0.18); c.fillRect(bx + 10, mattY + 40, bw - 10, 40);
    c.fillStyle = rgba('#ffffff', 0.12);
    for (let i = 0; i < 6; i++) for (let j = 0; j < 2; j++) circle(bx + 70 + i * 120 + j * 60, mattY + 140 + j * 60, 10);
    c.fillStyle = rgba('#000', 0.12); c.fillRect(bx, floorY - 60, bw, 40);
  });
}

function living(P, wall, floorY) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const sofa = s.sofa || tc('#3e5c7a', '#8a6f8f', '#5f8fa8', tod);
  P.layer(0.9, () => {
    windowView(P, 120, 380, 280, 400, { seed: 31, rain: s.rain }); // `rain: true`: no moon or stars, rain on the glass
    // `cardline: {x, y, n}`: greeting cards on a string; event `cards:stars` turns them into stars one by one
    if (s.cardline) { const cl = s.cardline, n = cl.n || 6, x0 = cl.x ?? 470, y0 = cl.y ?? 520, sT = S.since('cards:stars'), cols = ['#d9483b', '#3f8a5a', '#fbf6ec', '#e2ad4b', '#3f6a8a', '#fbf6ec'];
      c.strokeStyle = tc('#6a6478', '#b9a890', '#c9bfae', tod); c.lineWidth = 3; c.beginPath(); c.moveTo(x0 - 24, y0); c.quadraticCurveTo(x0 + (n - 1) * 29, y0 + 30, x0 + (n - 1) * 58 + 24, y0); c.stroke();
      for (let i = 0; i < n; i++) { const u = i / (n - 1), cx = x0 + i * 58, cy = y0 + 60 * u * (1 - u) + 4, k = sT < 0 ? 0 : E.out(clamp((sT - i * 0.22) / 0.35));
        if (k < 1) { c.save(); c.translate(cx, cy); c.rotate(Math.sin(t * 1.3 + i) * 0.05); c.scale(1 - k, 1 - k); fillRR(-20, 0, 40, 54, 4, tc(shade(cols[i % 6], -0.45), shade(cols[i % 6], -0.1), cols[i % 6], tod)); fillRR(-12, 14, 24, 6, 3, rgba('#000', 0.18)); c.restore(); }
        if (k > 0) { c.save(); c.translate(cx, cy + 26); c.scale(k, k); glow(0, 0, 70, '#ffd36b', 0.5); const pts = []; for (let j = 0; j < 10; j++) { const a = -Math.PI / 2 + j * Math.PI / 5, r2 = j % 2 ? 11 : 26; pts.push(Math.cos(a) * r2, Math.sin(a) * r2); } poly(pts, '#f2c94c'); c.restore(); } } }
    // bookshelf (a `fireplace` takes its place)
    if (!s.fireplace) fillRR(820, 360, 300, 820, 10, tc('#3a3040', '#8a6a5a', '#a88468', tod));
    const r = rng(8);
    for (let sh = 0; sh < (s.fireplace ? 0 : 4); sh++) {
      const y = 400 + sh * 190;
      c.fillStyle = rgba('#000', 0.3); c.fillRect(836, y + 150, 268, 14);
      let x = 846;
      while (x < 1080) { const w = 18 + r() * 22, h = 90 + r() * 50; fillRR(x, y + 150 - h, w, h, 3, r.pick(['#d9624a', '#e2ad4b', '#3f8a96', '#efe7d8', '#7262d4', '#2f9270'])); x += w + 4; }
    }
    // floor lamp glow
    const on = s.lamp === 'off' ? 0 : 1;
    line(560, 520, 560, floorY - 10, '#1d1b22', 8);
    poly([500, 520, 620, 520, 595, 440, 525, 440], tc('#e9d9bb', '#f2e0c4', '#f6ecd8', tod));
    if (on) { beam(560, 520, 120, 600, 700, '#ffc978', 0.16); glow(560, 500, 520, '#ffc978', 0.3); }
    frameArt(300, 860, 160, 110, tc('#4a5a8a', '#d98a6a', '#9fd0c8', tod), '#ffd790', tod);
    // `fireplace: true`: river stone from floor to ceiling, a wood mantel, a fire in the firebox (`fire: false` for a cold one)
    if (s.fireplace) { const fx = 700, fw = 380, rs = rng(17), cols = [tc('#3c3a44', '#8a8378', '#a39c90', tod), tc('#46424a', '#a39684', '#beb09c', tod), tc('#34323c', '#787068', '#8d867e', tod), tc('#403a40', '#94826e', '#ad9880', tod)];
      fillRR(fx - 8, -400, fw + 16, floorY + 400, 6, tc('#22202a', '#5a544e', '#6e6860', tod));
      for (let yy = -390; yy < floorY - 20; yy += 62) { let x = fx - rs() * 30; while (x < fx + fw - 10) { const w = 64 + rs() * 64, ww = Math.min(w - 8, fx + fw - x - 2); if (ww > 18) fillRR(Math.max(fx, x), yy, ww - Math.max(0, fx - x), 52, 22, cols[Math.floor(rs() * 4)]); x += w; } }
      fillRR(fx + 70, 960, fw - 140, floorY - 960, 26, '#16110f'); fillRR(fx + 70, floorY - 30, fw - 140, 30, 0, '#16110f');
      if (s.fire !== false) { glow(fx + fw / 2, floorY - 60, 300, '#ff9a3a', 0.5 + 0.08 * Math.sin(t * 6)); for (let i = 0; i < 3; i++) { const bx = fx + fw / 2 - 60 + i * 60, hh = 110 + 30 * Math.sin(t * (7 + i * 2) + i); poly([bx - 40, floorY - 14, bx - 14, floorY - 14 - hh * 0.6, bx, floorY - 14 - hh, bx + 16, floorY - 14 - hh * 0.55, bx + 40, floorY - 14], i === 1 ? '#ffd36b' : '#ff9a3a'); } fillRR(fx + 110, floorY - 26, fw - 220, 22, 10, '#3a2a22'); }
      fillRR(fx - 34, 880, fw + 68, 44, 8, tc('#2e221c', '#6a4a34', '#7d5a40', tod)); fillRR(fx - 34, 880, fw + 68, 12, 6, tc('#3a2c24', '#84603f', '#9a7450', tod)); }
    // `thermo: true`: a round thermostat, blue while the house is cold (`cold`), orange after `thermo:warm`
    if (s.thermo) {
      const wT = S.since('thermo:warm'), wk = s.warm ? 1 : wT >= 0 ? E.inOut(clamp(wT / 1.4)) : 0, col = mix('#5aa0ff', '#ff8a3a', wk);
      glow(700, 640, 150, col, 0.35 + 0.1 * Math.sin(t * 3)); circle(700, 640, 50, '#f3ead6'); circle(700, 640, 38, '#22283a');
      c.strokeStyle = col; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.arc(700, 640, 28, Math.PI * 0.75, Math.PI * (0.75 + 0.5 + wk)); c.stroke(); circle(700, 640, 7, col);
    }
  });
  if (s.thermo) P.layer(1.7, () => {
    const wT = S.since('thermo:warm'), wk = s.warm ? 1 : wT >= 0 ? E.inOut(clamp(wT / 1.4)) : 0;
    c.fillStyle = rgba('#6fa0ff', 0.13 * (1 - wk)); c.fillRect(-600, -400, 2300, 2700);
    if (wk > 0) { c.fillStyle = rgba('#ffb060', 0.09 * wk); c.fillRect(-600, -400, 2300, 2700); }
  });
  if (!s.noSofa) P.layer(0.96, () => {
    softShadow(560, floorY + 20, 420, 24, 0.4);
    fillRR(240, 1000, 640, 240, 40, sofa);
    fillRR(200, 1060, 100, 190, 34, shade(sofa, -0.1)); fillRR(820, 1060, 100, 190, 34, shade(sofa, -0.1));
    fillRR(290, 1110, 280, 80, 26, shade(sofa, 0.08)); fillRR(570, 1110, 260, 80, 26, shade(sofa, 0.08));
    fillRR(340, 1030, 120, 80, 20, s.cushion || '#e2ad4b');
    // the work bag by the door (a trade hint): a toolbox
    if (s.toolbox !== false) {
      fillRR(930, 1160, 150, 90, 10, '#d9483b'); fillRR(930, 1160, 150, 26, 8, shade('#d9483b', -0.2));
      c.strokeStyle = '#2b2b33'; c.lineWidth = 8; c.beginPath(); c.moveTo(975, 1160); c.lineTo(975, 1135); c.lineTo(1035, 1135); c.lineTo(1035, 1160); c.stroke();
    }
  });
  P.layer(1.12, () => {
    // rug in front
    c.fillStyle = s.rug || tc('#5a3a4a', '#b0705a', '#c98a5a', tod); ellipse(540, 1420, 520, 90); c.fill();
    c.strokeStyle = rgba('#ffffff', 0.15); c.lineWidth = 6; ellipse(540, 1420, 460, 70); c.stroke();
  });
}

// a tutor's study: a whiteboard of sums (shapes, no figures), a wall calendar whose page turns (`month`, `month2`,
// event `cal:flip`), sticky notes that land on the wall (`notes`, events `note:0`..), a desk in front of the figure
// (a figure at `y: 1300, z: 0.95` stands behind it), a laptop and a phone that light up (`laptop:on`, `dphone:on`)
function study(P, wall, floorY) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const ink = '#33415f';
  P.layer(0.9, () => {
    windowView(P, -160, 380, 300, 420, { seed: 44 });
    // whiteboard
    fillRR(230, 330, 560, 380, 12, '#c9c3b8'); fillRR(244, 344, 532, 352, 6, '#fbf9f3');
    c.strokeStyle = ink; c.lineWidth = 6; c.lineCap = 'round'; c.lineJoin = 'round';
    if (s.boardKind === 'family') {
      // `boardKind: "family"` (set 16): a pinboard of family photos instead of sums
      for (let i = 0; i < 6; i++) { const fx = 340 + (i % 3) * 190, fy = 432 + Math.floor(i / 3) * 176; c.save(); c.translate(fx, fy); c.scale(0.92, 0.92); c.rotate([-0.06, 0.04, -0.03, 0.05, -0.04, 0.07][i]); fillRR(-74, -76, 148, 160, 6, '#fbf6ec'); fillRR(-62, -64, 124, 112, 3, ['#cbb8ee', '#f0d9a8', '#bcd3df', '#e7c1c8', '#c9d9c0', '#f2c6a0'][i]); for (let k = 0; k < 2 + (i % 2); k++) { const hx = -26 + k * (i % 2 ? 26 : 50); circle(hx, -14, 15, ['#d9a077', '#bf845a', '#ebbd98'][(k + i) % 3]); fillRR(hx - 18, 2, 36, 46, 14, ['#cf5f8d', '#3f8a96', '#e07f3e', '#7262d4'][(k + i) % 4]); } circle(0, -74, 8, '#d9483b'); c.restore(); }
    } else if (s.boardKind === 'calls') {
      // `boardKind: "calls"`: a call board instead of sums (an answering service): rows of a dot and two bars
      for (let i = 0; i < 5; i++) { const y = 392 + i * 58; circle(300, y + 10, 13, i === 1 ? (s.accent || '#e07a2f') : rgba(ink, 0.5)); bars(336, y, [150 + (i * 37) % 90], 20, 0, rgba(ink, 0.5)); bars(560, y, [110 + (i * 53) % 80], 20, 0, rgba(ink, 0.28)); }
    } else {
    c.beginPath(); c.moveTo(290, 640); c.lineTo(290, 400); c.moveTo(290, 640); c.lineTo(500, 640); c.stroke();
    c.strokeStyle = s.accent || '#e07a2f'; c.beginPath(); c.moveTo(300, 420); c.quadraticCurveTo(390, 800, 490, 420); c.stroke();
    c.strokeStyle = ink; c.beginPath(); c.moveTo(560, 620); c.lineTo(740, 620); c.lineTo(740, 470); c.closePath(); c.stroke();
    c.strokeRect(718, 598, 22, 22);
    bars(560, 392, [150, 110], 10, 22, rgba(ink, 0.55));
    line(600, 530, 624, 530, s.accent || '#e07a2f', 6); line(612, 518, 612, 542, s.accent || '#e07a2f', 6);
    }
    fillRR(250, 700, 520, 14, 4, '#b0a99c'); fillRR(300, 688, 60, 12, 4, '#d9483b'); fillRR(380, 688, 60, 12, 4, ink);
    // wall calendar: the page lifts and the next month shows
    const fT = S.since('cal:flip'), fk = fT >= 0 ? E.inOut(clamp(fT / 0.6)) : 0;
    const cx = 850, cy = 360, cw = 200, ch = 250;
    const pageOf = (label) => {
      fillRR(cx, cy, cw, ch, 8, '#fbf6ec'); fillRR(cx, cy, cw, 62, 8, '#d9483b');
      if (label) text(label, cx + cw / 2, cy + 42, { size: 28, weight: 700, color: '#ffffff', align: 'center' });
      for (let i = 0; i < 20; i++) fillRR(cx + 18 + (i % 5) * 35, cy + 82 + Math.floor(i / 5) * 40, 24, 24, 5, '#e4ded2');
    };
    pageOf(fk > 0 ? s.month2 : s.month);
    if (fk > 0 && fk < 1) { c.save(); c.translate(cx, cy); c.transform(1, 0, 0, 1 - fk * 1.6, 0, 0); c.translate(-cx, -cy); c.globalAlpha = 1 - fk * 0.4; pageOf(s.month); c.restore(); }
    circle(cx + cw / 2, cy - 8, 8, '#8d97a3');
    // sticky notes left waiting on the wall
    for (let i = 0; i < (s.notes || 0); i++) {
      const nT = s.notesUp || i < (s.notes0 || 0) ? 9 : S.since('note:' + i); if (nT < 0) continue;
      const pk = spring(nT, 2.6, 0.5), nx = 770 + i * 84, ny = 650 + (i % 2) * 30;
      c.save(); c.translate(nx + 40, ny + 40); c.rotate((i - 1) * 0.07); c.scale(pk, pk);
      fillRR(-40, -40, 80, 80, 3, '#f6d84a'); bars(-26, -20, [52, 38, 46], 7, 12, '#8a7420'); c.restore();
    }
    pendant(P, 520, -400, 560, s.lamp === 'off' ? 0 : 1 - clamp(tod * 1.4) * 0.7);
  });
  // the desk in front of the tutor
  P.layer(1.0, () => {
    const dy = 1040, wood = tc('#4a3a34', '#9a7458', '#b98a62', tod);
    softShadow(540, 1520, 560, 30, 0.35);
    fillRR(120, dy + 30, 840, 470, 10, shade(wood, -0.2)); fillRR(150, dy + 70, 380, 180, 10, shade(wood, -0.08)); fillRR(550, dy + 70, 380, 180, 10, shade(wood, -0.08));
    fillRR(310, dy + 150, 60, 14, 7, '#d9cbb4'); fillRR(710, dy + 150, 60, 14, 7, '#d9cbb4');
    fillRR(90, dy, 900, 40, 8, wood);
    // a stack of books, a mug of pens
    [['#3f8a96', 170], ['#d9624a', 150], ['#e2ad4b', 160]].forEach(([col, w], i) => fillRR(150, dy - 34 - i * 34, w, 32, 5, col));
    fillRR(900, dy - 70, 56, 70, 8, '#f3ead6'); line(916, dy - 70, 910, dy - 120, '#d9483b', 7); line(932, dy - 70, 938, dy - 126, ink, 7);
    // laptop seen from behind; its rim glows when mail lands
    const lT = S.since('laptop:on'), lk = lT >= 0 ? clamp(lT / 0.3) : (s.laptopOn ? 1 : 0);
    if (lk > 0) glow(760, dy - 100, 260, '#9cc4ff', 0.4 * lk);
    poly([660, dy, 670, dy - 170, 850, dy - 170, 860, dy], tc('#3a4050', '#7d8494', '#9aa3b2', tod)); circle(760, dy - 86, 14, rgba('#ffffff', 0.5));
    if (lk > 0) { c.strokeStyle = rgba('#bfe0ff', 0.9 * lk); c.lineWidth = 5; c.beginPath(); c.moveTo(670, dy - 170); c.lineTo(850, dy - 170); c.stroke(); }
    fillRR(630, dy - 8, 260, 12, 5, tc('#2b3040', '#666e7e', '#828b9a', tod));
    // a phone lying on the desk
    const pT = S.since('dphone:on'), pk = pT >= 0 ? clamp(pT / 0.3) : (s.phoneOn ? 1 : 0), sh = pT >= 0 && pT < 1.2 ? Math.sin(t * 50) * 3 : 0;
    const phx = s.phoneX ?? 570;
    if (pk > 0) glow(phx, dy - 10, 150, '#a8f0c8', 0.4 * pk);
    c.save(); c.translate(phx + sh, dy - 6); c.transform(1, 0, -0.5, 0.35, 0, 0); fillRR(-36, -70, 72, 140, 12, '#1d1f29'); fillRR(-30, -62, 60, 124, 8, mix('#2b3040', '#d8ffe8', pk)); c.restore();
  });
}
// a hallway: a front door, a hall table with a phone on it, a staircase with a runner, pictures up the wall;
// `stain` 0..1 a dark mark at the foot of the stairs (event `stain:gone` lifts it), `machine: x` a carpet machine
// and its coiled hose, `doorOpen` 0..1
function hall(P, wall, floorY) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const wood = tc('#3a2f33', '#8a6a55', '#a67c5b', tod), white = tc('#5a6078', '#e2d3c2', '#f6f1e8', tod);
  const run = s.runner || tc('#3a3a5c', '#9a6a66', '#b5544f', tod);
  P.layer(0.9, () => {
    // front door on the left, daylight in its glass
    fillRR(-150, 500, 320, 760, 8, white); fillRR(-126, 524, 272, 716, 6, s.door || tc('#2a3f52', '#4f7a80', '#3f8a96', tod));
    c.save(); rr(-70, 580, 160, 200, 80); c.clip(); c.fillStyle = vgrad(580, 780, [tc('#1d2a50', '#f0b08a', '#bfe2f2', tod), tc('#2f3f6e', '#ffd9a0', '#f7ecd4', tod)]); c.fillRect(-70, 580, 160, 200); c.restore();
    line(10, 580, 10, 780, white, 8); circle(110, 920, 14, '#e2ad4b');
    if (tod > 0.6) beam(10, 780, 150, 520, 520, '#fff1c8', 0.1);
    // coat hooks and a mirror
    fillRR(230, 560, 250, 16, 6, wood); for (let i = 0; i < 3; i++) circle(270 + i * 86, 584, 9, '#8d97a3');
    poly([252, 590, 300, 590, 318, 800, 240, 800], tc('#3a4a6a', '#7a7a9a', '#5b6ee1', tod));
    if (tod < 0.75) pendant(P, 380, -400, 540, 1 - clamp(tod * 1.3));
    // pictures climbing with the stairs
    for (let i = 0; i < 3; i++) frameArt(700 + i * 150, 560 - i * 110, 96, 76, ['#9fd0c8', '#e7c1c8', '#f0d9a8'][i], '#fff3d0', tod);
  });
  P.layer(0.94, () => {
    // staircase rising to the right
    const x0 = 600, sw = 86, sh = 76, n = 9;
    for (let i = n - 1; i >= 0; i--) {
      const x = x0 + i * sw, y = floorY - (i + 1) * sh + 10;
      c.fillStyle = shade(white, -0.1 - (i % 2) * 0.03); c.fillRect(x, y, 1700 - x, sh + 4);
      c.fillStyle = shade(run, -0.18); c.fillRect(x, y + 12, 1700 - x, sh - 8);
      c.fillStyle = run; c.fillRect(x, y, 1700 - x, 16);
      c.fillStyle = rgba('#ffffff', 0.1); c.fillRect(x, y, 1700 - x, 4);
    }
    // newel post, handrail and balusters
    for (let i = 0; i < n; i++) line(x0 + i * sw + 43, floorY - (i + 1) * sh + 10, x0 + i * sw + 43, floorY - (i + 1) * sh - 250, white, 9);
    c.strokeStyle = wood; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0 - 10, floorY - 330); c.lineTo(x0 + n * sw, floorY - 330 - n * sh); c.stroke();
    fillRR(x0 - 36, floorY - 350, 52, 364, 8, wood); circle(x0 - 10, floorY - 362, 30, wood);
  });
  P.layer(0.97, () => {
    // hall table with a phone lying on it and a small plant
    softShadow(360, floorY + 70, 170, 16, 0.3);
    fillRR(260, 1040, 220, 24, 6, wood); line(280, 1064, 274, floorY + 60, wood, 12); line(460, 1064, 466, floorY + 60, wood, 12); fillRR(276, 1064, 188, 50, 4, shade(wood, -0.15));
    plant(430, 980, 0.55, '#3f8a5a', '#f3ead6');
    const hT = S.since('hp:on'), hk = hT >= 0 ? clamp(hT / 0.3) : 0;
    if (hk > 0) glow(320, 1030, 120, '#a8c8ff', 0.4 * hk);
    c.save(); c.translate(320, 1036); c.transform(1, 0, -0.5, 0.3, 0, 0); fillRR(-32, -60, 64, 120, 10, '#1d1f29'); fillRR(-26, -52, 52, 104, 6, mix('#2b3040', '#dfeaff', hk)); c.restore();
    // the stain at the foot of the stairs
    const gT = S.since('stain:gone'), st = (s.stain ?? 0) * (gT >= 0 ? 1 - E.inOut(clamp(gT / 1.4)) : 1);
    if (st > 0) {
      c.save(); c.translate(s.stainX ?? 500, floorY + 150); c.scale(1, 0.34);
      c.fillStyle = rgba('#5a3a26', 0.62 * st); c.beginPath(); c.arc(0, 0, 58, 0, TAU); c.arc(46, 22, 34, 0, TAU); c.arc(-40, 30, 26, 0, TAU); c.fill();
      c.fillStyle = rgba('#3d2414', 0.5 * st); c.beginPath(); c.arc(4, 6, 30, 0, TAU); c.fill(); c.restore();
    }
    if (gT > 0.9 && gT < 2.6) { const k = (gT - 0.9) / 1.7; for (let i = 0; i < 4; i++) { const a = i * 1.7 + 0.4, r2 = 30 + k * 50; star4((s.stainX ?? 500) + Math.cos(a) * r2, floorY + 140 + Math.sin(a) * r2 * 0.4 - k * 30, 12 * (1 - k), rgba('#ffffff', 0.9 * (1 - k))); } }
    // the carpet machine and its coiled hose
    if (s.machine !== undefined) {
      const mx = s.machine, my = floorY + 110;
      softShadow(mx, my + 8, 150, 16, 0.3);
      fillRR(mx - 90, my - 190, 180, 180, 26, '#2a9d8f'); fillRR(mx - 90, my - 190, 180, 50, 22, shade('#2a9d8f', -0.2)); fillRR(mx - 30, my - 240, 60, 60, 12, '#2b2f3c');
      circle(mx - 60, my - 6, 26, '#2b2f3c'); circle(mx + 60, my - 6, 26, '#2b2f3c'); circle(mx - 60, my - 6, 9, '#8d97a3'); circle(mx + 60, my - 6, 9, '#8d97a3');
      c.strokeStyle = '#3a3f4a'; c.lineWidth = 14; for (let k = 0; k < 3; k++) { c.beginPath(); c.ellipse(mx + 190, my - 20 - k * 12, 78 - k * 8, 24 - k * 3, 0, 0, TAU); c.stroke(); }
    }
  });
}
function star4(x, y, r, col) { c.fillStyle = col; c.beginPath(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, rr2 = i % 2 ? r * 0.35 : r; c.lineTo(x + Math.cos(a) * rr2, y + Math.sin(a) * rr2); } c.closePath(); c.fill(); }

// ------------------------------------------------------------------ street: a row of shops, lamp posts, a van
// a bicycle standing on its wheels at (x, y) (the ground line); `upside` rests it on the saddle and the bars,
// `flat` squashes the rear tyre, `spin` turns the front wheel (an upside down bike after a push)
export function bicycle(x, y, sc, col, o = {}) {
  const k = o.k ?? 1, dk = mix('#0a0e1c', '#22252e', k), rim = mix('#0a0e1c', '#aeb6c0', k), R = 96;
  c.save(); c.translate(x, y); c.scale(sc, sc); if (o.upside) { c.scale(1, -1); c.translate(0, 256); }
  const wheel = (wx, flat, spin) => {
    c.save(); c.translate(wx, -R + (flat ? 9 : 0)); if (flat) c.scale(1.05, 0.9);
    c.strokeStyle = dk; c.lineWidth = 15; c.beginPath(); c.arc(0, 0, R - 8, 0, TAU); c.stroke();
    c.strokeStyle = rim; c.lineWidth = 3; c.rotate(spin || 0); for (let i = 0; i < 10; i++) { c.rotate(TAU / 10); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, R - 16); c.stroke(); }
    circle(0, 0, 9, rim); c.restore();
  };
  wheel(-150, o.flat, 0); wheel(150, false, o.spin ? P_t * 5 : 0);
  c.strokeStyle = col; c.lineWidth = 15; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(-150, -R); c.lineTo(-52, -206); c.lineTo(96, -206); c.lineTo(-10, -R); c.closePath(); c.stroke();
  c.beginPath(); c.moveTo(-52, -206); c.lineTo(-10, -R); c.moveTo(96, -206); c.lineTo(150, -R); c.moveTo(96, -206); c.lineTo(84, -246); c.stroke();
  line(-52, -206, -62, -236, dk, 10); fillRR(-100, -250, 78, 18, 9, dk);
  c.strokeStyle = dk; c.lineWidth = 11; c.beginPath(); c.moveTo(60, -250); c.lineTo(112, -250); c.stroke();
  circle(-10, -R, 18, rim); line(-10, -R, 14, -R + 34, dk, 8); fillRR(2, -R + 30, 34, 10, 4, dk);
  c.restore();
}
let P_t = 0;
const TRADE = ['plumber', 'salon', 'barber', 'sandwich', 'cafe', 'books', 'flowers', 'none', 'groomer', 'groomed', 'bakery', 'cleaner', 'roofer', 'electrician', 'landscaper', 'garage', 'painter', 'detailer', 'windows', 'mover', 'photo', 'driving', 'tailor', 'nails', 'repair', 'bike', 'icecream', 'snow'];
export function street(P) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const shops = s.shops || [];
  P_t = t;
  sky(P, { moonX: s.moonX ?? 760, moonY: 330, sunX: s.sunX, sunY: s.sunY });
  if (s.trail) trail(P); else if (s.nursery) nursery(P); else skyline(P, 900, { seed: s.seed || 21 });
  // neighbouring buildings behind the shop row
  if (!s.trail && !s.nursery && !s.park) P.layer(0.7, () => {
    const r = rng(s.seed || 3);
    for (let x = -700; x < 1800; x += 300) {
      const h = 820 + r() * 260, col = tc('#1b2547', '#7a5a72', '#c9b49a', tod);
      c.fillStyle = shade(col, (r() - 0.5) * 0.15); c.fillRect(x, 1200 - h, 290, h);
    }
  });
  // sidewalk and road
  if (s.trail || s.nursery) { /* these draw their own ground */ }
  else if (s.lawn) P.layer(0.95, () => {
    // a back yard: mown grass instead of the sidewalk and the road
    c.fillStyle = vgrad(1250, 1920, [tc('#1f3a2e', '#7f9a5a', '#9fcf74', tod), tc('#142a22', '#55724a', '#63a14c', tod)]); c.fillRect(-700, 1250, 2500, 800);
    c.fillStyle = rgba('#ffffff', 0.05); for (let x = -700; x < 1800; x += 260) c.fillRect(x, 1250, 130, 800);
    c.fillStyle = tc('#2a4a36', '#8faa66', '#b4dc86', tod); c.fillRect(-700, 1250, 2500, 14);
    const r = rng(s.seed || 3); c.strokeStyle = rgba('#000', 0.12); c.lineWidth = 4;
    for (let i = 0; i < 70; i++) { const gx = -650 + r() * 2300, gy = 1290 + r() * 560; c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx - 6, gy - 16); c.moveTo(gx + 8, gy); c.lineTo(gx + 12, gy - 14); c.stroke(); }
  });
  else P.layer(0.95, () => {
    c.fillStyle = tc('#2b3352', '#8a7880', '#d6cdbd', tod); c.fillRect(-700, 1250, 2500, 90);
    c.fillStyle = rgba('#000', 0.12); for (let x = -700; x < 1800; x += 120) c.fillRect(x, 1250, 4, 90);
    c.fillStyle = tc('#3c4566', '#a08e92', '#e9e0d0', tod); c.fillRect(-700, 1336, 2500, 18);
    c.fillStyle = vgrad(1354, 1920, [tc('#1a2036', '#5a4c5a', '#8a8a8e', tod), tc('#10152a', '#3a3040', '#6c6c72', tod)]); c.fillRect(-700, 1354, 2500, 700);
    c.fillStyle = rgba('#f2e6c0', 0.5); for (let x = -700; x < 1800; x += 220) c.fillRect(x + ((t * 0) % 220), 1640, 110, 12);
  });
  for (const sh of shops) shopfront(P, sh);
  // `trees: [{x, s, color}]` round trees behind the scene (give `color` for autumn); `leaves: colour` lets leaves fall
  if (s.trees) P.layer(0.9, () => {
    for (const q of s.trees) {
      const k = q.s ?? 1, col = q.color || tc('#1f3a2e', '#5f8a5a', '#5aa35a', tod), sw = Math.sin(t * 0.8 + q.x) * 6 * k;
      fillRR(q.x - 16 * k, 1270 - 330 * k, 32 * k, 340 * k, 8, tc('#2a2028', '#5a4034', '#6f4e38', tod));
      for (const [dx, dy, r] of [[0, -470, 150], [-110, -390, 120], [110, -400, 124], [-30, -330, 110], [60, -540, 100]]) circle(q.x + dx * k + sw, 1270 + dy * k, r * k, shade(col, (dx + dy) % 3 ? 0 : 0.06));
      c.fillStyle = rgba('#ffffff', 0.08); c.beginPath(); c.arc(q.x - 40 * k + sw, 1270 - 500 * k, 90 * k, 0, TAU); c.fill();
    }
  });
  if (s.leaves) { const fall = (z, n, seed, sz) => P.layer(z, () => { const r = rng(seed); for (let i = 0; i < n; i++) { const fx = r() * 2300 - 600, sp = 60 + r() * 70, ph = r() * 2400, fy = ((ph + t * sp) % 2400) - 300, sw = Math.sin(t * (0.8 + r()) + i) * 46; c.save(); c.translate(fx + sw, fy); c.rotate(t * (0.6 + r()) + i); c.fillStyle = shade(s.leaves, (r() - 0.5) * 0.3); c.beginPath(); c.ellipse(0, 0, sz, sz * 0.5, 0, 0, TAU); c.fill(); c.restore(); } }); fall(0.92, 18, 51, 11); fall(1.22, 10, 67, 17); }
  // `deck: {x, w, y, built, rail}` a wooden deck on the lawn (`built` 0..1 of the boards laid from the left; 0 is only
  // stakes and a string outline; `rail: true` adds the railing); a figure stands on it at `y + 8`
  if (s.deck) P.layer(s.deck.z ?? 0.99, () => {
    const q = s.deck, x = q.x ?? 120, w = q.w ?? 760, y = q.y ?? 1440, bt = q.built ?? 1, wood = tc('#5a4636', '#b98a5e', '#d6a56e', tod), n = Math.round(w / 76);
    if (bt <= 0) { for (const sx of [x, x + w]) for (const sy of [y - 20, y + 90]) line(sx, sy, sx, sy - 70, shade(wood, -0.3), 10); c.strokeStyle = rgba('#ffffff', 0.7); c.lineWidth = 3; c.strokeRect(x, y - 78, w, 100); return; }
    softShadow(x + w / 2, y + 96, w * 0.55, 20, 0.3);
    for (let i = 0; i <= n; i += 2) fillRR(x + i * (w - 24) / n, y + 10, 24, 86, 4, shade(wood, -0.38));
    fillRR(x - 8, y + 26, w + 16, 22, 4, shade(wood, -0.28));
    const nb = Math.max(1, Math.round(n * bt));
    for (let i = 0; i < nb; i++) { fillRR(x + i * w / n, y - 14, w / n - 5, 30, 4, i % 2 ? wood : shade(wood, 0.07)); }
    if (bt < 1) { for (let i = nb; i < n; i += 2) line(x + i * w / n + 20, y + 4, x + i * w / n + 20, y + 30, shade(wood, -0.4), 8); c.save(); c.translate(x + nb * w / n + 60, y - 22); c.rotate(-0.1); for (let k2 = 0; k2 < 3; k2++) fillRR(0, -k2 * 16, 250, 14, 3, shade(wood, 0.05 + k2 * 0.04)); c.restore(); }
    if (q.rail && bt >= 1) { for (let i = 0; i <= n; i += 2) fillRR(x + i * (w - 16) / n, y - 190, 16, 180, 4, shade(wood, -0.15)); fillRR(x - 8, y - 204, w + 16, 22, 6, shade(wood, 0.1)); fillRR(x - 4, y - 110, w + 8, 12, 4, shade(wood, -0.1)); }
  });
  // `pool: {x, w, y, h, cover, lit}`: a back yard pool with a ladder, a float ring and a diving board on the right
  // (stand a figure on the board at `x + w - 150, y - 54`); `cover` 0..1 is the winter cover still on, from the left
  if (s.pool) {
    const q = s.pool, px = q.x ?? 60, pw = q.w ?? 760, py = q.y ?? 1440, ph = q.h ?? 320, cov = q.cover ?? 0, night = 1 - clamp(tod * 1.6);
    P.layer(0.97, () => {
      fillRR(px - 22, py - 16, pw + 44, ph + 34, 64, tc('#5a6688', '#d9cbb8', '#efe9dc', tod));
      c.save(); rr(px, py, pw, ph, 50); c.clip();
      c.fillStyle = vgrad(py, py + ph, [tc('#1c5a80', '#4aa6bc', '#5ccbe2', tod), tc('#123f66', '#2f86a6', '#2fa3c9', tod)]); c.fillRect(px, py, pw, ph);
      if (q.lit && night > 0) { glow(px + pw * 0.5, py + ph * 0.6, pw * 0.6, '#7fe6ff', 0.55 * night); }
      c.strokeStyle = rgba('#ffffff', 0.35); c.lineWidth = 5; c.lineCap = 'round';
      for (let i = 0; i < 9; i++) { const ry = py + 30 + (i * 53) % (ph - 50), rx = px + ((i * 197 + t * 26) % (pw + 120)) - 60; c.beginPath(); c.moveTo(rx, ry); c.quadraticCurveTo(rx + 30, ry - 8, rx + 60, ry); c.stroke(); }
      c.fillStyle = rgba('#000', 0.14); c.fillRect(px, py, pw, 16);
      if (cov > 0) { const cw = pw * cov; c.fillStyle = tc('#24384a', '#3f6272', '#3d6b7c', tod); c.fillRect(px, py, cw, ph); c.fillStyle = rgba('#000', 0.14); for (let x2 = px + 40; x2 < px + cw; x2 += 70) c.fillRect(x2, py, 5, ph); fillRR(px + cw - 26, py - 8, 52, ph + 16, 26, tc('#31506a', '#5a8698', '#5f93a6', tod)); c.fillStyle = rgba('#ffffff', 0.18); c.fillRect(px + cw - 12, py - 8, 8, ph + 16); }
      else { const fx = px + pw * 0.42 + Math.sin(t * 0.5) * 30, fy = py + ph * 0.5 + Math.sin(t * 0.8) * 8; c.strokeStyle = '#f08ab0'; c.lineWidth = 26; c.beginPath(); c.ellipse(fx, fy, 60, 26, 0, 0, TAU); c.stroke(); c.strokeStyle = rgba('#ffffff', 0.5); c.lineWidth = 6; c.beginPath(); c.ellipse(fx, fy - 4, 62, 24, 0, 3.4, 5.2); c.stroke(); }
      c.restore();
      // ladder
      c.strokeStyle = '#c9d2dc'; c.lineWidth = 10; c.lineCap = 'round';
      for (const lx of [px + 70, px + 120]) { c.beginPath(); c.moveTo(lx, py + 60); c.lineTo(lx, py - 50); c.quadraticCurveTo(lx, py - 86, lx - 34, py - 86); c.stroke(); }
    });
    P.layer(0.985, () => {
      const bx = px + pw;
      fillRR(bx + 40, py - 36, 170, 100, 12, '#8d97a3'); fillRR(bx + 40, py - 36, 170, 22, 10, '#a9b2bd');
      c.strokeStyle = '#c9d2dc'; c.lineWidth = 12; c.lineCap = 'round'; c.lineJoin = 'round';
      for (const rx of [bx + 70, bx + 180]) { c.beginPath(); c.moveTo(rx, py - 40); c.lineTo(rx, py - 170); c.quadraticCurveTo(rx, py - 200, rx - 40, py - 200); c.lineTo(rx - 90, py - 200); c.stroke(); }
      softShadow(bx - 90, py + 60, 190, 14, 0.28);
      fillRR(bx - 250, py - 56, 470, 26, 10, '#f6f3ec'); fillRR(bx - 250, py - 56, 190, 26, 10, s.accent || '#1ea7c9'); c.fillStyle = rgba('#000', 0.12); c.fillRect(bx - 240, py - 34, 450, 5);
    });
  }
  // `snow: true`: a winter night: snow on the ground and the kerb, flakes falling at two depths
  if (s.snow) {
    const sc = tc('#9fb0d4', '#e2dfe8', '#f6f8fb', tod);
    P.layer(0.955, () => {
      c.fillStyle = sc; c.fillRect(-700, 1246, 2500, 112);
      c.fillStyle = rgba('#ffffff', 0.10); c.fillRect(-700, 1358, 2500, 700);
      const r = rng(77); c.fillStyle = sc; for (let x2 = -700; x2 < 1800; x2 += 150 + r() * 120) { ellipse(x2, 1252, 110 + r() * 80, 20 + r() * 16); c.fill(); }
      c.fillStyle = rgba('#5a6a90', 0.25); c.fillRect(-700, 1352, 2500, 6);
    });
    const flakes = (z, n, seed, sz) => P.layer(z, () => { const r = rng(seed); for (let i = 0; i < n; i++) { const fx = r() * 2300 - 600, sp = 90 + r() * 110, ph = r() * 2400, fy = ((ph + t * sp) % 2400) - 300, sw = Math.sin(t * (0.6 + r()) + i) * 22; circle(fx + sw, fy, sz * (0.6 + r() * 0.8), rgba('#ffffff', 0.55 + r() * 0.4)); } });
    flakes(0.75, 90, 31, 4); flakes(1.25, 46, 47, 8);
  }
  // `rain: true`: streaks at two depths
  if (s.rain) {
    const drops = (z, n, seed, len) => P.layer(z, () => { const r = rng(seed); c.strokeStyle = rgba('#cfe0ff', z > 1 ? 0.3 : 0.24); c.lineWidth = z > 1 ? 3 : 2; c.lineCap = 'round';
      for (let i = 0; i < n; i++) { const fx = r() * 2300 - 600, sp = 1300 + r() * 500, ph = r() * 2400, fy = ((ph + t * sp) % 2400) - 300; c.beginPath(); c.moveTo(fx, fy); c.lineTo(fx - len * 0.18, fy + len); c.stroke(); } });
    drops(0.8, 110, 33, 46); drops(1.2, 50, 49, 70);
  }
  // lamp posts
  for (const lx of s.lamps || [-60, 1060]) {
    P.layer(1.15, () => {
      const night = 1 - clamp(tod * 1.8);
      line(lx, 560, lx, 1380, '#151a2a', 18);
      c.strokeStyle = '#151a2a'; c.lineWidth = 12; c.beginPath(); c.moveTo(lx, 590); c.quadraticCurveTo(lx, 520, lx + 80, 520); c.stroke();
      fillRR(lx + 50, 516, 80, 26, 10, '#151a2a');
      if (night > 0) { ellipse(lx + 90, 548, 30, 8, rgba('#ffe0a0', night)); beam(lx + 90, 550, 50, 700, 820, '#ffd590', 0.2 * night); glow(lx + 90, 560, 300, '#ffd590', 0.4 * night); glow(lx + 90, 1300, 380, '#ffc978', 0.22 * night); }
    });
  }
  // a bus stop: `stop: {x, color}` a glass shelter with a bench and a round sign on a pole
  if (s.stop) P.layer(1.01, () => {
    const x = s.stop.x, dk = tc('#141a2c', '#4a4250', '#5b6472', tod), ac = s.stop.color || '#3d5a98';
    fillRR(x - 170, 944, 300, 300, 6, rgba('#cfe6f2', 0.16)); c.strokeStyle = rgba('#ffffff', 0.25); c.lineWidth = 3; rr(x - 170, 944, 300, 300, 6); c.stroke();
    line(x - 170, 930, x - 170, 1336, dk, 14); line(x + 130, 930, x + 130, 1336, dk, 14); fillRR(x - 200, 902, 370, 34, 10, mix(ac, '#121833', 0.35 * (1 - tod))); c.fillStyle = rgba('#ffffff', 0.18); c.fillRect(x - 196, 904, 362, 6);
    fillRR(x - 130, 1226, 220, 20, 6, tc('#3a3040', '#8a6a52', '#b98a5e', tod)); line(x - 110, 1246, x - 110, 1336, dk, 10); line(x + 70, 1246, x + 70, 1336, dk, 10);
    line(x + 230, 760, x + 230, 1340, dk, 12); circle(x + 230, 740, 52, ac); fillRR(x + 202, 716, 56, 40, 10, '#ffffff'); fillRR(x + 208, 722, 44, 16, 4, ac); circle(x + 214, 760, 7, '#ffffff'); circle(x + 246, 760, 7, '#ffffff');
  });
  if (s.van) van(P, s.van);
  if (s.van2) van(P, { id: 'van2', ...s.van2 }); // a second van with its own events `van2:arrive`, `van2:leave`
  if (s.car) car(P, s.car);
  if (s.drive) buriedDrive(P);  // set 16: a yard buried in snow, a truck with a blade clears it
  if (s.cardoor) carDoor(P);    // set 16: the parked car's rear door opens and shuts
  // `junk: [{kind: "couch" "fridge", x, y, z, color, tilt}]`: things at the kerb on moving day (a fridge with `dolly: true` leans on a hand truck)
  for (const q of s.junk || []) P.layer(q.z ?? 0.99, () => { const x = q.x, y = q.y ?? 1640;
    if (q.kind === 'couch') { const col = q.color || '#8a6f8f', cc = tc(shade(col, -0.5), shade(col, -0.12), col, tod); softShadow(x, y + 4, 230, 16, 0.3);
      fillRR(x - 190, y - 190, 380, 150, 34, cc); fillRR(x - 220, y - 140, 80, 140, 28, shade(cc, -0.1)); fillRR(x + 140, y - 140, 80, 140, 28, shade(cc, -0.1)); fillRR(x - 150, y - 110, 150, 62, 20, shade(cc, 0.08)); fillRR(x, y - 110, 150, 62, 20, shade(cc, 0.08)); fillRR(x - 190, y - 50, 380, 44, 12, shade(cc, -0.16)); fillRR(x - 176, y - 10, 22, 14, 3, '#2b2f3c'); fillRR(x + 154, y - 10, 22, 14, 3, '#2b2f3c'); }
    else { const w = tc('#7d8698', '#d6dae2', '#f1f3f6', tod); c.save(); c.translate(x, y); c.rotate(q.tilt ?? (q.dolly ? -0.16 : 0)); softShadow(0, 4, 110, 12, 0.3);
      if (q.dolly) { line(96, 0, 96, -330, '#d9483b', 10); line(60, -2, 110, -2, '#d9483b', 12); circle(98, -14, 22, '#2b2f3c'); circle(98, -14, 8, '#8d97a3'); }
      fillRR(-84, -350, 168, 350, 12, w); fillRR(-84, -350, 168, 112, 12, shade(w, 0.04)); line(-84, -238, 84, -238, shade(w, -0.2), 4); fillRR(-66, -290, 10, 40, 4, shade(w, -0.3)); fillRR(-66, -220, 10, 70, 4, shade(w, -0.3)); c.restore(); } });
  // `scaffold: {x, y, w, h, stack}`: two bays of scaffolding with a plank deck at `y - h` (a figure stands there); `stack: true` adds a stone chimney up the wall beside it
  if (s.scaffold) P.layer(s.scaffold.z ?? 1, () => { const q = s.scaffold, x = q.x ?? 260, y = q.y ?? 1640, w = q.w ?? 420, h = q.h ?? 420, pole = tc('#4a5060', '#8d97a3', '#a9b2bd', tod), wood = tc('#5a4636', '#b98a5e', '#d6a56e', tod);
    if (q.stack) { const sx = x + w + 20, sw = 190, rs = rng(23), cols = [tc('#3c3a44', '#8a8378', '#a39c90', tod), tc('#46424a', '#a39684', '#beb09c', tod), tc('#34323c', '#787068', '#8d867e', tod)]; fillRR(sx - 6, 250, sw + 12, y - 250, 6, tc('#22202a', '#5a544e', '#6e6860', tod));
      for (let yy = 258; yy < y - 30; yy += 56) { let xx = sx - rs() * 20; while (xx < sx + sw - 8) { const ww = 56 + rs() * 50, w2 = Math.min(ww - 7, sx + sw - xx); if (w2 > 16) fillRR(Math.max(sx, xx), yy, w2 - Math.max(0, sx - xx), 48, 20, cols[Math.floor(rs() * 3)]); xx += ww; } } fillRR(sx - 16, 232, sw + 32, 30, 6, tc('#22202a', '#5a544e', '#6e6860', tod)); }
    for (const px of [x, x + w / 2, x + w]) line(px, y, px, y - h - 190, pole, 12);
    const tiers = Math.max(1, Math.round(h / 380)), th = h / tiers; // one cross-braced tier for every 380 or so of height
    for (let k2 = 0; k2 < tiers; k2++) { const y1 = y - k2 * th - 20, y2 = y - (k2 + 1) * th + 30; for (const [x1, x2] of [[x, x + w / 2], [x + w / 2, x + w]]) { line(x1, y1, x2, y2, rgba(pole, 0.8), 7); line(x2, y1, x1, y2, rgba(pole, 0.8), 7); } if (k2) line(x - 10, y - k2 * th, x + w + 10, y - k2 * th, pole, 8); }
    line(x - 10, y - h - 180, x + w + 10, y - h - 180, pole, 9); line(x - 10, y - h - 96, x + w + 10, y - h - 96, pole, 7);
    fillRR(x - 26, y - h, w + 52, 22, 5, wood); fillRR(x - 26, y - h, w + 52, 7, 4, shade(wood, 0.1));
    for (const px of [x, x + w]) fillRR(px - 22, y - 8, 44, 12, 3, shade(pole, -0.3)); });
  // `stump: {x, y, z}` a tree stump on the grass, rings on top
  if (s.stump) P.layer(s.stump.z ?? 0.99, () => {
    const q = s.stump, x = q.x ?? 700, y = q.y ?? 1440, w = tc('#3a2c28', '#7a5a44', '#8f6a4c', P.tod);
    softShadow(x, y, 130, 18, 0.35); fillRR(x - 70, y - 92, 140, 94, 10, w); poly([x - 68, y - 26, x - 108, y + 4, x - 56, y + 2], w); poly([x + 68, y - 26, x + 110, y + 2, x + 56, y + 2], w);
    ellipse(x, y - 92, 70, 20, tc('#6a5444', '#c9a57a', '#e0bf90', P.tod)); c.strokeStyle = rgba('#7a5a44', 0.7); c.lineWidth = 3;
    for (const r of [48, 28, 9]) { c.beginPath(); c.ellipse(x, y - 92, r, r * 0.28, 0, 0, TAU); c.stroke(); }
  });
  if (s.truck) foodtruck(P, s.truck);
  // `bike: {x, y, z, sc, color, upside, flat, spin, toX, dur}`: a bicycle; event `bike:go` rolls it to `toX`
  if (s.bike) P.layer(s.bike.z ?? 1.03, () => {
    const q = s.bike, gT = S.since('bike:go'), gk = gT >= 0 && q.toX !== undefined ? clamp(gT / (q.dur || 3)) : 0, bx = lerp(q.x, q.toX ?? q.x, gk);
    softShadow(bx, q.y + 4, 250 * (q.sc ?? 1), 18, 0.3);
    bicycle(bx, q.y, q.sc ?? 1, q.color || '#d9483b', { upside: q.upside, flat: q.flat, spin: q.spin || (gk > 0 && gk < 1) });
  });
  boxes(P);
  // a picket fence going up: `fence: {x, n, built, gap, y, z, color}`; the part still to build is a string line and stakes
  if (s.fence) P.layer(s.fence.z ?? 1.05, () => {
    const f = s.fence, y = f.y ?? 1480, gap = f.gap ?? 64, col = f.color || tc('#7a6a58', '#d2ae82', '#ecd3a2', tod), n = f.n ?? 14, built = f.built ?? n;
    if (built < n) { line(f.x + built * gap - 10, y - 150, f.x + n * gap, y - 150, rgba('#ffffff', 0.55), 3); for (let i = built + 3; i <= n; i += 4) line(f.x + i * gap, y, f.x + i * gap, y - 180, shade(col, -0.35), 10); }
    if (built > 0) for (const ry of [y - 84, y - 196]) fillRR(f.x - 12, ry, (built - 1) * gap + 70, 22, 6, shade(col, -0.25));
    for (let i = 0; i < built; i++) { const px = f.x + i * gap; poly([px, y, px, y - 236, px + 23, y - 266, px + 46, y - 236, px + 46, y], i % 2 ? col : shade(col, 0.07)); c.fillStyle = rgba('#000', 0.1); c.fillRect(px + 38, y - 236, 8, 236); }
    c.fillStyle = rgba('#000', 0.12); c.fillRect(f.x - 12, y - 4, built * gap + 10, 8);
  });
  // a phone lying in the grass: `gphone: {x, y, ringing}`; events gp:ring, gp:quiet
  if (s.gphone) P.layer(s.gphone.z ?? 1.07, () => {
    const g = s.gphone, ring = (g.ringing || S.since('gp:ring') >= 0) && S.since('gp:quiet') < 0, sh = ring ? Math.sin(t * 48) * 4 : 0;
    if (ring) { glow(g.x, g.y - 10, 200, '#9fd0ff', 0.5); for (let k = 0; k < 3; k++) { const ph = (t * 1.6 + k / 3) % 1; c.strokeStyle = rgba('#e6f3ff', 0.85 * (1 - ph)); c.lineWidth = 5; c.beginPath(); c.arc(g.x, g.y - 6, 50 + ph * 110, -2.5, -0.64); c.stroke(); } }
    c.save(); c.translate(g.x + sh, g.y); c.rotate(-0.16); softShadow(0, 22, 60, 8, 0.3); fillRR(-58, -26, 116, 52, 12, '#17161d'); fillRR(-51, -20, 102, 40, 8, ring ? '#cfe6ff' : '#2d3448'); c.restore();
  });
}
// a trailhead in the woods (`trail: true` on the street): far hills, two rows of pines, grass with a dirt path, a
// map board on two posts (`board: x`, no words), a fallen log to sit on (`log: x`; a figure sits at `y: 1474`)
function trail(P) {
  const s = P.set, tod = P.tod, t = P.t;
  P.layer(0.3, () => {
    c.fillStyle = tc('#101a34', '#6a6a8a', '#8fb5a0', tod); c.beginPath(); c.moveTo(-700, 1300);
    for (let x = -700; x <= 1800; x += 100) c.lineTo(x, 900 - Math.sin(x * 0.003 + 1) * 90 - Math.sin(x * 0.009) * 30); c.lineTo(1800, 1300); c.fill();
  });
  const pines = (z, seed, base, hmin, hvar, col, step) => P.layer(z, () => {
    const r = rng(seed);
    for (let x = -700; x < 1800; x += step * (0.7 + r() * 0.6)) {
      const h = hmin + r() * hvar, w = h * 0.3, sway = Math.sin(t * 0.7 + x) * 5;
      fillRR(x - 9, base - h * 0.2, 18, h * 0.2 + 12, 4, shade(col, -0.45));
      for (let k = 0; k < 4; k++) { const yy = base - h * 0.14 - k * h * 0.2, ww = w * (1 - k * 0.2); poly([x - ww, yy, x + sway * (k + 1) / 4, yy - h * 0.34, x + ww, yy], shade(col, k * 0.045)); }
    }
  });
  pines(0.5, 11, 1200, 380, 220, tc('#14233a', '#4a5f6a', '#5a9a78', tod), 120);
  pines(0.75, 23, 1290, 620, 300, tc('#0f1c2e', '#3a5058', '#3f7d5a', tod), 230);
  P.layer(0.95, () => {
    c.fillStyle = vgrad(1250, 1920, [tc('#1f3a2e', '#7f9a5a', '#a5cf78', tod), tc('#142a22', '#55724a', '#6aa350', tod)]); c.fillRect(-700, 1250, 2500, 800);
    c.fillStyle = tc('#3a3340', '#b79a78', '#dcc49c', tod); c.beginPath(); c.moveTo(60, 2000); c.bezierCurveTo(160, 1700, 700, 1560, 600, 1420); c.bezierCurveTo(540, 1330, 320, 1290, 250, 1256);
    c.lineTo(360, 1256); c.bezierCurveTo(520, 1290, 860, 1330, 940, 1440); c.bezierCurveTo(1080, 1620, 820, 1760, 960, 2000); c.closePath(); c.fill();
    const r = rng(s.seed || 3); c.strokeStyle = rgba('#000', 0.13); c.lineWidth = 4;
    for (let i = 0; i < 60; i++) { const gx = -650 + r() * 2300, gy = 1290 + r() * 560; c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx - 6, gy - 18); c.moveTo(gx + 8, gy); c.lineTo(gx + 12, gy - 15); c.stroke(); }
    for (let i = 0; i < 9; i++) { const gx = 300 + r() * 560, gy = 1500 + r() * 380; ellipse(gx, gy, 16 + r() * 12, 7, rgba('#000', 0.1)); }
  });
  if (s.board !== undefined) P.layer(1.0, () => {
    const x = s.board, wood = tc('#4a3c34', '#8a6a4e', '#a67c52', tod);
    line(x - 120, 1330, x - 120, 980, wood, 18); line(x + 120, 1330, x + 120, 980, wood, 18);
    poly([x - 170, 990, x, 930, x + 170, 990, x + 170, 1010, x - 170, 1010], shade(wood, -0.25));
    fillRR(x - 130, 1020, 260, 190, 8, tc('#8a8478', '#e2d6c0', '#f3ead6', tod));
    c.strokeStyle = '#5a9a78'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - 100, 1180); c.bezierCurveTo(x - 60, 1100, x - 10, 1160, x + 30, 1090); c.bezierCurveTo(x + 50, 1060, x + 80, 1070, x + 100, 1046); c.stroke();
    circle(x - 100, 1180, 10, s.accent || '#d9483b'); poly([x + 60, 1180, x + 82, 1140, x + 104, 1180], '#5a9a78'); poly([x + 20, 1186, x + 38, 1154, x + 56, 1186], '#5a9a78');
  });
  if (s.log !== undefined) P.layer(1.02, () => {
    const x = s.log, bark = tc('#3a2c28', '#7a5a44', '#8f6a4c', tod);
    softShadow(x, 1500, 240, 18, 0.3);
    fillRR(x - 220, 1424, 440, 76, 38, bark); c.fillStyle = rgba('#000', 0.12); c.fillRect(x - 190, 1474, 380, 10);
    ellipse(x + 200, 1462, 26, 38, shade(bark, 0.3)); c.strokeStyle = shade(bark, -0.2); c.lineWidth = 4; c.beginPath(); c.ellipse(x + 200, 1462, 13, 20, 0, 0, TAU); c.stroke();
    line(x - 120, 1424, x - 150, 1386, bark, 12);
  });
  // `sitter: {x, pants, shoe}`: the legs of a figure sitting on the log (place the figure with pose sit at y 1650)
  if (s.sitter) P.layer(1.04, () => {
    const q = s.sitter;
    for (const dx of [-36, 36]) { fillRR(q.x + dx - 24, 1408, 48, 60, 22, q.pants || '#2b2f3c'); fillRR(q.x + dx - 20, 1440, 40, 96, 16, shade(q.pants || '#2b2f3c', -0.12)); fillRR(q.x + dx - 26, 1524, 58, 26, 12, q.shoe || '#f3ead6'); }
  });
}
// a garden centre (`nursery: true` on the street): a glass greenhouse behind, a hanging sign (`sign` words), gravel,
// two rows of benches full of plants in pots (a figure walks between them at `y: 1450`); `water: x` a watering can
function nursery(P) {
  const s = P.set, tod = P.tod, t = P.t;
  skyline(P, 940, { seed: s.seed || 21, hmul: 0.4 });
  P.layer(0.7, () => {
    const fr = tc('#2a3350', '#b9b0a0', '#f3efe6', tod), gl = tc('#1c2c48', '#9cc0b4', '#bfe3dc', tod);
    for (let i = 0; i < 3; i++) {
      const x = -520 + i * 640, w = 620;
      c.fillStyle = gl; c.beginPath(); c.moveTo(x, 1260); c.lineTo(x, 760); c.lineTo(x + w / 2, 560); c.lineTo(x + w, 760); c.lineTo(x + w, 1260); c.fill();
      const r = rng(7 + i); for (let k = 0; k < 9; k++) { const px = x + 40 + r() * (w - 80), h = 120 + r() * 260; c.fillStyle = rgba(tc('#12301f', '#3f7a4a', '#4f9a5a', tod), 0.55); c.beginPath(); c.ellipse(px, 1260 - h * 0.5, 34 + r() * 30, h * 0.5, 0, 0, TAU); c.fill(); }
      c.strokeStyle = fr; c.lineWidth = 12; c.lineJoin = 'round'; c.beginPath(); c.moveTo(x, 1260); c.lineTo(x, 760); c.lineTo(x + w / 2, 560); c.lineTo(x + w, 760); c.lineTo(x + w, 1260); c.stroke();
      c.lineWidth = 6; for (let k = 1; k < 5; k++) { c.beginPath(); c.moveTo(x + k * w / 5, 1260); c.lineTo(x + k * w / 5, 760 - (1 - Math.abs(k / 5 - 0.5) * 2) * 200); c.stroke(); } line(x, 760, x + w, 760, fr, 6); line(x, 1010, x + w, 1010, fr, 6);
      c.fillStyle = rgba('#ffffff', 0.10); poly([x + 60, 760, x + 150, 760, x + 60, 1260, x - 30, 1260]);
    }
  });
  if (s.sign) P.layer(0.9, () => {
    const x = s.signX ?? 540, wood = tc('#3a2c28', '#7a5a44', '#8f6a4c', tod), w = tw(s.sign, 58, 600, FONT.display) + 90;
    line(x - w / 2 + 30, 660, x - w / 2 + 30, 1270, wood, 18); line(x + w / 2 - 30, 660, x + w / 2 - 30, 1270, wood, 18);
    fillRR(x - w / 2, 680, w, 120, 14, tc('#1f3a2e', '#2f5a3e', '#2f6a44', tod)); text(s.sign, x, 762, { size: 58, weight: 600, fam: FONT.display, color: '#f3ead6', align: 'center' });
  });
  P.layer(0.95, () => {
    c.fillStyle = vgrad(1250, 1920, [tc('#2a2c3a', '#a89a88', '#d9cdb8', tod), tc('#1c1e2a', '#7a6e62', '#b9ab94', tod)]); c.fillRect(-700, 1250, 2500, 800);
    const r = rng(s.seed || 3); for (let i = 0; i < 160; i++) { ellipse(-650 + r() * 2300, 1270 + r() * 620, 5 + r() * 6, 3, rgba('#000', 0.08 + r() * 0.06)); }
  });
  const bench = (z, y, seed, x0, x1) => P.layer(z, () => {
    const wood = tc('#4a3c34', '#8a6a4e', '#a67c52', tod), r = rng(seed);
    softShadow((x0 + x1) / 2, y + 96, (x1 - x0) * 0.55, 18, 0.28);
    for (let x = x0 + 40; x < x1; x += 260) fillRR(x, y, 26, 96, 4, shade(wood, -0.3));
    fillRR(x0, y - 22, x1 - x0, 30, 6, wood); c.fillStyle = rgba('#000', 0.14); c.fillRect(x0, y + 4, x1 - x0, 6);
    for (let x = x0 + 46; x < x1 - 30; x += 78) {
      const kind = Math.floor(r() * 3), sw = Math.sin(t * 1.1 + x) * 3, pot = ['#c9714f', '#b9623f', '#d98a5f'][Math.floor(r() * 3)];
      poly([x - 26, y - 70, x + 26, y - 70, x + 20, y - 22, x - 20, y - 22], pot); fillRR(x - 30, y - 78, 60, 14, 4, shade(pot, 0.12));
      const g = tc('#1f4a30', '#4a8a52', '#4fa35a', tod);
      if (kind === 0) { for (let k = -2; k <= 2; k++) { c.strokeStyle = shade(g, k * 0.04); c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y - 76); c.quadraticCurveTo(x + k * 14 + sw, y - 130, x + k * 26 + sw, y - 160 - (2 - Math.abs(k)) * 18); c.stroke(); } }
      else if (kind === 1) { circle(x + sw, y - 116, 36, g); circle(x - 22 + sw, y - 100, 24, shade(g, 0.06)); circle(x + 24 + sw, y - 98, 22, shade(g, -0.06)); for (let k = 0; k < 4; k++) flower(x - 22 + k * 15 + sw, y - 126 + (k % 2) * 14, 9, PETAL[(seed + k + Math.floor(x)) % 6]); }
      else { line(x, y - 76, x + sw, y - 150, shade(g, -0.1), 6); flower(x + sw, y - 160, 20, PETAL[(seed + Math.floor(x / 78)) % 6]); c.fillStyle = g; c.beginPath(); c.ellipse(x - 14, y - 104, 16, 7, -0.5, 0, TAU); c.fill(); c.beginPath(); c.ellipse(x + 14, y - 112, 16, 7, 0.5, 0, TAU); c.fill(); }
    }
  });
  bench(0.98, 1330, 5, -260, 1340); bench(1.08, 1640, 9, -420, s.gapX ?? 380); bench(1.08, 1640, 13, (s.gapX ?? 380) + 330, 1500);
  if (s.water !== undefined) P.layer(1.03, () => {
    const x = s.water, y = 1452, col = s.canColor || '#3f8a96';
    softShadow(x, y, 70, 10, 0.25); fillRR(x - 40, y - 76, 80, 76, 10, col); c.strokeStyle = col; c.lineWidth = 9; c.beginPath(); c.arc(x - 40, y - 40, 28, 1.57, 4.71); c.stroke(); c.beginPath(); c.moveTo(x + 38, y - 30); c.lineTo(x + 92, y - 86); c.stroke(); fillRR(x + 82, y - 100, 26, 16, 5, shade(col, 0.15));
  });
}
// a food truck (`truck: {x, y, z, sc, word, open, body, stripe, awning}`; `z` is only the layer, `sc` the size): a serving hatch with an awning when `open`,
// a shutter when closed; event `truck:open` lifts the shutter
export function foodtruck(P, o) {
  const tod = P.tod, t = P.t, S = P.S, oT = S.since('truck:open'), op = o.open ? 1 : oT >= 0 ? E.out(clamp(oT / 0.6)) : 0;
  P.layer(o.z ?? 1.08, () => {
    const body = o.body || '#f4efe4', st = o.stripe || '#e2572b';
    c.save(); c.translate(o.x ?? 520, o.y ?? 1640); c.scale(o.sc ?? 1, o.sc ?? 1);
    softShadow(0, 0, 400, 30, 0.42);
    fillRR(-380, -470, 620, 430, 26, body); poly([240, -360, 330, -360, 392, -230, 392, -40, 240, -40], body);
    poly([256, -340, 322, -340, 372, -232, 256, -232], tc('#2b3a5e', '#e8b48a', '#a9d3e6', tod));
    c.fillStyle = st; c.fillRect(-380, -150, 772, 46); c.fillStyle = rgba('#000', 0.12); c.fillRect(-380, -62, 772, 22);
    // the hatch
    const hx = -320, hy = -410, hw = 420, hh = 200;
    fillRR(hx, hy, hw, hh, 10, mix('#2b2f3c', '#ffd9a0', op * (0.55 + 0.45 * (1 - tod) + 0.2)));
    if (op > 0.5) { for (let i = 0; i < 4; i++) { fillRR(hx + 40 + i * 92, hy + hh - 60, 50, 60, 8, ['#d9483b', '#e2ad4b', '#5a9a3a', '#f3ead6'][i]); circle(hx + 65 + i * 92, hy + hh - 64, 16, shade(['#d9483b', '#e2ad4b', '#5a9a3a', '#f3ead6'][i], -0.15)); } }
    if (op < 1) { c.save(); c.beginPath(); c.rect(hx, hy, hw, hh * (1 - op)); c.clip(); fillRR(hx, hy, hw, hh, 10, '#b9bec6'); c.fillStyle = rgba('#000', 0.12); for (let yy = hy + 14; yy < hy + hh; yy += 22) c.fillRect(hx, yy, hw, 4); c.restore(); }
    c.strokeStyle = shade(body, -0.25); c.lineWidth = 8; rr(hx, hy, hw, hh, 10); c.stroke();
    fillRR(hx - 14, hy + hh - 4, hw + 28, 18, 6, shade(body, -0.2));
    if (op > 0) { const a = op * 0.9, n = 6; c.save(); c.beginPath(); c.moveTo(hx - 10, hy - 6); c.lineTo(hx + hw + 10, hy - 6); c.lineTo(hx + hw + 10 + 30 * a, hy - 6 + 110 * a); c.lineTo(hx - 10 - 30 * a, hy - 6 + 110 * a); c.closePath(); c.fillStyle = o.awning || st; c.fill(); c.clip(); c.fillStyle = '#f6f0e6'; for (let i = 0; i < n; i += 2) { const x0 = hx - 40 + i * (hw + 80) / n; poly([x0, hy - 6, x0 + (hw + 80) / n, hy - 6, x0 + (hw + 80) / n, hy + 120, x0, hy + 120]); } c.restore(); }
    if (o.word) text(o.word, hx + hw / 2, -112, { size: 42, weight: 600, fam: FONT.display, color: '#fff7ef', align: 'center' });
    for (const wx of [-230, 250]) { circle(wx, -30, 58, '#1b1b22'); circle(wx, -30, 24, '#9aa4ae'); }
    fillRR(374, -130, 20, 34, 6, '#fff3cf');
    c.restore();
  });
}
// a small car with a roof sign (a driving school): `car: {x, y, z, body, stripe, sign}`
export function car(P, o) {
  const tod = P.tod;
  P.layer(o.z ?? 1.1, () => {
    const body = o.body || '#e9edf2', glass = tc('#2b3a5e', '#e8b48a', '#a9d3e6', tod);
    c.save(); c.translate(o.x ?? 500, o.y ?? 1620);
    softShadow(0, 0, 320, 28, 0.42);
    c.fillStyle = body; c.beginPath(); c.moveTo(-300, -40); c.lineTo(-300, -130); c.quadraticCurveTo(-292, -176, -236, -184); c.lineTo(-156, -272); c.quadraticCurveTo(-136, -294, -104, -294); c.lineTo(108, -294); c.quadraticCurveTo(140, -294, 166, -268); c.lineTo(238, -184); c.quadraticCurveTo(306, -172, 306, -112); c.lineTo(306, -40); c.closePath(); c.fill();
    poly([-140, -264, -22, -264, -22, -186, -208, -186], glass); poly([4, -264, 110, -264, 186, -186, 4, -186], glass);
    c.fillStyle = o.stripe || '#3f8a96'; c.fillRect(-300, -124, 606, 22);
    c.fillStyle = rgba('#000', 0.12); c.fillRect(-300, -60, 606, 20); line(-10, -180, -10, -60, rgba('#000', 0.16), 4);
    for (const wx of [-184, 192]) { circle(wx, -32, 56, '#1b1b22'); circle(wx, -32, 23, '#9aa4ae'); }
    if (o.hood) { poly([172, -190, 296, -178, 262, -338, 246, -336], shade(body, -0.12)); line(232, -180, 250, -300, '#2b2f3c', 5); } // `hood: true` the bonnet is up
    if (o.sign !== false) { fillRR(-56, -348, 112, 50, 10, o.sign || '#f2d36b'); fillRR(-30, -300, 60, 10, 3, '#2b2f3c'); }
    fillRR(288, -130, 20, 30, 6, '#fff3cf'); fillRR(-304, -130, 12, 30, 5, '#d9483b');
    const night = 1 - clamp(tod * 1.8); if (night > 0) glow(306, -112, 160, '#fff3cf', 0.4 * night);
    c.restore();
  });
}

export function shopfront(P, o) {
  const tod = P.tod, t = P.t, S = P.S;
  if (o.trade && !TRADE.includes(o.trade)) throw new Error(`unknown shop trade: ${o.trade}`);
  const x = o.x ?? 240, w = o.w ?? 600, z = o.z ?? 1;
  const facade = o.facade ? mix(o.facade, '#121833', 0.55 * (1 - tod)) : tc('#2c3a5e', '#a77a7a', '#e3cfb2', tod);
  const awn = o.awning || '#d9624a';
  // lit: 0 dark, 1 lights on; event `${o.id}:lit` turns it on
  let lit = o.lit ?? (o.open ? 1 : 0);
  const litT = o.id ? S.since(o.id + ':lit') : -1;
  if (litT >= 0) lit = Math.max(lit, E.out(clamp(litT / 0.4)));
  const ringT = o.id ? S.since(o.id + ':ring') : -1;
  const ansT = o.id ? S.since(o.id + ':answer') : -1;
  const ringing = (o.ringing || ringT >= 0) && !(o.id && S.since(o.id + ':quiet') >= 0) && ansT < 0;
  if (o.kind === 'house') { house(P, o, x, w, z, facade); return; }
  P.layer(z, () => {
    softShadow(x + w / 2, 1262, w * 0.6, 18, 0.35);
    // facade with an upper floor
    c.fillStyle = facade; c.fillRect(x, 360, w, 900);
    if (o.brick !== false) {
      c.strokeStyle = rgba('#000000', 0.12); c.lineWidth = 2; c.beginPath();
      for (let y = 380, r = 0; y < 900; y += 26, r++) { c.moveTo(x, y); c.lineTo(x + w, y); for (let bx = x + (r % 2) * 30; bx < x + w; bx += 60) { c.moveTo(bx, y); c.lineTo(bx, y + 26); } }
      c.stroke();
    }
    c.fillStyle = shade(facade, 0.12); c.fillRect(x - 14, 350, w + 28, 26);
    for (let i = 0; i < 2; i++) {
      const wx = x + w * 0.16 + i * w * 0.44, wy = 420;
      fillRR(wx, wy, w * 0.26, 170, 6, tc('#1a2140', '#e9b48a', '#a9d3e6', tod));
      const upLit = (o.upstairs ?? [0, 1])[i] && tod < 0.6;
      if (upLit) { fillRR(wx, wy, w * 0.26, 170, 6, rgba('#ffcf80', 0.85)); glow(wx + w * 0.13, wy + 85, 140, '#ffc978', 0.15); }
      c.strokeStyle = shade(facade, 0.25); c.lineWidth = 8; rr(wx, wy, w * 0.26, 170, 6); c.stroke();
    }
    // sign board (the shop's plain generic name)
    const sy = 650;
    fillRR(x + 30, sy, w - 60, 110, 12, o.signBg || tc('#141a30', '#2b2433', '#26314f', tod));
    if (o.sign) {
      const sz = Math.min(64, (w - 120) / Math.max(4, o.sign.length * 0.56));
      const signCol = o.signColor || '#f3ead6';
      if (lit > 0.05) glow(x + w / 2, sy + 55, w * 0.45, o.signGlow || '#ffd590', 0.18 * lit);
      text(o.sign, x + w / 2, sy + 55 + sz * 0.36, { size: sz, weight: 600, fam: FONT.display, color: mix(shade(signCol, -0.45), signCol, Math.max(lit, tod)), align: 'center', ls: 1 });
    }
    // awning (scalloped stripes)
    const ay = 770, ah = 90;
    c.save();
    c.beginPath(); c.moveTo(x + 10, ay); c.lineTo(x + w - 10, ay); c.lineTo(x + w + 20, ay + ah);
    const n = Math.max(5, Math.round(w / 70)), sw = (w + 40) / n;
    for (let i = n; i > 0; i--) c.arc(x - 20 + (i - 0.5) * sw, ay + ah, sw / 2, 0, Math.PI);
    c.closePath(); c.fillStyle = awn; c.fill(); c.clip();
    c.fillStyle = o.awning2 || '#f3ead6';
    for (let i = 0; i < n; i += 2) poly([x + 10 + i * (w - 20) / n, ay, x + 10 + (i + 1) * (w - 20) / n, ay, x - 20 + (i + 1) * sw, ay + ah + 40, x - 20 + i * sw, ay + ah + 40]);
    c.fillStyle = rgba('#000', 0.25 * (1 - tod)); c.fillRect(x - 30, ay, w + 60, ah + 60);
    c.restore();
    softShadow(x + w / 2, ay + ah + 26, w * 0.5, 16, 0.3);
    // shop window
    const wx = x + 40, wy = 900, ww = w * 0.62 - 40, wh = 300;
    const dark = tc('#0c1122', '#3a2d3a', '#5b6a78', tod);
    c.save(); rr(wx, wy, ww, wh, 6); c.clip();
    c.fillStyle = mix(dark, o.inside || '#f7d9a0', lit * 0.85); c.fillRect(wx, wy, ww, wh);
    tradeProps(o.trade || 'none', wx, wy, ww, wh, lit, tod, t);
    if (o.queue) {
      // a line of customers inside, seen through the window; event `<id>:count` ticks them off one by one
      const cT = o.id ? S.since(o.id + ':count') : -1;
      for (let i = o.queue - 1; i >= 0; i--) {
        const qx = wx + ww - 34 - i * (ww - 64) / Math.max(1, o.queue - 1), bob = Math.sin(t * 1.4 + i * 1.7) * 3;
        c.fillStyle = ['#d9624a', '#3f8a96', '#7262d4', '#e2ad4b', '#2f9270', '#c8507a'][i % 6]; rr(qx - 24 + bob, wy + wh - 150, 48, 180, 20); c.fill();
        circle(qx + bob, wy + wh - 174, 21, SKIN_PICK(i));
        if (cT >= i * 0.16) { const k = clamp((cT - i * 0.16) / 0.15); circle(qx, wy + wh - 222, 9 * k, o.countColor || '#ffffff'); }
      }
    }
    if (ringing) {
      // the phone on the shop counter, ringing in the dark
      const px = wx + ww * 0.72, py = wy + wh - 70;
      const sh = Math.sin(t * 46) * 3;
      glow(px, py, 140, o.ringGlow || '#9fd0ff', 0.45);
      fillRR(px - 30 + sh, py - 16, 60, 32, 8, '#e9edf2');
      for (let k = 0; k < 3; k++) { const ph = (t * 1.6 + k / 3) % 1; c.strokeStyle = rgba('#cfe6ff', 0.8 * (1 - ph)); c.lineWidth = 4; c.beginPath(); c.arc(px, py, 30 + ph * 90, -2.4, -0.7); c.stroke(); }
    }
    if (ansT >= 0 || o.answered) {
      // answered: the phone glows calm blue and a voice wave rises over it
      const px = wx + ww * 0.72, py = wy + wh - 70, kk = o.answered ? 1 : E.out(clamp(ansT / 0.35));
      glow(px, py, 220, o.answerGlow || '#6fb0ff', 0.6 * kk);
      fillRR(px - 30, py - 16, 60, 32, 8, '#e9f2ff');
      for (let i = 0; i < 9; i++) { const hh = (10 + Math.abs(Math.sin(t * 8 + i * 1.1) * Math.sin(t * 3 + i)) * 46) * kk; fillRR(px - 96 + i * 24 - 5, py - 90 - hh / 2, 10, hh, 5, rgba('#d9ecff', 0.95 * kk)); }
    }
    // reflections
    c.fillStyle = rgba('#ffffff', 0.08 + 0.05 * tod);
    poly([wx + ww * 0.1, wy, wx + ww * 0.3, wy, wx + ww * 0.05, wy + wh, wx - ww * 0.15, wy + wh]);
    poly([wx + ww * 0.45, wy, wx + ww * 0.52, wy, wx + ww * 0.27, wy + wh, wx + ww * 0.2, wy + wh]);
    c.restore();
    c.strokeStyle = shade(facade, -0.35); c.lineWidth = 12; rr(wx, wy, ww, wh, 6); c.stroke();
    if (lit > 0.05) glow(wx + ww / 2, wy + wh, ww * 0.8, o.inside || '#f7d9a0', 0.16 * lit);
    // door with the hanging sign
    const dx = x + w * 0.62 + 20, dw = w * 0.38 - 60, dy = 880, dh = 380;
    fillRR(dx, dy, dw, dh, 6, shade(facade, -0.3));
    fillRR(dx + 14, dy + 16, dw - 28, dh * 0.55, 4, mix(dark, o.inside || '#f7d9a0', lit * 0.75));
    circle(dx + dw - 22, dy + dh * 0.62, 7, '#d6c7a4');
    if (o.doorSign) {
      const sgx = dx + dw / 2, sgy = dy + 120 + wob(t, 2, 0) * 0, swing = Math.sin(t * 1.3 + x) * 0.04;
      c.save(); c.translate(sgx, dy + 60); c.rotate(swing);
      line(-30, 0, -40, 40, '#d6c7a4', 3); line(30, 0, 40, 40, '#d6c7a4', 3);
      const sw2 = Math.max(110, tw(o.doorSign, 30, 700, FONT.ui) + 34);
      fillRR(-sw2 / 2, 40, sw2, 56, 10, o.doorSign === 'Open' ? '#f3ead6' : '#d9483b');
      text(o.doorSign, 0, 79, { size: 30, weight: 700, color: o.doorSign === 'Open' ? '#22314f' : '#fff4ec', align: 'center' });
      c.restore();
    }
    if (o.card) {
      // a small printed card on the door with a square code (`card: true`; event `<id>:card` makes it glow)
      const cx = dx + dw / 2, cy = dy + 262, gT = S.since(o.id + ':card'), g = gT >= 0 ? 0.5 + 0.5 * Math.sin(gT * 5) : 0;
      if (gT >= 0) glow(cx, cy, 150, '#ffffff', 0.25 + 0.2 * g);
      c.save(); c.translate(cx, cy); c.rotate(-0.03); c.scale(0.8, 0.8); fillRR(-44, -56, 88, 112, 8, mix('#fbf6ec', '#3a4060', gT >= 0 ? 0 : 0.45 * (1 - tod)));
      for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { const cor = (i < 2 && j < 2) || (i < 2 && j > 3) || (i > 3 && j < 2); if (cor || (i * 5 + j * 3 + i * j) % 3 === 0) fillRR(-33 + j * 11, -46 + i * 11, 10, 10, 2, '#16192a'); }
      fillRR(-28, 30, 56, 8, 4, '#c9bfae'); c.restore();
    }
    if (o.pole) {
      // a turning barber pole by the door
      const bx = x + w - 26, by = 860;
      fillRR(bx - 20, by - 14, 40, 20, 8, '#d6c7a4'); fillRR(bx - 20, by + 200, 40, 20, 8, '#d6c7a4');
      c.save(); rr(bx - 16, by, 32, 204, 14); c.clip(); c.fillStyle = '#f6f0e6'; c.fillRect(bx - 16, by, 32, 204);
      for (let k = -4; k < 10; k++) { const yy = by + k * 36 + ((t * 40) % 36); poly([bx - 16, yy, bx + 16, yy - 22, bx + 16, yy - 8, bx - 16, yy + 14], k % 2 ? '#d9483b' : '#3d64b5'); }
      c.restore(); if (lit > 0.1) glow(bx, by + 100, 120, '#ffffff', 0.15 * lit);
    }
    c.fillStyle = rgba('#000', 0.3); c.fillRect(x, 1240, w, 20);
  });
}
const pop3 = (T) => clamp(T / 0.3);
// a home's front: lit windows, a door with a step, a small porch light (o.kind 'house')
function house(P, o, x, w, z, facade) {
  const tod = P.tod, t = P.t, S = P.S;
  const lit = o.lit ?? 1;
  P.layer(z, () => {
    softShadow(x + w / 2, 1262, w * 0.6, 18, 0.35);
    c.fillStyle = facade; c.fillRect(x, 520, w, 740);
    if (o.smoke) { const cx = x + w * 0.72; c.fillStyle = shade(facade, -0.38); c.fillRect(cx - 26, 336, 52, 150); c.fillRect(cx - 32, 326, 64, 16);
      for (let i = 0; i < 5; i++) { const k = (t * 0.2 + i / 5) % 1, px = cx + Math.sin(k * 5 + i) * 16 + k * 34, py = 320 - k * 200; circle(px, py, 16 + k * 26, rgba('#d8dce6', 0.4 * (1 - k))); } }
    poly([x - 40, 530, x + w / 2, 300, x + w + 40, 530], shade(facade, -0.25));
    if (P.set.snow) { const sn = tc('#aebbdc', '#e6e3ec', '#fbfcfe', tod); poly([x - 40, 530, x + w / 2, 300, x + w + 40, 530, x + w - 14, 530, x + w / 2, 356, x + 14, 530], sn); for (let i = 0; i < 5; i++) { const k = 0.14 + i * 0.18, lx = x - 40 + (w + 80) * k, ly = 530 - (1 - Math.abs(k - 0.5) * 2) * 230; circle(lx + (k < 0.5 ? 14 : -14), ly + 30, 22, sn); } }
    c.fillStyle = rgba('#000', 0.08); for (let y = 560; y < 1240; y += 40) c.fillRect(x, y, w, 3);
    const win = (wx, wy, ww, wh) => {
      fillRR(wx, wy, ww, wh, 6, mix(tc('#0c1122', '#3a2d3a', '#7a9ab0', tod), '#ffcf80', lit * 0.9));
      if (lit > 0.1 && tod < 0.6) glow(wx + ww / 2, wy + wh / 2, ww * 1.1, '#ffc978', 0.22 * lit);
      c.strokeStyle = '#efe7d8'; c.lineWidth = 10; rr(wx, wy, ww, wh, 6); c.stroke(); line(wx + ww / 2, wy, wx + ww / 2, wy + wh, '#efe7d8', 6);
    };
    win(x + 50, 600, w * 0.32, 200); win(x + w - 50 - w * 0.32, 600, w * 0.32, 200);
    if (o.kitchen) {
      // `kitchen: true`: a wide lit kitchen window: a fridge with one magnet (event `<id>:magnet` makes it glow)
      // and a set of keys left on the counter (event `<id>:keys`)
      const wx = x + 36, wy = 880, ww = w * 0.5, wh = 270, mT = S.since(o.id + ':magnet'), kT = S.since(o.id + ':keys');
      c.save(); rr(wx, wy, ww, wh, 6); c.clip();
      c.fillStyle = mix('#1a2140', '#f6dfb0', lit * 0.92); c.fillRect(wx, wy, ww, wh);
      fillRR(wx + ww * 0.52, wy + 16, ww * 0.4, wh, 10, mix('#2a3350', '#f7f5f0', lit * 0.9)); c.fillStyle = rgba('#000', 0.12); c.fillRect(wx + ww * 0.52, wy + 104, ww * 0.4, 5); fillRR(wx + ww * 0.56, wy + 50, 8, 40, 4, '#b9c0c8'); fillRR(wx + ww * 0.56, wy + 124, 8, 60, 4, '#b9c0c8');
      const mx = wx + ww * 0.74, my = wy + 54, mg = mT >= 0 ? 0.6 + 0.4 * Math.sin(mT * 5) : 0;
      if (mT >= 0) glow(mx + 18, my + 13, 90, o.magnet || '#e0483d', 0.5 * mg);
      c.save(); c.translate(mx + 18, my + 13); c.rotate(-0.08); const ms = mT >= 0 ? 1 + 0.25 * mg * pop3(mT) : 1; c.scale(ms, ms); fillRR(-20, -14, 40, 28, 5, o.magnet || '#e0483d'); fillRR(-13, -6, 26, 4, 2, '#ffffff'); fillRR(-13, 3, 16, 4, 2, rgba('#ffffff', 0.8)); c.restore();
      fillRR(wx, wy + wh - 62, ww * 0.52, 70, 0, mix('#141a30', '#8a6a52', lit * 0.9)); fillRR(wx, wy + wh - 70, ww * 0.54, 12, 4, mix('#20283e', '#d9cbb4', lit * 0.9));
      const kx = wx + ww * 0.24, ky = wy + wh - 78; if (kT >= 0) { glow(kx, ky, 80, '#ffe9a8', 0.5 + 0.3 * Math.sin(kT * 6)); }
      c.strokeStyle = '#c9a24a'; c.lineWidth = 4; c.beginPath(); c.arc(kx, ky - 4, 11, 0, TAU); c.stroke(); line(kx + 8, ky, kx + 34, ky + 4, '#c9a24a', 5); line(kx + 6, ky + 4, kx + 26, ky + 14, '#b9bcc4', 5); fillRR(kx + 26, ky + 2, 6, 8, 1, '#c9a24a');
      c.restore();
      if (lit > 0.1 && tod < 0.6) glow(wx + ww / 2, wy + wh / 2, ww * 1.0, '#ffc978', 0.2 * lit);
      c.strokeStyle = '#efe7d8'; c.lineWidth = 10; rr(wx, wy, ww, wh, 6); c.stroke(); line(wx + ww * 0.5, wy, wx + ww * 0.5, wy + wh, '#efe7d8', 6);
    } else win(x + 50, 900, w * 0.32, 220);
    const dx = x + w - 60 - w * 0.3, dw = w * 0.3;
    fillRR(dx, 880, dw, 360, 8, o.door || '#3f8a96'); circle(dx + dw - 26, 1070, 8, '#e2c27a');
    fillRR(dx - 30, 1236, dw + 60, 24, 4, shade(facade, -0.3));
    if (tod < 0.6) { circle(dx - 30, 900, 14, '#ffe0a0'); glow(dx - 30, 900, 200, '#ffd590', 0.35); }
  });
}

function tradeProps(trade, x, y, w, h, lit, tod, t) {
  const k = 0.35 + lit * 0.65;
  const col = (a) => mix('#0a0e1c', a, k);
  if (trade === 'plumber') {
    // pegboard of pipes and a wrench, a water heater
    c.fillStyle = col('#c9a77a'); c.fillRect(x + 20, y + 30, w * 0.6, 170);
    c.strokeStyle = col('#8d97a3'); c.lineWidth = 16; c.lineCap = 'round';
    c.beginPath(); c.moveTo(x + 50, y + 70); c.lineTo(x + 200, y + 70); c.lineTo(x + 200, y + 160); c.stroke();
    c.strokeStyle = col('#b8743f'); c.beginPath(); c.moveTo(x + 60, y + 120); c.quadraticCurveTo(x + 120, y + 180, x + 160, y + 120); c.stroke();
    c.save(); c.translate(x + w * 0.5, y + 110); c.rotate(-0.6);
    fillRR(-10, -60, 20, 120, 8, col('#aab3bd')); c.beginPath(); c.arc(0, -66, 26, 0, TAU); c.fillStyle = col('#aab3bd'); c.fill(); fillRR(-8, -96, 16, 30, 4, mix('#0a0e1c', '#c9a77a', k));
    c.restore();
    fillRR(x + w * 0.74, y + 60, w * 0.2, h - 60, 30, col('#e9edf2'));
    fillRR(x, y + h - 50, w, 50, 0, col('#6a4a3a'));
  } else if (trade === 'barber') {
    // two arched mirrors, a bottle shelf and the red leather chair of the `barbershop` place
    c.fillStyle = col('#cfe0d6'); c.fillRect(x, y, w, h); c.fillStyle = col('#5f9a94'); c.fillRect(x, y + h * 0.56, w, h * 0.44);
    for (const m of [0.24, 0.78]) { const mx = x + w * m; fillRR(mx - 58, y + 26, 116, h * 0.5, 58, col('#7a4e34')); fillRR(mx - 48, y + 36, 96, h * 0.5 - 20, 48, col('#eaf6f6')); poly([mx - 22, y + 56, mx + 2, y + 56, mx - 24, y + 130, mx - 38, y + 106], col('#ffffff')); }
    fillRR(x, y + h * 0.54, w, 12, 3, col('#7a4e34'));
    ['#3f8a96', '#e2ad4b', '#5a9a6a'].forEach((b, i) => fillRR(x + w * 0.8 + i * 26, y + h * 0.54 - 38 - (i % 2) * 8, 18, 38 + (i % 2) * 8, 5, col(b)));
    const bx = x + w * 0.5, by = y + h - 24;
    fillRR(bx - 9, by - 50, 18, 46, 4, col('#b7c0c9')); ellipse(bx, by, 60, 10, col('#8d97a3'));
    fillRR(bx - 50, by - 206, 100, 140, 20, col('#c8453a')); fillRR(bx - 38, by - 194, 76, 100, 14, col('#d8594d')); fillRR(bx - 26, by - 234, 52, 34, 12, col('#a8372e')); fillRR(bx - 66, by - 92, 132, 46, 14, col('#a8372e'));
  } else if (trade === 'salon') {
    // round mirror, styling chair, plant, dryer
    c.fillStyle = col('#e8c8b8'); c.fillRect(x, y, w, h);
    circle(x + w * 0.38, y + 110, 80, col('#f4e6c8')); circle(x + w * 0.38, y + 110, 66, col('#bcd3df'));
    c.fillStyle = col('#f2f4f6'); c.globalAlpha = 0.35; poly([x + w * 0.3, y + 60, x + w * 0.36, y + 60, x + w * 0.3, y + 150, x + w * 0.26, y + 150]); c.globalAlpha = 1;
    fillRR(x + w * 0.38 - 60, y + 170, 120, 90, 30, col('#d65f86'));
    fillRR(x + w * 0.38 - 70, y + 140, 140, 40, 20, col('#e978a0'));
    fillRR(x + w * 0.38 - 8, y + 255, 16, 40, 4, col('#aab3bd'));
    plant(x + w * 0.85, y + h - 60, 0.6, col('#4f9a6a'), col('#f0e6da'));
    fillRR(x + w * 0.62, y + 40, 80, 50, 25, col('#f6f0e6')); line(x + w * 0.62 + 40, y + 90, x + w * 0.62 + 40, y + h, col('#aab3bd'), 6);
  } else if (trade === 'sandwich') {
    c.fillStyle = col('#f3e3c3'); c.fillRect(x, y, w, h);
    fillRR(x + 30, y + 30, w * 0.55, 120, 8, col('#2b2f3c'));
    bars(x + 50, y + 54, [w * 0.3, w * 0.22, w * 0.34], 12, 14, col('#f3ead6'));
    fillRR(x, y + h - 90, w, 90, 0, col('#d9624a'));
    for (let i = 0; i < 4; i++) { c.fillStyle = col('#e6b866'); ellipse(x + 70 + i * 90, y + h - 110, 40, 22); c.fill(); }
  } else if (trade === 'groomer' || trade === 'groomed') {
    // dog grooming: a soapy dog in a tub with the groomer's wet hands in the suds; groomed: the dry dog with a bow
    const done = trade === 'groomed', dx = x + w * 0.34, dy = y + h - 118, shk = done ? 0 : Math.sin(t * 15) * 7 * clamp(Math.sin(t * 1.1) * 3 - 1.5);
    c.fillStyle = col('#4f9488'); c.fillRect(x, y, w, h);
    for (let yy = y + 36; yy < y + h; yy += 44) line(x, yy, x + w, yy, col('#5fa699'), 3, 'butt');
    fillRR(x, y + h - 46, w, 46, 0, col('#7a5c4c'));
    const fur = col(done ? '#f3dfbd' : '#cfa57a'), dark = col('#8a5e3c');
    if (done) for (let i = 0; i < 9; i++) circle(dx - 60 + (i % 5) * 30, dy - 26 + Math.floor(i / 5) * 34, 26, fur);
    ellipse(dx, dy, 72, 44, fur); fillRR(dx - 54, dy + 10, 20, 56, 8, fur); fillRR(dx + 36, dy + 10, 20, 56, 8, fur);
    line(dx - 66, dy - 14, dx - 96, dy - 44 + Math.sin(t * 6) * 8, fur, 14);
    circle(dx + 62 + shk, dy - 46, done ? 40 : 33, fur); ellipse(dx + 44 + shk, dy - 36, 13, 28, dark);
    circle(dx + 74 + shk, dy - 54, 5, col('#1b1411')); circle(dx + 98 + shk, dy - 40, 7, col('#1b1411'));
    if (done) { poly([dx + 40, dy - 92, dx + 62, dy - 80, dx + 40, dy - 68], col('#e0483d')); poly([dx + 84, dy - 92, dx + 62, dy - 80, dx + 84, dy - 68], col('#e0483d')); circle(dx + 62, dy - 80, 7, col('#ff7a6a')); }
    else {
      line(x - 20, dy - 130, dx - 70, dy - 50, col('#7262d4'), 30); line(dx - 70, dy - 50, dx - 40, dy + 8, col('#bf845a'), 22);
      line(x - 20, dy - 70, dx - 30, dy - 24, col('#7262d4'), 30); line(dx - 30, dy - 24, dx + 4, dy + 12, col('#bf845a'), 22);
      fillRR(dx - 104, dy + 6, 208, 86, 22, col('#8fb8d8')); fillRR(dx - 112, dy, 224, 18, 9, col('#c9dcec'));
      for (let i = 0; i < 12; i++) circle(dx - 90 + (i * 37) % 180, dy + 2 - (i % 3) * 14 + Math.sin(t * 3 + i) * 3, 13 + (i % 4) * 4, col('#ffffff'));
      for (let i = 0; i < 6; i++) { const ph = (t * 1.4 + i / 6) % 1; circle(dx - 80 + i * 32, dy - 30 - ph * 120, 6 + i % 3 * 3, rgba('#ffffff', 0.7 * (1 - ph) * k)); }
      if (shk > 1) for (let i = 0; i < 8; i++) circle(dx + 62 + Math.cos(i * 0.8) * 70, dy - 46 + Math.sin(i * 0.8) * 50, 5, col('#9fd8f0'));
    }
  } else if (trade === 'bakery') {
    // a bakery: shelves of loaves, a tall lemon cake on a stand, the oven glowing on the right
    c.fillStyle = col('#f2dfc4'); c.fillRect(x, y, w, h);
    for (let sh = 0; sh < 2; sh++) { fillRR(x + 10, y + 96 + sh * 90, w * 0.5, 10, 3, col('#8a5e3c')); for (let i = 0; i < 3; i++) { ellipse(x + 46 + i * 52, y + 76 + sh * 90, 24, 18, col(sh ? '#c98a4a' : '#e0a95c')); line(x + 38 + i * 52, y + 70 + sh * 90, x + 50 + i * 52, y + 82 + sh * 90, col('#9a6334'), 3); } }
    const ox = x + w * 0.66, oy = y + 40;
    fillRR(ox, oy, w * 0.32, 170, 12, col('#4a4040')); fillRR(ox + 14, oy + 30, w * 0.32 - 28, 80, 8, mix(col('#2a1a14'), '#ff9a3c', 0.4 + lit * 0.6));
    glow(ox + w * 0.16, oy + 70, 120, '#ff9a3c', 0.25 + 0.2 * lit);
    const cx = x + w * 0.38, cy = y + h - 60;
    fillRR(cx - 70, cy - 8, 140, 12, 6, col('#efe7d8')); fillRR(cx - 8, cy, 16, 40, 4, col('#efe7d8'));
    fillRR(cx - 56, cy - 70, 112, 62, 10, col('#f6e27a')); fillRR(cx - 42, cy - 118, 84, 50, 10, col('#f8ea98'));
    for (let i = 0; i < 6; i++) circle(cx - 40 + i * 16, cy - 118, 7, col('#fffaf0'));
    circle(cx, cy - 128, 9, col('#e9c23a'));
  } else if (trade === 'cleaner') {
    // a cleaning company: a shelf of supply caddies with spray bottles, a mop and a bucket
    c.fillStyle = col('#dfe4f2'); c.fillRect(x, y, w, h);
    for (let sh = 0; sh < 2; sh++) {
      fillRR(x + 14, y + 120 + sh * 100, w * 0.62, 10, 3, col('#6a6f86'));
      for (let i = 0; i < 2; i++) {
        const bx = x + 34 + i * w * 0.3, by = y + 120 + sh * 100;
        fillRR(bx, by - 34, 74, 34, 6, col(['#7a6cf0', '#3fb8a0'][(i + sh) % 2])); line(bx + 37, by - 34, bx + 37, by - 62, col('#4a4f66'), 5);
        fillRR(bx + 8, by - 70, 18, 40, 5, col('#f6f0e6')); fillRR(bx + 46, by - 64, 18, 34, 5, col('#ffd36b')); fillRR(bx + 6, by - 78, 16, 10, 3, col('#e0483d'));
      }
    }
    line(x + w * 0.82, y + 30, x + w * 0.74, y + h - 40, col('#b8a07a'), 8);
    ellipse(x + w * 0.74, y + h - 34, 34, 12, col('#cfd6e6'));
    fillRR(x + w * 0.5, y + h - 90, 80, 70, 10, col('#3f8ad6'));
  } else if (trade === 'cafe') {
    c.fillStyle = col('#d8e6dd'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 3; i++) { fillRR(x + 60 + i * 110, y + 150, 60, 70, 10, col('#efe7d8')); c.strokeStyle = col('#efe7d8'); c.lineWidth = 8; c.beginPath(); c.arc(x + 128 + i * 110, y + 185, 16, -1.2, 1.2); c.stroke(); }
    fillRR(x, y + h - 70, w, 70, 0, col('#3f8a5a'));
  } else if (trade === 'windows') {
    // a window cleaner: ladder, bucket, squeegee and a clean sparkle on the glass
    c.fillStyle = col('#dfeef4'); c.fillRect(x, y, w, h);
    for (const lx of [x + 50, x + 110]) line(lx, y + 40, lx - 16, y + h - 20, col('#c9a56a'), 9);
    for (let i = 0; i < 6; i++) line(x + 46 - i * 2.6, y + 70 + i * 36, x + 106 - i * 2.6, y + 70 + i * 36, col('#c9a56a'), 7);
    poly([x + w * 0.52, y + h - 110, x + w * 0.52 + 110, y + h - 110, x + w * 0.52 + 96, y + h - 22, x + w * 0.52 + 14, y + h - 22], col('#3f8a96'));
    c.strokeStyle = col('#9aa4ae'); c.lineWidth = 6; c.beginPath(); c.arc(x + w * 0.52 + 55, y + h - 110, 52, Math.PI, 0); c.stroke();
    line(x + w * 0.8, y + h - 24, x + w * 0.86, y + 90, col('#7a5a44'), 8); fillRR(x + w * 0.86 - 46, y + 74, 92, 20, 6, col('#2b2f3c'));
    for (const [sx, sy, sr] of [[x + w * 0.42, y + 80, 20], [x + w * 0.62, y + 130, 12]]) { line(sx - sr, sy, sx + sr, sy, rgba('#ffffff', 0.9), 4); line(sx, sy - sr, sx, sy + sr, rgba('#ffffff', 0.9), 4); }
  } else if (trade === 'mover') {
    // a mover: stacked boxes and a hand truck
    c.fillStyle = col('#e6dccb'); c.fillRect(x, y, w, h);
    const bx = [[x + 40, y + h - 20, 130, 100], [x + 60, y + h - 120, 100, 80], [x + 190, y + h - 20, 110, 130]];
    for (const [qx, qy, qw, qh] of bx) { fillRR(qx, qy - qh, qw, qh, 4, col('#c99a62')); c.fillStyle = col('#f3e2b8'); c.fillRect(qx + qw * 0.42, qy - qh, qw * 0.16, qh); line(qx, qy - qh * 0.8, qx + qw, qy - qh * 0.8, rgba('#000', 0.15), 3); }
    line(x + w * 0.84, y + 70, x + w * 0.84, y + h - 30, col('#d9483b'), 9); line(x + w * 0.84 - 70, y + h - 26, x + w * 0.84, y + h - 26, col('#d9483b'), 9); circle(x + w * 0.84 + 4, y + h - 34, 20, col('#1b1b22'));
  } else if (trade === 'photo') {
    // a photo studio: a camera on a tripod and framed portraits
    c.fillStyle = col('#ece4da'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 3; i++) { const fx = x + 30 + i * 62, fy = y + 50 + (i % 2) * 34; fillRR(fx, fy, 52, 66, 4, col('#fbf6ec')); fillRR(fx + 7, fy + 7, 38, 52, 2, col(['#c8507a', '#3f8a96', '#e2ad4b'][i])); circle(fx + 26, fy + 28, 9, col('#fbf6ec')); fillRR(fx + 13, fy + 40, 26, 19, 8, col('#fbf6ec')); }
    const tx = x + w * 0.74, ty = y + h - 150;
    for (const dx of [-46, 0, 46]) line(tx, ty + 40, tx + dx, y + h - 14, col('#2b2f3c'), 7);
    fillRR(tx - 50, ty - 30, 100, 66, 10, col('#2b2f3c')); circle(tx, ty + 4, 24, col('#5b6472')); circle(tx, ty + 4, 13, col('#a9d3e6')); fillRR(tx + 18, ty - 42, 26, 14, 4, col('#2b2f3c'));
  } else if (trade === 'driving') {
    // a driving school: cones and a steering wheel
    c.fillStyle = col('#e4ebe6'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 3; i++) { const cx = x + 50 + i * 64, cy = y + h - 22; poly([cx - 26, cy, cx - 8, cy - 92, cx + 8, cy - 92, cx + 26, cy], col('#f08a3c')); c.fillStyle = col('#fbf6ec'); c.fillRect(cx - 17, cy - 56, 34, 14); fillRR(cx - 34, cy - 6, 68, 12, 4, col('#f08a3c')); }
    const sx = x + w * 0.76, sy = y + 130; c.strokeStyle = col('#2b2f3c'); c.lineWidth = 16; c.beginPath(); c.arc(sx, sy, 62, 0, TAU); c.stroke();
    circle(sx, sy, 18, col('#2b2f3c')); for (const a of [-2.6, -0.54, 1.57]) line(sx, sy, sx + Math.cos(a) * 58, sy + Math.sin(a) * 58, col('#2b2f3c'), 11);
  } else if (trade === 'repair') {
    // an appliance repair shop: two washing machines in the window
    c.fillStyle = col('#e4e8ea'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 2; i++) { const mx = x + w * 0.12 + i * w * 0.42, mw = w * 0.34, my = y + h - mw * 1.25 - 8; fillRR(mx, my, mw, mw * 1.25, 8, col('#f8f6f1')); fillRR(mx, my, mw, mw * 0.2, 6, col('#c9ced6')); circle(mx + mw / 2, my + mw * 0.72, mw * 0.34, col('#8d97a3')); circle(mx + mw / 2, my + mw * 0.72, mw * 0.26, col('#33506a')); }
  } else if (trade === 'icecream') {
    // an ice cream shop: three big cones in the window under a striped valance
    c.fillStyle = col('#fbeee6'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 6; i++) { c.fillStyle = col(i % 2 ? '#f7c6cf' : '#fbf6ec'); c.fillRect(x + i * w / 6, y, w / 6 + 1, 26); }
    ['#f4a6b8', '#f2e2b0', '#9ad4c0'].forEach((sc, i) => { const cx = x + w * (0.22 + i * 0.28), cy = y + h - 26;
      poly([cx - 30, cy - 120, cx + 30, cy - 120, cx, cy], col('#d9a25f')); line(cx - 18, cy - 100, cx + 10, cy - 40, col('#b9844a'), 3); line(cx + 18, cy - 100, cx - 10, cy - 40, col('#b9844a'), 3);
      circle(cx, cy - 140, 38, col(sc)); circle(cx - 12, cy - 152, 9, col('#ffffff')); });
  } else if (trade === 'bike') {
    // a bike shop: one bicycle on a stand, wheels hanging above
    c.fillStyle = col('#e9e4d8'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 3; i++) { const wx = x + w * (0.2 + i * 0.3), wy = y + 62; c.strokeStyle = col('#2b2f3c'); c.lineWidth = 7; c.beginPath(); c.arc(wx, wy, 44, 0, TAU); c.stroke(); circle(wx, wy, 6, col('#8d97a3')); line(wx, y, wx, wy - 44, col('#8d97a3'), 4); }
    bicycle(x + w * 0.5, y + h - 14, 0.86, col('#d9483b'), { k });
  } else if (trade === 'tailor') {
    // a tailor: a dress form in a jacket, a rail of thread spools, a tape measure
    c.fillStyle = col('#ece4d6'); c.fillRect(x, y, w, h);
    const fx = x + w * 0.3, fy = y + h - 20;
    line(fx, fy, fx, fy - 110, col('#7a5a44'), 8); line(fx - 40, fy, fx + 40, fy, col('#7a5a44'), 8);
    poly([fx - 52, fy - 110, fx - 62, fy - 230, fx - 30, fy - 262, fx + 30, fy - 262, fx + 62, fy - 230, fx + 52, fy - 110], col('#3d5a98'));
    poly([fx - 30, fy - 262, fx, fy - 190, fx + 30, fy - 262], col('#f6f0e6')); line(fx, fy - 190, fx, fy - 112, col('#2a3f70'), 4); circle(fx, fy - 276, 12, col('#d9cbb4'));
    for (let i = 0; i < 8; i++) { const sx = x + w * 0.56 + (i % 4) * 44, sy = y + 70 + Math.floor(i / 4) * 76; fillRR(sx, sy, 30, 44, 4, col(['#d9624a', '#e2ad4b', '#3f8a96', '#7262d4', '#5a9a8a', '#c8507a', '#3d5a98', '#f6f0e6'][i])); fillRR(sx - 4, sy - 6, 38, 8, 3, col('#b9a98c')); fillRR(sx - 4, sy + 42, 38, 8, 3, col('#b9a98c')); }
    c.strokeStyle = col('#e2ad4b'); c.lineWidth = 9; c.beginPath(); c.moveTo(x + w * 0.56, y + h - 40); c.bezierCurveTo(x + w * 0.66, y + h - 110, x + w * 0.76, y + h + 10, x + w * 0.9, y + h - 60); c.stroke();
  } else if (trade === 'nails') {
    // a nail studio: shelves of polish bottles and a small lamp on a table
    c.fillStyle = col('#f3e6ea'); c.fillRect(x, y, w, h);
    const pc = ['#d9508f', '#e0483d', '#f2b134', '#7262d4', '#3f8a96', '#f08a3c', '#b23a5a', '#5a9a8a', '#f6c1d0', '#2b2f3c'];
    for (let r2 = 0; r2 < 2; r2++) { const sy = y + 110 + r2 * 96; fillRR(x + 24, sy, w - 48, 10, 4, col('#d9c2c8')); for (let i = 0; i < 9; i++) { const bx = x + 40 + i * ((w - 80) / 9) + 6; fillRR(bx, sy - 44, 24, 44, 7, col(pc[(i + r2 * 3) % 10])); fillRR(bx + 6, sy - 66, 12, 24, 3, col('#2b2f3c')); } }
    fillRR(x + w * 0.2, y + h - 34, w * 0.6, 14, 6, col('#d9c2c8')); line(x + w * 0.62, y + h - 34, x + w * 0.62, y + h - 96, col('#2b2f3c'), 6); c.strokeStyle = col('#2b2f3c'); c.lineWidth = 6; c.beginPath(); c.arc(x + w * 0.62 - 34, y + h - 96, 34, -Math.PI / 2 - 0.9, 0); c.stroke(); fillRR(x + w * 0.62 - 86, y + h - 132, 56, 20, 8, col('#2b2f3c'));
  } else if (trade === 'books') {
    c.fillStyle = col('#e9dcc5'); c.fillRect(x, y, w, h);
    const r = rng(4);
    for (let sh = 0; sh < 2; sh++) { let bx = x + 20; while (bx < x + w - 30) { const bw = 16 + r() * 20, bh = 70 + r() * 40; fillRR(bx, y + 140 + sh * 130 - bh, bw, bh, 3, col(r.pick(['#d9624a', '#3f8a96', '#e2ad4b', '#7262d4']))); bx += bw + 3; } }
  } else if (trade === 'painter') {
    // a painter: a fan of colour cards on the wall, stacked cans, a roller on its pole, a folded drop sheet
    c.fillStyle = col('#ece6da'); c.fillRect(x, y, w, h);
    const sw = ['#e9b44c', '#d9624a', '#5a9a8a', '#3f6fb5', '#b9a6f0', '#f0d9c0'];
    for (let i = 0; i < 6; i++) { c.save(); c.translate(x + w * 0.3, y + 150); c.rotate(-0.9 + i * 0.36); fillRR(-16, -120, 32, 110, 6, col(sw[i])); c.restore(); }
    circle(x + w * 0.3, y + 150, 9, col('#4a4f66'));
    for (let i = 0; i < 3; i++) { const cx2 = x + w * 0.62 + (i % 2) * 70 - (i === 2 ? 35 : 0), cy2 = y + h - 34 - (i === 2 ? 76 : 0); fillRR(cx2, cy2 - 70, 66, 70, 8, col('#cfd6dc')); fillRR(cx2 + 6, cy2 - 50, 54, 30, 4, col(sw[i + 1])); c.strokeStyle = col('#8d97a3'); c.lineWidth = 4; c.beginPath(); c.arc(cx2 + 33, cy2 - 70, 28, Math.PI, TAU); c.stroke(); }
    line(x + w * 0.9, y + h - 20, x + w * 0.84, y + 40, col('#b8a07a'), 8); fillRR(x + w * 0.74, y + 22, 76, 26, 12, col('#e9b44c'));
    fillRR(x + 14, y + h - 44, w * 0.4, 22, 6, col('#f6f0e6')); fillRR(x + 22, y + h - 62, w * 0.34, 20, 6, col('#e2dccf'));
    fillRR(x, y + h - 22, w, 22, 0, col('#6a5a4a'));
  } else if (trade === 'detailer') {
    // a detailing bay: a small car under foam, a coiled hose, bottles on a shelf
    c.fillStyle = col('#dbe7ee'); c.fillRect(x, y, w, h);
    fillRR(x + 16, y + 60, w * 0.4, 10, 3, col('#6a7686'));
    for (let i = 0; i < 4; i++) { fillRR(x + 30 + i * 40, y + 22, 22, 38, 6, col(['#3f8ad6', '#f2b134', '#3fb8a0', '#e0483d'][i])); fillRR(x + 35 + i * 40, y + 12, 12, 12, 3, col('#2a3150')); }
    const cx2 = x + w * 0.44, cy2 = y + h - 46;
    fillRR(cx2 - 130, cy2 - 60, 260, 62, 26, col('#2f6fd0')); fillRR(cx2 - 76, cy2 - 108, 150, 60, 26, col('#2f6fd0')); fillRR(cx2 - 60, cy2 - 98, 118, 40, 14, col('#bfe2f2'));
    circle(cx2 - 78, cy2 + 2, 26, col('#1b1f2c')); circle(cx2 + 78, cy2 + 2, 26, col('#1b1f2c')); circle(cx2 - 78, cy2 + 2, 10, col('#cfd6dc')); circle(cx2 + 78, cy2 + 2, 10, col('#cfd6dc'));
    for (let i = 0; i < 9; i++) circle(cx2 - 110 + (i * 53) % 220, cy2 - 64 - (i % 3) * 16 + Math.sin(t * 2 + i) * 2, 13 + (i % 4) * 4, col('#ffffff'));
    c.strokeStyle = col('#e07f3e'); c.lineWidth = 8; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(x + w * 0.86, y + 110, 20 + i * 12, 0, TAU); c.stroke(); }
    fillRR(x, y + h - 20, w, 20, 0, col('#5a6676'));
  } else if (trade === 'roofer') {
    // a shingle sample board, a ladder leaning in the corner, a coil of flashing
    c.fillStyle = col('#d9d2c4'); c.fillRect(x, y, w, h);
    for (let r2 = 0; r2 < 4; r2++) for (let i = 0; i < 5; i++) { const sx = x + 24 + i * 36 + (r2 % 2) * 18, sy = y + 40 + r2 * 34; fillRR(sx, sy, 34, 42, 8, col(r2 % 2 ? '#5a6272' : '#b5583e')); }
    const lx = x + w * 0.74;
    line(lx, y + h, lx + 40, y + 20, col('#c9a26a'), 10); line(lx + 50, y + h, lx + 90, y + 20, col('#c9a26a'), 10);
    for (let i = 1; i < 7; i++) { const k2 = i / 7; line(lx + 40 * (1 - k2), y + h - (h - 20) * k2, lx + 50 + 40 * (1 - k2), y + h - (h - 20) * k2, col('#b48a52'), 7); }
    c.strokeStyle = col('#aab3bd'); c.lineWidth = 9; c.beginPath(); c.arc(x + w * 0.42, y + h - 64, 34, 0, TAU); c.stroke();
    fillRR(x, y + h - 26, w, 26, 0, col('#5a4a3e'));
  } else if (trade === 'electrician') {
    // a breaker panel, a cable reel, a bolt sign that flickers when lit
    c.fillStyle = col('#e4e6e2'); c.fillRect(x, y, w, h);
    fillRR(x + 30, y + 40, w * 0.36, 200, 10, col('#9aa4ae')); fillRR(x + 40, y + 52, w * 0.36 - 20, 176, 6, col('#3a4150'));
    for (let r2 = 0; r2 < 6; r2++) for (let i = 0; i < 2; i++) fillRR(x + 52 + i * (w * 0.16), y + 64 + r2 * 27, w * 0.12, 16, 4, col(r2 === 2 && i === 1 ? '#f2b134' : '#e9edf2'));
    const bx = x + w * 0.68, by = y + 90, fl = lit > 0.5 ? 0.75 + 0.25 * Math.sin(t * 9) : 0.4;
    poly([bx + 8, by - 52, bx - 26, by + 6, bx - 2, by + 6, bx - 12, by + 52, bx + 26, by - 8, bx + 2, by - 8], mix('#0a0e1c', '#f2c230', k * fl));
    if (lit > 0.5) glow(bx, by, 90, '#f2c230', 0.25 * fl);
    circle(bx, y + h - 62, 44, col('#e07f3e')); circle(bx, y + h - 62, 16, col('#3a4150'));
    fillRR(x, y + h - 20, w, 20, 0, col('#4a5262'));
  } else if (trade === 'landscaper') {
    // round shrubs in pots, hedge shears, a wheelbarrow
    c.fillStyle = col('#e9efd9'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 3; i++) { const px = x + 50 + i * 70, ph = 40 + (i % 2) * 30; circle(px, y + h - 90 - ph, 34 + (i % 2) * 8, col(i % 2 ? '#4f9a3a' : '#3f7f34')); poly([px - 24, y + h - 92, px + 24, y + h - 92, px + 18, y + h - 40, px - 18, y + h - 40], col('#c9714f')); }
    c.save(); c.translate(x + w * 0.78, y + 80); c.rotate(0.5); line(0, 0, 0, 90, col('#aab3bd'), 8); line(14, 0, 14, 90, col('#aab3bd'), 8); fillRR(-8, 90, 14, 60, 6, col('#e07f3e')); fillRR(10, 90, 14, 60, 6, col('#e07f3e')); c.restore();
    poly([x + w * 0.6, y + h - 120, x + w - 10, y + h - 120, x + w - 40, y + h - 60, x + w * 0.64, y + h - 60], col('#3f8a96'));
    circle(x + w * 0.7, y + h - 44, 18, col('#2b2b33')); line(x + w * 0.6, y + h - 120, x + w * 0.5, y + h - 160, col('#6a4a3a'), 8);
    fillRR(x, y + h - 26, w, 26, 0, col('#6a8a3a'));
  } else if (trade === 'snow') {
    // set 16: a snow blower, two shovels on the wall, a bag of salt
    c.fillStyle = col('#cfdfea'); c.fillRect(x, y, w, h);
    for (let i = 0; i < 2; i++) { const sx = x + 50 + i * 74; line(sx, y + 24, sx, y + 150, col('#a67c52'), 9); fillRR(sx - 28, y + 140, 56, 60, 8, col(i ? '#3f8a96' : '#d9483b')); }
    const bx = x + w * 0.6, by = y + h - 24; fillRR(bx - 50, by - 74, 110, 60, 12, col('#e07f3e')); fillRR(bx - 84, by - 66, 44, 58, 6, col('#2b2f3c')); poly([bx - 62, by - 66, bx - 34, by - 66, bx - 48, by - 134, bx - 76, by - 128], col('#e07f3e')); line(bx + 50, by - 66, bx + 100, by - 128, col('#2b2f3c'), 9); circle(bx + 20, by - 12, 24, col('#1b1b22'));
    fillRR(x + 24, y + h - 84, 66, 84, 12, col('#fbf6ec')); fillRR(x + 34, y + h - 60, 46, 26, 5, col('#3d7ad0'));
  } else if (trade === 'garage') {
    // a stack of tyres, a pegboard of spanners, a car on the lift in silhouette
    c.fillStyle = col('#d8dde2'); c.fillRect(x, y, w, h);
    fillRR(x + 20, y + 30, w * 0.5, 110, 6, col('#c9a77a'));
    for (let i = 0; i < 5; i++) { c.save(); c.translate(x + 44 + i * (w * 0.09), y + 84); c.rotate(-0.3 + i * 0.15); fillRR(-5, -36, 10, 72, 5, col('#8d97a3')); circle(0, -38, 11, col('#8d97a3')); c.restore(); }
    fillRR(x + w * 0.58, y + 60, w * 0.36, 70, 24, col('#3f8a96')); fillRR(x + w * 0.62, y + 40, w * 0.22, 36, 14, col('#5aa4b0'));
    line(x + w * 0.66, y + 130, x + w * 0.66, y + h - 20, col('#e2ad4b'), 10); line(x + w * 0.88, y + 130, x + w * 0.88, y + h - 20, col('#e2ad4b'), 10);
    for (let i = 0; i < 3; i++) { ellipse(x + 70, y + h - 30 - i * 40, 50, 20, col('#22232a')); ellipse(x + 70, y + h - 30 - i * 40, 22, 8, col('#5a5f6a')); }
    fillRR(x, y + h - 16, w, 16, 0, col('#4a5262'));
  } else if (trade === 'flowers') {
    c.fillStyle = col('#f2e8e0'); c.fillRect(x, y, w, h);
    const r = rng(2);
    for (let i = 0; i < 9; i++) circle(x + 40 + r() * (w - 80), y + 120 + r() * 120, 22 + r() * 14, col(r.pick(['#e978a0', '#f2b134', '#d9624a', '#f6f0e6'])));
  }
}

export function van(P, o) {
  const tod = P.tod, t = P.t, S = P.S;
  const z = o.z ?? 1.08;
  // arrives on event `van:arrive` from the left (or sits parked)
  const aT = S.since((o.id || 'van') + ':arrive');
  const arr = o.arrive ? (aT >= 0 ? E.outQuart(clamp(aT / 1.1)) : 0) : 1;
  // leaves on event `van:leave` to the right (`leave: true`, `toX`)
  const lT = o.leave ? S.since((o.id || 'van') + ':leave') : -1, lv = lT >= 0 ? clamp(lT / 1.4) ** 2 : 0;
  const x = lerp(lerp(o.fromX ?? -900, o.x ?? 420, arr), o.toX ?? 2300, lv), y = o.y ?? 1500;
  const body = o.body || '#f3ead6';
  P.layer(z, () => {
    if (arr <= 0) return;
    const bob = Math.sin(t * 8) * ((1 - arr) + (lv > 0 && lv < 1 ? 1 : 0)) * 4;
    c.save(); c.translate(x, y + bob);
    softShadow(0, 0, 330, 30, 0.45);
    fillRR(-300, -330, 470, 300, 30, body);
    poly([170, -330, 250, -330, 320, -200, 320, -40, 170, -40], body);
    poly([186, -310, 245, -310, 300, -200, 186, -200], tc('#2b3a5e', '#e8b48a', '#a9d3e6', tod));
    c.fillStyle = o.stripe || '#3f8a96'; c.fillRect(-300, -170, 620, 40);
    if (o.ladder) { line(-270, -352, 150, -352, '#c9a24a', 9); line(-270, -376, 150, -376, '#c9a24a', 9); for (let i = 0; i < 8; i++) line(-250 + i * 54, -352, -250 + i * 54, -376, '#c9a24a', 6); fillRR(-200, -344, 16, 16, 3, '#2b2f3c'); fillRR(80, -344, 16, 16, 3, '#2b2f3c'); }
    if (o.word) text(o.word, -70, -210, { size: 54, weight: 600, fam: FONT.display, color: o.wordColor || '#22314f', align: 'center' });
    c.fillStyle = rgba('#000', 0.12); c.fillRect(-300, -60, 620, 22);
    for (const wx of [-180, 210]) { circle(wx, -30, 56, '#1b1b22'); circle(wx, -30, 24, '#9aa4ae'); }
    const night = 1 - clamp(tod * 1.8);
    fillRR(300, -120, 22, 34, 6, '#fff3cf');
    if (night > 0) { beam(320, -100, 20, 220, 0, '#fff3cf', 0); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(320, 0, 900, 0); g.addColorStop(0, rgba('#fff3cf', 0.35 * night)); g.addColorStop(1, rgba('#fff3cf', 0)); c.fillStyle = g; poly([320, -120, 900, -230, 900, 60, 320, -86]); c.fill(); c.restore(); }
    c.restore();
  });
}

// ------------------------------------------------------------------ counter: a shop interior in a rush
export function counter(P) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  const acc = s.accent || '#d9624a', acc2 = s.accent2 || '#f2b134';
  const wall = s.wall || tc('#2e3b4e', '#cfa58a', '#f1e4cc', tod);
  P.layer(0.8, () => {
    c.fillStyle = wall; c.fillRect(-600, -400, 2300, 1700);
    // subway tiles
    c.fillStyle = s.tile || tc('#3a4a5e', '#e8d8c0', '#eef3ee', tod); c.fillRect(-600, 640, 2300, 420);
    c.strokeStyle = rgba('#000', 0.08); c.lineWidth = 2;
    for (let y = 640, r = 0; y < 1060; y += 34, r++) { c.beginPath(); c.moveTo(-600, y); c.lineTo(1700, y); c.stroke(); for (let x = -600 + (r % 2) * 40; x < 1700; x += 80) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 34); c.stroke(); } }
    const fl = s.variant === 'flowers', cafe = s.variant === 'cafe';
    const studio = s.variant === 'studio', tailor = s.variant === 'tailor';
    if (s.variant === 'repair') repairWall(P); else if (WALLS[s.variant]) WALLS[s.variant](P); else if (studio) {
      // a photo studio: framed portraits, a paper backdrop roll and a softbox on its stand
      for (let i = 0; i < 4; i++) { const fx = 300 + i * 170, fy = 320 + (i % 2) * 50, fw = 130, fh = 170; fillRR(fx, fy, fw, fh, 6, '#fbf6ec'); fillRR(fx + 12, fy + 12, fw - 24, fh - 24, 3, ['#e7c1c8', '#bcd3df', '#f0d9a8', '#c9d9c0'][i]); circle(fx + fw / 2, fy + 74, 24, '#fbf6ec'); fillRR(fx + fw / 2 - 36, fy + 104, 72, 54, 22, '#fbf6ec'); }
      fillRR(960, 300, 30, 760, 8, '#2b2f3c'); fillRR(1280, 300, 30, 760, 8, '#2b2f3c'); fillRR(940, 286, 390, 40, 18, '#d9d2c6'); fillRR(990, 326, 290, 734, 0, tc('#4a5068', '#d9cdbd', '#f3ede2', tod));
      line(840, 1060, 840, 560, '#2b2f3c', 12); c.save(); c.translate(840, 520); c.rotate(0.2); fillRR(-90, -110, 180, 220, 14, '#2b2f3c'); fillRR(-76, -96, 152, 192, 8, tod < 0.4 ? '#8a93a6' : '#fff6dc'); c.restore(); glow(820, 520, 300, '#fff1c8', 0.22);
    } else if (tailor) {
      // a tailor: a rail of hanging garments, a board of thread spools, a dress form
      line(230, 330, 790, 330, '#8d97a3', 10);
      const gc = ['#3d5a98', '#b98a8f', '#2b2f3c', '#c9a24a', '#5a9a8a', '#7a4e34'];
      for (let i = 0; i < 5; i++) { const len = 300 - (i % 2) * 70; c.save(); c.translate(284 + i * 112, 330); c.rotate(Math.sin(t * 0.8 + i) * 0.012); line(0, 0, 0, 30, '#8d97a3', 5); poly([-58, 62, -18, 28, 18, 28, 58, 62, 50, len, -50, len], gc[i]); poly([-18, 28, 0, 90, 18, 28], shade(gc[i], 0.35)); line(0, 90, 0, len, shade(gc[i], -0.3), 3); c.restore(); }
      fillRR(830, 300, 270, 250, 12, '#7a5a44');
      for (let i = 0; i < 12; i++) { const sx = 858 + (i % 4) * 60, sy = 330 + Math.floor(i / 4) * 72; fillRR(sx, sy, 34, 46, 5, ['#d9624a', '#e2ad4b', '#3f8a96', '#7262d4', '#5a9a8a', '#c8507a', '#3d5a98', '#f6f0e6'][i % 8]); fillRR(sx - 5, sy - 6, 44, 8, 3, '#d9cbb4'); fillRR(sx - 5, sy + 44, 44, 8, 3, '#d9cbb4'); }
      const fx = s.formX ?? 960; line(fx, 1060, fx, 900, '#7a5a44', 10);
      poly([fx - 60, 900, fx - 72, 740, fx - 36, 700, fx + 36, 700, fx + 72, 740, fx + 60, 900], tc('#8a8478', '#e2d6c0', '#efe6d4', tod)); circle(fx, 684, 14, '#b9a98c');
      c.strokeStyle = '#e2ad4b'; c.lineWidth = 8; c.beginPath(); c.moveTo(fx - 40, 704); c.quadraticCurveTo(fx - 10, 800, fx - 56, 880); c.stroke();
    } else if (fl) flowerWall(t, tod); else if (cafe) {
      // menu board: cups and bars, no words or prices
      fillRR(260, 300, 700, 300, 16, '#232733');
      c.strokeStyle = rgba('#ffffff', 0.08); c.lineWidth = 3; rr(276, 316, 668, 268, 10); c.stroke();
      for (let i = 0; i < 3; i++) {
        const mx = 330 + i * 220, cw = [64, 78, 92][i];
        fillRR(mx + 50 - cw / 2, 426 - cw, cw, cw, 12, '#f3ead6'); c.strokeStyle = '#f3ead6'; c.lineWidth = 8; c.beginPath(); c.arc(mx + 50 + cw / 2 + 4, 426 - cw / 2, cw * 0.22, -1.3, 1.3); c.stroke();
        c.fillStyle = '#7a4e34'; ellipse(mx + 50, 426 - cw + 8, cw / 2 - 8, 6); c.fill();
        bars(mx, 460, [120, 90, 106], 12, 16, rgba('#f3ead6', 0.7));
      }
      // the espresso machine on the back counter
      fillRR(730, 850, 330, 200, 16, tc('#6c7480', '#c9c2b8', '#d5dade', tod)); fillRR(730, 850, 330, 44, 12, tc('#565e6a', '#aaa39a', '#b9c0c6', tod));
      for (let i = 0; i < 2; i++) { fillRR(790 + i * 130, 930, 70, 26, 8, '#2b2f3c'); line(825 + i * 130, 956, 825 + i * 130, 986, '#2b2f3c', 10); fillRR(800 + i * 130, 996, 50, 44, 8, '#f3ead6'); }
      for (let i = 0; i < 4; i++) fillRR(750 + i * 74, 812, 56, 40, 8, '#f3ead6');
      for (let k = 0; k < 2; k++) { const sp = (t * 0.6 + k * 0.5) % 1; c.strokeStyle = rgba('#ffffff', 0.4 * (1 - sp)); c.lineWidth = 6; c.beginPath(); c.moveTo(825 + k * 130, 920 - sp * 70); c.quadraticCurveTo(805 + k * 130, 890 - sp * 70, 825 + k * 130, 860 - sp * 70); c.stroke(); }
    } else {
    // menu board: food pictures and bars, no words or prices
    fillRR(260, 300, 700, 300, 16, '#232733');
    c.strokeStyle = rgba('#ffffff', 0.08); c.lineWidth = 3; rr(276, 316, 668, 268, 10); c.stroke();
    for (let i = 0; i < 3; i++) {
      const mx = 330 + i * 220;
      c.fillStyle = '#e6b866'; ellipse(mx + 50, 380, 56, 26); c.fill();
      c.fillStyle = '#7bbf6a'; ellipse(mx + 50, 392, 58, 8); c.fill();
      c.fillStyle = '#d9624a'; ellipse(mx + 50, 402, 54, 7); c.fill();
      c.fillStyle = '#d9a54f'; ellipse(mx + 50, 414, 56, 14); c.fill();
      bars(mx, 460, [120, 90, 106], 12, 16, rgba('#f3ead6', 0.7));
    }
    }
    // window to the street on the left: the line continues outside
    const wx = -380, wy = 300, ww = 520, wh = 760;
    c.save(); rr(wx, wy, ww, wh, 10); c.clip();
    c.fillStyle = vgrad(wy, wy + wh, [tc('#1d2a50', '#f0b08a', '#bfe2f2', tod), tc('#2f3f6e', '#ffd9a0', '#f7ecd4', tod)]); c.fillRect(wx, wy, ww, wh);
    c.fillStyle = tc('#2a3150', '#c9a08a', '#e3cfb2', tod); c.fillRect(wx, wy + 100, ww, 420);
    c.fillStyle = tc('#3a4060', '#b09090', '#cfc6b6', tod); c.fillRect(wx, wy + 620, ww, 140);
    for (let i = 0; i < (s.outside ?? 5); i++) {
      const px = wx + 40 + i * 100, py = wy + 640;
      const shf = Math.sin(t * 1.5 + i) * 3;
      c.fillStyle = ['#d9624a', '#3f8a96', '#7262d4', '#e2ad4b', '#2f9270'][i];
      rr(px - 26 + shf, py - 150, 52, 130, 22); c.fill();
      circle(px + shf, py - 175, 24, SKIN_PICK(i));
    }
    c.restore();
    c.strokeStyle = '#f3ead6'; c.lineWidth = 18; rr(wx, wy, ww, wh, 10); c.stroke();
    if (tod > 0.6) beam(wx + ww * 0.6, wy, ww, ww * 2.2, 1000, '#fff1c8', 0.08);
    // shelves of bread on the right (the flower shop has its own wall)
    for (let sh = 0; sh < (fl || studio || s.variant === 'tailor' || s.variant === 'repair' || WALLS[s.variant] ? 0 : 2); sh++) {
      const y = 360 + sh * 150;
      fillRR(1000, y + 90, 360, 14, 4, '#7a5a44');
      for (let i = 0; i < 4; i++) { c.fillStyle = sh ? '#d9a54f' : '#e6b866'; ellipse(1040 + i * 80, y + 66, 36, 26); c.fill(); c.strokeStyle = rgba('#7a4a20', 0.4); c.lineWidth = 3; for (let j = -1; j <= 1; j++) { c.beginPath(); c.moveTo(1030 + i * 80 + j * 12, y + 52); c.lineTo(1040 + i * 80 + j * 12, y + 80); c.stroke(); } }
    }
    // wall phone (ringing), right of the board
    const ringT = S.since('phone:ring'), quietT = S.since('phone:quiet'), ansT = S.since('phone:answer');
    const ringing = (s.ringing || ringT >= 0) && quietT < 0 && ansT < 0;
    const px = s.phoneX ?? 1050, py = s.phoneY ?? 700;
    const shake = ringing ? Math.sin(t * 50) * 4 : 0;
    fillRR(px - 50, py - 70, 100, 150, 16, '#f3ead6');
    c.save(); c.translate(px + shake, py - 30); c.rotate(shake * 0.02);
    fillRR(-60, -30, 120, 40, 20, acc); c.restore();
    for (let i = 0; i < 9; i++) circle(px - 22 + (i % 3) * 22, py + 20 + Math.floor(i / 3) * 18, 5, '#9aa4ae');
    if (ringing) {
      glow(px, py - 20, 200, acc2, 0.35);
      for (let k = 0; k < 3; k++) { const ph = (t * 1.8 + k / 3) % 1; c.strokeStyle = rgba(acc2, 0.9 * (1 - ph)); c.lineWidth = 7; c.beginPath(); c.arc(px, py - 20, 80 + ph * 120, -2.5, -0.64); c.stroke(); }
    }
    if (ansT >= 0) {
      // answered: a calm blue halo and voice wave
      const k = clamp(ansT / 0.3);
      glow(px, py - 20, 220, s.answerGlow || '#7fb8ff', 0.35 * k);
      c.strokeStyle = rgba('#ffffff', 0.9 * k); c.lineWidth = 6; c.lineCap = 'round';
      for (let i = 0; i < 7; i++) { const hgt = 10 + Math.abs(Math.sin(t * 9 + i * 1.3)) * 34; line(px - 72 + i * 24, py - 130 - hgt / 2, px - 72 + i * 24, py - 130 + hgt / 2, rgba('#ffffff', 0.9 * k), 8); }
    }
  });
  // the counter in front of the staff; sandwiches being built on it
  P.layer(1.0, () => {
    const cy = 1040;
    c.fillStyle = acc; c.fillRect(-600, cy + 40, 2300, 600);
    c.fillStyle = rgba('#000', 0.12); for (let x = -600; x < 1700; x += 90) c.fillRect(x, cy + 40, 6, 600);
    c.fillStyle = rgba('#ffffff', 0.12); c.fillRect(-600, cy + 40, 2300, 16);
    // a framed panel row and a dark kick plate give the counter front structure
    c.strokeStyle = rgba('#000', 0.14); c.lineWidth = 5;
    for (let x = -540; x < 1700; x += 360) { rr(x, cy + 110, 300, 230, 14); c.stroke(); }
    c.fillStyle = shade(acc, -0.45); c.fillRect(-600, cy + 380, 2300, 400);
    c.fillStyle = rgba('#ffffff', 0.08); c.fillRect(-600, cy + 380, 2300, 8);
    const fl = s.variant === 'flowers', cafe = s.variant === 'cafe', studio = s.variant === 'studio', tailor = s.variant === 'tailor' || s.variant === 'repair' || !!WALLS[s.variant], repair = s.variant === 'repair';
    // a glass display case on the counter with sandwiches inside
    const gx = s.caseX ?? 760;
    if (studio) {
      // a camera on the desk, and the open notebook: one booking in pen, a sticky note behind the page (event note:flip)
      fillRR(gx, cy - 96, 150, 96, 14, '#2b2f3c'); circle(gx + 75, cy - 46, 36, '#5b6472'); circle(gx + 75, cy - 46, 20, '#a9d3e6'); fillRR(gx + 100, cy - 112, 36, 18, 5, '#2b2f3c');
      if (s.notebook !== undefined) {
        const nx = s.notebook, fT = S.since('note:flip'), fk = fT >= 0 ? E.out(clamp(fT / 0.5)) : 0;
        c.save(); c.translate(nx, cy - 4); c.scale(0.72, 0.72); c.transform(1, 0, -0.18, 0.62, 0, 0);
        fillRR(-190, -230, 380, 236, 8, '#3a3f4a'); fillRR(-180, -222, 176, 222, 4, '#fbf6ec'); fillRR(4, -222, 176, 222, 4, '#f4eee0');
        bars(-160, -196, [120, 90, 132, 70], 9, 26, '#c9bfae');
        // the sticky note, under the right page until it lifts
        fillRR(40, -170, 110, 100, 3, '#f6d84a'); bars(54, -148, [70, 50], 9, 20, '#8a7420');
        if (fk < 1) { c.save(); c.translate(4, -222); c.transform(1 - fk * 1.7, -fk * 0.25, 0, 1, 0, 0); fillRR(0, 0, 176, 222, 4, '#fbf6ec'); bars(20, 26, [110, 80], 9, 26, '#c9bfae'); fillRR(16, 100, 144, 44, 8, rgba('#22314f', 0.9)); bars(30, 116, [90], 10, 0, '#fbf6ec'); c.restore(); }
        line(0, -222, 0, 0, rgba('#000', 0.2), 4);
        c.restore();
      }
    } else if (repair) {
      // a motor on the bench, a red toolbox
      fillRR(gx, cy - 80, 170, 80, 10, '#d9483b'); fillRR(gx, cy - 80, 170, 24, 8, shade('#d9483b', -0.2)); c.strokeStyle = '#2b2f3c'; c.lineWidth = 8; c.beginPath(); c.moveTo(gx + 50, cy - 80); c.lineTo(gx + 50, cy - 104); c.lineTo(gx + 120, cy - 104); c.lineTo(gx + 120, cy - 80); c.stroke();
      circle(gx + 270, cy - 46, 46, '#8d97a3'); circle(gx + 270, cy - 46, 20, '#2b2f3c'); fillRR(gx + 310, cy - 60, 50, 28, 6, '#5b6472');
    } else if (BENCH[s.variant]) BENCH[s.variant](P, gx, cy);
    else if (tailor) {
      // a sewing machine on the counter, cloth under the needle
      const mc = '#f3ead6', bob = Math.abs(Math.sin(t * 14)) * 10 * (s.pace === 0 ? 0 : 1);
      fillRR(gx - 130, cy - 14, 330, 16, 6, acc2); fillRR(gx, cy - 40, 280, 40, 10, mc); fillRR(gx + 196, cy - 200, 84, 170, 16, mc); fillRR(gx + 10, cy - 200, 270, 60, 22, mc); fillRR(gx + 10, cy - 200, 66, 112, 16, mc);
      line(gx + 43, cy - 90, gx + 43, cy - 44 + bob, '#8d97a3', 5); fillRR(gx + 28, cy - 96, 30, 12, 4, '#8d97a3');
      circle(gx + 292, cy - 150, 34, '#2b2f3c'); circle(gx + 292, cy - 150, 12, '#8d97a3'); fillRR(gx + 120, cy - 244, 30, 44, 6, acc); fillRR(gx + 114, cy - 250, 42, 8, 3, '#d9cbb4');
    } else if (fl) flowerBuckets(gx, cy, t); else {
    fillRR(gx - 10, cy - 150, 280, 160, 14, rgba('#dff3f4', 0.35));
    c.strokeStyle = rgba('#ffffff', 0.7); c.lineWidth = 4; rr(gx - 10, cy - 150, 280, 160, 14); c.stroke();
    if (cafe) for (let i = 0; i < 3; i++) { const sx = gx + 40 + i * 85; c.fillStyle = i % 2 ? '#c98a4a' : '#e0a85a'; ellipse(sx, cy - 28, 34, 20); c.fill(); c.strokeStyle = rgba('#7a4a20', 0.35); c.lineWidth = 3; for (let j = -1; j <= 1; j++) { c.beginPath(); c.moveTo(sx + j * 14 - 4, cy - 44); c.lineTo(sx + j * 14 + 4, cy - 12); c.stroke(); } }
    else for (let i = 0; i < 3; i++) { const sx = gx + 40 + i * 85; c.fillStyle = '#e6b866'; ellipse(sx, cy - 40, 34, 14); c.fill(); c.fillStyle = '#7bbf6a'; ellipse(sx, cy - 32, 36, 5); c.fill(); c.fillStyle = '#d9624a'; ellipse(sx, cy - 26, 32, 5); c.fill(); c.fillStyle = '#d9a54f'; ellipse(sx, cy - 18, 34, 9); c.fill(); }
    c.fillStyle = rgba('#ffffff', 0.25); poly([gx + 20, cy - 146, gx + 60, cy - 146, gx + 20, cy + 6, gx - 6, cy + 6]);
    }
    fillRR(-620, cy, 2340, 48, 8, tc('#c9c3b8', '#efe2cf', '#f6f1e8', tod));
    // the build: bread, then fillings stacking in a loop (everyone busy)
    const spots = s.builds ?? [410, 650];
    spots.forEach((bx, i) => {
      const ph = ((t * (s.pace ?? 0.9)) + i * 0.37) % 1;
      if (fl) { bouquet(bx, cy + 2, s.pace === 0 ? 2 + (i * 2) % 4 : Math.floor(ph * 7), i); return; }
      if (cafe) { paperCup(bx, cy, acc2, ph > 0.55, t + i); return; }
      if (studio || tailor) return;
      const layers = Math.floor(ph * 6);
      const by = cy + 4;
      c.fillStyle = '#e6b866'; ellipse(bx, by - 6, 70, 16); c.fill();
      const fills = ['#7bbf6a', '#d9624a', '#f2d36b', '#c9805a', '#e6b866'];
      for (let l = 0; l < Math.min(layers, 5); l++) { c.fillStyle = fills[l]; ellipse(bx, by - 18 - l * 10, 68 - (l === 4 ? 4 : 0), l === 4 ? 18 : 8); c.fill(); }
      fillRR(bx - 100, by - 2, 200, 8, 4, '#d9cbb4');
    });
    // a finished order waiting on the counter (`ready: x`, `readyName`); event `cup:take` lifts it away
    if (s.ready !== undefined) {
      const tk = S.since('cup:take'), up = tk >= 0 ? E.out(clamp(tk / 0.45)) : 0;
      if (up < 1) {
        c.save(); c.translate(0, -up * 60); c.globalAlpha = 1 - up;
        paperCup(s.ready, cy, acc2, true, t, 1.5);
        if (s.readyName) { c.save(); c.translate(s.ready + 96, cy - 6); c.rotate(-0.05); fillRR(-10, -74, 150, 74, 8, '#fbf6ec'); text(s.readyName, 65, -26, { size: 38, weight: 700, color: '#22314f', align: 'center' }); c.restore(); }
        c.restore();
      }
    }
    // order tickets on a rail (the flower shop keeps this wall for its buckets)
    if (!fl && !studio && !tailor) line(780, cy - 230, 1100, cy - 230, '#9aa4ae', 6);
    for (let i = 0; i < (fl || studio || tailor ? 0 : 4); i++) { const sw = Math.sin(t * 2 + i) * 0.05; c.save(); c.translate(810 + i * 80, cy - 228); c.rotate(sw); fillRR(-28, 0, 56, 90, 4, '#fbf6ec'); bars(-18, 16, [36, 26, 32], 6, 10, '#c9bfae'); c.restore(); }
  });
}
// a pest control shop: sprayer tanks on a shelf, boxed traps, a bee suit on a hook, a round no-bugs sign (no words)
function pestWall(P) {
  const s = P.set, tod = P.tod, t = P.t, on = 1 - clamp(tod * 1.3) * 0.8;
  pendant(P, 380, -400, 500, on); pendant(P, 940, -400, 500, on * 0.8);
  // the bee suit
  const bx = 300; line(bx - 60, 318, bx + 60, 318, '#8d97a3', 8); line(bx, 318, bx, 344, '#8d97a3', 6);
  const suit = tc('#9aa3b4', '#ece4d4', '#fbf8f0', tod);
  poly([bx - 70, 380, bx - 30, 344, bx + 30, 344, bx + 70, 380, bx + 96, 560, bx + 62, 566, bx + 50, 440, bx + 46, 620, bx + 52, 880, bx + 8, 880, bx, 660, bx - 8, 880, bx - 52, 880, bx - 46, 620, bx - 50, 440, bx - 62, 566, bx - 96, 560], suit);
  line(bx, 380, bx, 620, shade(suit, -0.18), 4); ellipse(bx, 350, 62, 16, shade(suit, -0.12)); fillRR(bx - 34, 300, 68, 48, 20, shade(suit, -0.05)); fillRR(bx - 28, 350, 56, 40, 6, rgba('#2b2f3c', 0.35));
  // the sign: a bug in a red ring with a bar
  const gx = 560, gy = 400; circle(gx, gy, 78, '#fbf6ec'); ellipse(gx, gy + 6, 22, 32, '#2b2f3c'); circle(gx, gy - 30, 14, '#2b2f3c'); c.strokeStyle = '#2b2f3c'; c.lineWidth = 5; c.lineCap = 'round';
  for (const d of [-1, 1]) for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(gx + d * 18, gy - 8 + i * 16); c.lineTo(gx + d * 44, gy - 20 + i * 20); c.stroke(); }
  c.strokeStyle = '#d9483b'; c.lineWidth = 13; c.beginPath(); c.arc(gx, gy, 72, 0, TAU); c.stroke(); line(gx - 50, gy - 50, gx + 50, gy + 50, '#d9483b', 13);
  // the shelf of sprayer tanks, traps under it
  fillRR(690, 520, 470, 18, 6, '#7a5a44'); line(720, 538, 720, 580, '#5b4636', 8); line(1130, 538, 1130, 580, '#5b4636', 8);
  ['#3f8a96', '#e2ad4b', '#5a9a3a'].forEach((cl, i) => { const x = 740 + i * 140; fillRR(x, 370, 92, 150, 22, cl); fillRR(x, 420, 92, 30, 0, rgba('#ffffff', 0.35)); fillRR(x + 32, 340, 28, 34, 6, '#2b2f3c'); line(x + 46, 340, x + 46, 318, '#8d97a3', 6); line(x + 28, 318, x + 64, 318, '#8d97a3', 8); c.strokeStyle = '#2b2f3c'; c.lineWidth = 6; c.beginPath(); c.moveTo(x + 92, 400); c.quadraticCurveTo(x + 128, 430, x + 112, 500); c.stroke(); });
  for (let i = 0; i < 5; i++) { fillRR(700 + i * 92, 600 + (i % 2) * 6, 80, 54, 6, i % 2 ? '#c9a57a' : '#b98f62'); fillRR(712 + i * 92, 614 + (i % 2) * 6, 56, 8, 3, rgba('#000', 0.18)); }
}
// its counter top: an open box of traps and a clipboard
function pestBench(P, gx, cy) {
  fillRR(gx, cy - 70, 190, 70, 8, '#c9a57a'); fillRR(gx, cy - 70, 190, 16, 6, shade('#c9a57a', -0.2));
  c.strokeStyle = '#8d97a3'; c.lineWidth = 5; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(gx + 30 + i * 44, cy - 72, 16, Math.PI, 0); c.stroke(); }
  c.save(); c.translate(gx + 290, cy - 6); c.transform(1, 0, -0.25, 0.6, 0, 0); fillRR(-60, -120, 120, 150, 8, '#7a5a44'); fillRR(-50, -104, 100, 126, 4, '#fbf6ec'); bars(-36, -84, [70, 52, 64, 40], 8, 18, '#c9bfae'); fillRR(-24, -128, 48, 20, 6, '#8d97a3'); c.restore();
}
// an escape room (`room` `variant: "escape"`): a bookcase that is a secret door (ajar, light behind it; event `door:open` swings it), a wall clock whose hands run backwards, a chest with a padlock, a key on a hook, one hanging bulb
function escapeRoom(P, wall, floorY) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  P.layer(0.9, () => {
    const oT = S.since('door:open'), ok = oT >= 0 ? E.inOut(clamp(oT / 1.2)) : 0, gap = 26 + 90 * ok, wood = '#3a2a24';
    // light from behind the bookcase door
    glow(470 + gap / 2, 820, 420, '#ffb45e', 0.25 + 0.3 * ok); fillRR(470, 420, gap, floorY - 420, 4, '#ffcf80');
    fillRR(140, 400, 330, floorY - 400, 8, wood); const r = rng(14);
    for (let sh = 0; sh < 4; sh++) { const y = 440 + sh * 196; c.fillStyle = rgba('#000', 0.35); c.fillRect(158, y + 150, 294, 14); let x = 166;
      while (x < 430) { const w = 18 + r() * 22, h = 84 + r() * 54; fillRR(x, y + 150 - h, w, h, 3, r.pick(['#6a3a3a', '#8a6a3a', '#2f5a5a', '#c9bfae', '#4a3a6a', '#3a5a3a'])); x += w + 4; } }
    fillRR(134, 392, 342, 16, 5, shade(wood, 0.2));
    // the clock that runs backwards
    const cx = 700, cy = 520; circle(cx, cy, 124, '#0e0c16'); circle(cx, cy, 112, '#efe6d0'); for (let i = 0; i < 12; i++) { const a = i * TAU / 12; line(cx + Math.cos(a) * 92, cy + Math.sin(a) * 92, cx + Math.cos(a) * 104, cy + Math.sin(a) * 104, '#2b2f3c', i % 3 ? 4 : 8); }
    const am = -t * 1.6, ah = -t * 0.14 + 1; line(cx, cy, cx + Math.cos(ah) * 56, cy + Math.sin(ah) * 56, '#2b2f3c', 10); line(cx, cy, cx + Math.cos(am) * 88, cy + Math.sin(am) * 88, '#b5443a', 6); circle(cx, cy, 9, '#2b2f3c');
    // a key on a hook
    circle(930, 640, 7, '#8d97a3'); line(930, 640, 930, 690, '#8d97a3', 3); c.strokeStyle = '#f2c94c'; c.lineWidth = 7; c.beginPath(); c.arc(930, 708, 16, 0, TAU); c.stroke(); line(930, 724, 930, 780, '#f2c94c', 7); line(930, 760, 946, 760, '#f2c94c', 6); line(930, 778, 944, 778, '#f2c94c', 6);
    // the chest and its padlock
    softShadow(900, floorY + 6, 170, 14, 0.4); fillRR(780, floorY - 150, 240, 150, 12, '#5a3a2a'); fillRR(780, floorY - 150, 240, 56, 12, '#6a4430'); fillRR(800, floorY - 150, 18, 150, 0, '#8a6a3a'); fillRR(982, floorY - 150, 18, 150, 0, '#8a6a3a');
    c.strokeStyle = '#c9c9cf'; c.lineWidth = 8; c.beginPath(); c.arc(900, floorY - 98, 16, Math.PI, 0); c.stroke(); fillRR(878, floorY - 98, 44, 38, 6, '#f2c94c'); circle(900, floorY - 80, 5, '#2b2f3c');
    // one hanging bulb
    line(560, -400, 560, 250, '#0e0c16', 5); glow(560, 280, 380, '#ffd9a0', 0.32 + 0.04 * Math.sin(t * 3)); circle(560, 280, 24, '#fff2c8');
  });
}
// an upholstery workshop (`variant: "upholstery"`): fabric rolls on a rack, a board of swatches, an armchair on the bench
function upholWall(P) {
  const tod = P.tod, on = 1 - clamp(tod * 1.3) * 0.8;
  pendant(P, 380, -400, 500, on); pendant(P, 940, -400, 500, on * 0.8);
  const wood = tc('#3a2c28', '#7a5a44', '#8f6a4c', tod), cols = ['#b5542f', '#3f6a8a', '#e2ad4b', '#5a9a78', '#8a5a7a', '#d9c7a6'];
  fillRR(92, 350, 16, 500, 4, wood); fillRR(492, 350, 16, 500, 4, wood);
  cols.forEach((col, i) => { const y = 376 + i * 78, k = tc(shade(col, -0.5), shade(col, -0.12), col, tod);
    fillRR(112, y, 376, 58, 29, k); circle(459, y + 29, 29, shade(k, -0.14)); circle(459, y + 29, 9, tc('#2a2430', '#c9bfae', '#f3ead6', tod)); });
  fillRR(640, 380, 300, 300, 12, wood); 
  for (let i = 0; i < 9; i++) { const col = cols[(i * 5 + 1) % 6]; fillRR(660 + (i % 3) * 92, 400 + Math.floor(i / 3) * 92, 78, 78, 8, tc(shade(col, -0.5), shade(col, -0.12), col, tod)); }
}
function upholBench(P, gx, cy) {
  const a = P.set.accent2 || '#3f6a8a', wood = '#7a5a44';
  c.save(); c.translate(gx + 150, cy);
  fillRR(-96, -28, 14, 28, 3, wood); fillRR(82, -28, 14, 28, 3, wood);
  fillRR(-92, -250, 184, 180, 34, a); fillRR(-74, -232, 148, 130, 24, shade(a, 0.1));
  for (const bx of [-38, 0, 38]) circle(bx, -180, 5, shade(a, -0.25));
  fillRR(-118, -150, 44, 124, 18, shade(a, -0.1)); fillRR(74, -150, 44, 124, 18, shade(a, -0.1));
  fillRR(-84, -96, 168, 50, 18, shade(a, 0.18)); fillRR(-104, -52, 208, 26, 8, shade(a, -0.2));
  c.restore();
  fillRR(gx + 300, cy - 18, 90, 18, 6, '#d9c7a6'); fillRR(gx + 330, cy - 60, 16, 44, 4, wood); fillRR(gx + 312, cy - 84, 52, 30, 8, '#8d97a3');
}
// a flooring store (`variant: "flooring"`): a wall of plank samples, a board of tile and carpet squares, rolls of carpet in the corner
function flooringWall(P) {
  const tod = P.tod, on = 1 - clamp(tod * 1.3) * 0.8;
  pendant(P, 380, -400, 500, on); pendant(P, 940, -400, 500, on * 0.8);
  ['#c9a06a', '#a8743f', '#e0c08e', '#7a5236', '#b98a52', '#d8b27a', '#8f6a4c'].forEach((col, i) => { const x = 110 + i * 70, k = tc(shade(col, -0.5), shade(col, -0.12), col, tod);
    fillRR(x, 340, 62, 470, 6, k); for (let j = 0; j < 3; j++) line(x + 8, 420 + j * 130 + (i % 2) * 40, x + 54, 420 + j * 130 + (i % 2) * 40, shade(k, -0.16), 3);
    circle(x + 31, 362, 5, shade(k, -0.3)); });
  fillRR(640, 360, 250, 330, 12, tc('#2c2622', '#6a5140', '#7d5f49', tod));
  ['#8d97a3', '#d9c7a6', '#5a7a8a', '#b5542f', '#e9e4d8', '#6b7a5a'].forEach((col, i) => fillRR(660 + (i % 2) * 110, 380 + Math.floor(i / 2) * 102, 100, 92, 8, tc(shade(col, -0.5), shade(col, -0.12), col, tod)));
  ['#3f6a8a', '#b0566b', '#5a9a78'].forEach((col, i) => { const x = 950 + i * 70, h = 520 - i * 50, k = tc(shade(col, -0.5), shade(col, -0.12), col, tod);
    fillRR(x, 880 - h, 62, h, 26, k); ellipse(x + 31, 880 - h + 14, 31, 14, shade(k, 0.16)); ellipse(x + 31, 880 - h + 14, 12, 5, shade(k, -0.3)); });
}
// its counter top: an open laptop (`laptopOn: false` for dark) and a fan of sample boards
function flooringBench(P, gx, cy) {
  const on = P.set.laptopOn !== false;
  fillRR(gx + 20, cy - 12, 200, 12, 4, '#8d97a3'); c.save(); c.translate(gx + 30, cy - 12); fillRR(0, -124, 180, 124, 8, '#2b2f3c'); fillRR(8, -116, 164, 104, 4, on ? '#eaf2fb' : '#3a3f4a');
  if (on) { fillRR(18, -106, 144, 40, 4, '#c9a06a'); bars(18, -56, [110, 80], 8, 14, '#9aa4ae'); } c.restore();
  ['#a8743f', '#e0c08e', '#7a5236'].forEach((col, i) => { c.save(); c.translate(gx + 320 + i * 26, cy - 4); c.rotate(-0.25 + i * 0.22); fillRR(-22, -120, 44, 120, 5, col); c.restore(); });
}
// a butcher shop (`variant: "butcher"`): white tiles, a rail of sausages and hams on hooks, a chalk board with no words
function butcherWall(P) {
  const tod = P.tod, t = P.t, on = 1 - clamp(tod * 1.3) * 0.8;
  pendant(P, 380, -400, 500, on); pendant(P, 940, -400, 500, on * 0.8);
  const tile = tc('#2f3340', '#d8d2c6', '#f1ede4', tod), grout = shade(tile, -0.1);
  fillRR(90, 330, 1080, 380, 0, tile); for (let x = 90; x <= 1170; x += 90) line(x, 330, x, 710, grout, 3); for (let y = 330; y <= 710; y += 76) line(90, y, 1170, y, grout, 3);
  line(90, 330, 1170, 330, tc('#3a2c28', '#8a3a34', '#a8433f', tod), 14);
  line(120, 400, 620, 400, '#8d97a3', 8);
  for (let i = 0; i < 5; i++) { const x = 160 + i * 100, sw = Math.sin(t * 1.2 + i) * 0.03; c.save(); c.translate(x, 400); c.rotate(sw); line(0, 0, 0, 30, '#8d97a3', 5);
    if (i % 3 === 1) { const ham = tc('#4a2a2a', '#a8554a', '#c46a5a', tod); ellipse(0, 120, 46, 80, ham); fillRR(-10, 30, 20, 30, 6, tc('#5a4a3a', '#d9c7a6', '#efe2c8', tod)); ellipse(-12, 110, 14, 40, shade(ham, 0.12)); }
    else { const sau = tc('#4a2420', '#9a4034', '#b5503f', tod); for (let j = 0; j < 3; j++) { fillRR(-14, 34 + j * 66, 28, 60, 14, sau); line(-10, 34 + j * 66, 10, 34 + j * 66, '#efe2c8', 3); } }
    c.restore(); }
  fillRR(830, 370, 300, 250, 12, tc('#1c2028', '#2b3038', '#333a44', tod)); bars(858, 410, [180, 130, 200, 150], 12, 34, rgba('#f3ead6', 0.75));
  for (let i = 0; i < 4; i++) circle(1096, 416 + i * 46, 7, rgba('#e2ad4b', 0.9));
}
// its counter top: a scale, and the order notebook with its pencil
function butcherBench(P, gx, cy) {
  const s = P.set, nb = s.nb || 1, fy = nb > 1 ? 0.85 : 0.55;
  if (s.scale !== false) { fillRR(gx + 10, cy - 30, 150, 30, 8, '#c9ced6'); fillRR(gx + 76, cy - 56, 18, 28, 2, '#8d97a3'); circle(gx + 85, cy - 110, 58, '#fbf6ec');
    c.strokeStyle = '#8d97a3'; c.lineWidth = 6; c.beginPath(); c.arc(gx + 85, cy - 110, 58, 0, TAU); c.stroke(); line(gx + 85, cy - 110, gx + 110, cy - 142, '#d9483b', 5); circle(gx + 85, cy - 110, 6, '#2b2f3c'); }
  c.save(); c.translate(gx + 300, cy - 4); c.scale(nb, nb); c.transform(1, 0, -0.3, fy, 0, 0); fillRR(-94, -114, 188, 138, 8, '#7a5a44'); fillRR(-90, -110, 180, 130, 6, '#fbf6ec'); line(0, -110, 0, 20, '#c9bfae', 4); bars(-78, -92, [64, 50, 70, 44, 60], 6, 16, '#9aa4ae'); bars(12, -92, [60, 70, 40, 66], 6, 16, '#9aa4ae');
  if (s.smudge) { ellipse(62, -37, 22, 9, rgba('#2b2f3c', 0.5)); ellipse(54, -33, 14, 6, rgba('#2b2f3c', 0.4)); }
  c.restore();
  c.save(); c.translate(gx + 300 + 110 * nb, cy - 10); c.scale(nb, nb); c.rotate(-0.5); fillRR(-50, -5, 100, 10, 3, '#e2ad4b'); poly([50, -5, 66, 0, 50, 5], '#2b2f3c'); c.restore();
}
// an auto glass shop (`variant: "glass"`): windshields leaning in a rack, suction cups on hooks, a wall calendar with the last day ringed
function glassWall(P) {
  const tod = P.tod, on = 1 - clamp(tod * 1.3) * 0.8;
  pendant(P, 380, -400, 500, on); pendant(P, 940, -400, 500, on * 0.8);
  const fr = tc('#2c3340', '#59657a', '#6f7c92', tod), gl = tc('#2a4460', '#8fb8cf', '#b9dcec', tod);
  fillRR(110, 800, 520, 20, 6, fr); line(130, 420, 130, 800, fr, 12);
  for (let i = 0; i < 3; i++) { c.save(); c.translate(170 + i * 130, 800); c.rotate(-0.1 - i * 0.02);
    c.beginPath(); c.moveTo(-10, 0); c.lineTo(250, 0); c.quadraticCurveTo(262, -170, 214, -330); c.lineTo(26, -330); c.quadraticCurveTo(-22, -170, -10, 0); c.closePath(); c.fillStyle = rgba(gl, 0.55 + i * 0.12); c.fill(); c.strokeStyle = fr; c.lineWidth = 8; c.stroke();
    line(40, -290, 110, -60, rgba('#ffffff', 0.35), 10); line(80, -290, 130, -130, rgba('#ffffff', 0.2), 6); c.restore(); }
  for (let i = 0; i < 3; i++) { const x = 770 + i * 110; line(x, 380, x, 420, '#8d97a3', 6); fillRR(x - 34, 420, 68, 16, 8, '#2b2f3c'); circle(x - 22, 452, 20, '#e2ad4b'); circle(x + 22, 452, 20, '#e2ad4b'); }
  fillRR(760, 520, 260, 220, 10, tc('#3a3f4a', '#e6dfd2', '#fbf6ec', tod)); fillRR(760, 520, 260, 44, 10, tc('#5a2a2a', '#b5443a', '#d9483b', tod));
  for (let i = 0; i < 20; i++) circle(790 + (i % 5) * 50, 596 + Math.floor(i / 5) * 38, 6, rgba('#2b2f3c', 0.28));
  c.strokeStyle = '#d9483b'; c.lineWidth = 5; c.beginPath(); c.arc(990, 710, 17, 0, TAU); c.stroke();
}
// its counter top: a notepad, a pen, a small desk lamp that glows at night
function glassBench(P, gx, cy) {
  c.save(); c.translate(gx + 150, cy - 4); c.transform(1, 0, -0.3, 0.6, 0, 0); fillRR(-70, -120, 140, 140, 6, '#fbe9a8'); fillRR(-70, -120, 140, 22, 4, '#e2ad4b'); bars(-50, -80, [80, 56], 8, 18, '#b9a56a'); c.restore();
  c.save(); c.translate(gx + 250, cy - 10); c.rotate(-0.4); fillRR(-44, -5, 88, 10, 4, '#2f8fb8'); c.restore();
  fillRR(gx + 330, cy - 14, 90, 14, 6, '#2b2f3c'); line(gx + 375, cy - 14, gx + 350, cy - 110, '#2b2f3c', 8); poly([gx + 318, cy - 150, gx + 392, cy - 136, gx + 380, cy - 96, gx + 322, cy - 108], '#2b2f3c');
  if (P.tod < 0.5) glow(gx + 350, cy - 70, 150, '#ffd9a0', 0.4);
}
const WALLS = { pest: pestWall, upholstery: upholWall, flooring: flooringWall, butcher: butcherWall, glass: glassWall }, BENCH = { pest: pestBench, upholstery: upholBench, flooring: flooringBench, butcher: butcherBench, glass: glassBench };
// a repair shop wall: a slate where test calls are tallied (events `tally:1`, `tally:4`, `tally:7`, `tally:10`, or
// `tally: n`), a pegboard of tools, washing machines behind the counter (one drum turning)
function repairWall(P) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S;
  // two work lamps keep the shop warm at night
  const on = 1 - clamp(tod * 1.3) * 0.8;
  pendant(P, 400, -400, 520, on); pendant(P, 960, -400, 520, on * 0.8);
  // pegboard
  c.save(); c.translate(50, 0);
  fillRR(640, 290, 470, 250, 10, tc('#3d3a36', '#a68a6a', '#c9a57a', tod));
  c.fillStyle = rgba('#000', 0.14); for (let i = 0; i < 60; i++) circle(662 + (i % 12) * 39, 312 + Math.floor(i / 12) * 48, 3, rgba('#000', 0.16));
  c.lineCap = 'round';
  line(700, 330, 700, 480, '#8d97a3', 14); circle(700, 322, 22, '#8d97a3'); circle(700, 314, 10, tc('#3d3a36', '#a68a6a', '#c9a57a', tod));
  line(790, 330, 790, 430, '#8d97a3', 8); fillRR(774, 420, 32, 80, 10, '#d9483b');
  line(870, 330, 852, 440, '#5b6472', 9); line(870, 330, 888, 440, '#5b6472', 9); fillRR(840, 430, 22, 70, 8, '#e2ad4b'); fillRR(878, 430, 22, 70, 8, '#e2ad4b');
  c.strokeStyle = '#2b2f3c'; c.lineWidth = 12; c.beginPath(); c.arc(1010, 410, 60, 0, TAU); c.stroke(); c.restore();
  // the slate
  const cnt = [[1, 'tally:1'], [4, 'tally:4'], [7, 'tally:7'], [10, 'tally:10']];
  let marks = s.tally || 0, last = 0;
  for (const [n, ev] of cnt) { const T = S.since(ev); if (T >= 0) marks = Math.max(marks, Math.min(n, last + T / 0.22)); last = n; }
  if (s.slate !== false) {
    fillRR(196, 380, 330, 230, 10, '#7a5a44'); fillRR(210, 394, 302, 202, 6, '#252a33');
    c.strokeStyle = '#f3ead6'; c.lineWidth = 8;
    for (let i = 0; i < Math.floor(marks + 0.001); i++) {
      const g = Math.floor(i / 5), k = i % 5, gx = 244 + g * 138, gy = 440;
      c.beginPath(); if (k < 4) { c.moveTo(gx + k * 24, gy); c.lineTo(gx + k * 24 - 4, gy + 110); } else { c.moveTo(gx - 20, gy + 84); c.lineTo(gx + 92, gy + 26); } c.stroke();
    }
  }
  // washing machines
  for (let i = 0; i < 3; i++) {
    const mx = 650 + i * 250, my = 700, on = i === (s.spin ?? 1);
    fillRR(mx, my, 230, 380, 14, tc('#7c8494', '#dcd6cc', '#f4f1ea', tod)); fillRR(mx, my, 230, 64, 12, tc('#636b7c', '#c4bdb2', '#dcd8cf', tod));
    circle(mx + 40, my + 32, 15, '#2b2f3c'); fillRR(mx + 90, my + 22, 100, 20, 8, tc('#2b3040', '#56606e', '#6c7684', tod)); if (on) circle(mx + 200, my + 32, 6, '#5fe08a');
    circle(mx + 115, my + 210, 92, '#8d97a3'); circle(mx + 115, my + 210, 76, tc('#141a2c', '#2b3a52', '#33506a', tod));
    c.save(); c.translate(mx + 115, my + 210); if (on) c.rotate(t * 3); c.strokeStyle = rgba('#ffffff', 0.22); c.lineWidth = 10; for (let k = 0; k < 3; k++) { c.rotate(TAU / 3); c.beginPath(); c.arc(0, 0, 50, 0, 1.1); c.stroke(); } c.restore();
    c.strokeStyle = rgba('#ffffff', 0.3); c.lineWidth = 5; c.beginPath(); c.arc(mx + 115, my + 210, 64, -2.4, -1.5); c.stroke();
  }
}
// a paper cup on the counter: sleeve in the accent, a lid once it is made, steam before
function paperCup(bx, cy, col, lid, t, k = 1) {
  c.save(); c.translate(bx, cy + 2); c.scale(k, k);
  poly([-30, -84, 30, -84, 23, 0, -23, 0], '#fbf6ec'); poly([-28, -60, 28, -60, 25, -24, -25, -24], col);
  if (lid) { fillRR(-34, -96, 68, 14, 6, '#f3ead6'); fillRR(-24, -104, 48, 10, 5, '#f3ead6'); }
  else { c.fillStyle = '#7a4e34'; ellipse(0, -84, 28, 5); c.fill(); for (let j = 0; j < 2; j++) { const sp = (t * 0.8 + j * 0.5) % 1; c.strokeStyle = rgba('#ffffff', 0.5 * (1 - sp)); c.lineWidth = 5; c.beginPath(); c.moveTo(-10 + j * 20, -92 - sp * 50); c.quadraticCurveTo(-22 + j * 20, -112 - sp * 50, -10 + j * 20, -132 - sp * 50); c.stroke(); } }
  c.restore();
}
// moving boxes: `boxes: [[x, y, scale, z]]` (y is the floor line), in a room or on a street
function boxes(P) {
  for (const [x, y, k = 1, z = 1.03] of P.set.boxes || []) P.layer(z, () => {
    const w = 170 * k, h = 130 * k, col = tc('#6e5440', '#b98a5a', '#cfa06a', P.tod);
    softShadow(x, y + 4, w * 0.6, 12, 0.3);
    fillRR(x - w / 2, y - h, w, h, 4, col);
    c.fillStyle = rgba('#000', 0.12); c.fillRect(x - w / 2, y - h, w, h * 0.16);
    c.fillStyle = rgba('#f3e2b8', 0.8); c.fillRect(x - w * 0.09, y - h, w * 0.18, h);
    bars(x - w * 0.4, y - h * 0.5, [w * 0.2, w * 0.14], 6 * k, 10 * k, rgba('#000', 0.2));
  });
}
// the flower shop: one flower, a bouquet lying on the counter (heads = how far it is made), buckets, the wall
const PETAL = ['#e86a8a', '#f2b134', '#f6f0e6', '#b9a6f0', '#ff8a5c', '#d9483b'];
export function flower(x, y, r, colr, core = '#f6d36b') { for (let i = 0; i < 5; i++) circle(x + Math.cos(i * 1.2566 - 1.57) * r * 0.62, y + Math.sin(i * 1.2566 - 1.57) * r * 0.62, r * 0.52, colr); circle(x, y, r * 0.36, core); }
function bouquet(bx, by, heads, seed) {
  // lying on its side: paper cone to the right, stems to the left, heads fanned at the top
  c.save(); c.translate(bx, by - 10); c.rotate(-0.12); c.scale(1.3, 1.3);
  for (let i = 0; i < 5; i++) line(-86 - i * 6, 6 - i * 2, 20, -10 + i * 3, '#4f9a5a', 5);
  poly([-10, -40, 96, -12, 96, 12, -10, 22], '#f3ead6'); poly([-10, -40, 30, -22, 30, 14, -10, 22], '#e6dcc4');
  line(18, -30, 18, 18, '#d9624a', 6);
  for (let i = 0; i < Math.min(heads, 6); i++) flower(92 + (i % 3) * 22 + (i > 2 ? 10 : 0), -34 + (i % 3) * 20 - (i > 2 ? 16 : 0), 17, PETAL[(i + seed) % 6]);
  c.restore();
}
function flowerBuckets(gx, cy, t) {
  for (let b = 0; b < 3; b++) {
    const x = gx + b * 100, sway = Math.sin(t * 1.1 + b) * 3;
    for (let i = 0; i < 5; i++) { const fx = x + 10 + i * 16 + sway * (i % 2 ? 1 : -1), fy = cy - 150 - ((i * 37 + b * 23) % 50); line(x + 40, cy - 60, fx, fy, '#4f9a5a', 5); flower(fx, fy, 19, PETAL[(i + b * 2) % 6]); }
    poly([x, cy - 84, x + 80, cy - 84, x + 70, cy + 2, x + 10, cy + 2], ['#8fb8d8', '#cfd6dc', '#9ad0c0'][b]); fillRR(x - 4, cy - 90, 88, 12, 6, '#e9edf2');
  }
}
function flowerWall(t, tod) {
  // a dark green board with two wreaths and ribbon spools, a plant shelf on the calm left wall, tall vases on the right
  fillRR(560, 300, 400, 300, 16, '#1f3a34'); c.strokeStyle = rgba('#ffffff', 0.08); c.lineWidth = 3; rr(576, 316, 368, 268, 10); c.stroke();
  for (let i = 0; i < 2; i++) {
    const wx = 660 + i * 200, wy = 425;
    c.strokeStyle = '#4f9a5a'; c.lineWidth = 26; c.beginPath(); c.arc(wx, wy, 66, 0, TAU); c.stroke();
    c.strokeStyle = '#3a7a48'; c.lineWidth = 8; c.beginPath(); c.arc(wx, wy, 66, 0, TAU); c.stroke();
    for (let k = 0; k < 6; k++) flower(wx + Math.cos(k * 1.047 + i) * 66, wy + Math.sin(k * 1.047 + i) * 66, 15, PETAL[(k + i * 2) % 6]);
    line(wx, 316, wx, wy - 80, '#c9bfae', 4);
  }
  for (let i = 0; i < 5; i++) { fillRR(600 + i * 64, 546, 44, 26, 8, PETAL[(i + 1) % 6]); circle(622 + i * 64, 559, 6, '#1f3a34'); }
  // two hanging baskets above the board (the left of the wall stays calm for the time stamp)
  for (let i = 0; i < 2; i++) {
    const hx = 700 + i * 230, hy = 150 + i * 50, sw = Math.sin(t * 0.7 + i * 2) * 4;
    line(hx, -400, hx + sw * 0.3, hy - 30, '#c9bfae', 4);
    for (let k = 0; k < 7; k++) { c.save(); c.translate(hx + sw * 0.3, hy); c.rotate(-1.5 + k * 0.5 + sw * 0.012); ellipse(0, 46, 12, 44, k % 2 ? '#4f9a5a' : '#3a7a48'); c.restore(); }
    poly([hx - 44 + sw * 0.3, hy - 30, hx + 44 + sw * 0.3, hy - 30, hx + 30 + sw * 0.3, hy + 16, hx - 30 + sw * 0.3, hy + 16], ['#d9624a', '#e9b44c'][i]);
    flower(hx - 20 + sw * 0.3, hy - 40, 14, PETAL[i]); flower(hx + 14 + sw * 0.3, hy - 46, 14, PETAL[i + 3]);
  }
  fillRR(200, 606, 320, 14, 4, '#7a5a44');
  for (let i = 0; i < 3; i++) { const px = 250 + i * 110, sw = Math.sin(t * 0.8 + i) * 2; for (let k = 0; k < 5; k++) { c.save(); c.translate(px, 566); c.rotate(-0.9 + k * 0.45 + sw * 0.01); ellipse(0, -44, 11, 34, k % 2 ? '#4f9a5a' : '#3a7a48'); c.restore(); } poly([px - 28, 560, px + 28, 560, px + 22, 606, px - 22, 606], ['#d9624a', '#f3ead6', '#e9b44c'][i]); }
  for (let sh = 0; sh < 2; sh++) {
    const y = 360 + sh * 150; fillRR(1000, y + 90, 360, 14, 4, '#7a5a44');
    for (let i = 0; i < 3; i++) { const vx = 1050 + i * 110, sw = Math.sin(t * 0.9 + i + sh) * 2; fillRR(vx - 22, y + 30, 44, 60, 12, ['#cfe3ee', '#f3ead6', '#9ad0c0'][(i + sh) % 3]); for (let k = 0; k < 3; k++) { line(vx, y + 34, vx - 22 + k * 22 + sw, y - 20 + (k % 2) * 14, '#4f9a5a', 4); flower(vx - 22 + k * 22 + sw, y - 20 + (k % 2) * 14, 15, PETAL[(k + i + sh * 3) % 6]); } }
  }
}
const SKIN_PICK = (i) => ['#f5d3b8', '#bf845a', '#74462d', '#ebbd98', '#9a6342'][i % 5];

// ------------------------------------------------------------------ backdrop: an open sky field for the lesson and the lockup
// the lake: far shore of pines, water with glitter, a dock; `sitter: {x, skin, shorts}` draws the legs of a figure
// sitting on the dock edge (place the figure with pose sit or rest at y = dockY + 250)
function lake(P) {
  const s = P.set, tod = P.tod, t = P.t, hy = s.horizon ?? 1080, dy = s.dockY ?? 1420;
  P.layer(0.3, () => {
    const r = rng(s.seed || 9), far = tc('#101a34', '#5a5a7a', '#6fa08a', tod), near = tc('#0c142a', '#44506a', '#4f8a72', tod);
    c.fillStyle = far; c.beginPath(); c.moveTo(-700, hy); for (let x = -700; x <= 1800; x += 100) c.lineTo(x, hy - 90 - Math.sin(x * 0.004 + 1) * 50 - Math.sin(x * 0.011) * 20); c.lineTo(1800, hy); c.fill();
    for (let x = -700; x < 1800; x += 44) { const h = 50 + r() * 80; poly([x, hy, x + 22, hy - h, x + 44, hy], near); }
  });
  P.layer(0.6, () => {
    c.fillStyle = vgrad(hy, 2000, [tc('#1c2c58', '#e9a98a', '#8fd0e2', tod), tc('#0d1430', '#7a5a80', '#2f86ac', tod)]); c.fillRect(-700, hy, 2500, 1200);
    const r = rng(5);
    for (let i = 0; i < 70; i++) { const d = r(), y = hy + 14 + d * d * 760, x = -600 + r() * 2200, w = 24 + d * 130, a = 0.08 + 0.26 * Math.abs(Math.sin(t * 1.1 + i * 1.3)); const sx = Math.sin(t * 0.6 + i) * 12; line(x + sx, y, x + w + sx, y, rgba('#ffffff', a), 3 + d * 3); }
  });
  P.layer(1.0, () => {
    const wood = tc('#4a3c34', '#a07858', '#c79a6a', tod);
    for (const px of [-380, 60, 500, 940]) fillRR(px, dy - 30, 44, 400, 8, shade(wood, -0.3));
    c.fillStyle = shade(wood, -0.18); c.fillRect(-700, dy + 30, 1720, 40);
    fillRR(-700, dy, 1740, 40, 6, wood);
    c.fillStyle = rgba('#000', 0.14); for (let x = -700; x < 1040; x += 150) c.fillRect(x, dy, 5, 40);
    c.fillStyle = rgba('#ffffff', 0.12); c.fillRect(-700, dy, 1740, 6);
  });
  if (s.sitter) P.layer(1.04, () => {
    const q = s.sitter, x = q.x, sk = q.skin || '#bf845a', wl = dy + 230;
    for (const dx of [-30, 30]) { const sw = Math.sin(t * 1.3 + dx) * 6; c.strokeStyle = sk; c.lineWidth = 38; c.lineCap = 'butt'; c.beginPath(); c.moveTo(x + dx, dy + 30); c.lineTo(x + dx + sw * 0.5, wl + 4); c.stroke(); }
    fillRR(x - 62, dy - 26, 124, 70, 26, q.shorts || '#2f5f8a');
    // the legs end at the water line, with rings
    for (let k = 0; k < 3; k++) { const ph = (t * 0.45 + k / 3) % 1; c.strokeStyle = rgba('#ffffff', 0.5 * (1 - ph)); c.lineWidth = 4; c.beginPath(); c.ellipse(x, wl + 6, 60 + ph * 150, 8 + ph * 16, 0, 0, Math.PI * 2); c.stroke(); }
  });
}
// the beach: sea to the horizon, sand, a striped umbrella, a deck chair with a hat, a phone face down in the sand
// (`beach: true`, `umbrella` colour; event `bp:buzz` makes the phone buzz, unanswered)
function beach(P) {
  const s = P.set, tod = P.tod, t = P.t, S = P.S, hy = s.horizon ?? 1040, ac = s.umbrella || '#e0483d';
  P.layer(0.4, () => {
    c.fillStyle = vgrad(hy, hy + 460, [tc('#1c2c58', '#e9a98a', '#58b8d8', tod), tc('#0d1430', '#b98a90', '#8fdcea', tod)]); c.fillRect(-700, hy, 2500, 480);
    const r = rng(5); for (let i = 0; i < 40; i++) { const d = r(), y = hy + 10 + d * 380, x = -600 + r() * 2200, sx = Math.sin(t * 0.7 + i) * 14; line(x + sx, y, x + 30 + d * 110 + sx, y, rgba('#ffffff', 0.12 + 0.25 * Math.abs(Math.sin(t * 1.2 + i))), 3 + d * 3); }
  });
  P.layer(0.8, () => {
    const sy = hy + 400, sw = Math.sin(t * 0.9) * 16;
    c.fillStyle = rgba('#ffffff', 0.75); c.beginPath(); c.moveTo(-700, sy - 14 + sw); c.bezierCurveTo(100, sy - 60 + sw, 700, sy + 30 + sw, 1800, sy - 30 + sw); c.lineTo(1800, 2100); c.lineTo(-700, 2100); c.fill();
    c.fillStyle = vgrad(sy, 1920, [tc('#3a3a4a', '#e8c79a', '#f6e3b4', tod), tc('#2a2a38', '#c9a070', '#e6c88e', tod)]); c.beginPath(); c.moveTo(-700, sy + 6); c.bezierCurveTo(100, sy - 40, 700, sy + 50, 1800, sy - 10); c.lineTo(1800, 2100); c.lineTo(-700, 2100); c.fill();
  });
  P.layer(1.0, () => {
    const ux = s.umbrellaX ?? 640, uy = 900, cx = ux - 150, cy = 1560;
    softShadow(ux - 60, 1640, 330, 40, 0.25);
    line(ux, uy, ux + 26, 1640, '#f6f0e6', 14);
    for (let i = 0; i < 6; i++) { c.fillStyle = i % 2 ? '#f6f0e6' : ac; c.beginPath(); c.moveTo(ux, uy - 150); c.lineTo(ux - 330 + i * 110, uy + 10); c.quadraticCurveTo(ux - 275 + i * 110, uy - 26, ux - 220 + i * 110, uy + 10); c.fill(); }
    circle(ux, uy - 152, 12, '#f6f0e6');
    // the deck chair: a striped sling on a wooden frame, a straw hat left on it
    line(cx - 150, cy + 70, cx + 110, cy - 250, '#a07858', 16); line(cx - 60, cy - 120, cx + 170, cy + 70, '#a07858', 16); line(cx - 150, cy + 70, cx + 30, cy + 70, '#8a6648', 12);
    c.save(); c.beginPath(); c.moveTo(cx + 100, cy - 236); c.quadraticCurveTo(cx - 30, cy - 40, cx - 130, cy + 40); c.lineTo(cx - 96, cy + 56); c.quadraticCurveTo(cx + 10, cy - 20, cx + 136, cy - 216); c.closePath(); c.fillStyle = '#fbf6ec'; c.fill(); c.clip();
    c.strokeStyle = ac; c.lineWidth = 14; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(cx + 130 - i * 34, cy - 250 + i * 36); c.lineTo(cx + 70 - i * 34, cy - 290 + i * 36); c.stroke(); } c.restore();
    ellipse(cx + 20, cy - 96, 70, 20, '#e2c07a'); ellipse(cx + 22, cy - 112, 38, 24, '#e9cc8c'); fillRR(cx - 14, cy - 110, 72, 8, 4, ac);
    // the phone, face down, buzzing in the sand
    const px = s.phoneX ?? ux + 200, py = 1700, bT = S.since('bp:buzz'), bz = bT >= 0 ? Math.sin(t * 50) * 4 : 0;
    c.save(); c.translate(px + bz, py); c.rotate(-0.2 + bz * 0.004); c.transform(1, 0, -0.5, 0.5, 0, 0); fillRR(-60, -110, 120, 220, 22, '#22262f'); circle(-30, -78, 12, '#3a3f4a'); circle(-30, -48, 8, '#3a3f4a'); c.restore();
    if (bT >= 0) for (let k = 0; k < 3; k++) { const ph = (t * 1.6 + k / 3) % 1; c.strokeStyle = rgba('#ffffff', 0.7 * (1 - ph)); c.lineWidth = 5; c.beginPath(); c.ellipse(px, py, 80 + ph * 110, 26 + ph * 34, 0, 0, Math.PI * 2); c.stroke(); }
  });
}
export function backdrop(P) {
  // `plane: true` (set 16): an airliner climbing across the sky with its trail
  if (P.set.plane) P.layer(0.35, () => { const t = P.t, k = Math.max(0, t - (P.set.planeAt ?? 0)) * (P.set.planeV ?? 150), x = -160 + k, y = (P.set.planeY ?? 620) - k * 0.2; c.save(); c.translate(x, y); c.rotate(-0.2); line(-620, 0, -70, 0, rgba('#ffffff', 0.35), 9); c.fillStyle = '#fbf6ec'; ellipse(0, 0, 84, 15); c.fill(); poly([-10, 4, 26, 4, -34, 66, -56, 66], '#dfe5ee'); poly([-10, -6, 18, -6, -30, -46, -46, -46], '#c9d2e0'); poly([-80, -4, -58, -6, -76, -48, -94, -48], '#e07f3e'); c.restore(); });
  const s = P.set, tod = P.tod;
  sky(P, { moonX: s.moonX ?? 760, moonY: s.moonY ?? 360, sunX: s.sunX, sunY: s.sunY });
  if (s.lake) { lake(P); return; }
  if (s.beach) { beach(P); return; }
  skyline(P, s.horizon ?? 1320, { seed: s.seed || 44, z: 0.2, hmul: s.hmul ?? 0.5 });
  if (s.tint) P.layer(0.45, () => { c.save(); c.globalCompositeOperation = 'soft-light'; c.fillStyle = rgba(s.tint, 0.7); c.fillRect(-600, -400, 2300, 2700); c.restore(); });
  P.layer(0.5, () => {
    // rooftops in the middle distance
    const r = rng(s.seed || 7);
    const col = tc('#141c3c', '#5a4060', '#93a8b8', tod);
    let x = -700;
    while (x < 1800) { const w = 160 + r() * 200, h = (120 + r() * 260) * (s.hmul ?? 0.5); c.fillStyle = col; c.fillRect(x, (s.horizon ?? 1320) + 120 - h, w, h + 800); const lit = 1 - clamp(tod * 1.6); for (let i = 0; i < 3; i++) if (r() < 0.6) { c.fillStyle = rgba('#ffcf80', lit * 0.9); c.fillRect(x + 20 + i * 50, (s.horizon ?? 1320) + 150 - h, 22, 30); } x += w + 8; }
  });
}

export const PLACES = { room, street, counter, backdrop, trunk, fridge, table: tableplace, shoot, barbershop, stage, pins };
