"""The narration of a long film. voicing.py job film-cave f <out.json>: one reading per paragraph, for noor-voices.
voicing.py time film-cave f <takes dir>: how long each line really takes (voice/<film>.json, used by film.py) and what was misheard.
voicing.py track film-cave f <takes dir> <out.wav>: the whole voice, each paragraph where its first line stands.
voicing.py mix culture-eye d: one line of JSON for the last step of a short, {"total", "mix": "take ms take ms", "rec": [[verse file, from, how long, at]]}."""
import difflib, json, os, re, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import film
def beats(f):  # one reading each; where the Arabic speaker comes in, the narrator's reading is cut (as in noor-voices/night.py)
    B, b, Y = [], [], film.said(f)
    for k, e, a, s in film.lines(f):
        if k == 'line' and e in Y: B += [x for x in (b, [e]) if x]; b = []
        elif k == 'line': b.append(e)
        elif b: B.append(b); b = []
    return B + ([b] if b else [])
norm = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace('makkah', 'mecca').replace('madinah', 'medina').replace('’', "'"))
def take(f, v, i, d):
    p = f'{d}/{f}-f{i:02d}__{v}'; p = p if os.path.exists(p + '.json') else f'{d}/{f}-{i:0{2 if film.SHORT(f) else 3}d}__{v}'; return p + '.mp3', json.load(open(p + '.json'))  # the shorts' takes are named -f00
if __name__ == '__main__':
    what, f, v = sys.argv[1:4]; B = beats(f); Y = film.said(f); who = lambda b: 'weston' if b[0] in Y else v
    if what == 'job': T = {f'{f}-{i:03d}': {'text': ' '.join(b).replace('Makkah', 'Mecca').replace('Madinah', 'Medina'), 'lang': 'en'} for i, b in enumerate(B)}; json.dump({'texts': T, 'voices': {v: {'narrator': v}}, 'do': [[v, k] for k in T]}, open(sys.argv[4], 'w'), indent=1); print(len(T), 'readings')
    elif what == 'time':
        R, bad = {}, []; TAIL = .35
        for i, b in enumerate(B):
            _, j = take(f, who(b), i, sys.argv[4])
            if b[0] in Y: R.setdefault(b[0], []).append(round(j['duration'] + .8, 3)); continue
            want = [w for l in b for w in norm(l)]; first = np.cumsum([0] + [len(norm(l)) for l in b])[:-1]; W = [(x, w[0], w[1]) for w in j['words'] for x in norm(w[2])]; m = difflib.SequenceMatcher(None, want, [w[0] for w in W], autojunk=False); at = {a + k: W[c + k][1] for a, c, n in m.get_matching_blocks() for k in range(n)}; r = m.ratio()
            if r < .93: bad.append((i, round(r, 2), ' '.join(b)[:80], j['heard'][:80]))
            st = [0.] + [next((at[q] for q in range(a, min(a + 3, len(want))) if q in at), None) for a in first[1:]]
            for q in range(1, len(st)):  # a word that was not heard: shared out by length
                if st[q] is None or st[q] <= st[q - 1]: st[q] = st[q - 1] + (j['duration'] - st[q - 1]) * len(b[q - 1]) / max(1, sum(map(len, b[q - 1:])))
            st = [0.] + [max(0., x - .12) for x in st[1:]] + [j['duration'] + TAIL]
            for l, x, y in zip(b, st, st[1:]): R.setdefault(l, []).append(round(y - x, 3))
        os.makedirs(f'{H}/voice', exist_ok=True); json.dump(R, open(f'{H}/voice/{f}.json', 'w'), indent=0, ensure_ascii=False); print(len(R), 'lines', round(sum(map(sum, R.values())) / 60, 1), 'min of voice; to check:', *bad, sep='\n')
    elif what == 'mix':
        F = json.load(open(f'{H}/{f}.film.json')); L = [w for w in F['words'] if w['kind'] == 'line']; q = 0; m = []; REC = json.load(open(f'{H}/recite.json')); rec = []
        R = json.load(open(f'{H}/voice/{f}.json')); late = [w['text'] for w in L if w['text'] not in R]; assert not late, (f, 'these lines still stand on guessed times: run voicing.py time, then film.py plan, before drawing', late[:3])
        for i, b in enumerate(B): assert L[q]['text'] == b[0], (L[q], b[0]); m += [f'{f}-f{i:02d}__{who(b)}', str(round(L[q]['at'] * 1000))]; q += len(b)
        for w in F['words']:
            if w['kind'] == 'verse':
                g = next((g for g in (w.get('ref'), w['text'], w['sub']) if g in REC), None)
                if g: r = REC[g]
                else:  # the first Real Life films: their verse's recording stands in life/verses.json
                    P = json.load(open(f'{H}/../../noor-3d/life/verses.json'))['films'][f]['parts']; r = dict(parts=P, starts=w.get('starts') or [round(.8 + sum(y - x + .3 for _, x, y in P[:i]), 3) for i in range(len(P))])
                rec += [[p.split('/')[-1][:-4].replace('hudhaify-', ''), x, round(y - x, 3), round(w['at'] + s, 3)] for (p, x, y), s in zip(r['parts'], r['starts'])]
        print(json.dumps(dict(total=round(F['frames'] / F['fps'], 3), mix=' '.join(m), rec=rec)))
    else:
        F = json.load(open(f'{H}/{f}.film.json')); SR = 48000; o = np.zeros(int(F['frames'] / F['fps'] * SR) + SR, np.float32); L = [w for w in F['words'] if w['kind'] == 'line']; q = 0
        for i, b in enumerate(B):
            assert L[q]['text'] == b[0], (L[q], b[0]); a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', take(f, who(b), i, sys.argv[4])[0], '-ac', '1', '-ar', str(SR), '-af', 'highpass=60,afade=t=in:d=0.02', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy(); g = np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)); a *= .11 / g; a[-2400:] *= np.linspace(1, 0, 2400); s = int(L[q]['at'] * SR); o[s:s + len(a)] += a; q += len(b)
        import wave
        with wave.open(sys.argv[5], 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o, -.95, .95) * 32767).astype('<i2').tobytes())
        print('peak', np.abs(o).max(), 'seconds', len(o) / SR)
