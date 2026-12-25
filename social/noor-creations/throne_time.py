"""How big is big: when each take stands, with the whole verse (50:16, read in one breath, so never cut) between the last two. Writes throne-time.js, prints the line for the voice track."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [3.0, 14.5, 4.7, 10.3, 5.4, 6.2, 3.6, 6.6, 4.5]; AFTER = {0: 1.0, 1: .45, 2: 1.0, 3: .9, 4: 1.3, 5: .9, 6: .8, 7: .9, 8: 0}; SKIP, VERSE = .2, 13.7
t = .4; out = []; mix = []; v = 0
for i, g in enumerate(GUESS):
    p = f'{D}/creations-throne-f{i:02d}__a'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 7: v = round(t, 3); t += VERSE + 1.0
L = json.load(open(H + '/../noor-films/scripts/creations-throne.json'))['beats']  # the lines as they stand in the script today
open(H + '/throne-time.js', 'w').write('const LINES = ' + json.dumps(L, ensure_ascii=False) + ';\nconst K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 3.8, 2)};\n'); print(' '.join(mix)); print('verse', v, 'hudhaify-050016.mp3 from', SKIP, 'for', VERSE, 'seconds', round(t + 3.8, 2))
