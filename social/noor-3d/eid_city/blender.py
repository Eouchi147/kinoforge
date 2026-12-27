"""The town of the family from a roof (the Eid film): by day, with balloons and washing in the wind ('Every people has its day of joy'), and in the evening, when one window after the other lights up (the last words). The set is decree_homes. Nobody is shown."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('dc_homes', 'decree_homes/blender.py'); E = stage.load('ed_street', 'eid_street/blender.py'); SHOTS = stage.shots('eid', 'city'); SETTINGS = B.SETTINGS; S_, mix, Z = stage.soft, stage.mix, B.Z
DAY = dict(sun=(-.70, .34), high=.62, warm=(1., .88, .70), power=6.0, sky=(.22, .46, .82), low=(.96, .88, .74), mid=(.66, .79, .90), glow=.2); EVE = dict(B.SET, sun=(-.90, .10), high=.10, power=2.6, glow=.3)
def neighbours(st, bpy, wear, C):
    """the roofs in front of ours are lived on too: washing, balloons, plants, carpets over the wall, a table"""
    from kit3d import prop; K, T, W = st['K'], st['T'], st['W']; pl, ch, tb = prop(K, 'potted_plant_01'), prop(K, 'plastic_monobloc_chair_01'), prop(K, 'round_wooden_table_01'); g = np.random.default_rng(4); D = ('dye-silkred', 'dye-saffron', 'dye-cream', 'dye-teal', 'dye-indigo', 'dye-silkwhite', 'dye-madder', 'dye-silkgreen'); R = [r for r in st['C'].near[:30] if 5 < r[1] < 60 and abs(r[0]) < 34][:12]
    for i, (x, y, w, d, h, a) in enumerate(R):
        c, q = math.cos(a), math.sin(a); at = lambda u, v, z=0.: (x + u * w / 2 * c - v * d / 2 * q, y + u * w / 2 * q + v * d / 2 * c, h + z); A, B_ = at(-.82, -.30, 2.2), at(.82, -.42 + .3 * (i % 2), 2.15); L = wear.rope(A, B_, .22, 40); T.put([wear.tube(L, .008, 'rope', 6), wear.tube([at(-.82, -.30), A], .03, 'pole', 8), wear.tube([at(.82, -.42 + .3 * (i % 2)), B_], .03, 'pole', 8)], 'line2'); k = 4
        while k < 34: n = int(g.integers(3, 6)); p0, p1 = L[k], L[min(38, k + n)]; W.add(T.hanging(p0[0], p0[1], p1[0], p1[1], min(p0[2], p1[2]) - .01, g.uniform(.7, 1.4), 2.4, .04, 90 + i * 9 + k, 1., 20, 18), D[int(g.integers(8))], (1.4, 2)); k += n + 1
        st['bal'] += E.balloons(K, T, wear, at(-.55 if i % 2 else .5, -.80, .9), 6, 40 + i, C[i % 3:] + C[:i % 3], 1.7); U, V = np.meshgrid(np.linspace(-.8, .8, 16), np.linspace(0, 1, 30)); u0 = (.05, -.35, .30)[i % 3] * w / 2; f = -d / 2; s_ = V * 1.5 - .45; Y = np.where(s_ < 0, f + .30 + 0 * s_, f - .03); Zc = h + .93 - np.abs(s_); T.put([wear.grid(np.stack([x + (u0 + U) * c - Y * q, y + (u0 + U) * q + Y * c, Zc], -1), D[(i * 3) % 8], False, (3, 3))], 'carpet')
        for m, hh, u, v, rr in ((pl, 1.2, .72, -.70, 0), (pl, .9, .60, -.76, 1), (tb, .74, -.10, -.20, 0), (ch, .84, .02, -.10, 2.), (ch, .84, -.22, -.08, 4.)):
            if m: o = K.add('rf', m, loc=at(u, v), rot=(0, 0, a + rr)); o.scale = (hh / m['size'][2],) * 3
def build(bpy, ctx):
    import wear; st = B.build(bpy, ctx); C = ('#d8432f', '#e8a92e', '#f2efe6', '#2f8f86', '#e58aa0', '#3c6fb8'); st['bal'] = E.balloons(st['K'], st['T'], wear, (-2.3, 4.35, Z + 1.0), 8, 3, C, 1.25) + E.balloons(st['K'], st['T'], wear, (3.6, 4.35, Z + 1.0), 6, 23, C[2:] + C[:2], 1.15); neighbours(st, bpy, wear, C); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, C = st['K'], st['C']; aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w)
    if n == 'day':
        if st['now'] != n: B.light(st, bpy, DAY, 0, 0, .55, (.80, .82, .84)); C.awake(); C.set(0., 0., 0.); st['lamp'].hide_render = True
        aim((-1.3, 2.5, Z + 1.85), (.1, 2.75, Z + 1.95), (6, 60, Z + 3.), (8, 60, Z + 3.5), lens=25, fs=5.6, sharp=8.)
    else:
        a = S_(u); B.light(st, bpy, B.blend(EVE, B.MOON, .15 + .55 * a), .35 * a, 40, 1.15 + .30 * a, mix((.50, .32, .30), (.12, .09, .12), a)); st['lamp'].hide_render = False; C.awake(); C.set(.10 + .42 * a, S_(u * 2.), S_(u * 1.6)); aim((1.5, 2.7, Z + 1.95), (.2, 2.3, Z + 2.25), (7, 60, Z + 5.), (7, 60, Z + 9.), k=a, lens=26, fs=0)
    st['now'] = n; st['cam'].data.clip_end = 5000; st['W'].set(t + 2); st['dv'](tt + (1. if n == 'day' else 2.))
    for e, k in st['bal']: e.rotation_euler.x = .12 * math.sin(t * 1.1 + k * .5) + .04; e.rotation_euler.y = .10 * math.sin(t * .9 + k * .4 + 1)
