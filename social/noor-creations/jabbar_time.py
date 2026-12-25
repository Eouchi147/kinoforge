"""The Names, the One Who Mends: when each take stands, with the verse (59:23, up to its first pause) after the fourth. Real takes if they are there, by guess if not. The subtitle lines are read from the script. Writes jabbar-time.js, prints the line for the voice track."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; S = json.load(open(H + '/../noor-films/scripts/names-jabbar.json'))['beats']; AFTER = {0: .55, 1: .5, 2: .75, 3: .9, 4: .9, 5: .9, 6: .9, 7: 0}; SKIP, VERSE = .5, 14.95
t = .55; out = []; mix = []; say = []; v = 0
for i, B in enumerate(S):
    p = f'{D}/names-jabbar-f{i:02d}__fd'; N = sum(len(l[0].split()) for l in B); w = []; d = N / 2.45 + .35
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    if len(w) != N: w = [[d * k / N, d * (k + 1) / N, ''] for k in range(N)]  # no take yet, or it was heard with another number of words: spread evenly
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); n = 0; L = []
    for en, ar in B: L.append([t + w[n][0], en, ar]); n += len(en.split())
    for k, (a, en, ar) in enumerate(L): say.append([round(a - .04, 3), round(L[k + 1][0] - .08 if k + 1 < len(L) else t + d + .35, 3), en, ar])
    t += d + AFTER[i]
    if i == 3: v = round(t, 3); t += VERSE + 1.0
open(H + '/jabbar-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + ', SAY = ' + json.dumps(say, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 4.0, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t + 4.0, 2))
