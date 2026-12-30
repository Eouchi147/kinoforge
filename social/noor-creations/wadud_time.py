"""The Names, the Most Loving: when each take stands, with the verse (85:14) after the second. Real takes if they are there, by guess if not. Writes wadud-time.js, prints the line for the voice track."""
import json, os
from scriptwords import fit, lines
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [6.2, 2.6, 8.4, 9.5, 5.6, 4.4, 9.6, 4.6]; AFTER = {0: .5, 1: 1.0, 2: .9, 3: 1.0, 4: .8, 5: 1.2, 6: 1.1, 7: 0}; VERSE = 4.35
t = 1.1; out = []; mix = []; v = 0
for i, g in enumerate(GUESS):
    p = f'{D}/names-wadud-f{i:02d}__fd'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = fit(j['words'], 'names-wadud', i)
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 1: v = round(t, 3); t += VERSE + 1.3
open(H + '/wadud-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + ', LN = ' + json.dumps(lines(out, 'names-wadud'), ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 4.2, 2)};\n'); print(' '.join(mix)); print('verse', v, 'seconds', round(t + 4.2, 2))
