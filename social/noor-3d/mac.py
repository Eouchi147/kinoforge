"""A Mac helps the runners with the living 3D scenes: draws whole scenes on its graphics chip, one after another, and stops safely at any time (start it again and it goes on where it was).
Usage: python social/noor-3d/mac.py <scene> [<scene> ...] ; "python social/noor-3d/mac.py test <scene>" draws three pictures and says how long one takes. Needs the Python that noor-films/mac/work.py uses (bpy, numpy, scipy, pillow, opencv, imageio-ffmpeg) and `gh`.
A finished scene goes to the release noor-videos as drawn-3d-<scene>-clean.mp4, the same file the lane noor-3d makes. Nothing is published."""
import glob, os, re, shutil, subprocess, sys, time, urllib.request
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..'); REPO = 'Eouchi147/kinoforge'; STEP = 96; W, H = 1440, 810
import imageio_ffmpeg
ff = imageio_ffmpeg.get_ffmpeg_exe(); dev = 'METAL' if sys.platform == 'darwin' else 'CPU'; test = sys.argv[1] == 'test'
def draw(scene, a, b, out, log):  # a fresh Blender every 96 pictures: nothing piles up in memory
    w, h = (H, W) if scene.startswith('tall_') else (W, H)  # tall_*: the upright pictures of the phones
    return subprocess.run([sys.executable, R + '/harness/blender_render.py', f'social/noor-3d/{scene}', '--out', out, '--w', str(w), '--h', str(h), '--fps', '24', '--start', str(a), '--end', str(b), '--device', dev], cwd=R, stdout=log, stderr=subprocess.STDOUT).returncode
def total(scene):  # how many pictures the scene has: the renderer says it itself
    q = subprocess.run([sys.executable, '-c', f"import bpy,sys,importlib.util as u;d='{R}/social/noor-3d/{scene}';sys.path.insert(0,d);s=u.spec_from_file_location('k',d+'/blender.py');m=u.module_from_spec(s);s.loader.exec_module(m);print('PICTURES',round(sum(x['dur'] for x in m.SHOTS)*24))"], capture_output=True, text=True, cwd=R); return int(re.search(r'PICTURES (\d+)', q.stdout).group(1))
def elsewhere():  # scenes the free machines draw: films/not-mac.txt as it stands on the branch now, so a running list can be changed without touching the Mac
    try: return set(urllib.request.urlopen(f'https://raw.githubusercontent.com/{REPO}/claude/project-thread-wvf1ax/social/noor-3d/films/not-mac.txt', timeout=20).read().decode().split())
    except Exception: return set()
for scene in sys.argv[2:] if test else sys.argv[1:]:
    subprocess.run(['git', '-C', R, 'pull', '-q', '--ff-only'])  # every scene is drawn as it stands on the branch now (badr_card was drawn from an old copy on 2 Jan)
    if not test and scene in elsewhere(): print(scene, 'is drawn by the free machines', flush=True); continue
    keep = f'{R}/out/mac3d/{scene}'; os.makedirs(keep, exist_ok=True); n = total(scene); t0 = time.time()
    if os.path.exists(keep + '/sent'): continue
    if test:
        with open(keep + '/test.log', 'w') as log: r = draw(scene, n // 2, n // 2 + 6, keep + '/test', log)
        print(scene, n, 'pictures', 'error, see test.log' if r else [x.strip() for x in open(keep + '/test.log') if 'built in' in x or 's/frame' in x or x.startswith('GPU')], flush=True); continue
    bad = False
    for a in range(0, n, STEP):
        p = f'{keep}/clean-{a:05d}.mp4'; b = min(n, a + STEP); out = f'{R}/out/3d-{scene}'
        if os.path.exists(p): continue
        if shutil.disk_usage(R).free < 9e9: sys.exit('less than 9 GB free on this disk: stopped, nothing lost')
        shutil.rmtree(out, ignore_errors=True); t = time.time()
        with open(f'{keep}/{a:05d}.log', 'w') as log: r = draw(scene, a, b, out, log)
        if r or len(glob.glob(out + '/frames/*.png')) != b - a: print(f'{scene} {a} to {b}: error, see its log', flush=True); bad = True; continue
        subprocess.run([ff, '-nostdin', '-y', '-v', 'error', '-framerate', '24', '-start_number', str(a), '-i', out + '/frames/%05d.png', '-vf', 'scale=in_range=pc:out_range=tv,format=yuv420p', '-color_range', 'tv', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', p + '.part.mp4'], check=True); os.replace(p + '.part.mp4', p)
        shutil.rmtree(out, ignore_errors=True); print(f'{scene} {a} to {b} of {n}: {(time.time() - t) / (b - a):.1f} s a picture', flush=True)
    if bad: continue
    open(keep + '/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in sorted(glob.glob(keep + '/clean-?????.mp4')))); film = f'{keep}/drawn-3d-{scene}-clean.mp4'
    subprocess.run([ff, '-nostdin', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', keep + '/list.txt', '-c', 'copy', '-movflags', '+faststart', film], check=True)
    if subprocess.run(['gh', 'release', 'upload', 'noor-videos', film, '--clobber', '-R', REPO]).returncode: print(scene, 'drawn but not sent', flush=True); continue
    open(keep + '/sent', 'w').write('yes'); [os.remove(x) for x in glob.glob(keep + '/*.mp4')]; print(f'{scene}: sent, {n} pictures, {(time.time() - t0) / 60:.0f} min', flush=True)
