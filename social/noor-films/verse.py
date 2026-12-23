"""One daily Qur'an verse in the new look: a real reciter, the Uthmani text, the meaning, a living painting.
Usage: python3 verse.py <out dir> <verse id> [...]   (needs ffmpeg; the recitation is taken from the reel already published for that verse)
verses.json: text from Tanzil, meaning from Saheeh International, reciter named, src = the published reel. No sound is added to the recitation."""
import hashlib, json, os, re, subprocess, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(f'{here}/verses.json')); PICS = f'{here}/../noor-art/pics'
# what the meaning speaks of -> landscapes that suit it (picture, effect). Only places and skies: never a being, never a scene of the unseen.
MOODS = [(r'\b(sea|ships?|waves?|drown)', ['n-period-1:sea', 'v-seanight:sea', 'v-shore:sea']), (r'\b(rain|clouds?|water|revive[sd]?|life to the earth|springs?|rivers?)\b', ['v-rain:rain', 'v-falls:sea', 'q-river:sea', 'k-cloud:sun']),
         (r'\b(garden|paradise|fruits?|trees?|crops|grain|seed)', ['v-garden:sun', 'n-valley:sun', 'j-olive:sun', 'v-orchard:sun']), (r'\b(night|stars?|moon|sleep|heavens?|sky)\b', ['v-stars:stars', 'n-period-7:stars', 'n-cover-belief:stars', 'v-seanight:sea']),
         (r'\b(mountains?|earth)\b', ['v-peaks:dusty', 'v-dunes:dusty', 'n-valley:sun']), (r'\b(prayer|pray|prostrat|mosque|masjid)', ['n-cover-worship:sun', 'v-arch:lamp', 'v-peaks:dusty']), (r'\b(light|sun|dawn|morning|day)\b', ['v-dawn:sun', 'n-period-1:sea', 'v-ray:light']),
         (r'.', ['v-dawn:sun', 'v-stars:stars', 'v-dunes:dusty', 'v-seanight:sea', 'n-cover-belief:stars', 'v-peaks:dusty', 'n-valley:sun', 'v-ray:light', 'v-shore:sea', 'j-palm:sun', 'v-garden:sun', 'q-river:sea'])]
def pieces(txt, limit=105):
    """The meaning in parts read in one breath: whole sentences first, commas only inside a long one, never a lone word at an end."""
    out = []
    for z in re.split(r'(?<=[.;:!?"])\s+(?=[A-Z"\[(])', txt.strip()):
        cur = ''
        for c in re.split(r'(?<=,)\s+|\s+(?=- )', z):
            if cur and len(cur) + len(c) > limit and len(cur) > 24: out.append(cur); cur = c
            else: cur = f'{cur} {c}'.strip()
        if out and (len(cur) < 26 or len(out[-1]) < 26) and len(out[-1]) + len(cur) < limit * 1.2: out[-1] += ' ' + cur
        else: out.append(cur)
    return out
def arabic(s, ref):
    """The Tanzil text without the section sign; a pause mark sits on the word before it, as in a printed mushaf; a verse end keeps its number and stays with its last word."""
    n = iter(range(int(re.search(r':(\d+)', ref)[1]), 999)); s = re.sub(r'\s*۝\s*', lambda m: '\u00a0۝' + str(next(n)).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')) + ' ', s)
    return re.sub(r'\s+(?=[\u06D6-\u06DC])', '', s.replace('۞', '')).strip()
def english(s): return s[:-1] if s.count('"') % 2 and s.endswith('"') else s  # a quotation left open is not part of the verse
def main(out, vid):
    d = dict(V[vid]); d['ar'] = arabic(d['ar'], d['ref']); d['en'] = english(d['en'])
    os.makedirs(out, exist_ok=True); mp4 = f'{out}/{vid}.src.mp4'
    if not os.path.exists(mp4): subprocess.run(['curl', '-sfL', '--retry', '4', '-o', mp4, d['src']], check=True)
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    e = np.array([np.sqrt((x[i:i + 2400] ** 2).mean()) for i in range(0, len(x) - 2400, 2400)]); on = np.where(e > .004)[0] * .05; a, b = on[0], on[-1] + .05; lead, tail = .35, 2.3; dur = lead + b - a + tail
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{a:.2f}', '-t', f'{b - a + .3:.2f}', '-i', mp4, '-af', f'loudnorm=I=-15:TP=-1.5:LRA=11,adelay={int(lead * 1000)}:all=1,apad=whole_dur={dur}', '-ar', '48000', '-ac', '2', f'{out}/{vid}.wav'], check=True); os.remove(mp4)
    P = pieces(d['en']); n = sum(map(len, P)); t = lead; L = []
    for i, p in enumerate(P): k = (b - a) * len(p) / n; L.append({'a': p, 'b': '', 't0': round(t if i else 0, 2), 't1': round(t + k if i < len(P) - 1 else dur + 1, 2), 'w': [], 'hl': [], 'beat': i}); t += k
    h = int(hashlib.md5(vid.encode()).hexdigest(), 16); pool = [q for q in next(m for r, m in MOODS if re.search(r, d['en'], re.I)) if os.path.exists(f"{PICS}/{q.split(':')[0]}.webp")] or [q for q in MOODS[-1][1] if os.path.exists(f"{PICS}/{q.split(':')[0]}.webp")]
    i = h % len(pool); two = [pool[i]] + ([pool[(i + 1) % len(pool)]] if dur > 16 and len(pool) > 1 else []); S = []; C = ['in', 'up', 'out', 'right', 'left']
    for q, p in enumerate(two): im, fx = p.split(':'); S.append({'img': im, 'fx': fx, 'cam': C[(h // 7 + q) % 5], 't0': q * (dur / 2 - .55), 't1': dur / 2 if len(two) > 1 and not q else dur + 2})
    F = {'film': vid, 'layout': 'verse', 'size': [1080, 1920], 'fps': 30, 'lines': L, 'scenes': S, 'verse': None, 'dev': [], 'q': {'ar': d['ar'], 'ref': d['ref'], 'who': d['who'], 'from': lead, 'to': round(lead + b - a, 2)}, 'end': round(dur + 9, 2), 'dur': round(dur, 2), 'clips': [], 'title': d['ref'], 'series': 'One verse'}
    json.dump(F, open(f'{out}/{vid}.json', 'w'), ensure_ascii=False); print(vid, F['dur'], two, len(P))
for v in sys.argv[2:]: main(sys.argv[1], v)
