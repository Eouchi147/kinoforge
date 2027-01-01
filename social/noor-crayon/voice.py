"""voice.py <film> : the takes of the boy -> one voice track with pauses set by hand, and the second of every word. Writes $STORY/<book>/<film>.json and <film>-voice.wav
films/<film>.txt : one line = one sentence on screen, 'English | Arabic' ; *word = gold ; {a=b} before the bar = on screen a, said b. films/<film>.py : BOOK, TAKES = {passage: voice}, PAUSE = {line: seconds after it}, HEAD, TAIL"""
import sys, os, re, json, difflib, subprocess, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('STORY', '/home/user/build/story'); SR = 48000; T = f'{HERE}/../noor-voices/takes/'
name = sys.argv[1]; sys.path.insert(0, HERE); m = {}
src = open(f'{HERE}/films/{name}.py').read(); exec(src[src.index('BOOK'):src.index('# ---- pictures')], m)
NUM = {'20': 'twenty', '10': 'ten', '7': 'seven', 'donuts': 'doughnuts', 'okay': 'ok'}
nz = lambda w: NUM.get(re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'")), re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'")))
L = []
for r in open(f'{HERE}/films/{name}.txt'):
    r = r.strip()
    if not r or r[0] == '#': continue
    en, ar = [x.strip() for x in r.split('|')]; show, said = [], []
    for w in re.findall(r'\{[^}]*\}|\S+', en):
        if w[0] == '{': a, b = w[1:-1].split('='); sa = b.split(); k = len(said); said += sa; show += [(x, k) for x in a.split()]
        else: show.append((w, len(said))); said.append(w.replace('*', ''))
    L.append(dict(show=show, said=said, ar=ar))
def raw(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
pos = m.get('HEAD', .35); out = []; P = list(m['TAKES'].items()); i = 0; J = []
for p, v in P:
    a = raw(f'{T}{p}__{v}.mp3'); W = json.load(open(f'{T}{p}__{v}.json'))['words']; n = m['LINES'][p]; ls = L[i:i + n]; tx = [nz(w) for l in ls for w in l['said']]; hd = [nz(w[2]) for w in W]; tm = [None] * len(tx)
    for o, a0, a1, b0, b1 in difflib.SequenceMatcher(None, tx, hd, autojunk=False).get_opcodes():
        if o == 'equal' or a1 - a0 == b1 - b0:
            for q in range(a1 - a0): tm[a0 + q] = tuple(W[b0 + q][:2])
        elif b1 > b0:
            s0, s1 = W[b0][0], W[b1 - 1][1]
            for q in range(a1 - a0): tm[a0 + q] = (s0 + (s1 - s0) * q / (a1 - a0), s0 + (s1 - s0) * (q + 1) / (a1 - a0))
    bad = [tx[q] for q in range(len(tx)) if tm[q] is None]
    if bad: print('!', p, 'not heard:', bad, '| heard:', ' '.join(hd))
    for q in range(len(tm)):
        if tm[q] is None: b = tm[q - 1][1] if q else 0; tm[q] = (b, b + .1)
    e = np.abs(a); h = SR // 100; env = np.array([e[x:x + h].max() for x in range(0, len(e), h)]); k = 0; cuts = []
    for l in ls: cuts.append((tm[k][0], tm[k + len(l['said']) - 1][1])); l['t'] = tm[k:k + len(l['said'])]; k += len(l['said'])
    def quiet(x0, x1):
        """the quietest hundredth between two lines"""
        u, w = int(x0 * 100), max(int(x0 * 100) + 1, int(x1 * 100)); s = env[u:w]; return (u + int(np.argmin(np.convolve(s, np.ones(3) / 3, 'same')))) / 100 if len(s) else x0
    edge = [max(0, cuts[0][0] - .12)] + [quiet(cuts[q][1] - .02, cuts[q + 1][0] + .02) for q in range(n - 1)] + [min(len(a) / SR, cuts[-1][1] + .35)]
    for q, l in enumerate(ls):
        s0, s1 = edge[q], edge[q + 1]; s0 = max(s0, cuts[q][0] - .14); s1 = min(s1, cuts[q][1] + .3); c = a[int(s0 * SR):int(s1 * SR)].copy(); f = int(.012 * SR); c[:f] *= np.linspace(0, 1, f); f = int(.04 * SR); c[-f:] *= np.linspace(1, 0, f)
        st = pos; out.append((st, c)); off = st - s0; no = i + q + 1; l['a'] = round(cuts[q][0] + off, 3); l['b'] = round(cuts[q][1] + off, 3); t = [x[0] + off for x in l['t']]; J.append(dict(n=no, a=l['a'], b=l['b'], said=[(w, round(x, 3)) for w, x in zip(l['said'], t)], show=[(w, round(t[k], 3)) for w, k in l['show']], ar=l['ar'])); pos = l['b'] + m['PAUSE'].get(no, m.get('GAP', .3)) - (cuts[q + 1][0] - max(edge[q + 1], cuts[q + 1][0] - .14) if q + 1 < n else .12)
    i += n
assert i == len(L), (i, len(L)); end = J[-1]['b'] + m.get('TAIL', 4); v = np.zeros(int((end + .5) * SR))
for s, c in out: x = int(s * SR); v[x:x + len(c)] += c
for a, b in zip(J, J[1:] + [None]): a['off'] = round(min(b['a'] - .1, a['b'] + 1.3) if b else a['b'] + .9, 3)
# the same loudness for every sentence, gently
for a in J: x0, x1 = int((a['a'] - .05) * SR), int((a['b'] + .1) * SR); s = v[x0:x1]; r = np.sqrt((s[np.abs(s) > .01] ** 2).mean()); a['db'] = round(20 * np.log10(r), 1)
md = np.median([a['db'] for a in J])
for a in J: d = md - a['db']; g = 10 ** (max(np.clip(d * .6, -5, 5), d - 2.5) / 20); x0, x1 = int((a['a'] - .1) * SR), int((a['b'] + .2) * SR); v[x0:x1] *= g
v *= .5 / np.abs(v).max(); B = f'{ROOT}/{m["BOOK"]}/{name}'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-ac', '2', B + '-voice.wav'], input=v.astype(np.float32).tobytes(), check=True); json.dump(dict(lines=J, end=round(end, 3)), open(B + '.json', 'w'), ensure_ascii=False, indent=0)
print(name, len(J), 'lines,', round(end, 1), 's'); [print(a['n'], a['a'], a['b'], ' '.join(w for w, _ in a['show'])) for a in J] if '-v' in sys.argv else None
