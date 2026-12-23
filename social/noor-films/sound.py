"""The sound of a film: narration, natural sound and wordless human voices. No instruments. Silence around the Qur'an.
Usage: python3 sound.py <timeline.json> <takes dir> <out.wav>. Every sound is made here from noise and from the narrators' own vowels."""
import json, subprocess, sys, glob, os
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR = 48000; F = json.load(open(sys.argv[1])); takes, out = sys.argv[2:4]; N = int(F['dur'] * SR); rng = np.random.default_rng(7)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
def band(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'bandpass', fs=SR, output='sos'), x, axis=0)
def low(x, a): return sosfilt(butter(2, a, fs=SR, output='sos'), x, axis=0)
def lfo(n, rate, lo, hi):
    k = max(4, int(n / SR * rate) + 4); y = np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.random(k)); y = np.convolve(y, np.ones(4801) / 4801, 'same'); return lo + (hi - lo) * y
def noise(n): return rng.standard_normal((n, 2))
def wind(n, bright=1.): return band(noise(n), 90, 420 * bright) * lfo(n, .35, .25, 1.)[:, None] * 1.5 + band(noise(n), 500, 1400 * bright) * (lfo(n, .5, 0, 1.) ** 3)[:, None] * .35
def water(n): return band(noise(n), 250, 2600) * (lfo(n, .45, .1, 1.) ** 2)[:, None] * .7 + low(noise(n), 240) * lfo(n, .3, .2, .8)[:, None]
def rain(n): return band(noise(n), 1500, 9000) * .32 + low(noise(n), 500) * .25
def fire(n):
    x = low(noise(n), 300) * .5; k = rng.integers(0, n - 3000, int(n / SR * 9)); e = np.exp(-np.arange(1500) / 90)
    for i in k: x[i:i + 1500] += (rng.standard_normal((1500, 1)) * e[:, None] * rng.random() ** 3 * 2.6) * [rng.random(), rng.random()]
    return band(x, 60, 7000)
def birds(n):
    x = np.zeros((n, 2))
    for _ in range(int(n / SR * .5) + 1):
        i = rng.integers(0, max(1, n - SR)); f0 = rng.uniform(2600, 4200); pan = rng.random()
        for q in range(rng.integers(2, 5)):
            m = int(SR * .07); tt = np.arange(m) / SR; s = np.sin(2 * np.pi * (f0 * tt + 9000 * tt ** 2 * rng.choice([-1, 1]))) * np.hanning(m) * .16; a = i + int(q * SR * .12)
            if a + m < n: x[a:a + m] += s[:, None] * [1 - pan, pan]
    return x
def crowd(n):
    fs = sorted([f for f in glob.glob(takes + '/*.mp3') if os.path.getsize(f) > 4000])[:14]; x = np.zeros((n, 2))
    for f in fs:
        v = load(f)[::-1]; v = np.tile(v, int(np.ceil((n + SR * 4) / len(v)))); o = rng.integers(0, SR * 3); p = rng.random(); x += v[o:o + n, None] * [1 - p, p]
    return band(x, 200, 1300) * .5
AMB = {'still': lambda n: wind(n) * .5, 'stars': lambda n: wind(n) * .8, 'lamp': lambda n: fire(n) * .55 + wind(n) * .35, 'dusty': lambda n: wind(n, 1.6) * .8 + crowd(n) * .5, 'sea': water, 'cold': lambda n: wind(n, .8) * .9, 'rain': rain, 'fire': fire, 'light': lambda n: wind(n, 2.4) * .3, 'sun': lambda n: wind(n) * .3 + birds(n)}
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
amb = np.zeros((N, 2)); X = int(.9 * SR)
for s in F['scenes']:
    a, b = max(0, int(s['t0'] * SR) - X // 2), min(N, int(s['t1'] * SR) + X // 2)
    if b - a < 2 * X: continue
    x = AMB[s['fx']](b - a); x *= .032 / rms(x); w = np.ones(b - a); w[:X] = np.sin(np.linspace(0, np.pi / 2, X)); w[-X:] = np.cos(np.linspace(0, np.pi / 2, X)); amb[a:b] += x * w[:, None]
# wordless voices: a held vowel, spread out in time and sung in a slow chord
def vowel():
    best = None
    for f in sorted([f for f in glob.glob(takes + '/*.mp3') if os.path.getsize(f) > 4000])[:40]:
        x = load(f); h = 960; m = int(.16 * SR)
        for i in range(0, len(x) - m, h * 2):
            y = x[i:i + m]; e = rms(y)
            if e < .05: continue
            y = y - y.mean(); c = np.correlate(y[:4096], y[:4096], 'full')[4095:]; k = 160 + np.argmax(c[160:700]); p = c[k] / c[0]; st = 1 - abs(rms(y[:m // 2]) - rms(y[m // 2:])) / e; q = p * st
            if best is None or q > best[0]: best = (q, y, SR / k)
    print('vowel', round(best[0], 3), round(best[2], 1), 'Hz'); return best[1], best[2]
V, f0 = vowel()
def sing(freq, n):
    r = f0 / freq; v = np.interp(np.arange(0, len(V) - 1, 1 / r), np.arange(len(V)), V); W = 16384; v = np.tile(np.concatenate([v, v[::-1]]), int(np.ceil(W * 2 / len(v) / 2)) + 1); H = W // 4; o = np.zeros(n + W); win = np.hanning(W)
    for i in range(0, n, H):
        j = rng.integers(0, len(v) - W); S = np.fft.rfft(v[j:j + W] * win); o[i:i + W] += np.fft.irfft(np.abs(S) * np.exp(1j * rng.uniform(0, 2 * np.pi, len(S)))) * win
    return o[:n]
base = {'cave': 98., 'myth': 110., 'culture': 92.5, 'angels': 123.5, 'kalima': 103.8, 'real': 98., 'asked': 116.5, 'names': 110., 'days': 82.4}.get(F['layout'], 98.); pad = np.zeros((N, 2)); seg = int(8 * SR)
chords = {'culture': [[1, 1.5, 2, 2.4], [.9, 1.35, 1.8, 2.4]]}.get(F['layout'], [[1, 1.5, 2, 3], [1, 1.5, 2.25, 3], [.889, 1.333, 2, 2.667]])
for c, a in enumerate(range(0, N, seg - 2 * SR)):
    n = min(seg, N - a)
    if n < SR * 3: break
    w = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (2 * SR)); w = np.sin(w * np.pi / 2)
    for q, k in enumerate(chords[c % len(chords)]):
        for ch in (0, 1): pad[a:a + n, ch] += sing(base * k * (1 + rng.normal(0, .0025)), n) * w * [1, .8, .7, .35][q]
ir = rng.standard_normal((int(3.2 * SR), 2)) * np.exp(-np.arange(int(3.2 * SR)) / SR / .75)[:, None]; ir = low(ir, 5200); ir /= np.sqrt((ir ** 2).sum(0))
rev = lambda x: np.stack([fftconvolve(x[:, i], ir[:, i])[:N] for i in (0, 1)], 1)
pad = low(rev(pad) * .75 + pad * .25, 2600); pad *= .034 / rms(pad)
g = np.interp(np.arange(N) / SR, [0, 1.5, max(2, F['end'] - 6), F['end'] - .5, F['dur'] - 1.6, F['dur'] - .1], [0, .55, .75, 1.5, 1.2, 0]); pad *= g[:, None]
nar = np.zeros((N, 2)); act = np.zeros(N)
for c in F['clips']:
    x = load(f"{takes}/{os.path.basename(c['file'])}")[:int(c['dur'] * SR)]; k = int(.02 * SR); x[:k] *= np.linspace(0, 1, k); k = min(len(x), int(.18 * SR)); x[-k:] *= np.linspace(1, 0, k)
    v = x[np.abs(x) > .02]; x *= .13 / (rms(v) if len(v) else 1); a = int(c['at'] * SR); x = x[:N - a]; nar[a:a + len(x)] += x[:, None]; act[a:a + len(x)] = 1
nar = sosfilt(butter(2, 70, 'highpass', fs=SR, output='sos'), nar, axis=0); wet = {'cave': .16, 'angels': .16, 'kalima': .12, 'names': .14, 'days': .14}.get(F['layout'], .05); nar = nar + rev(nar) * wet
duck = 1 - .5 * np.convolve(act, np.ones(SR // 3) / (SR // 3), 'same'); bed = (amb + pad) * duck[:, None]
q = np.ones(N); t = np.arange(N) / SR
if F['verse']: v = F['verse']; q = np.interp(t, [v['t0'] - .9, v['t0'] + .1, v['t1'] - .6, v['t1'] + .5], [1, 0, 0, 1])
if F['layout'] == 'culture': q *= np.interp(t, [F['warm'] - 1.2, F['warm'] - .4, F['warm'] + .6], [1, .15, 1])
mix = nar * 1. + bed * q[:, None]; mix[-SR // 10:] *= np.linspace(1, 0, SR // 10)[:, None]; mix = np.tanh(mix * 1.1) / 1.1
# one steady gain to -14 LUFS (a moving one would lift the wind between sentences), then a true limiter
import re
mix = mix / max(1, np.abs(mix).max()); raw = (mix * 32767).astype('<i2').tobytes(); I = ['ffmpeg', '-nostats', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-']
m = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run([*I, '-af', 'ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode())[-1])
subprocess.run([*I, '-v', 'error', '-af', f'volume={-14 - m:.2f}dB,alimiter=limit=0.87:attack=3:release=80:level=false', out], input=raw, check=True); print('sound', out, round(N / SR, 1), 's, was', m, 'LUFS')
