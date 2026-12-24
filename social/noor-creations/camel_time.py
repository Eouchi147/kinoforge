"""Look at the camel: when each take stands, with the verse (88:17) at the end. Real takes if they are there, by guess if not. Writes camel-time.js, prints the line for the voice track."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [9.6, 5.8, 8.36, 3.8, 11.2, 8.0, 6.5, 8.6, 4.2]; AFTER = {0: .6, 1: .7, 2: .5, 3: .8, 4: .7, 5: .8, 6: .8, 7: .8, 8: .9}; SKIP, VERSE = 0, 6.4
t = .5; out = []; mix = []
for i, g in enumerate(GUESS):
    p = f'{D}/creations-camel-f{i:02d}__a'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
v = round(t, 3); t += VERSE + 3.4
open(H + '/camel-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t, 2))
