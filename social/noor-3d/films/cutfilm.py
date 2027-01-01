"""The cut of a long film: every picture where edit.py put it, the words, the recitation, the narrator, the background, the few sounds.
python3 cutfilm.py <film> plan | words | pic [from s] [to s] | beds | sound | finish | sheet <out.jpg> [seconds ...]
W = work folder (default /home/user/build/long/<film>/), C = folder with the drawn scenes (cave_<scene>.mp4). <film>.over.json: places, years, numbers, names on the maps, backgrounds, sounds."""
import json, math, os, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor as Pool
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../alive_cut'); from cut import grade; FPS, S = 24, 48000; TK = H + '/../../noor-voices/takes/'; REC = os.environ.get('REC', '/mnt/project-files/video-series/recitation/')
film = sys.argv[1]; BASE = film.removesuffix('-min'); TALL = film != BASE; SX, SY = (1080, 1920) if TALL else (1920, 1080); PRE = ('tall_' if TALL else '') + BASE  # <film>-min: the upright minute (minute.py)
J = json.load(open(f'{H}/{film}.json')); O = json.load(open(f'{H}/{film}.over.json')); DR = json.load(open(f'{H}/{film}.drawn.json')); W = os.environ.get('W', f'/home/user/build/long/{film}/'); C = os.environ.get('C', W + 'scenes/'); os.makedirs(W + 'words', exist_ok=True); END = J['frames']; P = J['pictures']
sec = {p['shot']: (p['first'] / FPS, (p['first'] + p['frames']) / FPS) for p in P}
def edl():
    """(first frame, scene, its first frame there, how many are drawn, melt, dip)"""
    E = []; V = {round(v['at'] * FPS) for v in J['verses']}; soft = ('card', 'map')
    for k, p in enumerate(P):
        sw = O.get('swap', {}).get(p['shot'], {})  # another picture (or a closer cut of the same one) for this one: {shot, slow: [its first frame, frames shown per frame], crop: [left, top, share]}
        s, n = sw.get('shot', p['shot']).split(':'); s = next((s + z for z in '32' if n in DR.get(s + z, {})), s); L = list(DR.get(s, {}).items()); f = 0  # <scene>2, <scene>3: some of its pictures drawn once more
        for a, d in L:
            if a == n: break
            f += round(d * FPS)
        have = round(dict(L).get(n, 0) * FPS); before = P[k - 1]['shot'].split(':')[0] if k else ''; ch = 'chapter' in p; m = 0 if not k or ch else 6 if any(abs(p['first'] - v) <= 2 for v in V) else 5 if (s in soft) != (before in soft) else 0
        E.append(dict(at=p['first'], n=p['frames'], scene=s, shot=n, first=f, have=have, melt=m, dip=ch, **{a: b for a, b in sw.items() if a != 'shot'}))
    return E
def plan():
    lines = []; T = J['words']; OL = json.load(open(f'{H}/{BASE}.over.json'))['lines'] | O['lines']
    for g in J['names']: [w.update(a=round(g['at'] + g['room'] - .1, 2)) for w in T if g['at'] - .2 <= w['a'] < g['at'] + g['room'] - .3]  # no line stands while the Arabic voice speaks
    for i, w in enumerate(T):
        en, ar, *cut = OL.get(str(w['i']), [None, None]); b = min(w['b'], T[i + 1]['a'] - .02) if i + 1 < len(T) else w['b']; lines += [[w['a'], cut[0], en, ar], [cut[0] + .02, b, *cut[1:]]] if cut else [[w['a'], b, en or w['en'], ar or w['ar']]]  # [en, ar, second, en, ar]: one line shown as two
    V = []
    for v in J['verses']:
        s = [v['at'] + x for x in v['starts']]; e = [x - .25 for x in s[1:]] + [v['at'] + v['secs'] - .15]; r = v['ref'].split(':')[1].split('-'); a0 = int(r[0]); part = v['name'].startswith('From')
        V.append(dict(at=v['at'], secs=v['secs'], name=v['name'], ayahs=[[ar, en, round(a - .25, 3), round(b, 3), 0 if part else a0 + i] for i, ((ar, en), a, b) in enumerate(zip(v['ayahs'], s, e))]))
    ch = [dict(at=c['at'], to=c['at'] + 2.35, en=c['en'], ar=c['ar'], when=w, top=int(c['en'] in O.get('top', []))) for c, w in zip(J['chapters'], O.get('chapters', []))]; q = lambda k, d0=.35, d1=.15: (sec[k][0] + d0, sec[k][1] - d1)
    pl = [dict(a=q(k)[0], b=min(q(k)[1], q(k)[0] + 4.2), en=e, ar=a, more=m) for k, (e, a, *m) in O['places'].items()]; nu = [dict(a=q(k)[0] + x.get('late', 0), b=min(q(k, .3, .02)[1] + x.get('more', 0), q(k)[0] + x.get('late', 0) + 4.), **x) for k, x in O['numbers'].items()]
    nm = [dict(a=sec[k][0] + d, b=sec[k][1], en=e, ar=a, key=key, dx=dx, dy=dy, r=r) for k, L in O['names'].items() for e, a, key, dx, dy, r, d in L]; A = {}
    if os.path.exists(f'{W}anchors.json'):
        B = json.load(open(f'{W}anchors.json'))
        for x in edl():
            if x['scene'] == 'map': A.update({x['at'] + i: B[str(x['first'] + i)] for i in range(x['n']) if str(x['first'] + i) in B})
    end = dict(at=max([J['words'][-1]['b'] + 1.1, *(v['at'] + v['secs'] + .2 for v in J['verses'])]), **O['end']); json.dump(dict(secs=END / FPS, lines=lines, verses=V, title=J.get('title', []), chapters=ch, places=pl, names=nm, numbers=nu, anchors=A, end=end, tall=TALL, labels=[dict(a=sec[k][0] + d, b=min(sec[k][1] - .12, sec[k][0] + d + n), en=e, ar=a) for k, d, n, e, a in O.get('labels', [])], dua=dict(a=sec[O['dua'][0]][0] + O['dua'][1], b=sec[O['dua'][0]][1] - .15, lines=O['dua'][2], at=[sec[O['dua'][0]][0] + x for x in O['dua'][3]]) if 'dua' in O else None), open(W + 'plan.json', 'w'), ensure_ascii=False)
    short = [(x['scene'] + ':' + x['shot'], x['have'], x['n']) for x in edl() if x['have'] < x['n']]; print(f"{END / FPS / 60:.2f} min, {len(P)} pictures, {len(lines)} lines; drawn too short: {short}; not here yet: {sorted({x['scene'] for x in edl() if not os.path.exists(f'{C}{PRE}_' + x['scene'] + '.mp4')})}")
def words(k=3):
    q = [round(END * i / k) for i in range(k + 1)]; [os.remove(W + 'words/' + f) for f in os.listdir(W + 'words')]
    with Pool(k) as p: list(p.map(lambda i: subprocess.run(['node', H + '/words.mjs', W + 'plan.json', W + 'words', str(q[i]), str(q[i + 1]), f'w{i}'], check=True), range(k)))
    D = {}; [D.update(json.load(open(f'{W}words/w{i}.json'))) for i in range(k)]; json.dump(D, open(W + 'words.json', 'w'))
_dis = None
def between(a, b, t):
    """the picture between two frames: both are moved along the way everything goes, then mixed"""
    global _dis
    if t < .02 or t > .98: return a if t < .5 else b
    _dis = _dis or cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); h = (SX // 3, SY // 3); g = [cv2.cvtColor(cv2.resize(z, h, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY) for z in (a, b)]; f = cv2.resize(_dis.calc(*g, None), (SX, SY)) * 3.; X, Y = np.meshgrid(np.arange(SX, dtype=np.float32), np.arange(SY, dtype=np.float32))
    p = cv2.remap(a, X - f[..., 0] * t, Y - f[..., 1] * t, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); q = cv2.remap(b, X + f[..., 0] * (1 - t), Y + f[..., 1] * (1 - t), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(p, 1 - t, q, t, 0)
def frames(x, first, n):
    """n frames of a drawn picture from its frame <first>; one that is a little too short for its words runs that much slower (never more than a fifth)"""
    s0, r = x.get('slow', (0, x['have'] / (x['n'] + 6)))
    if x.get('as_is') or 'slow' not in x and (not .8 <= r < 1 or x['have'] >= x['n']): yield from _frames(x, first, n); return
    at = s0 + first * r; k = int(at); src = _frames({**x, 'as_is': 1}, k, x['have'] - k + 2); a = next(src); b = next(src)
    for i in range(n):
        at = s0 + (first + i) * r
        while int(at) > k: a, b, k = b, next(src, b), k + 1
        yield between(a, b, at - k)
def _frames(x, first, n):
    """n frames of a drawn picture from its frame <first>; the last one stays if it is too short"""
    f = f"{C}{PRE}_{x['scene']}.mp4"; last = np.full((SY, SX, 3), 40, np.uint8); k = 0
    g = f"{W}still/{x['scene']}-{x['shot']}.jpg"; last = grade(cv2.resize(cv2.imread(g)[..., ::-1], (SX, SY))) if not os.path.exists(f) and os.path.exists(g) else last  # a single picture stands in while the scene is still being drawn
    if os.path.exists(f):
        a = x['first'] + first; m = max(1, min(n, x['have'] - first)); p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', *(['-ss', f'{(a - .5) / FPS:.5f}'] if a else []), '-i', f, '-frames:v', str(m), '-vf', ('crop=iw*{2}:ih*{2}:iw*{0}:ih*{1},'.format(*x['crop']) if 'crop' in x else '') + f'scale={SX}:{SY}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        while k < m and len(b := p.stdout.read(SX * SY * 3)) == SX * SY * 3: last = grade(np.frombuffer(b, np.uint8).reshape(SY, SX, 3)); k += 1; yield last
        p.stdout.close(); p.wait()
    for _ in range(k, n): yield last
_png = {}
def lay(x, name, f=1.):
    if not name: return x
    if name not in _png:
        w = cv2.imread(W + 'words/' + name, cv2.IMREAD_UNCHANGED); m = w[..., 3] > 0; r, c = np.where(m.any(1))[0], np.where(m.any(0))[0]; _png.clear(); _png[name] = None
        if len(r): y0, y1, x0, x1 = r[0], r[-1] + 1, c[0], c[-1] + 1; q = w[y0:y1, x0:x1].astype(np.float32); _png[name] = (y0, y1, x0, x1, q[..., 3:] / 255, q[..., 2::-1])
    if _png[name] is None: return x
    y0, y1, x0, x1, al, q = _png[name]; al = al * f; x = x.copy(); x[y0:y1, x0:x1] = np.clip(x[y0:y1, x0:x1] * (1 - al) + q * al, 0, 255).astype(np.uint8); return x
def part(ks, out, D):
    E = edl(); o = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{SX}x{SY}', '-r', '24', '-i', '-', '-vf', 'noise=alls=5:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-crf', os.environ.get('CRF', '18'), '-preset', 'medium', '-threads', '2', '-g', '48', out], stdin=subprocess.PIPE)
    for k in ks:
        e = E[k]; nx = E[k + 1] if k + 1 < len(E) else None; old = frames(E[k - 1], E[k - 1]['n'], e['melt']) if e['melt'] else None
        for i, x in enumerate(frames(e, 0, e['n'])):
            if old and i < e['melt']: u = (i + 1) / (e['melt'] + 1); u = u * u * (3 - 2 * u); x = cv2.addWeighted(x, u, next(old), 1 - u, 0)
            f = 1.
            if e['dip'] and i < 10: f = ((i + 1) / 11) ** 1.3
            if nx and nx['dip'] and e['n'] - i <= 9: f = min(f, ((e['n'] - i - 1) / 9) ** 1.2)
            if k == 0 and i < 12: f = ((i + 1) / 12) ** 1.4
            if not nx and e['n'] - i <= 24: f = (e['n'] - i - 1) / 24
            n = e['at'] + i; x = cv2.convertScaleAbs(x, alpha=f) if f < 1 else x; o.stdin.write(lay(x, D.get(str(n), ''), 1. if nx else f).tobytes())
    o.stdin.close(); assert o.wait() == 0
def pic(a=0, b=None, k=3):
    from concurrent.futures import ProcessPoolExecutor; E = edl(); D = json.load(open(W + 'words.json')); b = END / FPS if b is None else float(b); K = [i for i, e in enumerate(E) if e['at'] + e['n'] > float(a) * FPS and e['at'] < b * FPS]; tot = sum(E[i]['n'] for i in K); G, c = [[] for _ in range(k)], 0
    for i in K: G[min(k - 1, int(c / tot * k))].append(i); c += E[i]['n']
    G = [g for g in G if g]
    with ProcessPoolExecutor(len(G)) as p: list(p.map(part, G, [f'{W}part{i}.mp4' for i in range(len(G))], [D] * len(G)))
    open(W + 'parts.txt', 'w').write(''.join(f"file '{W}part{i}.mp4'\n" for i in range(len(G)))); subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', W + 'parts.txt', '-c', 'copy', W + 'pic.mp4'], check=True); [os.remove(f'{W}part{i}.mp4') for i in range(len(G))]
def zones(): c = [0.] + [x['at'] - .35 for x in J['chapters']] + [END / FPS]; return list(zip(c, c[1:]))
def beds():
    def go(i):
        a, b = zones()[i]; kind, tune = O['beds'][i]; o = f'{W}bed{i}.wav'; n = json.dumps([kind, tune, round(b - a, 1)]); m = o + '.txt'
        if os.path.exists(o) and os.path.exists(m) and open(m).read() == n: return
        subprocess.run(['nice', '-n', '8', 'python3', H + '/../../noor-sound/bed/bed.py', kind, f'{b - a + 2.5:.2f}', str(tune), o], cwd='/tmp/bg', check=True, capture_output=True); open(m, 'w').write(n)
    with Pool(3) as p: list(p.map(go, range(len(zones()))))
rd = lambda p, *a: np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, *a, '-f', 'f32le', '-ac', '1', '-ar', str(S), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
db = lambda x, d: x * 10 ** (d / 20) / np.sqrt((x[np.abs(x) > .01] ** 2).mean())
def save(f, x, ch=1): w = wave.open(f, 'w'); w.setparams((ch, 2, S, 0, 'NONE', '')); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def sound():
    N = int(END / FPS * S); v = np.zeros(N); T = {}
    for q in J['voice']:
        if q['take'] not in T: T[q['take']] = rd(TK + q['take'] + '.mp3')
        x = T[q['take']][int(q['a'] * S):int(q['b'] * S)].copy(); k = int(.012 * S); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = int(q['at'] * S); v[i:i + len(x)] += x[:N - i]
    v = db(v, -19); no = []
    for q in J.get('names', []):
        f = next((g for g in (TK + q['take'] + '.mp3', TK + q['take'] + '__weston.mp3') if os.path.exists(g)), '')  # the Arabic voice
        if not f: no.append(q['take']); continue
        x = rd(f); on = np.where(np.abs(x) > .02)[0]; x = db(x[max(0, on[0] - 1500):on[-1] + 4000].copy(), -19); i = int((q['at'] + max(.12, (q['room'] - len(x) / S) / 2)) * S); v[i:i + len(x)] += x
    save(W + 'voice.wav', v); o = np.zeros((N, 2)); R = []
    for i, (a, b) in enumerate(zones()):
        w = wave.open(f'{W}bed{i}.wav'); r = w.getframerate(); x = np.frombuffer(w.readframes(10 ** 9), np.int16).reshape(-1, w.getnchannels()).astype(float) / 32768; x = x if x.shape[1] == 2 else np.repeat(x, 2, 1)
        if r != S: t = np.arange(int(len(x) * S / r)) * r / S; x = np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
        x = x / np.sqrt((x ** 2).mean()) * .05; p, n = int(a * S), int((b - a + .9) * S); x = x[:min(n, N - p)].copy(); m = int(1.1 * S); x[:m] *= np.linspace(0, 1, m)[:, None] ** 1.3; m = int(1.6 * S); x[-m:] *= np.linspace(1, 0, m)[:, None] ** 1.3; o[p:p + len(x)] += x
    save(W + 'bed.wav', o, 2); Q = []
    for v_ in J['verses']:
        for (f, a, b), t in zip(v_['parts'], v_['starts']): x = rd(REC + f)[int(a * S):int(b * S) if b else None].copy(); k = int(.03 * S); x[:k] *= np.linspace(0, 1, k); x[-3 * k:] *= np.linspace(1, 0, 3 * k); g = f'{W}rec-{len(R)}.wav'; save(g, x); R.append([g, round(v_['at'] + t, 3)])
        Q.append([v_['at'] + .1, v_['at'] + v_['secs'] - .1])
    json.dump([[round(sec[k][0] + d, 3), s] for k, d, s in O['cues']], open(W + 'cues.json', 'w')); json.dump(Q, open(W + 'quiet.json', 'w')); json.dump(dict(bed=W + 'bed.wav', bed_db=-25, recite=R), open(W + 'more.json', 'w')); print('names not recorded yet:', no)
def finish():
    subprocess.run(['python3', H + '/../../noor-sound/pro/lay.py', W + 'pic.mp4', W + film + '-final.mp4', W + 'cues.json', W + 'voice.wav', W + 'quiet.json', W + 'more.json'], check=True); q = subprocess.run(['ffmpeg', '-nostdin', '-i', W + film + '-final.mp4', '-map', '0:a', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr; print(q[q.rindex('Integrated'):])
def sheet(out, *t):
    """single moments with their words, to look at (no film needed)"""
    D = {}; E = edl(); I = []; t = [float(x) for x in t]
    for x in t: n = round(x * FPS); subprocess.run(['node', H + '/words.mjs', W + 'plan.json', W + 'look', str(n), str(n + 1), f'l{n}'], check=True, capture_output=True); D.update(json.load(open(f'{W}look/l{n}.json')))
    for x in t:
        n = round(x * FPS); e = next(e for e in E if e['at'] <= n < e['at'] + e['n']); y = next(frames(e, n - e['at'], 1)); y = lay(y, '../look/' + D[str(n)] if D[str(n)] else ''); y = cv2.resize(y, (SX // (3 if TALL else 2), SY // (3 if TALL else 2)), interpolation=cv2.INTER_AREA); cv2.putText(y, f"{x:.1f} {e['scene']}:{e['shot']}", (8, 20), 0, .55, (255, 255, 0), 1, cv2.LINE_AA); I.append(y)
    q = 5 if TALL else 2; I += [np.zeros_like(I[0])] * (-len(I) % q); cv2.imwrite(out, np.vstack([np.hstack(I[i:i + q]) for i in range(0, len(I), q)])[..., ::-1], [1, 88])
if __name__ == '__main__': globals()[sys.argv[2]](*sys.argv[3:])
