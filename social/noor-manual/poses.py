"""poses.py: the postures of the prayer and of washing for the drawn person of body.py. A posture is a plain dict, so that two of them can be blended.
root, pitch, spine, neck, nod, look as in Person.pose; hands {side: (at, pole, R)}; feet {side: (ankle at, pole, heel lift in degrees, yaw)}; fingers {side: (curl, spread)}; turn"""
import copy
import numpy as np
from scipy.interpolate import PchipInterpolator
from body import *
FLOOR = -.8187; X, Y, Zz = np.eye(3)
def solid(P, h, lift, yaw=0., s=1):
    """the foot when the heel is lifted: the toes stay flat on the ground and bend at the ball"""
    return rot(Zz, yaw) @ rot(X, lift)
def put(P, S):
    H = {q: dict(at=h[0], pole=h[1], R=h[2], twist=len(h) < 4 or h[3]) for q, h in S['hands'].items()}; F, E = {}, dict(S.get('extra') or {})
    for q, h in S['feet'].items():
        at, pole, lift, yaw = h[:4]; F[q] = dict(at=at, pole=pole, R=rot(Zz, yaw) @ rot(X, lift)); flat = rot(Zz, yaw) @ rot(X, h[4] if len(h) > 4 else 0.)
        E |= {n: flat for n in P.names if n[:3] == 'toe' and n.endswith('-1.' + q)}
    return P.pose(S['root'], S['pitch'], S.get('spine', 0), S.get('neck', 0), S.get('nod', 0), H, F, {q: (c if isinstance(c, tuple) or np.ndim(c) else float(c), float(a)) for q, (c, a) in (S.get('fingers') or {}).items()}, float(S.get('turn', 0)), E, float(S.get('look', 0)))
def full(S):
    """a posture with every number written out, so that any two can be blended"""
    f = {q: (c if isinstance(c, tuple) else (c,) * 5, a) for q, (c, a) in (S.get('fingers') or {q: (12., 0.) for q in 'LR'}).items()}
    return dict(root=S['root'], pitch=S['pitch'], spine=S.get('spine', 0.), neck=S.get('neck', 0.), nod=S.get('nod', 0.), turn=S.get('turn', 0.), look=S.get('look', 0.), fingers=f, hands={q: (*h[:3], h[3] if len(h) > 3 else 1) for q, h in S['hands'].items()}, feet={q: (*h[:4], h[4] if len(h) > 4 else 0.) for q, h in S['feet'].items()})
def blend(A, B, k):
    """between two postures"""
    if isinstance(A, dict) and 'root' in A: A, B = full(A), full(B)
    if isinstance(A, dict): return {i: blend(A[i], B.get(i, A[i]), k) for i in A}
    if isinstance(A, (tuple, list)): return tuple(blend(a, b, k) for a, b in zip(A, B))
    a, b = np.asarray(A, float), np.asarray(B, float); return slerp(a, b, k) if a.shape == (3, 3) else a * (1 - k) + b * k
def flow(keys, t):
    """keys [(time, posture), ...]: soft only at the two ends, one continuous movement in between"""
    T = np.array([a for a, _ in keys]); t = float(np.clip(t, T[0], T[-1])); j = int(np.clip(np.searchsorted(T, t, 'right') - 1, 0, len(T) - 2))
    def go(v):
        if isinstance(v[0], dict): return {i: go([x[i] for x in v]) for i in v[0]}
        if isinstance(v[0], (tuple, list)): return tuple(go([x[i] for x in v]) for i in range(len(v[0])))
        a = np.array([np.asarray(x, float) for x in v])
        if a.shape[1:] == (3, 3): return slerp(a[j], a[j + 1], float(ease((t - T[j]) / (T[j + 1] - T[j]))) * .5 + .5 * (t - T[j]) / (T[j + 1] - T[j]))
        return PchipInterpolator(T, a, axis=0)(t)
    return go([full(s) if isinstance(s, dict) else s for _, s in keys])
def ankle(P, ball_y, lift, x=FEET, z=FLOOR):
    """where the ankle is when the ball of the foot stays at ball_y on the ground"""
    a, b = P.j('foot.L'), P.j('toe2-1.L'); v = b - a; r = rot(X, lift) @ np.array([0, v[1], v[2]]); g = b[2] - P.floor; return np.array([x, ball_y - r[1], z + g - r[2]])
BALL = -.135
def leg(P): return [np.linalg.norm(P.j(b) - P.j(a)) for a, b in (('upperleg01.L', 'lowerleg01.L'), ('lowerleg01.L', 'foot.L'))]
def standing(P, y=0.):
    an = P.j('foot.L')[2]; L = .9975 * sum(leg(P)); hp = P.j('upperleg01.L') - P.j('root'); sh = P.j('upperarm01.L'); r = P.j('root')
    z = an + np.sqrt(L ** 2 - (P.j('upperleg01.L')[1]) ** 2 - (P.j('upperleg01.L')[0] - FEET) ** 2) - P.j('upperleg01.L')[2]
    H = {q: (np.array([side(q) * .235, sh[1] + .02 + y, .055]), (side(q) * .35, 1, 0), palm(P, q, (side(q) * .05, -.12, -1), (-side(q), .1, 0)), 0) for q in 'LR'}
    return dict(root=(0, y, z), pitch=0., spine=0., neck=4., nod=-6., hands=H, feet={q: (np.array([side(q) * FEET, y, an]), (side(q) * .08, -1, 0), 0., side(q) * 3.) for q in 'LR'}, fingers={q: (16., 0.) for q in 'LR'}, turn=0.)
def hip(P, at, pitch):
    """the root offset that puts the hip joints at a height and a depth, for a given pitch"""
    r = P.j('root'); return np.array([0, *(np.asarray(at) - (r + rot(X, pitch) @ (P.j('upperleg01.L') - r))[1:])])
def kneel(P, lift=78., thigh=0., kx=.105):
    """shins on the ground, toes bent forward under the feet. thigh: how far the thighs lean back from upright. returns hip (y, z), feet, knee y"""
    l1, l2 = leg(P); a = ankle(P, BALL, lift, kx); kz = FLOOR + .058; ky = a[1] - np.sqrt(l2 ** 2 - (a[2] - kz) ** 2); t = np.radians(thigh); h = (ky + l1 * np.sin(t), kz + l1 * np.cos(t))
    return h, {q: (np.array([side(q) * kx, a[1], a[2]]), (0, -1, -.35), lift, 0.) for q in 'LR'}, ky
def hem(P, z=-.07):
    """where the shirt ends (rest pose); shorter when the person sits or lies, so that it never drags or gapes"""
    m = P.meshes[1]
    if not hasattr(P, 'f0'): P.f0 = m.field.copy()
    m.field = np.maximum(P.f0, (z - m.rest[:, 2]) * (np.abs(m.rest[:, 0]) < .24)).astype(f32); return P
def on_ground(P, pitch=None, spread=0., near=0.):
    """the prostration: forehead with nose, both palms, both knees, the toes of both feet; the elbows are off the ground and away from the sides. spread 1 = the forearms lie down (the mistake), near 1 = the elbows closer in"""
    h, F, ky = kneel(P, 78, 6.); d = P.meshes[0]; top = d.V[:, 2] > .70
    def S(p, hands=None):
        sp, wd = 26., 99.; hd = wd - p - sp; return dict(root=hip(P, h, p), pitch=p, spine=sp, neck=hd * .55, nod=hd * .45, hands=hands or {}, feet=F, fingers={q: (4., -7.) for q in 'LR'}, turn=0.)
    if pitch is None:
        lo, hi = 70., 125.
        for _ in range(16):
            m = (lo + hi) / 2; put(P, S(m)); z = P.shape(d)[:, 2].min(); lo, hi = (m, hi) if z > FLOOR + .004 else (lo, m)
        pitch = (lo + hi) / 2; P.gp = pitch
    put(P, S(pitch)); hd = P.joint('head'); sh = P.joint('upperarm01.L'); a = {}
    for q in 'LR':
        s = side(q); w = np.array([s * (.215 + .03 * spread), hd[1] + .10 - .20 * spread, FLOOR + .032]); po = mix((s * (.52 - .42 * near), .62, 1.1), (s * .9, .5, -1.4), spread); a[q] = (w, po, palm(P, q, (s * .02 * -1, -1, -.02), (0, 0, -1)))
    r = S(pitch, a); r['hy'] = hd[1]; g = getattr(P, 'ground', None); P.ground = None
    for _ in range(2):  # the palms lie on the ground, not in it
        put(P, r); v = P.shape(P.meshes[3]); x = v[:, 0]
        for q in 'LR': d = FLOOR + .002 - v[np.sign(x) == side(q), 2].min(); h = r['hands'][q]; r['hands'][q] = (h[0] + np.array([0, 0, d]), h[1], palm(P, q, (-side(q) * .02, -1, .015), (0, 0, -1)))
    P.ground = g; return r
def lay(P, S, back=.185, front=.03, inward=.0):
    """lays both hands on the thighs, fingers towards the knees: the height comes from the cloth under them"""
    put(P, S); v = P.shape(P.meshes[2]); up = lambda c: v[np.hypot(v[:, 0] - c[0], v[:, 1] - c[1]) < .030, 2].max()
    for q in 'LR':
        s = side(q); kn, hp = P.joint(f'lowerleg01.{q}'), P.joint(f'upperleg01.{q}'); u = unit((kn - hp) * [1, 1, 0]); a, b, m = (kn - u * d + np.array([-s * inward, 0, 0]) for d in (back, front, (back + front) / 2)); za, zb, zm = up(a), up(b), up(m); zb = max(zb, 2 * zm - za - .012); w = np.array([a[0], a[1], max(za, 2 * zm - zb - .01) + .030]); d = np.array([b[0], b[1], zb + .012]) - w; S['hands'][q] = (w, S['hands'][q][1], palm(P, q, d, (0, unit(d)[2] * .6, -1)), 1)
    return S
def sitting(P, right_up=1.):
    """between the two: on the folded left foot, the right foot upright on its toes, back straight, hands on the thighs near the knees"""
    l1, l2 = leg(P); kz = FLOOR + .085; h = (-.165, FLOOR + .245); hx = P.j('upperleg01.L')[0]; F = {}
    # right: the sole looks back, the toes are bent forward on the ground; left: laid flat under the seat, the top of the foot on the ground, its toes behind and to the right
    F['R'] = (ankle(P, BALL + .0, 66, 1) * [-.135, 1, 1], (-.10, -1, .1), 66., -4.); F['L'] = (np.array([.085, -.075, FLOOR + .060]), (.10, -1, .15), 168., 34., 168.)
    S = dict(root=hip(P, h, 0), pitch=0., spine=0., neck=6., nod=2., feet=F, fingers={q: (8., 3.) for q in 'LR'}, turn=0., hands={}); put(P, S)
    for q in 'LR':
        s = side(q); k, hp = P.joint(f'lowerleg01.{q}'), P.joint(f'upperleg01.{q}'); u = unit(k - hp); w = k - u * .175 + np.array([-s * .0, 0, .098]); S['hands'][q] = (w, (s * .42, .9, -.1), palm(P, q, u + np.array([-s * .12, 0, -.03]), (0, u[2] * .5, -1)))
    return lay(P, S)
def down(P):
    """from standing to the ground, the feet never leaving their place: [(time 0..1, posture)]"""
    A, G = standing(P), on_ground(P); h, F, ky = kneel(P, 78, 6.); l1, l2 = leg(P); hx = P.j('upperleg01.L')[0]
    def st(hy, hz, pitch, spine, lift, hands, neck=0., nod=-6., cur=14.):
        a = ankle(P, BALL, lift, FEET); return dict(root=hip(P, (hy, hz), pitch), pitch=pitch, spine=spine, neck=neck, nod=nod, hands=hands, feet={q: (np.array([side(q) * FEET, a[1], a[2]]), (side(q) * .06, -1, -.05), lift, side(q) * 1.) for q in 'LR'}, fingers={q: (cur, 1.) for q in 'LR'}, turn=0.)
    hang = lambda y, z, x=.2: {q: (np.array([side(q) * x, y, z]), (side(q) * .55, 1, .1), palm(P, q, (side(q) * .03, -.45, -1), (-side(q) * .8, .45, -.2)), 1) for q in 'LR'}
    A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}
    M1 = st(.10, FLOOR + .66, 34., 8., 22., hang(-.30, FLOOR + .62)); M2 = st(-.16, FLOOR + .47, 44., 14., 58., hang(-.52, FLOOR + .42, .2), 4., -4.)
    M3 = st(h[0] + .02, h[1] - .01, 62., 20., 78., {q: (np.array([side(q) * .21, G['hy'] + .16, FLOOR + .10]), (side(q) * .7, .8, .3), palm(P, q, (0, -1, -.35), (0, .1, -1))) for q in 'LR'}, 6., 0., 6.); M3['feet'] = F
    return [(0., A), (.30, M1), (.55, M2), (.78, M3), (1., {k: G[k] for k in A})]

def bowed(P):
    """the end of body.bow as a posture: back flat, palms on the knees, fingers apart"""
    A = standing(P); P.pose((0, .13, 0), 84.); hp = P.joint('upperleg01.L'); an = P.j('foot.L')[2]; A['root'] = np.array([0, .13, an + np.sqrt((.9975 * sum(leg(P))) ** 2 - hp[1] ** 2 - (hp[0] - FEET) ** 2) - hp[2]]); A['pitch'] = 84.; P.pose(A['root'], 84., 0, 0, 0, None, {q: dict(at=h[0], pole=h[1], R=rot((0, 0, 1), side(q) * 3)) for q, h in A['feet'].items()})
    A['hands'] = {q: (P.joint(f'lowerleg01.{q}') + np.array([side(q) * .010, -.146, .068]), (side(q), .25, .1), palm(P, q, (side(q) * .10, .13, -1), (-side(q) * .16, 1, .13)), 0) for q in 'LR'}; A['spine'], A['neck'], A['nod'] = -4., 10., -16.; A['fingers'] = {q: (6., 9.) for q in 'LR'}; return A
def raised(P, ears=0.):
    """both open hands lifted beside the shoulders (ears=1: beside the ears), palms to the front, fingers up"""
    S = standing(P); put(P, S); sh = P.joint('upperarm01.L'); S['nod'] = -4.
    S['hands'] = {q: (np.array([side(q) * (.268 - .03 * ears), sh[1] - .10, sh[2] - .085 + .165 * ears]), (side(q) * .75, .15, -1), palm(P, q, (side(q) * .06, -.02, 1), (side(q) * .05, -1, 0)), 1) for q in 'LR'}
    S['fingers'] = {q: (5., 1.) for q in 'LR'}; return S
def folded(P, z=.235):
    """the right hand over the left, both flat on the body, between navel and chest"""
    S = standing(P); y = -.158; S['nod'] = 0.
    S['hands'] = {'L': (np.array([.105, y + .012, z - .012]), (.9, .35, -.55), palm(P, 'L', (-1, -.10, .06), (0, 1, 0)), 1), 'R': (np.array([-.060, y - .036, z + .012]), (-.9, .35, -.55), palm(P, 'R', (1, .03, -.05), (.03, 1, 0)), 1)}
    S['fingers'] = {'L': (8., 0.), 'R': ((14., 10., 12., 14., 16.), 0.)}; return S
SEAT = FLOOR + .47
def chair(P, lean=0., knees=1., y=.02):
    """on a chair, well back, soles flat, knees at a right angle; lean in degrees from the hips. hands on the thighs, at the knees when he leans"""
    l1, l2 = leg(P); h = (y, SEAT + .085); ky = y - l1 * .985; F = {q: (np.array([side(q) * .115, ky + .01, FLOOR + .066]), (side(q) * .05, -1, .4), 0., side(q) * 4.) for q in 'LR'}
    S = dict(root=hip(P, h, lean), pitch=lean, spine=lean * .22, neck=4. + lean * .10, nod=-4. + lean * .05, feet=F, fingers={q: (9., 2.) for q in 'LR'}, turn=0., hands={}); put(P, S); k = cl01(lean / 24)
    for q in 'LR':
        s = side(q); kn, hp = P.joint(f'lowerleg01.{q}'), P.joint(f'upperleg01.{q}'); u = unit(kn - hp); w = kn - u * (.215 - .10 * k) + np.array([0, 0, .100]); S['hands'][q] = (w, (s * (.5 + .3 * k), .9, .15 * k), palm(P, q, u + np.array([-s * .05, 0, -.04 - .16 * k]), (0, 0, -1)))
    return lay(P, S, .205 - .07 * k, .045 - .07 * k)
def cl01(x): return float(np.clip(x, 0, 1))
