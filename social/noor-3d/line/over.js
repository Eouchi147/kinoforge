// One Line: the words of every film of the series. time.js gives LINE = {say: [[from, to, English, Arabic, top in pixels when it is not the usual place]], src: [from, to, text], end: second}
const cl = x => Math.min(1, Math.max(0, x)), sm = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * x * (x * (6 * x - 15) + 10) }, out = x => 1 - (1 - cl(x)) ** 4;
document.head.insertAdjacentHTML('beforeend', `<link rel="stylesheet" href="../../noor-films/fonts.css"><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#000}#f{position:absolute;inset:0;width:1080px;height:1920px}
.w{position:absolute;left:70px;right:70px;top:1300px;text-align:center;color:#fbf1dc}.w p{font:500 82px/1.1 Newsreader;letter-spacing:-.02em;text-wrap:balance;text-shadow:0 4px 30px #000a}.w u{display:block;text-decoration:none;direction:rtl;font:500 46px/1.6 Alexandria;color:#f1d9a6;margin-top:22px;text-shadow:0 3px 20px #000a}
.w b{display:inline-block;font-weight:inherit}.c{position:absolute;left:0;right:0;top:1660px;text-align:center;font:500 36px/1.3 Newsreader;color:#e9dcc0;letter-spacing:.01em}</style>`);
document.documentElement.style.zoom = innerWidth / 1080; document.body.innerHTML = '<img id="f"><div style="position:absolute;left:0;right:0;top:1080px;bottom:0;background:linear-gradient(#0000,#0a0603b8 42%)"></div><div id="o"></div>'; window.ready = document.fonts.load('500 80px Newsreader').then(() => document.fonts.load('500 40px Alexandria', 'سلام'));
window.draw = t => {
  let h = '';
  for (const [a, b, en, ar, y] of LINE.say) if (t > a - .05 && t < b + .05) {
    const w = en.split(' '), e = 1 - sm(b - .35, b, t), n = w.length;  // the words come up one after another, as they are said
    h += `<div class="w" style="opacity:${e};top:${y || 1300}px"><p>${w.map((x, i) => { const k = out((t - a - i * Math.min(.16, (b - a) * .45 / n)) / .7); return `<b style="opacity:${k};transform:translateY(${(1 - k) * 26}px);filter:blur(${(1 - k) * 8}px)">${x}</b>` }).join(' ')}</p><u style="opacity:${sm(a + .3, a + .9, t)}">${ar}</u></div>`;
  }
  const [a, b, s] = LINE.src; if (t > a && t < b) h += `<div class="c" style="opacity:${sm(a, a + .5, t) * (1 - sm(b - .4, b, t))}">${s}</div>`;
  const z = sm(LINE.end, LINE.end + .8, t); if (z) h += `<img src="../line/logo.png" style="position:absolute;left:50%;top:1330px;width:430px;transform:translateX(-50%);opacity:${z}"><div class="c" style="top:1560px;font-size:44px;opacity:${z}">noorcodex.com</div>`;
  document.querySelector('#o').innerHTML = h;
};
