"""Tonight's Juz, the times of a night: python3 juz.py <night>. The words come from ../noor-films/scripts/juz-<n>.json, the lengths from the real takes when they are recorded, by guess until then (run it again after recording: the film moves by itself).
In the film's juz<n>.js:  // verse 002037 0.4 12.1 [0, 3.1]  = the recitation, the part of it that is heard, and when each written line of it begins (seconds from the start of that part);  // pause {"2": 1.5}  = extra silence after a beat.
Writes juz<n>-time.js and juz<n>.html; -v prints the line for the voice track.
//  ar 0-4 5-9  = the lines of the verse as word numbers of the script's own Arabic text (python3 juz.py <night> words lists them);  // en <words>  = the English of that part, copied from the script (it must be found there word for word)."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; n = sys.argv[1]; J = json.load(open(f'{H}/../noor-films/scripts/juz-{n}.json')); src = open(f'{H}/juz{n}.js').read() if os.path.exists(f'{H}/juz{n}.js') else ''
m = re.search(r'// verse ((?:[a-z]+-)?\d+) ([0-9.]+) ([0-9.]+)(?: (\[.*?\]))?', src); PART = m[1]; A, B = float(m[2]), float(m[3]); VT = json.loads(m[4]) if m[4] else None; m = re.search(r'// pause (\{.*?\})', src); PAUSE = json.loads(m[1]) if m else {}; V = J['verses'][0]
TOK = []
for x in V['ar'].split():
    if TOK and not re.search('[\u0621-\u064a\u0671]', x): TOK[-1] += ' ' + x
    else: TOK.append(x)
if 'words' in sys.argv: print(' '.join(f'{i}:{x}' for i, x in enumerate(TOK))); sys.exit()
AR = [' '.join(TOK[int(a.split('-')[0]):int(a.split('-')[-1]) + 1]) for a in re.search(r'// ar ([0-9 -]+)', src)[1].split()]; EN = re.search(r'// en (.*)', src)[1].strip(); bad = [x for x in EN.split(' | ') if x not in V['en']]; assert not bad, ('English is not the script', bad); EN = EN.replace(' | ', ' ')
def times(tok, w, d):
    q = [max(1, len(x.strip('.,:?!'))) + .8 + (2.6 if x[-1] in '.?!:' else 1.2 if x[-1] == ',' else 0) for x in tok]; z = sum(q); u = [sum(q[:i]) / z for i in range(len(q))]
    if len(w) == len(tok): return [x[0] for x in w]
    return [min(w, key=lambda x: abs(x[0] - v * d))[0] for v in u] if w else [v * d for v in u]
t = 1.0; K = []; L = []; mix = []; VERSE = None
for i, b in enumerate(J['beats']):
    tok = ' '.join(l[0] for l in b).split(); p = f'{D}/juz-{n}-f{i:02d}__a'; w = []; d = len(' '.join(tok)) / 15.0 + .4 * len(b)
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    s = times(tok, w, d); K.append({'a': round(t, 3), 'd': round(d, 3), 'w': [round(t + v, 3) for v in s]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); k = 0
    for l in b: L.append([round(t + s[k], 3), 0, l[0], l[1], i]); k += len(l[0].split())
    t += d; L[-1][1] = round(t + .5, 3); t += .9 + PAUSE.get(str(i), 0)
    if V['after'] == i: t += .5; VERSE = {'a': round(t, 3), 'd': round(B - A, 3), 't': VT, 'ref': V['ref'], **({'by': {'husary': 'Mahmoud al-Husary', 'alafasy': 'Mishary Alafasy', 'aaqib': 'Aaqib Azeez', 'ayyub': 'Muhammad Ayyub'}[PART.split('-')[0]]} if PART.split('-')[0] in ('husary', 'alafasy', 'aaqib', 'ayyub') else {})}; mix.append(f'verse:{PART}:{A}:{B} {round(t * 1000)}'); t += B - A + 1.2
for a, b in zip(L, L[1:]): a[1] = round(min(b[0] - .05, a[1] or 1e9), 3)
END = round(t + 2.8, 2)
open(f'{H}/juz{n}-time.js', 'w').write('const K = ' + json.dumps(K) + ',\n  LINES = ' + json.dumps(L, ensure_ascii=False) + f',\n  VERSE = {json.dumps(VERSE)}, NIGHT = {n}, END = {END}, AR = {json.dumps(AR, ensure_ascii=False)}, EN = {json.dumps(EN)};\n')
open(f'{H}/juz{n}.html', 'w').write(open(H + '/juz30.html').read().replace('<script src="juz30-time.js"></script><script src="juz30.js"></script>', f'<script src="juz{n}-time.js"></script><script src="juzkit.js"></script><script src="juz{n}.js"></script>'))
if '-v' in sys.argv: print(' '.join(mix))
print(f'juz{n} seconds', END, ' '.join(f'{i}:{k["a"]:.1f}' for i, k in enumerate(K)), 'verse', VERSE['a'])
