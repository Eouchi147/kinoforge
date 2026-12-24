"""Two white sheets: when each piece lands, from the narrator's own words (a guess where a line is not recorded yet). Writes time-white.json, prints the line for the voice mix."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes/asked-white-f%02d__d'; B = json.load(open(H + '/../noor-films/scripts/asked-white.json'))['beats']; cl = lambda s: re.sub(r"[^a-z']", '', s.lower())
def take(i):
    if os.path.exists(D % i + '.json'): d = json.load(open(D % i + '.json')); return d['duration'], [(w[0], cl(w[2])) for w in d['words']]
    t, o = 0., []
    for w in ' '.join(l[0] for l in B[i]).split(): o.append((t, cl(w))); t += .27 + (.32 if w[-1] in ',:.?' else 0)
    print('guess', i, round(t, 2)); return t, o
SHOT = [[0], [1], [2], [3], [4], [5, 6, 7], [8]]; tk = [take(i) for i in range(9)]; t = .15; st = {}; cuts = []
for sh in SHOT:
    for i in sh: st[i] = t; t += tk[i][0] + (.45 if i != sh[-1] else .75)
    cuts.append(round(t - .1, 2)); t += .15
def at(i, *names):
    k = 0
    for n in names:
        while tk[i][1][k][1] not in n.split('/'): k += 1
        r = tk[i][1][k][0]; k += 1
    return round(st[i] + r, 3)
g = dict(king=at(0, 'king'), taxi=at(0, 'taxi'), same=at(0, 'same'), two=at(0, 'two'), sheets=at(0, 'sheets'), no=at(0, 'no'), why=at(0, 'why'), front=at(1, 'front'), king2=at(1, 'king'), just=at(1, 'just'), man=at(1, 'man'),
    once=at(2, 'once'), leave=at(2, 'leave'), travel=at(2, 'travel'), makkah=at(2, 'makkah'), job=at(2, 'job'), airport=at(2, 'airport'), men=at(2, 'men'), sheets2=at(2, 'sheets'), women=at(2, 'women'), simple=at(2, 'simple'),
    million=at(3, 'almost'), colour=at(3, 'colour'), nobody=at(3, 'nobody'), rich=at(3, 'rich'), wear=at(3, 'it'), last=at(3, 'on'), walk=at(4, 'walk'), hills=at(4, 'small'), seven=at(4, 'seven'), kings=at(4, 'kings'), whose=at(4, 'whose'),
    mother=at(5, "mother's"), hagar=at(5, 'hagar'), alone=at(5, 'alone'), thirsty=at(5, 'thirsty'), ran=at(5, 'she'), water=at(5, 'looking'), nothing=at(6, 'nothing'), kept=at(6, 'kept'), rose=at(6, 'water'), today=at(6, 'people'), surprise=at(7, 'surprise'), one=at(7, 'one'), follows=at(7, 'follows'), worried=at(7, 'worried'),
    well=at(8, 'well'), home=at(8, 'home'), born=at(8, 'day'), clean=at(8, 'clean'), end=round(t + .1, 3))
say = []
for i in range(9):  # a subtitle starts with the first word of its sentence
    k = 0; s = []
    for en, _ in B[i]: s.append(st[i] + tk[i][1][min(k, len(tk[i][1]) - 1)][0]); k += len(en.split())
    k = 0
    for (en, ar), a, b in zip(B[i], s, s[1:] + [st[i] + tk[i][0] + .45]):  # a long pair of sentences is shown one at a time
        E, A = re.split(r'(?<=\.) ', en), re.split(r'(?<=\.) ', ar); q = [a]
        if len(E) == len(A) == 2 and len(ar) > 34: q.append(st[i] + tk[i][1][k + len(E[0].split())][0])
        else: A = [ar]
        for x, u, v in zip(A, q, q[1:] + [b]): say.append([round(u - .05, 2), round(v - .08, 2), x])
        k += len(en.split())
say.append([round(t + .25, 2), round(t + 3.2, 2), 'ما السؤال الذي تودّ أن تسأله؟'])
json.dump(dict(end=round(t + 3.8, 2), cuts=cuts, on=g, say=say), open(H + '/time-white.json', 'w'), ensure_ascii=False, indent=1); print('end', round(t + 3.8, 2), cuts); print(' '.join(f'asked-white-f{i:02d}__d {round(st[i] * 1000)}' for i in range(9)))
