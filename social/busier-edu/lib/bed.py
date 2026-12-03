"""Busier shorts: a quiet music bed made in code (no samples, no licence). numpy + ffmpeg only.
usage: python3 bed.py <out.wav> <seconds> <mood: bright|night|warm>"""
import sys, numpy as np, wave
out, dur, mood = sys.argv[1], float(sys.argv[2]), sys.argv[3]
SR = 48000; n = int(SR * dur); t = np.arange(n) / SR
rng = np.random.default_rng(7)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
PROG = {
  'bright': [[48, 55, 62, 64, 71], [45, 52, 60, 64, 67], [41, 48, 57, 64, 67], [43, 50, 59, 62, 69]],   # Cmaj9 Am9 Fmaj9 G6/9
  'night':  [[45, 52, 59, 60, 64], [41, 48, 55, 60, 64], [48, 55, 59, 62, 67], [43, 50, 57, 59, 62]],   # Am(add9) Fmaj7 Cmaj7 G
  'warm':   [[50, 57, 64, 65, 69], [46, 53, 62, 65, 69], [43, 50, 58, 62, 65], [45, 52, 61, 64, 69]],
}[mood]
bpm = 92; bar = 4 * 60 / bpm
pad = np.zeros(n); bass = np.zeros(n)
for k in range(int(dur / bar) + 2):
    st, en = int(k * bar * SR), int((k + 1) * bar * SR + 0.6 * SR)
    st = min(st, n); en = min(en, n)
    if st >= n: break
    tt = t[st:en] - k * bar
    env = np.minimum(1, tt / 0.9) * np.exp(-np.maximum(0, tt - bar) * 3.0)
    ch = PROG[k % 4]
    for i, m in enumerate(ch[1:]):
        for d in (-0.07, 0.0, 0.07):
            f = hz(m + d * 0.12)
            pad[st:en] += env * (np.sin(2 * np.pi * f * tt + i) + 0.35 * np.sin(4 * np.pi * f * tt) + 0.12 * np.sin(6 * np.pi * f * tt)) * 0.08
    fb = hz(ch[0] - 12)
    for beat in (0, 2.5):
        s0 = int(st + beat * 60 / bpm * SR); s1 = min(n, s0 + int(1.4 * SR))
        if s0 >= n: continue
        tb = t[s0:s1] - t[s0]
        bass[s0:s1] += np.sin(2 * np.pi * fb * tb) * np.exp(-tb * 2.2) * np.minimum(1, tb / 0.01) * 0.5
# soft pluck arpeggio, eighth notes, quiet
arp = np.zeros(n); step = 60 / bpm / 2
for j in range(int(dur / step)):
    k = int(j * step / bar); ch = PROG[k % 4]; m = ch[1:][[0, 2, 1, 3, 2, 4 if len(ch) > 5 else 3, 1, 2][j % 8] % 4] + 12
    s0 = int(j * step * SR); s1 = min(n, s0 + int(0.9 * SR)); tb = t[s0:s1] - t[s0]
    arp[s0:s1] += np.sin(2 * np.pi * hz(m) * tb) * np.exp(-tb * 5) * np.minimum(1, tb / 0.004) * (0.10 if j % 2 == 0 else 0.06)
# shaker ticks
tick = np.zeros(n)
for j in range(int(dur / step)):
    s0 = int(j * step * SR); s1 = min(n, s0 + int(0.06 * SR)); L = s1 - s0
    nz = rng.standard_normal(L); nz = nz - np.convolve(nz, np.ones(4) / 4, 'same')
    tick[s0:s1] += nz * np.exp(-np.arange(L) / SR * 60) * (0.035 if j % 2 else 0.02)
intro = np.minimum(1, t / 1.2)
mix = (pad * 0.9 + bass * 0.55 + arp * (np.minimum(1, np.maximum(0, (t - 1.0) / 2.0))) + tick * np.minimum(1, np.maximum(0, (t - 3) / 2))) * intro
# simple stereo: arp panned by a slow LFO, short room via two delays
pan = 0.5 + 0.3 * np.sin(2 * np.pi * 0.11 * t)
L = mix + 0.18 * np.roll(mix, int(0.031 * SR)) + 0.12 * np.roll(mix, int(0.067 * SR)) + arp * (pan - 0.5) * 0.6
R = mix + 0.18 * np.roll(mix, int(0.043 * SR)) + 0.12 * np.roll(mix, int(0.079 * SR)) - arp * (pan - 0.5) * 0.6
fade = np.clip((dur - t) / 1.6, 0, 1)
st = np.stack([L * fade, R * fade], 1); st = st / np.max(np.abs(st)) * 0.7
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('wrote', out)
