// Small deterministic helpers: random, easing, timeline lookup. No wall clock anywhere.
export const TAU = Math.PI * 2;

export function rng(seed = 1) {
  let a = (seed >>> 0) || 1;
  const f = () => {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
  f.range = (lo, hi) => lo + (hi - lo) * f();
  f.sign = () => (f() - 0.5) * 2;
  return f;
}

export function hash(a, b = 0) {
  let h = Math.imul((a | 0) ^ 0x9e3779b9, 0x27d4eb2d) ^ Math.imul((b | 0) + 0x632be5ab, 0x165667b1);
  h ^= h >>> 15; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); h ^= h >>> 16;
  return (h >>> 0) / 4294967296;
}

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };

export const E = {
  outCubic: (t) => 1 - Math.pow(1 - t, 3),
  inOutCubic: (t) => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  inOutSine: (t) => -(Math.cos(Math.PI * t) - 1) / 2,
  outQuart: (t) => 1 - Math.pow(1 - t, 4),
  inOutQuart: (t) => t < 0.5 ? 8 * t * t * t * t : 1 - Math.pow(-2 * t + 2, 4) / 2,
  outBack: (t, c = 1.4) => 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2),
  inCubic: (t) => t * t * t,
};

// smooth deterministic drift
export function noise1(t, seed = 0) {
  return 0.5 * Math.sin(t * 1.0 + seed) + 0.25 * Math.sin(t * 2.3 + seed * 1.7 + 1.1)
    + 0.125 * Math.sin(t * 5.1 + seed * 0.3 + 2.2);
}

// Timeline lookup by word text and beat, so a re-voiced narration re-times everything.
export function makeTimeline(tl) {
  const norm = (s) => String(s).toLowerCase().replace(/[‘’]/g, "'").replace(/[^a-z0-9%']/g, '');
  const words = tl.words.map((w, i) => ({ ...w, i, n: norm(w.w) }));
  const beats = tl.beats;
  const missing = [];
  function word(text, beat, nth = 0) {
    const n = norm(text);
    let k = 0;
    for (const w of words) {
      if (w.beat === beat && w.n === n) { if (k === nth) return w; k++; }
    }
    missing.push(`${text}@${beat}#${nth}`);
    console.error('WORD NOT FOUND', text, beat, nth);
    throw new Error(`timeline: word "${text}" (beat ${beat}, occurrence ${nth}) not found; re-key scene.js to the new narration`);
  }
  return {
    duration: tl.duration,
    beats,
    words,
    word,
    missing,
    t: (text, beat, nth = 0) => word(text, beat, nth).start,
    e: (text, beat, nth = 0) => word(text, beat, nth).end,
    beat: (i) => beats[i],
  };
}
