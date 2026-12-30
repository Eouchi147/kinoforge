"""join.py <part> <of> : films whose picture is on the shelf already as drawn-*.mp4 only bring their sound: shelf/join.json {"film": "drawn-....mp4"} and shelf/<film>.m4a.
Puts the two together (the picture is encoded once, the sound is copied), small enough for every network (under 49 MB), checks the length, and uploads <film>.mp4 to its release (where.py).
A picture may also be put together from stretches, when only some seconds were drawn again: {"film": [["drawn-a.mp4", 0, 544], ["drawn-b.mp4", 0, 445], ["drawn-a.mp4", 989, 1338]]} (frames, the last one not included). A stretch may also lie in the tree, as shelf/open/<film>.mp4: ["open/<film>.mp4", 0, 111]."""
import json, os, shutil, subprocess, sys
from first import light
from where import home
J = json.load(open('shelf/join.json')); run = lambda *a: subprocess.run(a, check=True)
def ask(f, what, s): return float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', f'stream={what}', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout.strip().strip(','))
bad = 0
for i in sorted(J)[int(sys.argv[1])::int(sys.argv[2])]:
    W = [[J[i], 0, 0]] if isinstance(J[i], str) else J[i]; names = sorted({w[0] for w in W})
    for f in names:
        if os.path.exists('shelf/' + f): os.makedirs(os.path.dirname('in/' + f), exist_ok=True); shutil.copy('shelf/' + f, 'in/' + f)  # a new stretch that came with the push: shelf/open/<film>.mp4
        else: run('gh', 'release', 'download', 'noor-videos', '-p', f, '-D', 'in', '--clobber')
    p, s, o = 'in/' + W[0][0], f'shelf/{i}.m4a', i + '.mp4'
    if len(W) > 1:
        run('ffmpeg', '-nostdin', '-v', 'error', '-y', *[x for w in W for x in ('-i', 'in/' + w[0])], '-filter_complex', ';'.join(f'[{k}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{k}]' for k, (_, a, b) in enumerate(W)) + ';' + ''.join(f'[v{k}]' for k in range(len(W))) + f'concat=n={len(W)}:v=1:a=0[o]', '-map', '[o]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '8', 'in/whole.mp4'); p = 'in/whole.mp4'
        n = int(ask(p, 'nb_frames', 'v')); assert n == sum(b - a for _, a, b in W), (i, n, W)
    d = ask(p, 'duration', 'v'); k = int(43.5 * 8000 / d - 190)
    run('ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', p, '-i', s, '-map', '0:v:0', '-map', '1:a:0', *(['-vf', light(p)] if light(p) else []), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', f'{min(k, 9000)}k', '-bufsize', f'{min(k, 9000) * 2}k', '-pix_fmt', 'yuv420p',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', o)
    a, v, n = ask(o, 'duration', 'a'), ask(o, 'duration', 'v'), os.path.getsize(o); ok = abs(a - v) < .15 and abs(v - d) < .05 and n < 49e6; bad += not ok; print('ok ' if ok else 'BAD', i, round(v, 2), round(a, 2), n, flush=True)
    if ok: run('gh', 'release', 'upload', home(i), o, '--clobber')
    os.remove(p); os.remove(o)
sys.exit(bool(bad))
