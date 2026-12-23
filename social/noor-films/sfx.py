"""The sounds of a quiz film: every move, tick and stamp, made here from noise and plain tones (no instruments, no samples), and the narration on top when there is one.
Usage: python3 sfx.py <timeline.json> <cues.json> <takes dir | -> <out.wav>"""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; F = {'clips': [], 'verse': None, 'bed': [], **json.load(open(sys.argv[1]))}; cues = json.load(open(sys.argv[2])) if sys.argv[2] != '-' else F['cues']; takes, out = sys.argv[3:5]; N = int(F['dur'] * SR); rng = np.random.default_rng(3)
def flt(x, f, kind, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def sweep(n, f0, f1): return np.sin(2 * np.pi * np.cumsum(np.geomspace(f0, f1, n)) / SR)
def air(d, lo, hi, up=.5):  # a rush of air whose colour opens and closes
    n = int(d * SR); x = rng.standard_normal(n); t = np.linspace(0, 1, n); k = np.where(t < up, t / up, (1 - t) / (1 - up)); y = np.zeros(n); B = 6; e = np.geomspace(lo, hi, B + 1)
    for i in range(B): y += flt(x, [e[i], e[i + 1]], 'bandpass') * np.exp(-((k * B - i - .5) / 1.2) ** 2)
    return y * k ** 1.6
def thud(f=62, d=.16, n=.42): m = int(n * SR); return sweep(m, f * 2.6, f) * env(m, .002, d) + flt(rng.standard_normal(m), 900, 'lowpass') * env(m, .001, .03) * .8
def click(f, d=.022): m = int(.12 * SR); return (np.sin(2 * np.pi * f * np.arange(m) / SR) + .5 * np.sin(2 * np.pi * f * 2.76 * np.arange(m) / SR)) * env(m, .0006, d) + flt(rng.standard_normal(m), 3000, 'highpass') * env(m, .0004, .004) * .6
def pop(): m = int(.13 * SR); return sweep(m, 330, 900) * env(m, .003, .03)
def many(k, d, f): n = int(d * SR); x = np.zeros(n + SR); [x.__setitem__(slice(a, a + len(c)), x[a:a + len(c)] + c * rng.uniform(.3, 1)) for a, c in ((rng.integers(0, n), click(f * rng.uniform(.7, 1.5), .012)) for _ in range(k))]; return x[:n]
S = {'whoosh': lambda: air(.55, 200, 5200, .42) * 1.1, 'swish': lambda: air(.28, 600, 7000, .4) * .7, 'thud': lambda: thud() * .9, 'pop': lambda: pop() * .55, 'tick': lambda: click(1250) * .8, 'tock': lambda: click(860) * .55,
     'cloth': lambda: air(1.0, 900, 6000, .6) * .7, 'stone': lambda: flt(rng.standard_normal(int(.7 * SR)), [60, 480], 'bandpass') * np.hanning(int(.7 * SR)) * 1.8, 'snap': lambda: np.pad(many(26, .4, 1500), (0, 9600)) * .5, 'wood': lambda: thud(150, .05, .2) * .7,
     'ring': lambda: air(1.7, 260, 2400, .2) * .6, 'stamp': lambda: thud(46, .3, .8) * 1.5 + np.pad(flt(rng.standard_normal(9600), 2500, 'lowpass') * env(9600, .001, .03), (0, int(.8 * SR) - 9600)) * 1.3}
def modes(fs, d, n, seed=0): t = np.arange(int(n * SR)) / SR; r = np.random.default_rng(seed); return sum(np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * np.exp(-t / (d * (900 / f) ** .5)) * r.uniform(.5, 1) for f in fs)
# struck brass is a handful of tones that are not in tune with each other; wheels are many small teeth
S.update({'clink': lambda: modes([1830, 2970, 4110, 5870, 7730], .11, .8, len(cues)) + np.pad(flt(rng.standard_normal(1200), 4000, 'highpass') * env(1200, .0003, .003) * 2, (0, int(.8 * SR) - 1200)), 'lock': lambda: np.pad(thud(120, .05, .3), (0, int(.7 * SR))) + modes([620, 1130, 1870, 2990], .16, 1.0, 5) * .5,
          'gears': lambda: many(34, 1.15, 2300) * np.hanning(int(1.15 * SR)), 'shimmer': lambda: air(1.6, 2500, 11000, .35), 'door': lambda: air(1.3, 90, 700, .7) + np.pad(thud(58, .12, .4), (int(.9 * SR), 0)) * .9, 'bolt': lambda: np.pad(many(5, .14, 700), (0, 4800)) + np.pad(thud(130, .04, .15), (4000, 0))[:int(.14 * SR) + 4800], 'boom': lambda: thud(34, .7, 2.2), 'riser': lambda: air(1.5, 120, 3400, .86)})
LV = {'clink': .16, 'lock': .4, 'gears': .13, 'shimmer': .07, 'door': .5, 'bolt': .4, 'boom': .5, 'riser': .16}
def slow(n, r=.4): k = int(n / SR * r) + 4; return np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.random(k))
BED = {'room': lambda n: flt(rng.standard_normal(n), [50, 260], 'bandpass') * (.6 + .4 * slow(n)), 'wind': lambda n: flt(rng.standard_normal(n), [120, 520], 'bandpass') * (.25 + slow(n)) + .35 * flt(rng.standard_normal(n), [600, 1700], 'bandpass') * slow(n, .7) ** 3, 'rain': lambda n: .5 * flt(rng.standard_normal(n), [1500, 9000], 'bandpass') + .4 * flt(rng.standard_normal(n), 500, 'lowpass'), 'space': lambda n: flt(rng.standard_normal(n), [28, 110], 'bandpass') * (.7 + .5 * slow(n, .3)), 'birds': lambda n: sum(np.pad(x, (a, max(0, n - a - len(x))))[:n] for a, x in ((int(rng.uniform(0, max(1, n - SR))), np.concatenate([np.r_[sweep(int(.07 * SR), f, f * rng.uniform(1.1, 1.4)) * np.hanning(int(.07 * SR)), np.zeros(int(.05 * SR))] for f in [rng.uniform(2700, 4300)] * rng.integers(2, 5)])) for _ in range(int(n / SR * .9) + 1)))}
mix = np.zeros((N, 2)); say = np.zeros(N)
for i, (t, k) in enumerate(cues):
    x = S[k](); a = max(0, int((t - (.2 if k == 'whoosh' else .1 if k == 'swish' else 0)) * SR)); x = x[:max(0, N - a)]; x = x / max(1e-9, np.abs(x).max()) * {'whoosh': .3, 'swish': .16, 'thud': .55, 'pop': .3, 'tick': .34, 'tock': .22, 'cloth': .2, 'stone': .34, 'snap': .22, 'wood': .4, 'ring': .22, 'stamp': .8, **LV}[k]
    p = .5 + .18 * (-1) ** i if k in ('swish', 'pop') else .5; mix[a:a + len(x)] += x[:, None] * [np.sqrt(2 * (1 - p)), np.sqrt(2 * p)]
for a, b, k, g in F['bed']:
    i, j = int(a * SR), min(N, int(b * SR)); m = j - i; f = min(int(.9 * SR), m // 3); w = np.ones(m); w[:f] = np.sin(np.linspace(0, np.pi / 2, f)); w[-f:] = np.cos(np.linspace(0, np.pi / 2, f))
    for c in (0, 1): x = BED[k](m); mix[i:j, c] += x / np.sqrt((x ** 2).mean() + 1e-12) * g * w
n = np.zeros(N)
for c in F['clips'] if takes != '-' else []:
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{takes}/{os.path.basename(c['file'])}", '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)[:int(c['dur'] * SR)].astype(float)
    v = x[np.abs(x) > .02]; x *= .15 / np.sqrt((v ** 2).mean()); f = int(.02 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); a = int(c['at'] * SR); x = x[:N - a]; n[a:a + len(x)] += flt(x, 70, 'highpass'); say[a:a + len(x)] = 1
mix = mix * (1 - .45 * np.convolve(say, np.ones(4800) / 4800, 'same'))[:, None] + n[:, None]
if F['verse']: t = np.arange(N) / SR; v = F['verse']; mix *= np.interp(t, [v['t0'] - .2, v['t0'], v['t1'] - .1, v['t1']], [1, 0, 0, 1])[:, None]
mix = np.tanh(mix * 1.15); raw = (mix * 32767).astype('<i2').tobytes(); af = 'loudnorm=I=-14:TP=-1.5:LRA=11' if F['clips'] and takes != '-' else 'volume=0dB'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, '-ar', str(SR), out], input=raw, check=True); print('sound', out, len(cues), 'cues, peak', round(float(np.abs(mix).max()), 2))
