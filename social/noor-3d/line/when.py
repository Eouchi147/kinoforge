"""One Line: when each line of the script is said. Reads the words from noor-films/scripts/src/line.txt by their order (never a copy), takes the real times from noor-voices/takes when the voice exists, guesses them until then, and writes the film's time.js for say.js.
W = film(here, 'line-strong', wait={2: .8}); W.a(i), W.b(i): line i starts, ends; W.end: the logo; W.dur: the film"""
import glob, json, os
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, '..', '..', 'noor-films', 'scripts', 'src', 'line.txt'); TAKES = os.path.join(H, '..', '..', 'noor-voices', 'takes')
def script(id):
    d = None
    for l in open(SRC, encoding='utf8').read().split('\n') + ['=== end | | |']:
        l = l.strip()
        if l.startswith('==='):
            if d: d['beats'] = [b for b in d['beats'] if b]; return d
            if l[3:].split('|')[0].strip() == id: d = dict(beats=[[]], src='')
        elif not d or l[:1] in '@#': d and l == '' and d['beats'].append([])
        elif l.startswith('src '): d['src'] = d['src'] or l[4:].split(':')[0] if ': ' in l[4:] else d['src'] or l[4:]
        elif l.split(' ')[0] in ('cover', 'cap', 'tags', 'page', 'flag'): pass
        elif l == '': d['beats'].append([])
        elif ' | ' in l: d['beats'][-1].append([x.strip() for x in l.split(' | ')][:2])
    raise SystemExit(f'no script {id}')
class film:
    def __init__(s, here, id, lead=.5, gap=.55, wait={}, tail=2.7, src=1, **look):
        """lead: seconds before the first word; wait: seconds of silence after line i, for the picture; src: the line from which the source is shown; look goes to say.js: top (lines that stand at the top), ink (dark words), logo (top of the logo in pixels)"""
        D = script(id); t = lead; s.L = []; clips = []; n = 0
        for i, b in enumerate(D['beats']):
            F = sorted(glob.glob(f'{TAKES}/{id}-f{i:02d}__fd.json')); c = [len(x[0].split()) for x in b]; k = 0; T = None
            if F: T = json.load(open(F[0])); w = [x[0] for x in T['words']]; N = sum(c); e = [x[1] for x in T['words']] or [T['duration']]; w = w if len(w) == N else [w[min(len(w) - 1, round(j * (len(w) - 1) / max(1, N - 1)))] for j in range(N)] if w else [j * T['duration'] / N for j in range(N)]; clips.append([os.path.basename(F[0])[:-5] + '.mp3', round(t, 3)])
            off = 0.
            for (en, ar), m in zip(b, c):
                if T: a = t + w[k] + off; z = t + (w[k + m] if k + m < len(w) else min(T['duration'], e[-1] + .2)) + off; W = [round(t + x + off, 2) for x in w[k:k + m]]
                else: a = t; z = a + m / 2.45 + .35; W = [round(a + j / 2.45, 2) for j in range(m)]; t = z
                k += m; h = wait.get(n, 0.)
                if h and k < sum(c) and T: h = 0.  # a pause inside one take can't be made longer
                s.L.append(dict(en=en, ar=ar, a=round(a, 2), b=round(z, 2), w=W)); n += 1
                if not T: t += h
            if T: t += min(T['duration'], e[-1] + .2) + wait.get(n - 1, 0.)
            t += gap
        s.end = round(s.L[-1]['b'] + .55 + wait.get(n - 1, 0.), 2); s.dur = round(s.end + tail, 2); say = [[x['a'], round(min(x['b'] + .45, s.L[i + 1]['a'] - .02) if i + 1 < n else s.end - .1, 2), x['en'], x['ar'], x['w']] for i, x in enumerate(s.L)]
        open(os.path.join(here, 'time.js'), 'w', encoding='utf8').write('// written by line/when.py from the script and the voice: do not edit\nconst LINE = ' + json.dumps(dict(say=say, src=[s.L[min(src, n - 1)]['a'] + .6, s.end - .1, D['src']], end=s.end, clips=clips, **look), ensure_ascii=False) + ';\n')
    def a(s, i): return s.L[i]['a'] if i < len(s.L) else s.end
    def b(s, i): return s.L[i]['b'] if i < len(s.L) else s.end
    def word(s, i, x, last=False):
        """the second at which line i says a word that starts with x (its middle when the wording has changed)"""
        W = [q.strip('.,:?!').lower() for q in s.L[i]['en'].split()]; K = [j for j, q in enumerate(W) if q.startswith(x)]; return s.L[i]['w'][K[-1 if last else 0]] if K else (s.a(i) + s.b(i)) / 2
