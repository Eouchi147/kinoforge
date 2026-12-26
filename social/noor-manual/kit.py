"""kit.py: what the later films of Show Me How share: the lines and their times, the words on the page, the ways a page turns, water, bare arms.
Every film picks its own ink, page and turn. The words always come from the script file, found by their order."""
import os, glob, json, re, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from manual import *
import manual as M
from poses import *
SCRIPTS = H / '../noor-films/scripts/src'; TAKES = H / '../noor-voices/takes'; AMIRI = '../noor-story/Amiri-Bold.ttf'
WET, LINE2, BLUE, DUST = 13, 14, hexa('#6FB1CE'), hexa('#D9BE86')
FILL[WET], DOT[WET] = BLUE, hexa('#2F7FA3')
def cl(x, a, b): return float(np.clip((x - a) / (b - a), 0, 1))
def soft(x, a, b): return float(ease(cl(x, a, b)))
def inks(second=None, paper=None, mat=None, skin=None, matline=None):
    """the second ink of this film, its paper and its carpet; changes the colours where they are, so every part of the press sees them"""
    if second: SAGE[:] = hexa(second)
    if mat: FILL[MAT] = hexa(mat)
    if matline: DOT[MAT] = hexa(matline)
    if paper: PAPER[:] = hexa(paper); M.SHEET[:] = PAPER * GRAIN
RECITED = json.load(open(H / '../noor-films/verses.json'))
class Line:
    def __init__(s, en, ar, kind, beat): s.en, s.ar, s.kind, s.beat, s.t0, s.t1 = en, ar, kind, beat, 0., 0.
class Script:
    """the lines of one film with their times: from the takes when they are recorded, else 2.45 words a second"""
    def __init__(s, film, lines=None, lead=.15, gap=.35, beat=.35, hold={}, cut={}, secs={}):  # secs {verse: how long its recitation is}; cut {line: (second of its take, pause)}: the take is cut after that line, to let another voice speak
        sys.path.insert(0, str(SCRIPTS)); import make; txt = (SCRIPTS / 'how.txt').read_text(); part = re.search(rf'^=== {film} \|.*?(?=^=== |\Z)', txt, re.S | re.M)[0]; s.L, s.film, s.base, b, s.clips, s.cuts = [], film, 0., 0, [], []
        s.raw = [l[4:] for l in part.split('\n') if l.startswith('src ')]; s.src = [re.match(r'(.*? \d+:\d+|[^:]*)', l)[1] for l in s.raw]
        for l in part.split('\n')[1:]:
            l = l.strip()
            if not l: b += 1; continue
            if l.startswith('@say '): a, e = l[5:].split(' | '); s.L.append(Line(e, a, 'say', b))
            elif l.startswith('@verse'): v = make.verse(l.split()[1]); s.L.append(Line(v['en'], v['ar'], 'verse', b)); s.L[-1].ref = v['ref']
            elif ' | ' in l and not l.startswith(('@', 'src ', 'cap ', 'cover ', 'tags ', 'page ', 'flag ')): a, e = l.split(' | '); s.L.append(Line(a, e, 'line', b))
        assert lines in (None, len(s.L)), f'{film}: the film was drawn for {lines} lines, the script now has {len(s.L)}: look at the steps again'
        t = lead; k = 0; i = 0
        while i < len(s.L):  # one take is the narrator's part of a beat, or one thing the Arabic speaker says
            g = [i]; l = s.L[i]
            if l.kind == 'line':
                while g[-1] + 1 < len(s.L) and s.L[g[-1] + 1].kind == 'line' and s.L[g[-1] + 1].beat == l.beat: g.append(g[-1] + 1)
            n = [len(s.L[j].en.split()) for j in g]; f = sorted(glob.glob(f'{TAKES}/{film}-f{k:02d}__*.json')) if l.kind != 'verse' else []
            if l.kind == 'verse' and i in secs: l.t0, l.t1 = t, t + secs[i]; t = l.t1
            elif l.kind == 'verse': l.t0, l.t1 = t, t + max(2. + .8 * len(re.findall(r'[\u0621-\u064a\u0671]+[^\s]*', l.ar)), 1. + RECITED.get('verse-' + re.sub(r'[^\d]+', '-', l.ref.split()[-1]), {}).get('secs', 0)); t = l.t1  # never shorter than the recitation we have
            elif f:
                s.clips.append((Path(f[0]).name[:-5], round(t, 3)))
                T = json.load(open(f[0])); w = [x[0] for x in T['words']] or [0]; e = min(T['duration'], (T['words'] or [[0, T['duration']]])[-1][1] + .3); c = np.r_[0, np.cumsum(n)]; at = [w[min(len(w) - 1, round(x * len(w) / c[-1]))] for x in c[:-1]] + [e]
                for q, j in enumerate(g): s.L[j].t0, s.L[j].t1 = t + at[q], t + at[q + 1]
                for j in (j for j in g if j in cut):
                    c0, more = cut[j]; s.L[j].t1 = t + c0; s.cuts.append((s.clips[-1][0], c0, round(t + c0 + more, 3))); t += more
                    for i2 in g: s.L[i2].t0, s.L[i2].t1 = (s.L[i2].t0 + more, s.L[i2].t1 + more) if i2 > j else (s.L[i2].t0, s.L[i2].t1)
                t += e
            else:
                for q, j in enumerate(g): s.L[j].t0 = t; s.L[j].t1 = t = t + (n[q] / 2.45 if l.kind == 'line' else .5 + len(l.ar.split()) / 1.9) + (gap if q + 1 < len(g) else .1)
            k += l.kind != 'verse'; t += gap + (beat if g[-1] + 1 < len(s.L) and s.L[g[-1] + 1].beat != l.beat else 0) + sum(hold.get(j, 0) for j in g); i = g[-1] + 1
        s.end = t
    def u(s, i): return s.L[i].t0 - s.base  # when line i starts, on the clock of the step that is open
    def of(s, word):
        """the source line that speaks of something, by a word in it: the order of the sources may change"""
        return next((a.split(' (')[0] for a, r in zip(s.src, s.raw) if word.lower() in r.lower()), None)
    def steps(s, plan, early=.35):
        """plan [(first line, picture)]: the page opens just before its line"""
        out = []; s.first = [i for i, _ in plan] + [len(s.L)]
        for q, (i, fn) in enumerate(plan):
            T0 = 0. if q == 0 else s.L[i].t0 - early
            def go(p, t, P, fn=fn, T0=T0, q=q): s.base, s.now = T0, range(s.first[q], s.first[q + 1]); start(P); fn(p, t, P)
            out.append((T0, go))
        return out
    def words(s, p, t, y=250, x=(84, 948), n=None, size=112, disc=None, col=None, ar=None, rows=3, src=None, ink=None, turn=.28, bottom=640):
        """the sentence that is being said, big, and its Arabic under it, never lower than bottom; each one prints over the last. src: a word of the source line to name"""
        now = [i for i in s.now if s.L[i].kind != 'verse']
        if not now: return y
        if os.environ.get('COVER'):  # the cover: its few words, large, in the place of the line (manual.py films/<film>.py cover out.jpg <second>)
            import itertools
            w = os.environ['COVER'].split(); g = lambda l: font('Overpass.ttf', 200, 800).getlength(l) / 200; best = (0, [])
            for n_ in range(1, min(4, len(w) + 1)):
                for c in itertools.combinations(range(1, len(w)), n_ - 1): R = [' '.join(w[a:b]) for a, b in zip((0, *c), (*c, len(w)))]; z = min(188, (x[1] + 60 - x[0]) / max(map(g, R)), (bottom - y + 30) / n_ / 1.02); best = max(best, (z * (1 + .06 * sum(r[-1] in '.?,' for r in R[:-1])) - 4 * n_ - 9 * (max(map(g, R)) / min(map(g, R)) - 1) - 40 * sum(q in r[:-1] for r in R for q in ('. ', '? ')), int(z), R), key=lambda q: q[0])
            z, T = best[1:]
            p.text('|'.join(T), (x[0], y - 30), z, INK if ink is None else ink, lead=1.02); return bottom
        k = max([i for i in now if s.u(i) - .12 <= t], default=now[0]); f = soft(t, s.u(k) - .12, s.u(k) - .12 + turn) if k != now[0] else 1.; out = y; x0, x1 = x; ink = INK if ink is None else ink; second = SAGE if col is None else col
        if src and s.of(src): p.text(s.of(src), (x0, y - 78), 34, second, 700)
        if n: p.disc((x0 + 58, y + 42), 62, disc if disc is not None else GOLD, str(n), INK if disc is None else PAPER, 84); x0 += 152
        for j, a in ((k - 1, 1 - min(f * 2.4, 1)), (k, max(f - .42, 0) / .58)) if f < 1 else ((k, 1.),):  # the old sentence is gone before the new one comes
            if a < .02 or j not in now: continue
            l = s.L[j]; dy = (1 - a) * (14 if j == k else -14)
            if l.kind == 'say': r = p.say(l.ar, l.en, y + dy + 10, a, x, ink, bottom=bottom + 80 + dy)
            else:
                z0, q0 = size, 58
                while True:  # smaller letters until both languages stand above the picture
                    z, T = fit(l.en, x1 - x0, z0, rows); ga = lambda w: font('Kufi.ttf', q0 * 2, 700).getlength(w, direction='rtl', language='ar') / 2; q = q0 if ga(l.ar) < x1 - x[0] else max(50, int(q0 * (x1 - x[0]) / ga(l.ar))); gb = lambda w: font('Kufi.ttf', q * 2, 700).getlength(w, direction='rtl', language='ar') / 2; A = wrap(l.ar, x1 - x[0], gb); A = even(l.ar, x1 - x[0], len(A), gb) if len(A) > 1 else A; r = y + len(T) * z * 1.02 + 26; end = r + len(A) * q * 1.36
                    if end <= bottom or z <= 60: break
                    z0 = z - 4; q0 = max(48, q0 - 1)
                p.text('|'.join(T), (x0, y + dy), z, ink, lead=1.02, alpha=a); p.text('|'.join(A), (x1, r + dy), q, second if ar is None else ar, 700, True, 'ra', 1.36, alpha=a); r = end
            out = max(out, r) if j == k else out
        return out
def wrap(txt, w, length):
    R = ['']
    for x in txt.split():
        c = (R[-1] + ' ' + x).strip()
        if length(c) > w and R[-1]: R.append(x)
        else: R[-1] = c
    return R
def even(txt, w, n, g):
    """the same words in n lines of the most equal length: no lonely last word"""
    X = txt.split(); L = [[g(' '.join(X[i:j])) for j in range(len(X) + 1)] for i in range(len(X))]; T = g(txt) / n; C = {(0, 0): (0., [])}
    for k in range(1, n + 1):
        for j in range(k, len(X) + 1):
            c = [(C[k - 1, i][0] + (L[i][j] - T) ** 2 + 1e9 * (L[i][j] > w), C[k - 1, i][1] + [' '.join(X[i:j])]) for i in range(k - 1, j) if (k - 1, i) in C]
            if c: C[k, j] = min(c, key=lambda q: q[0])
    return C[n, len(X)][1]
def fit(txt, w, size, rows, wght=800, low=60, good=88):
    """the largest letters that set a sentence, in as few lines as still look big, lines of even length"""
    best = None
    for n in range(1, rows + 1):
        for z in range(size, low - 1, -4):
            g = lambda c: font('Overpass.ttf', z * 2, wght).getlength(c.replace('ﷺ', 'MM')) / 2; R = wrap(txt, w, g)
            if len(R) <= n and max(map(g, R)) <= w:
                if best is None or z > best[0]: best = z, even(txt, w, len(R), g)
                break
        if best and best[0] >= good: break
    return best or (low, even(txt, w, len(R), g))
def low_of(txt, fnt, size): return ImageFont.truetype(str(H / fnt), size * 2).getbbox(txt, direction='rtl', language='ar', anchor='ra')[3] / 2  # where the ink of a line really ends
# how the Arabic sounds, in English letters: for everybody who cannot read it
SOUND = {'بِسْمِ اللَّهِ': 'Bismillah', 'اللهُ أَكْبَرُ': 'Allahu akbar', 'سُبْحَانَ رَبِّيَ الْأَعْلَى': "Subhana rabbiyal a'la", 'سُبْحَانَ رَبِّيَ الْعَظِيمِ': 'Subhana rabbiyal azim', 'رَبِّ اغْفِرْ لِي': 'Rabbighfir li',
         'سَمِعَ اللهُ لِمَنْ حَمِدَهُ. رَبَّنَا وَلَكَ الْحَمْدُ': "Sami'allahu liman hamidah. Rabbana wa lakal hamd", 'التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ وَالطَّيِّبَاتُ': 'At-tahiyyatu lillahi was-salawatu wat-tayyibat',
         'السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللهِ وَبَرَكَاتُهُ': 'As-salamu alayka ayyuhan-nabiyyu wa rahmatullahi wa barakatuh', 'السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللهِ الصَّالِحِينَ': 'As-salamu alayna wa ala ibadillahis-salihin',
         'أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللهُ، وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ': 'Ash-hadu an la ilaha illallah, wa ash-hadu anna Muhammadan abduhu wa rasuluh', 'أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللهُ': 'Ash-hadu an la ilaha illallah',
         'وَأَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللهِ': 'wa ash-hadu anna Muhammadan rasulullah', 'اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّدٍ': 'Allahumma salli ala Muhammad, wa ala ali Muhammad', 'السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللهِ': 'As-salamu alaykum wa rahmatullah',
         'اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ': 'Allahummaghfir lahu warhamhu', 'اللَّهُمَّ اغْفِرْ لَهَا وَارْحَمْهَا': 'Allahummaghfir laha warhamha', 'اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ': 'Allahummaftah li abwaba rahmatik',
         'ذَهَبَ الظَّمَأُ، وَابْتَلَّتِ الْعُرُوقُ، وَثَبَتَ الْأَجْرُ إِنْ شَاءَ اللهُ': "Dhahabaz-zama'u wabtallatil-uruqu wa thabatal-ajru in sha' Allah", 'لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ': 'Labbayka Allahumma labbayk'}
def _say(p, ar, en, y, a=1., x=(84, 948), ink=INK, size=124, bottom=None):
    """words to say: Arabic, the same in English letters, the meaning; all three get smaller together when they would go under bottom"""
    f = lambda z: ImageFont.truetype(str(H / AMIRI), z * 2); g = lambda z: (lambda w: f(z).getlength(w, direction='rtl', language='ar') / 2); c = (x[0] + x[1]) / 2; w = x[1] - x[0]
    while size > 76 and (len(wrap(ar, w, g(size))) > 2 or g(size)(ar) > w and size > 100 and len(ar) < 34): size -= 4
    for k in (1., .94, .88, .82, .76):
        s = int(size * k); A = wrap(ar, w, g(s)); A = even(ar, w, len(A), g(s)) if len(A) > 1 else A; y1 = y + (len(A) - 1) * s * 1.5 + low_of(A[-1], AMIRI, s) + 34 * k; z1, T1 = fit(SOUND[ar], w, int(54 * k), 2, low=min(42, int(54 * k))); y2 = y1 + len(T1) * z1 * 1.05 + 18 * k; z2, T2 = fit(en, w, int(50 * k), 2, low=min(42, int(50 * k))); end = y2 + len(T2) * z2 * 1.05
        if bottom is None or end <= bottom: break
    p.text('|'.join(A), (c, y), s, ink, ar=True, anchor='ma', fnt=AMIRI, lead=1.5, alpha=a); p.text('|'.join(T1), (c, y1), z1, ink, 800, anchor='ma', alpha=a); p.text('|'.join(T2), (c, y2), z2, SAGE, 800, anchor='ma', alpha=a); return end
Panel.say = _say
def verse(p, l, t, y, size=118, ink=INK, x=(84, 948), lead=1.75):
    """words of the Qur'an, printed slowly from right to left, nothing else moves"""
    f = lambda z: ImageFont.truetype(str(H / '../noor-kalima/AmiriQuran-Regular.ttf'), z * 2); w, c = x[1] - x[0], (x[0] + x[1]) / 2; g = lambda z: (lambda s: f(z).getlength(s, direction='rtl', language='ar') / 2); txt = re.sub(r'\s+(?=[\u06D6-\u06ED])', '\ue000', l.ar)  # a pause sign stays with its word, never alone at the start of a line
    while size > 70 and len(wrap(txt, w, g(size))) > 4: size -= 4
    A = [q.replace('\ue000', '') for q in wrap(txt, w, g(size))]; p.text('|'.join(A), (c, y), size, ink, ar=True, anchor='ma', fnt='../noor-kalima/AmiriQuran-Regular.ttf', lead=lead, alpha=soft(t, 0, .9)); y += (len(A) - 1) * size * lead + low_of(A[-1], '../noor-kalima/AmiriQuran-Regular.ttf', size) + 44; z, T = fit(l.en, w, 58, 4, low=44); p.text('|'.join(T), (c, y), z, SAGE, 800, anchor='ma', alpha=soft(t, .7, 1.6), lead=1.12); y += len(T) * z * 1.12 + 22
    p.text(l.ref, (c, y), 38, ink, 700, anchor='ma', alpha=soft(t, .7, 1.6)); return y
# the ways a page turns; all take (this page, next page, how far 0..1, number of the next page)
def shade(img, g): return img * g
def strip(a, b, x, n=0):
    """one long strip of paper folded like a fan: it runs past, and every fold catches the light"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    d = int(round(x * W)); out = np.empty_like(a); out[:, :W - d] = a[:, d:]; out[:, W - d:] = b[:, :d]; X = np.arange(W) - (W - d); k = np.sin(np.pi * x); g = 1 - .20 * k * np.exp(-np.maximum(X, 0) / 210.) * (X >= 0) - .10 * k * np.exp(np.minimum(X, 0) / 120.) * (X < 0); return out * g[None, :, None]
def gate(a, b, x, n=0):
    """two paper doors open from the middle"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    F = 2400.; t = np.radians(x * 96); out = b * (.62 + .38 * x); c, z = W / 2 * np.cos(t), -W / 2 * np.sin(t); pr = lambda X, Y: ((X - W / 2) * F / (F + z) + W / 2, (Y - HT / 2) * F / (F + z) + HT / 2)
    if c > 0:
        for s in (0, 1):
            e = c if s == 0 else W - c; quad = [(0, 0), pr(e, 0), pr(e, HT), (0, HT)] if s == 0 else [pr(e, 0), (W, 0), (W, HT), pr(e, HT)]; h = a[:, :W // 2] if s == 0 else a[:, W // 2:]; out = warp2(h, quad, out, 1 - .35 * np.sin(t))
    return out
def warp2(img, quad, out, light):
    h, w = img.shape[:2]; K = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad)); q = cv2.warpPerspective(img.astype(f32), K, (W, HT), flags=cv2.INTER_LINEAR); m = cv2.warpPerspective(np.ones((h, w), f32), K, (W, HT))[..., None]; return out * (1 - m) + q * light * m
def unroll(a, b, x, n=0):
    """the next page is rolled out over this one from the top, like a small carpet"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    r = 74 * (1 - .55 * x); y = x * (HT + 2 * r) - r; Y = np.arange(HT, dtype=f32); out = np.where((Y < y)[:, None, None], b, a); u = (Y - y) / r; m = np.abs(u) < 1; ang = np.arcsin(np.clip(u, -1, 1)); g = np.where(m, .60 + .46 * np.cos(ang + .5), 1); back = PAPER * .93 * GRAIN; out = np.where(m[:, None, None], back * g[:, None, None], out)
    d = np.where(u >= 1, 1 - .42 * np.exp(-(u - 1) * r / 46), np.where(u <= -1, 1 - .16 * np.exp((u + 1) * r / 30), 1)); return out * d[:, None, None]
def booklet(a, b, x, n=0):
    """a page of a bound booklet turns over its left edge"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    F = 2600.; t = np.radians(x * 100); X, Z = W * np.cos(t), -W * np.sin(t); f = F / (F + Z); e = (X - W / 2) * f + W / 2; y0, y1 = HT / 2 - HT / 2 * f, HT / 2 + HT / 2 * f; sh = np.clip((np.arange(W) - e) / 300, 0, 1); out = b * (1 - .38 * (1 - x) * (1 - sh))[None, :, None]
    return warp2(a, [(0, 0), (e, y0), (e, y1), (0, HT)], out, 1 - .30 * np.sin(t)) if e > 2 else out
def tag(a, b, x, n=0, bg=None):
    """a sewn label swings round to its other side"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    F = 3000.; t = np.radians(x * 180); c, z = np.cos(t), np.sin(t); im = a if c > 0 else b; h = abs(c) * W / 2; out = TABLE.copy() if bg is None else bg.copy(); q = []
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): Z = sx * W / 2 * z * (1 if c > 0 else -1); f = F / (F + Z + 260 * z); q.append((W / 2 + sx * h * f, HT / 2 + sy * HT / 2 * f))
    return warp2(im, q, out, 1 - .34 * abs(z))
_n = cv2.GaussianBlur(np.random.default_rng(8).normal(0, 1, (HT, W)).astype(f32), (0, 0), 26); _n = _n / _n.std(); _fine = np.random.default_rng(9).random((HT, W)).astype(f32)
def dust(a, b, x, n=0, col=DUST):
    """a breath blows this page away like dust, from left to right, and the next lies under it"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    X = np.linspace(0, 1, W, dtype=f32)[None]; e = X + .10 * _n - (x * 1.7 - .35); keep = np.clip(e / .02 + .5, 0, 1)[..., None]; out = a * keep + b * (1 - keep); near = np.exp(-(np.minimum(e, 0) / .11) ** 2) * (e < 0) + np.exp(-(np.maximum(e, 0) / .03) ** 2) * (e >= 0); g = (_fine < near * .5).astype(f32); g = cv2.GaussianBlur(g, (0, 0), .8)[..., None]; k = np.clip(near[..., None] * .35 + g * .9, 0, 1); return out * (1 - k) + col * k
def spin(a, b, x, n=0):
    """a round paper dial turns under the page and brings the next picture round"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    out = TABLE.copy(); c = (W / 2, HT + 900.)
    for im, g in ((a, -x * 62), (b, (1 - x) * 62)):
        K = cv2.getRotationMatrix2D(c, -g, 1); q = cv2.warpAffine(im.astype(f32), K, (W, HT), flags=cv2.INTER_LINEAR); m = cv2.warpAffine(np.ones((HT, W), f32), K, (W, HT))[..., None]; out = out * (1 - m) + q * m
    return out
def tear(a, b, x, n=0):
    """this coupon is torn off along its holes and drops away"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    k = x ** 1.6; K = cv2.getRotationMatrix2D((0, HT), -k * 26, 1); K[1, 2] += k * HT * 1.12; K[0, 2] += k * 160; q = cv2.warpAffine(a.astype(f32), K, (W, HT)); m = cv2.warpAffine(np.ones((HT, W), f32), K, (W, HT)); s = cv2.GaussianBlur(np.roll(m, (-16, 10), (0, 1)), (0, 0), 26)[..., None]; out = b * (1 - .34 * s); return out * (1 - m[..., None]) + q * m[..., None]
# things drawn with the pen
def poly(p, pts, col, line=5., alpha=1., close=True):
    m = np.zeros((HT * SS, W * SS), np.uint8); q = np.asarray(pts, float); cv2.fillPoly(m, [np.int32(q * SS * 8)], 255, cv2.LINE_AA, 3)
    if col is not None: p.stamp(m, col, alpha=alpha)
    if line: p.line(np.vstack([q, q[:1]]) if close else q, line, alpha=alpha)
    return p
def shaded(p, pts, col, dot, light=(-.4, -.6), depth=60, pitch=10., line=5., most=.5):
    """a flat shape with printed dots getting denser away from the light"""
    m = np.zeros((HT * SS, W * SS), np.uint8); q = np.asarray(pts, float); cv2.fillPoly(m, [np.int32(q * SS * 8)], 255, cv2.LINE_AA, 3); p.stamp(m, col); y0, y1, x0, x1 = (int(v) for v in (max(q[:, 1].min() - 4, 0), min(q[:, 1].max() + 4, HT), max(q[:, 0].min() - 4, 0), min(q[:, 0].max() + 4, W)))
    if y1 > y0 and x1 > x0:
        yy, xx = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(f32) / SS; l = unit(light); d = -((xx - q[:, 0].mean()) * l[0] + (yy - q[:, 1].mean()) * l[1]); s = np.clip(d / depth * .5, 0, 1) * most; D = dots(s.astype(f32), pitch * SS, 45, (x0 * SS, y0 * SS)); z = np.zeros_like(m); z[y0 * SS:y1 * SS, x0 * SS:x1 * SS] = (D * 255 * (m[y0 * SS:y1 * SS, x0 * SS:x1 * SS] > 127)).astype(np.uint8); p.stamp(z, dot)
    return p.line(np.vstack([q, q[:1]]), line) if line else p
def ring(xy, r, a=0, b=360, n=72, ry=None): t = np.radians(np.linspace(a, b, n)); return np.stack([xy[0] + np.cos(t) * r, xy[1] + np.sin(t) * (r if ry is None else ry)], 1)
def rrect(x0, y0, x1, y1, r): return np.vstack([ring((x1 - r, y0 + r), r, -90, 0, 10), ring((x1 - r, y1 - r), r, 0, 90, 10), ring((x0 + r, y1 - r), r, 90, 180, 10), ring((x0 + r, y0 + r), r, 180, 270, 10)])
def drop(p, xy, r, col=BLUE, line=4.5):
    """a drop of water, its point up"""
    t = np.linspace(0, 2 * np.pi, 60); x = xy[0] + r * .78 * np.sin(t) * np.sin(t / 2) ** 1.3; y = xy[1] - r * np.cos(t) * 1.0; poly(p, np.stack([x, y], 1), col, line); return p.line(ring((xy[0], xy[1] + r * .25), r * .42, 100, 170, 12), line * .8, WHITE)
def stream(p, a, b, w, t, k=1., col=BLUE):
    """running water from a point down to a point: k = how far it has come; short light strokes run down in it"""
    a, b = np.asarray(a, float), np.asarray(b, float); n = 26; u = np.linspace(0, k, n)[:, None]; c = a + (b - a) * u; s = unit(b - a); q = np.array([-s[1], s[0]]); wob = (1 + .10 * np.sin(u * 17 - t * 11)) * w / 2 * (1 - .18 * u); L, R = c + q * wob, c - q * wob; poly(p, np.vstack([L, R[::-1]]), col, 4.5); D = np.linalg.norm(b - a) * k
    for i, o in enumerate((-.18, .16)):
        for z in np.arange((t * 620 + i * 90) % 150 - 150, D, 150):
            z0, z1 = max(z, 8), min(z + 62, D - 8)
            if z1 > z0: p.line(np.array([a + s * z0 + q * o * w, a + s * z1 + q * o * w]), 4, WHITE)
    return p
def splash(p, xy, t, r=60, n=7, col=BLUE):
    """a little crown of drops where water lands"""
    for i in range(n):
        q = ((t * 1.9 + i * .37) % 1.); a = np.radians(-90 + (i - (n - 1) / 2) * 24); d = r * (.35 + q); x = xy[0] + np.cos(a) * d; y = xy[1] + np.sin(a) * d + r * 1.3 * q * q; z = 9 * (1 - q * .7)
        if q < .92: p.disc((x, y), z + 3, INK); p.disc((x, y), z, col)
    return p
def boxed(p, box, draw, w=7, r=26, tint=None):
    """a figure in a frame: whatever draw(p) prints is cut at the frame"""
    keep = p.C.copy(); q = rrect(*box, r); m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(q * 8)], 255, cv2.LINE_AA, 3); m = (m / 255.).astype(f32)[..., None]
    if tint is not None: p.C[:] = tint * GRAIN
    draw(p); p.C = (keep * (1 - m) + p.C * m).astype(f32); return p.line(np.vstack([q, q[:1]]), w)
def detail(p, q, r, b, R, z, k=1., col=RED, w=9, extra=None):
    """a detail circle, as in a workshop manual: what lies within r of q is shown z times larger at b"""
    if k < .02: return p
    q, b = np.asarray(q, float), np.asarray(b, float); c = q + (b - q) * k; Rk = R * k; n = int(2 * Rk) + 2; xx, yy = np.meshgrid(np.arange(n), np.arange(n)); d = np.hypot(xx - Rk, yy - Rk); im = cv2.remap(p.C.astype(f32), ((xx - Rk) / z + q[0]).astype(f32), ((yy - Rk) / z + q[1]).astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); u = unit(b - q); o = np.array([-u[1], u[0]]); [p.line([q + o * r * i, c + o * Rk * i], w * .55, col) for i in (-1, 1)]
    if extra: P2 = Panel.__new__(Panel); P2.C = np.zeros((HT, W, 3), f32); P2.flush(); P2.C[:n, :n] = im[:HT, :W]; extra(P2, (Rk, Rk), k); im = P2.C[:n, :n]
    x0, y0 = int(c[0] - Rk), int(c[1] - Rk); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + n, W), min(y0 + n, HT); a = np.clip(Rk - d, 0, 1)[..., None].astype(f32)[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; p.C[Y0:Y1, X0:X1] = p.C[Y0:Y1, X0:X1] * (1 - a) + im[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * a; return p.line(ring(c, Rk), w, col)
def cup(p, x, y, s=1., level=.8, tilt=0., col=BLUE, a=1.):
    """a plain glass standing at x, y (the middle of its foot)"""
    C = p.C.copy() if a < 1 else None; h, rt, rb, e = 215 * s, 82 * s, 62 * s, .20; poly(p, [(x - rt, y - h), (x - rb, y), (x + rb, y), (x + rt, y - h)], WHITE, 0, .8)
    if level > .02: rl = rb + (rt - rb) * level; yl = y - h * level * .92; poly(p, np.vstack([ring((x, yl), rl * .95, 180, 360, 24, rl * e), ring((x, y - 6 * s), rb * .93, 0, 180, 24, rb * e)]), col, 0); poly(p, ring((x, yl), rl * .95, 0, 360, 48, rl * e), hexa('#A9D3E4') if col is BLUE else WHITE, 4)
    p.line([(x - rt, y - h), (x - rb, y)], 6); p.line([(x + rt, y - h), (x + rb, y)], 6); p.line(ring((x, y), rb, 0, 180, 24, rb * e), 6); p.line(ring((x, y - h), rt, 0, 360, 60, rt * e), 6)
    if C is not None: p.C = C * (1 - a) + p.C * a
    return p
def dimension(p, a, b, txt=None, col=RED, w=5, off=(0, -46), size=46, k=1.):
    """a measure: a line with a bar at each end"""
    a, b = np.asarray(a, float), np.asarray(b, float); u = unit(b - a); n = np.array([-u[1], u[0]]) * 16; m = (a + b) / 2; p.line([m + (a - m) * k, m + (b - m) * k], w, col); [p.line([e - n, e + n], w, col) for e in ((m + (a - m) * k), (m + (b - m) * k))]
    return p.text(txt, tuple(m + np.asarray(off, float)), size, col, 800, anchor='mm') if txt and k > .9 else p
def contour(view, v, T, field, grow=0, n=90):
    """the outline, on the page, of the part of a surface where field is above 0"""
    q = view(v); sc = .5; q = q * sc; Z = np.full((HT // 2, W // 2), 1e9); I = np.zeros(Z.shape, np.uint8); s = np.zeros(Z.shape, f32); raster(q, T, 1, np.ones(len(v), f32), Z, I, s, np.asarray(field, f32), 2); m = (I == 2).astype(np.uint8); m = cv2.GaussianBlur(m.astype(f32), (0, 0), 5) > .5
    if grow: m = cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (grow, grow)))
    c = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float) / sc; k = 25; c = np.vstack([c[-k:], c, c[:k]]); c = np.stack([np.convolve(c[:, i], np.ones(k) / k, 'same') for i in (0, 1)], 1)[k:-k]; c = np.roll(c, -int(np.argmin(c[:, 1])), 0); return np.vstack([c, c[:1]])
def bez(a, b, c, d=None, n=40):
    t = np.linspace(0, 1, n)[:, None]; a, b, c = (np.asarray(v, float) for v in (a, b, c)); return (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c if d is None else (1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * c + t ** 3 * np.asarray(d, float)
def arc(p, pts, col=RED, w=14, k=1., head=50): return p.line(pts, w, col, k, head=head)
def house(p, xy, r, col=INK):
    """the sign for Makkah's direction: a plain cube with its band, drawn like a sign on a map"""
    x, y = xy; h = r; poly(p, [(x - r, y - h * .55), (x, y - h * .95), (x, y + h * 1.0), (x - r, y + h * .6)], hexa('#23250f') if col is INK else col, 4.5); poly(p, [(x, y - h * .95), (x + r, y - h * .55), (x + r, y + h * .6), (x, y + h * 1.0)], INK, 4.5); g = lambda a, b, u, v: [(a[0], a[1] + u), (b[0], b[1] + u), (b[0], b[1] + v), (a[0], a[1] + v)]; poly(p, g((x - r, y - h * .55), (x, y - h * .95), h * .32, h * .52), GOLD, 0); return poly(p, g((x, y - h * .95), (x + r, y - h * .55), h * .32, h * .52), GOLD, 0)
LOGO = np.array(Image.open(H / 'logo.png').convert('RGBA').resize((640, 301), Image.LANCZOS), f32)
def COVER(p): m = LOGO[..., 3:] / 255; y, x = 760, (W - 640) // 2; r = np.s_[y:y + 301, x:x + 640]; p.C[r] = p.C[r] * (1 - m) + LOGO[..., :3] * m; p.text('noorcodex.com', (W / 2, 1130), 62, INK, 700, anchor='ma')
def start(P):
    """every step begins with the same figure: a film is drawn in pieces, so no picture may lean on the one drawn before it"""
    if not hasattr(P, 'begin'): P.begin = (list(P.meshes), {id(m): (m, m.field.copy(), m.alt) for m in [*P.meshes, P.arms, P.shins, P.fists]}, P.ground, P.f0.copy())
    ms, keep, P.ground, f0 = P.begin; P.meshes[:] = ms; P.f0 = f0.copy()
    for m, f, a in keep.values(): m.field, m.alt = f.copy(), a
class Body(Person):
    """the same person, on the ground: nothing sinks into the floor, a trouser leg does not follow a folded foot. sleeves='up' rolls the shirt sleeves and draws the whole bare arm; legs='up' the same for the trousers"""
    def __init__(s, sleeves=None, legs=None):
        super().__init__(); s.ground = FLOOR + .003; b = s.d['f_body']; c = s.V[b].mean(1); tr = s.meshes[2]; K = tr.K.copy()
        for q in 'LR':
            for n, i in s.i.items():
                if n.endswith('.' + q) and n.startswith(('foot', 'toe')): K[tr.K == i] = s.i[f'lowerleg02.{q}']
        tr.K = K; s.f0 = s.long = s.meshes[1].field.copy(); s.fists = s.meshes[3]; s.arms = Mesh(s, b[(s.past(c) > -.16) & (np.abs(c[:, 0]) > .2)], HAND); s.shins = Mesh(s, b[(c[:, 2] < -.28)], FOOT)
        for m in (s.arms, s.shins): m.rest = m.S @ m.V
        w = s.meshes[1]; s.cut = np.maximum(np.maximum(-.07 - w.rest[:, 2], np.where(w.rest[:, 2] > .55, .078 - np.hypot(w.rest[:, 0], (w.rest[:, 1] + .012) * .95), -1)), s.past(w.rest) + .095).astype(f32); s.pant = tr.field.copy(); s.pant_up = np.maximum(-.52 - tr.rest[:, 2], tr.rest[:, 2] - .10).astype(f32)
        if sleeves: s.sleeves(1)
        if legs: s.legs(1)
    def past(s, c):
        """how far a point of the rest body is past the elbow, along its upper arm (metres; below 0 = above the elbow)"""
        out = np.full(len(c), -9.)
        for q in 'LR': e = s.j(f'lowerarm01.{q}'); u = unit(e - s.j(f'upperarm01.{q}')); m = np.sign(c[:, 0]) == side(q); out = np.where(m & (np.abs(c[:, 0]) > .2), (c - e) @ u, out)
        return out
    def sleeves(s, up): s.meshes[1].field = s.f0 = (s.cut if up else s.long).copy(); s.meshes[3] = s.arms if up else s.fists; return s
    def legs(s, up): s.meshes[2].field = (s.pant_up if up else s.pant).copy(); s.meshes[4] = s.shins if up else s.meshes[4]; return s
    def shape(s, m): v = super().shape(m); v[:, 2] = np.maximum(v[:, 2], s.ground) if s.ground is not None else v[:, 2]; return v
    def only(s, p, view, *parts):
        """draws only some pieces of the person"""
        keep = s.meshes; s.meshes = list(parts); p.person(s, view); s.meshes = keep; return p
class Marks:
    """nails on the back of a hand and on the toes, two lines in a palm: so that nobody has to guess which side of the hand is shown"""
    def __init__(s, P):
        s.L = []; V, N = P.arms.rest, normals(P.arms.rest, P.arms.Q); top = lambda c, n, V=V: V[np.argmin(np.linalg.norm((V - c) - ((V - c) @ n)[:, None] * n, axis=1) + 9 * (((V - c) @ n) < 0))] @ n - c @ n
        t = np.linspace(0, 2 * np.pi, 19)
        for q in 'LR':
            w = P.j(f'wrist.{q}'); k2, k5 = P.j(f'finger2-1.{q}'), P.j(f'finger5-1.{q}'); pn = unit(np.cross(k2 - w, k5 - w)) * (-1 if q == 'L' else 1); rad = unit(k2 - k5)
            for f in range(1, 6):
                b = P.i[f'finger{f}-3.{q}']; a, e = P.head[b], P.tail[b]; d = unit(e - a); n = -pn if f > 1 else unit(rad * .9 - pn * .55); n = unit(n - d * (n @ d)); o = np.cross(d, n); c = a + (e - a) * (.80 if f > 1 else .72); r = top(c, n); A, B = (.0062, .0044) if f > 1 else (.0078, .0058); s.L.append((q, b, c + n * r + np.outer(np.cos(t) * A, d) + np.outer(np.sin(t) * B, o), n, 'nail'))
            b = P.i[f'wrist.{q}']; up = unit((k2 + k5) / 2 - w); L = np.linalg.norm((k2 + k5) / 2 - w); W2 = np.linalg.norm(k2 - k5) / 2
            for pts in ([(-1.15, .74), (-.5, .80), (.2, .90), (.75, 1.02)], [(1.12, .74), (.35, .66), (-.05, .42), (-.02, .16)]):  # the line under the fingers; the line round the thumb
                u = np.array(pts); g = np.linspace(0, 1, 12); X2 = PchipInterpolator(np.linspace(0, 1, len(u)), u)(g); c = w + np.outer(X2[:, 0] * W2, rad) + np.outer(X2[:, 1] * L, up); s.L.append((q, b, np.array([x + pn * top(x, pn) for x in c]), pn, 'palm'))
            for f in range(1, 6):
                b = P.i[f'toe{f}-{2 if f == 1 else 3}.{q}']; a, e = P.head[b], P.tail[b]; d = unit(np.array([0, -1, -.25])); n = unit(np.array([0, -.25, 1])); o = np.array([1., 0, 0]); c = a + (e - a) * .55; VV = P.shins.rest; A, B = (.0070, .0072) if f == 1 else (.0036, .0044); s.L.append((q, b, c + n * top(c, n, VV) + np.outer(np.cos(t) * A, d) + np.outer(np.sin(t) * B, o), n, 'toe'))
    def see(s, P, p, view, w=None, hands='LR', feet='LR'):
        """call it before the press; gives back a function that draws what can be seen"""
        out = []; z = view.k * SS
        for q, b, X, n, kind in s.L:
            if q not in (feet if kind == 'toe' else hands) or (P.R[b] @ n) @ view.f > (-.30 if kind != 'palm' else -.35): continue
            v = (X - P.head[b]) @ P.R[b].T + P.p[b]
            if kind == 'toe' and P.ground is not None: v[:, 2] = np.maximum(v[:, 2], P.ground)
            a = view(v); xy = np.int32(np.round(a[:, :2] * SS)); ok = (xy[:, 0] >= 0) & (xy[:, 0] < W * SS) & (xy[:, 1] >= 0) & (xy[:, 1] < HT * SS); vis = np.zeros(len(v), bool); vis[ok] = p.Z[xy[ok, 1], xy[ok, 0]] > a[ok, 2] * SS - .0075 * z
            if vis.mean() > (.75 if kind != 'palm' else .5): out.append((a[vis, :2] if kind == 'palm' else a[:, :2], kind))
        w = w or max(1.5, min(3.4, view.k * .0016)); return lambda: [p.line(a, w, INK, alpha=.85) for a, _ in out] and None
def person(P, p, view, *parts, outer=5.2, inner=3.3, marks=True, **kw):
    """draw, press, and mark nails and palms"""
    P.only(p, view, *(parts or P.meshes))
    if marks and not hasattr(P, 'marks'): P.marks = Marks(P)
    f = P.marks.see(P, p, view, hands=kw.pop('hands', 'LR'), feet=kw.pop('feet', 'LR')) if marks else None; p.press(outer, inner, k=view.k, **kw); f and f(); return p
def along(P, m, sd, joints):
    """for every corner of a bare limb: its way along the chain of joints, in metres from the first (rest pose), and which side it is on"""
    J = np.array([P.j(f'{n}.{sd}') for n in joints]); v = m.rest; best = np.full(len(v), 1e9); d = np.zeros(len(v)); L = 0.
    for a, b in zip(J, J[1:]): u = b - a; l = np.linalg.norm(u); k = np.clip((v - a) @ u / l ** 2, 0, 1) if not np.array_equal(b, J[-1]) else np.maximum((v - a) @ u / l ** 2, 0); r = np.linalg.norm(v - a - k[:, None] * u, axis=1); d = np.where(r < best, L + k * l, d); best = np.minimum(best, r); L += l
    return d, np.sign(v[:, 0]) == side(sd)
