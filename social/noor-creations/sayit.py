"""Say It Right, the times of a film: python3 sayit.py <film without "say-">. The words come from ../noor-films/scripts/say-<film>.json, the lengths from the real takes when they are recorded, by guess until then (run it again after recording: the film moves by itself).
Writes <film>-time.js (K = takes, each word with its time; LINES = the words on screen; END), <film>.html, and prints the line for the voice track. A film's own pauses for the viewer ("Now you") stand in its .js as  // pause {"6": 3}  : seconds of silence after that take."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; f = sys.argv[1]; J = json.load(open(f'{H}/../noor-films/scripts/say-{f}.json')); src = open(f'{H}/{f}.js').read() if os.path.exists(f'{H}/{f}.js') else ''
m = re.search(r'// pause (\{.*?\})', src); PAUSE = {int(k): v for k, v in json.loads(m[1]).items()} if m else {}; bare = lambda s: re.sub('[\u064b-\u065f\u0670\u0640]', '', s); clean = lambda s: re.sub(r'\s+', ' ', s.replace('.', ' ')).strip()
T = []  # one take a voice at a time, as night.py records them
for b in J['beats']:
    cur = []
    for l in b:
        if len(l) > 2: cur and T.append(('d', cur)); cur = []; T.append((l[2], [l]))
        else: cur.append(l)
    cur and T.append(('d', cur)); T[-1] = (*T[-1][:2], 1)  # a beat ends here
def times(tok, w, d):  # the time of each written word: from the words heard, by place when their number differs
    n = [max(1, len(bare(x).strip('.,:?!'))) + .8 + (2.6 if x[-1] in '.?!:' else 1.2 if x[-1] == ',' else 0) for x in tok]; q = sum(n); u = [sum(n[:i]) / q for i in range(len(n))]
    if len(w) == len(tok): return [x[0] for x in w]
    if w: return [min(w, key=lambda x: abs(x[0] - v * d))[0] for v in u]
    return [v * d for v in u]
t = .35; K = []; L = []; mix = []
for i, x in enumerate(T):
    kind, ls = x[:2]; ar = kind == 'say'; tx = ls[0][1] if ar else ' '.join(l[0] for l in ls); p = f'{D}/say-{f}-f{i:02d}__' + ('weston' if ar else 'd'); tok = tx.split(); w = []
    d = (.55 + .085 * len(bare(tx).replace(' ', '')) + .5 * tx.strip('.').count('.')) if ar else len(tx) / 15.2 + .35 * len(ls)
    if kind == 'verse': d = float(re.search(r'// verse ([0-9.]+)', src)[1]) if '// verse' in src else 8
    elif os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    t += .3 if ar else .18; s = times(tok, w, d); K.append({'a': round(t, 3), 'd': round(d, 3), 'w': [round(t + v, 3) for v in s]}); kind != 'verse' and mix.append(f'{p}.mp3 {round(t * 1000)}'); n = 0
    for l in ls:
        k = len((l[1] if ar else l[0]).split()); L.append([round(t + s[n], 3), 0, l[0], clean(l[1]) if ar else l[1], i]); n += 0 if ar else k
    t += d; L[-1][1] = round(t, 3); t += PAUSE.get(i, 0) + (.75 if ar else .12) + (.45 if len(x) > 2 else 0)
for a, b in zip(L, L[1:]): a[1] = round(min(b[0] - .1, (a[1] or 1e9) + (1.6 if a[4] in PAUSE else .7)), 3)
L[-1][1] = round(L[-1][1] + .7, 3); END = round(t + 2.5, 2)
open(f'{H}/{f}-time.js', 'w').write('const K = ' + json.dumps(K) + ',\n  LINES = ' + json.dumps(L, ensure_ascii=False) + f', PAUSE = {json.dumps(PAUSE)}, END = {END};\n')
open(f'{H}/{f}.html', 'w').write(re.sub(r'<script src="salam-time.js"></script><script src="salam.js"></script>', f'<script src="{f}-time.js"></script><script src="sayit.js"></script><script src="{f}.js"></script>', open(H + '/salam.html').read()))
if '-v' in sys.argv: print(' '.join(mix))
print(f, 'seconds', END, ' '.join(f'{i}:{k["a"]:.1f}' for i, k in enumerate(K)))
