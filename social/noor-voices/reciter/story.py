"""The verse of a Story film in the new reading: rewrites part, a, b and t in the film's verse=...; the times of its lines follow the old reading. story.py <film>... (needs aaqib-<verse>.flac from locate; two verses in one: 068026x = 068026 + 068027)"""
import sys, re, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from follow import follow, load
S, R = H + '/../../noor-story/', '/mnt/project-files/video-series/recitation/'
def sil(x):  # quiet stretches of a reading: (start, end)
    n = 160; e = 20 * np.log10(np.sqrt(np.mean(x[:len(x) // n * n].reshape(-1, n) ** 2, 1)) + 1e-6); v = e < np.percentile(e, 95) - 34; i = 0; L = []
    while i < len(v):
        j = i
        while j < len(v) and v[j] == v[i]: j += 1
        if v[i] and j - i > 14: L.append((i / 100, j / 100))
        i = j
    return L
for film in sys.argv[1:]:
    src = open(S + film + '.py', encoding='utf8').read(); V = json.loads(subprocess.run([sys.executable, '-c', f"import sys, json; sys.argv = ['{film}.py', 'mix']; o = sys.stdout; sys.stdout = open('/dev/null', 'w'); exec(open('{film}.py').read()); sys.stdout = o; print(json.dumps(list(f.verse.values())))"], cwd=S, capture_output=True, text=True).stdout)
    for v in V:
        p = v['part']
        if p.startswith('aaqib'): print(film, 'has it'); continue
        new = R + f'aaqib-{p}.flac'
        if p[-1] == 'x' and not os.path.exists(new): a, b = p[:6], f'{int(p[:6]) + 1:06d}'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + f'aaqib-{a}.flac', '-f', 'lavfi', '-t', '0.4', '-i', 'anullsrc=r=48000:cl=mono', '-i', R + f'aaqib-{b}.flac', '-filter_complex', '[0:a][1:a][2:a]concat=n=3:v=0:a=1', new], check=True)
        P = np.array(follow(R + f'hudhaify-{p}.mp3', new, .5)); m = lambda t: float(np.interp(t, P[:, 0], P[:, 1])); x = load(new); q = sil(x); D = len(x) / 16000
        a = 0. if v['a'] < .8 else max(0, m(v['a']) - .15); e = m(v['b']); whole = e > D - 1.8; b = D if whole else min((s for s, _ in q), key=lambda s: abs(s - e)) + .3
        t = [0.] + [round(max(0, min((z for _, z in q), key=lambda z: abs(z - m(v['a'] + y)) if abs(z - m(v['a'] + y)) < .7 else 9) if any(abs(z - m(v['a'] + y)) < .7 for _, z in q) else m(v['a'] + y)) - a - .05, 2) for y in v['t'][1:]]
        i = src.index(f"part='{p}'"); j = src.index("ar=", i); src = src[:i] + f"part='aaqib-{p}', a={a:.2f}, b={b:.2f}, t={t}, " + src[j:]
        print(film, p, f"old {v['a']} to {v['b']} t {v['t']} | new {a:.2f} to {b:.2f} of {D:.1f} t {t}", '' if whole else f'PART: ends at {e:.2f}, silence nearest {b - .3:.2f}')
    open(S + film + '.py', 'w', encoding='utf8').write(src)
