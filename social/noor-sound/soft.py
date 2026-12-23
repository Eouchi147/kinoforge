"""Four families of soft sounds for a film: air, water, glow, silk. No hard starts, no rumble, nothing square: every sound swells in, has a rounded top, and fades into the same smooth, wide room.
Usage: soft.py <family> <events.json> <dur> <out.wav> [verse t0 t1]. events: [[t, "tick"|"move"|"show"|"lift"|"reveal", strength]]"""
import json, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
SR = 48000; rng = np.random.default_rng(11)
def bp(x, a, b, o=2): return sosfiltfilt(butter(o, [a, b], 'bandpass', fs=SR, output='sos'), x, axis=0)
def T(d): return np.arange(int(d * SR)) / SR
def swell(t, pk, d, a=2.2, b=2.6): u = np.where(t < pk, t / pk, 1 - (t - pk) / (d - pk)); return np.sin(np.clip(u, 0, 1) * np.pi / 2) ** np.where(t < pk, a, b)
def breeze(d, pk, f0, f1, f2, wide=.55):  # moving air: noise whose colour glides from f0 up to f1 and back to f2, drawn frame by frame so it has no edges
    n = int(d * SR); H, F = 512, 2048; k = n // H + 6; w = np.hanning(F); fr = np.fft.rfftfreq(F, 1 / SR) + 1; out = np.zeros((k * H + F, 2))
    for i in range(k):
        t = i * H / SR; c = np.exp(np.interp(t, [0, pk, d], np.log([f0, f1, f2]))); g = np.exp(-.5 * (np.log(fr / c) / wide) ** 2) / np.sqrt(c) * 60
        for ch in (0, 1): out[i * H:i * H + F, ch] += np.fft.irfft(g * (rng.standard_normal(len(fr)) + 1j * rng.standard_normal(len(fr)))) * w
    y = out[F // 2:F // 2 + n]; return y / np.abs(y).max() * swell(T(d)[:n], pk, d)[:, None]
def glow(f, d=1.4, a=.018, parts=((1, 1, 1), (2.001, .16, .55), (3.003, .035, .3)), warm=.0016):  # a rounded, warm tone, slightly different in each ear
    t = T(d); y = np.zeros((len(t), 2))
    for m, g, q in parts:
        for ch, s in ((0, -1), (1, 1)): y[:, ch] += g * np.sin(2 * np.pi * f * m * (1 + s * warm * .5) * t + s * .3) * np.exp(-t / (.30 * q * d))
    return y * (np.sin(np.clip(t / a, 0, 1) * np.pi / 2) ** 2 * np.clip((d - t) / .15, 0, 1))[:, None]
def drop(f, d=.5, rise=.35, tau=.055, a=.006):  # a water drop: a small bubble that rings and rises as it closes
    t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + rise * (1 - np.exp(-t / .05)))) / SR; y = np.sin(ph) * np.exp(-t / tau) * np.sin(np.clip(t / a, 0, 1) * np.pi / 2) ** 2; return np.stack([y, np.roll(y, 14)], 1)
def lay(*xs):  # (delay, gain, sound)
    n = max(int(a * SR) + len(x) for a, g, x in xs); y = np.zeros((n, 2))
    for a, g, x in xs: i = int(a * SR); y[i:i + len(x)] += g * x
    return y
n_ = int(2.2 * SR); t_ = np.arange(n_) / SR; IR = np.stack([bp(rng.standard_normal(n_), 260, 5200) * (1 - np.exp(-t_ / .018)) * np.exp(-t_ / .42) for _ in (0, 1)], 1); IR /= np.sqrt((IR ** 2).sum(0))
# each: (sound, room, seconds from its start to the moment it lands)
FAM = {
 'air': {'tick': lambda: (breeze(.34, .10, 700, 1500, 900, .45) * .5, .5, .10), 'move': lambda: (breeze(1.25, .5, 320, 1500, 420) * .8, .45, .5), 'show': lambda: (breeze(.5, .16, 800, 2200, 1200, .5) * .36, .5, .14), 'lift': lambda: (breeze(1.3, .55, 420, 1900, 900) * .5, .5, .5), 'reveal': lambda: (lay((0, .75, breeze(1.0, .8, 300, 1700, 1500)), (.72, .55, breeze(1.8, .12, 1500, 900, 320))), .7, .78)},
 'water': {'tick': lambda: (drop(620) * .5, .55, .01), 'move': lambda: (lay((0, .42, breeze(1.1, .45, 380, 1300, 500)), (.36, .22, drop(880)), (.5, .15, drop(1240))), .55, .42), 'show': lambda: (lay((0, .34, drop(930, tau=.045)), (.085, .2, drop(1320, tau=.04))), .6, .02), 'lift': lambda: (lay((0, .2, drop(560)), (.11, .22, drop(740)), (.22, .22, drop(980)), (.33, .16, drop(1300))), .6, .1), 'reveal': lambda: (lay((0, .5, drop(392, .8, .3, .12)), (.09, .34, drop(588, .8, .3, .10)), (.18, .26, drop(784, .8, .3, .09)), (0, .22, breeze(1.6, .3, 500, 1300, 420))), .8, .05)},
 'glow': {'tick': lambda: (glow(523.3, .7, .010) * .30, .5, .02), 'move': lambda: (lay((0, .34, breeze(1.1, .45, 360, 1300, 500)), (.38, .16, glow(392, 1.5, .06))), .6, .42), 'show': lambda: (glow(784, .9, .012) * .20, .6, .02), 'lift': lambda: (lay((0, .15, glow(523.3, 1.2, .03)), (.12, .15, glow(659.3, 1.2, .03)), (.24, .14, glow(784, 1.3, .03))), .6, .1), 'reveal': lambda: (lay((0, .24, glow(392, 2.4, .03)), (.03, .20, glow(587.3, 2.4, .035)), (.06, .16, glow(784, 2.4, .04)), (.09, .09, glow(1174.7, 2.2, .05))), .8, .06)},
 'silk': {'tick': lambda: (lay((0, .20, glow(1046.5, .35, .006, warm=.003)), (0, .16, breeze(.22, .05, 1400, 2400, 1600, .4))), .35, .015), 'move': lambda: (lay((0, .5, breeze(.85, .34, 700, 2600, 900, .5)), (.05, .3, breeze(1.0, .42, 260, 800, 300, .5))), .35, .36), 'show': lambda: (breeze(.30, .07, 1300, 2800, 1700, .4) * .30, .4, .06), 'lift': lambda: (breeze(.95, .5, 600, 2400, 1700, .5) * .42, .4, .45), 'reveal': lambda: (lay((0, .40, breeze(.7, .52, 500, 2600, 2200, .5)), (.5, .22, glow(440, 1.9, .02)), (.5, .13, glow(659.3, 1.9, .025)), (.5, .3, breeze(1.4, .1, 1400, 900, 400, .5))), .6, .52)}}
if __name__ == '__main__':
    fam, ev, D, out = sys.argv[1], json.load(open(sys.argv[2])), float(sys.argv[3]), sys.argv[4]; N = int(D * SR); dry, wet = np.zeros((N + 3 * SR, 2)), np.zeros((N + 3 * SR, 2))
    for i, (t, k, *g) in enumerate(ev):
        y, room, land = FAM[fam][k](); y = bp(y, 170, 7000, 1) * (g[0] if g else 1); a = int((t - land) * SR); y = y[max(0, -a):]; a = max(0, a); y = y[:len(dry) - a]; dry[a:a + len(y)] += y; wet[a:a + len(y)] += y * room
    m = dry + np.stack([fftconvolve(wet[:, c], IR[:, c])[:len(dry)] for c in (0, 1)], 1) * .8; m = m[:N]; q = np.arange(N) / SR; m *= np.interp(q, [0, .05, D - .6, D], [0, 1, 1, 0])[:, None]; m *= .32 / np.abs(m).max()
    if len(sys.argv) > 6: a, b = map(float, sys.argv[5:7]); m *= np.interp(q, [a - 1.2, a - .1, b, b + .3], [1, 0, 0, 1])[:, None]  # silence around the verse
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', out], input=(m * 32767).astype('<i2').tobytes(), check=True); X = np.abs(np.fft.rfft(m.mean(1))) ** 2; f = np.fft.rfftfreq(N, 1 / SR); c = np.cumsum(X) / X.sum(); print(fam, 'peak .32, half the energy below', int(f[np.searchsorted(c, .5)]), 'Hz, below 200 Hz:', round(float(c[np.searchsorted(f, 200)]) * 100, 1), '%')
