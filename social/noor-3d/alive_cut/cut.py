"""The two sample scenes of the new look, cut to the narrator's words. python3 cut.py plan|words|pic|sound|all   (W = work folder with city.mp4, market.mp4, map.mp4, caravan.mp4, map/anchors, guards.json)"""
import glob, json, math, os, subprocess, sys
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get('W', '/home/user/build/alive/'); FPS = 24; S = 48000; TK = H + '/../../noor-voices/takes/'
CITY, MARKET, MAP, CARAVAN, DIS = 84, 318, 156, 306, 10  # frames; DIS = the map melts into the real caravan
GAP = 14  # dark frames between the two scenes
A1 = 0; A2 = CITY; B0 = CITY + MARKET + GAP; B1 = B0 + MAP - DIS; END = B1 + CARAVAN + 8; f2 = lambda f: f / FPS
m0, c0 = f2(B0), f2(B1)
VOICE = [('film-cave-006__fd', a, b, t) for a, b, t in ((0, 1.78, 1.72), (1.80, 4.06, 3.75), (4.14, 7.56, 6.42), (7.64, 9.55, 10.42), (9.62, 11.96, 13.05))] + [('film-badr-006__fd', a, b, t) for a, b, t in ((0, 1.36, m0 + .35), (1.56, 4.46, m0 + 2.1), (4.60, 6.10, c0 + .75), (6.30, 9.02, c0 + 3.60), (9.10, 11.14, c0 + 9.1))]
LINES = [('This city is Makkah.', 'هذه المدينة هي مكة.', 0), ('If you are rich here, life is good.', 'إن كنت غنيًّا هنا، فالحياة جميلة.', 1), ('There is silk from the south, and spice, and leather.', 'حرير، وتوابل، وجلود.', 2), ('If you are poor, you borrow.', 'وإن كنت فقيرًا اقترضت،', 3), ("If you can't pay, you belong to someone.", 'فإن عجزت صرت ملكًا لغيرك.', 4), ('Then news comes.', 'ثم جاء الخبر.', 5), ('The biggest caravan of the year is on its way home to Makkah.', 'أكبر قافلة في السنة عائدة إلى مكة.', 6), ('A thousand camels.', 'ألف بعير.', 7), ('Full of goods bought with money taken from them.', 'تحمل تجارة قريش، وفيها أموال من أخرجوهم.', 8), ('And there are only about forty guards.', 'وليس معها إلا نحو أربعين رجلًا.', 9)]
CUES = [(.05, 'songbird'), (5.58, 'flutter'), (m0 + .02, 'page'), (m0 + 5.0, 'air')]
def plan():
    M = {int(os.path.basename(f)[:5]): json.load(open(f)) for f in glob.glob(W + 'map/anchors/*.json')}; G = json.load(open(W + 'guards.json')) if os.path.exists(W + 'guards.json') else {}
    L = [(VOICE[k][3] - .08, VOICE[k][3] + VOICE[k][2] - VOICE[k][1] + .12, e, a) for e, a, k in LINES]; D = dict(title=.35, map=m0, thousand=c0 + .55, wide=c0 + 1.633, guards=c0 + 8.75, forty=c0 + 9.6); json.dump(dict(L=L, M=M, G=G, D=D, secs=END / FPS), open(W + 'plan.json', 'w'), ensure_ascii=False); print('secs', END / FPS, 'map', m0, 'caravan', c0)
def words(*t): subprocess.run(['node', H + '/words.mjs', W + 'plan.json', W + 'words', *t], check=True)
_v = None
def grade(x, warm=0.):
    """x: uint8 rgb of the scene; a little more depth, colour and falloff to the corners"""
    global _v
    w, h = (1920, 1080) if x.shape[1] > x.shape[0] else (1080, 1920)  # a phone's upright picture stays upright
    x = cv2.resize(x, (w, h), interpolation=cv2.INTER_LANCZOS4) if x.shape[1] != w else x; b = cv2.GaussianBlur(x, (0, 0), 1.3); x = cv2.addWeighted(x, 1.35, b, -.35, 0)
    if _v is None:
        c = np.arange(256) / 255.; s = c + .16 * np.sin(2 * np.pi * (c - .5)) / (2 * np.pi) * 2.2 * -1 * -1 * (c * (1 - c) * 4) ** .5; k = 1 / (1 + np.exp(-(c - .46) * 5.2)); k = (k - k[0]) / (k[-1] - k[0]); s = .45 * c + .55 * k; lut = [np.clip(255 * (s + d * (1 - s) ** 2 * s ** .5 * 2), 0, 255).astype(np.uint8) for d in (-.004, .002, .016)]
        yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / 1.414; _v = (np.dstack([l.reshape(1, 256) for l in lut]), np.repeat((1 - .24 * np.clip(r - .35, 0, 1) ** 1.6 / .65 ** 1.6)[..., None], 3, 2).astype(np.float32))
    x = cv2.LUT(x, _v[0]); g = cv2.cvtColor(x, cv2.COLOR_RGB2GRAY); x = cv2.addWeighted(x, 1.20, cv2.merge([g, g, g]), -.20, 0); return cv2.multiply(x, _v[1], dtype=cv2.CV_8U)
def reader(f):
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(',').split(','))
    while (b := p.stdout.read(w * h * 3)): yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
def pic():
    from concurrent.futures import ThreadPoolExecutor as Pool
    r = {k: reader(W + k + '.mp4') for k in ('city', 'market', 'caravan', 'map')}; O = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '24', '-i', '-', '-vf', 'noise=alls=5:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', W + 'pic.mp4'], stdin=subprocess.PIPE); g = np.random.default_rng(1); last = None
    for i in range(END):
        if i < A2: x = grade(next(r['city']))
        elif i < A2 + MARKET: x = grade(next(r['market']))
        elif i < B0: x = np.zeros((1080, 1920, 3), np.uint8)
        elif i < B1: x = grade(next(r['map']))
        elif i < B1 + CARAVAN:
            x = grade(next(r['caravan']))
            if i < B1 + DIS: k = (i - B1 + 1) / (DIS + 1); k = k * k * (3 - 2 * k); x = cv2.addWeighted(x, k, grade(next(r['map'])), 1 - k, 0)
        else: x = last
        last = x; f = 1.
        if i < 8: f = (i / 8) ** 1.5
        if A2 + MARKET - 12 <= i < B0: f = max(0, (A2 + MARKET - i) / 12) ** 1.2
        if B0 <= i < B0 + 8: f = ((i - B0) / 8) ** 1.2
        if i > END - 22: f = max(0, (END - 1 - i) / 21) ** 1.2
        if f < 1: x = cv2.convertScaleAbs(x, alpha=f)
        w = cv2.imread(f'{W}words/{i:05d}.png', cv2.IMREAD_UNCHANGED)
        if w is not None and w[..., 3].any(): ys, xs = np.where(w[..., 3] > 0); a, b, c, d = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; q = w[a:b, c:d].astype(np.float32); al = q[..., 3:] / 255 * f; x = x.copy(); x[a:b, c:d] = np.clip(x[a:b, c:d] * (1 - al) + q[..., 2::-1] * al, 0, 255).astype(np.uint8)
        O.stdin.write(x.tobytes())
    O.stdin.close(); assert O.wait() == 0
def sound():
    import wave; N = int(END / FPS * S); v = np.zeros(N)
    for f, a, b, t in VOICE:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', TK + f + '.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(S), '-'], capture_output=True, check=True).stdout, np.float32)[int(a * S):int(b * S)].astype(float); k = int(.012 * S); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = int(t * S); v[i:i + len(x)] += x[:N - i]
    v *= 10 ** (-19 / 20) / np.sqrt((v[np.abs(v) > .01] ** 2).mean()); w = wave.open(W + 'voice.wav', 'w'); w.setparams((1, 2, S, 0, 'NONE', '')); w.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); json.dump(CUES, open(W + 'cues.json', 'w'))
def finish():
    """beds of both scenes in one, the approved sounds, the loudness of all our films"""
    import wave; rd = lambda f: np.frombuffer(wave.open(f).readframes(10 ** 9), np.int16).reshape(-1, 2).astype(float); N = int(END / FPS * S); a, b = rd(W + 'b1.wav'), rd(W + 'b2.wav'); o = np.zeros((N, 2)); k = int((m0 - .15) * S); a = a[:k]; n = int(1.1 * S); a[-n:] *= np.linspace(1, 0, n)[:, None] ** 1.5; o[:k] = a; j = int((m0 + .1) * S); b = b[:N - j]; n = int(.9 * S); b[:n] *= np.linspace(0, 1, n)[:, None]; o[j:j + len(b)] = b
    w = wave.open(W + 'bed.wav', 'w'); w.setparams((2, 2, S, 0, 'NONE', '')); w.writeframes(o.clip(-32767, 32767).astype(np.int16).tobytes()); w.close(); json.dump(dict(bed=W + 'bed.wav', bed_db=-25), open(W + 'more.json', 'w')); json.dump([], open(W + 'quiet.json', 'w'))
    subprocess.run(['python3', H + '/../../noor-sound/pro/lay.py', W + 'pic.mp4', W + 'laid.mp4', W + 'cues.json', W + 'voice.wav', W + 'quiet.json', W + 'more.json'], check=True)
    q = subprocess.run(['ffmpeg', '-nostdin', '-i', W + 'laid.mp4', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr; print(q[q.rindex('Integrated'):])
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'words': words(*sys.argv[2:])
    elif k == 'all': plan(); words(); pic(); sound()
    else: globals()[k]()
