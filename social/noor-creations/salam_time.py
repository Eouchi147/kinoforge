"""Say It Right, the greeting: when each take stands. salam_time.py: from the real takes if they are there, by guess if not. Writes salam-time.js and prints the line for the voice track."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'
GUESS = [8.5, 1.7, 3.2, 1.0, 2.3, 1.0, 6.3, 1.9, 3.1, 3.3, 1.8, 4.2, 2.6, 1.7]; AR = (1, 3, 5, 7, 10, 13); GAP = {1: .25, 3: .15, 5: .15, 7: .3, 10: .2, 13: .35}; AFTER = {1: .9, 3: .55, 5: .7, 7: .8, 8: .5, 10: .9, 11: .5}
t = .35; out = []; mix = []
for i, g in enumerate(GUESS):
    p = f'{D}/say-salam-f{i:02d}__' + ('weston' if i in AR else 'd'); w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    t += GAP.get(i, .25); out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER.get(i, .1)
json.dump(out, open('/tmp/salam.json', 'w')); open(H + '/salam-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + f', END = {round(t + 2.6, 2)};\n'); print(' '.join(mix)); print('seconds', round(t + 2.6, 2))
