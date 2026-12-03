// sheet.js: character sheet for checking the drawings (not part of the film). ?mode=sheet, frame = page.
import { head, hoodie, shirt, A, B, fist, openHand } from './chars.js';
import { pen } from './kit.js';
export async function create(cv, W, H) {
  const g = cv.getContext('2d');
  const bust = (ch, x, y, s, flip, o, body) => { pen.k = Math.min(1.3, 1.25 / Math.pow(s, .8)); g.save(); g.translate(x, y); g.scale(s * (flip ? -1 : 1), s); if (body) (ch.id === 'A' ? hoodie : shirt)(g, ch, { t: o.t }); g.save(); g.rotate((o.tilt || 0)); head(g, ch, o); g.restore(); g.restore(); };
  return { render(i, t) {
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#39405e'; g.fillRect(0, 0, W, H);
    const page = i % 3;
    if (page === 0) {
      bust(A, 300, 420, 1.9, false, { t: 1, look: [.2, 0], mouth: { type: 'line', curve: -.3 } }, true);
      bust(B, 760, 1300, 1.9, true, { t: 1, look: [.2, 0], mouth: { type: 'line', curve: .2 } }, true);
    } else if (page === 1) {
      const ex = [
        { look: [0, .6], open: .7, brow: { inner: 5, raise: -2 }, mouth: { type: 'line', curve: -.6 }, pitch: .6 },
        { shadowEyes: 1, pitch: .8, mouth: { type: 'grit' }, sweat: .5 },
        { open: 1.35, pupil: .5, irisScale: .82, brow: { raise: 9 }, mouth: { type: 'open', open: .5 }, look: [.3, .2] },
        { open: 1.05, brow: { raise: 3, inner: -3 }, mouth: { type: 'grin', open: .8 }, pitch: -.7, look: [.3, -.5], tilt: -.2, blush: 1 },
        { open: .1, mouth: { type: 'line', curve: -.5 }, brow: { inner: 6 }, pitch: .5 },
        { open: [.55, 1], brow: { raise: 4, inner: -2 }, mouth: { type: 'line', curve: -.2, w: 12 }, look: [.4, .3] },
      ];
      ex.forEach((o, k) => { bust(A, 190 + (k % 3) * 350, 300 + Math.floor(k / 3) * 420, 1.15, false, { t: k, ...o }); bust(B, 190 + (k % 3) * 350, 1180 + Math.floor(k / 3) * 420, 1.15, true, { t: k, ...o }); });
    } else {
      g.save(); g.translate(300, 500); g.scale(3, 3); fist(g, A); g.restore();
      g.save(); g.translate(750, 600); g.scale(3, 3); openHand(g, A, { spread: .6 }); g.restore();
      g.save(); g.translate(300, 1300); g.scale(3, 3); openHand(g, B, { spread: .2, curl: .6 }); g.restore();
    }
  } };
}
