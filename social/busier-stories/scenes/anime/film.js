// film.js: "Saved by cereal", anime drama treatment. 13.9 s, 30 fps, 1080x1920. Every frame is a pure function of t.
//
// SHOT PLAN (times in seconds, word times from scenes/cereal-scene/timeline.json)
//  1. THE KITCHEN, wide, slow push in. 0.00 to 3.29
//     0.47 "2008."       the title 2008 sets itself over the wall; TV plays the election; lamp sways; city blinks
//     1.51 "Two founders" the push in has found them: A (hoodie) head in his hands, B (shirt) staring into his wallet
//     2.47 "out"         B turns the wallet upside down (anticipation from 2.15), shakes it on "of money" (2.63, 2.85)
//     3.05               nothing falls. His eyes close, shoulders drop. A sinks. CUT on "Every" (3.29): the answer arrives.
//  2. SPLIT SCREEN, both faces, a diagonal cut between them. 3.29 to 4.99
//     3.31 "Every"       letter 1 (NO) slams into A's panel, he flinches and sinks
//     3.70 "investor"    letter 2 (NO) slams into B's panel, he flinches and sinks
//     4.41 "no."         the big red NO stamps across the split: impact frame, shake; A's eyes go into shadow, B's close
//     4.55 to 4.99       the beat of defeat: gloom lines, a sweat drop, hair stirring. CUT on "So," (4.99): the turn.
//  3. THE TURN, medium on A, rack focus, then the idea. 4.99 to 9.51 (one setup; the panels are drawn-animation grammar, not cuts)
//     4.99 "So,"         A, cheek on his fist. His eyes lift first (5.05), then the head (5.35) toward the TV
//     5.63 "in the middle of a presidential election"  rack focus to the TV: podium, flags, bunting, ELECTION 2008
//     7.02 "election,"   his eyes drop to the plain cereal box; focus racks to the box
//     7.46 (before "they") the idea lands: pupils shrink, white flash, speed lines, crash push into his eyes
//     7.79 "design"      a panel slashes in under his eyes: his hand is already sketching, fast
//     8.27 "breakfast"   the ring goes on the box; 8.67 "cereal." the bowl goes in
//     8.55               a strip of B's eyes cuts in: doubtful, one brow up; 9.08 he gets it. CUT on "$40" (9.51): payoff.
//  4. THE TROPHY, low angle hero. 9.51 to 13.90
//     9.51 "$40"         OBAMA O's thrust up into the lamp light, streak lines behind; the $40 tag swings in
//     10.37 "box."       CAP'N McCAIN'S stands on the table beside it; B's fist comes up; both grin
//     11.1 to 13.9       hold with life: breathing, blinks, the tag still swinging, dust in the light, TV flicker, hair in the draft
import { TAU, clamp, lerp, lin, ss, eOut, eOut5, eIn, eIO, eBack, spring, ring, hash, noise1, onN, blink, P, fs, inside, layer, mk, pen, rgba, mix, text, grain, bloom, vignette, speedLines, streaks, dust, limb, ik, union } from './kit.js';
import { A, B, LINE, head, hoodie, shirt, arm, fist, openHand } from './chars.js';
import * as Wd from './world.js';
import { glow, lg } from './world.js';

const CUT2 = 3.29, CUT3 = 4.99, CUT4 = 9.51;
const W = 1080, H = 1920;

export async function create(cv) {
  const ctx = cv.getContext('2d');
  const kitchen = Wd.makeKitchen(1.3);
  const kitchenSoft = mk(540, 960); { const k = kitchenSoft.getContext('2d'); k.filter = 'blur(7px)'; k.drawImage(kitchen, 0, 0, 540, 960); }

  // place a figure: head units -> pixels. pen weight follows the scale so lines stay fine in close-up.
  const fig = (g, x, y, s, flip, fn, rot = 0) => { const k0 = pen.k; pen.k = Math.pow(s, -.75); g.save(); g.translate(x, y); g.rotate(rot); g.scale(flip ? -s : s, s); fn(g); g.restore(); pen.k = k0; };
  const cam = (g, cx, cy, s, rot = 0) => { g.translate(W / 2, H / 2); g.rotate(rot); g.scale(s, s); g.translate(-cx, -cy); };
  const poly = (g, pts) => { g.beginPath(); pts.forEach((p, k) => k ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); };
  const soft = (hex, a) => rgba(hex, a);

  // =============================== SHOT 1: the kitchen ===============================
  function shot1(g, t) {
    const u = t / CUT2, push = 1 + .2 * (1 - (1 - u) ** 2.2), fx = 540, fy = 1010;
    const bgS = 1 + (push - 1) * .6, fl = Wd.flicker(t);
    // --- background: painted kitchen plus everything in it that lives ---
    g.save(); g.translate(540, 560); g.scale(bgS, bgS); g.translate(-540, -560);
    g.drawImage(kitchen, 0, 0, W, H);
    Wd.cityTwinkle(g, 138, 428, 324, 464, t);
    glow(g, 755, 520, 330, '#6fd0ff', .20 + .12 * fl); glow(g, 755, 380, 420, '#5aa0ff', .10 + .06 * fl, 'screen', .5); // TV light on the wall and ceiling
    Wd.tv(g, 650, 443, 210, t);
    { const tick = Math.floor(t) + eOut(clamp((t % 1) * 8)); g.strokeStyle = '#c0392b'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(550, 560); g.lineTo(550 + Math.cos(tick * TAU / 60 - 1.2) * 33, 560 + Math.sin(tick * TAU / 60 - 1.2) * 33); g.stroke(); }
    Wd.steam(g, 487, 906, t, 5, .16);
    // the title, set into the wall above the window
    { const tt = t - .40; if (tt > 0) { const fade = 1 - .3 * ss(2.4, 3.2, t); ['2', '0', '0', '8'].forEach((d, k) => { const q = eOut(lin(k * .07, k * .07 + .3, tt)); g.save(); g.globalAlpha = q * fade; text(g, d, 170 + k * 74, 396 + (1 - q) * 22, '400 100px "Cinzel"', '#f4efe6', { align: 'center' }); g.restore(); }); } }
    g.restore();
    // --- the two founders, the table in front of them ---
    g.save(); cam(g, fx, fy, push);
    const sink = eIO(lin(3.0, 3.29, t)); // the last breath of the shot: both sink
    const breA = Math.sin(t * 1.5) * 2.2, grip = ss(.9, 1.4, t), hyA = 150 + breA + sink * 8;
    const rimA = [{ dx: -4, dy: -1, color: '#9fc0ff', a: .7 }], rimB = [{ dx: 4, dy: -1, color: '#7fdcff', a: .45 + .3 * fl }];
    const toneA = (c) => { c.fillStyle = lg(c, 0, 760, 0, 1200, [[0, 'rgba(255,210,150,.10)'], [.5, 'rgba(40,30,90,.10)'], [1, 'rgba(30,20,80,.38)']]); c.fillRect(0, 600, 1080, 800); };
    // legs and chairs under the table, in its shadow
    { const leg = (x0, x1, col, shoe, sw) => { g.fillStyle = col; g.strokeStyle = LINE; g.lineWidth = 2; poly(g, [[x0 - 20, 1240], [x0 + 26, 1240], [x1 + 20, 1560], [x1 - 22, 1560]]); g.fill(); g.stroke(); g.fillStyle = shoe; g.beginPath(); g.roundRect(x1 - 26 - (sw < 0 ? 22 : 0), 1556, 70, 30, 12); g.fill(); g.stroke(); g.fillStyle = '#e8e6ee'; g.fillRect(x1 - 26 - (sw < 0 ? 22 : 0), 1578, 70, 6); };
      g.fillStyle = '#16141f'; for (const x of [226, 404, 690, 862]) g.fillRect(x, 1240, 12, 330);
      leg(282, 262, '#2a3352', '#c9ccd8', -1); leg(352, 372, '#2a3352', '#c9ccd8', 1); leg(742, 726, '#3a3a52', '#2a2630', -1); leg(808, 826, '#3a3a52', '#2a2630', 1);
      g.fillStyle = 'rgba(8,6,20,.5)'; g.fillRect(100, 1236, 880, 370); }
    // A: tall, hoodie, head in his hands (body and head first, the arms come after the table)
    const seat = (c) => { c.beginPath(); c.rect(-100, -100, W + 200, 1338); c.clip(); };
    layer(g, (c) => { seat(c); fig(c, 316, 850 + sink * 5, .72, false, (c) => {
      hoodie(c, A, { t, slump: .8 + sink * .2, hx: 14, hy: hyA });
      c.save(); c.translate(14, hyA); c.rotate(.16 + sink * .03); head(c, A, { t, pitch: .9, shadowEyes: .75, mouth: { type: 'line', curve: -.5, w: 12 }, wind: .7, hairDrop: 4 }); c.restore();
    }); }, { rims: rimA, atop: toneA });
    // B: shorter, shirt and loose tie
    const flip = eIO(lin(2.32, 2.56, t)), ant = ss(2.12, 2.32, t) * (1 - ss(2.32, 2.44, t));
    const shake = t > 2.58 ? ring(t - 2.60, 4.4, 5.5) * -1 : 0;
    const peek = ss(.5, 1.0, t), wx = 176 - flip * 14, wy = 322 - peek * 30 - flip * 96 + ant * 16 - shake * 26 + sink * 46, c0 = Math.cos(flip * Math.PI), cs = Math.abs(c0) < .14 ? .14 * (c0 < 0 ? -1 : 1) : c0;
    const eyesShut = ss(3.02, 3.16, t), breB = Math.sin(t * 1.7 + 1) * 2;
    layer(g, (c) => { seat(c); fig(c, 774, 884 + sink * 6, .70, true, (c) => {
      shirt(c, B, { t, slump: .25 + sink * .75, hx: 6, hy: 16 });
      c.save(); c.translate(6, 16 + breB + sink * 12); c.rotate(.12 + sink * .10 - flip * .12);
      head(c, B, { t, pitch: .45 + sink * .4 - flip * .45, look: [.6, lerp(.7, -.1, flip) + shake * .12], open: (1 - eyesShut) * blink(t, [.8, 1.9]) * (1 + .2 * flip), brow: { inner: 4 + flip * 3, raise: flip * 5 }, mouth: flip > .5 && sink < .5 ? { type: 'open', open: .12, w: 11 } : { type: 'line', curve: -.35 - sink * .3, w: 12 }, wind: .6, tired: 1 }); c.restore();
    }); }, { rims: rimB, atop: toneA });
    // the table and what is on it
    Wd.lampCone(g, 540, 436, 62, 470, 760, .11);
    Wd.table(g);
    pen.k = 1.1;
    Wd.plainBox(g, 492, 984, 78, 150);
    Wd.bowl(g, 628, 1164, .78);
    for (const [cx, cy, r, c] of [[726, 1200, .2, '#c9a23a'], [696, 1208, -.3, '#7f8aa8'], [750, 1210, .5, '#3d6a9a'], [716, 1192, -.05, '#b8b8c4']]) Wd.card(g, cx, cy, r, c, .8);
    { g.save(); g.translate(452, 1176); fs(g, P('M-17,-26 L17,-26 L14,10 L-14,10 Z'), '#d9dce8', LINE, 2); g.fillStyle = '#3a2a22'; g.beginPath(); g.ellipse(0, -26, 17, 5, 0, 0, TAU); g.fill(); g.strokeStyle = LINE; g.lineWidth = 2; g.stroke(); g.beginPath(); g.arc(20, -8, 9, -1.3, 1.3); g.lineWidth = 3; g.stroke(); g.restore(); Wd.steam(g, 452, 1146, t + 3, 4, .12); }
    pen.k = 1;
    // A's arms: elbows on the table, hands driven into his hair
    layer(g, (c) => fig(c, 316, 850 + sink * 5, .72, false, (c) => {
      const hy = hyA - 150;
      arm(c, A, [150, 286], [176, 420], [132, 176 + hy], { r0: 40, r1: 31, r2: 23, cuff: A.clothSh });
      c.save(); c.translate(130, 170 + hy); c.rotate(-.52 - grip * .05); c.scale(-.76, .76); openHand(c, A, { spread: .42, curl: .22 + grip * .1, ta: .7 }); c.restore();
      arm(c, A, [-176, 290], [-190, 420], [-112, 182 + hy], { r0: 42, r1: 33, r2: 24, cuff: A.clothSh, shSide: -1 });
      c.save(); c.translate(-110, 176 + hy); c.rotate(.52 + grip * .05); c.scale(.8, .8); openHand(c, A, { spread: .42, curl: .22 + grip * .1, ta: .7 }); c.restore();
    }), { rims: rimA, atop: toneA });
    // B's arms: one forearm on the table, the other holds the wallet up and turns it over
    layer(g, (c) => fig(c, 774, 884 + sink * 6, .70, true, (c) => {
      arm(c, B, [-160, 276], [-176, 432], [-36, 446], { r0: 38, r1: 29, r2: 22, shSide: -1, fore: B.skin, foreSh: B.skinSh });
      c.save(); c.translate(-30, 446); c.rotate(Math.PI / 2 + .1); c.scale(.66, .66); fist(c, B); c.restore();
      const hnd = [wx - 8, wy + 44], e1 = ik(128, 268, hnd[0], hnd[1] + 30, 150, 168, -1);
      arm(c, B, [128, 268], e1, [hnd[0], hnd[1] + 30], { r0: 34, r1: 26, r2: 20, fore: B.skin, foreSh: B.skinSh });
      // wallet: an open V. Turned over it becomes a tent, and nothing falls out.
      c.save(); c.translate(wx, wy); c.scale(1.25, 1.25 * cs);
      fs(c, P('M0,26 L-62,-18 L-66,-54 L-6,-8 Z'), '#7a4c36', LINE, 2); fs(c, P('M0,26 L62,-18 L66,-54 L6,-8 Z'), '#5f3a28', LINE, 2); fs(c, P('M0,26 L-6,-8 L0,-16 L6,-8 Z'), '#1b0f0c', LINE, 1.5);
      c.strokeStyle = rgba('#2a1812', .8); c.lineWidth = 1.6; c.beginPath(); c.moveTo(-14, 0); c.lineTo(-56, -30); c.moveTo(14, 0); c.lineTo(56, -30); c.stroke(); c.restore();
      c.save(); c.translate(hnd[0], hnd[1] + 34); c.rotate(-.2); c.scale(.66, .66); fist(c, B); c.restore();
    }), { rims: [{ dx: 3, dy: -1, color: '#7fdcff', a: .3 }] });
    // the hanging lamp and its light
    const sway = Math.sin(t * 1.15) * .022 + Math.sin(t * .53 + 1) * .012;
    Wd.lamp(g, 540, -200, 566, sway, { s: 1 });
    glow(g, 540 + sway * 600, 440, 150, '#fff0cc', .85); glow(g, 540, 470, 420, '#ffc884', .2);
    dust(g, t, { n: 46, box: [300, 470, 780, 1120], a: .9 });
    // floor life: a bin of crumpled paper
    { g.save(); g.translate(64, 1470); fs(g, P('M-44,-70 L44,-70 L34,60 L-34,60 Z'), '#39405e', LINE, 2.2); g.fillStyle = '#d9d6cc'; g.strokeStyle = LINE; g.lineWidth = 1.8; for (const [px, py, r] of [[-16, -76, 17], [14, -82, 15], [0, -98, 14], [70, 44, 15], [104, 58, 12]]) { g.beginPath(); for (let k = 0; k < 9; k++) { const a = k / 9 * TAU, rr = r * (.8 + .3 * hash(k * 3 + px)); g[k ? 'lineTo' : 'moveTo'](px + Math.cos(a) * rr, py + Math.sin(a) * rr); } g.closePath(); g.fill(); g.stroke(); } g.restore(); }
    g.restore();
  }

  // =============================== SHOT 2: split screen ===============================
  function gloom(g, t, x, y, w, h, a, seed) { // thin lines that hang down behind a beaten man (a drawn-animation convention)
    if (a <= 0) return; g.save(); g.globalAlpha = a * .5; g.strokeStyle = '#0a0828'; g.lineCap = 'round';
    for (let k = 0; k < 46; k++) { const px = x + hash(k * 3.3 + seed) * w, L = h * (.25 + hash(k * 7.1 + seed) * .6) * eOut(a), dy = (hash(k * 1.3 + seed) * 40 + t * (6 + hash(k) * 10)) % 40; g.lineWidth = 1.5 + hash(k * 5.5) * 3; g.beginPath(); g.moveTo(px, y - 20 + dy); g.lineTo(px, y + L + dy); g.stroke(); }
    g.restore();
  }
  function shot2(g, t) {
    const lt = t - CUT2, h1 = 3.31, h2 = 3.70, h3 = 4.41;
    const hit = (h) => t - h, shakeAmt = ring(hit(h1), 9, 9) * 8 + ring(hit(h2), 9, 9) * 8 + ring(hit(h3), 8, 6) * 20;
    const shx = shakeAmt * (t > h3 ? .5 : 1), shy = ring(hit(h3) - .01, 7, 6) * 12;
    const yA = (x) => 902 - x * .16, gap = 9;
    const sinkA = spring(hit(h1), 2.4, 7) * 16 + spring(hit(h3), 2.0, 6) * 26, sinkB = spring(hit(h2), 2.4, 7) * 16 + spring(hit(h3) - .03, 2.0, 6) * 24;
    const dark = ss(h3, h3 + .25, t), drift = lt * 10;
    g.fillStyle = '#05040c'; g.fillRect(0, 0, W, H);
    // ---- top panel: A ----
    g.save(); g.translate(shx, shy); poly(g, [[-40, -40], [W + 40, -40], [W + 40, yA(W) - gap], [-40, yA(0) - gap]]); g.clip();
    g.drawImage(kitchenSoft, 0, 0, 540, 960, -500 - drift, -700, W * 2.2, H * 2.2); g.fillStyle = 'rgba(14,12,44,.55)'; g.fillRect(-40, -40, W + 80, 1000);
    glow(g, 800, 300, 560, '#6fb0ff', .26);
    gloom(g, t, 0, 0, W, 900, dark, 11);
    const flA = ss(0, .08, hit(h1)) * (1 - ss(.25, .5, hit(h1)));
    layer(g, (c) => fig(c, 372 - drift * .4, 548 + sinkA, 1.72, false, (c) => {
      hoodie(c, A, { t, slump: .5 + dark * .5, hx: 0, hy: 4, arms: true });
      c.save(); c.translate(0, 4 + Math.sin(t * 40) * dark * .7); c.rotate(.06 + dark * .08);
      head(c, A, { t, pitch: .35 + dark * .5 + flA * .2, look: [.5 - dark * .3, lerp(-.2, .7, ss(.0, .3, hit(h1)))], open: (1 - flA) * lerp(.9, .62, ss(.3, .7, hit(h1))) * (1 - dark), tight: true, shadowEyes: dark, brow: { inner: 5 - dark * 8, raise: -2 }, mouth: dark > .3 ? { type: 'grit', w: 15, open: .2 } : { type: 'line', curve: -.5, w: 12 }, wind: 1.2, tired: 1, hairDrop: dark * 6 }); c.restore();
    }), { rims: [{ dx: 7, dy: -2, color: '#8fd0ff', a: .75 }], atop: (c) => { c.fillStyle = lg(c, 0, 300, 0, 900, [[0, 'rgba(30,24,90,.08)'], [1, 'rgba(22,16,70,.40)']]); c.fillRect(-60, -60, W + 120, 1060); c.fillStyle = rgba('#1a1650', dark * .14); c.fillRect(-60, -60, W + 120, 1060); } });
    g.restore();
    // ---- bottom panel: B ----
    g.save(); g.translate(-shx, -shy * .6); poly(g, [[-40, yA(0) + gap], [W + 40, yA(W) + gap], [W + 40, H + 40], [-40, H + 40]]); g.clip();
    g.drawImage(kitchenSoft, 0, 0, 540, 960, -1100 + drift, -500, W * 2.2, H * 2.2); g.fillStyle = 'rgba(10,14,44,.55)'; g.fillRect(-40, 700, W + 80, 1300);
    glow(g, 200, 1000, 560, '#ffb070', .2);
    gloom(g, t, 0, 740, W, 1200, dark, 23);
    const flB = ss(0, .08, hit(h2)) * (1 - ss(.25, .5, hit(h2)));
    layer(g, (c) => fig(c, 652 + drift * .4, 1004 + sinkB, 1.64, true, (c) => {
      shirt(c, B, { t, slump: .3 + dark * .7, hx: 0, hy: 4, arms: true });
      c.save(); c.translate(0, 4); c.rotate(.04 + dark * .10);
      head(c, B, { t, pitch: .25 + dark * .45 + flB * .2, look: [.45, lerp(.1, .6, ss(0, .3, hit(h2)))], open: (1 - flB) * (1 - dark) * blink(t, [3.5]), tight: flB > .5, brow: { inner: 5 + dark * 3, raise: 1 }, mouth: { type: 'line', curve: -.4 - dark * .4, w: 12 }, wind: 1.1, tired: 1, sweat: lin(h3 + .1, h3 + .75, t) * .86 }); c.restore();
    }), { rims: [{ dx: -7, dy: -2, color: '#ffc890', a: .6 }], atop: (c) => { c.fillStyle = lg(c, 0, 800, 0, 1600, [[0, 'rgba(30,24,90,.06)'], [1, 'rgba(22,16,70,.5)']]); c.fillRect(-60, 700, W + 120, 1300); c.fillStyle = rgba('#1a1650', dark * .2); c.fillRect(-60, 700, W + 120, 1300); } });
    // older letters already piled at the bottom of his frame
    pen.k = 1.2; g.filter = 'blur(1.5px)';
    for (const [x, y, r, w, sd] of [[190, 1760, .22, 330, 11], [560, 1800, -.1, 350, 12], [900, 1740, .3, 320, 13]]) { g.save(); g.translate(x, y + sinkB * .3); g.rotate(r); Wd.letterNO(g, w, w * 1.3, { seed: sd, stamp: 1 }); g.restore(); }
    g.filter = 'none'; pen.k = 1; g.fillStyle = lg(g, 0, 1500, 0, H, [[0, 'rgba(8,8,30,.25)'], [1, 'rgba(8,8,30,.6)']]); g.fillRect(-40, 1480, W + 80, 500);
    g.restore();
    // ---- the letters and the stamp ----
    const letter = (h, x, y, rot, w, seed, fromX, fromY) => { const q = hit(h); if (q < 0) return; const e = eOut5(lin(0, .1, q)), sc = 1 + (1 - e) * .9 + ring(q - .1, 6, 12) * .04;
      g.save(); g.translate(lerp(fromX, x, e), lerp(fromY, y, e)); g.rotate(rot + (1 - e) * .5); g.scale(sc, sc); pen.k = 1.2; Wd.letterNO(g, w, w * 1.3, { seed, stamp: eOut(lin(.06, .14, q)) }); pen.k = 1; g.restore();
      if (q < .07) speedLines(g, x, y, t, { n: 26, inner: 330, w: .7, a: .4 }); };
    letter(h1, 790, 430, .13, 280, 3, 1300, 100);
    letter(h2, 236, 1130, -.16, 270, 7, -260, 1500);
    const q3 = hit(h3), SX = 716, SY = 806;
    if (q3 >= 0) { const e = eOut5(lin(0, .09, q3)), sc = 1 + (1 - e) * 1.6 + ring(q3 - .09, 5, 9) * .05; g.save(); g.translate(SX + shx * .4, SY + shy * .4); g.scale(sc, sc);
      g.save(); g.rotate(-.11); g.fillStyle = 'rgba(8,4,14,.6)'; g.beginPath(); g.roundRect(-236, -132, 472, 264, 20); g.fill(); g.restore();
      Wd.stampNO(g, 0, 0, 440, 1, -.11); g.restore(); }
    // impact frames on the stamp: one negative frame, then a white kiss
    const f3 = Math.floor((t - h3) * 30 + 1e-6);
    if (f3 === 0) { g.save(); g.globalCompositeOperation = 'difference'; g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); g.restore(); speedLines(g, SX, SY, t, { n: 70, inner: 420, color: '#000' }); }
    if (f3 === 1) { g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(0, 0, W, H); }
    const f1 = Math.floor((t - h1) * 30 + 1e-6), f2 = Math.floor((t - h2) * 30 + 1e-6);
    if (f1 === 0 || f2 === 0) { g.fillStyle = 'rgba(255,255,255,.3)'; g.fillRect(0, 0, W, H); }
  }

  // =============================== SHOT 3: the turn ===============================
  const HIT = 7.46, PANEL = HIT + 2 / 30;
  // the sketch: strokes in paper units, each with the time it is drawn
  const strokes = (() => {
    const J = (pts, sd) => pts.map(([x, y], k) => [x + (hash(k * 3.1 + sd) - .5) * 5, y + (hash(k * 5.3 + sd) - .5) * 5]);
    const ell = (cx, cy, rx, ry, n = 26, a0 = -1.8, turns = 1.08) => Array.from({ length: n + 1 }, (_, k) => { const a = a0 + k / n * TAU * turns; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
    const dense = (pts, per = 5) => { const o = []; for (let k = 0; k < pts.length - 1; k++) for (let q = 0; q < per; q++) o.push([lerp(pts[k][0], pts[k + 1][0], q / per), lerp(pts[k][1], pts[k + 1][1], q / per)]); o.push(pts[pts.length - 1]); return o; };
    const star = (cx, cy, r) => Array.from({ length: 11 }, (_, k) => { const a = -Math.PI / 2 + k * TAU / 10, rr = k % 2 ? r * .42 : r; return [cx + Math.cos(a) * rr, cy + Math.sin(a) * rr]; });
    const S = [];
    const add = (pts, t0, t1, w = 3.2) => S.push({ pts: J(pts, S.length * 7), t0, t1, w });
    add(dense([[-150, -270], [72, -270], [72, 160], [-150, 160], [-150, -276]]), 7.76, 7.98);
    add(dense([[72, -270], [152, -318], [152, 112], [72, 160]]), 7.98, 8.10);
    add(dense([[-150, -270], [-70, -318], [152, -318]]), 8.10, 8.20);
    add(ell(-40, -120, 70, 62, 30, -1.8, 1.12), 8.24, 8.46, 4);
    add(ell(-40, -120, 36, 30, 20), 8.46, 8.56, 3.4);
    add([...Array.from({ length: 15 }, (_, k) => { const a = Math.PI * (k / 14); return [-40 - Math.cos(a) * 84, 52 + Math.sin(a) * 64]; }), [-124, 52], ...ell(-40, 52, 84, 15, 18, Math.PI, 1).slice(1)], 8.62, 8.86, 3.6);
    add(ell(-66, 46, 13, 7, 10), 8.86, 8.91); add(ell(-30, 54, 13, 7, 10), 8.91, 8.96); add(ell(2, 44, 13, 7, 10), 8.96, 9.01);
    add(star(26, -224, 24), 9.03, 9.14);
    add(Array.from({ length: 13 }, (_, k) => [-124 + k * 9, -232 + (k % 2 ? -9 : 7)]), 9.15, 9.24);
    for (let k = 0; k < 6; k++) add([[84 + (k % 2) * 4, -230 + k * 58], [140, -272 + k * 58]], 9.25 + k * .035, 9.28 + k * .035, 2.4);
    return S;
  })();
  function sketch(g, t) { // draws the strokes up to t on the current paper transform; returns the pencil tip
    let tip = strokes[0].pts[0]; g.lineCap = 'round'; g.lineJoin = 'round';
    for (const s of strokes) { if (t < s.t0) break; const q = clamp((t - s.t0) / (s.t1 - s.t0)), n = Math.max(1, Math.floor(q * (s.pts.length - 1)));
      for (const [o, a] of [[0, .85], [1.6, .3]]) { g.strokeStyle = rgba('#2a2733', a); g.lineWidth = s.w * 1.3 * (o ? .7 : 1); g.beginPath(); s.pts.slice(0, n + 1).forEach((p, k) => k ? g.lineTo(p[0] + o, p[1] + o * .6) : g.moveTo(p[0] + o, p[1] + o * .6)); g.stroke(); }
      tip = s.pts[n]; if (q < 1) break; else if (t < s.t1 + .02) tip = s.pts[s.pts.length - 1]; }
    return tip;
  }
  function sketchHand(g, ch) { // right hand holding a pencil. origin = pencil tip, pencil along +x. head units.
    const sk = ch.skin, sh = ch.skinSh;
    fs(g, P('M236,-66 L420,-150 L520,60 L300,112 Z'), ch.cloth, LINE, 2.2); // sleeve
    inside(g, P('M236,-66 L420,-150 L520,60 L300,112 Z'), () => fs(g, P('M300,112 L520,60 L500,10 L290,70 Z'), ch.clothSh));
    fs(g, P('M228,-70 L262,-84 L318,104 L284,118 Z'), mix(ch.cloth, ch.clothSh, .5), LINE, 2); // cuff
    union(g, [P('M118,-46 C150,-74 214,-78 252,-58 L290,84 C250,108 196,104 160,84 C134,64 114,30 110,0 Z'), limb(168, 66, 22, 150, 70, 20), limb(206, 86, 21, 186, 92, 19)], sk, LINE, 2.1);
    inside(g, P('M118,-46 C150,-74 214,-78 252,-58 L290,84 C250,108 196,104 160,84 C134,64 114,30 110,0 Z'), () => { fs(g, P('M150,40 C190,60 240,60 290,40 L300,120 L140,120 Z'), sh); });
    union(g, [limb(150, 16, 15, 98, 22, 12.5)], sk, LINE, 2); // middle finger, under the pencil
    g.save(); Wd.pencil(g, 250); g.restore();
    union(g, [limb(146, 34, 17, 96, 30, 13.5), limb(96, 30, 13.5, 62, 12, 11)], sk, LINE, 2); // thumb
    union(g, [limb(150, -36, 16, 104, -32, 13), limb(104, -32, 13, 60, -10, 10.5)], sk, LINE, 2); // index
    g.strokeStyle = rgba(LINE, .6); g.lineWidth = 1.4 * pen.k; g.beginPath(); g.moveTo(150, -52); g.quadraticCurveTo(160, -40, 156, -24); g.moveTo(196, -62); g.lineTo(200, -44); g.stroke();
  }
  const paperTone = (g, x, y, w, h) => { g.fillStyle = 'rgba(8,6,20,.4)'; g.fillRect(x + 10, y + 14, w, h); g.fillStyle = lg(g, 0, y, 0, y + h, [[0, '#fbf8ef'], [1, '#e6e0d2']]); g.fillRect(x, y, w, h); g.strokeStyle = LINE; g.lineWidth = 2; g.strokeRect(x, y, w, h); };
  function shot3(g, t) {
    const fl = Wd.flicker(t);
    if (t < PANEL) {
      // ---------- medium on A: TV behind him, the plain box in front ----------
      const crash = eIn(lin(HIT - .15, PANEL, t)), cs = (1 + .07 * ss(CUT3, HIT, t)) * (1 + crash * 1.5);
      const tvF = ss(5.5, 5.95, t) * (1 - ss(6.96, 7.2, t)), boxF = ss(6.96, 7.2, t);
      const eyesUp = eIO(lin(5.05, 5.3, t)), headUp = eBack(lin(5.3, 5.85, t), 1.2), toBox = eIO(lin(6.98, 7.14, t)), wide = ss(7.24, 7.44, t);
      const look = [lerp(lerp(.1, .75, eyesUp), .62, toBox), lerp(lerp(.7, -.55, eyesUp), .8, toBox)];
      g.save(); cam(g, lerp(540, 470, crash), lerp(960, 760, crash), cs);
      g.drawImage(kitchenSoft, 0, 0, 540, 960, -1040, -560, W * 2.3, H * 2.3); g.fillStyle = 'rgba(10,10,36,.5)'; g.fillRect(-300, -300, W + 600, H + 600);
      glow(g, 740, 450, 520, '#6fd0ff', (.2 + .1 * fl) * (.6 + .4 * tvF)); glow(g, 200, 300, 600, '#ffb46a', .16);
      layer(g, (c) => { Wd.tv(c, 590, 330, 300, t); }, { blur: lerp(7, 0, tvF) });
      glow(g, 730, 450, 240, '#bfe8ff', .12 * tvF * (.7 + .3 * fl));
      { const k = (.45 + .55 * tvF) * (.7 + .3 * fl); g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = lg(g, 720, 440, 300, 860, [[0, rgba('#8fdcff', .20 * k)], [.6, rgba('#8fdcff', .07 * k)], [1, rgba('#8fdcff', 0)]]); poly(g, [[612, 352], [612, 548], [330, 1130], [-60, 720]]); g.fill(); g.restore(); dust(g, t, { n: 34, box: [180, 380, 780, 980], a: .55 + .3 * tvF, color: '190,230,255' }); }
      // A
      const hx = lerp(16, 0, headUp), hy = lerp(40, 0, headUp), rot = lerp(.2, -.03, headUp) + toBox * .07;
      const rims = [{ dx: 8, dy: -2, color: '#8fdcff', a: (.55 + .3 * fl) * (.7 + .3 * tvF) }, { dx: -5, dy: -3, color: '#ffcf94', a: .45 }];
      layer(g, (c) => fig(c, 392, 706, 1.62, false, (c) => {
        hoodie(c, A, { t, slump: 1 - headUp * .8, hx, hy, arms: false });
        arm(c, A, [150, 290], [170, 480], [150, 700], { r0: 38, r1: 33, r2: 30 });
        c.save(); c.translate(hx, hy + Math.sin(t * 1.6) * 1.5); c.rotate(rot);
        head(c, A, { t, pitch: lerp(.55, -.1, headUp) + toBox * .3, look, open: lerp(.5, 1, eyesUp) * blink(t, [6.3]) * (1 + wide * .4), pupil: 1 - wide * .45, irisScale: 1 - wide * .12, tremble: wide, tt: onN(t, 2),
          brow: { inner: lerp(6, 0, headUp), raise: lerp(-2, 2, eyesUp) + wide * 8 }, mouth: wide > .5 ? { type: 'open', open: .25 * wide, w: 12 } : { type: 'line', curve: lerp(-.5, -.1, headUp), w: 12 }, wind: 1, tired: 1 - headUp * .5 }); c.restore();
        // the fist his cheek was resting on
        const rel = eIO(lin(5.5, 6.2, t)), fxx = -84 - rel * 26, fyy = 222 + rel * 96;
        arm(c, A, [-178, 296], [-214, 520], [fxx, fyy], { r0: 42, r1: 34, r2: 26, cuff: A.clothSh, shSide: -1 });
        c.save(); c.translate(fxx + 4, fyy - 8); c.rotate(.18 + rel * .5); c.scale(.98, .98); fist(c, A); c.restore();
      }), { rims, atop: (c) => { c.fillStyle = lg(c, 0, 500, 0, 1300, [[0, 'rgba(255,214,160,.08)'], [.5, 'rgba(40,30,90,.08)'], [1, 'rgba(26,18,80,.42)']]); c.fillRect(-400, 0, W + 800, H); c.fillStyle = soft('#8fd8ff', .08 * tvF); c.fillRect(-400, 0, W + 800, H); } });
      // the table plane in front of him, papers on it
      g.fillStyle = lg(g, 0, 1236, 0, H, [[0, '#9a6e4a'], [.25, '#7a5238'], [1, '#2a1c22']]); g.fillRect(-300, 1236, W + 600, 900); g.fillStyle = '#d9a874'; g.fillRect(-300, 1236, W + 600, 4);
      glow(g, 380, 1300, 560, '#ffd9a0', .3, 'screen', .3);
      pen.k = 1.1;
      for (const [x, y, r, w, sd, stp] of [[250, 1420, -.3, 300, 21, 0], [820, 1470, .24, 280, 22, 0], [470, 1700, .1, 330, 23, 1]]) { g.save(); g.translate(x, y); g.scale(1, .5); g.rotate(r); Wd.letterNO(g, w, w * 1.3, { seed: sd, stamp: stp }); g.restore(); }
      layer(g, (c) => { pen.k = .8; Wd.bowl(c, 470, 1262, 1.5); Wd.plainBox(c, 600, 936, 188, 330); pen.k = 1; }, { blur: lerp(7, 0, boxF), rims: [{ dx: 6, dy: -2, color: '#8fdcff', a: .5 }] });
      glow(g, 690, 1080, 300, '#fff0d0', .14 * boxF);
      pen.k = 1;
      g.restore();
      // the flash that carries us into his eyes
      const f = Math.floor((t - HIT) * 30 + 1e-6);
      if (f === 0) { g.fillStyle = 'rgba(255,255,255,.75)'; g.fillRect(0, 0, W, H); speedLines(g, 470, 760, t, { n: 80, inner: 300, color: '#111' }); }
      if (f === 1) { g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); }
      return;
    }
    // ---------- the panels: his eyes, the sketch, then B's eyes ----------
    const pt = t - PANEL, yE = (x) => 610 - x * .07, gap = 7;
    g.fillStyle = '#070a24'; g.fillRect(0, 0, W, H); speedLines(g, 540, 440, t, { n: 90, inner: 520, color: '#3b4a9a', a: .8, hold: 2 });
    // panel 1: A's eyes, extreme close
    g.save(); poly(g, [[0, 0], [W, 0], [W, yE(W) - gap], [0, yE(0) - gap]]); g.clip();
    g.fillStyle = lg(g, 0, 0, 0, 640, [[0, '#0e1440'], [1, '#2a3a8a']]); g.fillRect(0, 0, W, 700);
    speedLines(g, 540, 440, t, { n: 110, inner: 430, color: '#dff0ff', a: .5 * (1 - .5 * ss(.3, 1.2, pt)), hold: 2 });
    const settle = 1 + (1 - eOut5(lin(0, .22, pt))) * .35, det = ss(.5, 1.2, pt), dart = Math.sin(onN(t, 3) * 9) * .25;
    layer(g, (c) => { c.translate(540, 450); c.scale(settle, settle); c.translate(-540, -450); fig(c, 414, 300, 5.1, false, (c) => {
      head(c, A, { t, pitch: .05, look: [lerp(.2, .35 + dart, det), lerp(.1, .55, det)], open: lerp(1.42, 1.02, det), pupil: lerp(.5, .95, det), irisScale: lerp(.86, 1, det), tremble: 1 - det * .6, tt: onN(t, 2), detail: true, spark: 1 - det * .5, brow: { raise: lerp(9, 1, det), inner: lerp(0, -5, det) }, mouth: { type: 'line' }, wind: 1.6, px: 3 }); }); },
      { rims: [{ dx: 12, dy: -3, color: '#9fe0ff', a: .7 }], atop: (c) => { c.fillStyle = lg(c, 0, 250, 0, 650, [[0, 'rgba(40,30,110,.18)'], [1, 'rgba(255,220,170,.06)']]); c.fillRect(0, 0, W, 700); } });
    g.fillStyle = rgba('#ffffff', (1 - lin(0, .14, pt)) * .9); g.fillRect(0, 0, W, 700);
    g.restore();
    // panel 2: the sketch, slashing in from the right
    const wipe = eOut5(lin(.20, .34, pt)), y2 = (x) => yE(x) + gap;
    if (wipe > 0) {
      g.save(); const x0 = W * (1 - wipe) - 120 * (1 - wipe); poly(g, [[x0, y2(x0)], [W, y2(W)], [W, H], [x0 - 160, H]]); g.clip();
      g.fillStyle = lg(g, 0, 600, 0, H, [[0, '#6a4a36'], [.5, '#8a6040'], [1, '#2a1c22']]); g.fillRect(0, 500, W, H);
      glow(g, 420, 1050, 700, '#ffd9a0', .4);
      streaks(g, t, { n: 46, ang: Math.PI * .86, speed: 3600, color: '#fff2d8', a: .16 * (1 - .4 * ss(.8, 2, pt)), len: 500, w: 6 });
      const sway = Math.sin(t * 23) * .004;
      g.save(); g.translate(470, 1126); g.rotate(-.09 + sway);
      paperTone(g, -310, -400, 620, 800); paperTone(g, -330, -380, 620, 800);
      g.fillStyle = lg(g, 0, -380, 0, 420, [[0, '#fdfbf4'], [1, '#ebe6d8']]); g.fillRect(-320, -390, 620, 800); g.strokeStyle = LINE; g.lineWidth = 2.2; g.strokeRect(-320, -390, 620, 800);
      g.save(); g.translate(0, 22); g.scale(.95, .95); const tip0 = sketch(g, t); g.restore(); const tip = [tip0[0] * .95 / .85, (tip0[1] * .95 + 22) / .85];
      // the hand rides the pencil tip, redrawn on ones, with a tremor of speed
      const jx = Math.sin(t * 90) * 2.5, jy = Math.cos(t * 77) * 2.5, k0 = pen.k; pen.k = .72;
      g.save(); g.translate(tip[0] * .85 + jx, tip[1] * .85 + jy); g.rotate(.22 + Math.sin(t * 31) * .03); g.scale(1.62, 1.62); sketchHand(g, A); g.restore(); pen.k = k0;
      g.restore();
      // speed marks off the pencil
      if (t > 7.76) { g.save(); g.translate(470, 1126); g.rotate(-.09); g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 3; g.lineCap = 'round'; for (let k = 0; k < 4; k++) { const sd = Math.floor(t * 15) + k * 11, a = hash(sd) * TAU, r0 = 40 + hash(sd * 3) * 30; g.beginPath(); g.moveTo(tip[0] * .85 + Math.cos(a) * r0, tip[1] * .85 + Math.sin(a) * r0); g.lineTo(tip[0] * .85 + Math.cos(a) * (r0 + 34), tip[1] * .85 + Math.sin(a) * (r0 + 34)); g.stroke(); } g.restore(); }
      g.fillStyle = lg(g, 0, 1300, 0, H, [[0, 'rgba(10,8,30,0)'], [1, 'rgba(10,8,30,.6)']]); g.fillRect(0, 1300, W, 700);
      g.restore();
    }
    // panel 3: B's eyes, a strip across the join
    const bIn = eOut5(lin(8.55 - PANEL, 8.69 - PANEL, pt));
    if (bIn > 0) {
      const y3 = (x) => y2(x) + 6, hB = 236, xr = W * bIn + 80 * bIn;
      g.save(); poly(g, [[-10, y3(0) - 14], [xr, y3(xr) - 14], [xr - 70, y3(xr) + hB + 14], [-10, y3(0) + hB + 14]]); g.fillStyle = '#05040c'; g.fill();
      poly(g, [[-10, y3(0)], [xr - 8, y3(xr)], [xr - 70, y3(xr) + hB], [-10, y3(0) + hB]]); g.clip();
      const got = ss(9.06, 9.2, t);
      g.fillStyle = lg(g, 0, 560, 0, 860, [[0, mix('#3a2a20', '#7a4a1c', got)], [1, mix('#1c1a36', '#c9822c', got)]]); g.fillRect(0, 500, W, 420);
      if (got > 0) speedLines(g, 540, 700, t, { n: 70, inner: 300, color: '#fff3c8', a: .45 * got, hold: 2 });
      layer(g, (c) => fig(c, 640, 578 + (1 - bIn) * 30, 3.5, true, (c) => {
        c.rotate(.05); head(c, B, { t, pitch: .1, look: [.5, lerp(.6, .35, got)], open: [lerp(.62, 1.34, got), lerp(.8, 1.34, got)], pupil: lerp(1, 1.12, got), tremble: got, tt: onN(t, 2), spark: got, detail: true, brow: { raise: lerp(5, 10, got), inner: lerp(-4, 2, got), outer: lerp(-5, 0, got) }, mouth: { type: 'line' }, wind: 1.3, px: 2 }); }),
        { rims: [{ dx: -10, dy: -2, color: '#ffd9a0', a: .6 }] });
      g.restore();
    }
  }

  // =============================== SHOT 4: the trophy ===============================
  function shot4(g, t) {
    const lt = t - CUT4, fl = Wd.flicker(t), thrust = eBack(lin(-.02, .2, lt), 2.4), settle = 1 - eOut5(lin(0, .5, lt));
    const cs = 1.0 + settle * .09 + .035 * ss(.6, 4.4, lt), bx = 462, by = 474 + (1 - thrust) * 90, LX = 462, LY = 430;
    g.save(); cam(g, 540, 930 - .035 * ss(.6, 4.4, lt) * 500, cs, -.012 * settle);
    // ---- background: the kitchen from below, the lamp as a halo, rays, streaks ----
    g.fillStyle = lg(g, 0, 0, 0, H, [[0, '#060924'], [.45, '#16266a'], [1, '#221a52']]); g.fillRect(-200, -200, W + 400, H + 400);
    g.save(); g.globalAlpha = .55; g.drawImage(kitchenSoft, 0, 0, 540, 960, -700, -900, W * 2.4, H * 2.4); g.restore();
    g.fillStyle = 'rgba(8,10,50,.45)'; g.fillRect(-200, -200, W + 400, H + 400);
    glow(g, 1000, 640, 520, '#6fd0ff', .22 + .12 * fl); // TV, off to the right
    glow(g, LX, LY, 900, '#ffb866', .5); glow(g, LX, LY, 520, '#ffe2a8', .65); glow(g, LX, LY, 260, '#fff6dc', .8);
    // god rays turning slowly around the lamp
    g.save(); g.globalCompositeOperation = 'screen'; g.translate(LX, LY); g.rotate(lt * .05);
    for (let k = 0; k < 16; k++) { const a = k / 16 * TAU + hash(k * 7) * .2, wd = .05 + hash(k * 3) * .08, L = 1500, gr = g.createRadialGradient(0, 0, 120, 0, 0, L); gr.addColorStop(0, rgba('#ffd890', .34 * (.5 + .5 * Math.sin(lt * .7 + k * 2)) + .06)); gr.addColorStop(.55, rgba('#ffb060', .05)); gr.addColorStop(1, rgba('#ffb060', 0));
      g.fillStyle = gr; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a - wd) * L, Math.sin(a - wd) * L); g.lineTo(Math.cos(a + wd) * L, Math.sin(a + wd) * L); g.closePath(); g.fill(); }
    g.restore();
    // streak lines rushing up behind the hero pose: loud at the cut, then a whisper
    const sa = lerp(.9, .10, eOut(lin(0, 1.0, lt)));
    streaks(g, t, { n: 90, ang: -Math.PI / 2, speed: lerp(5200, 700, eOut(lin(0, 1.2, lt))), color: '#fff4d8', a: sa, len: 900, w: 10, seed: 4 });
    // the lamp seen from below, right behind the box
    { g.save(); g.translate(LX, LY - 440 + Math.sin(t * 1.1) * 3); g.strokeStyle = '#0c0d18'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, -600); g.lineTo(0, 0); g.stroke(); fs(g, P('M-20,0 L20,0 L92,84 L-92,84 Z'), '#39426a', '#0c0d18', 3); g.fillStyle = '#fff6dc'; g.beginPath(); g.ellipse(0, 84, 90, 22, 0, 0, TAU); g.fill(); g.restore(); }
    const rimsA = [{ dx: 7, dy: -5, color: '#ffe2a8', a: .85 }, { dx: -5, dy: 0, color: '#8fb8ff', a: .4 }], rimsB = [{ dx: -6, dy: -5, color: '#ffe2a8', a: .85 }, { dx: 6, dy: 0, color: '#7fdcff', a: .4 + .3 * fl }];
    const tone = (c) => { c.fillStyle = lg(c, 0, 600, 0, 1500, [[0, 'rgba(255,220,160,.10)'], [.45, 'rgba(60,40,110,.06)'], [1, 'rgba(26,18,80,.46)']]); c.fillRect(-200, 0, W + 400, H + 200); };
    const breA = Math.sin(t * 1.9) * 2.5, breB = Math.sin(t * 2.1 + 1.3) * 2.2, joy = eOut(lin(.0, .25, lt));
    // ---- B: looks up at it, fist coming up on "box." ----
    const pump = spring(t - 10.33, 2.2, 5.5), ax = 748, ay = 962;
    layer(g, (c) => fig(c, ax, ay + breB * .6, 1.0, true, (c) => {
      shirt(c, B, { t, wind: 1.4, hx: 4, hy: -6, arms: false });
      arm(c, B, [-160, 284], [-182, 460], [-176, 660], { r0: 40, r1: 34, r2: 30, shSide: -1 });
      c.save(); c.translate(4, -6 + breB); c.rotate(-.17 - pump * .03);
      head(c, B, { t, pitch: -.45, look: [.45, -.5], open: blink(t, [10.9, 12.5]) * 1.12, spark: .8, tremble: .4, tt: onN(t, 3), brow: { raise: 6, inner: 2 }, mouth: { type: 'grin', open: .55 + pump * .25, w: 19, curve: .6 }, wind: 1.5, blush: 1 }); c.restore();
      const hx = 96 - pump * 10, hy = 356 - pump * 110, e = ik(126, 276, hx, hy, 170, 170, -1);
      arm(c, B, [126, 276], e, [hx, hy], { r0: 36, r1: 28, r2: 22, fore: B.skin, foreSh: B.skinSh });
      c.save(); c.translate(hx, hy + 4); c.rotate(-.25 + pump * .1); c.scale(-.92, .92); fist(c, B); c.restore();
    }, 0), { rims: rimsB, atop: tone });
    // ---- A: the box held up like a trophy ----
    const hxA = 138, hyA = (by + 208 - 880) / 1.22;
    layer(g, (c) => fig(c, 300, 880 + breA * .5, 1.22, false, (c) => {
      const e = ik(142, 262, hxA, hyA + 44, 200, 196, 1);
      hoodie(c, A, { t, wind: 1.5, hx: -4, hy: -4 });
      arm(c, A, [142, 262], e, [hxA, hyA + 44], { r0: 40, r1: 32, r2: 25, cuff: A.clothSh });
      c.save(); c.translate(-4, -4 + breA); c.rotate(-.24 + (1 - thrust) * .1);
      head(c, A, { t, pitch: -.5, look: [.35, -.6], open: blink(t, [11.7, 13.2]) * 1.08, spark: .7, tremble: .35, tt: onN(t, 3), brow: { raise: 5, inner: -3 }, mouth: { type: 'grin', open: .75 * joy, w: 20, curve: .7 }, wind: 1.6, blush: .6 }); c.restore();
      // near arm: a clenched fist at the chest
      arm(c, A, [-178, 290], [-222, 470], [-108, 372 - joy * 20], { r0: 44, r1: 35, r2: 27, cuff: A.clothSh, shSide: -1 });
      c.save(); c.translate(-104, 366 - joy * 20); c.rotate(.5); c.scale(1.02, 1.02); fist(c, A); c.restore();
      // palm under the box
      fs(c, P(`M${hxA - 26},${hyA + 44} C${hxA - 34},${hyA + 20} ${hxA - 44},${hyA + 6} ${hxA - 46},${hyA - 4} L${hxA + 46},${hyA - 6} C${hxA + 40},${hyA + 10} ${hxA + 30},${hyA + 24} ${hxA + 24},${hyA + 44} Z`), A.skin, LINE, 2.1);
    }), { rims: rimsA, atop: tone });
    // ---- the boxes ----
    const k0 = pen.k; pen.k = 1.15;
    layer(g, (c) => { c.save(); c.translate(bx, by); c.rotate(-.07 + (1 - thrust) * .05 + Math.sin(t * 1.9) * .004); Wd.heroBox(c, 'O', 286, 400, { side: 1, up: -.3 }); c.restore(); },
      { rims: [{ dx: 0, dy: -7, color: '#fff0c8', a: .9 }, { dx: 7, dy: 0, color: '#ffe2a8', a: .5 }] });
    // thumb over the front of the box
    fig(g, 300, 880 + breA * .5, 1.22, false, (c) => { union(c, [-33, -11, 11, 32].map((dx, k) => limb(hxA + dx, hyA + 6, 11.5, hxA + dx - 2, hyA - 20 - (k === 1 || k === 2 ? 5 : 0), 10)), A.skin, LINE, 2); c.strokeStyle = rgba(LINE, .6); c.lineWidth = 1.3 * pen.k; c.beginPath(); for (const dx of [-33, -11, 11, 32]) { c.moveTo(hxA + dx - 6, hyA - 8); c.lineTo(hxA + dx + 5, hyA - 9); } c.stroke(); });
    // the price tag swings in on "$40"
    { const th = -ring(lt - .02, .72, 1.5) * 1.35 + Math.sin(t * 1.3) * .035, pv = [bx + 132, by - 196]; g.save(); g.translate(pv[0], pv[1]); g.rotate(-.07);
      if (lt > .0) { g.rotate(th); g.strokeStyle = '#f4ead0'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 124); g.stroke(); g.strokeStyle = LINE; g.lineWidth = 1; g.stroke();
        g.translate(0, 124); g.rotate(-.12); const tgw = 214; g.translate(-(tgw * .22 - tgw * .34), -(-tgw * .62 * .2 + tgw * .62 * .7)); Wd.priceTag(g, tgw); }
      g.restore(); }
    // CAP'N McCAIN'S stands on the table beside it
    const rise = eBack(lin(.04, .3, lt), 1.6);
    layer(g, (c) => { c.save(); c.translate(552, 1156 + (1 - rise) * 60); c.rotate(.045); Wd.heroBox(c, 'C', 196, 276, { side: -1, up: -.06 }); c.restore(); }, { rims: [{ dx: -5, dy: -5, color: '#ffe2a8', a: .7 }], alpha: clamp(rise * 3) });
    pen.k = k0;
    // ---- the table at the lens: a warm plane, blurred things on it ----
    g.fillStyle = lg(g, 0, 1294, 0, H, [[0, '#b98658'], [.2, '#8a5e40'], [1, '#2a1c22']]); g.fillRect(-200, 1294, W + 400, 900); g.fillStyle = '#e8c08a'; g.fillRect(-200, 1294, W + 400, 4);
    glow(g, 500, 1330, 620, '#ffe2a8', .35, 'screen', .25);
    g.fillStyle = 'rgba(10,6,20,.35)'; g.beginPath(); g.ellipse(556, 1300, 150, 14, 0, 0, TAU); g.fill();
    g.save(); g.filter = 'blur(5px)'; pen.k = 1.2;
    for (const [x, y, r, w, sd] of [[170, 1640, -.3, 380, 31], [880, 1700, .26, 400, 32]]) { g.save(); g.translate(x, y); g.scale(1, .42); g.rotate(r); Wd.letterNO(g, w, w * 1.3, { seed: sd, stamp: 1 }); g.restore(); }
    Wd.bowl(g, 930, 1500, 2.6); g.save(); g.translate(120, 1440); g.rotate(-.2); g.scale(2, 2); Wd.pencil(g, 180); g.restore();
    g.filter = 'none'; pen.k = 1; g.restore();
    g.fillStyle = lg(g, 0, 1450, 0, H, [[0, 'rgba(10,8,30,0)'], [1, 'rgba(10,8,30,.55)']]); g.fillRect(-200, 1450, W + 400, 700);
    dust(g, t, { n: 70, box: [60, 200, 1000, 1280], a: 1, size: 4, color: '255,240,200' });
    g.restore();
    // impact on the cut
    const f = Math.floor(lt * 30 + 1e-6);
    if (f === 0) { g.fillStyle = 'rgba(255,255,255,.8)'; g.fillRect(0, 0, W, H); } else if (f === 1) { g.fillStyle = 'rgba(255,250,230,.35)'; g.fillRect(0, 0, W, H); }
  }

  return {
    render(i, t) {
      const g = ctx; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; pen.k = 1;
      g.fillStyle = '#05040c'; g.fillRect(0, 0, W, H);
      if (t < CUT2) { shot1(g, t); bloom(g, cv, .55, 22); vignette(g, .6, .5, .5); }
      else if (t < CUT3) { shot2(g, t); bloom(g, cv, .35, 18); vignette(g, .5, .5, .45); }
      else if (t < CUT4) { shot3(g, t); bloom(g, cv, .4, 20); vignette(g, .45); }
      else { shot4(g, t); bloom(g, cv, .5, 24); vignette(g, .45, .45, .35); }
      grain(g, i, .06);
    },
  };
}
