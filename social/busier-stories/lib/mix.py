"""Score and sound effects made in code, ducked under the narration; loudness for social (-14 LUFS).
Usage: python3 mix.py <story dir> <mood: warm|tense|bright> -> mix.wav"""
import json, os, subprocess, sys, wave
import numpy as np, soundfile as sf
d, mood = sys.argv[1], sys.argv[2]
TL = json.load(open(os.path.join(d, 'timeline.json')))
SR = 48000; dur = TL['duration']; n = int(dur * SR); t = np.arange(n) / SR
rng = np.random.default_rng(3)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
PROG = {'warm': [[50, 57, 62, 66, 69], [47, 54, 59, 62, 66], [43, 50, 55, 59, 62], [45, 52, 57, 61, 64]],
        'tense': [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62], [40, 47, 52, 55, 59]],
        'bright': [[48, 55, 60, 64, 67], [45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62]]}[mood]
def env_ad(tt, a, r): return np.minimum(1, tt / a) * np.exp(-tt / r)
mus = np.zeros(n)
# chord per beat (changes with the story), soft pad + pulse
for k, b in enumerate(TL['beats']):
    s0 = int(b['start'] * SR); e = TL['beats'][k + 1]['start'] if k + 1 < len(TL['beats']) else dur
    s1 = min(n, int((e + .8) * SR)); tt = t[s0:s1] - t[s0]
    ch = PROG[k % 4]; env = np.minimum(1, tt / .6) * np.clip((e + .8 - b['start'] - tt) / .8, 0, 1)
    for m in ch[1:]:
        for dt in (-.08, 0, .08):
            f = hz(m + dt * .1); mus[s0:s1] += env * (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * .035
    # pulse: low note on eighths after the hook
    if k > 0:
        step = 60 / 100 / 2
        for j in range(int((e - b['start']) / step)):
            p0 = s0 + int(j * step * SR); p1 = min(n, p0 + int(.35 * SR)); tb = t[p0:p1] - t[p0]
            mus[p0:p1] += np.sin(2 * np.pi * hz(ch[0] - 12) * tb) * env_ad(tb, .005, .12) * (.22 if j % 2 == 0 else .12)
            if j % 2: # soft tick
                L = min(p1 - p0, int(.03 * SR)); nz = rng.standard_normal(L); nz -= np.convolve(nz, np.ones(3) / 3, 'same')
                mus[p0:p0 + L] += nz * np.exp(-np.arange(L) / SR * 90) * .03
sfx = np.zeros(n)
def add(at, sig, g=1.0):
    s0 = int(at * SR); s1 = min(n, s0 + len(sig));
    if 0 <= s0 < n: sfx[s0:s1] += sig[:s1 - s0] * g
def whoosh(L=.5):
    m = int(L * SR); x = rng.standard_normal(m); tt = np.arange(m) / SR
    # sweep a resonant band by mixing differenced noise with an envelope
    y = np.convolve(x, np.ones(20) / 20, 'same'); e = np.sin(np.pi * np.clip(tt / L, 0, 1)) ** 2
    return y * e * .5
def boom():
    m = int(1.6 * SR); tt = np.arange(m) / SR; f = 55 * np.exp(-tt * 1.5) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2) * .9
def tickk():
    m = int(.02 * SR); return rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 300) * .25
def stamp():
    m = int(.25 * SR); tt = np.arange(m) / SR; return (np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 25) + rng.standard_normal(m) * np.exp(-tt * 60) * .4) * .8
SH = []
for b in TL['beats']:
    for v in (b['v'] if isinstance(b['v'], list) else [b['v']]):
        SH.append({'v': v, 'start': TL['words'][b['word0'] + v['at']]['start'] - .1 if v.get('at') else b['start']})
for k, b in enumerate(SH):
    v = b['v']; k_ = v.get('k')
    if k: add(b['start'] - .25, whoosh(), .7)
    if k_ in ('title', 'end'): add(b['start'], boom(), .8)
    if k_ in ('year', 'quote', 'lesson'): add(b['start'], boom(), .45)
    if k_ in ('count', 'timer'):
        e = SH[k + 1]['start'] if k + 1 < len(SH) else dur
        span = 1.1 if k_ == 'count' else e - b['start']
        for j in range(int(span / .05)): add(b['start'] + .05 + j * .05 * (1 + j / 60), tickk(), .5)
    if k_ == 'rejects':
        e = SH[k + 1]['start']; dd = e - b['start']
        for i in range(6): add(b['start'] + i * dd / 7 + .32, stamp(), .7)
    if k_ == 'cards': add(b['start'] + .92, stamp(), .9)
voice, vsr = sf.read(os.path.join(d, 'voice.wav')); voice = np.pad(voice, (0, max(0, n - len(voice))))[:n]
# duck: envelope of the voice
e = np.convolve(np.abs(voice), np.ones(int(.12 * SR)) / int(.12 * SR), 'same'); duck = 1 - .55 * np.clip(e / (e.max() * .25), 0, 1)
fade = np.clip((dur - t) / 1.5, 0, 1) * np.minimum(1, t / .4)
mix = voice * 1.0 + mus * duck * fade * .9 + sfx * .55 * duck ** .5
out = os.path.join(d, 'mix_raw.wav'); sf.write(out, np.stack([mix, mix], 1) / max(1e-6, np.abs(mix).max()) * .8, SR)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', out, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', os.path.join(d, 'mix.wav')], check=True)
print('wrote', os.path.join(d, 'mix.wav'))
