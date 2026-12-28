"""The Story in its new look, the times of a film: python3 tale.py pot [-v]. Words from ../noor-films/scripts/story-<film>.json, lengths from the real takes (voice f made deeper, __fd) or by guess until they are recorded; run it again after recording and the film moves by itself (the last line of -time.js says how many lines are recorded; the farm draws only complete films).
A verse (script: verses) comes after its beat with nothing but the recitation: files $RECITE/<reciter>-SSSAAA.mp3|flac (reciter: env RECITER, first ayyub); in the film it is VERSE = {a, d, ar, en, ref, by}. "// verse 1.2" in <film>.js = seconds of quiet before it.
Writes <film>-time.js and <film>.html; -v prints the line for the voice track. In <film>.js: // pause {"3": 1.2} = more silence after a beat."""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; F = sys.argv[1]; J = json.load(open(f'{H}/../noor-films/scripts/story-{F}.json')); src = open(f'{H}/{F}.js').read() if os.path.exists(f'{H}/{F}.js') else ''
m = re.search(r'// pause (\{.*?\})', src); PAUSE = {int(k): v for k, v in json.loads(m[1] if m else '{}').items()}
def times(tok, w, d):
    if len(w) == len(tok): return [x[0] for x in w]
    q = [max(1, len(x.strip('.,:?!'))) + .8 + (2.6 if x[-1] in '.?!:' else 1.2 if x[-1] == ',' else 0) for x in tok]; z = sum(q); u = [sum(q[:i]) / z for i in range(len(q))]
    return [min(w, key=lambda x: abs(x[0] - v * d))[0] for v in u] if w else [v * d for v in u]
WHO = {'ayyub': 'Muhammad Ayyub', 'aaqib': 'Aaqib Azeez'}; R = os.environ.get('RECITER', 'ayyub'); RD = os.environ.get('RECITE', '/mnt/project-files/video-series/recitation'); V = (J.get('verses') or [None])[0]; VT = None; rec = []
def files(ref):
    a, b = ref.split()[-1].split(':'); q = b.split('-'); return [next((f for x in ('mp3', 'flac') if os.path.exists(f := f'{RD}/{R}-{int(a):03d}{n:03d}.{x}')), None) for n in range(int(q[0]), int(q[-1]) + 1)]
def length(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout)
t = .35; K = []; L = []; mix = []; got = 0
for i, b in enumerate(J['beats']):
    tok = ' '.join(l[0] for l in b).split(); p = f'{D}/tale-{F}-f{i:02d}__fd'; w = []; d = len(tok) / 3.04 + .25
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']; got += 1
    s = times(tok, w, d); K.append({'a': round(t, 3), 'd': round(d, 3), 'w': [round(t + v, 3) for v in s]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); k = 0
    for l in b: L.append([round(t + s[k], 3), 0, l[0], l[1], i]); k += len(l[0].split())
    t += d; L[-1][1] = round(t + .4, 3); t += .55 + PAUSE.get(i, 0)
    if V and V['after'] == i:
        t += float((re.search(r'// verse ([\d.]+)', src) or [0, .5])[1]); VT = {'a': round(t, 3), 'd': 0, 'ar': V['ar'].replace('\u06de ', ''), 'en': V['en'], 'ref': V['ref'], 'by': WHO[R]}; L[-1][1] = round(min(L[-1][1], t - .55), 3)
        for f in files(V['ref']): z = length(f) if f else 9; f and (mix.append(f'{f} {round(t * 1000)}'), rec.append([round(t, 2), round(t + z, 2)])); t += z + .1
        VT['d'] = round(t - VT['a'], 3); t += .75
for a, b in zip(L, L[1:]): a[1] = round(min(b[0] - .04, a[1] or 1e9), 3)
END = round(t + 2.9, 2); js = lambda x: json.dumps(x, ensure_ascii=False)
open(f'{H}/{F}-time.js', 'w').write(f'const K = {js(K)},\n  LINES = {js(L)},\n  END = {END}, VERSE = {js(VT)};\n// recorded {got} of {len(K)}\n')
open(f'{H}/{F}.html', 'w').write('<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Fraunces;src:url(Fraunces.ttf);font-weight:100 900}@font-face{font-family:AmiriQuran;src:url(AmiriQuran.ttf)}@font-face{font-family:Alexandria;src:url(Alexandria.ttf);font-weight:100 900}body{margin:0;background:#000}</style><canvas id="c" width="1080" height="1920"></canvas><script src="kit.js"></script><script src="talekit.js"></script><script src="world.js"></script><script src="things.js"></script><script src="camelkit.js"></script><script src="beasts.js"></script>' + f'<script src="{F}-time.js"></script><script src="{F}.js"></script>\n')
if '-v' in sys.argv: print(' '.join(mix)); print('REC', rec)
print(F, 'seconds', END, ' '.join(f'{i}:{k["a"]:.1f}' for i, k in enumerate(K)))
