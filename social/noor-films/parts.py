"""Draw a film again only where it changed: the rest comes from the file that is already in the release. Writes parts/<engine>-<film>.json, which draw.sh reads.
parts.py story <film> <commit the old one was drawn from> [changed pictures, counted from 0: 3,7] [old file]   (pictures whose length changed, a verse with another reciter, are found by themselves)
parts.py warp <engine> <film> <old file in the release> [seconds that changed too, in the new time: 12.5-15,40-41]   (the film waits for the reciter: warp/<engine>-<film>.json)
parts.py again <engine> <film> <file with its folder> <seconds, as above>   (same length, only these seconds drawn again; the file is the one in the release)"""
import sys, json, subprocess, os
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]; M = 1.4  # a picture runs into the next one for about a second
def write(name, frm, fps, n, old_n, new, back):  # new: stretches of seconds to draw; back(frame) -> frame of the old film
    R = []
    for s, e in sorted((max(0, int(s * fps)), min(n, int(e * fps) + 1)) for s, e in new):
        if R and s <= R[-1][1] + 6: R[-1][1] = max(e, R[-1][1])
        else: R.append([s, e])
    C, at = [], 0
    for s, e in R + [[n, n]]:
        while at < s:  # frames from the old film: one run as long as nothing jumps
            o = back(at); j = at + 1
            while j < s and back(j) == o + j - at: j += 1
            C.append(['old', o, o + j - at]); at = j
        if e > s: C.append(['new', s, e]); at = e
    assert all(0 <= x < y <= (old_n if k == 'old' else n) for k, x, y in C) and sum(y - x for _, x, y in C) == n, C
    json.dump({'from': frm, 'fps': fps, 'frames': n, 'old': old_n, 'cut': C}, open(f'{H}/parts/{name}.json', 'w')); d = sum(y - x for k, x, y in C if k == 'new'); print(name, f'{d} of {n} frames to draw', C)
if a[0] == 'story':
    f = a[1]; S = H + '/../noor-story/'; subprocess.run([sys.executable, f + '.py', 'mix'], cwd=S, check=True, stdout=subprocess.DEVNULL)
    O = json.loads(subprocess.run(['git', 'show', f'{a[2]}:social/noor-story/time-{f}.json'], cwd=H, capture_output=True, text=True, check=True).stdout); N = json.load(open(S + f'time-{f}.json')); o, w = [[0.] + t['cuts'] + [t['end']] for t in (O, N)]; assert len(o) == len(w)
    ch = {int(x) for x in a[3].split(',') if x} if len(a) > 3 else set(); ch |= {k for k in range(len(o) - 1) if abs((o[k + 1] - o[k]) - (w[k + 1] - w[k])) > .03}
    def back(n):
        k = max(i for i in range(len(w) - 1) if w[i] * 24 <= n + .01); return min(round(O['end'] * 24) - 1, n - round((w[k] - o[k]) * 24))
    write('story-' + f, a[4] if len(a) > 4 else f'drawn-story-{f}.mp4', 24, round(N['end'] * 24), round(O['end'] * 24), [(w[k] - M, w[k + 1] + M) for k in ch], back)
elif a[0] == 'again':
    r, n = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate,nb_frames', '-of', 'csv=p=0', a[3]], capture_output=True, text=True, check=True).stdout.strip().strip(',').split(',')[:2]
    write(f'{a[1]}-{a[2]}', os.path.basename(a[3]), round(eval(r)), int(n), int(n), [tuple(map(float, x.split('-'))) for x in a[4].split(',')], lambda q: q)
else:
    e, f, frm = a[1:4]; fps = 24 if e in ('montage', 'story', 'window', 'thread', 'comic', 'manual') else 30; W = json.load(open(f'{H}/warp/{e}-{f}.json')); L, o0 = W['warp'], float(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'json', frm if os.path.exists(frm) else f'https://github.com/Eouchi147/kinoforge/releases/download/noor-videos/{frm}'], capture_output=True, text=True).stdout)['streams'][0]['nb_frames'])
    d = L[-1][0] - L[-1][1]; n = round(o0 + d * fps); V = [(L[i][0], L[i + 1][0]) for i in range(len(L) - 1) if abs((L[i + 1][0] - L[i][0]) - (L[i + 1][1] - L[i][1])) > .002]  # the stretches with another pace: the verses (in 'creations' the reciter's name stays a moment longer)
    def back(q):  # outside them the picture only comes earlier or later
        t = q / fps; i = max(j for j in range(len(L)) if L[j][0] <= t + 1e-6); return min(int(o0) - 1, max(0, q - round((L[i][0] - L[i][1]) * fps)))
    write(f'{e}-{f}', os.path.basename(frm), fps, n, int(o0), [(x - 1, y + (2 if e == 'creations' else 1)) for x, y in V] + [tuple(map(float, x.split('-'))) for x in (a[4].split(',') if len(a) > 4 else [])], back)
