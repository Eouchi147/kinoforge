"""Professional film sound, free: the yearly GameAudioGDC bundles of sonniss.com (royalty free, commercial use, no credit needed; the raw recordings may NOT be shared as sounds, so they never enter this public repo: only file names and finished mixes do).
pro.py index out.txt          every file name in the bundles
pro.py fetch picks.json dir   only the wanted recordings, read out of the big zips in place"""
import io, json, os, re, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
UA = {'User-Agent': 'Mozilla/5.0 (film sound)'}; M = ('https://downloads.sonniss.com/', 'https://hippolytus.feralhosting.com/sonniss/')
Z = [f'Sonniss.com-GDC2024-GameAudioBundle{i}of9.zip' for i in range(1, 10)] + [f'Sonniss.com-GDC2023-GameAudioBundle{i}of14.zip' for i in range(1, 15)] + [f'Sonniss.com%20-%20GDC%202020%20-%20Game%20Audio%20Bundle%20Part{i}of14.zip' for i in range(1, 15)]
class Far(io.RawIOBase):
    """A file on the web, read piece by piece."""
    def __init__(s, u):
        r = urllib.request.urlopen(urllib.request.Request(u, headers={**UA, 'Range': 'bytes=0-0'}), timeout=60); assert r.status == 206, f'no ranges: {r.status}'; s.u, s.n, s.p, s.c = u, int(r.headers['Content-Range'].split('/')[1]), 0, {}
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p + o if w == 1 else s.n + o; return s.p
    def read(s, k=-1):
        k = s.n - s.p if k < 0 else min(k, s.n - s.p); B = 1 << 21; out = b''
        while len(out) < k:
            b, o = divmod(s.p + len(out), B)
            if b not in s.c:
                if len(s.c) > 24: s.c.pop(next(iter(s.c)))
                for t in range(4):
                    try: s.c[b] = urllib.request.urlopen(urllib.request.Request(s.u, headers={**UA, 'Range': f'bytes={b * B}-{min(s.n, (b + 1) * B) - 1}'}), timeout=120).read(); break
                    except Exception:
                        if t == 3: raise
            out += s.c[b][o:o + k - len(out)]
        s.p += k; return out
def far(z):
    e = None
    for m in M:
        try: return zipfile.ZipFile(Far(m + z))
        except Exception as x: e = x
    raise e
def index(i):
    try: return [f'{i}|{q.file_size // 1000}k|{q.filename}' for q in far(Z[i]).infolist() if q.filename.lower().endswith(('.wav', '.aif', '.aiff', '.flac'))]
    except Exception as e: return [f'{i}|no|{e}']
if __name__ == '__main__':
    if sys.argv[1] == 'index':
        with ThreadPoolExecutor(6) as p: L = [x for r in p.map(index, range(len(Z))) for x in r]
        open(sys.argv[2], 'w').write('\n'.join(L)); print(len(L), [x for x in L if '|no|' in x])
    else:
        W = json.load(open(sys.argv[2])); os.makedirs(sys.argv[3], exist_ok=True); by = {}
        for k, v in W.items(): i, f = v.split('|', 1); by.setdefault(int(i), []).append((k, f))
        def go(i):
            z = far(Z[i])
            for k, f in by[i]:
                try: open(f'{sys.argv[3]}/{k}.wav', 'wb').write(z.read(f)); print('ok', k, f, flush=True)
                except Exception as e: print('no', k, f, e, flush=True)
        with ThreadPoolExecutor(6) as p: list(p.map(go, by))
