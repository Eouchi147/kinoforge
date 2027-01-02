"""cast.py <film> [-v] : a book read by several voices -> one voice track and the second of every word (what bookturn.py needs). Writes $STORY/<book>/<film>.json and <film>-voice.wav
films/<film>.py: ROLE = {role: [voice of the takes, second voice]}, CAST = [[role, take, which, gap before it], ...] ; which: None = the whole take, [a, b] = its sentences a..b, 'a:b' = its words a..b ; gap 'o' 't' 'g' 'e' = the page turns first (WAIT) ; BREATH = quiet between two sentences of one take ; PICK = {take: voice}, LOUD = {take: dB}
A take that is not recorded yet stands in as silence with guessed times, so that the pages can be looked at before."""
import difflib, json, os, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('STORY', '/home/user/build/story'); T = f'{HERE}/../noor-voices/takes/'; SR = 48000
nz = lambda w: {'granddad': 'grandad', "granddad's": "grandad's", 'hannah': 'hana', "qur'an": 'quran', 'okay': 'ok'}.get(re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'")).strip("'"), re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'")).strip("'"))
def raw(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
def words(said, heard):
    """the second of every written word, also where the listener wrote it another way"""
    a, b = [nz(w) for w in said], [nz(w[2]) for w in heard]; t = [None] * len(a)
    for o, a0, a1, b0, b1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if o == 'equal' or a1 - a0 == b1 - b0:
            for q in range(a1 - a0): t[a0 + q] = tuple(heard[b0 + q][:2])
        elif b1 > b0 and a1 > a0:
            s0, s1 = heard[b0][0], heard[b1 - 1][1]
            for q in range(a1 - a0): t[a0 + q] = (s0 + (s1 - s0) * q / (a1 - a0), s0 + (s1 - s0) * (q + 1) / (a1 - a0))
    bad = [said[q] for q in range(len(a)) if t[q] is None]
    for q in range(len(t)):
        if t[q] is None: x = t[q - 1][1] if q else 0.; t[q] = (x, x + .1)
    return t, bad
def main(name, show):
    m = {}; exec(open(f'{HERE}/films/{name}.py').read(), m); B = f'{ROOT}/{m["BOOK"]}/{name}'; pos = m.get('HEAD', 1.3); J, out, miss, turns, pause = [], [], [], [], {}; breath = m.get('BREATH', .95); job = m['TEXTS']()
    for role, tid, which, gap in m['CAST']:
        v = m.get('PICK', {}).get(tid, m['ROLE'][role][0]); txt = re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', ' ', job[tid])).strip().split(); f = f'{T}{tid}__{v}'
        if isinstance(gap, str) and J: turns.append([len(J), gap]); pause[len(J)] = m['WAIT'][gap]; gap = m['WAIT'][gap]
        if os.path.exists(f + '.mp3'):
            a = raw(f + '.mp3'); tm, bad = words(txt, json.load(open(f + '.json'))['words']); bad and print('!', tid, v, 'not heard:', bad)
        else: miss.append(f'{tid}__{v}'); tm = []; x = .1; [(tm.append((x, x + .33)), x := x + .4 + (.5 if re.search(r'[.?!]$', w) else 0)) for w in txt]; a = np.zeros(int((x + .2) * SR))
        sen = []; k = 0
        for q, w in enumerate(txt):
            if re.search(r'[.?!]["”]?$', w) or q == len(txt) - 1: sen.append((k, q + 1)); k = q + 1
        if isinstance(which, str): x0, x1 = map(int, which.split(':')); sen = [(max(a0, x0), min(a1, x1)) for a0, a1 in sen if max(a0, x0) < min(a1, x1)]
        elif which: sen = sen[which[0]:which[1] + 1]
        h = SR // 100; e = np.abs(a); env = np.array([e[x:x + h].max() for x in range(0, len(e), h)]) if len(e) else np.zeros(1); thr = max(1e-4, env.max() * .02); g0 = np.abs(a) > .01; lev = .11 / np.sqrt((a[g0] ** 2).mean()) * 10 ** (m.get('LOUD', {}).get(tid, 0) / 20) if g0.any() else 0
        def quiet(x0, x1): u, w = max(0, int(x0 * 100)), max(int(x0 * 100) + 1, int(x1 * 100)); s = np.convolve(env[u:w], np.ones(5) / 5, 'same'); return (u + int(np.argmin(s))) / 100 if len(s) else x0
        for n, (a0, a1) in enumerate(sen):
            s0 = max(0, tm[a0][0] - .3) if a0 == 0 else quiet(tm[a0 - 1][1] - .04, tm[a0][0] + .06); s1 = min(len(a) / SR, tm[a1 - 1][1] + .45) if a1 == len(txt) else quiet(tm[a1 - 1][1] - .04, tm[a1][0] + .06)
            i0, i1 = int(s0 * 100), int(s1 * 100); on = np.flatnonzero(env[i0:i1] > thr)
            if len(on): s0, s1 = max(s0, (i0 + on[0] - 6) / 100), min(s1, (i0 + on[-1] + 14) / 100)
            c = a[int(s0 * SR):int(s1 * SR)].copy() * lev * 10 ** (m.get('LIFT', {}).get(len(J) + 1, 0) / 20); r = int(.008 * SR); q = int(.05 * SR)
            if len(c) > q + r: c[:r] *= np.linspace(0, 1, r); c[-q:] *= np.linspace(1, 0, q)
            pos += (gap if n == 0 else breath) if J else 0; off = pos - s0; out.append((pos, c)); sh = [(w, round(max(pos, t[0] + off), 3)) for w, t in zip(txt[a0:a1], tm[a0:a1])]; pos += len(c) / SR
            J.append(dict(n=len(J) + 1, role=role, take=tid, a=round(sh[0][1], 3), b=round(pos - .1, 3), show=sh))
    end = pos + m.get('TAIL', 7.5); v = np.zeros(int((end + .5) * SR))
    for s, c in out: x = int(s * SR); v[x:x + len(c)] += c
    for ln, after, f in m.get('RECITE', []):   # a real reciter, alone: [line before it, seconds after that line, file]
        c = raw(f); c = c * .125 / np.sqrt((c[np.abs(c) > .01] ** 2).mean()); x = int((J[ln - 1]['b'] + after) * SR); v[x:x + len(c)] += c; print('recitation', round(x / SR, 2), 'to', round((x + len(c)) / SR, 2))
    v *= .6 / max(1e-6, np.abs(v).max()) if np.abs(v).max() > .6 else 1
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-ac', '2', B + '-voice.wav'], input=v.astype(np.float32).tobytes(), check=True); json.dump(dict(lines=J, end=round(end, 3), turn=turns, pause=pause), open(B + '.json', 'w'), ensure_ascii=False, indent=0)
    print(name, len(J), 'sentences,', round(end, 1), 's', '| not recorded yet: ' + ' '.join(miss) if miss else ''); show and [print(l['n'], l['role'], l['a'], l['b'], ' '.join(w for w, _ in l['show'])) for l in J]
if __name__ == '__main__': main(sys.argv[1], '-v' in sys.argv)
