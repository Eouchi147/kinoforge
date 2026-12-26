"""People of today, seen from behind on their way to the mosque and standing in prayer: cast/now-*.npz and their cloth pictures tex/now-*.jpg, from Microsoft Rocketbox (MIT licence).
   python3 today.py <rocketbox folder> [names]"""
import math, os, sys
import numpy as np
import bake
from PIL import Image
HERE = bake.HERE; WHO = {'shirt': 'Adults/Male_Adult_14', 'kameez': 'Adults/Male_Adult_15', 'hood': 'Adults/Male_Adult_18', 'thobe': 'Adults/Male_Adult_21', 'scarf': 'Adults/Female_Adult_06', 'abaya': 'Adults/Female_Adult_10', 'girl': 'Children/Female_Child_02', 'boy': 'Children/Male_Child_01'}
MAN = ['walk/m_walk_neutral', 'walk/m_walk_slow_01', 'walk/m_walk_stroll_01', 'all_animations_max_motextr_static/m_idle_look_around_01.max']; WOMAN = ['walk/f_walk_neutral', 'walk/f_walk_slow_01', 'walk/f_walk_stroll_01', 'all_animations_max_motextr_static/f_idle_look_around_01.max']
def rot(a):
    x, y, z = a; cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z); return np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
def bones(r, ang, move=(0, 0, 0)):
    """the turn and place of every bone (n, 3, 4), parents first, as bake.skin does it but without the skin"""
    ix = {b: i for i, b in enumerate(r['bones'])}; T = np.zeros((len(ix), 4, 4))
    for i, b in enumerate(r['bones']):
        L = np.eye(4); a = ang.get(b)
        if a is not None: L[:3, :3] = rot(a); L[:3, 3] = r['head'][i] - L[:3, :3] @ r['head'][i]
        p = r['par'][i]; P = T[ix[p]] if p in ix else np.block([[np.eye(3), np.array(move, float)[:, None]], [np.zeros((1, 3)), 1]]); T[i] = P @ L
    return T[:, :3]
def refit(T, r, k):
    """a grown-up's walk for a smaller body: the same turns, the hips lower, the steps shorter"""
    ix = {b: i for i, b in enumerate(r['bones'])}; H = r['head']; out = T.copy(); hip = ix['Pelvis']
    for f in range(len(T)):
        for i, b in enumerate(r['bones']): p = r['par'][i]; at = (T[f, hip, :, :3] @ H[hip] + T[f, hip, :, 3]) * k if p not in ix else out[f, ix[p], :, :3] @ H[i] + out[f, ix[p], :, 3]; out[f, i, :, 3] = at - T[f, i, :, :3] @ H[i]
    return out
def arms(r, ang, move, want):
    """finds the turns of both arms: want[side] = (place of the wrist, where the fingers point, where the index side looks, where the elbow goes)"""
    from scipy.optimize import least_squares
    ix = {b: i for i, b in enumerate(r['bones'])}; H = r['head']
    for s, (wr, fi, si, el) in want.items():
        nm = [f'{s} UpperArm', f'{s} Forearm', f'{s} Hand']; pt = lambda T, b: T[ix[b], :, :3] @ H[ix[b]] + T[ix[b], :, 3]; un = lambda v: np.array(v, float) / np.linalg.norm(v)
        def err(q):
            a = dict(ang); a.update({n: q[3 * i:3 * i + 3] for i, n in enumerate(nm)}); T = bones(r, a, move); h = pt(T, nm[2]); return np.concatenate([(h - wr) * 14, (un(pt(T, f'{s} Finger2') - h) - un(fi)) * 1.0, (un(pt(T, f'{s} Finger1') - pt(T, f'{s} Finger4')) - un(si)) * .8, (un(pt(T, nm[1]) - pt(T, nm[0])) - un(el)) * .5, q * .04])
        k = 1 if s == 'L' else -1; best = min((least_squares(err, np.array(q0, float)) for q0 in ([0, .7 * k, 0, 0, 0, -.9 * k, 0, 0, 0], [-.6, .6 * k, 0, -.8, 0, 0, 0, 0, 0], [-1.2, .3 * k, 0, 0, 0, 0, 0, 0, 0])), key=lambda z: z.cost); ang.update({n: best.x[3 * i:3 * i + 3] for i, n in enumerate(nm)}); T = bones(r, ang, move); print('  arm', s, 'wrist off by', round(float(np.linalg.norm(pt(T, nm[2]) - wr)) * 100, 1), 'cm', round(best.cost, 2), flush=True)
    return ang
def prayer(r):
    """standing with the right hand over the left, and bowing with a flat back and the hands on the knees"""
    k = float(r['head'][r['bones'].index('Pelvis')][2]) / .9; w = float(abs(r['head'][r['bones'].index('L UpperArm')][0])) / .21; curl = {f'{s} Finger{f}{j}': (0, 0, 0) for s in 'LR' for f in range(1, 5) for j in ('',)}
    up = arms(r, {**curl, 'Spine2': (.02, 0, 0), 'Neck': (.14, 0, 0), 'Head': (.26, 0, 0)}, (0, 0, 0), {'L': ((.055 * w, -.205 * k, 1.09 * k), (-1, -.05, .06), (0, 0, 1), (.42, .10, -1)), 'R': ((-.075 * w, -.235 * k, 1.105 * k), (1, -.02, .02), (0, 0, 1), (-.42, .10, -1))})
    hip = 1.42; back = .13 * k; low = {**curl, 'Pelvis': (hip, 0, 0), 'Spine': (.06, 0, 0), 'Spine1': (.05, 0, 0), 'Neck': (-.02, 0, 0), 'Head': (.04, 0, 0), **{f'{s} Thigh': (-hip - .10, 0, 0) for s in 'LR'}, **{f'{s} Calf': (.03, 0, 0) for s in 'LR'}, **{f'{s} Foot': (.07, 0, 0) for s in 'LR'}}; T = bones(r, low, (0, back, 0)); ix = r['bones'].index; knee = {s: T[ix(f'{s} Calf'), :, :3] @ r['head'][ix(f'{s} Calf')] + T[ix(f'{s} Calf'), :, 3] for s in 'LR'}
    low = arms(r, low, (0, back, 0), {s: (knee[s] + [.01 * q, -.085 * k, .085 * k], (0, -.12, -1), (-q, 0, 0), (q * .42, -.05, -1)) for s, q in (('L', 1), ('R', -1))}); names = sorted(set(up) | set(low)); Z = np.zeros(3); mix = lambda e: ({n: np.array(up.get(n, Z)) * (1 - e) + np.array(low.get(n, Z)) * e for n in names}, (0, back * e, 0))
    n = 168; fr = []
    for f in range(n): t = f / 24; e = np.clip((t - 1.0) / 1.7, 0, 1); e = e * e * e * (e * (6 * e - 15) + 10); a, m = mix(e); a['Spine2'] = np.array(a.get('Spine2', Z)) + [.010 * math.sin(t * 1.7), 0, 0]; fr.append(bones(r, a, m))
    still = [bones(r, {**up, 'Spine2': np.array(up['Spine2']) + [.010 * math.sin(2 * math.pi * f / 96), .004 * math.sin(2 * math.pi * f / 96 + 1), 0]}) for f in range(96)]
    return {'stand': (np.array(still, np.float32), 0, 4, 1), 'bow': (np.array(fr, np.float32), 0, 7, 0)}
def make(root, n):
    p = WHO[n]; bake.AV['now'] = 'Avatars/' + p; r = bake.person_rig(root, 'now'); fem = n in ('scarf', 'abaya', 'girl'); keep = [i for i, m in enumerate(r['mi']) if 'opacity' not in r['mats'][m]]; uv = r['uv'].reshape(-1, 2); st = np.concatenate([[0], np.cumsum([len(f) for f in r['faces']])]); r['uv'] = np.concatenate([uv[st[i]:st[i + 1]] for i in keep]).reshape(-1); r['faces'] = [r['faces'][i] for i in keep]; r['mi'] = r['mi'][keep]
    for m in r['mats']:
        if 'opacity' in m: continue
        for k, q in (('', '_color'), ('-n', '_normal')): Image.open(f'{root}/Assets/Avatars/{p}/Textures/{m}{q}.jpg').convert('RGB').resize((1024, 1024), Image.LANCZOS).save(f'{HERE}/tex/now-{m}{k}.jpg', quality=88)
    r['mats'] = ['now-' + m for m in r['mats']]; M = bake.moves(root, 'now', r, WOMAN if fem else MAN)
    if n in ('girl', 'boy'): k = float(r['head'][r['bones'].index('Pelvis')][2]) / .91; M = {a: (refit(T, r, k), s * k, t, l) for a, (T, s, t, l) in M.items()}
    M.update(prayer(r)); bake.save('now-' + n, r, [], M)
if __name__ == '__main__':
    for n in sys.argv[2:] or WHO: make(sys.argv[1], n)
