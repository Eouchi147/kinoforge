"""Puts another reciter into a finished film, and lets the picture wait for him.

swap.py plan <film.mp4 | sound> <out.json> <old verse file>=<new verse file> ...
    writes <out>.m4a (the film's own sound with the new voice in it) and the points where the picture has to wait: {"warp": [[new s, old s], ...]}.
    A drawn film is drawn again with them (WARP for noor-creations/render.cjs, or noor-films/warp/<film>.json for draw.sh).
swap.py film <film.mp4> <out.mp4> <old>=<new> ... [still]
    <old>@<from>+<seconds>=<new>@<from>+<seconds>: the film holds only this part of the verse (cut the new one where he breathes).
    the same, and bends the finished picture itself (for films drawn in 3D). still = nothing much moves under the verse: two frames are blended.
The old recitation is found in the film's sound by itself (it is the very same recording). Its place gets the new one, as loud as the old one;
everything before and after stays as it is. The picture follows the words of the new voice (follow.py). Silence around a verse stays as long as it was."""
import subprocess, sys, json, os, tempfile, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from follow import follow
from scipy.signal import fftconvolve
SR = 48000
def load(f, sr=SR, ch=1):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4'); return x.reshape(-1, ch) if ch > 1 else x
def where(x, q):  # normalised cross-correlation at 16 kHz: 1.0 = the same recording
    c = fftconvolve(x, q[::-1], 'valid'); E = np.cumsum(np.concatenate([[0], x.astype('f8') ** 2])); n = len(q); e = np.sqrt(np.maximum(E[n:] - E[:-n], 1e-3)); r = c / (e * np.sqrt((q.astype('f8') ** 2).sum()) + 1e-9); j = int(np.argmax(r)); return j / 16000, float(r[j])
def voice(x, sr):  # first and last moment he is heard, and how loud he is while he speaks
    n = sr // 50; e = 20 * np.log10(np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-8); v = np.where(e > np.percentile(e, 90) - 30)[0]; on = e[e > np.percentile(e, 90) - 20]; return v[0] / 50, (v[-1] + 1) / 50, float(10 * np.log10((10 ** (on / 10)).mean()))
def cut(p):  # <file>@<from>+<seconds>: only this part of a verse file
    f, _, r = p.partition('@')
    if not r: return f
    a, c = r.split('+'); o = os.path.join(tempfile.mkdtemp(), os.path.basename(f) + '.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', a, '-t', c, '-i', f, '-ac', '1', '-ar', str(SR), o], check=True); return o
def soft(K):  # the picture must not hurry and wait from word to word: its pace changes slowly, first and last moment stay
    (x0, y0), (x1, y1) = K[0], K[-1]; n = max(4, round((y1 - y0) / .4)); Y = np.linspace(y0, y1, n + 1); X = np.interp(Y, [y for _, y in K], [x for x, _ in K]); L = x0 + (x1 - x0) * (Y - y0) / (y1 - y0); r = X - L; g = np.exp(-(np.arange(-8, 9) * .4) ** 2 / 2); r = np.convolve(np.concatenate([-r[8:0:-1], r, -r[-2:-10:-1]]) if n >= 9 else np.pad(r, 8), g / g.sum(), 'valid'); r[0] = r[-1] = 0
    return [[float(x), float(y)] for x, y in zip(np.maximum.accumulate(L + r), Y)]
def plan(film, pairs):
    X = load(film, SR, 2); x16 = load(film, 16000); cuts = []
    for o, n in pairs:
        o, n = cut(o), cut(n); q = load(o, 16000); K = follow(o, n); N = load(n); at, m = where(x16, q); assert m > .9, (o, 'not found in the film', round(m, 2)); s, e, ns, ne = K[0][0], K[-1][0], K[0][1], K[-1][1]
        ol = voice(X[int((at + s) * SR):int((at + e) * SR)].mean(1), SR)[2]; nl = voice(N, SR)[2]; K = soft(K); cuts.append((at + s, at + e, N[int(max(0, ns - .06) * SR):int((ne + .12) * SR)] * 10 ** ((ol - nl) / 20), [(a + at, b - ns) for a, b in K], os.path.basename(n)))
    cuts.sort(key=lambda c: c[0]); snd = []; warp = [[0, 0]]; t = 0.0; T = 0.0  # t: the old film's clock, T: the new one's
    for a, b, N, K, name in cuts:
        f = int(.03 * SR); N = np.clip(N, -.89, .89).copy(); N[:f] *= np.linspace(0, 1, f); N[-2 * f:] *= np.linspace(1, 0, 2 * f); snd += [X[int(t * SR):int((a - .06) * SR)], np.stack([N, N], 1)]; T += a - t; warp += [[round(T + y, 3), round(x, 3)] for x, y in K]; T += K[-1][1] + .12; t = b + .12
        print(f'{name}: {a:.2f} to {b:.2f} s in the film, {b - a:.1f} s before, {K[-1][1]:.1f} s now')
    snd.append(X[int(t * SR):]); return np.concatenate(snd).astype('f4'), warp, len(X) / SR
def sound(snd, out): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], input=snd.tobytes(), check=True)
def bend(film, out, snd, warp, still=False, crf=17):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate,nb_frames', '-of', 'csv=p=0', film], capture_output=True, text=True).stdout.strip().split(','); a, b = r[0].split('/'); fps = float(a) / float(b); total = int(r[1])
    Z = [[round(x * fps), round(y * fps)] for x, y in warp]; Z.append([Z[-1][0] + total - Z[-1][1], total]); seg = [(y0, y1, x1 - x0) for (x0, y0), (x1, y1) in zip(Z, Z[1:]) if x1 > x0]
    enc = ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000', '-r', f'{fps:g}']; P = []; L = []
    for i, (a, b, n) in enumerate(seg):  # the parts are encoded side by side, then joined without another loss
        f = '' if n == b - a else f',setpts=PTS*{n / (b - a):.6f},' + (f'framerate=fps={fps:g}:scene=100' if still else f'minterpolate=fps={fps:g}:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none'); p = f'{out}.part{i}.mp4'; L.append(p)
        P.append(subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, a - .5) / fps:.6f}', '-i', film, '-an', '-vf', f'trim=end_frame={b - a + (2 if f else 0)},setpts=PTS-STARTPTS{f},tpad=stop_mode=clone:stop=60,trim=end_frame={n},setpts=PTS-STARTPTS', *enc, p]))
        if len(P) % 4 == 0: [p.wait() for p in P]
    assert not any(p.wait() for p in P), 'a part failed'; open(out + '.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in L)); sound(snd, out + '.m4a')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-i', out + '.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', out], check=True)
    for p in L + [out + '.m4a', out + '.txt']: os.remove(p)
if __name__ == '__main__':
    P = [a.split('=') for a in sys.argv[4:] if '=' in a]; S, W, secs = plan(sys.argv[2], P); o = sys.argv[3]
    if sys.argv[1] == 'plan': sound(S, o.rsplit('.', 1)[0] + '.m4a'); json.dump({'warp': W, 'seconds': round(len(S) / SR, 3)}, open(o, 'w')); print(W, round(len(S) / SR, 2), 's')
    else: bend(sys.argv[2], o, S, W, 'still' in sys.argv)
