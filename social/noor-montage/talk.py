"""You Asked: when each piece lands, from the narrator's own words (a guess where a line is not recorded yet). Used by <film>_time.py."""
import difflib, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); cl = lambda s: re.sub(r"[^a-z']", '', s.lower())
def spoken(d):  # the words of the script, each with the time it was heard; the listener writes "color" or "300" where the script has its own spelling
    a = [cl(w) for w in d['text'].split() if re.search(r'\w', w)]; b = [cl(w[2]) or w[2].strip() for w in d['words']]; T = [None] * len(a)
    for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(m.size): T[m.a + k] = d['words'][m.b + k][0]
    known = [(-1, 0.)] + [(i, t) for i, t in enumerate(T) if t is not None] + [(len(a), d['duration'])]
    for (i, t), (j, u) in zip(known, known[1:]):  # words between two that were heard: spread by their length
        n = [len(x) + 2 for x in a[max(i, 0):j]]; s = 0
        for k in range(i + 1, j): s = sum(n[:k - max(i, 0)]); T[k] = t + (u - t) * s / max(1, sum(n))
    return list(zip([round(t, 3) for t in T], a))
class Talk:
    def __init__(s, film, shots, hold={}, v='d'):  # shots: which lines share a picture; hold: seconds of quiet after a line (a recitation)
        s.film, s.v = film, v; s.B = json.load(open(f'{H}/../noor-films/scripts/{film}.json'))['beats']; s.tk = [s.take(i) for i in range(len(s.B))]; t = .15; s.st, s.cuts, s.quiet = {}, [], {}
        for sh in shots:
            for i in sh:
                s.st[i] = t; t += s.tk[i][0]
                if i in hold: s.quiet[i] = (round(t + .35, 2), round(t + .35 + hold[i], 2)); t += hold[i] + .5
                t += .45 if i != sh[-1] else .75
            s.cuts.append(round(t - .1, 2)); t += .15
        s.t = t
    def take(s, i):
        p = f'{H}/../noor-voices/takes/{s.film}-f{i:02d}__{s.v}.json'
        if os.path.exists(p):
            d = json.load(open(p)); return d['duration'], spoken(d)
        t, o = 0., []
        for w in ' '.join(l[0] for l in s.B[i]).split(): o.append((t, cl(w))); t += .27 + (.32 if w[-1] in ',:.?' else 0)
        print('guess', i, round(t, 2)); return t, o
    def at(s, i, *names):
        k = 0
        for n in names:
            while s.tk[i][1][k][1] not in n.split('/'): k += 1
            r = s.tk[i][1][k][0]; k += 1
        return round(s.st[i] + r, 3)
    def save(s, on, ask='ما السؤال الذي تودّ أن تسأله؟'):
        say = []; t = s.t
        for i, B in enumerate(s.B):  # a subtitle starts with the first word of its sentence
            W = s.tk[i][1]; k = 0; q = []
            for en, _ in B: q.append(s.st[i] + W[min(k, len(W) - 1)][0]); k += len(en.split())
            for (_, ar), a, b in zip(B, q, q[1:] + [s.st[i] + s.tk[i][0] + .45]): say.append([round(a - .05, 2), round(b - .08, 2), ar])
        say.append([round(t + .25, 2), round(t + 3.2, 2), ask]); name = s.film.split('-')[1]
        json.dump(dict(end=round(t + 3.8, 2), cuts=s.cuts, on={**on, 'end': round(t + .1, 3)}, quiet=list(s.quiet.values()), say=say), open(f'{H}/time-{name}.json', 'w'), ensure_ascii=False, indent=1)
        print('end', round(t + 3.8, 2), 'cuts', s.cuts, 'quiet', s.quiet); print(' '.join(f'{s.film}-f{i:02d}__{s.v} {round(x * 1000)}' for i, x in s.st.items()))
