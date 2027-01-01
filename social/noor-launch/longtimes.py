"""python3 longtimes.py : writes the real length and the real chapter times of every long film (and its upright minute) into its text in drafts/, from noor-3d/films/<film>.json.
Run it after every edit.py / minute.py. Texts in captions/ (approved films) are only compared, never changed."""
import glob, json, os, re
H = os.path.dirname(os.path.abspath(__file__))
for p in sorted(glob.glob(f'{H}/../noor-3d/films/*.json')):
    f = os.path.basename(p)[:-5]
    if '.' in f: continue
    J = json.load(open(p)); q = [x for x in (f'{H}/drafts/film-{f}.txt', f'{H}/captions/film-{f}.txt') if os.path.exists(x)]
    if not q or 'frames' not in J: continue
    s = t = open(q[0]).read(); secs = round(J['frames'] / 24, 3); s = re.sub(r'^seconds: .*$', f'seconds: {secs}', s, flags=re.M)
    for c in J.get('chapters', []):
        a = int(c.get('a', c.get('at'))); n = c.get('en') or c.get('title'); s, k = re.subn(r'^\d+:\d\d ' + re.escape(n) + '$', f'{a // 60}:{a % 60:02d} {n}', s, flags=re.M)
        if k != 1: print('CHAPTER NOT IN THE TEXT', f, n)
    if s != t and 'drafts' in q[0]: open(q[0], 'w').write(s)
    print(f'{f:12} {secs:8.3f} s', 'same' if s == t else 'corrected' if 'drafts' in q[0] else 'DIFFERENT, approved text: look at it')
