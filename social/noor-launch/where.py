"""Where a finished film and its cover lie. A release holds 1,000 files at most, so there are two: noor-videos (the films of first.txt, all drawn pieces, manifest.json, private.json) and noor-films (every finished film made after 30 Dec 2026).
python3 where.py put : uploads shelf/*.mp4 and shelf/*.jpg, each to its own."""
import glob, os, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); FIRST = set(open(H + '/first.txt').read().split())
def home(film): return 'noor-videos' if film in FIRST or '-test-' in film else 'noor-films'
def url(film, end): return f'https://github.com/Eouchi147/kinoforge/releases/download/{home(film)}/{film}.{end}'
def put(f):
    for k in range(4):  # GitHub refuses an upload now and then
        if subprocess.run(['gh', 'release', 'upload', home(os.path.basename(f)[:-4]), f, '--clobber']).returncode == 0: return
        time.sleep(10 * (k + 1))
    raise SystemExit('not uploaded: ' + f)
if __name__ == '__main__':
    there = {r: dict(l.rsplit(' ', 1) for l in subprocess.run(['gh', 'release', 'view', r, '--json', 'assets', '--jq', '.assets[]|.name+" "+(.size|tostring)'], capture_output=True, text=True, check=True).stdout.splitlines()) for r in ('noor-videos', 'noor-films')}
    for f in sorted(glob.glob('shelf/*.mp4') + glob.glob('shelf/*.jpg')):
        n = os.path.basename(f)
        if n.endswith('.jpg') and there[home(n[:-4])].get(n) == str(os.path.getsize(f)): print('there already', n); continue  # the same cover
        put(f)
