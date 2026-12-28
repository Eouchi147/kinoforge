"""The real recitation of every verse in the long films: which reciter, which file, and when he speaks in it. recite.py -> recite.json (lengths only; the recordings stay in the project folder, not in this repo).
A verse on screen lasts as long as its recitation, each ayah appears as he begins it, and nothing else sounds."""
import json, os, re, subprocess
H = os.path.dirname(os.path.abspath(__file__)); D = '/mnt/project-files/video-series/recitation'; WHO = {'aaqib': 'Aaqib Azeez', 'hudhaify': 'Ali al-Hudhaify', 'husary': 'Mahmoud Khalil al-Husary', 'abdulbasitmurattal': 'Abdul Basit Abdus Samad'}
FROM = {}; CUT = {'2:185': 1, '24:32': (12.3, 27.5), '49:13': 1}  # CUT: only this part, up to one of his pauses (or between two times), at stops marked in the mushaf
SECOND = {'14:40': 7.93, '13:28': 10.94, '21:88': 8.12}  # the second half of a long ayah comes on the screen when he begins it
def span(p, n=None):
    if isinstance(n, tuple): return n
    e = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', p, '-af', 'silencedetect=n=-36dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr; T = float(re.search(r'Duration: 0+:(\d+):([\d.]+)', e)[1]) * 60 + float(re.search(r'Duration: 0+:(\d+):([\d.]+)', e)[2])
    S = [float(x) for x in re.findall(r'silence_start: ([-\d.]+)', e)]; E = [float(x) for x in re.findall(r'silence_end: ([-\d.]+)', e)]; a = E[0] if S and S[0] < .05 else 0.; q = [s for s in S if s > a + .5]
    if n and n > 1: a = E[[i for i, s in enumerate(S) if s == q[n - 2]][0]]
    b = q[n - 1] if n else (q[-1] if q and (len(E) < len(S) or E[-1] > T - .08) else T); return round(max(0, a - .06), 2), round(min(T, b + .18), 2)
V = json.load(open(f'{H}/verses-long.json')); O = {}
LIFE = json.load(open(f'{H}/../../noor-3d/life/verses.json'))['rows']  # the first Real Life films keep the times of their verses there
for r, v in V.items():
    if r in LIFE: continue
    s, y = r.split(':'); y = [int(x) for x in y.split('-')]; k = FROM.get(r, 'aaqib'); X = 'flac' if k == 'aaqib' else 'mp3'; P = [[f'{k}-{int(s):03}{i:03}.{X}', *span(f'{D}/{k}-{int(s):03}{i:03}.{X}', CUT.get(r))] for i in range(y[0], y[-1] + 1)]; t, st = 1.4, []
    for _, a, b in P: st.append(round(t, 2)); t += b - a + .35
    if r in SECOND: st.append(round(1.4 + SECOND[r], 2))
    O[r] = dict(who=WHO[k], parts=P, starts=st, secs=round(t + 1.5, 2)); print(r, O[r]['secs'], len(P), P[0])
json.dump(O, open(f'{H}/recite.json', 'w'), indent=0, ensure_ascii=False)
