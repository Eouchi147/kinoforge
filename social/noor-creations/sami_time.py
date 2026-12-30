"""The Names, the One Who Hears: when each take stands, with a rest for the Name after the first and the verse (58:1) after the sixth. Real takes if they are there, by guess if not. Writes sami-time.js (with the script's own lines), prints the line for the voice track."""
import json, os, re
from scriptwords import fit
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; S = json.load(open(H + '/../noor-films/scripts/names-sami.json'))['beats']; AFTER = {0: 2.1, 1: .9, 2: .7, 3: .8, 4: .75, 5: .9, 6: .7, 7: .95, 8: 0}; SKIP, VERSE = .5, 19.6
L = lambda x: len(re.sub(r"[^a-z]", '', x.lower())); t = .55; out = []; mix = []; v = 0
for i, b in enumerate(S):
    p = f'{D}/names-sami-f{i:02d}__fd'; w = []; d = sum(len(q[0].split()) for q in b) / 2.45 + .35
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = fit(j['words'], 'names-sami', i)
    else: q = ' '.join(x[0] for x in b).split(); w = [[k * d / len(q), (k + 1) * d / len(q), x] for k, x in enumerate(q)]
    say = []; n = 0
    for en, ar in b:
        g = 0; k = 0
        while k < len(w) - 1 and g + L(w[k][2]) / 2 < n: g += L(w[k][2]); k += 1
        say.append([round(t + w[k][0], 3), en.replace("'", '’'), ar]); n += L(en)
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w], 'say': say}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 5: v = round(t, 3); t += VERSE + 1.2
open(H + '/sami-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 4.4, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t + 4.4, 2))
