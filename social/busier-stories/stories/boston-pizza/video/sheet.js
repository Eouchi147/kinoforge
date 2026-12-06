// sheet.js: model sheet of the players and the living props (not part of the film; a check that they read). ?mode=sheet
import { S, use, P } from './ink.js';
import { POSE0, MOUNTIE, ACCT, drawActor, walker } from './cast.js';
import { pizza, oven, shop, jalopy, robot, booking, appleTree, wheel, bubble } from './props.js';
export function create(cv, W, H, q) {
  const ctx = cv.getContext('2d'); const page = +(q.get('page') || 1);
  return { render(i, t) {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = P.tan; ctx.fillRect(0, 0, W, H); use(ctx); S.seed = i; S.boil = 0.9;
    const u = W / 1080; ctx.scale(u, u); S.ink = 6.2;
    if (page === 1) {
      drawActor(ctx, MOUNTIE, { ...POSE0 }, 0.25, 270, 860, 0.62);
      drawActor(ctx, MOUNTIE, { ...POSE0, chef: 1, hat: 0, sm: 1, teeth: 1, mo: 0.5 }, 0.25, 790, 860, 0.62);
      drawActor(ctx, ACCT, { ...POSE0, sm: 0.8 }, 0.25, 270, 1620, 0.62);
      robot(ctx, 790, 1620, 0.9, { t, f: { eo: 1, sm: 1 } });
      for (let n = 0; n < 6; n++) walker(ctx, 110 + n * 170, 1880, 0.4, n, n * 0.9 + t * 6, { joy: 0.8 });
    } else {
      pizza(ctx, 260, 300, 1, { gone: 1, f: { eo: 1, sm: 1 } }); oven(ctx, 780, 520, 0.8, { f: { eo: 1, sm: 0.8 }, door: 1, glow: 1, t });
      shop(ctx, 260, 900, 1, { lit: 1, f: { eo: 1, sm: 1 } }); jalopy(ctx, 760, 900, 1, { t });
      booking(ctx, 260, 1300, 1, { pick: 1, stamp: 1 }); appleTree(ctx, 760, 1450, 1, { f: { eo: 1, sm: 1 } });
      wheel(ctx, 260, 1700, 0.7, t); bubble(ctx, 760, 1700, 1, 'arabic', {});
    }
  } };
}
