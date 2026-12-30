"""The Names, the Guardian: when each take stands, with the end of 12:64 after Jacob's words. Real takes if they are there, by guess if not. The subtitles are read from the script and laid on the recorded words. Writes hafiz-time.js, prints the line for the voice track."""
import json, os, re, difflib
from scriptwords import fit
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; N = 'names-hafiz'; AFTER = [2.9, 1.1, .9, .7, 1.0, .9, 1.6, 0]; VAT, VERSE, VCUT = 3, 6.75, '12:64, hudhaify-012064.mp3, 13.35 to 20.15 (after the pause at 12.0 to 13.4)'
B = json.load(open(f'{H}/../noor-films/scripts/{N}.json'))['beats']; nw = lambda s: re.sub(r'[^a-z]', '', s.lower().replace('’', "'"))
t = .9; out = []; mix = []; say = []; v = 0
for i, b in enumerate(B):
    p = f'{D}/{N}-f{i:02d}__fd'; words = [(nw(x), j) for j, (en, _) in enumerate(b) for x in en.split()]; g = len(words) / 2.45 + .35; w = []; d = g
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = fit(j['words'], 'names-hafiz', i)
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}')
    m = {}  # script word -> recorded word ("There is" is said "There's")
    for q in difflib.SequenceMatcher(None, [x[0] for x in words], [nw(x[2]) for x in w], False).get_matching_blocks():
        for k in range(q.size): m[q.a + k] = q.b + k
    at = []
    for j in range(len(b)):
        I = [k for k, x in enumerate(words) if x[1] == j]; k = next((k for k in I[:3] if k in m), None); at.append(t + (w[max(0, m[k] - (k - I[0]))][0] if k is not None else d * I[0] / len(words)))
    for j, (en, ar) in enumerate(b): say.append([round(at[j] - .04, 3), round(at[j + 1] - .09 if j + 1 < len(b) else t + d + .4, 3), en.replace("'", '’'), ar])
    t += d + AFTER[i]
    if i == VAT: v = round(t, 3); t += VERSE + .9
end = round(t + 4.6, 2); open(H + '/hafiz-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + ',\nSAY = ' + json.dumps(say, ensure_ascii=False) + f',\nVS = {v}, VD = {VERSE}, END = {end};\n'); print(' '.join(mix)); print('verse', v, 'seconds', end, '| verse', VCUT)
