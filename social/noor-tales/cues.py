"""The sounds of the Story films: cues.txt says at which spoken word, this turns it into seconds (<film>-time.js). python3 cues.py [film ...] prints them and says what breaks the rules:
three or four a film, all different, at least 2.5 s apart, never under the first word of a line, never near a verse. Used by the finishing step: cues.times(film) -> background, tune, [[second, sound]]."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); SOUNDS = 'page drip air colour tick cup flutter swirl click songbird'.split()
C = {l.split('|')[0].strip(): [x.strip() for x in l.split('|')[1:]] for l in open(H + '/cues.txt') if l.strip() and l[0] != '#'}
def times(f):
    s = open(f'{H}/{f}-time.js').read(); D = json.JSONDecoder(); K, L, V = (D.raw_decode(s[s.index(k) + len(k):])[0] for k in ('K = ', 'LINES = ', 'VERSE = ')); (bed, tune), out, bad = C[f][0].split(), [], []
    for c in C[f][1].split():
        n, bl, w = c.split(':'); m = re.fullmatch(r'(.+?)(?:#(\d+))?(?:\+([\d.]+))?', w); b, l = map(int, bl.split('.')); J = [x for x in L if x[4] == b]; at = sum(len(x[2].split()) for x in J[:l]); W = J[l][2].split()
        i = [k for k, x in enumerate(W) if re.sub(r"[^\w']", '', x) == m[1]]
        if len(i) < int(m[2] or 1): bad.append(f'{c}: no such word in "{J[l][2]}"'); continue
        t = K[b]['w'][at + i[int(m[2] or 1) - 1]] + float(m[3] or 0)
        for x in L:
            if -.15 < t - x[0] < .3: t = x[0] + .3  # a little later, so that the first word stays clear
        out.append([round(t, 2), n]); n in SOUNDS or bad.append('no such sound ' + n)
        if V and V['a'] - 1.2 < t < V['a'] + V['d'] + .5: bad.append(f'{c}: too near the verse')
    out.sort(); names = [n for _, n in out]; len(set(names)) < len(names) and bad.append('a sound twice'); 3 <= len(out) <= 4 or bad.append(f'{len(out)} sounds')
    bad += [f'{a[1]} and {b[1]} only {b[0] - a[0]:.1f} s apart' for a, b in zip(out, out[1:]) if b[0] - a[0] < 2.5]; return bed, int(tune), out, bad
if __name__ == '__main__':
    for f in sys.argv[1:] or C: b, t, o, bad = times(f); print(f, b, t, o if len(sys.argv) > 1 else '', *bad, sep=' | ')
