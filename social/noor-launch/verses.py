"""verses.py <assets.tsv> <lengths.json> <since> : writes verses.json, the verse reels in their new look that the website may post (it reads the list from the release noor-verses).
assets.tsv: name, bytes, updated_at of every file in that release; lengths.json: {id: [w, h, video seconds, sound seconds, codec, has cover]} as measured from the release.
A verse is listed when its film and its still are there, 1080x1920, sound as long as the picture, and, when verses-go.json asked to draw it again, only if its film is newer than <since>."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); U = 'https://github.com/Eouchi147/kinoforge/releases/download/noor-verses/'
A = {a[0]: (int(a[1]), a[2]) for a in (l.rstrip('\n').split('\t') for l in open(sys.argv[1]))}; L = json.load(open(sys.argv[2])); since = sys.argv[3]
V = json.load(open(f'{H}/../noor-films/verses.json')); again = set(json.load(open(f'{H}/../noor-films/verses-go.json')).get('again', [])); R, wait = [], []
for i in V:
    f, c, m = A.get(i + '.mp4'), A.get(i + '-cover.jpg'), L.get(i)
    ok = f and c and m and m[0] == 1080 and m[1] == 1920 and abs(m[2] - m[3]) < .2 and 1e5 < f[0] < 49e6 and 1e4 < c[0] < 8e6 and (i not in again or f[1] > since)
    (R if ok else wait).append({'id': i, 'seconds': round(m[2], 2), 'video': f'{U}{i}.mp4', 'cover': f'{U}{i}-cover.jpg'} if ok else i)
json.dump({'videos': R}, open(f'{H}/verses.json', 'w'), indent=1); print(len(R), 'listed,', len(wait), 'wait:', *wait[:6])
