"""The edit of a long film in the living look. python3 edit.py cave   reads <film>.txt, the lines and voices of noor-films/long, and writes <film>.json: every picture with its first and last frame, the pieces of the voice, the words, the recitations, the chapters; and <film>.shots.json: seconds each scene has to draw for each of its pictures."""
import difflib, json, os, re, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); L_ = H + '/../../noor-films/long'; sys.path.insert(0, L_); FPS = 24; HANDLE = .25
def takes(f):
    """line number -> (take, from, to): where each line stands in the recordings"""
    import film, voicing
    W = json.load(open(f'{L_}/{f}.film.json'))['words']; idx = [i for i, w in enumerate(W) if w['kind'] == 'line']; now = [l for q in json.load(open(f'{L_}/../scripts/{f}.json'))['beats'] for l in q]; assert len(now) == len(idx), (f, 'the script has other lines than the plan', len(now), len(idx)); [W[i].update(text=l[0], sub=l[1]) for i, l in zip(idx, now)]; q = 0; T = {}  # the words stand in the script; film.json only says where verses and chapters come
    for b, X in enumerate(voicing.beats(f)):
        j = json.load(open(f'{H}/../../noor-voices/takes/{f}-{b:03d}__fd.json')); n = f'{f}-{b:03d}__fd'; w = j['words']; tok = lambda t: re.sub(r"[^a-z0-9']", '', t.lower()); A = [(tok(y), k) for k, x in enumerate(X) for y in x.split() if tok(y)]; B = [tok(y[2]) for y in w]; E = [[1e9, -1., 0.] for _ in X]
        for i, i2, m in difflib.SequenceMatcher(None, [q_[0] for q_ in A], B, False).get_matching_blocks():
            for z in range(m): e = E[A[i + z][1]]; e[2] = w[i2 + z][1] if w[i2 + z][0] < e[0] else e[2]; e[0] = min(e[0], w[i2 + z][0]); e[1] = max(e[1], w[i2 + z][1])
        cut = [0.]
        for k in range(len(X) - 1):  # between two lines: the quietest moment around the place where the one ends and the other begins
            p0, p1 = E[k][1], E[k + 1][0]; assert p0 > 0 and p1 < 1e8, (n, X[k]); cut.append(low(n, min(p0, p1) - .10, max(max(p0, p1) + .12, E[k + 1][2] - .20)))
        cut.append(j['duration'] + .1)
        for k, x in enumerate(X): T[idx[q]] = (n, round(cut[k], 3), round(cut[k + 1], 3), w); q += 1
    return W, T
_e = {}
FIRST = {'9:40': (dict(hudhaify=22.26, aaqib=26.95), 'مَعَنَا', 'Allah is with us."')}
def loud(name):
    if name not in _e: x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f'{H}/../../noor-voices/takes/{name}.mp3', '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, np.float32); _e[name] = np.sqrt((x[:len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1))
    return _e[name]
def low(name, a, b): e = loud(name); k = np.convolve(e, np.ones(9) / 9, 'same'); i, j = max(0, int(a * 100)), min(len(e), int(b * 100) + 1); return (i + int(np.argmin(k[i:j]))) / 100
def quiet(name, a, b):
    """the real beginning and end of a line between its two cuts, without the silence round it"""
    e = loud(name); a, b = max(0, a), min(b, len(e) / 100); on = np.where(e[int(a * 100):int(b * 100)] > .010)[0]; return round(max(a, a + on[0] / 100 - .05), 3), round(min(b, a + on[-1] / 100 + .13), 3)
def pauses(words, a, b): return [(words[i][1] + words[i + 1][0]) / 2 for i in range(len(words) - 1) if a + .25 < words[i][1] < b - .25 and re.search(r'[.,:;?!]$', words[i][2])]
def edit(name):
    f = 'film-' + name; W, T = takes(f); REC = json.load(open(L_ + '/recite.json')); VV = json.load(open(L_ + '/verses-long.json')); t = .4; P, V, S, C, Q = [], [], [], [], []; SAY = {}; A_ = []; TI = []; new = lambda s, at: P.append(dict(shot=s, at=at)); last = None
    for x in open(f'{H}/{name}.txt'):
        x = x.split('#')[0].strip()
        if not x: continue
        if x.startswith('rest'): t += float(x.split()[1]); continue
        if x.startswith('say '): _, i, n, take, gap = x.split(); SAY[int(i)] = (int(n), take, float(gap)); continue  # say <line> <after its nth pause, 0 = before it> <a name said by the Arabic voice> <seconds it gets>
        if x.startswith('title:'): a, b = [y.strip() for y in x[6:].split('|')]; TI.append(dict(at=round(t + .35, 3), en=a, ar=b)); t += 3.5; last = None; continue  # the film's name, on the picture that is there
        if x.startswith('chapter:'): a, b = [y.strip() for y in x[8:].split('|')]; t += .5; C.append(dict(at=round(t, 3), en=a, ar=b)); t += 2.3; last = None; continue
        k, p = [y.strip() for y in x.split(' : ', 1)]; p = [y.strip() for y in p.split('|')]
        if k.startswith('verse'):
            r = REC[W[int(k.split()[1])]['text'] if W[int(k.split()[1])]['text'] in REC else W[int(k.split()[1])]['sub']]; ref = next(z for z in (W[int(k.split()[1])]['text'], W[int(k.split()[1])]['sub']) if z in REC)
            if k.endswith(' first'):  # only up to a stop the mushaf allows, where the reciter really stops
                e, ar, en = FIRST[ref]; A0, E0 = VV[ref]['ayahs'][0]; p0 = r['parts'][0]; e = e[p0[0].split('-')[0]]; r = dict(r, parts=[[p0[0], p0[1], e]], secs=round(r['starts'][0] + e - p0[1] + 1.5, 2)); VV[ref] = dict(ayahs=[[A0[:A0.index(ar) + len(ar)], E0[:E0.index(en) + len(en)]]], ref="From " + VV[ref]['ref'])
            elif len(k.split()) > 2: n = int(k.split()[2]); full = r; r = dict(r, parts=r['parts'][:n], starts=r['starts'][:n], secs=round(r['starts'][n] + .1, 2), ayahs=n); c, v0 = ref.split(':'); VV[ref] = dict(ayahs=VV[ref]['ayahs'][:n], ref=f"Qur'an {c}:{v0.split('-')[0]}-{int(v0.split('-')[0]) + n - 1}")  # verse <line> <n>: only the first n of its verses
            new(p[0], t); Q.append(dict(at=round(t, 3), ref=ref, secs=r['secs'], who=r['who'], parts=r['parts'], starts=r['starts'], ayahs=VV[ref]['ayahs'], name=VV[ref]['ref'])); t += r['secs'] + .3; last = None; continue
        ids = [int(y) for y in k.split()]; cuts = []; t0 = t
        for n, i in enumerate(ids):
            take, a, b, w = T[i]; a, b = quiet(take, a, b); gap = .0 if last is None else (a - V[-1]['b'] if V[-1]['take'] == take and last == i - 1 else .42); t += gap if n or p[0] == '+' or last is not None else 0.
            if n == 0: t0 = t if last is None else t - min(gap, .30) * .7
            t_ = t; q_ = SAY.get(i)
            if q_:  # the voice stops, the name is heard, the voice goes on
                p_ = pauses(w, a, b)[q_[0] - 1] if q_[0] else a; A_.append(dict(take=q_[1], at=round(t + p_ - a, 3), room=q_[2]))
                if q_[0]: V.append(dict(take=take, a=a, b=round(p_, 3), at=round(t, 3)))
                t += q_[2]; V.append(dict(take=take, a=round(p_, 3), b=b, at=round(t + p_ - a, 3)))
            else: V.append(dict(take=take, a=a, b=b, at=round(t, 3)))
            S.append(dict(a=round(t_ - .06, 3), b=round(t + b - a + .10, 3), en=W[i]['text'], ar=W[i].get('sub', ''), i=i)); cuts += ([] if q_ else [t + q - a for q in pauses(w, a, b)]) + [t + b - a + .08]; t += b - a; last = i
        for m, s in enumerate(p):
            if s == '+': continue
            if m == 0: new(s, t0); continue
            want = t0 + (t - t0) * m / len(p); P_ = P[-1]['at']; new(s, min([c for c in cuts if P_ + 1.1 < c < t - 1.] or [max(want, P_ + 1.1)], key=lambda c: abs(c - want)))
    end = t + 6.5
    for i, x in enumerate(C):  # a chapter's name stands on the picture that follows it, which begins with it
        q = next(p for p in P if p['at'] >= x['at'] - .01); q['at'] = x['at'] - .35; q['chapter'] = i
    P.sort(key=lambda p: p['at'])
    for p, q in zip(P, P[1:] + [None]): p['first'] = 0 if p is P[0] else round(p['at'] * FPS); p['frames'] = (round(q['at'] * FPS) if q else round(end * FPS)) - p['first']; p.pop('at')
    J = dict(film=name, frames=round(end * FPS), pictures=P, voice=V, words=S, chapters=C, verses=Q, names=A_, title=TI); json.dump(J, open(f'{H}/{name}.json', 'w'), indent=0, ensure_ascii=False); N = {}
    for p in P: s, k = p['shot'].split(':'); N.setdefault(s, {})[k] = round((p['frames'] + round(HANDLE * FPS)) / FPS, 4)
    D = f'{H}/{name}.drawn.json'; D = json.load(open(D)) if os.path.exists(D) else {}  # a picture already ordered longer (room for a slower reader) stays that long
    N = {s: {k: max(v, D.get(s, {}).get(k, 0)) for k, v in x.items()} for s, x in N.items()}; json.dump(N, open(f'{H}/{name}.shots.json', 'w'), indent=1); return J, N
def shots(film, scene): return [dict(name=k, dur=v) for k, v in json.load(open(f'{H}/{film}.shots.json'))[scene].items()]
if __name__ == '__main__':
    J, N = edit(sys.argv[1]); print(f"{J['frames'] / FPS / 60:.2f} min, {len(J['pictures'])} pictures, {sum(p['frames'] for p in J['pictures']) / FPS / len(J['pictures']):.1f} s each")
    for s, x in N.items(): print(f"{s:9s} {sum(x.values()):6.1f} s", ' '.join(f'{k} {v:.1f}' for k, v in x.items()))
