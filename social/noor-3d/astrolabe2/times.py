"""The phone of a thousand years ago: when each line and word lands (narrator F, deeper). Writes time.json (the film) and time.js (the words), prints the voice line."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(H + '/../../noor-films/scripts/made-astrolabe.json'))['beats']; t = .4; st, W, say = [], [], []
for i, b in enumerate(B):
    d = json.load(open(f'{H}/../../noor-voices/takes/made-astrolabe-{i:02d}__fd.json')); st.append(round(t, 3)); w = [round(t + x[0], 2) for x in d['words']]; W.append(w); n = 0; q = []
    for en, _ in b: q.append(w[n]); n += len(en.split())
    assert n == len(w), (i, n, len(w))
    for (en, ar), a, e in zip(b, q, q[1:] + [t + d['duration'] + .3]): say.append([round(a - .05, 2), round(e - .1, 2), en, ar])
    t += d['duration'] + .55
out = dict(st=st, w=W, say=say, talk=round(t - .55, 2), end=round(t + 3.9, 2)); json.dump(out, open(H + '/time.json', 'w'), ensure_ascii=False); open(H + '/time.js', 'w').write('const TT=' + json.dumps(out, ensure_ascii=False))
print('end', out['end'], st); print(' '.join(f'made-astrolabe-{i:02d}__fd {round(x * 1000)}' for i, x in enumerate(st)))
