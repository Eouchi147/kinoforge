"""He ran out into the rain: when each take stands, with the verse (43:11) before the last. Real takes if they are there, by guess if not. Writes rain-time.js, prints the line for the voice track."""
import json, os
from scriptwords import fit
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [5.0, 6.8, 6.8, 8.8, 10.6, 5.6, 6.4, 8.4]; AFTER = {0: .5, 1: .7, 2: .9, 3: .8, 4: .8, 5: .8, 6: .7, 7: 0}; SKIP, VERSE = .6, 20.2
t = .5; out = []; mix = []; v = 0
for i, g in enumerate(GUESS):
    p = f'{D}/creations-rain-f{i:02d}__a'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = fit(j['words'], 'creations-rain', i)
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 6: v = round(t, 3); t += VERSE + 1.2
open(H + '/rain-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 3.6, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t + 3.6, 2))
