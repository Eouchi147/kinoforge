// main.js: boots the page for harness/render.cjs (window.KF contract). ?mode=sheet shows the model sheet.
//
// SHOT PLAN (the full plan with every word time is the comment at the top of scene.js, where the film lives):
//   1  0.00 to 1.50  TV insert, iris-in on the boom at 0.25, the year card "2008" stamps on at 0.47.
//   2  1.50 to 9.50  master two-shot at the kitchen table, cut on "Two": empty wallet and moth (2.47 to 2.9), six NO
//                    letters flap in and land on the stamp sounds (3.71 to 4.92), push-in on "So," (5.0 to 6.5), the
//                    look from TV to cereal box (7.07), the take on "they" (7.60), the sketch, BUD's turn (8.67).
//   3  9.50 to 13.90 hero poster shot, cut on "$40": OBAMA O's overhead, CAP'N McCAIN'S bows on "box." (10.37),
//                    the $40 tag swings in, then a living hold and a partial iris from 13.25.
const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = +(q.get('h') || 1920);
const cv = document.createElement('canvas'); cv.width = W; cv.height = H; document.body.appendChild(cv);
await Promise.all(['900 40px "Playfair Display"', 'italic 900 40px "Playfair Display"', '400 40px "Bangers"', '700 40px "Oswald"'].map((f) => document.fonts.load(f)));
const mode = q.get('mode') || 'film';
const mod = await import(mode === 'sheet' ? './sheet.js' : './scene.js');
const film = await mod.create(cv, W, H, q);
window.KF = { width: W, height: H, fps: 30, duration: 13.9, canvas: cv, render: (i, t) => film.render(i, t) };
window.KF_READY = true;
