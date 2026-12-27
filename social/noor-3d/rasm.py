"""Real writing for old leaves, bones, stones and boards: the words of the Qur'an, letters without dots and marks, as the first copies were written.
python3 rasm.py [name]  writes assets/rasm/<name>.png (white words on black) from text.json (Uthmani text, api.alquran.cloud, kept beside them)
Fonts: Qahiri, and Amiri for the later hand (both SIL OFL). Nothing here is made up: change ITEMS to a verse, never to loose strokes."""
import json, os, unicodedata, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'rasm')
M = dict(zip('بتثنيئفقجخذزشضظغةأإآٱؤ', 'ٮٮٮںىىڡٯححدرسصطعهااااو'))
# name: (surah, first, last, lines, width / height)
ITEMS = {'leaf_r': (20, 1, 26, 15, .74), 'leaf_l': (18, 17, 24, 15, .74), 'skin1': (96, 1, 5, 5, 1.42), 'skin2': (93, 1, 5, 4, 1.47), 'skin3': (97, 1, 5, 4, 1.47), 'last': (9, 128, 128, 4, 1.47), 'stone1': (112, 1, 4, 4, 1.71), 'stone2': (108, 1, 3, 3, 1.8), 'stone3': (103, 1, 3, 3, 1.8), 'rib1': (94, 5, 6, 1, 14), 'rib2': (55, 1, 4, 1, 14), 'rib3': (87, 1, 2, 1, 14),
         'board1': (87, 14, 19, 5, .9), 'board2': (95, 1, 8, 7, .8), 'board3': (94, 1, 8, 6, .85), 'board4': (99, 1, 8, 8, .75), 'pen': (67, 1, 1, 3, 1.6), 'uhud': (3, 152, 152, 9, .80), 'swept': ('bukhari458', 0, 0, 9, .80)}  # a name instead of a number: a report from reports.json
PEN = {'pen', 'swept'}  # written on paper in later centuries: dots kept, another hand
def rasm(t, dots=False):
    t = ''.join(c for c in unicodedata.normalize('NFC', t) if unicodedata.category(c) not in ('Mn', 'Cf', 'Lm', 'So') and c not in 'ـ' + ('' if dots else 'ء')); o = ''
    if dots: return t.replace('ٱ', 'ا')
    for i, c in enumerate(t): c = M.get(c, c); o += 'ٮ' if c in 'ںى' and i + 1 < len(t) and t[i + 1] != ' ' else c
    return o
def ayahs(s, a, b, dots=False, D={}):
    if isinstance(s, str): return [w for w in rasm(''.join(c if c.isalpha() or c == ' ' or unicodedata.category(c) == 'Mn' else ' ' for c in json.load(open(os.path.join(A, 'reports.json')))[s]), True).split()]
    p = os.path.join(A, 'text.json'); D.update(json.load(open(p)) if os.path.exists(p) and not D else {})
    if str(s) not in D: D[str(s)] = [x['text'] for x in json.load(urllib.request.urlopen(f'https://api.alquran.cloud/v1/surah/{s}/quran-uthmani'))['data']['ayahs']]; json.dump(D, open(p, 'w'), ensure_ascii=False, indent=0)
    X = D[str(s)][a - 1:b]
    if a == 1 and s not in (1, 9): X = [' '.join(X[0].split()[4:])] + X[1:]
    return ' '.join(rasm(x, dots) for x in X).split()
def draw(name, s, a, b, n, k):
    W = ayahs(s, a, b, name in PEN); w = 1500 if n > 1 else 2400; h = round(w / k); d0 = ImageDraw.Draw(Image.new('L', (8, 8))); r = np.random.default_rng(len(W)); F = os.path.join(A, 'Amiri.ttf' if name in PEN else 'Qahiri.ttf')
    def rows(fs):
        ft = ImageFont.truetype(F, fs); L = [[]]
        for x in W:
            if L[-1] and d0.textlength(' '.join(L[-1] + [x]), font=ft, direction='rtl') > w: L.append([])
            L[-1].append(x)
        return ft, L
    fs = int(h / n * (.66 if name in PEN else .84))
    while len(rows(fs)[1]) > n or max(d0.textlength(' '.join(q), font=rows(fs)[0], direction='rtl') for q in rows(fs)[1]) > w: fs -= 2
    ft, L = rows(fs); im = Image.new('L', (w, h)); d = ImageDraw.Draw(im); m = len(L)
    for i, q in enumerate(L):
        T = [d.textlength(x, font=ft, direction='rtl') for x in q]; gap = (w - sum(T)) / max(1, len(q) - 1) if i < m - 1 or sum(T) > .72 * w else fs * .3; x = w; y = h * (i + .5) / max(m, n)
        for t, v in zip(q, T): d.text((x - v, y + r.uniform(-.02, .02) * fs), t, font=ft, fill=255, direction='rtl', anchor='lm'); x -= v + gap
    im.save(os.path.join(A, name + '.png')); print(name, len(W), 'words', m, 'lines', fs)
if __name__ == '__main__':
    import sys
    for n, q in ITEMS.items():
        if len(sys.argv) < 2 or n in sys.argv[1:]: draw(n, *q)
