"""fit(heard, film, beat): the heard words of a take laid on the words of the script, one for one, so that word number k of the script is word number k of the take ("Khawlah's" may be heard as two words, "thirty seven" as one)."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); L = lambda x: max(1, len(re.sub(r"[^a-z0-9]", '', x.lower())))
def fit(w, film, i):
    s = ' '.join(x[0] for x in json.load(open(f'{H}/../noor-films/scripts/{film}.json'))['beats'][i]).split()
    if len(s) == len(w): return [[a, b, x] for (a, b, _), x in zip(w, s)]
    n, m = len(s), len(w); INF = 1e9; same = lambda a, b: re.sub(r"[^a-z]", '', a.lower()) == re.sub(r"[^a-z]", '', b.lower()); C = [[INF] * (m + 1) for _ in range(n + 1)]; F = {}; C[0][0] = 0
    for a in range(n + 1):  # one to one, one script word = up to 3 heard words, up to 3 script words = one heard word
        for b in range(m + 1):
            if C[a][b] >= INF: continue
            for p, q in ((1, 1), (1, 2), (1, 3), (2, 1), (3, 1)):
                if a + p <= n and b + q <= m:
                    x, y = sum(map(L, s[a:a + p])), sum(L(z[2]) for z in w[b:b + q]); c = C[a][b] + (0 if p == q == 1 and same(s[a], w[b][2]) else abs(x - y) / max(x, y) + .3 + .5 * (p + q > 2))
                    if c < C[a + p][b + q]: C[a + p][b + q] = c; F[a + p, b + q] = (p, q)
    out = []; a, b = n, m
    while a:
        p, q = F[a, b]; t0, t1 = w[b - q][0], w[b - 1][1]; z = [L(x) for x in s[a - p:a]]; k = sum(z); g = []; u = t0
        for x, r in zip(s[a - p:a], z): g.append([round(u, 3), round(u + (t1 - t0) * r / k, 3), x]); u += (t1 - t0) * r / k
        out = g + out; a -= p; b -= q
    return out
def lines(K, film, tail=.35):  # the subtitles, word for word the script: [from, to, English, Arabic]
    out = []
    for i, b in enumerate(json.load(open(f'{H}/../noor-films/scripts/{film}.json'))['beats']):
        n = 0; at = []
        for x in b: at.append(K[i]['w'][n][0]); n += len(x[0].split())
        out += [[round(a - .03, 3), round(at[j + 1] - .08 if j + 1 < len(b) else K[i]['a'] + K[i]['d'] + tail, 3), x[0].replace("'", '\u2019').replace(', peace be upon him,', ' \ufdfa'), x[1]] for j, (a, x) in enumerate(zip(at, b))]
    return out
