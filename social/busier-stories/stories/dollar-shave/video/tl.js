// tl.js: the timeline. Every action in the film is keyed to a word, looked up by its text and its beat (never by a
// hard-coded second), so a re-voiced narration re-times the whole film with no code edits.
const norm = (s) => s.toLowerCase().replace(/[^a-z0-9'.]/g, '').replace(/^[.']+|[.']+$/g, '');

export function makeTL(T) {
  const words = T.words, beats = T.beats;
  const missing = [];
  // w(text, beat, n): the n-th word with this text inside the beat (n counts from 0). Returns { start, end }.
  function w(text, beat, n = 0) {
    const k = norm(text); let seen = 0;
    for (const x of words) if (x.beat === beat && norm(x.w) === k) { if (seen === n) return x; seen++; }
    // a word that is not in the narration is a broken film: stop loudly instead of guessing a time
    missing.push(`${text}@${beat}#${n}`);
    throw new Error(`timeline word not found: "${text}" in beat ${beat} (occurrence ${n}); re-key scene.js to the new narration`);
  }
  const s = (text, beat, n = 0) => w(text, beat, n).start;
  const e = (text, beat, n = 0) => w(text, beat, n).end;
  const B = (i) => beats[Math.max(0, Math.min(beats.length - 1, i))];
  // the score (lib/mix.py) plays a 100 bpm pulse on eighths that restarts at each beat start from beat 1 on.
  // ph(t): 0 on every strong pulse (every 0.6 s). Beat 0 has no pulse in the mix: the film keeps the same tempo from its start.
  const PULSE = 0.6;
  function ph(t) {
    let t0 = beats[0].start;
    for (let i = 1; i < beats.length; i++) if (t >= beats[i].start) t0 = beats[i].start;
    const x = (t - t0) / PULSE; return x - Math.floor(x);
  }
  return { T, words, beats, duration: T.duration, w, s, e, B, ph, PULSE, missing };
}
