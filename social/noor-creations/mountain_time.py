"""The mountain that loves you: when each take stands, with the verse (59:21, up to its first pause) before the last. Real takes if they are there, by guess if not. Writes mountain-time.js, prints the line for the voice track."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [9.4, 4.8, 5.0, 6.6, 3.0, 10.0, 8.6, 7.2, 6.4]; AFTER = {0: .7, 1: .9, 2: .7, 3: .9, 4: .9, 5: 1.0, 6: 1.0, 7: .7, 8: 0}; SKIP, VERSE = .45, 14.95
t = .5; out = []; mix = []; v = 0
for i, g in enumerate(GUESS):
    p = f'{D}/creations-mountain-f{i:02d}__a'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 7: v = round(t, 3); t += VERSE + 1.2
open(H + '/mountain-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 3.6, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t + 3.6, 2))
