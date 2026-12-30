"""Where a finished film and its cover lie. A release holds 1,000 files at most, so there are two: noor-videos (the films of first.txt, all drawn pieces, manifest.json, private.json) and noor-films (every finished film made after 30 Dec 2026).
python3 where.py put : uploads shelf/*.mp4 and shelf/*.jpg, each to its own."""
import glob, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); FIRST = set(open(H + '/first.txt').read().split())
def home(film): return 'noor-videos' if film in FIRST or '-test-' in film else 'noor-films'
def url(film, end): return f'https://github.com/Eouchi147/kinoforge/releases/download/{home(film)}/{film}.{end}'
if __name__ == '__main__':
    for f in sorted(glob.glob('shelf/*.mp4') + glob.glob('shelf/*.jpg')): subprocess.run(['gh', 'release', 'upload', home(os.path.basename(f)[:-4]), f, '--clobber'], check=True)
