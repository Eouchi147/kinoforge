"""The plan of a Real Life film, with its verse: plan.py real-alone. The same as film.py plan, but the verse named in verses.json is put after its beat, whole, with its own seconds of silence around it.
verses.json: `rows` belong in long/verses-long.json (short/over.html takes the words from there); `films` says which film, after which beat, which recordings and which part of each."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(H, '..', '..', 'noor-films', 'long'); sys.path.insert(0, L); import film
J = json.load(open(f'{H}/verses.json')); LEAD, GAP, REST = .7, .30, 1.0
def span(q): return LEAD + sum(b - a for _, a, b in q['parts']) + GAP * (len(q['parts']) - 1) + REST
def lines(f, old=film.lines):
    out, q, beat = old(f), J['films'].get(f), -1
    if not q: return out
    new, was = [], None
    for x in out:
        if x[0] == 'line' and was != 'line': beat += 1
        if x[0] == 'rest' and was == 'line' and beat == q['after']: new += [x, ('verse', '@verse ' + q['ref'], q['ref'], round(span(q), 2))]
        new.append(x); was = x[0]
    return new
if __name__ == '__main__':
    f = sys.argv[1]; film.lines = lines; q = J['films'].get(f)
    if q:
        t, st = LEAD, []
        for _, a, b in q['parts']: st.append(round(t, 2)); t += b - a + GAP
        film.REC[q['ref']] = dict(starts=st, secs=span(q))
    film.plan(f); F = json.load(open(f'{L}/{f}.film.json'))
    for w in F['words']:
        if w['kind'] == 'verse': print('verse', w['sub'], 'from', w['at'], 'to', round(w['at'] + w['secs'], 2), [(p, a, b, round(w['at'] + s, 2)) for (p, a, b), s in zip(q['parts'], w['starts'])])
