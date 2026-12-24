"""The mother bird: when each word lands (narrator D). Before the voice is recorded the times are guessed from the words. Writes time.json (the film) and time.js (the words), prints the voice line."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(H + '/../../noor-films/scripts/lantern-bird.json'))['beats']; t = .5; st, W, say = [], [], []; PAUSE = {2: 1.0, 3: .8, 4: .9, 5: 1.0, 6: 1.3}; real = 0
for i, b in enumerate(B):
    p = f'{H}/../../noor-voices/takes/lantern-bird-f{i:02d}__d.json'; T = [w for en, _ in b for w in en.split()]
    if os.path.exists(p): d = json.load(open(p)); x, dur = [q[0] for q in d['words']], d['duration']; real += 1
    else:
        x, u = [], 0
        for q in T: x.append(u); u += .20 + .035 * len(q) + (.38 if q[-1] in '.!?:' else .16 if q[-1] == ',' else 0)
        dur = u
    assert len(x) == len(T), (i, len(x), len(T)); w = [round(t + q, 2) for q in x]; st.append(round(t, 3)); W.append(w); n = 0
    q = [w[sum(len(e.split()) for e, _ in b[:k])] for k in range(len(b))]
    for (en, ar), a, e in zip(b, q, q[1:] + [t + dur + .3]): m = len(en.split()); say.append([round(a - .05, 2), round(e - .1, 2), en, ar, w[n:n + m]]); n += m
    t += dur + PAUSE.get(i, .6)
out = dict(st=st, w=W, say=say, talk=round(t - .6, 2), end=round(t + 3.0, 2)); json.dump(out, open(H + '/time.json', 'w'), ensure_ascii=False); open(H + '/time.js', 'w').write('const TT=' + json.dumps(out, ensure_ascii=False))
print('end', out['end'], 'real lines', real, 'of', len(B), st); print(' '.join(f'lantern-bird-f{i:02d}__d {round(x * 1000)}' for i, x in enumerate(st)))
