"""A Mac helps the runners: draws the parts of a long film on its graphics chip, one after another, and stops safely at any time (start it again and it goes on where it was).
Usage: python work.py <film> [first part] [last part] ; 60 parts a film, the same cut as noor-long.yml. Needs bpy, OpenEXR, opencv, numba, numpy, imageio-ffmpeg in this Python.
Every finished piece goes to the release noor-parts as <film>.<shot>-<piece>.mkv when `gh` is signed in, otherwise it stays in the folder parts/<film>. Nothing is published."""
import glob, os, shutil, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/../../..'); REPO = 'Eouchi147/kinoforge'
f, a, b = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0, int(sys.argv[3]) if len(sys.argv) > 3 else 59
import imageio_ffmpeg
bin_ = R + '/out/bin'; os.makedirs(bin_, exist_ok=True); ff = bin_ + '/ffmpeg'
if not os.path.exists(ff): os.symlink(imageio_ffmpeg.get_ffmpeg_exe(), ff)
env = {**os.environ, 'PATH': bin_ + ':' + os.environ['PATH'], 'NOOR_DEVICE': 'METAL' if sys.platform == 'darwin' else 'CPU'}
subprocess.run([ff, '-v', 'error', '-f', 'lavfi', '-i', 'color=s=64x64:d=0.2', '-pix_fmt', 'yuv420p10le', '-c:v', 'libx265', '-x265-params', 'log-level=error', '-f', 'null', '-'], check=True)  # can this ffmpeg write what the lane reads?
gh = shutil.which('gh') and subprocess.run(['gh', 'api', f'repos/{REPO}', '--jq', '.permissions.push'], capture_output=True, text=True).stdout.strip() == 'true'; print('pieces go to', 'the release noor-parts' if gh else 'the folder parts/ only', flush=True)
if gh and subprocess.run(['gh', 'release', 'view', 'noor-parts', '-R', REPO], capture_output=True).returncode: subprocess.run(['gh', 'release', 'create', 'noor-parts', '-R', REPO, '--prerelease', '--title', 'Noor film pieces (work in progress)', '--notes', 'Pieces of films that are being made. Not published.'], check=True)
keep = f'{R}/parts/{f}'; os.makedirs(keep, exist_ok=True)
for s in range(a, b + 1):
    ok = f'{keep}/part-{s:02d}.done'
    if os.path.exists(ok): continue
    if shutil.disk_usage(R).free < 15e9: sys.exit('less than 15 GB free on this disk: stopped, nothing lost')
    t = time.time(); out = f'{R}/out/{f}-{s:02d}'; shutil.rmtree(out, ignore_errors=True)
    with open(f'{keep}/part-{s:02d}.log', 'w') as log: r = subprocess.run([sys.executable, R + '/social/noor-films/long/film.py', 'shoot', f, str(s), '60', '1920', '1080', out], env=env, stdout=log, stderr=subprocess.STDOUT)
    if r.returncode: print(f'part {s} stopped with an error, see its log', flush=True); continue
    for p in sorted(glob.glob(out + '/*.mkv')):
        q = f'{keep}/{f}.{os.path.basename(p)}'; os.replace(p, q)
        if gh and subprocess.run(['gh', 'release', 'upload', 'noor-parts', q, '--clobber', '-R', REPO]).returncode: print('not sent', q, flush=True)
        elif gh: os.remove(q)  # the release has it; the Mac's disk stays free
    shutil.rmtree(out, ignore_errors=True); open(ok, 'w').write(str(round(time.time() - t))); print(f'part {s} of {f} done in {(time.time() - t) / 60:.1f} min', flush=True)
