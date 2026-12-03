// Busier educational shorts: tiny shared helpers. Every style is a pure function of t (KINOFORGE scene contract).
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const prog = (t, a, b) => clamp((t - a) / (b - a));
export const easeOut = (x) => 1 - Math.pow(1 - x, 4);
export const easeInOut = (x) => (x < 0.5 ? 8 * x * x * x * x : 1 - Math.pow(-2 * x + 2, 4) / 2);
export const lerp = (a, b, x) => a + (b - a) * x;
export const $ = (s) => document.querySelector(s);
export const $$ = (s) => [...document.querySelectorAll(s)];

// in: rise from below a mask between a and a+d; out: lift away between o and o+d2
export function rise(el, t, a, d = 0.6, o = 1e9, d2 = 0.5) {
  const i = easeOut(prog(t, a, a + d)), u = easeInOut(prog(t, o, o + d2));
  el.style.transform = `translateY(${(1 - i) * 110 - u * 110}%)`;
}
export function fade(el, t, a, d = 0.5, o = 1e9, d2 = 0.4, y = 24) {
  const i = easeOut(prog(t, a, a + d)), u = easeInOut(prog(t, o, o + d2));
  el.style.opacity = String(i * (1 - u));
  el.style.transform = `translateY(${(1 - i) * y - u * y}px)`;
}
// split an element's words into masked spans, returns the inner spans
export function splitWords(el) {
  const words = el.textContent.trim().split(/\s+/);
  el.innerHTML = words.map((w) => `<span class="mask" style="display:inline-block;margin-right:.24em"><span>${w}</span></span>`).join('');
  return [...el.querySelectorAll('.mask>span')];
}
export function words(spans, t, a, step = 0.07, d = 0.55, o = 1e9) {
  spans.forEach((s, k) => rise(s, t, a + k * step, d, o + k * 0.03, 0.45));
}
export const money = (n) => '$' + Math.round(n).toLocaleString('en-CA');

export async function ready(duration, render) {
  if (new URLSearchParams(location.search).get('guides')) document.body.classList.add('guides');
  window.KF = { duration, fps: 30, cover: 1, render: (i, t) => render(t) };
  await document.fonts.ready;
  render(0);
  window.KF_READY = true;
}
