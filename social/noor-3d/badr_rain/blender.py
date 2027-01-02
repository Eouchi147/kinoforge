"""The night before (The Wells of Badr): the camp sleeps, rain comes, the sand grows dark and hard, wind in the palms, clouds that open over the stars, first light on wet ground.
Nobody is shown. Under the lines about the one who prays there are only many palms, stars, water and mountains: no light, no cloth, no lone tree and no animal that stands awake."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
W = stage.load('b_wells', 'badr_wells/blender.py'); B = W.B; SHOTS = stage.shots('badr', 'rain'); SETTINGS = dict(B.SETTINGS, samples=36); mix, S_ = stage.mix, stage.soft; G = B.ground
MOON = dict(sun=(-.62, .74), high=.55, power=1.05, warm=(.50, .66, 1.), sky=(.006, .012, .034), low=(.022, .030, .052), mid=(.013, .021, .044), gain=1., glow=0.); WETM = dict(MOON, sun=(-.30, .92), high=.42, power=.42)
FIRST = dict(sun=(.30, .95), high=.012, power=.35, warm=(1., .50, .30), sky=(.030, .062, .17), low=(.80, .40, .24), mid=(.20, .17, .27), gain=.8, glow=.35); SUNUP = dict(sun=(.30, .95), high=.085, power=5., warm=(1., .52, .28), sky=(.085, .17, .40), low=(1., .58, .34), mid=(.52, .44, .50), glow=1.2)
AIRN = dict(col=(.045, .065, .115), far=360., most=.66, power=.30); AIRR = dict(col=(.060, .085, .14), far=95., most=.74, power=.36); AIRF = dict(col=(.30, .22, .24), far=420., most=.72, power=.35); AIRS = dict(col=(1., .60, .38), far=360., most=.80, power=.80)
LIGHT = {'asleep': (MOON, AIRN, 1.75, 26), 'drops': (WETM, AIRR, 2.7, 0), 'sand': (dict(WETM, power=.30), AIRR, 1.9, 0), 'verse': (WETM, AIRR, 1.85, 0), 'trees': (dict(MOON, sun=(.90, -.25), high=.55, power=1.5), AIRN, 1.75, 0), 'grass': (dict(WETM, power=.8), AIRN, 1.8, 0), 'sky': (dict(MOON, sun=(.55, .60), high=.95, power=5.), AIRN, 1.6, 0), 'wind': (dict(MOON, sun=(.72, -.60), high=.62, power=1.1), AIRN, 1.75, 0), 'cloth': (FIRST, AIRF, 1.75, 0), 'dawn': (SUNUP, AIRS, .40, 0), 'wind2': (SUNUP, AIRS, .45, 0)}
RAIN = {'drops': .9, 'sand': 1., 'verse': .85}; WET = {'asleep': 0., 'drops': .5, 'sand': .8}
def build(bpy, ctx):
    st = W.build(bpy, ctx); K, T = st['K'], st['T']; import cast, rain; cl = stage.load('r_sky', 'road_sky/blender.py').clouds; bpy.context.scene.cycles.transparent_max_bounces = 96; land = next(o for o in bpy.data.objects if o.name.startswith('land')); st['wet'] = rain.wet(land.data.materials[0], .42, .72); st['rain'] = rain.Rain(3000, strength=.075, ground=G); z = G(0, 0)
    wm = next(m for m in bpy.data.materials if m.name.startswith('water')); st['rings'] = rain.Rings((*B.BASIN, z + .272), 1.70, 1.11, wm); x = cast.Net('puddle', .05); x.p.inputs['Base Color'].default_value = (.012, .014, .016, 1); x.p.inputs['IOR'].default_value = 1.33; n = x.n('TexNoise', noise_dimensions='4D'); n.inputs['Scale'].default_value = 3.; x.l(T.pos(x, 1.), n.inputs['Vector']); st['pw'] = n.inputs['W']; x.l(x.bump(n.outputs[0], .004, .4), x.p.inputs['Normal']); st['pud'] = []
    for a, b, s, k in ((1.2, -5.2, 3.2, 26), (-5.5, 3.2, 3.4, 22), (-2.6, -2.9, 2.2, 24), (2.8, 13.5, 4., 20), (-6., 11., 4., 18), (7., -2., 5., 22)):  # water stands in the hollows of the ground
        X, Y = np.meshgrid(np.linspace(a - s, a + s, 60), np.linspace(b - s, b + s, 60)); lv = float(np.percentile(B._g(X, Y), k)); r = np.hypot(X - a, Y - b) / s; st['pud'].append(K.grid('puddle', X, Y, lv - .25 * np.clip(r - .72, 0, 1), x.m))
    st['cl'] = cl(bpy, 'rainclouds', 900., 1300., 560., .47, .012, 7); st['cl'][0].hide_render = True; g = np.random.default_rng(4); Gr = stage.load('hills_', 'cave_hills/blender.py').Grass; TREE = st['tree'] = (-5.2, 6.5)
    st['gr'] = Gr(bpy, cast, 260, lambda q, i: (lambda a, r: (TREE[0] + r * math.cos(a), TREE[1] + r * math.sin(a)))(q.uniform(0, 6.28), .45 + abs(q.normal()) * 1.5), 5, G); T.finish(); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; z = G(0, 0); x, y = st['tree']
    if st['now'] != n:
        st['now'] = n; W.sky(bpy, st, n, LIGHT); LIGHT[n][3] == 0 and [setattr(o[0], 'hide_render', True) for f in st['fires'] for o in getattr(f, 't', []) if hasattr(o[0], 'hide_render')]; fire = LIGHT[n][3] > 0
        for o in bpy.data.objects:
            k = o.name.split('.')[0]
            if k in ('tongue', 'fire', 'smoke') or k.startswith('smoke'): o.hide_render = not fire
        st['wet'](WET.get(n, 1.)); st['rain'].hide(n not in RAIN); st['rings'].o.hide_render = n not in ('drops', 'verse'); [setattr(o, 'hide_render', n in ('asleep', 'drops', 'sand', 'cloth', 'dawn')) for o in st['pud']]; [setattr(a['o'], 'hide_render', n in ('sky', 'grass') or (n in ('trees', 'wind', 'cloth', 'dawn') and '-stand' in a['q']['me'].name)) for a in st['C'].actors]; [setattr(o, 'hide_render', n in ('trees', 'grass', 'wind', 'cloth', 'dawn')) for o in bpy.data.objects if o.name.startswith(('thatch', 'posts'))]; st['cl'][0].hide_render = n != 'sky'
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **w); st['cam'].data.clip_end = 20000
    if n == 'asleep': loc = aim((-3.6, 5.2, z + .95), (-2.6, 5.0, z + 1.0), (-1.0, 14, z + .75), (1.5, 14, z + .75), lens=30, fs=4., sharp=6.)
    if n == 'drops': loc = aim((-1.55, -1.75, z + .74), (-1.45, -1.66, z + .72), (.35, .55, z + .27), lens=42, fs=2.8, sharp=(.0, .0, z + .27))
    if n == 'sand': loc = aim((1.6, -6.2, G(1.6, -6.2) + .24), (1.5, -6.0, G(1.5, -6.) + .24), (1.0, -3.4, G(1., -3.4) + .10), lens=42, fs=9., sharp=1.8)
    if n == 'verse': loc = aim((-.9, -4.6, z + 1.05), (-.6, -3.5, z + 1.08), (.9, 7., z + 1.55), lens=28, fs=5.6, sharp=5.5)
    if n == 'trees': loc = aim((-10.5, -11., z + 1.5), (-9.9, -10.6, z + 1.6), (5., 24., z + 6.2), (5., 24., z + 6.8), lens=24, fs=5.6, sharp=20.)
    if n == 'grass': loc = aim((13., -6., z + 1.6), (13.6, -5.5, z + 1.7), (113., 74., z + 24.), (113., 74., z + 27.), lens=34, fs=0)  # stars over the mountains
    if n == 'sky': loc = aim((x + 3.4, y - 3., z + 1.2), (x + 3.4, y - 3., z + 1.2), (x + 7., y + 7., z + 9.5), (x + 8., y + 7., z + 10.5), lens=20, fs=0)
    if n == 'wind': loc = aim((8.4, -8.6, z + 3.4), (8.0, -8.2, z + 3.6), (-2.2, 6., z + 2.7), lens=27, fs=5.6, sharp=11.)
    if n == 'cloth': loc = aim((-10.5, -10., z + 1.7), (-10., -9.6, z + 1.8), (8., 40., z + 8.), (8., 40., z + 8.6), lens=30, fs=0)  # the palms and the mountains at first light; no water here: a bright puddle looked like a cloth on the ground
    if n == 'dawn': loc = aim((-6.8, -6.4, z + 1.0), (-5.6, -6.2, z + 1.25), (4.6, 7.4, z + 1.9), lens=26, fs=5.6, sharp=7.)
    if n == 'wind2': loc = aim((x - 2.4, y - 2.4, z + 4.6), (x - 2.2, y - 2.4, z + 4.7), (x + .2, y + .3, z + 6.9), lens=32, fs=4., sharp=3.2)
    W.alive(st, t, loc); st['gr'](t * 1.4); st['pw'].default_value = t * .7
    if n in RAIN: c = st['cam']; import mathutils; f = c.matrix_basis.to_quaternion() @ mathutils.Vector((0, 0, -1)); st['rain'](tt + 5, loc, tuple(a + b for a, b in zip(loc, f)), RAIN[n] * (min(1., .35 + tt / 2.) if n == 'drops' else 1.))
    if n in ('drops', 'verse'): st['rings'](tt + 3, .6 if n == 'drops' else 1.)
    if n == 'sky': st['cl'][1].default_value[0] = 7 * 3.7 + .030 * tt + .2
