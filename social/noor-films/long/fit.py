"""fit.py: a film that is drawn already gets new words. The pictures stay where they fit, only the shots that became too short are drawn again.
fit.py names [film ...]   the first words in <film>.shots that the script no longer has, with the lines around them
fit.py move <commit before the new words> [film ...]   writes the new first words into <film>.shots: the scripts keep their number of lines, so every picture stays with its line
fit.py go <commit of the drawing> <run id> <film ...>   after `film.py plan <film>` with the new voices: compares every shot with the one that was drawn (film.json at that commit) and prints the entries for go.json"""
import glob, json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../scripts/'
def lines(f):
    J = json.load(open(S + f + '.json')); return [l[0] for b in J['beats'] for l in b]
def names(F):
    for f in F:
        if not os.path.exists(S + f + '.json'): continue
        L = lines(f); i = 0
        for n, x in enumerate(open(f'{H}/{f}.shots')):
            if not x.strip() or x[0] == '#' or x[0] == '@': continue
            p = x.split(' | ')[0].strip(); j = next((j for j in range(i, len(L)) if L[j].startswith(p)), None)
            if j is None: print(f, n + 1, '|', p, '| after:', L[max(0, i - 1)][:60], '| then:', ' / '.join(y[:42] for y in L[i:i + 3]))
            else: i = j
def move(c, F):
    for f in F:
        if not os.path.exists(S + f + '.json'): continue
        r = subprocess.run(['git', 'show', f'{c}:./../scripts/{f}.json'], cwd=H, capture_output=True, text=True); L = lines(f)
        if r.returncode: print(f, 'no old script'); continue
        O = [l[0] for b in json.loads(r.stdout)['beats'] for l in b]
        if len(O) != len(L): print(f, 'other number of lines', len(O), len(L)); continue
        T = open(f'{H}/{f}.shots').read().split('\n'); i = i2 = 0; n = 0
        for k, x in enumerate(T):
            if not x.strip() or x[0] in '#@': continue
            p, rest = x.split(' | ', 1); q = p.strip(); j = next((j for j in range(i, len(O)) if O[j].startswith(q)), None)
            if j is None: print(f, 'was not in the old script either:', q); continue
            i = j; w = L[j].split(); m = next((m for m in range(min(2, len(w)), len(w) + 1) if next(y for y in range(i2, len(L)) if L[y].startswith(' '.join(w[:m]))) == j), None)
            if L[j].startswith(q) and next(y for y in range(i2, len(L)) if L[y].startswith(q)) == j: i2 = j; continue
            if m is None: print(f, 'same words twice:', L[j]); continue
            T[k] = ' '.join(w[:m]) + ' | ' + rest; i2 = j; n += 1
        open(f'{H}/{f}.shots', 'w').write('\n'.join(T)); print(f, n, end='; ')
def go(c, run, F):
    out = []
    for f in F:
        old = json.loads(subprocess.run(['git', 'show', f'{c}:./{f}.film.json'], cwd=H, capture_output=True, text=True, check=True).stdout)['shots']; new = json.load(open(f'{H}/{f}.film.json'))['shots']
        assert len(old) == len(new), (f, 'other number of shots', len(old), len(new))
        again = [i for i, (a, b) in enumerate(zip(old, new)) if b['scene'] and ((a['scene'], a['shot']) != (b['scene'], b['shot']) or b['frames'] > a['frames'] * 1.08)]
        out.append(dict(film=f, job='short', w=1080, h=1920, shards=max(1, len(again)), at_once=3, also=[run], **({'shots': again} if again else {'only': []}))); print(f, 'shots', len(new), 'again', again, file=sys.stderr)
    print(json.dumps(out))
if __name__ == '__main__':
    if sys.argv[1] == 'names': names(sys.argv[2:] or sorted(os.path.basename(p)[:-6] for p in glob.glob(H + '/*.shots')))
    elif sys.argv[1] == 'move': move(sys.argv[2], sys.argv[3:] or sorted(b for b in (os.path.basename(p)[:-6] for p in glob.glob(H + '/*.shots')) if not b.startswith('film-')))
    else: go(sys.argv[2], sys.argv[3], sys.argv[4:])
