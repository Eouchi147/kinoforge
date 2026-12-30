"""The Names, the Gentle One: when each take stands, with the verse (12:100, only the sentence between two breaths) after the eighth. Real takes if they are there, by guess if not. The subtitle lines are read from the script. Writes latif-time.js, prints the line for the voice track."""
import json, os
from scriptwords import fit
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; S = json.load(open(H + '/../noor-films/scripts/names-latif.json'))['beats']; AFTER = {0: .5, 1: .8, 2: .5, 3: .55, 4: .55, 5: .5, 6: .8, 7: .7, 8: .9, 9: 0}; SKIP, VERSE = 36.45, 6.65
t = .55; out = []; mix = []; say = []; v = 0
for i, B in enumerate(S):
    p = f'{D}/names-latif-f{i:02d}__fd'; N = sum(len(l[0].split()) for l in B); w = []; d = N / 2.45 + .35
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = fit(j['words'], 'names-latif', i)
    if len(w) != N: w = [[d * k / N, d * (k + 1) / N, ''] for k in range(N)]  # no take yet, or it was heard with another number of words: spread evenly
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); n = 0; L = []
    for en, ar in B: L.append([t + w[n][0], en, ar]); n += len(en.split())
    for k, (a, en, ar) in enumerate(L): say.append([round(a - .04, 3), round(L[k + 1][0] - .08 if k + 1 < len(L) else t + d + .35, 3), en, ar])
    t += d + AFTER[i]
    if i == 7: v = round(t, 3); t += VERSE + 1.0
open(H + '/latif-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + ', SAY = ' + json.dumps(say, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 4.2, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t + 4.2, 2))
