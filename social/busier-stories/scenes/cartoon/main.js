// main.js: boots the page for harness/render.cjs (window.KF contract) and picks the film or the pose sheet.
const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = +(q.get('h') || 1920);
const cv = document.createElement('canvas'); cv.width = W; cv.height = H; document.body.appendChild(cv);
await Promise.all([document.fonts.load('400 40px "Bangers"'), document.fonts.load('700 40px "Oswald"'), document.fonts.load('400 40px "Permanent Marker"')]);
const mode = q.get('mode') || 'film';
const mod = await import(mode === 'sheet' ? './sheet.js' : './scene.js');
const film = await mod.create(cv, W, H, q);
window.KF = { width: W, height: H, fps: 30, duration: 13.9, canvas: cv, render: (i, t) => film.render(i, t) };
window.KF_READY = true;
