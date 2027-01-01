"""On a free machine (noor-cut): fetches the drawn scenes of a long film, lays the words, cuts it, puts the finished sound under it and the file into the release noor-films. Settings: ../cut/go.json. NOOR_DRY=1: everything but the upload."""
import json, os, shutil, subprocess, sys, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(H + '/../cut/go.json')); film = G['film']; W, C = os.environ['W'], os.environ['C']; os.makedirs(C, exist_ok=True); os.makedirs(W + 'seg', exist_ok=True); os.environ['CRF'] = str(G.get('crf', 21))
sys.argv = ['cutfilm.py', film, 'none']; sys.path.insert(0, H); src = open(H + '/cutfilm.py').read(); open(H + '/cutmod.py', 'w').write(src[:src.rindex('if __name__')]); import cutmod as c
U = 'https://github.com/Eouchi147/kinoforge/releases/download/noor-videos/'; run = lambda *a, **k: subprocess.run([str(x) for x in a], check=True, **k); probe = lambda f, w='nb_frames': subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=' + w, '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
def fetch(s):
    f = f'{C}{c.PRE}_{s}.mp4'
    if os.path.exists(f): return
    run('curl', '-sL', '--fail', '--retry', 4, '-o', f, f'{U}drawn-3d-{c.PRE}_{s}-clean.mp4')
    if s in G.get('fill', {}):  # frames the drawn file lacks: the one before stands in their place, so that later pictures lie where they belong
        a, n = G['fill'][s]; run('ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f, '-vf', f'loop=loop={n}:size=1:start={a - 1},setpts=N/24/TB', '-r', 24, '-c:v', 'libx264', '-crf', 12, '-preset', 'fast', '-pix_fmt', 'yuv420p', f + '.mp4'); os.replace(f + '.mp4', f)
    if s in G.get('fewstars', {}): run(sys.executable, H + '/fewstars.py', f, f + '.mp4', *G['fewstars'][s]); os.replace(f + '.mp4', f)  # the two brightest stars leave a sky under a line that names two people
def go(a): D = json.load(open(W + 'words.json')); c.part(a[0], a[1], D); return a
if __name__ == '__main__':
    E = c.edl(); t0 = time.time(); shutil.copy(f'{H}/../cut/{film}.anchors.json', W + 'anchors.json')
    with ThreadPoolExecutor(4) as p: list(p.map(fetch, sorted({e['scene'] for e in E})))
    for s in sorted({e['scene'] for e in E}): need = max(e['first'] + min(e['have'], e['n']) for e in E if e['scene'] == s); has = int(probe(f'{C}{c.PRE}_{s}.mp4')); print(s, has, 'frames, needed to', need, flush=True); assert has >= need - 3, s + ' is too short'
    c.plan(); c.words(4); print('words', round(time.time() - t0), 's', flush=True); G_ = [[]]; n = 0
    for k, e in enumerate(E):
        if n > 500 and not e['melt']: G_.append([]); n = 0
        G_[-1].append(k); n += e['n']
    jobs = [(g, f'{W}seg/{g[0]:03}.mp4') for g in G_]
    with ProcessPoolExecutor(3) as p: [print(a[1][-7:-4], round(time.time() - t0), end=' ', flush=True) for a in p.map(go, jobs)]
    open(W + 'segs.txt', 'w').write(''.join(f"file '{o}'\n" for _, o in jobs)); out = f'{W}film-{film}.mp4'
    run('ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', W + 'segs.txt', '-i', f'{H}/../cut/{film}.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', out)
    print('\nfinished', probe(out), 'of', c.END, 'frames,', round(os.path.getsize(out) / 1e6), 'MB,', round(time.time() - t0), 's', flush=True); assert int(probe(out)) == c.END
    if not os.environ.get('NOOR_DRY'): run('gh', 'release', 'upload', 'noor-films', out, '--clobber')
