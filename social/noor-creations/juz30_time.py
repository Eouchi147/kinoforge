"""Tonight's Juz, the last night: when each take stands, with 94:5 and 94:6 after the third. Real takes if they are there, by guess if not. Writes juz30-time.js, prints the line for the voice track."""
import json, os
from scriptwords import fit, lines
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [9.6, 10.4, 9.0, 2.6, 11.0]; AFTER = {0: .8, 1: .9, 2: 1.0, 3: .9, 4: 0}; V1, V2 = 4.53, 4.19
t = 1.0; out = []; mix = []; v = 0
for i, g in enumerate(GUESS):
    p = f'{D}/juz-30-f{i:02d}__a'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = fit(j['words'], 'juz-30', i)
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 2: v = round(t, 3); t += V1 + V2 + 1.1
open(H + '/juz30-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + ', LN = ' + json.dumps(lines(out, 'juz-30'), ensure_ascii=False) + f', VS = {v}, V2 = {round(v + V1, 2)}, VE = {round(v + V1 + V2, 2)}, END = {round(t + 3.6, 2)};\n'); print(' '.join(mix)); print('verse', v, 'seconds', round(t + 3.6, 2))
