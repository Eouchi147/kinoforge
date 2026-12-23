"""The wanted recordings, shortened to the part that matters, in one locked box: the licence forbids sharing them as sounds, and this repo is public. Only the session that holds the key can open it. cut.py <dir of wavs> <out dir>"""
import glob, os, subprocess, sys
import numpy as np
D, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); T = '/tmp/box'; os.makedirs(T, exist_ok=True); S = 48000; KEEP = 16
for f in sorted(glob.glob(D + '/*.wav')):
    k = os.path.basename(f)[:-4]; r = subprocess.run(['ffmpeg', '-v', 'error', '-t', '240', '-i', f, '-ac', '2', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True)
    a = np.frombuffer(r.stdout, np.float32).reshape(-1, 2)
    if not len(a): print('empty', k, r.stderr[-200:]); continue
    n = S * KEEP
    if len(a) > n: h = S // 4; e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); i = max(0, int(np.argmax(e)) * h - S * 2); i = min(i, len(a) - n); a = a[i:i + n]  # around its clearest moment
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(S), '-i', '-', '-sample_fmt', 's16', f'{T}/{k}.flac'], input=a.tobytes(), check=True); print(k, round(len(a) / S, 1), 's, peak', round(float(np.abs(a).max()), 3))
here = os.path.dirname(os.path.abspath(__file__)); subprocess.run(f'tar cf /tmp/box.tar -C {T} . && openssl cms -encrypt -binary -aes256 -outform DER -in /tmp/box.tar -out {O}/box.cms {here}/box.pem', shell=True, check=True); print(os.path.getsize(f'{O}/box.cms') // 1000, 'kB')
