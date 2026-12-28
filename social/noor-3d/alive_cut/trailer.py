"""The Ramadan trailer in the living look, cut to the narrator's words. python3 trailer.py plan|words|pic|sound|finish|all [from second] [to second]
TALL=1: the same cut for phones, 1080x1920, from the scenes tall_* (noor-3d/tall_*).
W = work folder, C = folder with the drawn scenes (<scene>.mp4), R = the two maps (frames/, anchors/) of alive_roads."""
import glob, json, math, os, subprocess, sys
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import cut; from cut import FPS, S, TK
TALL = bool(os.environ.get('TALL')); B_ = '/home/user/build/trailer/'; W = os.environ.get('W', B_ + ('tall/work/' if TALL else 'work/')); C = os.environ.get('C', B_ + ('tall/' if TALL else '')); R = os.environ.get('R', B_ + ('tall/roads/' if TALL else 'roads/')); PW, PH = (1080, 1920) if TALL else (1920, 1080); REC = '/mnt/project-files/video-series/recitation/aaqib-096001.flac'
# first frame on the timeline, scene, first frame of the scene, how many frames it melts in from the picture before
EDL = [(0, 'alive_night', 0, 0), (33, 'alive_lane', 0, 0), (76, 'alive_read', 0, 7), (110, 'roads', 0, 8), (152, 'alive_hunt', 0, 0), (184, 'alive_hunt', 42, 0), (216, 'alive_mouth', 0, 0), (314, 'alive_wells', 0, 0), (362, 'roads', 48, 0), (404, 'alive_army', 0, 0), (452, 'alive_wells', 90, 8), (541, 'alive_street', 0, 6), (623, 'alive_court', 0, 0),
       (687, 'alive_lane', 45, 0), (698, 'alive_hunt', 30, 0), (710, 'alive_wells', 49, 0), (721, 'alive_street', 84, 0), (733, 'alive_page', 0, 0), (784, 'alive_page', 51, 0)]
EDL = [(a, n.replace('alive_', 'tall_') if TALL else n, i, m) for a, n, i, m in EDL]
END = 1040; f2 = lambda f: f / FPS
VOICE = [('film-trailer-000__fd', 0.), ('film-trailer-001__fd', 4.451), ('film-trailer-002__fd', 13.089), ('film-trailer-003__fd', 22.48), ('film-trailer-004__fd', 28.574), ('film-trailer-005__fd', 34.009)]
READ = (.24, 1.32, 3.34)  # the reciter (Aaqib Azeez, 96:1), the first word alone: from, to, where it stands
LINES = [(.25, 1.75, 'It started in the dark.', 'بدأت في الظلام.'), (1.98, 3.16, 'With one word.', 'بكلمة واحدة.'), (4.66, 7.55, 'Then came a road, with a price on every step.', 'ثم جاء طريق، وعلى كل خطوة ثمن.'), (7.88, 10.5, 'And a small cave, where one of them whispered:', 'وغار صغير، همس فيه أحدهما:'), (10.75, 12.7, 'they will see us.', 'سيبصروننا.'), (13.25, 15.02, 'Then three hundred tired people,', 'ثم ثلاثمئة متعبون،'), (15.10, 17.02, 'in their very first Ramadan,', 'في أول رمضان لهم،'), (17.18, 18.72, 'stood in front of an army.', 'وقفوا أمام جيش.'), (18.90, 21.9, 'And one of them prayed, until his cloak fell.', 'ودعا النبي ﷺ حتى سقط رداؤه.'), (22.68, 25.75, 'And a night that is worth more than your whole life.', 'وليلة خير من عمرك كله.'), (26.02, 28.1, 'It is coming back.', 'إنها عائدة.'), (30.78, 33.3, 'It is how these words reached you.', 'كيف وصلت إليك هذه الكلمات.'), (34.2, 35.25, 'This Ramadan.', 'في رمضان.'), (35.33, 37.2, 'Turn off the light.', 'أطفئ النور.')]
CUES = [(6.02, 'tick'), (20.45, 'flutter'), (36.93, 'click')]
def plan():
    M = {}
    for a, first, n in ((110, 0, 42), (362, 48, 42)):
        for i in range(n):
            f = f'{R}anchors/{first + i:05d}.json'
            if os.path.exists(f): M[a + i] = json.load(open(f))
    D = dict(read=(f2(76), f2(112)), north=(f2(112), f2(152)), badr=(f2(362), f2(404)), price=(5.25, 7.62), people=(13.2, f2(362)), army=(f2(404) + .1, f2(452)), night=(23.6, 25.9), names=[f2(x) for x in (687, 698, 710, 721, 733)], title=(37.75, 44), tall=TALL); json.dump(dict(L=LINES, M=M, D=D, secs=f2(END)), open(W + 'plan.json', 'w'), ensure_ascii=False); print('secs', f2(END), 'anchors', len(M))
def words(*t): subprocess.run(['node', H + '/words.mjs', W + 'plan.json', W + 'words', *t], check=True, env={**os.environ, 'PAGE': 'trailer.html'})
_r = None
def card(i):
    """the first word, written in ink on an old skin as it is recited: the ink runs along the letters, one lamp to the left"""
    global _r
    if _r is None:
        sys.path.insert(0, H + '/../../noor-kalima'); from pen import order; from PIL import Image, ImageDraw, ImageFont
        g = np.random.default_rng(7); w, h = 1920, 1080; no = lambda s, a: a * cv2.resize(g.normal(size=(h // s + 3, w // s + 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); t = no(260, .05) + no(90, .035) + no(30, .022) + no(9, .016) + no(3, .014); fib = np.zeros((h, w), np.float32)
        for _ in range(900):
            p = g.uniform((0, 0), (w, h)); a = g.uniform(0, 6.3); q = [p]
            for _ in range(12): a += g.normal(0, .3); p = p + 8 * np.array([math.cos(a), math.sin(a)]); q.append(p)
            cv2.polylines(fib, [np.int32(np.array(q) * 8)], False, float(g.uniform(-1, 1)), 1, cv2.LINE_AA, 3)
        t = t + .03 * cv2.GaussianBlur(fib, (0, 0), .8); gx = cv2.Sobel(cv2.GaussianBlur(t, (0, 0), 2), cv2.CV_32F, 1, 0); t = t - gx * 1.6; base = np.array([.80, .62, .42], np.float32) * (1 + t)[..., None]; st = np.clip(no(200, 1.) - .9, 0, 1)[..., None] * .10; base = base * (1 - st * np.array([.7, 1., 1.3], np.float32))
        fo = ImageFont.truetype(H + '/../../noor-kalima/AmiriQuran-Regular.ttf', 430); b = fo.getbbox('ٱقْرَأْ', direction='rtl', language='ar', anchor='ls'); im = Image.new('L', (b[2] - b[0] + 60, b[3] - b[1] + 60)); ImageDraw.Draw(im).text((30 - b[0], 30 - b[1]), 'ٱقْرَأْ', font=fo, fill=255, direction='rtl', language='ar', anchor='ls', stroke_width=3); m = np.array(im); o = order(m); lab = cv2.distanceTransformWithLabels((o < 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]; z = np.zeros(lab.max() + 1, np.float32); z[lab[o >= 0]] = o[o >= 0]
        A, T = np.zeros((h, w), np.float32), np.full((h, w), 9., np.float32); y, x = 455 - m.shape[0] // 2, 960 - m.shape[1] // 2; A[y:y + m.shape[0], x:x + m.shape[1]] = m / 255.; T[y:y + m.shape[0], x:x + m.shape[1]] = z[lab]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _r = (base, A, T, np.hypot((xx - 420) / 1500, (yy - 200) / 1150))
    base, A, T, d = _r; t = (76 + i) / FPS; u = (t - READ[2]) / .92; ink = A * np.clip((u - T) / .05 + 1, 0, 1); wet = np.clip(1 - (t - READ[2] - T * .92) / .7, 0, 1) * ink; fl = 1 + .035 * math.sin(t * 9.1) + .025 * math.sin(t * 15.7 + 2); li = np.clip(1.12 * fl - .92 * d ** 1.5, .05, 1.3)[..., None] * np.array([1., .93, .82], np.float32)
    c = base * (1 - ink[..., None] * np.array([.86, .90, .94], np.float32)) * li + (wet * .05)[..., None]; k = 1.0 + .0011 * i; x = np.clip(c * 255, 0, 255).astype(np.uint8); return cv2.warpAffine(x, np.float32([[k, 0, 960 * (1 - k)], [0, k, 480 * (1 - k)]]), (1920, 1080), flags=cv2.INTER_LINEAR)
class Clip:
    def __init__(s, name, first): s.name, s.i, s.n = name, first, 0; s.p = None if name in ('read', 'roads') else cut.reader(C + name + '.mp4'); [next(s.p) for _ in range(first)] if s.p else None; s.last = None
    def __call__(s):
        if s.name == 'read': s.i += 1; return card(s.i - 1)
        if s.name == 'roads': x = cv2.imread(f'{R}frames/{s.i:05d}.png'); s.i += 1; s.last = s.last if x is None else cut.grade(x[..., ::-1]); return s.last
        x = next(s.p, None); s.last = s.last if x is None else cut.grade(x); s.n += x is None; return s.last
def pic(a=0, b=None):
    b = END if b is None else b; O = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{PW}x{PH}', '-r', '24', '-i', '-', '-vf', 'noise=alls=5:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', W + 'pic.mp4'], stdin=subprocess.PIPE); now = old = None; k = -1; miss = []
    for i in range(END):
        if k + 1 < len(EDL) and i == EDL[k + 1][0]: k += 1; old, now = now, Clip(EDL[k][1], EDL[k][2]) if os.path.exists(C + EDL[k][1] + '.mp4') or EDL[k][1] in ('read', 'roads') else None; miss += [] if now else [EDL[k][1]]
        if i >= b: break
        x = now() if now else np.full((PH, PW, 3), 40, np.uint8); q = i - EDL[k][0]; m = EDL[k][3]
        if m and q < m and old: u = (q + 1) / (m + 1); u = u * u * (3 - 2 * u); x = cv2.addWeighted(x, u, old(), 1 - u, 0)
        if i < a: continue
        f = 1.
        if i < 8: f = ((i + 1) / 8) ** 1.5
        if i > END - 26: f = max(0, (END - 1 - i) / 25) ** 1.2
        if f < 1: x = cv2.convertScaleAbs(x, alpha=f)
        w = cv2.imread(f'{W}words/{i:05d}.png', cv2.IMREAD_UNCHANGED)
        if w is not None and w[..., 3].any(): ys, xs = np.where(w[..., 3] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; q_ = w[y0:y1, x0:x1].astype(np.float32); al = q_[..., 3:] / 255 * f; x = x.copy(); x[y0:y1, x0:x1] = np.clip(x[y0:y1, x0:x1] * (1 - al) + q_[..., 2::-1] * al, 0, 255).astype(np.uint8)
        O.stdin.write(x.tobytes())
    O.stdin.close(); assert O.wait() == 0; print('missing scenes', sorted(set(miss)))
def sound():
    import wave; N = int(END / FPS * S); v = np.zeros(N); rd = lambda p, *a: np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, *a, '-f', 'f32le', '-ac', '1', '-ar', str(S), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
    for f, t in VOICE: x = rd(TK + f + '.mp3').copy(); k = int(.012 * S); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = int(t * S); v[i:i + len(x)] += x[:N - i]
    db = lambda x, d: x * 10 ** (d / 20) / np.sqrt((x[np.abs(x) > .01] ** 2).mean()); v = db(v, -19); a, b, t = READ; r = db(rd(REC)[int(a * S):int(b * S)].copy(), -19); k = int(.03 * S); r[:k] *= np.linspace(0, 1, k); r[-3 * k:] *= np.linspace(1, 0, 3 * k); i = int(t * S); v[i:i + len(r)] += r
    w = wave.open(W + 'voice.wav', 'w'); w.setparams((1, 2, S, 0, 'NONE', '')); w.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    q = wave.open(W + 'bed0.wav'); o = np.frombuffer(q.readframes(10 ** 9), np.int16).reshape(-1, 2).astype(float)[:N].copy(); g = np.ones(N); i, j, n, m = int((t - .06) * S), int((t + b - a + .12) * S), int(.45 * S), int(.5 * S); g[i:j] = 0; g[i - n:i] = np.linspace(1, 0, n) ** 1.3; g[j:j + m] = np.linspace(0, 1, m); o *= g[:len(o), None]  # nothing sounds under the recited word
    w = wave.open(W + 'bed.wav', 'w'); w.setparams((2, 2, S, 0, 'NONE', '')); w.writeframes(o.clip(-32767, 32767).astype(np.int16).tobytes()); w.close(); json.dump(CUES, open(W + 'cues.json', 'w')); json.dump([], open(W + 'quiet.json', 'w')); json.dump(dict(bed=W + 'bed.wav', bed_db=-25), open(W + 'more.json', 'w'))
def finish():
    subprocess.run(['python3', H + '/../../noor-sound/pro/lay.py', W + 'pic.mp4', W + 'laid.mp4', W + 'cues.json', W + 'voice.wav', W + 'quiet.json', W + 'more.json'], check=True); q = subprocess.run(['ffmpeg', '-nostdin', '-i', W + 'laid.mp4', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr; print(q[q.rindex('Integrated'):])
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'words': words(*sys.argv[2:])
    elif k == 'pic': pic(*[round(float(x) * FPS) for x in sys.argv[2:4]])
    elif k == 'card': cv2.imwrite(W + 'card.jpg', card(int(sys.argv[2]))[..., ::-1])
    elif k == 'all': plan(); words(); pic(); sound(); finish()
    else: globals()[k]()
