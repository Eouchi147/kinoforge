"""Say This: turns the table of prayers (duas.py) into films/<id>.json for window.py.
films.py <id|all>            writes the films ('all' leaves the approved dua-rain alone; asked by name it only gets the times of its take)
films.py check [id...]       ink that touches, runs out of the glass or ahead of the voice, words too wide or too low, signs the font does not have
films.py voice <id> <out.wav> lays the voices of a film exactly where its letters are written (the places are in "voice" of the film's json)
films.py font                makes Playpen-verse.ttf: the finger's letters with the three Uthmani signs they lack
Times come from the takes in ../noor-voices/takes: dua-<id>__weston (the prayer), dua-<id>-*__<voice> (first words, last words), and ../noor-voices/heard/<verse>.json for the five verses. What is not recorded yet is estimated; run it again when it is."""
import difflib, glob, itertools, json, os, re, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); V = H + '/../noor-voices/'; import duas
# how each place is lit and seen (its name, yaw and pitch are in the table): fov, exposure, and what differs from the usual glass
LOOK = {
 'door': dict(exposure=.12, bokeh=16, tint=[1.02, 1, .96], shade=.2),
 'home': dict(fov=46, exposure=.10, bokeh=16),
 'wake': dict(fov=44, exposure=.14, bokeh=16),
 'sleep': dict(exposure=.06, bokeh=20, tint=[.82, .92, 1.14]),
 'wind': dict(exposure=.12, bokeh=15, tint=[.94, .98, 1.06], rain=.6, dew=.8, slant=.42),
 'eat': dict(fov=55, exposure=.075, bokeh=14, shade=.3),
 'after': dict(exposure=.085, bokeh=15, shade=.35),
 'travel': dict(exposure=.06, bokeh=16),
 'worry': dict(exposure=.045, bokeh=18, rain=.8, wet=.4),
 'hard': dict(exposure=.09, bokeh=20, snow=1, tint=[.88, .95, 1.12]),
 'sick': dict(fov=46, exposure=.13, bokeh=15),
 'pain': dict(exposure=.09, bokeh=16, rain=.5, dew=1),
 'exam': dict(fov=46, exposure=.12, bokeh=15, drips=4),
 'parents': dict(exposure=.12, bokeh=15, shade=.2),
 'children': dict(exposure=.10, bokeh=15, dew=1, shade=.3),
 'decide': dict(fov=70, exposure=.11, bokeh=14),
 'angry': dict(exposure=.10, bokeh=17),
 'mosque': dict(exposure=.09, bokeh=16),
 'moon': dict(exposure=.08, bokeh=13, moon=[312, 31, 1.5, 107, 9]),
 'iftar': dict(exposure=.13, bokeh=18),
 'qadr': dict(fov=55, exposure=.07, bokeh=9, tint=[.8, .92, 1.2]),
 'new': dict(fov=34, exposure=.10, bokeh=15, shade=.4),
 'character': dict(exposure=.14, bokeh=18),
 'debt': dict(exposure=.06, bokeh=20),
 'sin': dict(exposure=.17, bokeh=17),
 'dead': dict(exposure=.08, bokeh=15),
 'morning': dict(exposure=.11, bokeh=16),
 'both': dict(exposure=.09, bokeh=15),
 'heart': dict(exposure=.035, bokeh=22, shade=.35, tint=[.96, 1, 1.1]),
}
bare = lambda s: re.sub(r'[^\u0621-\u063a\u0641-\u064a]', '', s.replace('ٱ', 'ا').replace('ىٰ', 'ى')); KEYS = str.maketrans('أإآؤئىة', 'اااويية'); key = lambda s: bare(s).translate(KEYS)
ROWS = dict(home=(1, 1), sleep=(1, 1, 2), wind=(2, 2, 3, 4), travel=(2, 3, 2, 2), worry=(2, 2, 2, 1), hard=(4, 1, 1), pain=(1, 2, 4, 1), exam=(3, 1, 2, 1), parents=(1, 1, 2, 1), children=(3, 2, 1, 2), mosque=(1, 2, 2), new=(1, 2, 2), character=(1, 1, 1), debt=(2, 3, 2, 2), sin=(1, 2, 4), morning=(1, 1, 2), both=(2, 3, 3, 3))  # words in each row, where the table's rows would be too small to read; never a break inside "no god but God"
font_of = lambda d: 'Playpen-verse.ttf' if d['verse'] else 'Playpen.ttf'

# ---- the glass: which words stand in which row, how big, how high
KW = dict(direction='rtl', language='ar'); WIDE, TOP = 770, 235
def pen(name, s, wt): f = ImageFont.truetype(f'{H}/{name}', int(s)); f.set_variation_by_axes([wt]); return f
weight = lambda s: int(np.clip(520 * (235 / s) ** .9, 480, 760))  # one finger: small letters are not written thinner
roomy = lambda ws: [w.replace('رِنِ', 'رِ\u2009نِ') for w in ws]  # as window.py draws it
def size_row(name, ws, cap):
    s = cap; ws = roomy(ws)
    for _ in range(4): f = pen(name, s, weight(s)); s = min(cap, s * WIDE / (sum(f.getlength(w, **KW) for w in ws) + .3 * s * (len(ws) - 1)))
    return s
def ink(name, ws, s): ws = roomy(ws); f = pen(name, s, weight(s)); b = [f.getbbox(w, anchor='ls', **KW) for w in ws]; return min(x[1] for x in b), max(x[3] for x in b)
def layout(d, bottom):
    name = font_of(d); w = ' '.join(d['rows']).split(); c = list(itertools.accumulate(ROWS.get(d['id'][4:]) or [len(r.split()) for r in d['rows']])); assert c[-1] == len(w); rows = [tuple(w[a:b]) for a, b in zip((0, *c), c)]
    s = [size_row(name, x, 300) for x in rows]; s = [min(x, 1.28 * min(s)) for x in s]; k = 1.
    for _ in range(4): b = [ink(name, x, y * k) for x, y in zip(rows, s)]; h = sum(y1 - y0 for y0, y1 in b) + .13 * k * sum(s) / len(s) * (len(rows) - 1); k *= min(1, (bottom - TOP) / h)
    s = [int(x * k) for x in s]; b = [ink(name, w, x) for w, x in zip(rows, s)]; g = .13 * sum(s) / len(s); h = sum(y1 - y0 for y0, y1 in b) + g * (len(rows) - 1); g += min(70, max(0, bottom - TOP - h) * .5 / max(1, len(rows) - 1)) if len(rows) > 1 else 0; h = sum(y1 - y0 for y0, y1 in b) + g * (len(rows) - 1); y = TOP + (bottom - TOP - h) * .5; out = []
    for w, x, (y0, y1) in zip(rows, s, b): out.append(dict(y=round(y - y0), size=x, weight=weight(x), words=list(w))); y += y1 - y0 + g
    return out

# ---- the English words: at most 820 wide, nothing below 1580
def bri(s): f = ImageFont.truetype(H + '/../noor-kalima/Bricolage.ttf', s); f.set_variation_by_axes([{b'Weight': 600, b'Width': 100}.get(x['name'], min(s, 96)) for x in f.get_variation_axes()]); return f
def wide(l, s, F={}): f = F.setdefault(s, bri(s)); return f.getlength(l.replace('ﷺ', '')) + (1.3 * s if 'ﷺ' in l else 0)
LOOSE = 'are was i a an the to and or for in of my his your be is it if he him you who with from on at so no what when his'.split()
def wrap(t):  # the table's own lines if they fit; else the breaks that follow the sentence
    L = t.split('|')
    for s in (58, 54):
        if max(wide(l, s) for l in L) <= 820: return '|'.join(L), s
    w = t.replace('|', ' ').split(); best = None
    for n, s in ((3, 56), (3, 52), (4, 54), (4, 50)):
        for c in itertools.combinations(range(1, len(w)), n - 1):
            L = [' '.join(w[a:b]) for a, b in zip((0, *c), (*c, len(w)))]; W = [wide(l, s) for l in L]
            if max(W) > 820: continue
            cost = (max(W) - min(W)) / 820 * .5 + sum(0 if l[-1] in '.:' else .12 if l[-1] == ',' else .8 if l.split()[-1].lower() in LOOSE else .2 if m.split()[0].lower() in LOOSE else .45 for l, m in zip(L, L[1:])) + (58 - s) * .02 + .25 * (n - 3) + .5 * sum(bool(re.search(r'[.:] \S+$', l)) for l in L)
            if best is None or cost < best[0]: best = cost, '|'.join(L), s
    return best[1:]
def say(t0, t1, text, src=''): t, s = wrap(text); return [round(t0, 2), round(t1, 2), t, src, 1536 - round(s * 1.276) * len(t.split('|')), s]

# ---- the voices
take = lambda n: json.load(open(f'{V}takes/{n}.json')) if os.path.exists(f'{V}takes/{n}.json') else None
plain = lambda s: re.sub(r'[^a-z ]', '', s.lower().replace('|', ' ').replace('ﷺ', '')).split()
def narrator(i, text, last):  # the take of this line: by its words, or by its order when the wording has changed since
    T = [(os.path.basename(f)[:-5], json.load(open(f))) for f in sorted(glob.glob(f'{V}takes/{i}-*__*.json'))]; T = [t for t in T if not t[0].endswith('__weston')]
    if not T: return None, len(plain(text)) / 2.45 + .35
    n, j = max(T, key=lambda t: (difflib.SequenceMatcher(None, plain(t[1]['text']), plain(text)).ratio(), t[0] == T[-1 if last else 0][0])); return n, j['duration']
def align(words, heard):  # when each written word is said: letter by letter, because the machine that listened joins and misspells words
    t = ''.join(key(w) for w in words); h, T = '', []
    for n, (a, b, w) in enumerate(heard):  # the machine counts a pause to the word after it: nobody needs more than .28 s a letter and half a second
        k = key(w); most = .28 * len(k) + .5; a, b = (a, min(b, a + 1.3 * most)) if n == len(heard) - 1 else (max(a, b - most), b); T += [(a + (b - a) * j / len(k), a + (b - a) * (j + 1) / len(k)) for j in range(len(k))]; h += k
    B, E = np.full(len(t), np.nan), np.full(len(t), np.nan)
    for a, b, n in difflib.SequenceMatcher(None, t, h, False).get_matching_blocks():
        for j in range(n): B[a + j], E[a + j] = T[b + j]
    ok = ~np.isnan(B); assert ok.mean() > .6, ('the take says something else', ' '.join(words), h); x = np.arange(len(t)); B, E = np.interp(x, x[ok], B[ok]), np.interp(x, x[ok], E[ok]); out, p = [], 0
    for w in words: n = len(key(w)); out.append([float(B[p]), float(E[p + n - 1])]); p += n
    return out
def sound(path):  # loudness every 10 ms, to cut where it is quietest
    a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); return np.sqrt((a[:len(a) // 160 * 160].reshape(-1, 160) ** 2).mean(1))
def quiet(e, t, r=.14): a, b = max(0, int((t - r) * 100)), int((t + r) * 100); return (a + int(np.argmin(np.convolve(e, np.ones(5) / 5, 'same')[a:b]))) / 100 if e is not None and len(e[a:b]) else t
READER = 'aaqib'  # who recites: heard/aaqib-<verse>.json holds when he says each word
START = {'043013': 12.775, '017024': 6.45, '020025': 1.015}  # the prayer begins inside his breath: the sound starts at the quietest moment just before its first letter
LEAD = {'002201': 'وَمِنْهُم مَّن يَقُولُ|But among them|is he who says,', '025074': 'وَٱلَّذِينَ يَقُولُونَ|And those who say,'}  # words of the verse before the prayer that he says in the same breath: they are heard, and shown below the glass
TAIL = {'025074': ('وجعلنا', 'وَٱجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا|and make us an example|for the righteous.')}  # and words after it
PACE = .88  # the speaker, a little slower: people say it with him. A reciter is never slowed, cut inside or stopped before the end of his verse
def timing(d, rows, t):  # rows: lists of words; t: when the prayer begins. Gives [start, end] of the ink of every word, the voice's pieces, and when both are done
    words = [w for r in rows for w in r]; times, voice, ends = [], [], t; need = lambda w: .105 * len(bare(w)) + .16  # a finger cannot write faster
    if d['verse']:
        s, a = d['verse'].split(':'); a = a.split('-'); at = t; left = list(words)
        for n in range(int(a[0]), int(a[-1]) + 1):  # one recording a verse
            v = f'{int(s):03d}{n:03d}'; h = json.load(open(f'{V}heard/{READER}-{v}.json')); mine = d['rows'][n - int(a[0])].split() if len(a) > 1 else left
            hk = ''.join(key(x[2]) for x in h); mk = ''.join(key(w) for w in mine); i = difflib.SequenceMatcher(None, hk, mk, False).find_longest_match(); skip = i.a - i.b; c = 0; first = 0
            while c < skip - 1: c += len(key(h[first][2])); first += 1
            g = align(mine, h[first:]); cut = max(h[first][0] - .04, g[0][0] - .3) if first else 0; cut = START.get(v, 0 if v in LEAD else cut)  # his words before the prayer are left out, and the breath after them
            voice.append(dict(verse=v, reciter=READER, start=round(cut, 2), stop=None, at=round(at, 2))); times += [[at + x - cut, at + y - cut] for x, y in g]; lead = at + h[first][0] - cut if v in LEAD else 0; d['lead'] = [at, lead, LEAD[v]] if lead else d.get('lead'); d['tail'] = [at + next(x[0] for x in h if key(x[2])[:3] == key(TAIL[v][0])[:3]) - cut, at + h[-1][1] - cut, TAIL[v][1]] if v in TAIL else d.get('tail'); ends = at + h[-1][1] - cut; at = ends + .35; left = left[len(mine):]
        out, p = [], t
        for w, (x, y) in zip(words, times): x = max(x + .05, p + .03); p = max(y + .08, x + need(w)); out.append([x, p])
        return out, voice, max(ends, p)
    j = take(d['id'] + '__weston'); mp3 = f"{V}takes/{d['id']}__weston.mp3"
    if j: g = align(words, j['words']); e = sound(mp3) if os.path.exists(mp3) else None
    else:
        g, x = [], .1
        for w in words: y = x + .085 * len(bare(w)) + .1; g.append([x, y]); x = y + .02
        e = None
    out, k, at = [], 0, t
    for n, r in enumerate(rows):  # row by row: he says it, the finger follows, he waits for the finger
        q = g[k:k + len(r)]; a = quiet(e, (g[k - 1][1] + q[0][0]) / 2) if k else max(0, q[0][0] - .1); b = quiet(e, (q[-1][1] + g[k + len(r)][0]) / 2) if k + len(r) < len(g) else (j['duration'] if j else q[-1][1] + .1); p = at
        voice.append(dict(take=d['id'] + '__weston', start=round(a, 2), stop=round(b, 2), at=round(at, 2), tempo=PACE, **({} if j else {'estimated': True})))
        for w, (x, y) in zip(r, q): x = max(at + (x - a) / PACE + .05, p + .03); p = max(at + (y - a) / PACE + .08, x + need(w)); out.append([x, p])
        ends = max(p, at + (b - a) / PACE); at = max(p + .12, at + (b - a) / PACE + .3); k += len(r)
    return out, voice, ends

def film(d):
    i = d['id'].split('-', 1)[1]; n1, D1 = narrator(d['id'], d['first'], False); n2, D2 = narrator(d['id'], d['last'], True); en = lambda s: len(plain(s)); L = dict(LOOK.get(i, {}))
    means, zm = wrap(d['means']); bottom = 1536 - round(zm * 1.276) * len(means.split('|')) - 105; F = dict(total=0, seed=5)
    if i == 'rain':  # the approved film: only its times may follow the voice
        F = json.load(open(H + '/films/dua-rain.json')); rows = [dict(r, words=[w[0] for w in r['words']]) for r in F['rows']]
    else: rows = layout(d, bottom)
    t0, t1 = .4, .4 + max(2.1, D1 + .45, en(d['first']) / 2.8 + .8); g, voice, done = timing(d, [r['words'] for r in rows], t1 + .25); g = iter(g)
    for r in rows: r['words'] = [[w, *[round(x, 2) for x in next(g)]] for w in r['words']]
    ink_end = rows[-1]['words'][-1][2]; hold = max(4.2, .62 * len(' '.join(d['rows']).split()) + 1.2, en(d['means']) / 2.7 + 1.4, done - ink_end + .8); melt = (d['tail'][1] - .6 if d.get('tail') else ink_end) + hold; a = melt + .9; b = a + max(2.9, D2 + .5, en(d['last']) / 2.7 + 1); r2 = lambda x: round(float(x), 2)
    if n1: voice.insert(0, dict(take=n1, start=0, stop=D1, at=r2(t0 + .05)))
    if n2: voice.append(dict(take=n2, start=0, stop=D2, at=r2(a + .1)))
    F.update(total=r2(b + 3.6), melt=r2(melt), end=r2(b + .2), rows=rows, say=[say(t0, t1, d['first']), say((d['tail'][1] if d.get('tail') else ink_end) + .4, melt - .15, d['means'], d['src']), say(a, b, d['last'], d['src'])], voice=voice, estimated=not (n1 and n2 and (d['verse'] or take(d['id'] + '__weston'))))
    if i == 'rain': return F
    if d.get('lead'): F['say'].append([r2(d['lead'][0] + .1), r2(d['lead'][1] - .1), d['lead'][2], '', 1388, 58])
    if d.get('tail'): F['say'].append([r2(d['tail'][0]), r2(d['tail'][1] + .2), d['tail'][2], '', 1436, 58])
    P = dict(hdr=f"/tmp/hd8/{d['sky']}_8k.hdr", fov=L.pop('fov', 42), yaw=d['yaw'], pitch=d['pitch'], exposure=L.pop('exposure')); P.update({k: L.pop(k) for k in ('tint', 'bokeh', 'wet', 'glow', 'peak', 'moon') if k in L})
    F.update(dict(seed=11 + list(LOOK).index(i), rain=0, dew=.45, breath=.2, place=P, room=[.05, .055, .062], fog=1.1, read=.1, refog=.1, dusk=.62, drips=9, loose=5, dry=max(r['y'] for r in rows) + 130)); F.update(L)
    if d['verse']: F['font'] = font_of(d)
    return F

def check(d, F):
    bad = []; name = F.get('font', 'Playpen.ttf'); from_font = set(__import__('fontTools.ttLib', fromlist=['x']).TTFont(f'{H}/{name}').getBestCmap()); said = ' '.join(w[0] for r in F['rows'] for w in r['words']); import cv2
    if said != ' '.join(' '.join(d['rows']).split()): bad.append('the glass does not say the prayer')
    bad += [f'no {hex(ord(c))} in {name}' for c in set(said) if ord(c) not in from_font]; M = []
    for n, r in enumerate(F['rows']):  # the same places as in window.py
        f = pen(name, r['size'], r.get('weight', 520)); gap = .3 * r['size']; ws = roomy([w[0] for w in r['words']]); L = [f.getlength(w, **KW) for w in ws]; x = 540 + (sum(L) + gap * (len(L) - 1)) / 2
        for w, l in zip(ws, L): im = Image.new('L', (1080, 1920)); ImageDraw.Draw(im).text((x - l, r['y']), w, font=f, fill=255, anchor='ls', **KW); M.append((w, np.array(im) > 90)); x -= l + gap
    for (a, m), (b, q) in itertools.combinations(M, 2):
        g = float(np.where(q, cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5), 1e9).min())
        if g < 12: bad.append(f'{a} and {b} are {g:.0f} px apart')
    ys, xs = np.nonzero(np.any([m for _, m in M], 0)); z = 1.09; X = [540 + (v - 540) * z for v in (xs.min(), xs.max())]; Y = [960 + (v - 960) * z for v in (ys.min(), ys.max())]; top = F['say'][1][4] - 30
    if X[0] < 60 or X[1] > 970: bad.append(f'ink from {X[0]:.0f} to {X[1]:.0f} across')
    if Y[0] < 120 or Y[1] > top - 25: bad.append(f'ink from {Y[0]:.0f} to {Y[1]:.0f} down, words start at {top}')
    for e in F['say']:
        if max(wide(l, e[5] if len(e) > 5 else 58) for l in e[2].split('|') if l[0] < '\u0600') > 822: bad.append('too wide: ' + e[2])
    W = [w for r in F['rows'] for w in r['words']]; n = len(' '.join(d['rows']).split())
    if any(b[1] < a[2] for a, b in zip(W, W[1:])): bad.append('two words are written at once')
    if F['say'][1][1] - W[-1][2] < max(4.2, .62 * n + 1.2) - .16: bad.append('too little time to say it')
    if re.search('[\u2014\u2013]|\\.\\.\\.', json.dumps(F['say'], ensure_ascii=False)): bad.append('a dash')
    return bad

def voice(F, out):  # every piece at its time, slowed as noted; verses need /tmp/<sura+ayah>.mp3, which listen.py leaves there
    a = np.zeros(int(F['total'] * 48000), np.float32)
    for v in F['voice']:
        p = f"/tmp/{v['verse']}.mp3" if 'verse' in v else f"{V}takes/{v['take']}.mp3"
        if not os.path.exists(p): print('missing', p); continue
        c = ['-ss', str(v['start'])] + (['-to', str(v['stop'])] if v['stop'] else []); x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', *c, '-i', p, '-af', f"atempo={v.get('tempo', 1)}", '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy(); n = min(600, len(x) // 2); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); i = int(v['at'] * 48000); x = x[:len(a) - i]; a[i:i + len(x)] += x
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', out], input=a.tobytes(), check=True)

def font():  # Playpen Sans Arabic (OFL, no reserved name) has no open tanween (upper stroke forward, lower stroke back, as in the Madinah mushaf; Tanzil writes it as tanween + a small meem) and no small waw
    from fontTools.ttLib import TTFont; from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent; import copy
    f = TTFont(H + '/Playpen.ttf'); g, m, gv = f['glyf'], f['hmtx'], f['gvar'].variations
    for n in ('uni064B', 'uni064D'): lo, up = sorted(g[n].components, key=lambda c: c.y); lo.x -= 62; up.x += 62; g[n].recalcBounds(g)
    w = GlyphComponent(); w.glyphName, w.x, w.y, w.flags = 'uni0648', 40, 40, 0x0002 | 0x0008; w.transform = [[.56, 0], [0, .56]]; G = Glyph(); G.numberOfContours = -1; G.components = [w]; empty = Glyph(); empty.numberOfContours = 0
    f.setGlyphOrder(f.getGlyphOrder() + ['uni06E5', 'uni06ED'])
    for n, x, a in (('uni06E5', G, int(461 * .56 + 60)), ('uni06ED', empty, 0)): g.glyphs[n] = x; x.recalcBounds(g); m[n] = (a, getattr(x, 'xMin', 0) or 0); gv[n] = []
    g.glyphOrder = f.getGlyphOrder()
    for t in f['cmap'].tables:
        if t.isUnicode(): t.cmap.update({0x6e5: 'uni06E5', 0x6ed: 'uni06ED', 0x6e2: 'uni06ED'})
    if f['GDEF'].table.GlyphClassDef: f['GDEF'].table.GlyphClassDef.classDefs.update({'uni06ED': 3, 'uni06E5': 1})
    for r in f['name'].names:
        if r.nameID in (1, 3, 4, 16): r.string = r.toUnicode().replace('Playpen Sans Arabic', 'Playpen Verse').replace('Playpen Sans', 'Playpen Verse')
        if r.nameID == 6: r.string = 'PlaypenVerse'
    f.save(H + '/Playpen-verse.ttf'); print('Playpen-verse.ttf')

if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]; norm = lambda x: x if x.startswith('dua-') else 'dua-' + x; load = lambda i: json.load(open(f'{H}/films/{i}.json'))
    if c == 'font': font()
    elif c == 'voice': voice(load(norm(a[0])), a[1])
    elif c == 'check':
        B = {i: check(duas.ALL[i], load(i)) for i in (map(norm, a) if a else duas.ALL)}; [print('LOOK' if b else 'ok  ', i, '; '.join(b)) for i, b in B.items()]; sys.exit(any(B.values()))
    else:
        for i in ([i for i in duas.ALL if i != 'dua-rain'] if c == 'all' else [norm(c)]):
            if i == 'dua-rain' and not take('dua-rain__weston'): sys.exit('dua-rain is the approved film: nothing to do before its take is there')
            F = film(duas.ALL[i]); json.dump(F, open(f'{H}/films/{i}.json', 'w'), ensure_ascii=False, indent=1); print(i, F['total'], 's', len(F['rows']), 'rows', [r['size'] for r in F['rows']], 'estimated' if F['estimated'] else 'with the voices')
