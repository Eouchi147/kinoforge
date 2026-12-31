"""One minute of a long film for the phones, upright: python3 minute.py <film> [...] reads <film>-min.txt and writes <film>-min.json (the cut) and <film>-min.drawn.json (what has to be drawn upright, and how long).
Every row is one picture of the long film; its words come with it. "a:b = c:d .6 | e:f .4" puts other pictures over the same words, "a:b -2" leaves out its first two seconds, "c:d+" goes on with the picture before, "hold 5" lets the last one stand under the end card, "wait .4" is a breath.
Then: cutfilm.py <film>-min plan | words | beds | pic | sound | finish. Places, labels, background and sounds: <film>-min.over.json. The upright scenes are tall_<film>_<scene>/."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); FPS = 24
def cut(film):
    J = json.load(open(f'{H}/{film}.json')); D = json.load(open(f'{H}/{film}.drawn.json')); P = {p['shot']: p for p in J['pictures']}; O, now, spans, need, order = [], 0, [], {}, []
    for l in open(f'{H}/{film}-min.txt'):
        l = l.split('#')[0].strip()
        if not l: continue
        if l.split()[0] in ('hold', 'wait'): n = round(float(l.split()[1]) * FPS); O[-1]['frames'] += n; now += n; continue
        a, _, b = l.partition('='); a, *off = a.split(); p = dict(P[a]); off = round(-float(off[0]) * FPS) if off else 0; p['first'] += off; p['frames'] -= off; parts = [x.split() for x in b.split('|')] if b else [[a, 1]]; spans.append((p['first'], p['frames'], now)); left = p['frames']
        for i, x in enumerate(parts):
            n = left if i == len(parts) - 1 else round(p['frames'] * float(x[1])); left -= n; k = x[0].rstrip('+')
            if x[0][-1] == '+' and O[-1]['shot'] == k: O[-1]['frames'] += n
            else: O.append(dict(shot=k, first=now, frames=n))
            now += n
    def move(t, mid):  # a moment of the long film in the minute, None = not in it
        for f, n, to in spans:
            if f <= mid * FPS < f + n: return round(t + (to - f) / FPS, 3)
    V = [dict(v, at=m) for v in J['voice'] if (m := move(v['at'], v['at'] + (v['b'] - v['a']) / 2)) is not None]; N = [dict(v, at=m) for v in J['names'] if (m := move(v['at'], v['at'] + .3)) is not None]
    W = [dict(w, a=m, b=round(m + w['b'] - w['a'], 3)) for w in J['words'] if (m := move(w['a'], w['a'] + min(.5, (w['b'] - w['a']) / 2))) is not None]
    for o in O: s, n = o['shot'].split(':'); need.setdefault(s, {})[n] = max(need.get(s, {}).get(n, 0), round((o['frames'] + 3) / FPS, 4), D.get(s, {}).get(n, 0))
    json.dump(dict(film=film + '-min', frames=now, pictures=O, voice=V, words=W, chapters=[], verses=[], names=N, title=[]), open(f'{H}/{film}-min.json', 'w'), ensure_ascii=False, indent=0); json.dump(need, open(f'{H}/{film}-min.drawn.json', 'w'), indent=1)
    print(film, f'{now / FPS:.1f} s, {len(O)} pictures, to draw: {sum(sum(x.values()) for x in need.values()):.1f} s'); [print(f"  {w['a']:5.1f} {w['en']}") for w in W] if '-v' in sys.argv else 0
for f in sys.argv[1:]: f == '-v' or cut(f)
