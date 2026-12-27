"""Rain over dry land in The Night of Decree ('It came like rain, over twenty three years'): the dry ground before it, the first drops in a basin, sheep under a palm, a tent of dark goat hair with water running off its edge, the sky in the puddles afterwards; and a herd in the evening sun ('an animal that lived in the time of the Prophet'). The set is badr_rain. Nobody is shown, no light and no shape stands for anyone."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('bd_rain', 'badr_rain/blender.py'); W, G = B.W, B.G; SHOTS = stage.shots('decree', 'rain'); SETTINGS = B.SETTINGS; mix, S_ = stage.mix, stage.soft; ALIAS = {'sand': 'cloth', 'drops': 'drops', 'sheep': 'verse', 'tent': 'verse', 'after': 'dawn', 'herd': 'wind2'}
STORM = dict(sun=(.55, .60), high=.60, power=1.1, warm=(.86, .92, 1.), sky=(.10, .13, .18), low=(.40, .42, .45), mid=(.24, .27, .32), gain=1., glow=.2); GREY = dict(col=(.36, .40, .45), far=130., most=.80, power=.8)
B.LIGHT.update({'cloth': (dict(STORM, sun=(-.80, .35), high=.24, power=4.2, warm=(1., .70, .42), sky=(.075, .095, .14), low=(.62, .46, .34), mid=(.20, .21, .26)), dict(col=(.52, .42, .36), far=260., most=.80, power=.75), .95, 0), 'drops': (STORM, GREY, 1.15, 0), 'verse': (STORM, GREY, 1.10, 0), 'dawn': (dict(B.SUNUP, sun=(-.42, .90), high=.12), dict(B.AIRS, col=(1., .66, .46)), .85, 0), 'wind2': (dict(B.SUNUP, sun=(-.75, .60), high=.14, power=6.), dict(B.AIRS, far=240.), .95, 0)})
B.WET.update(cloth=0., drops=.55, wind2=0.); TENT = (9.6, -8.6)
def build(bpy, ctx):
    st = B.build(bpy, ctx); T, K = st['T'], st['K']; import cast, wear, things as I; hl = stage.load('hills_', 'cave_hills/blender.py'); x, y = st['tree']; g = np.random.default_rng(6); S = st['flock'] = {}
    c = S['sheep'] = cast.Cast()
    for k, mv, a, b, f, go, sz, ph, fur in hl.herd(9, x + 1.1, y - .1, 1.15, .7, 200, 5, 0., 60., .80): c.add(k, 'stand' if mv != 'graze' or ph % 3 else 'graze', (), at=(a, b, 0), face=150 + ph * 4, size=sz, phase=ph, ground=G, fur=fur, smooth=1)
    c = S['herd'] = cast.Cast()
    for k, mv, a, b, f, go, sz, ph, fur in hl.herd(24, -3., -9.5, 5.2, 1.7, 100, 8, .85, 10., .95): c.add(k, mv, (), at=(a, b, 0), face=f, go=go, size=sz, phase=ph, ground=G, fur=fur, smooth=1)
    # the tent: dark woven goat hair over poles, open in front; inside a mat, a folded blanket, a water skin, a bowl
    old = {o.name for o in bpy.data.objects}; a, b = TENT; z = G(a, b); U, V = np.meshgrid(np.linspace(0, 1, 70), np.linspace(0, 1, 50)); w, d = 5.2, 3.4; ridge = np.interp(V, [0, .45, 1], [1.62, 2.15, .55]); peak = .16 * np.abs(np.cos(U * math.pi * 3)) ** 3 - .10 * np.sin(U * math.pi * 3) ** 2
    P = np.stack([a - w / 2 + w * U, b - d / 2 + d * V, z + ridge + peak * np.sin(np.clip(V * 1.6, 0, 1) * math.pi / 2)], -1); st['roof'] = P; T._t['goathair'] = K.mat('goathair', '#2a2019', .95); o = T.put([wear.grid(P, 'goathair', False, (9, 5))], 'tentroof'); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .02; st['tr'] = o; Q = []
    for i in range(4):
        u = i / 3; px = a - w / 2 + w * u
        for v, h in ((0, 1.62), (.45, 2.15)): Q.append(wear.tube([(px + .02, b - d / 2 + d * v, z - .1), (px, b - d / 2 + d * v, z + h + .10)], .032, 'pole', 9))
        Q.append(wear.tube(wear.rope((px, b - d / 2, z + 1.70), (px + (u - .5) * .7, b - d / 2 - 2.1, z + .02), .03, 12), .011, 'rope', 6)); Q.append(wear.tube([(px + (u - .5) * .72, b - d / 2 - 2.0, z + .24), (px + (u - .5) * .74, b - d / 2 - 2.2, z - .15)], .022, 'pole', 7))
    bk = np.stack([a - w / 2 + w * U, b + d / 2 * .92 + .05 * np.sin(U * 40), z + .6 * V], -1); Q.append(wear.grid(bk, 'dye-wool', False, (9, 1))); mt = np.stack([a - 1.9 + 3.8 * U, b - .9 + 2.1 * V, z + .03 + .006 * np.sin(U * 90)], -1); Q.append(wear.grid(mt, 'dye-madder', False, (6, 3)))
    Q += I.folded((a + 1.2, b + .55, z + .04), .62, .46, 4, 'dye-cream', 15, 5, .05) + I.waterskin((a - 1.35, b + .5, z + .05), 30, 1.) + I.bowl((a - .1, b - .1, z + .035), .16, .085, 'turned', 3) + T.jar((a - 2.1, b + .75, z), .55, 'clay', 3, 1); T.put(Q, 'tent'); st['tent'] = [o for o in bpy.data.objects if o.name not in old]
    dm = K.mat('runoff', '#cfd8e2', .05, emit=.10); m = K.lathe('drip', [(0, -.03), (.0035, -.024), (.0025, .008), (.0007, .035), (0, .04)], dm, 8); m.hide_render = True; st['drips'] = [(K.add('drip', m.data, loc=(0, 0, -99)), g.uniform(0, 1), g.uniform(0, 1), g.uniform(.24, .5)) for _ in range(90)]; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; new = st.get('mine') != n; z = G(0, 0); x, y = st['tree']
    if new: st['now'] = None; st['mine'] = n
    B.frame(bpy, stage.alias(ctx, ALIAS), st, i, t)
    if new:
        for k, c in st['flock'].items(): [setattr(a['o'], 'hide_render', k != n) for a in c.actors]
        [setattr(o, 'hide_render', n != 'tent') for o in st['tent']]; [setattr(d[0], 'hide_render', n != 'tent') for d in st['drips']]
        if n in ('herd', 'sheep', 'tent'): [setattr(a['o'], 'hide_render', math.hypot(a['o'].location.x + 3, a['o'].location.y + 6) < 14 if n != 'tent' else a['o'].location.y < 2) for a in st['C'].actors]
        if n in ('sand', 'herd'): [setattr(o, 'hide_render', True) for o in st['pud']]
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **w); loc = None
    if n == 'sand': loc = aim((-7.4, -8.6, G(-7.4, -8.6) + .55), (-6.4, -8.8, G(-6.4, -8.8) + .75), (1.5, 6, z + 1.5), lens=26, fs=5.6, sharp=6.)
    if n == 'sheep': loc = aim((x + 2.0, y - 4.6, G(x + 2, y - 4.6) + .72), (x + 1.8, y - 4.0, G(x + 1.8, y - 4.) + .70), (x + .9, y + .4, z + .70), lens=32, fs=3.5, sharp=4.2)
    if n == 'tent': a, b = TENT; h = G(a, b); loc = aim((a - 1.7, b - 5.6, h + 1.15), (a - 1.3, b - 4.9, h + 1.10), (a + .2, b, h + 1.05), lens=28, fs=4., sharp=4.4)
    if n == 'after': loc = aim((3.0, -8.9, G(3., -8.9) + .50), (2.4, -8.5, G(2.4, -8.5) + .58), (-.6, 4., z + 1.05), lens=26, fs=8., sharp=5.)
    if n == 'herd': loc = aim((-9.4, -13.9, G(-9.4, -13.9) + .80), (-8.4, -14.1, G(-8.4, -14.1) + .85), (-1.5, -8.5, z + .75), lens=34, fs=4., sharp=6.5)
    if n in st['flock']: st['flock'][n].set(tt + .6)
    if loc and ALIAS[n] in B.RAIN: import mathutils; f = st['cam'].matrix_basis.to_quaternion() @ mathutils.Vector((0, 0, -1)); st['rain'](tt + 5, loc, tuple(p + r for p, r in zip(loc, f)), B.RAIN[ALIAS[n]])
    if n == 'tent':
        P = st['roof'].copy(); P[..., 2] += .035 * np.sin(P[..., 0] * 2.1 + t * 2.6) * np.sin(np.linspace(0, 1, P.shape[0]) * math.pi)[:, None]; me = st['tr'].data
        if len(me.vertices) == P.shape[0] * P.shape[1]: me.vertices.foreach_set('co', P.reshape(-1).astype(np.float32)); me.update()
        a, b = TENT; h = G(a, b)
        for o, r, ph, T0 in st['drips']: v = ((tt + ph * T0 * 1.6) % (T0 * 1.6)); e = P[0, int(r * 69)]; o.location = (e[0], e[1] - .01, e[2] - .03 - 4.9 * v * v) if e[2] - 4.9 * v * v > h else (0, 0, -99)
