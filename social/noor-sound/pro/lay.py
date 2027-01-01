"""Sam's ten approved sounds (dry, close, never a room) and the narrator, laid under a finished film. Runs only where the locked recordings are open (/tmp/box); the recordings themselves are never committed.
lay.py <film.mp4> <out.mp4> <cues.json: [[second, sound], ...]> [voice.wav] [quiet.json: [[from, to], ...] complete silence, for the Qur'an] [more.json]
more.json: {"bed": "<48 kHz stereo wav>", "bed_db": -27, "extra": "<48 kHz wav>", "recite": [["<mp3 of a real reciter>", second], ...]}; the bed sinks under the narrator and is gone during the quiet parts; only the recitation plays there."""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, fftconvolve, sosfiltfilt
S = 48000; film, out, cues = sys.argv[1:4]; voice = sys.argv[4] if len(sys.argv) > 4 else '-'; quiet = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else []; more = json.load(open(sys.argv[6])) if len(sys.argv) > 6 else {}
# sound: (start, length, fade in, fade out, low cut, high cut, level), exactly as in the clip Sam approved on 23 Dec 2026
P = dict(page=(0, .5, .01, .12, 110, 14000, -25), drip=(0, .14, .002, .05, 110, 12000, -27), air=(0, 1.2, .05, .35, 110, 9000, -31), colour=(0, .7, .015, .1, 110, 12000, -27), tick=(0, .13, .002, .08, 110, 11000, -28), cup=(2.18, .38, .005, .25, 110, 12000, -27), flutter=(1.15, 1.1, .15, .35, 120, 10000, -36), click=(0, .12, .002, .05, 110, 9000, -28), swirl=(0, 2.2, .12, .8, 110, 9000, -31), songbird=(1.45, 1.8, .12, .3, 300, 12000, -29))
def raw(p, *a): return np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, *a, '-f', 'f32le', '-ac', '2', '-ar', str(S), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def sound(k):
    s, d, fi, fo, lo, hi, lv = P[k]; a = raw(f'/tmp/box/{k}.flac')[int(s * S):int((s + d) * S)]; m = len(a); a = np.vstack([a, np.zeros((S // 10, 2))]); a = sosfiltfilt(butter(2, lo / (S / 2), 'high', output='sos'), a, axis=0, padlen=0); a = sosfiltfilt(butter(1, hi / (S / 2), 'low', output='sos'), a, axis=0, padlen=0)[:m]
    e = np.ones(m); i, o = int(fi * S), int(fo * S); e[:i] = np.sin(np.linspace(0, np.pi / 2, i)) ** 2; e[-o:] *= np.cos(np.linspace(0, np.pi / 2, o)) ** 2; a = a * e[:, None]; h = int(.02 * S); x = np.array([(a[j:j + h] ** 2).mean() for j in range(0, len(a) - h, h // 2)]); a *= 10 ** ((lv + 6 - 10 * np.log10(np.sort(x)[-6:].mean())) / 20)
    return 1.4 * a * min(1, 10 ** (-10 / 20) / np.abs(a).max())
secs = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', film], capture_output=True, text=True).stdout.strip().strip(',')); mix = np.zeros((int(secs * S), 2)); talk = np.zeros(len(mix)); C = json.load(open(cues))
if voice != '-': v = raw(voice)[:len(mix)]; mix[:len(v)] += v; talk[:len(v)] = fftconvolve(np.abs(v[:, 0]), np.ones(4800) / 4800, 'same') > .004
for t, k in C:
    a = sound(k); i = int(t * S); a = a[:max(0, len(mix) - i)]; busy = talk[i:i + len(a)].mean() if len(a) else 0; mix[i:i + len(a)] += a * (.62 if busy > .5 else 1)  # a little lower while somebody speaks
if more.get('bed'):
    b = raw(more['bed']); b = np.vstack([b, np.zeros((max(0, len(mix) - len(b)), 2))])[:len(mix)]; b *= 10 ** (more.get('bed_db', -25) / 20) / np.sqrt((b ** 2).mean() + 1e-12); w = int(.5 * S)
    d = fftconvolve(np.pad((fftconvolve((talk > .004).astype(float), np.ones(S), 'same') > .5).astype(float), w, 'edge'), np.hanning(2 * w + 1) / w, 'valid'); g = 10 ** (-6 * np.clip(d[:len(mix)], 0, 1) / 20); n = int(1.2 * S); g[:n] *= np.linspace(0, 1, n) ** .7; n = int(1.5 * S); g[-n:] *= np.linspace(1, 0, n); mix += b * g[:, None]
if more.get('extra'): v = raw(more['extra'])[:len(mix)]; mix[:len(v)] += v   # sounds of one story only (a knock, a whistle), already at their level
for a, b in quiet: n = int(.3 * S); i, j = int(a * S), int(b * S); g = np.ones(len(mix)); g[i:j] = 0; g[max(0, i - n):i] = np.linspace(1, 0, min(n, i)); g[j:j + n] = np.linspace(0, 1, len(g[j:j + n])); mix *= g[:, None]
for p, t in more.get('recite', []): v = raw(p); v *= 10 ** (-19.5 / 20) / np.sqrt((v[np.abs(v).max(1) > .02] ** 2).mean()); i = int(t * S); v = v[:len(mix) - i]; mix[i:i + len(v)] += v
f = int(.25 * S); mix[-f:] *= np.linspace(1, 0, f)[:, None]; print('peak', round(20 * np.log10(np.abs(mix).max() + 1e-9), 1), 'dB,', len(C), 'sounds,', len({k for _, k in C}), 'different')
af = f"loudnorm=I=-15:TP={os.environ.get('TP', '-1.5')}:LRA=9" if voice != '-' else 'anull'
subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', film, '-f', 'f32le', '-ac', '2', '-ar', str(S), '-i', '-', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', af, '-ar', '48000', '-c:a', 'aac', '-b:a', os.environ.get('BR', '192k'), '-shortest', '-movflags', '+faststart', out], input=mix.astype(np.float32).tobytes(), check=True)
