"""join.py <part> <of> : films whose picture is on the shelf already as drawn-*.mp4 only bring their sound: shelf/join.json {"film": "drawn-....mp4"} and shelf/<film>.m4a.
Puts the two together (the picture is encoded once, the sound is copied), small enough for every network (under 49 MB), checks the length, and uploads <film>.mp4 to the release noor-videos."""
import json, os, subprocess, sys
J = json.load(open('shelf/join.json')); run = lambda *a: subprocess.run(a, check=True)
def ask(f, what, s): return float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', f'stream={what}', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout.strip().strip(','))
bad = 0
for i in sorted(J)[int(sys.argv[1])::int(sys.argv[2])]:
    run('gh', 'release', 'download', 'noor-videos', '-p', J[i], '-D', 'in', '--clobber'); p, s, o = 'in/' + J[i], f'shelf/{i}.m4a', i + '.mp4'; d = ask(p, 'duration', 'v'); k = int(43.5 * 8000 / d - 190)
    run('ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', p, '-i', s, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', f'{min(k, 9000)}k', '-bufsize', f'{min(k, 9000) * 2}k', '-pix_fmt', 'yuv420p',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', o)
    a, v, n = ask(o, 'duration', 'a'), ask(o, 'duration', 'v'), os.path.getsize(o); ok = abs(a - v) < .15 and abs(v - d) < .05 and n < 49e6; bad += not ok; print('ok ' if ok else 'BAD', i, round(v, 2), round(a, 2), n, flush=True)
    if ok: run('gh', 'release', 'upload', 'noor-videos', o, '--clobber')
    os.remove(p); os.remove(o)
sys.exit(bool(bad))
