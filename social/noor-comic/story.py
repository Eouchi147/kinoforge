"""story.py <films/film.py> <folder of inked panels> ...: the page of any film written with inkkit.py. Words, times and Arabic come from the script (noor-films/scripts/choice-<film>.json) and from the recorded voice; the film only says which sentence belongs to which cell.
  ... - plan: size and length of every panel      ... - mix: when each take starts      ... <out.mp4> | still <sheet.jpg> <second> ... | one <out.jpg> <second>: as page.py"""
import contextlib, importlib.util, io, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / 'noor-montage')]
import inkkit; from talk import Talk
q = importlib.util.spec_from_file_location('film', sys.argv[1]); M = importlib.util.module_from_spec(q); q.loader.exec_module(M); NAME = 'choice-' + Path(sys.argv[1]).stem; PAGE, KIND = inkkit.PAGE, sys.argv[3]
log = io.StringIO()
V = getattr(M, 'VERSE', None)  # a verse is shown whole, recited by Aaqib Azeez, and nobody speaks: after = the beat before it, file, a, b = the part of the recitation, ar, en, ref
with contextlib.redirect_stdout(log if KIND in ('plan', 'mix') else sys.stderr): B = json.load(open(H.parent / f'noor-films/scripts/{NAME}.json'))['beats']; ASKED, QN = next((i, j) for i, b in enumerate(B) for j, l in enumerate(b) if 'would you do' in l[0].lower()); T = Talk(NAME, [[i] for i in range(len(B))], {ASKED: 3.4, **({V['after']: V['b'] - V['a'] + .3} if V else {})}, 'd')
def when(s):  # the second a sentence starts, "beat.sentence"
    s, _, d = s.partition('+')
    if s == 'v': return float(d or 0) + T.quiet[V['after']][0]
    b, n = map(int, s.split('.')); w = T.tk[b][1]; return float(d or 0) + T.st[b] + w[min(sum(len(x[0].split()) for x in B[b][:n]), len(w) - 1)][0]
def ends(s):
    if s == 'v': return T.quiet[V['after']][1]
    b, n = map(int, s.split('.')); return when(f'{b}.{n + 1}') if n + 1 < len(B[b]) else T.st[b] + T.tk[b][0]
TURN = .74; LAST = getattr(M, 'END', f'{len(B) - 1}.{len(B[-1]) - 1}').split(); PATH = [c['at'] for c in PAGE]; AT = [0.] + [when(c['say'][0] if 'say' in c else f'{ASKED}.{QN}') - .30 for c in PAGE[1:]]; BACK = when(LAST[0]) - .2; HOME = 1.7; SMALL, REST = .19, 640; TOTAL = round(max(ends(LAST[-1]) + 1.6, BACK + HOME + 4.4) * 24) / 24
GO = {c: max(0, a - TURN / 2) for c, a in zip(PATH, AT)}; NEXT = {c: (AT + [BACK])[i + 1] + 1.2 for i, c in enumerate(PATH)}; STILL = NEXT; STEPS = {n: p['step'] for n, p in inkkit.PANELS.items()}; W, HT = 1080, 1920
def shapes(c):
    """the borders of a cell's panels: one, or two or three on top of each other with a slanted gutter; no two cells quite the same"""
    j = [((c['at'] * 7 + k * 5) % 4) * 4 for k in range(4)]; top, bot, L, R = 486 if 'ask' in c else 40, 1880, 40, 1040; n = 2 if 'ask' in c else len(c['art'])
    if n == 1: return [((L, top + j[0]), (R, top + j[1]), (R, bot - j[2]), (L, bot - j[3]))]
    cut = c['cut'] or (.5 if n == 2 else .40); cuts = [cut] if n == 2 else (cut if isinstance(cut, (tuple, list)) else [cut, (1 + cut) / 2]); o, y0, d0 = [], top, 0
    for i in range(n):
        d = 0 if i == n - 1 else (c.get('slant', 30) if (c['at'] + i) % 2 else -c.get('slant', 30)); y1 = bot if i == n - 1 else top + (bot - top) * cuts[i]; o.append(((L, round(y0 - d0)), (R, round(y0 + d0)), (R, round(y1 + d)), (L, round(y1 - d)))); y0, d0 = y1 + 22, d
    return o
def box(s): x = [p[0] for p in s]; y = [p[1] for p in s]; return min(x), min(y), max(x), max(y)
def parts(c): return [a[0] for a in c['ask']] if 'ask' in c else c['art']
def comes(c):  # when each panel of a cell appears: the first with the cell, the others with their sentence
    n = len(parts(c)); g = GO[c['at']]
    if 'ask' in c: return [g, g]
    w = c.get('when') or [c['say'][min(i, len(c['say']) - 1)] for i in range(n)]; w = w.split() if isinstance(w, str) else w; return [g] + [when(x) - .25 for x in w[1:]]
if KIND == 'plan':
    D = {}
    for c in PAGE:
        for n, s, t in zip(parts(c), shapes(c), comes(c)): x0, y0, x1, y1 = box(s); D[n] = (x1 - x0, y1 - y0, round(NEXT[c['at']] - t, 2))
    miss = set(D) ^ set(inkkit.PANELS); print('total', TOTAL, 'cells', len(PAGE), 'not drawn or not used:', miss, file=sys.stderr); print(json.dumps(D)); sys.exit()
if KIND == 'mix': print('end', TOTAL, 'ask', round(when(f'{ASKED}.{QN}'), 2), round(T.quiet[ASKED][0], 2)); V and print('verse', V['file'], V['a'], 'to', V['b'], 'at', T.quiet[V['after']][0]); print('cells', ' '.join(f'{c}:{a:.2f}' for c, a in zip(PATH, AT)), 'back', round(BACK, 2)); print(' '.join(f'{NAME}-f{i:02d}__d {round(x * 1000)}' for i, x in T.st.items())); print(log.getvalue()); sys.exit()
import numpy as np, page as P; from PIL import Image; PAPER, INK, ease, out = P.PAPER, P.INK, P.ease, P.out; P.SEA = P.hexa(M.SPOT); P.ON = INK if P.SEA @ np.array([.3, .59, .11], np.float32) > 125 else PAPER
def wide(t, f, s, ar=False): return P.fnt(f, s).getlength(t, **(dict(direction='rtl', language='ar') if ar else {}))
def wrap(t, f, sizes, w, ar=False):
    """the largest size that needs few lines; lines of about the same length"""
    ws = t.split(' ')
    for lines, s in sizes:
        best = None
        def go(i, n, rows):
            nonlocal best
            if i == len(ws): m = [wide(r, f, s, ar) for r in rows]; v = sum((max(m) - x) ** 2 for x in m) + 3e4 * len(m); best = min(best or (1e18,), (v, rows)); return
            if n == 0: return
            for j in range(i + 1, len(ws) + 1):
                r = ' '.join(ws[i:j])
                if wide(r, f, s, ar) > w: break
                go(j, n - 1, rows + [r])
        go(0, lines, [])
        if best and len(best) > 1: return '|'.join(best[1]), s
    raise SystemExit('too long for the page: ' + t)
def shown(t): t = re.sub(r'([Tt]he Prophet)(, peace be upon him[,.]?| ﷺ)?', r'\1 ﷺ ', t); return re.sub(r'ﷺ +([.,:])(?=(\s*\S)?)', lambda m: 'ﷺ' + (' ' if m[1] == ',' else ' :' if m[1] == ':' else ' . ' if m[2] else ' '), t).replace('  ', ' ').strip().upper()
def holy(): return wrap(V['ar'], 'AmiriQuran-Regular.ttf', ((2, 92), (3, 84), (4, 74), (5, 66)), 900, True), wrap(V['en'], 'ComicNeue.ttf', ((2, 46), (3, 44), (4, 42)), 880)
def words(s, big=((1, 118), (2, 108), (3, 92), (4, 80), (5, 70)), small=((1, 66), (2, 62), (3, 54)), w=930): b, n = map(int, s.split('.')); en, ar = B[b][n]; en = getattr(M, 'SHOWN', {}).get(s, en); return wrap(shown(en), 'Anton.ttf', big, w), wrap(ar.rstrip('.'), 'Lalezar.ttf', small, w, True)
def line(C, t, s, y, col, off=None, col2=None, late=None, **k):
    if s == 'v':
        (ar, a), (en, b) = holy(); t0 = when(s) - .30; C.text(t, ar, t0, col, a, y=y + a * 1.12, lead=1.78, name='AmiriQuran-Regular.ttf', ar=True, off=off); y += a * 1.12 + ar.count('|') * a * 1.78 + a * .75; C.text(t, en, t0 + .4, col, b, y=y + b, lead=1.24, name='ComicNeue.ttf', gap=.03, off=off); y += b * 1.24 * en.count('|') + b * 2.35; return C.text(t, V['ref'], t0 + .8, P.SEA if P.ON is INK else col, 34, y=y, name='ComicNeue.ttf', off=off)
    (en, a), (ar, b) = words(s, **k); t0 = (late or when(s)) - .08; n = en.count('|') + 1; C.text(t, en, t0, col, a, y=y + a * .86, off=off, gap=min(.13, (ends(s) - when(s)) * .7 / max(4, len(en.split())))); y += a * .86 + n * a * 1.10 - a * .30; C.text(t, ar, t0 + .35, col if col2 is None else col2, b, y=y + b * .72, lead=1.22, name='Lalezar.ttf', ar=True, off=off); return y + b * .72 + ar.count('|') * b * 1.22 + b * .4
def tall(s, y, **k):
    if s == 'v': (ar, a), (en, b) = holy(); return y + a * 1.12 + ar.count('|') * a * 1.78 + a * .75 + b * 1.24 * en.count('|') + b * 2.35 + 20
    (en, a), (ar, b) = words(s, **k); return y + a * .86 + (en.count('|') + 1) * a * 1.10 - a * .30 + b * .72 + ar.count('|') * b * 1.22 + b * .4
def scene(c):
    S, Z, y = shapes(c), comes(c), c['y'] - 92
    def f(F, C, t):
        for n, s, g in zip(c['art'], S, Z): C.panel(F.art(n, max(t - g, 0)), box(s)[:2], s, c['sea'] if not isinstance(c['sea'], tuple) else 1. * (n in c['sea']), come=1. if g == GO[c['at']] else out(g, g + .7, t))
        q = [when(x) for x in c['say']] + [1e9]; X = [(tall(x, y) + 128, a, b) for x, a, b in zip(c['say'], q, q[1:])]
        if not c['light']:
            d = X[0][0]
            for (u, _, _), (v, a, _) in zip(X, X[1:]): d += (v - u) * ease(a - .45, a + .1, t)  # the black brush grows and shrinks with the words
            C.dark(d)
        for x, (_, a, b) in zip(c['say'], X): t > a - .2 and t < b + .2 and line(C, t, x, y, INK if c['light'] else PAPER, off=b - .42 if b < 1e8 else None)
        return C
    return f
def question(c):
    S = shapes(c); a = when(f'{ASKED}.{QN}'); q = T.quiet[ASKED][0]; pick = q + 3.05; L = c['ask']; r = c['right']; top = max(p[1] for p in S[0][2:])
    def f(F, C, t):
        g = GO[c['at']]; p = ease(pick, pick + .8, t)
        for i, (n, en, ar) in enumerate(L): x, y, x1, y1 = box(S[i]); w, h = x1 - x, y1 - y; o = i == r; C.panel(F.art(n, max(t - g, 0)), (x, y), S[i], sea=p if o else 0., faint=0. if o else p, bloom=(w / 2, h * .55, 1.1 * np.hypot(w, h) / 1.6 * p + 1) if o else None)
        C.dark(466, 40, 1040, 40); C.text(t, 'WHAT WOULD YOU DO?', a - .05, PAPER, 118, y=236, gap=.16); C.text(t, B[ASKED][QN][1], a + .4, PAPER, 74, y=356, name='Lalezar.ttf', ar=True)
        for i, (n, en, ar) in enumerate(L): x, y, x1, y1 = box(S[i]); C.label(t, en, ar, (76, y1 - 236), a + .9 + .35 * i, p if i == r else 0.)
        return C.clock(t, q, (930, (S[0][3][1] + S[0][2][1]) / 2 + 11))
    return f
CELLS = {c['at']: question(c) if 'ask' in c else scene(c) for c in PAGE}
L = np.array(Image.open(H / 'logo.png').convert('RGBA').resize((340, 160), Image.LANCZOS), np.float32) / 255; g = ((L[..., 0] > .667) & (L[..., 2] < .47))[..., None]; L[..., :3] = L[..., :3] * g + PAPER / 255 * (1 - g)
def END(F, C, t):
    y = 1226.; z = dict(big=((1, 80), (2, 76), (3, 64), (4, 54)), small=((1, 60), (2, 52)), w=960); q = [when(x) for x in LAST] + [1e9]
    for x, a, b in zip(LAST, q, q[1:]): t > a - .2 and t < b + .2 and line(C, t, x, y, PAPER, off=b - .42 if b < 1e8 else None, col2=P.GOLD, late=max(a, BACK + HOME * .66), **z)
    a = max(BACK + HOME, q[-2] + .9); k = ease(a, a + .6, t)
    if k > 0:
        m = P.word(M.SOURCE, 'ComicNeue.ttf', 32); C.lay(m[0], PAPER, 540 - m[1] / 2 - m[2], 1622 - m[3], k); m = P.word('noorcodex.com', 'ComicNeue.ttf', 50); C.lay(m[0], P.GOLD, 540 - m[1] / 2 - m[2], 1846 - m[3], k); q = np.s_[1640:1640 + 160, 370:710]; A = L[..., 3:] * k; C.C[q] = C.C[q] * (1 - A) + L[..., :3] * 255 * A
    return C
if __name__ == '__main__':
    F = P.Film(sys.modules['__main__'], sys.argv[2]); a = sys.argv[3:]
    if a[0] == 'still':
        im = [P.cv2.resize(F.frame(float(t)), (432, 768), interpolation=P.cv2.INTER_AREA) for t in a[2:]]; n = min(6, len(im)); im += [np.zeros_like(im[0])] * (-len(im) % n); Image.fromarray(np.vstack([np.hstack(im[i:i + n]) for i in range(0, len(im), n)])).save(a[1], quality=90)
    elif a[0] == 'one': Image.fromarray(F.frame(float(a[2]))).save(a[1], quality=93)
    else: P.write(F, a[0], *(map(int, a[1:3]) if len(a) > 2 else (0, round(TOTAL * 24))))
