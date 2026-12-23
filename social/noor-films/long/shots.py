"""Checks a long film's shot plan against its script and works out how long each shot lasts and what it costs to render. shots.py film-cave"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); f = sys.argv[1]; K = 12; WPM = 138
src = open(f'{H}/../scripts/src/{ {"film-cave": "ramadan1", "film-road": "ramadan2", "film-badr": "ramadan3", "film-decree": "ramadan4"}[f]}.txt').read().split('=== ')[1].split('\n')[1:]
L = [];
for x in src:
    x = x.strip()
    if x.startswith('@verse'): L.append((x, 22.))
    elif x.startswith('#'): L.append((None, 3.5))
    elif not x: L.append((None, .7))
    elif x[0] != '@' and not x.startswith('src '): e = x.split(' | ')[0]; L.append((e, len(e.split()) * 60 / WPM + .35))
P = [[y.strip() for y in x.split(' | ')] for x in open(f'{H}/{f}.shots') if x.strip() and x[0] != '#']; out, i, bad = [], 0, []
for p in P:
    j = next((j for j in range(i, len(L)) if L[j][0] and L[j][0].startswith(p[0])), None)
    if j is None: bad.append(p[0]); continue
    if out: out[-1]['secs'] = sum(s for _, s in L[i0:j])
    out.append(dict(line=p[0], set=p[1], move=p[2], see=p[3])); i0, i = j, j + 1
out[-1]['secs'] = sum(s for _, s in L[i0:]) + 6; T = 0; by = {}
for o in out: o['at'] = round(T, 1); o['secs'] = round(o['secs'], 1); T += o['secs']; q = by.setdefault(o['set'], [0, 0]); q[0] += 1; q[1] += o['secs']
print('not found:', bad); print(f'{len(out)} shots, {T / 60:.1f} minutes, longest', sorted(((o['secs'], o['line']) for o in out), reverse=True)[:12]); print({k: (n, round(s)) for k, (n, s) in by.items()}); keys = sum(o['secs'] * 24 / K + 1 for o in out if o['set'] != 'black'); print('key pictures', round(keys), 'machine hours', round(keys * 2.5 / 60), 'with 20 machines', round(keys * 2.5 / 60 / 20, 1), 'h')
json.dump(out, open(f'{H}/{f}.json', 'w'), indent=0, ensure_ascii=False)
