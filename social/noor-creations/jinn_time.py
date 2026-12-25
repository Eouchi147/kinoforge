"""Who else lives here?: when each take stands, with the verse (72:1) after the sixth: he did not know they were there, and this is how he was told. Real takes if they are there, by guess if not. Writes jinn-time.js (with the script's own lines), prints the line for the voice track. VERSE = 0 leaves the verse out."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; S = json.load(open(H + '/../noor-films/scripts/creations-jinn.json'))['beats']; AFTER = {0: .75, 1: .55, 2: 1.15, 3: .75, 4: .95, 5: 1.0, 6: .75, 7: .95, 8: 0}; SKIP, VERSE = .3, 17.95
L = lambda x: len(re.sub(r"[^a-z]", '', x.lower())); t = .35; out = []; mix = []; v = 0
for i, b in enumerate(S):
    p = f'{D}/creations-jinn-f{i:02d}__a'; w = []; d = sum(len(q[0].split()) for q in b) / 2.45 + .35
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = j['words']
    else: q = ' '.join(x[0] for x in b).split(); w = [[k * d / len(q), (k + 1) * d / len(q), x] for k, x in enumerate(q)]
    say = []; n = 0  # a line begins at the word that stands where its letters begin, whatever the ear wrote ("for ever", "forever")
    for en, ar in b:
        g = 0; k = 0
        while k < len(w) - 1 and g + L(w[k][2]) / 2 < n: g += L(w[k][2]); k += 1
        say.append([round(t + w[k][0], 3), en.replace("'", '’'), ar]); n += L(en)
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w], 'say': say}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 5: v = round(t, 3); t += VERSE + 1.1 if VERSE else 0
open(H + '/jinn-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {round(t + 4.0, 2)};\n'); print(' '.join(mix)); print('verse', v, 'from', SKIP, 'for', VERSE, 'seconds', round(t + 4.0, 2))
