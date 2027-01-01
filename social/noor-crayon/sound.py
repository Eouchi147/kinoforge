"""The sound of a story film: the boy's reading, a few dry sounds, a soft background that follows the story.   sound.py <film> <picture.mp4> <out.mp4>
films/<film>-sound.json: {"cues": [[second, one of the ten approved sounds]], "extra": [[second, name, dB]], "bed": [[from second, tune of strings]]}
extra = sounds only this story needs, made from the free (CC0) library or by hand: knock, thump, crack, whistle. All dry, no room."""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, resample_poly, sosfiltfilt
HERE = os.path.dirname(os.path.abspath(__file__)); S = 48000; LIB = HERE + '/../noor-sound/lib/'; STORY = os.environ.get('STORY', '/home/user/build/story')
def raw(p, ch=1): return np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', str(ch), '-ar', str(S), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).astype(np.float64)
def band(a, lo, hi): a = np.concatenate([a, np.zeros(2400)]); a = sosfiltfilt(butter(2, lo / (S / 2), 'high', output='sos'), a); return sosfiltfilt(butter(1, hi / (S / 2), 'low', output='sos'), a)
def take(f, secs, lo, hi, up=1.):
    a = band(raw(LIB + f)[:, 0], lo, hi); h = np.abs(a); i = max(0, int(np.argmax(h > .12 * h.max())) - 200); a = a[i:i + int(secs * S)]
    if up != 1: a = resample_poly(a, 100, int(100 * up))
    n = int(.03 * S); a[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2; a[:60] *= np.linspace(0, 1, 60); return a
def whistle(secs=.62):
    """a toy whistle with its little ball, blown by a small boy: a wavering tone and some breath"""
    r = np.random.default_rng(4); n = int(secs * S); t = np.arange(n) / S; tr = .5 + .5 * np.sin(2 * np.pi * (27 + 5 * t) * t); f = 2250 + 190 * np.minimum(1, t / .07) - 260 * np.clip((t - secs + .14) / .14, 0, 1) + 70 * (tr - .5); ph = 2 * np.pi * np.cumsum(f) / S
    b = sosfiltfilt(butter(2, [1700 / (S / 2), 3600 / (S / 2)], 'band', output='sos'), r.normal(size=n)); a = (np.sin(ph) + .12 * np.sin(2 * ph)) * (.42 + .58 * tr) + .5 * b; e = np.minimum(1, t / .035) * np.clip((secs - t) / .12, 0, 1) ** .8; return a * e
def crunch(secs=.34, seed=5, lo=900):
    """a bite into something crisp: many small cracks close together, one big one first"""
    r = np.random.default_rng(seed); n = int(secs * S); a = np.zeros(n + 2400); t = 0.
    while t < secs * .9:
        m = int(S * r.uniform(.002, .009)); g = r.normal(size=m) * np.exp(-np.arange(m) / m * 5); i = int(t * S); a[i:i + m] += g * (1.5 if t < .02 else r.uniform(.15, .9)) * (1 - t / secs) ** .7; t += r.exponential(.0075) + (.035 if r.random() < .06 else 0)
    return sosfiltfilt(butter(1, [lo / (S / 2), 6200 / (S / 2)], 'band', output='sos'), a)
def page(i):
    """the approved sound of a page, each turn a little different"""
    a = band(raw('/tmp/box/page.flac')[:, 0], 110, 14000)[:int(.62 * S)]; u = (1., 1.07, .95, 1.03, .9, 1.11, .98)[i % 7]; a = resample_poly(a, 100, int(100 * u)); n = int(.14 * S); a[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2; a[:400] *= np.linspace(0, 1, 400); return a
MAKE = {'coins': lambda i: take('80-cc0-rpg-sfx/item_coins_0%d.ogg' % (4, 2, 1, 3)[i % 4], (1.5, .6, .4, .45)[i % 4], 400, 7500), 'splash': lambda i: take('100-cc0-sfx/splash_0%d.ogg' % (1, 2)[i % 2], .6, 90, 5200), 'chisel': lambda i: take('100-cc0-metal-and-wood-sfx/wood_hammer_0%d.ogg' % (1, 2)[i % 2], .2, 120, 3600, (1., 1.05, .96, 1.02)[i % 4]), 'split': lambda i: take('100-cc0-metal-and-wood-sfx/wood_breaking_01.ogg', .36, 110, 5200), 'crunch': lambda i: crunch(.34, 5 + i), 'bite': lambda i: crunch(.15, 30 + i, 1300), 'plop': lambda i: take('100-cc0-sfx/plop_0%d.ogg' % (1, 2)[i % 2], .22, 120, 4500), 'dish': lambda i: take('100-cc0-sfx/dishes_0%d.ogg' % (1, 2)[i % 2], .3, 300, 7000), 'bowl': lambda i: take('bowl-1.ogg', .4, 200, 6000), 'creak': lambda i: take('100-cc0-metal-and-wood-sfx/wood_squeak_01.ogg', .5, 200, 5000), 'door': lambda i: take('100-cc0-sfx/door_close_01.ogg', .3, 80, 3500), 'page': page, 'whistle2': lambda i: whistle(.4), 'knock': lambda i: take('100-cc0-metal-and-wood-sfx/wood_hit_07.ogg', .2, 130, 3800, (1., 1.05)[i % 2]), 'knock2': lambda i: take('100-cc0-metal-and-wood-sfx/wood_hit_08.ogg', .24, 90, 3200, (1., 1.05)[i % 2]), 'thump': lambda i: take('100-cc0-sfx-2/sfx100v2_wood_hit_02.ogg', .24, 60, 1100), 'land': lambda i: take('100-cc0-metal-and-wood-sfx/wood_hit_09.ogg', .2, 60, 1600), 'crack': lambda i: take('100-cc0-metal-and-wood-sfx/wood_cracking_0%d.ogg' % (1, 4, 2)[i % 3], .11, 250, 5200, (1., .9, 1.08)[i % 3]), 'whistle': lambda i: whistle()}
def main(film, pic, out):
    d = json.load(open(f'{HERE}/films/{film}-sound.json')); book = json.load(open(f'{HERE}/films/{film}-sound.json')).get('book', 'mother'); W = f'{STORY}/{book}'; T = json.load(open(f'{W}/{film}.json'))['end']; X = np.zeros(int((T + 1) * S)); count = {}
    for t, n, db in d['extra']:
        i = count[n] = count.get(n, -1) + 1; a = MAKE[n](i); h = int(.02 * S); m = max((a[j:j + h] ** 2).mean() for j in range(0, max(1, len(a) - h), h // 2)); a = a * 10 ** (db / 20) / np.sqrt(m); j = int(t * S); X[j:j + len(a)] += a
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(S), '-ac', '1', '-i', '-', f'{W}/{film}-extra.wav'], input=X.tobytes(), check=True)
    B = np.zeros((int((T + 1) * S), 2)); E = d['bed'] + [[T + 1, 0]]; x = 1.6   # one tune gives way to the next
    for k, (a, tune) in enumerate(d['bed']):
        if not tune: continue   # silence
        b = E[k + 1][0]; f = f'{W}/{film}-bed{k}.wav'; secs = b - a + 2 * x; os.path.exists(f'{f}.{tune}.{secs:.1f}') or (subprocess.run([sys.executable, 'bed.py', 'strings', str(round(secs + .6, 1)), str(tune), f], cwd='/tmp/bg', check=True, stdout=subprocess.DEVNULL), open(f'{f}.{tune}.{secs:.1f}', 'w').close())
        q = raw(f, 2)[:int(secs * S)]; n = int(2 * x * S); q[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None]; q[-n:] *= np.cos(np.linspace(0, np.pi / 2, n))[:, None]; i = int((a - x) * S); q = q[max(0, -i):]; i = max(0, i); q = q[:len(B) - i]; B[i:i + len(q)] += q
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(S), '-ac', '2', '-i', '-', f'{W}/{film}-bed.wav'], input=B.tobytes(), check=True)
    json.dump(d['cues'], open(f'{W}/{film}-cues.json', 'w')); json.dump([], open(f'{W}/{film}-quiet.json', 'w')); json.dump({'bed': f'{W}/{film}-bed.wav', 'bed_db': d.get('bed_db', -25), 'extra': f'{W}/{film}-extra.wav'}, open(f'{W}/{film}-more.json', 'w'))
    subprocess.run([sys.executable, f'{HERE}/../noor-sound/pro/lay.py', pic, out, f'{W}/{film}-cues.json', f'{W}/{film}-voice.wav', f'{W}/{film}-quiet.json', f'{W}/{film}-more.json'], check=True)
if __name__ == '__main__': main(*sys.argv[1:4])
