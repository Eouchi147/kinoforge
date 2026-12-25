"""A long film from its shot plan: plan → shoot (key pictures and the frames between them, on many machines) → finish (cross-fades, words, sound).
film.py plan film-cave                          writes film-cave.film.json: every shot, its scene, its first frame and length; every line, verse and chapter with its time
film.py shoot film-cave <shard> <of> <w> <h> <out> [every n-th shot only: one still each]
Times come from voice/<film>.json (real seconds of each spoken line) when it is there, else from the word count."""
import bisect, importlib.util, json, math, os, re, subprocess, sys, time
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D3 = os.path.join(H, '..', '..', 'noor-3d'); FPS, K, FADE = 24, 12, 24  # one second of cross-fade between two shots
SRC = {'film-cave': 'ramadan1', 'film-road': 'ramadan2', 'film-badr': 'ramadan3', 'film-decree': 'ramadan4', 'film-trailer': 'ramadan5', 'film-eid': 'ramadan5'}
SHORT = lambda f: not f.startswith('film-')  # a short film for the phone: quicker rests and melts; the third column of its plan is where the words stand (pixels from the top)
# which scene and which of its shots each set of the plan uses: the first one, the rest follow; or each one by number
SETS = {'film-trailer': {'dark': ('hira', 13), 'light': ('hira', 23), 'road': ('r_land', 7), 'mouth': ('r_thawr', 0), 'torches': ('r_land', 13), 'camels': ('b_caravan', 4), 'cup': ('b_things', 1), 'camp': ('b_plain', 5), 'tree': ('b_plain', 13), 'stars': ('above', 2), 'mat': ('d_things', 30), 'mountain': ('hira', 0), 'lamps': ('d_things', 41), 'leaves': ('d_things', 14), 'last': ('hira', 4)},
 'film-eid': {'table': ('eid', 0, 4, 11, 13), 'phone': ('eid', 12), 'dawn': ('above', 6), 'glass': ('b_today', 1), 'sun': ('b_today', 0), 'hall': ('eid', 1), 'shoes': ('eid', 2), 'iron': ('eid', 3), 'gift': ('eid', 5), 'city': ('d_today', 4), 'field': ('eid', 6, 9, 14), 'edge': ('eid', 7), 'pair': ('eid', 8), 'sky': ('above', 3), 'drum': ('eid', 10), 'road': ('desert', 6), 'road2': ('r_land', 14), 'door': ('r_rooms', 4), 'page': ('d_today', 1), 'mat': ('d_things', 31), 'coin': ('d_things', 28), 'lamp': ('house', 15), 'night': ('above', 2)},
 'made-map': {'map': ('silver', 0, 1, 2, 0, 11), 'isle': ('silver', 3), 'hall': ('r_hall', 3), 'boats': ('r_shore', 1), 'road': ('desert', 6), 'river': ('silver', 4), 'desk': ('silver', 5), 'disc': ('silver', 6, 7), 'seventy': ('silver', 8), 'gone': ('silver', 9), 'book': ('silver', 10), 'phone': ('silver', 12), 'stars': ('above', 2), 'steps': ('b_caravan', 4)},
 'made-camera': {'phone': ('optics', 0, 1, 11), 'door': ('optics', 2), 'street': ('r_town', 13), 'beam': ('optics', 3), 'hole': ('optics', 4), 'lamp': ('r_rooms', 0), 'sun': ('b_today', 0), 'out': ('optics', 5), 'wall': ('optics', 6, 7), 'lines': ('optics', 8), 'books': ('optics', 9), 'box': ('optics', 10), 'bed': ('r_rooms', 11)},
 'real-phone': {'phone': ('night', 0), 'clock': ('night', 1, 2), 'room': ('night', 3), 'building': ('night', 4), 'thumb': ('night', 5), 'oil': ('house', 15), 'two': ('r_rooms', 0), 'market': ('objects', 0, 2), 'glass': ('night', 6), 'scale': ('objects', 3), 'coin': ('objects', 4), 'clock2': ('night', 2), 'dark': ('night', 7), 'sea': ('r_shore', 3), 'dinner': ('eid', 11), 'lamp': ('night', 8), 'lamps': ('night', 9), 'page': ('night', 10), 'room2': ('night', 14), 'hall': ('night', 11), 'read': ('night', 15), 'five': ('night', 12), 'out': ('night', 13), 'stars': ('above', 2)},
 'days-1': {'city': ('towers2', 2), 'clock': ('d_things', 0, 0), 'dawn': ('above', 6), 'wall': ('r_palms', 15), 'sand': ('b_caravan', 2), 'sky': ('above', 4), 'hill': ('hira', 4), 'phone': ('b_today', 5), 'window': ('d_today', 4), 'mark': ('desert', 6), 'line': ('desert', 3), 'two': ('r_rooms', 0), 'leaves': ('d_things', 14), 'lit': ('b_city', 12), 'fire': ('b_plain', 2), 'feet': ('towers2', 0), 'race': ('towers2', 1), 'empty': ('towers2', 3), 'far': ('b_caravan', 3)},
 'days-2': {'tent': ('tent', 0), 'lamps': ('d_things', 39, 40, 22, 23, 41, 40), 'lit': ('b_city', 12), 'arches': ('r_light', 0, 1), 'hall': ('r_hall', 0), 'sand': ('b_caravan', 3), 'bed': ('r_rooms', 11), 'sacks': ('r_rooms', 9), 'coins': ('wedding2', 3), 'night': ('r_palms', 12), 'doors': ('r_town', 11), 'sky': ('above', 4), 'line': ('desert', 3), 'knot': ('b_things', 9)},
 'days-3': {'yard': ('omens', 0), 'way': ('omens', 1), 'shoes': ('omens', 2), 'mosque': ('r_palms', 15), 'one': ('omens', 3), 'road': ('r_land', 7), 'rope': ('b_things', 19), 'keys': ('omens', 4), 'chair': ('omens', 5, 6), 'sky': ('above', 2), 'bed': ('omens', 11), 'town': ('omens', 7, 10), 'lock': ('omens', 8), 'door': ('omens', 9), 'line': ('desert', 3), 'clock': ('omens', 13)},
 'days-4': {'leaves': ('omens', 14), 'then': ('b_city', 5), 'sea': ('r_shore', 0), 'glass': ('omens', 12), 'dial': ('omens', 15), 'two': ('r_rooms', 0), 'clock': ('omens', 13), 'still': ('omens', 30), 'chair': ('home', 2), 'quake': ('omens', 16), 'grave': ('b_city', 10), 'books': ('d_things', 43), 'open': ('omens', 17), 'specs': ('omens', 18), 'empty': ('r_rooms', 8), 'loud': ('omens', 19), 'old': ('omens', 20), 'valley': ('r_land', 10), 'steps': ('b_caravan', 9), 'palm': ('omens', 27)},
 'days-5': {'torn': ('omens', 21), 'wide': ('omens', 22, 31), 'palm': ('omens', 23, 32), 'one': ('r_palms', 5), 'shade': ('r_palms', 16), 'fruit': ('b_things', 18), 'hole': ('omens', 24), 'stand': ('omens', 25, 33), 'steps': ('b_caravan', 9), 'glass': ('omens', 12), 'wet': ('omens', 26, 34), 'earth': ('above', 13), 'phone': ('b_today', 5), 'spade': ('omens', 28), 'mosque': ('r_palms', 15), 'table': ('b_today', 1), 'morning': ('omens', 27), 'roots': ('omens', 29), 'valley': ('r_land', 10), 'gate': ('r_land', 6)},
 'days-6': {'pool': ('omens', 35, 43), 'sea': ('r_shore', 4), 'night': ('r_palms', 12), 'mirage': ('omens', 39), 'bread': ('b_things', 20), 'rain': ('b_plain', 9), 'loud': ('omens', 19), 'steps': ('b_caravan', 4), 'pot': ('r_rooms', 7), 'fire': ('omens', 36), 'garden': ('omens', 37), 'over': ('omens', 38), 'page': ('d_today', 1), 'child': ('d_things', 1), 'pieces': ('omens', 44), 'stars': ('above', 1), 'jar': ('omens', 40), 'hills': ('above', 3), 'forty': ('omens', 41), 'gate': ('r_land', 6)},
 'culture-eye': {'cot': ('home', 6), 'eye': ('home', 7, 7), 'fall': ('home', 8), 'door': ('home', 9), 'car': ('home', 10), 'many': ('home', 11, 14), 'window': ('d_today', 4), 'night': ('r_palms', 12), 'cradle': ('house', 24), 'sky': ('above', 1), 'bed': ('r_rooms', 11), 'lamp': ('d_things', 31), 'clock': ('b_today', 4), 'table': ('home', 12), 'bare': ('home', 13)},
 'culture-housework': {'sink': ('home', 0, 1, 15, 4), 'chair': ('home', 2), 'town': ('r_palms', 10), 'iron': ('b_things', 11), 'lit': ('b_city', 12), 'books': ('d_things', 37), 'bread': ('b_things', 28), 'mat': ('r_rooms', 16), 'needle': ('home', 3), 'shoes': ('d_things', 1), 'night': ('r_palms', 12), 'scale': ('objects', 3), 'gold': ('r_rooms', 9), 'meal': ('r_palms', 16), 'rack': ('home', 5), 'light': ('r_rooms', 4)},
 'culture-wedding': {'table': ('wedding2', 0), 'dark': ('wedding2', 1), 'chairs': ('wedding2', 2), 'gold': ('wedding2', 3), 'seats': ('wedding2', 4), 'plain': ('wedding2', 5), 'ring': ('wedding2', 6), 'noring': ('wedding2', 7), 'cloak': ('r_rooms', 18), 'slate': ('objects', 13), 'cups': ('house', 9), 'sky': ('above', 2), 'feast': ('r_palms', 11), 'spread': ('r_palms', 16), 'night': ('r_palms', 12), 'door': ('r_rooms', 4)},
 'film-cave': {'desert': ('desert', 0), 'tracks': ('desert', 4), 'road': ('desert', 6), 'caravan': ('desert', 8), 'hills': ('desert', 10), 'valley': ('makkah', 0), 'kaaba': ('makkah', 2), 'stone': ('makkah', 11), 'town': ('makkah', 14), 'safa': ('makkah', 18), 'house': ('house', 0), 'mountain': ('hira', 0), 'climb': ('hira', 3), 'cave': ('hira', 9), 'inside': ('hira', 12), 'light': ('hira', 22), 'morning': ('hira', 26), 'market': ('objects', 0), 'scroll': ('objects', 5), 'lamps': ('objects', 8), 'hands': ('objects', 12), 'slate': ('objects', 13), 'sky': ('above', 0), 'map': ('above', 11), 'earth': ('above', 13)},
 'film-road': {'slab': ('r_town', 0), 'town': ('r_town', 5), 'kaaba': ('r_town', 7), 'roofs': ('r_town', 9), 'doors': ('r_town', 11), 'dark': ('r_town', 13), 'hill': ('r_town', 14), 'hall': ('r_hall', 0), 'leather': ('r_hall', 9), 'lamp': ('r_hall', 10), 'coast': ('r_shore', 0), 'boats': ('r_shore', 1), 'green': ('r_shore', 3), 'shore': ('r_shore', 4, 5, 8), 'sand': ('r_shore', 6), 'garden': ('r_palms', 0), 'grapes': ('r_palms', 3), 'palm': ('r_palms', 5), 'palms': ('r_palms', 6), 'square': ('r_palms', 10), 'brick': ('r_palms', 13), 'mosque': ('r_palms', 15),
  'room': ('r_rooms', 0), 'bowl': ('r_rooms', 5), 'paper': ('r_rooms', 6), 'pot': ('r_rooms', 7), 'table': ('r_rooms', 8), 'gold': ('r_rooms', 9), 'bed': ('r_rooms', 11), 'under': ('r_rooms', 13), 'belt': ('r_rooms', 14), 'mat': ('r_rooms', 16), 'peaks': ('r_land', 0), 'stones': ('r_land', 2), 'gate': ('r_land', 6), 'road': ('r_land', 7, 8, 14, 15, 16), 'mounts': ('r_land', 9), 'dunes': ('r_land', 12), 'hills': ('r_land', 13), 'camp': ('r_land', 17), 'tents': ('r_land', 19), 'thawr': ('r_thawr', 0), 'stone': ('r_light', 0), 'speed': ('r_light', 2), 'rise': ('r_light', 3), 'sky': ('above', 6, 2), 'black': None},
 'film-badr': {'today': ('b_today', 0), 'clock': ('b_today', 4), 'phone': ('b_today', 5), 'street': ('b_today', 6), 'few4': ('b_today', 7), 'city': ('b_city', 0), 'heat': ('b_city', 3), 'dawn': ('b_city', 4), 'stonewall': ('b_city', 6), 'houses': ('b_city', 7), 'palmroad': ('b_city', 9), 'grave': ('b_city', 10), 'door': ('b_city', 12),
  'camels': ('b_caravan', 0), 'few2': ('b_caravan', 2), 'steps': ('b_caravan', 4), 'road': ('b_caravan', 7), 'rider': ('b_caravan', 8), 'steps2': ('b_caravan', 9), 'cup': ('b_things', 0), 'few': ('b_things', 1), 'few3': ('b_things', 1), 'bundle': ('b_things', 2), 'staff': ('b_things', 3), 'goods': ('b_things', 4), 'saddle': ('b_things', 5), 'knot': ('b_things', 7), 'stones': ('b_things', 10), 'iron': ('b_things', 11), 'wine': ('b_things', 12), 'map': ('b_things', 13), 'dates': ('b_things', 15), 'fall': ('b_things', 18), 'rope': ('b_things', 19), 'bread': ('b_things', 20), 'purse': ('b_things', 22), 'necklace': ('b_things', 23), 'bread2': ('b_things', 28), 'knot2': ('b_things', 29), 'spears': ('b_things', 30),
  'well': ('b_plain', 0), 'fire': ('b_plain', 1), 'plain': ('b_plain', 4), 'camp': ('b_plain', 5), 'camp2': ('b_plain', 6), 'clouds': ('b_plain', 7), 'embers': ('b_plain', 8), 'rain': ('b_plain', 9), 'tree': ('b_plain', 12), 'cloak': ('b_plain', 15), 'tree2': ('b_plain', 17), 'high': ('b_plain', 18), 'line': ('b_plain', 19), 'wide': ('b_plain', 20), 'empty': ('b_plain', 21), 'dust': ('b_plain', 23), 'hawks': ('b_plain', 26), 'light': ('b_plain', 27), 'settle': ('b_plain', 28), 'after': ('b_plain', 29), 'plain2': ('b_plain', 31), 'well2': ('b_plain', 32), 'plain3': ('b_plain', 35), 'tree3': ('b_plain', 37), 'cloak2': ('b_plain', 38),
  'moon': ('above', 10), 'locked': ('r_town', 12), 'sick': ('r_rooms', 5), 'sick2': ('house', 15), 'coast': ('r_shore', 9, 8), 'sea': ('r_shore', 0, 10), 'garden': ('r_palms', 2), 'slate': ('objects', 13, 15, 16)},
 'film-decree': {'noclock': ('d_things', 0), 'walk': ('d_things', 1), 'stick': ('d_things', 2), 'sky': ('above', 0, 1, 4, 2), 'sky2': ('b_city', 7), 'sleep': ('b_city', 8, 12), 'fall': ('r_town', 14, 9, 13, 15), 'cave': ('hira', 4, 11), 'cradle': ('house', 24, 24), 'bread': ('b_things', 28), 'line': ('b_plain', 17), 'road': ('desert', 3), 'write': ('d_things', 4), 'rain': ('b_plain', 9, 11), 'cloak': ('r_rooms', 18), 'carpet': ('makkah', 7), 'cane': ('d_things', 33), 'light': ('r_rooms', 4, 4, 7, 16),
  'mosque': ('r_palms', 15, 10, 9), 'write2': ('d_things', 6, 5, 4), 'lamp': ('house', 15), 'field': ('r_palms', 1), 'room': ('r_rooms', 11, 2, 13, 9), 'mat': ('d_things', 29, 30, 31, 30, 31, 32), 'mat2': ('d_things', 32, 31), 'lamps': ('objects', 11), 'two': ('r_rooms', 0), 'quiet': ('r_town', 10), 'iron': ('b_things', 11), 'rows': ('r_palms', 16), 'satchel': ('d_things', 10, 35), 'heavy': ('hira', 8), 'doors': ('r_town', 12), 'cloth': ('d_things', 7, 36), 'gap': ('d_things', 8, 9, 9),
  'chest': ('d_things', 12, 11), 'roads': ('desert', 6), 'five': ('d_things', 13, 37), 'leaves': ('d_things', 14, 15, 14, 15), 'wash': ('d_things', 16, 38), 'wash2': ('d_things', 17), 'tree': ('r_palms', 11), 'bound': ('d_things', 43), 'hold': ('d_things', 18), 'desk': ('d_things', 20, 21, 20, 21, 20), 'ten': ('d_things', 22, 39, 40), 'mosque2': ('r_palms', 12), 'ten2': ('d_things', 23, 41), 'mud': ('d_things', 25), 'phone': ('b_today', 5, 5), 'ten3': ('d_things', 24, 42), 'today': ('b_today', 0),
  'tap': ('d_today', 0), 'page': ('d_today', 1), 'coin': ('d_things', 28), 'cab': ('d_today', 2), 'corridor': ('d_today', 3), 'window': ('d_today', 4), 'dawn': ('above', 3, 6)}}
def vsecs(v): return round(max(13., 5.5 + sum(len(e.split()) for _, e in v['ayahs']) * .36), 1)
REC = json.load(open(f'{H}/recite.json'))  # a verse stays as long as its reciter needs
def lines(f):
    """Everything that takes time, in order: (kind, text, subtitle, seconds)."""
    V = json.load(open(f'{H}/verses-long.json')); p = f'{H}/voice/{f}.json'; R = json.load(open(p)) if os.path.exists(p) else {}; out = []
    if SHORT(f):  # the short scripts are kept beat by beat; one reading of the narrator is one beat
        J = json.load(open(f'{H}/../scripts/{f}.json')); src = []
        for i, b in enumerate(J['beats']): src += [f'{x[0]} | {x[1]}' for x in b] + [''] + ([f"@verse {J['verse']['ref']}", ''] if J.get('verse', {}).get('after') == i else [])
    else: src = next(x for x in open(f'{H}/../scripts/src/{SRC[f]}.txt').read().split('=== ')[1:] if x.startswith(f + ' ')).split('\n')[1:]
    for x in src:
        x = x.strip()
        if x.startswith('@verse'): r = x.split()[1]; out.append(('verse', x, r, REC[r]['secs'] if r in REC else (vsecs(V[r]) if r in V else 22.) * (.6 if SHORT(f) else 1)))
        elif x.startswith('#'): out.append(('chapter', x[1:].strip(), '', 3.5))
        elif not x: out.append(('rest', '', '', .32 if SHORT(f) else .7))
        elif x[0] != '@' and not x.startswith('src '): e, _, a = x.partition(' | '); out.append(('line', e, a, R[e].pop(0) if R.get(e) else len(e.split()) * 60 / 138 + .35))
    while out and out[0][0] == 'rest': out.pop(0)
    while out and out[-1][0] == 'rest': out.pop()
    return out + [('rest', '', '', 1.5 if SHORT(f) else 6.)]
def plan(f):
    FADE = 10 if SHORT(f) else 24
    L = lines(f); T = [0.]
    for x in L: T.append(T[-1] + x[3])
    P = [[y.strip() for y in x.split(' | ')] for x in open(f'{H}/{f}.shots') if x.strip() and x[0] != '#']; S, i, used = [], 0, {}
    for p in P:
        j = next(j for j in range(i, len(L)) if L[j][1] and L[j][0] != 'chapter' and L[j][1].startswith(p[0])); at = T[j]
        if S and L[j - 1][0] == 'chapter' or S and L[j - 1][0] == 'rest' and j > 1 and L[j - 2][0] == 'chapter': at = T[j]  # the chapter's name stands on the last picture of the one before
        n = used[p[1]] = used.get(p[1], -1) + 1; m = SETS[f][p[1]] if p[1] in SETS[f] else print('no scene for', p[1]); S.append(dict(line=p[0], set=p[1], scene=m and m[0], shot=m and (m[1] + n if len(m) == 2 else m[1 + n]), at=0. if not S else at, **({'pos': int(p[2])} if SHORT(f) else {}))); i = j + 1
    N = round(T[-1] * FPS)
    for a, b in zip(S, S[1:] + [None]): s = max(0, round(a['at'] * FPS) - FADE // 2); e = min(N, round(b['at'] * FPS) + FADE // 2) if b else N; a['first'], a['frames'] = s, e - s
    W = [dict(kind=k, text=t, sub=s, at=round(a, 3), secs=round(d, 3), **({'starts': REC[s]['starts']} if k == 'verse' and s in REC else {})) for (k, t, s, d), a in zip(L, T) if k != 'rest']; json.dump(dict(film=f, fps=FPS, frames=N, fade=FADE, shots=S, words=W), open(f'{H}/{f}.film.json', 'w'), indent=0, ensure_ascii=False)
    for s in S:
        if s['scene']: assert os.path.exists(f"{D3}/{s['scene']}/blender.py"), s
    u = units(S); print(f'{N / FPS / 60:.1f} min, {len(S)} shots, {len(u)} pieces, {sum(x[4] for x in u)} key pictures; longest shots', sorted((round(s['frames'] / FPS), s['set'], s['line']) for s in S)[-5:])
def step(scene, n, _c={}):
    """How far apart the key pictures of a shot are: 12, or less where something moves (STEP in the scene)."""
    if scene not in _c: m = re.search(r'STEP = (\{[^}]*\})', open(f'{D3}/{scene}/blender.py').read()); _c[scene] = eval(m[1]) if m else {}
    return _c[scene].get(n, K)
def units(S):
    """Pieces of shots: about 12 key pictures each; the last key of one is the first of the next."""
    U = []
    for i, s in enumerate(S):
        if not s['scene']: continue
        n = s['frames']; st = step(s['scene'], s['shot']); k = max(1, math.ceil((n - 1) / (st * 12)))
        for q in range(k): a = q * st * 12; b = min(n - 1, a + st * 12); U.append((s['scene'], i, a, b, math.ceil((b - a) / st) + 1, q))
    return sorted(U, key=lambda x: (x[0], x[1], x[2]))
def gpu(bpy):  # NOOR_DEVICE=METAL on a Mac: its graphics chip draws and cleans the picture; the runners have none
    d = os.environ.get('NOOR_DEVICE', 'CPU')
    if d == 'CPU': return d
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = d; p.get_devices(); on = [setattr(v, 'use', v.type == d) or v.name for v in p.devices if v.type == d]; print('drawing on', on, flush=True); bpy.context.scene.cycles.denoising_use_gpu = True; return 'GPU' if on else 'CPU'
def shoot(f, shard, of, w, h, out, still=0):
    import bpy, OpenEXR, cv2
    sys.path.insert(0, D3); import between
    F = json.load(open(f'{H}/{f}.film.json')); S = F['shots']; os.makedirs(out, exist_ok=True); tmp = out + '/tmp'; os.makedirs(tmp, exist_ok=True)
    U = [(s['scene'], i, s['frames'] // 2, s['frames'] // 2, 1, 0) for i, s in enumerate(S) if s['scene']] if still else units(S); U.sort(key=lambda x: (x[0], x[1], x[2])); t = np.cumsum([x[4] for x in U]); U = [x for x, c in zip(U, t) if int((c - 1) * of / t[-1]) == shard]; scene = None; print(len(U), 'pieces', sum(x[4] for x in U), 'keys', flush=True)
    for name, i, a, b, _, q in U:
        if name != scene:
            scene = name; d = os.path.join(D3, name); sys.path.insert(0, d); sp = importlib.util.spec_from_file_location('scene_' + name, d + '/blender.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); sys.path.pop(0)
            bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; X = M.SETTINGS; r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = w, h, 100, FPS; r.engine = 'CYCLES'; r.use_persistent_data = True
            c = sc.cycles; c.device = gpu(bpy); c.samples = X['samples']; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.adaptive_min_samples = 8; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = X.get('max_bounces', 4); c.sample_clamp_indirect = X.get('clamp_indirect', 4); c.use_light_tree = True
            v = sc.view_settings; v.view_transform = 'AgX'; v.look = X['look']; v.exposure = X.get('exposure', 0); sc.view_layers[0].use_pass_z = True; t0 = time.time(); st = M.build(bpy, dict(W=w, H=h, fps=FPS, duration=M.DURATION)); print(name, 'built', round(time.time() - t0), 's', flush=True); I = r.image_settings
        n = S[i]['frames']; cams = {}
        def pose(j): M.shot(st, S[i]['shot'], j / max(1, n - 1)); bpy.context.view_layer.update(); o = sc.camera; return np.array(o.matrix_world), o.data.lens / o.data.sensor_width * w
        def key(j):
            t1 = time.time(); m, g = pose(j); bpy.ops.render.render(); R = bpy.data.images['Render Result']; p = f'{tmp}/k{j}'
            I.media_type = 'IMAGE'; I.file_format = 'PNG'; I.color_mode = 'RGB'; I.color_depth = '8'; I.compression = 15; R.save_render(p + '.png', scene=sc)
            I.media_type = 'MULTI_LAYER_IMAGE'; I.file_format = 'OPEN_EXR_MULTILAYER'; I.color_depth = '32'; I.exr_codec = 'ZIP'; R.save_render(p + '.exr', scene=sc); I.media_type = 'IMAGE'
            with OpenEXR.File(p + '.exr', separate_channels=True) as x: z = next(np.array(c.pixels) for p_ in x.parts for k, c in p_.channels.items() if 'Depth' in k or 'Depth' in p_.name())
            os.remove(p + '.exr'); np.savez(p + '.npz', z=np.minimum(z, 1e6).astype(np.float32), m=m, f=g); print(i, S[i]['set'], j, round(time.time() - t1), 's', flush=True); return p
        if still: p = key(a); os.replace(p + '.png', f'{out}/{i:03d}.png'); continue
        P = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le', '-c:v', 'libx265', '-x265-params', 'log-level=error:keyint=48', '-crf', '12', '-preset', 'fast', f'{out}/{i:03d}-{q:03d}.mkv'], stdin=subprocess.PIPE); ks = sorted(set(list(range(a, b, step(name, S[i]['shot']))) + [b])); A = between.load(key(ks[0])); last = b == n - 1
        for x, y in zip(ks, ks[1:]):
            B = between.load(key(y))
            for j in range(x, y):
                if j == x: c = A['c']
                else: m, g = pose(j); c = between.make(A, B, m, g, (j - x) / (y - x))
                P.stdin.write(np.clip(c + .5, 0, 255).astype(np.uint8).tobytes())
            A = B; [os.remove(f'{tmp}/k{x}.{e}') for e in ('png', 'npz')]
        if last: P.stdin.write(np.clip(A['c'] + .5, 0, 255).astype(np.uint8).tobytes())
        P.stdin.close(); assert P.wait() == 0
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'plan': plan(a[2])
    elif a[1] == 'shoot': shoot(a[2], int(a[3]), int(a[4]), int(a[5]), int(a[6]), os.path.abspath(a[7]), len(a) > 8)
