"""The most honoured clay: when each take stands, with the verse the whole film is about (15:29) alone after the last. Writes you-time.js, prints the line for the voice track."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; GUESS = [7.8, 3.8, 9.0, 7.7, 12.3, 12.4, 6.8]; AFTER = {0: .35, 1: .9, 2: .7, 3: .9, 4: .8, 5: 1.0, 6: .9}; SKIP, VERSE = .4, 9.3
t = .4; out = []; mix = []; v = 0
for i, g in enumerate(GUESS):
    p = f'{D}/creations-you-f{i:02d}__a'; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 6: v = round(t, 3); t += VERSE
L = json.load(open(H + '/../noor-films/scripts/creations-you.json'))['beats']  # the lines as they stand in the script today
open(H + '/you-time.js', 'w').write('const LINES = ' + json.dumps(L, ensure_ascii=False) + ';\nconst K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 3.8, 2)};\n'); print(' '.join(mix)); print('verse', v, 'hudhaify-015029.mp3 from', SKIP, 'for', VERSE, 'seconds', round(t + 3.8, 2))
