"""Timeline of one film from its script, its look and the narrator's takes (one take per beat).
Usage: python3 build.py <film> <voice> <takes dir | -> <out dir>   ("-" guesses the times, for looking at pictures only)"""
import json, os, sys
from looks import LOOKS
here = os.path.dirname(os.path.abspath(__file__)); film, voice, takes, out = sys.argv[1:5]
D = json.load(open(f'{here}/scripts/{film}.json')); L = LOOKS[film]; ar = D['lang'] == 'ar'; wide = D['size'][0] > D['size'][1]; lay = D.get('layout', film)
rate = 2.9 if lay == 'myth' else 2.3  # words a second, only when the times are guessed
t = {'cave': 4.2, 'kalima': .5}.get(lay, .25); gap = {'cave': 1.15, 'angels': .5, 'kalima': .6, 'names': .55, 'days': .6, 'real': .36, 'myth': .16}.get(lay, .3)
hold = {('myth', 0): 3.3, ('culture', 0): .55, ('culture', 1): .5, ('cave', 0): 1.6, ('cave', 4): 1.6, ('cave', 10): 1.4, ('cave', 11): .6, ('angels', 4): .7, ('kalima', 1): 1.6}
lines, scenes, clips, beats = [], [], [], []; verse = None; ver = L.get('verse') or D.get('verse')
if film == 'kalima': ver = {'after': 0, 'ar': 'ٱللَّهُ ٱلصَّمَدُ', 'en': 'Allah, as-Samad.', 'ref': "Qur'an 112:2"}
for i, b in enumerate(D['beats']):
    n = [len(x[0].split()) for x in b]
    if takes == '-': dur = sum(n) / rate + .2; ws = [k / rate for k in range(sum(n))]
    else:
        f = f'{takes}/{film}-{i:02d}__{voice}'; f = f if os.path.exists(f + '.json') else f'{takes}/{film}-f{i:02d}__{voice}'; T = json.load(open(f + '.json')); dur = T['duration']; hw = [w[0] for w in T['words']] or [0]; k = sum(n)
        ends = [w[1] for w in T['words']] or [dur]; dur = min(dur, ends[-1] + .3)
        ws = hw if len(hw) == k else [.1 + j * (dur - .5) / k for j in range(k)] if len(hw) < .88 * k else [hw[min(len(hw) - 1, round(j * (len(hw) - 1) / max(1, k - 1)))] for j in range(k)]
        clips.append({'file': f + '.mp3', 'at': round(t, 3), 'dur': dur})
    st, j = [], 0
    for x, m in zip(b, n): st.append((t + ws[j], [round(t + w, 2) for w in ws[j:j + m]])); j += m
    e = t + dur + gap + hold.get((lay, i), 0) + L.get('hold', {}).get(i, 0)
    for q, x in enumerate(b): lines.append({'a': x[0], 'b': x[1], 't0': round(st[q][0], 2), 't1': round(st[q + 1][0] - .05 if q + 1 < len(b) else (t + dur + min(gap, .5) + (0 if (lay, i) != ('myth', 0) else 3.2)), 2), 'w': st[q][1], 'hl': L['hl'], 'beat': i})
    b0 = 0 if i == 0 else t - .3; S = L['s'][i]
    for q, (ln, img, fx, cam) in enumerate(S): scenes.append({'img': img, 'fx': fx, 'cam': cam, 't0': b0 if q == 0 else round(st[ln][0] - .3, 2), 't1': round(st[S[q + 1][0]][0] + .1, 2) if q + 1 < len(S) else round(e - .05, 2)})
    beats.append((t, e)); t = e
    if ver and ver['after'] == i:
        d = ver.get('sec', 4.6 if film != 'cave' else 6.); verse = dict(ver, t0=round(t + .1, 2), t1=round(t + d, 2)); t += d + .3; scenes[-1]['t1'] = round(t, 2)
if film == 'cave': img, fx, cam = L['end_img']; scenes.append({'img': img, 'fx': fx, 'cam': cam, 't0': t - .3, 't1': t + 5.6}); title = t; t += 5.4
# merge neighbours that share a picture, so the camera never jumps on the same painting
m = [scenes[0]]
for s in scenes[1:]:
    if s['img'] == m[-1]['img']: m[-1]['t1'] = s['t1']; m[-1]['fx'] = s['fx'] if s['fx'] != 'still' else m[-1]['fx']
    else: m.append(s)
for a, b in zip(m, m[1:]): b['t0'] = round(a['t1'] - .55, 2)
end = t + (.1 if lay != 'culture' else .9); m[-1]['t1'] = round(end + 3.2, 2); B = beats; dev = []
if lay == 'myth':  # the two answers appear when the narrator says "myth", then three seconds to guess, then the stamp on the last word
    q0 = [l for l in lines if l['beat'] == 0]; at = next(w for l in q0 for x, w in zip(l['a'].lower().split(), l['w']) if x.startswith('myth')); p = q0[-1]['t1'] - 3.2
    dev = [dict(k='pills', t0=at, t1=B[0][1] - .1, c=max(0, p - at)), dict(k='stamp', t0=lines[-1]['w'][-1], t1=end + .3)]
for d in L.get('dev', []):  # at: (beat, line) that starts it, to_end: how many beats it stays
    d = dict(d); b, q = d.pop('at'); s = [l for l in lines if l['beat'] == b][q]; dev.append(dict(d, t0=s['t0'], t1=max(s['t1'], s['t0'] + 2.2) if d['k'] == 'label' else B[b + d.pop('stay', 0)][1] - .3))
if L.get('note'): dev.append(dict(k='note', y=1500, t0=end - 2.2, t1=end + .3, x=L['note']))
if film == 'angels':
    f = lambda s: next(x for x in lines if s in x['a']); dev += [dict(k='count', to=600, d=1.6, t0=f('Six hundred')['t0'], t1=B[4][1] - .2, y=520), dict(k='count', to=70000, d=2., t0=f('seventy')['t0'], t1=B[6][1] - .2, y=520)]
if film == 'kalima': dev = [dict(k='word', x='الصَّمَد', t0=B[1][0], t1=B[1][1] - .1, y=560, fs=400), dict(k='word', x='الصَّمَد', t0=B[4][0] + .4, t1=B[4][1] - .1, y=330, fs=300)]
if film == 'kalima': lines = [l for l in lines if l['beat'] != 1]
if film == 'cave': dev += [dict(k='title', x='The Cave', f="400 210px 'Young Serif'", ls='-.02em', y=400, t0=title + .4, t1=end + .4)]
F = {'film': film, 'layout': lay, 'size': D['size'], 'fps': 30 if not wide else 24, 'lines': lines, 'scenes': m, 'verse': verse, 'dev': dev, 'end': round(end, 2), 'dur': round(end + (3.4 if wide else 1.7), 2), 'clips': clips, 'title': D['title'], 'series': D['series']}
if L.get('ask'): F['ask'] = L['ask']
if L.get('page'): F['page'] = L['page']
if takes == '-': F['preview'] = 'PREVIEW · the voice is added next'
if 'warm' in L: F['warm'] = B[L['warm']][0] - .2
os.makedirs(out, exist_ok=True); json.dump(F, open(f'{out}/{film}.json', 'w'), ensure_ascii=False, indent=0); print(film, F['dur'], 's', len(m), 'scenes', len(lines), 'lines')
