// sheet.js: pose sheet for design checks (not part of the film). open with --param mode=sheet
import { INK } from './ink.js';
import { POSE0, TALL, SHORT, solve, drawBody, drawArm } from './rig.js';
const P = (o) => ({ ...POSE0, ...o });
export async function create(cv, W, H, q) {
  const ctx = cv.getContext('2d');
  const page = +(q.get('page') || 0);
  return { render(i) {
    INK.seed = i; ctx.fillStyle = '#35566a'; ctx.fillRect(0, 0, W, H);
    const cells = [
      [TALL, 270, 760, P({ turn: 0.3, lx: 190, ly: 740, rx: 380, ry: 740, gx: 0.3 })],
      [TALL, 790, 760, P({ turn: 0.3, slump: 0.8, lean: 10, hy: 20, nod: 0.5, lid: 0.5, lidSl: 0.8, bLa: 0.45, bRa: 0.45, bLy: 4, bRy: 4, ms: -0.7, bags: 1, lx: 700, ly: 740, rx: 900, ry: 745, gy: 0.6 })],
      [SHORT, 270, 1300, P({ turn: -0.3, lx: 180, ly: 1290, rx: 380, ry: 1290, gx: -0.3 })],
      [SHORT, 790, 1300, P({ turn: -0.25, ms: 1, mo: 0.8, teeth: 1, tongue: 1, lidLow: 0.5, bLy: -10, bRy: -10, blush: 1, lx: 640, ly: 1010, rx: 940, ry: 1010, lb: -1, rb: 1, lsp: 1, lcu: 0, rsp: 1, rcu: 0, lhr: -0.4, rhr: 0.4 })],
      [TALL, 270, 1800, P({ turn: 0.25, st: 1.06, es: 1.25, pup: 0.7, lid: 0, bLy: -18, bRy: -18, mo: 0.9, mw: 0.7, lx: 130, ly: 1560, rx: 430, ry: 1330, lb: -0.6, rb: 1, lsp: 1, lcu: 0, rpt: 1, rcu: 1, rhr: 0 })],
      [SHORT, 790, 1800, P({ turn: 0.3, tilt: 0.12, bLy: -12, bRy: 4, bRa: -0.3, mt: -0.2, ms: -0.3, mx: 8, lid: 0.3, gx: 0.7, gy: 0.4, lx: 700, ly: 1780, rx: 850, ry: 1560, rb: -1, rcu: 0.9, rhr: -0.9 })],
    ];
    for (const [c, x, y, p] of cells) {
      INK.light = c.key === 'tall' ? [0.62, -0.78] : [-0.62, -0.78];
      const r = solve(c, p, { x, y, s: 1 }); drawBody(ctx, r, { lag: [0, 0] }); drawArm(ctx, r, 'L'); drawArm(ctx, r, 'R');
    }
  } };
}
