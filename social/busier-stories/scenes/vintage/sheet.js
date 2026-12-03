// sheet.js: model sheet of both players (not part of the film; a check that they read as characters).
import { S, use, grey, WHITE } from './ink.js';
import { POSE0, SLIM, BUD, solve, drawBack, drawArms } from './cast.js';
export function create(cv, W, H) {
  const ctx = cv.getContext('2d');
  const poses = [
    ['neutral', {}, {}],
    ['defeat', { ts: 0.8, eo: 0.5, lid: 1, sm: -0.8, baL: 1, baR: 1, cam: 0, lookX: 0, lookY: 3000, hy: 20, lx: -140, ly: 1085, rx: 140, ry: 1085, lp: 'flat', rp: 'flat' }, { ts: 0.85, eo: 0.5, lid: 1, sm: -0.8, baL: 1, baR: 1, lHead: 1, lox: -92, loy: 40, rHead: 1, rox: 92, roy: 40, lp: 'flat', rp: 'flat', lr: 0.4, rr: -0.4 }],
    ['take', { ts: 1.18, neck: 1.8, pop: 1.6, pup: 0.7, mo: 1, sm: 0.6, spike: 1, brL: 14, brR: 14, lx: -190, ly: 640, rx: 190, ry: 640, hs: 1.12 }, { ts: 1.15, pop: 1.6, pup: 0.7, mo: 1, sm: 0.6, spike: 1, brL: 14, brR: 14, lx: -190, ly: 760, rx: 190, ry: 760, hs: 1.1 }],
    ['joy', { sm: 1, mo: 0.6, teeth: 1, brL: 8, brR: 8, lx: -60, ly: 520, rx: 60, ry: 520, lp: 'grip', rp: 'grip', ts: 1.05 }, { sm: 1, mo: 0.7, teeth: 1, brL: 8, brR: 8, lx: -150, ly: 800, rx: 150, ry: 1000, lp: 'open', rp: 'point' }],
    ['doubt', { sm: -0.3, msk: 0.7, brL: 12, brR: -6, baR: -0.8, eo: 0.75, cam: 0, lookX: 3000, lookY: 900, lx: -100, ly: 1080, rx: 20, ry: 800, rp: 'fist', lean: 0.1 }, { sm: -0.3, msk: 0.7, brL: 12, brR: -6, baR: -0.8, eo: 0.75, cam: 0, lookX: -3000, lookY: 900, lean: -0.25, lx: -100, ly: 1080, rHead: 1, rox: 30, roy: 95, rp: 'fist' }],
    ['think', { cam: 0, lookX: -3000, lookY: -2000, ht: -0.15, brL: 10, brR: 4, mw: 0.5, mo: 0.2, rHead: 1, rox: 20, roy: 100, rp: 'point', lx: -120, ly: 1085 }, { eo: 0.06, sm: 0.5, lx: -150, ly: 1085, rx: 150, ry: 1085 }],
  ];
  return { render(i, t) {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = grey(0.55); ctx.fillRect(0, 0, W, H); use(ctx); S.seed = i; S.boil = 0.9;
    const sc = 0.58; S.ink = 6.5 / sc * 0.72;
    poses.forEach((ps, j) => {
      const col = j % 2, row = (j / 2) | 0;
      ctx.save(); ctx.translate(col * 540 + 20, row * 640 - 190); ctx.scale(sc, sc);
      const mk = (C, x, o) => { const p = { ...POSE0, x, y: 1070, lx: x - 120, ly: 1085, rx: x + 120, ry: 1085, ...o }; for (const kx of ['lx', 'rx']) if (o[kx] != null) p[kx] = x + o[kx]; if (o.lookX != null) p.lookX = x + o.lookX; return solve(C, p, 0.25); };
      const a = mk(SLIM, 250, ps[1]), b = mk(BUD, 640, ps[2]);
      drawBack(a, 0.25); drawBack(b, 0.25);
      ctx.fillStyle = grey(0.7); ctx.fillRect(40, 1020, 840, 60); ctx.strokeStyle = '#222'; ctx.lineWidth = 4; ctx.strokeRect(40, 1020, 840, 60);
      drawArms(a); drawArms(b);
      ctx.fillStyle = '#111'; ctx.font = '700 40px Oswald'; ctx.fillText(ps[0], 60, 560);
      ctx.restore();
    });
  } };
}
