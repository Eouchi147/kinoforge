"""Kalima: from a script and its voice to the film's json. film.py <film|all> writes films/<film>.json and prints where each line of voice and the recitation go.
A line not recorded yet gets guessed times. The verse is always a real reciter (Ali al-Hudhaify), alone."""
import json, re, sys, os, difflib
H = os.path.dirname(os.path.abspath(__file__)); BARE = lambda s: re.sub('[\u0610-\u061a\u064c-\u0652\u0670\u06d6-\u06ed]', '', s)  # keeps the double fatha
KEY = lambda s: re.sub('[^\u0621-\u064a]', '', BARE(s).replace('\u064b', '')).translate(str.maketrans('أإآىة', 'ااايه'))
# word = what is written in gold; draw = picture after (line of the script, sentence); verse = after which line, the text, the cut of the recitation, words in English, reference
FILMS = {
 'kalima': dict(word='الصمد', draw={(2, 1): 'tent', (4, 1): 'raincloud', (5, 1): 'birds', (6, 1): 'doors'}, verse=(6, ['ٱللَّهُ ٱلصَّمَدُ'], '112002', .56, 2.92, 'Allah, the Eternal Refuge', "Qur'an 112:2")),
 'kalima-hamd': dict(word='الحمد لله', draw={(2, 0): 'gift', (4, 0): 'table', (6, 2): 'scale'}, verse=(5, ['ٱلْحَمْدُ لِلَّهِ', 'رَبِّ ٱلْعَٰلَمِينَ'], '001002', .66, 6.35, 'All praise is for Allah,|Lord of all the worlds.', "Qur'an 1:2")),
 'kalima-rahma': dict(word='الرحمن الرحيم', draw={(2, 2): 'rainland', (4, 1): 'seed', (7, 1): 'dawn'}, verse=(3, ['وَكَانَ بِٱلْمُؤْمِنِينَ', 'رَحِيمًۭا'], '033043', 13.88, 17.32, 'And He is ever merciful|to the believers.', "Qur'an 33:43")),
 'kalima-salam': dict(word='السلام عليكم', draw={(0, 0): 'shop', (4, 1): 'tea', (8, 1): 'ajar'}, verse=(6, ['سَلَٰمٌۭ قَوْلًۭا', 'مِّن رَّبٍّۢ رَّحِيمٍۢ'], '036058', .24, 6.69, 'Peace: a word|from a merciful Lord.', "Qur'an 36:58")),
 'kalima-subhan': dict(word='سبحان الله', draw={(2, 0): 'swim', (4, 1): 'peaks', (5, 0): 'whale', (7, 1): 'boat'}, verse=(5, ['فَنَادَىٰ فِى ٱلظُّلُمَٰتِ', 'أَن لَّآ إِلَٰهَ إِلَّآ أَنتَ', 'سُبْحَٰنَكَ إِنِّى كُنتُ', 'مِنَ ٱلظَّٰلِمِينَ'], '021087', 13.17, 29.70, 'He called out in the darkness: there is no|god but You. Glory be to You.|I was one of those who did wrong.', "Qur'an 21:87")),
 'kalima-taqwa': dict(word='التقوى', draw={(2, 1): 'thorns', (5, 1): 'coat', (6, 1): 'pack', (7, 1): 'steps'}, verse=(6, ['وَتَزَوَّدُوا۟', 'فَإِنَّ خَيْرَ ٱلزَّادِ', 'ٱلتَّقْوَىٰ'], '002197', 24.54, 30.17, 'Take provisions.|The best provision is taqwa.', "Qur'an 2:197")),
 'kalima-tawba': dict(word='التوبة', draw={(2, 2): 'home', (4, 0): 'road', (7, 1): 'night'}, verse=(5, ['إِنَّ ٱللَّهَ هُوَ', 'ٱلتَّوَّابُ ٱلرَّحِيمُ'], '009118', 35.32, 40.85, 'Allah is the One who accepts|repentance, the Most Merciful.', "Qur'an 9:118")),
 'kalima-baraka': dict(word='البركة', draw={(0, 1): 'coins', (2, 1): 'camel', (2, 2): 'pool', (4, 1): 'bowl'}, verse=(8, ['وَلَوْ أَنَّ أَهْلَ ٱلْقُرَىٰٓ', 'ءَامَنُوا۟ وَٱتَّقَوْا۟', 'لَفَتَحْنَا عَلَيْهِم بَرَكَٰتٍۢ', 'مِّنَ ٱلسَّمَآءِ وَٱلْأَرْضِ'], '007096', .2, 15.25, 'If those towns had believed|and been mindful of Allah,|We would have opened for them|blessings from sky and earth.', "Qur'an 7:96")),
}

def take(film, i, W):
    """start and end of every written word of line i"""
    p = f'{H}/../noor-voices/takes/{film}-f{i:02d}__weston.json'
    if not os.path.exists(p):
        t, o = 0., []
        for w in W: d = .2 + .062 * len(KEY(w)); o.append((t, t + d)); t += (d if w != 'ﷺ' else 0) + (.34 if w[-1] in '،:.؟' else .02)
        return t, o, 0
    d = json.load(open(p)); h = [(a, b, KEY(x)) for a, b, x in d['words'] if KEY(x)]; o = [None] * len(W); k = [KEY(w) for w in W]
    for a, b, n in difflib.SequenceMatcher(None, k, [x[2] for x in h], False).get_matching_blocks():
        for j in range(n): o[a + j] = h[b + j][:2]
    i0 = 0
    while i0 < len(o):  # words heard differently share the time between their neighbours
        if o[i0]: i0 += 1; continue
        e = i0
        while e < len(o) and not o[e]: e += 1
        a = o[i0 - 1][1] if i0 else 0.; b = o[e][0] if e < len(o) else max(d['duration'] - .1, a + .3 * (e - i0)); c = [len(x) + 2 for x in k[i0:e]]; s = a
        for j, n in enumerate(c): q = (b - a) * n / sum(c); o[i0 + j] = (s, s + q); s += q
        print(film, i, 'heard differently', W[i0:e]); i0 = e
    return d['duration'], o, 1

def rows_of(ws):
    """a sentence in lines of two to four words"""
    n = len(ws); ln = [len(KEY(w[0])) + 1 for w in ws]; best = [(0, [])] + [None] * n
    for e in range(1, n + 1):
        for b in range(max(0, e - 4), e):
            if best[b] is None: continue
            s = sum(ln[b:e]); c = best[b][0] + (s - 14) ** 2 + (90 if e - b == 1 and n > 1 else 0) + (400 if s > 20 else 0)
            if best[e] is None or c < best[e][0]: best[e] = (c, best[b][1] + [(b, e)])
    return [ws[a:b] for a, b in best[n][1]]

def make(film):
    C = FILMS[film]; B = json.load(open(f'{H}/../noor-films/scripts/{film}.json'))['beats']; t = .25; rows, say, voice = [], [], []; gold = [KEY(w) for w in C['word'].split()]; real = 0; quiet = []
    def words(ws, g): n = sum(len(KEY(w[0])) + .8 for w in ws); rows.append(dict(words=ws, gold=g, width=int(min(1190 if n > 11 else 1120, max(430, 128 * n if not g else 175 * n))), t=[round(ws[0][1], 3), round(ws[-1][2], 3)]))
    for i, b in enumerate(B):
        W = [w for s, _ in b for w in s.split() if KEY(w) or w == 'ﷺ']; d, at, r = take(film, i, W); real += r; voice.append((f'{film}-f{i:02d}__weston', round(t * 1000))); k = 0
        for j, (s, en) in enumerate(b):
            ws = []
            for w in s.split():
                if not (KEY(w) or w == 'ﷺ'): continue
                a, e = at[k]; k += 1
                if w == 'ﷺ': ws.append([w, ws[-1][2], round(ws[-1][2] + .5, 3)]); continue
                ws.append([re.sub('[،:.]', '', BARE(w)), round(t + a, 3), round(t + e, 3)])
            say.append([round(ws[0][1] - .05, 2), 0, en]); is_g = [KEY(w[0]) for w in ws] == gold or (i == 1 and len(b) == 1 and len(ws) <= 3)
            for q in ([ws] if is_g else rows_of(ws)): words(q, int(is_g))
            if (i, j) in C['draw']: a = rows[-1]['t']; rows.append(dict(draw=C['draw'][i, j], t=[round(a[0] + .15, 3), round(max(a[1] + .35, a[0] + 1.7), 3)]))
        t += d + .5
        if i == C['verse'][0]:
            _, tx, sura, c0, c1, en, ref = C['verse']; t += .25; rows.append(dict(verse=tx, size=300 if max(map(len, tx)) < 22 else 250, t=[round(t, 3), round(t + c1 - c0, 3)])); say.append([round(t, 2), round(t + c1 - c0 + .5, 2), en, ref]); quiet.append([round(t - .15, 2), round(t + c1 - c0 + .2, 2)]); rec = (f'hudhaify-{sura}', c0, c1, round(t, 2)); t += c1 - c0 + .8
    if C['verse'][0] != len(B) - 1:  # the word comes back at the end
        ws = C['word'].split(); words([[w, round(t + .45 * n, 3), round(t + .45 * n + .8, 3)] for n, w in enumerate(ws)], 1); t += .45 * len(ws) + .5
    for a, b in zip(say, say[1:] + [[t + .4]]):
        if not a[1]: a[1] = round(b[0] - .08, 2)
        if '|' not in a[2] and len(a[2]) > 36: q = a[2].split(); n = min(range(1, len(q)), key=lambda n: max(len(' '.join(q[:n])), len(' '.join(q[n:])))); a[2] = ' '.join(q[:n]) + '|' + ' '.join(q[n:])
    os.makedirs(f'{H}/films', exist_ok=True); json.dump(dict(rows=rows, say=say, end=round(t, 2), total=round(t + 3.6, 2), tail=1 if C['verse'][0] == len(B) - 1 else 2, quiet=quiet, recite=rec), open(f'{H}/films/{film}.json', 'w'), ensure_ascii=False, indent=1)
    print(film, 'total', round(t + 3.6, 2), 'recorded', real, 'of', len(B), 'quiet', quiet, 'recite', rec, '\n ', ' '.join(f'{a} {b}' for a, b in voice))
for f in (FILMS if sys.argv[1] == 'all' else sys.argv[1:]): make(f)
