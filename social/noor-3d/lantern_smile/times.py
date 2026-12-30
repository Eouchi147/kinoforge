"""The gift that costs nothing: when each word lands (narrator D). Before the voice is recorded the times are guessed from the words. Writes time.json (the film) and time.js (the words), prints the voice line."""
import json, os, re
def fit(T, W, dur):
    """One time for each word of the script, also where the recording runs two together (here is, here's)."""
    n = lambda q: re.sub('[^a-z]', '', q.lower()); x, j = [], 0
    for i, q in enumerate(T):
        if j < len(W) and len(W) - j < len(T) - i and i and n(W[j - 1][2]) == n(T[i - 1]) + n(q)[1:]: x.append(round(x[-1] + .16, 2)); continue
        x.append(W[j][0]); j += 1
    return x
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(H + '/../../noor-films/scripts/lantern-smile.json'))['beats']; t = .5; GAP = .85; st, W, say = [], [], []; PAUSE = {1: .7, 3: .8, 4: 1.0, 5: .7, 6: 1.2, 7: .9}; real = 0
for i, b in enumerate(B):
    p = f'{H}/../../noor-voices/takes/lantern-smile-f{i:02d}__d.json'; T = [w for en, _ in b for w in en.split()]
    if os.path.exists(p): d = json.load(open(p)); x, dur = fit(T, d['words'], d['duration']), d['duration']; real += 1
    else:
        x, u = [], 0
        for q in T: x.append(u); u += .20 + .035 * len(q) + (.38 if q[-1] in '.!?:' else .16 if q[-1] == ',' else 0)
        dur = u
    if i == 6: x = x[:2] + [q + GAP for q in x[2:]]; dur += GAP  # after 'Grandpa laughed.' the voice waits, so that no animal is in the picture when the Prophet is named
    assert len(x) == len(T), (i, len(x), len(T)); w = [round(t + q, 2) for q in x]; st.append(round(t, 3)); W.append(w); n = 0
    q = [w[sum(len(e.split()) for e, _ in b[:k])] for k in range(len(b))]
    for (en, ar), a, e in zip(b, q, q[1:] + [t + dur + .3]): m = len(en.split()); say.append([round(a - .05, 2), round(e - .1, 2), en, ar, w[n:n + m]]); n += m
    t += dur + PAUSE.get(i, .6)
out = dict(st=st, w=W, say=say, talk=round(t - .6, 2), end=round(t + 3.0, 2)); json.dump(out, open(H + '/time.json', 'w'), ensure_ascii=False); open(H + '/time.js', 'w').write('const TT=' + json.dumps(out, ensure_ascii=False))
print('end', out['end'], 'real lines', real, 'of', len(B), st); print(' '.join(f'lantern-smile-f{i:02d}__d {round(x * 1000)}' for i, x in enumerate(st)))
