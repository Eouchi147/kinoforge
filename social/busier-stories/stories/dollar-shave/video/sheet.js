// sheet.js: model sheet of the players and the living props (not part of the film; a check that they read).
import { S, use, P } from './ink.js';
import { POSE0, FOUNDER, DIRECTOR, drawActor, walker } from './cast.js';
import { server, machine, razor, clock, bag, phone, ledger, stamp, sun, moon, envelope, box, cloud, spark, dizzy } from './props.js';
export function create(cv, W, H, q) {
  const ctx = cv.getContext('2d'); const page = +(q.get('page') || 1);
  const poses = [
    [FOUNDER, {}],
    [FOUNDER, { ts: 1.15, neck: 1.6, pop: 1.5, pup: 0.7, mo: 1, sm: 0.4, brL: 14, brR: 14, lx: -200, ly: -900, rx: 200, ry: -880, hat: 0, lean: -0.15, flx: -110, frx: 40, fry: -40, fra: 0.4 }],
    [FOUNDER, { sm: 1, mo: 0.6, teeth: 1, rx: 160, ry: -760, rp: 'point', lx: -130, ly: -420, lp: 'thumb', talk: 1, cam: 0, lookX: 400, lookY: -700 }],
    [DIRECTOR, { mega: 1, rx: 150, ry: -700, rp: 'grip', mo: 0.8, sm: 0.2, lx: -170, ly: -420, flx: -60, frx: 60 }],
  ];
  return { render(i, t) {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = P.tan; ctx.fillRect(0, 0, W, H); use(ctx); S.seed = i; S.boil = 0.9;
    const u = W / 1080; ctx.scale(u, u); S.ink = 6.2;
    if (page === 1) {
      poses.forEach(([C, o], j) => { const col = j % 2, row = (j / 2) | 0; drawActor(ctx, C, { ...POSE0, ...o }, 0.25, 270 + col * 540, 820 + row * 760, 0.62); });
      for (let n = 0; n < 6; n++) walker(ctx, 110 + n * 170, 1820, 0.5, n, n * 0.9 + t * 6, { joy: 0.8 });
    } else {
      ctx.save(); ctx.scale(0.62, 0.62);
      server(ctx, 260, 700, { t: 1, f: { eo: 1, sm: -0.4, mo: 0.3, brL: 8, brR: 8, baL: 1, baR: 1 }, heat: 0.4, arms: [-240, -560, 240, -620] });
      machine(ctx, 760, 700, { t: 1, f: { eo: 1, sm: 0.8 }, crank: 1 });
      razor(ctx, 1300, 700, 1, { f: { eo: 1, sm: 1, mo: 0.4, teeth: 1 } });
      clock(ctx, 260, 1300, { r: 130, mh: 1, hh: 4, f: { eo: 1 }, ring: 0.8, t: 1 });
      bag(ctx, 700, 1300, 1, { f: { eo: 1, sm: 0.6 } }); bag(ctx, 1150, 1300, 1, { fat: 1, hat: 1, brows: 1, f: { eo: 0.7, sm: 0.9, lid: 1 } });
      phone(ctx, 300, 2000, 1, { f: { eo: 1, sm: 1, mo: 0.4 }, lift: 1, arm: [200, -120, 'grip'], ring: 0.6, t: 1 });
      ledger(ctx, 900, 1900, 1, [{ row: 1, k: 1 }, { row: 3, k: 1, a: 0.06 }]); stamp(ctx, 1240, 1950, 1);
      sun(ctx, 300, 2500, 120, { t: 1 }); moon(ctx, 700, 2500, 120);
      envelope(ctx, 1000, 2450, 1, 1, 0.2); box(ctx, 1300, 2650, 220, 180);
      cloud(ctx, 1000, 2700, 120, 3); dizzy(ctx, 600, 2800, 90, 1);
      ctx.restore();
    }
  } };
}
