"""The Names, the Light: when each take stands, with the first sentence of the verse (24:35, cut at the reciter's own breath) after the second. The lines come from the script file and are timed on the recorded words. Writes nur-time.js, prints the line for the voice track."""
import json, os, re, difflib
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../noor-voices/takes'; F = 'nur'; S = json.load(open(f'{H}/../noor-films/scripts/names-{F}.json'))['beats']; AFTER = {0: .5, 1: .8, 2: .55, 3: 1.0, 4: .8, 5: .8, 6: 1.0, 7: 0}; SKIP, VERSE = .35, 4.3
nm = lambda x: re.sub('[^a-z]', '', x.lower())
def starts(lines, w, d):  # where each script line begins among the recorded words, letter by letter (the take may write a word differently)
    A = ''.join(nm(l[0]) for l in lines); B = ''; own = []
    for k, x in enumerate(w): q = nm(x[2]); B += q; own += [k] * len(q)
    if not w: n = len(A); c = 0; r = []; [(r.append(d * c / n), c := c + len(nm(l[0]))) for l in lines]; return r
    M = {}; [M.update({m.a + j: m.b + j for j in range(m.size)}) for m in difflib.SequenceMatcher(None, A, B, False).get_matching_blocks()]; r = []; c = 0
    for l in lines: i = c; i = next((j for j in range(i, len(A)) if j in M), max(M)); r.append(w[own[M[i]]][0]); c += len(nm(l[0]))
    return r
t = .7; out = []; mix = []; say = []; v = 0
for i, b in enumerate(S):
    p = f'{D}/names-{F}-f{i:02d}__fd'; w = []; d = sum(len(l[0].split()) for l in b) / 2.45 + .35
    if os.path.exists(p + '.json'): j = json.load(open(p + '.json')); d = j['duration']; w = [[a, z, x.replace(chr(8212), ' ')] for a, z, x in j['words']]
    q = [t + x for x in starts(b, w, d)]; q[0] = t; say += [[round(q[k] - (.06 if k else .1), 3), round(q[k + 1] - .1 if k + 1 < len(b) else t + d + min(.4, AFTER[i] or .4), 3), *b[k]] for k in range(len(b))]
    out.append({'a': round(t, 3), 'd': round(d, 3), 'w': [[round(t + x[0], 3), round(t + x[1], 3), x[2]] for x in w]}); mix.append(f'{p}.mp3 {round(t * 1000)}'); t += d + AFTER[i]
    if i == 1: v = round(t, 3); t += VERSE + 1.3
END = round(t + 5.0, 2); open(f'{H}/{F}-time.js', 'w').write('const K = ' + json.dumps(out, ensure_ascii=False) + ', SAY = ' + json.dumps(say, ensure_ascii=False) + f', VS = {v}, VD = {VERSE}, END = {END};\n'); print(' '.join(mix)); print('verse', v, 'hudhaify-024035.mp3 from', SKIP, 'for', VERSE, 'seconds', END)
