"""sync.py [film ...]: brings the corrected scripts back into the source files. ../<film>.json holds the words of a film; The Thread, Show Me How and the long films read them from here, and make.py writes the json files again from here,
so after a correction in a json file (noor-films/clear/ap.py, noor-tales/write.py) run this. Line by line where a film kept its beats, else the whole film is written new."""
import contextlib, glob, io, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import make
def sync(films=None):
    done = []
    for p in sorted(glob.glob(H + '/*.txt')):
        if os.path.basename(p) == 'approved.txt': continue
        with contextlib.redirect_stdout(io.StringIO()): P = {d['id']: d for d in make.parse(p)}
        part = re.split(r'(?m)^(?==== )', open(p, encoding='utf-8').read()); new = []
        for s in part:
            m = re.match(r'=== (\S+) \|', s); i = m and m[1]; q = f'{H}/../{i}.json'
            if not i or films and i not in films or not os.path.exists(q): new.append(s); continue
            J = json.load(open(q, encoding='utf-8')); d = P[i]; B = J['beats']; same = lambda k: J.get(k) == d.get(k)
            if d['beats'] == B and same('cover') and same('caption') and same('title') and same('layout'): new.append(s); continue
            done.append(i); L = s.split('\n'); out = []; tail = len(L) - len(s.rstrip('\n').split('\n')); L[0] = L[0].replace(f"| {d['title']} |", f"| {J['title']} |", 1); L[0] = L[0].replace('| ' + d['layout'], '| ' + J['layout'], 1)
            if [len(b) for b in B] == [len(b) for b in d['beats']]:
                it = iter([l for b in B for l in b]); cap = iter(J.get('caption', []))
                for x in L:
                    y = x.strip()
                    if y.startswith('cover ') and J.get('cover'): x = 'cover ' + J['cover']
                    elif y.startswith('cap ') and len(J.get('caption', [])) == len(d.get('caption', [])): x = 'cap ' + next(cap)
                    elif y.startswith(('@say ', '@silent ')): l = next(it); x = f'@{l[2]} {l[1]} | {l[0]}'
                    elif y and not re.match(r'===|src |cover |cap |tags |flag |page |# |@', y): l = next(it); x = f'{l[0]} | {l[1]}'
                    out.append(x)
                assert next(it, None) is None, i
            else:
                V = J.get('verses') or ([J['verse']] if J.get('verse') else []); out = [L[0], *('src ' + x for x in J.get('sources', [])), *(['cover ' + J['cover']] if J.get('cover') else []), *('cap ' + x for x in J.get('caption', [])), *(['tags ' + ' '.join(J['tags'])] if J.get('tags') else []), *('flag ' + x for x in J.get('flags', [])), *(['page ' + J['page']] if J.get('page') else [])]
                for k, b in enumerate(B): out += [*(f'@{l[2]} {l[1]} | {l[0]}' if len(l) > 2 else f'{l[0]} | {l[1]}' for l in b), '', *(y for v in V if v.get('after') == k for y in ('@verse ' + v['ref'].split()[-1], ''))]
                out = out[:-1] + [''] * tail
            new.append('\n'.join(out))
        t = ''.join(new)
        if t != ''.join(part): open(p, 'w', encoding='utf-8').write(t)
    return done
if __name__ == '__main__':
    done = sync(sys.argv[1:]); print(len(done), 'films brought back', *done[:400])
