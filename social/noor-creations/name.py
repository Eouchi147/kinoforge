"""The Names, the times of a film: python3 name.py <name> [-v] [words]. The words come from ../noor-films/scripts/names-<name>.json, the lengths from the real takes when they are recorded, by guess until then (run it again after recording: the film moves by itself).
In the film's n-<name>.js:  // name العفو|Al-Afuw = the letters and how to read them; the Arabic voice says it after the first take (take names-<name>-ar__weston);  // verse 063008 0.4 12.1 [0, 3.1] = the recitation, the part that is heard, and when each written line of it begins;
//  ar 0-4 5-9 = the lines of the verse as word numbers (python3 name.py <name> words lists them);  // en <words> = the English of that part (default: all of it);  // pause {"2": 3} = seconds of silence after a take.
A film of Creations of Allah works the same way, without a Name: python3 name.py c-heart reads creations-heart.json (voice A) and c-heart.js, and loads creakit.js too; two verses said one after the other are written 026088+026089.
Writes n-<name>-time.js and n-<name>.html; -v prints the line for the voice track."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; F = sys.argv[1]; CR = F.startswith('c-'); n = F[2:] if CR else F; F = F if CR else 'n-' + n; SER, VO = ('creations', 'a') if CR else ('names', 'fd'); J = json.load(open(f'{H}/../noor-films/scripts/{SER}-{n}.json')); src = open(f'{H}/{F}.js').read()
def find(k): m = re.search(rf'// {k} (.*)', src); return m[1].strip() if m else None
V = (J.get('verses') or [None])[0]; TOK = []; VERSE = None; AR = []; EN = ''; PAUSE = {int(k): v for k, v in json.loads(find('pause') or '{}').items()}; NM, LAT = (find('name') or '|').split('|')
if V:
    for x in V['ar'].split():
        if TOK and not re.search('[\u0621-\u064a\u0671]', x): TOK[-1] += ' ' + x
        else: TOK.append(x)
    if 'words' in sys.argv: print(' '.join(f'{i}:{x}' for i, x in enumerate(TOK))); sys.exit()
    m = re.match(r'(\S+) ([0-9.]+) ([0-9.]+)(?: (\[.*?\]))?', find('verse')); PART = m[1]; A, B = float(m[2]), float(m[3]); VT = json.loads(m[4]) if m[4] else None
    AR = [' '.join(TOK[int(a.split('-')[0]):int(a.split('-')[-1]) + 1]) for a in find('ar').split()]; EN = find('en') or V['en']; bad = [x for x in EN.split(' | ') if x not in V['en']]; assert not bad, bad; EN = EN.replace(' | ', ' ')
    if EN.count('"') == 1: EN = EN.replace('"', '')  # the other mark stands in another verse
    if not VT:  # when each line begins: from the words heard in this very cut (noor-listen), else by the length of the lines
        h = [f'{H}/../noor-voices/heard/{PART}{x}.json' for x in (f'-{A:g}', '')]; h = next((json.load(open(x)) for x in h if os.path.exists(x)), []); n0 = [len(' '.join(AR[:i]).split()) for i in range(len(AR))]; h = [w for w in h if w[1] > A + .1 and w[0] < B - .1]; k = [len(re.sub('[^\u0621-\u064a\u0671]', '', a)) for a in AR]; bare = [sum(1 for w in a.split() if re.search('[\u0621-\u064a\u0671]', w)) for a in AR]
        VT = [round(max(0, h[sum(bare[:i])][0] - A), 2) for i in range(len(AR))] if len(h) == sum(bare) else [round((B - A) * .96 * sum(k[:i]) / sum(k), 2) for i in range(len(AR))]
def times(tok, w, d):
    q = [max(1, len(x.strip('.,:?!'))) + .8 + (2.6 if x[-1] in '.?!:' else 1.2 if x[-1] == ',' else 0) for x in tok]; z = sum(q); u = [sum(q[:i]) / z for i in range(len(q))]
    if len(w) == len(tok): return [x[0] for x in w]
    return [min(w, key=lambda x: abs(x[0] - v * d))[0] for v in u] if w else [v * d for v in u]
t = .6; K = []; L = []; mix = []; NT = None
for i, b in enumerate(J['beats']):
    b = [[l[0][0].upper() + l[0][1:] + '.' if len(l) > 2 and l[2] == 'say' else '' if len(l) > 2 else l[0], l[1] if len(l) < 3 or l[2] == 'say' else ''] for l in b]; tok = ' '.join(l[0] for l in b).split(); p = f'{D}/{SER}-{n}-f{i:02d}__{VO}'; w = []; d = len(' '.join(tok)) / 14.2 + .42 * len(b)
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    s = times(tok, w, d); K.append({'a': round(t, 3), 'd': round(d, 3), 'w': [round(t + v, 3) for v in s]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); k = 0
    for l in b: L.append([round(t + s[min(k, len(s) - 1)], 3), 0, l[0], l[1], i]); k += len(l[0].split())  # a silent line keeps its place but is never shown
    t += d; L[-1][1] = round(t + .45, 3); t += .85 + PAUSE.get(i, 0)
    if i == 0 and NM:
        p = f'{D}/names-{n}-ar__weston'; d = json.load(open(p + '.json'))['duration'] if os.path.exists(p + '.json') else 1.3 + .4 * (' ' in NM); NT = {'a': round(t, 3), 'd': round(d, 3)}; mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + 1.1
    if V and V['after'] == i: t += .4; VERSE = {'a': round(t, 3), 'd': round(B - A, 3), 't': VT, 'ref': V['ref'], **({'by': {'husary': 'Mahmoud al-Husary', 'alafasy': 'Mishary Alafasy', 'aaqib': 'Aaqib Azeez', 'ayyub': 'Muhammad Ayyub'}[PART.split('-')[0]]} if PART.split('-')[0] in ('husary', 'alafasy', 'aaqib', 'ayyub') else {})}; mix.append(f'verse:{PART}:{A}:{B} {round(t * 1000)}'); t += B - A + 1.1
for a, b in zip(L, L[1:]): a[1] = round(min(b[0] - .05, a[1] or 1e9), 3)
END = round(t + 2.9, 2); js = lambda x: json.dumps(x, ensure_ascii=False)
open(f'{H}/{F}-time.js', 'w').write(f'const K = {js(K)},\n  LINES = {js(L)},\n  VERSE = {js(VERSE)}, NT = {js(NT)}, NM = {js(NM)}, LAT = {js(LAT)}, END = {END}, AR = {js(AR)}, EN = {js(EN)};\n')
kit = 'kit.js world.js ' + ('camelkit.js ' if 'CAMEL(' in src else '') + ('land.js ' if 'globe(' in src else '') + f'namekit.js ' + ('creakit.js ' if CR else '') + f'{F}-time.js {F}.js'
open(f'{H}/{F}.html', 'w').write(open(H + '/sami.html').read().split('<script')[0] + ''.join(f'<script src="{k}"></script>' for k in kit.split()) + '\n')
if '-v' in sys.argv: print(' '.join(mix))
print(F, 'seconds', END, ' '.join(f'{i}:{k["a"]:.1f}' for i, k in enumerate(K)), 'verse', VERSE and VERSE['a'])
