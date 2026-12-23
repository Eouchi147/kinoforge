"""Quiet, real sound for a film: recorded paper, wood, stone, cloth and metal (all CC0 or public domain, see lib/log.txt), few of them, soft, and all standing in the same small warm room.
Usage: mix.py <plan.json> <dur> <out.wav> [verse t0 t1]. plan.json: {"bed": level dB or null, "wind": bool, "cues": [[t, name, dB offset]]}; t is when the sound is felt, its loudest moment."""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
SR = 48000; L = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'); P = json.load(open(sys.argv[1])); D = float(sys.argv[2]); N = int(D * SR); rng = np.random.default_rng(7)
R, W, M = '80-cc0-rpg-sfx/', '100-cc0-metal-and-wood-sfx/', '100-cc0-sfx-2/sfx100v2_'
# name: (file, from, to seconds, lowest Hz, highest Hz, loudness dB, room)
LIB = {'page': (R + 'book_01.ogg', 0, 0, 180, 3600, -33, .5), 'page2': (R + 'book_02.ogg', 0, 0, 180, 3400, -33, .5), 'page3': (R + 'book_04.ogg', 0, 0, 180, 3400, -33, .5), 'paper': ('100-cc0-sfx/paper_02.ogg', 0, 0, 160, 3200, -35, .5), 'cloth': ('100-cc0-sfx/paper_01.ogg', 0, 0, 120, 1900, -34, .6),
       'tick': ('clock-1.ogg', None, .22, 200, 3000, -33, .35), 'wood': (W + 'wood_misc_06.ogg', 0, 0, 90, 2200, -32, .5), 'tap': (R + 'item_wood_02.ogg', 0, 0, 120, 2400, -34, .5), 'stone': (R + 'stones_02.ogg', 0, 0, 90, 1900, -34, .6), 'seal': (W + 'wood_close_02.ogg', 0, 0, 45, 1700, -27, .7), 'low': (M + 'wood_hit_01.ogg', 0, 0, 40, 500, -28, .8),
       'brass': (R + 'metal_02.ogg', 0, 0, 500, 5200, -40, .9), 'brass2': (W + 'keys_02.ogg', 0, 0, 300, 4200, -39, .9), 'works': (W + 'lock_open_01.ogg', 0, 0, 200, 3600, -36, .7), 'seat': (W + 'wood_close_01.ogg', 0, 0, 70, 1800, -31, .8), 'latch': (R + 'lock_02.ogg', 0, 0, 200, 3400, -36, .7)}
def bp(x, a, b, o=2): return sosfiltfilt(butter(o, [a, b], 'bandpass', fs=SR, output='sos'), x, axis=0)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{L}/{f}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
n = int(.9 * SR); t = np.arange(n) / SR; ir = np.stack([bp(rng.standard_normal(n), 150, 3500) * np.exp(-t / .16) * np.minimum(1, t / .008) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry, wet = np.zeros((N + SR, 2)), np.zeros((N + SR, 2)); C = {}
def get(k):
    if k in C: return C[k]
    f, a, b, lo, hi, db, room = LIB[k]; x = load(f)
    if a is None: e = np.abs(x); i = int(np.argmax(e[SR:4 * SR])) + SR; x = x[i - int(.012 * SR):i + int(b * SR)]  # one clean tick of the clock
    x = bp(np.pad(x, 2400), lo, hi); e = np.convolve(x ** 2, np.ones(4800) / 4800, 'same'); x *= 10 ** (db / 20) / np.sqrt(e.max()); f = 960; x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); C[k] = (x, int(np.argmax(e)), room); return C[k]
for i, (at, k, *g) in enumerate(P['cues']):
    x, pk, room = get(k); x = x * 10 ** ((g[0] if g else 0) / 20); a = int(at * SR) - pk; x = x[max(0, -a):]; a = max(0, a); x = x[:N + SR - a]; p = .5 + .10 * (-1) ** i; s = x[:, None] * [np.sqrt(2 * (1 - p)), np.sqrt(2 * p)]; dry[a:a + len(x)] += s; wet[a:a + len(x)] += s * room
mix = dry + np.stack([fftconvolve(wet[:, c], ir[:, c])[:N + SR] for c in (0, 1)], 1); mix = mix[:N]
slow = lambda r: np.interp(np.linspace(0, D * r, N), np.arange(int(D * r) + 3), rng.random(int(D * r) + 3))
if P.get('bed') is not None:
    for c in (0, 1): b = bp(rng.standard_normal(N), 60, 320, 1) * (.8 + .2 * slow(.3)); mix[:, c] += b / b.std() * 10 ** (P['bed'] / 20)
if P.get('wind') is not None:
    g = slow(.35)
    for c in (0, 1): b = bp(rng.standard_normal(N), 90, 420, 1) * (.35 + g) + .28 * bp(rng.standard_normal(N), 420, 1100, 1) * (.75 * g + .25 * slow(.8)) ** 2; mix[:, c] += b / b.std() * 10 ** (P['wind'] / 20)
q = np.arange(N) / SR
if len(sys.argv) > 5: a, b = map(float, sys.argv[4:6]); mix *= np.interp(q, [a - 1, a, b, b + .8], [1, 0, 0, 1])[:, None]
mix *= np.interp(q, [0, .25, D - .7, D], [0, 1, 1, 0])[:, None]; print('peak dB', round(20 * np.log10(np.abs(mix).max()), 1), 'rms dB', round(20 * np.log10(mix.std()), 1), len(P['cues']), 'sounds')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=(np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes(), check=True)
