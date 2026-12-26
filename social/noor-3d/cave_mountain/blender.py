"""The mountain above Makkah (The Cave): from its foot, on its path, and at the rocks that lean on each other near its top, with the town far below. Nobody is on it: goats, birds, wind, rolling stones and the turning sky keep it alive."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('cave', 'mountain'); SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': .25, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
PLACE = {'path': 'foot', 'wide': 'foot', 'climb': 'slope', 'climb2': 'slope', 'down': 'slope'}  # the others: the top
GOLD = dict(warm=(1., .68, .40), power=8.5, sky=(.13, .29, .60), mid=(.62, .56, .54)); MOON = dict(glow=0., warm=(.50, .66, 1.), sky=(.006, .012, .034)); DUSK = dict(warm=(1., .46, .24), power=.8, sky=(.022, .050, .14), low=(.50, .22, .13), mid=(.13, .14, .25), gain=.8, glow=.7)
LIGHT = {'path': dict(GOLD, sun=(-.80, .10), high=.26), 'wide': dict(GOLD, sun=(.85, -.05), high=.24), 'top': dict(GOLD, sun=(-.75, -.42), high=.34), 'gap': dict(GOLD, sun=(-.22, -.95), high=.34, power=9.), 'climb': dict(GOLD, sun=(-.86, -.22), high=.40, power=9.), 'climb2': dict(DUSK, sun=(-.70, .55), high=.10), 'view': dict(DUSK, sun=(.72, -.66), high=.06), 'down': dict(MOON, sun=(-.62, -.10), high=.72, power=1.15), 'stars': dict(MOON, sun=(.55, .62), high=.62, power=.35), 'nights': dict(MOON, sun=(.55, -.62), high=.62, power=.8), 'empty': dict(warm=(.70, .80, 1.), power=1.1, sun=(.5, -.5), high=.5, sky=(.10, .16, .27), low=(.42, .42, .46), mid=(.26, .31, .40), glow=.3)}
AIR = {'foot': dict(col=(.95, .72, .50), far=2700., most=.74, power=.85), 'slope': dict(col=(.90, .72, .55), far=420., most=.74, power=.85), 'top': dict(col=(.95, .72, .52), far=2300., most=.72, power=.85)}
DARK = {'climb2': dict(col=(.20, .16, .20), far=300., most=.80), 'view': dict(col=(.13, .11, .17), far=1900., most=.72), 'stars': dict(col=(.020, .026, .048), far=1900., most=.72), 'nights': dict(col=(.020, .026, .048), far=1500., most=.72), 'down': dict(col=(.007, .012, .026), far=85., most=.97), 'empty': dict(col=(.30, .32, .38), far=420., most=.86)}
SKY = {'stars': mount.milky(-97, 33, 40), 'nights': mount.milky(80, 48, 35)}; EXPO = {'climb2': 1.6, 'view': 1.25, 'stars': 1.5, 'nights': 1.3, 'down': .75, 'empty': .55}; AT = (-190., -800.)
def cam(n, u, st):
    g = st['gf']; s = lambda x, y: float(mount.steep(x, y)); G = st['gt']; x, y = AT
    if n == 'path': return dict(a=(x - 1.5, y - 8, g(x - 1.5, y - 8) + 1.05), b=(x - 1.0, y - 6.4, g(x - 1, y - 6.4) + 1.15), to=(x + 26, y + 90, g(x, y) + 15), lens=28, fs=5.6, sharp=12.)
    if n == 'wide': return dict(a=(x - 5, y - 16, g(x - 5, y - 16) + 5.4), b=(x + 1, y - 14, g(x + 1, y - 14) + 6.6), to=(-20, 0, 128.), lens=32)
    if n == 'climb': return dict(a=(-.5, -1.2, s(-.5, -1.2) + .80), b=(0, 1.6, s(0, 1.6) + 1.15), to=(1.0, 11, s(1., 11) + 1.7), lens=25, fs=4., sharp=6.)
    if n == 'climb2': return dict(a=(.9, 11.6, s(.9, 11.6) + .72), b=(.7, 13.0, s(.7, 13.) + .95), to=(-.4, 23., s(-.4, 23) + 1.5), lens=28, fs=3.2, sharp=4.5)
    if n == 'down': return dict(a=(-.2, 23., s(-.2, 23) + 1.55), b=(.5, 16.6, s(.5, 16.6) + 1.45), to=(.6, 11, s(.6, 11) + 1.5), to2=(.9, 4.5, s(.9, 4.5) + 2.6), lens=26, fs=3.2, sharp=5.)
    if n == 'top': return dict(a=(-15., -13.5, G(-6, -7) + 5.0), b=(-12.6, -12.6, G(-6, -7) + 4.4), to=(.2, 1., 2.0), lens=38, fs=0)
    if n == 'gap': return dict(a=(-.55, -5.6, 1.30), b=(-.05, -3.5, 1.32), to=(.02, 1.5, 1.10), lens=30, fs=4., sharp=(.0, .6, 1.2))
    if n == 'view': return dict(a=(.08, 1.6, 1.45), b=(-.02, .5, 1.48), to=(mount.TOWN[0] + 20, mount.TOWN[1], mount.TOWN[2] + 40), lens=36, fs=0)
    if n == 'stars': return dict(a=(-.8, -3.0, 1.35), b=(-.8, -3.1, 1.45), to=(-60, -400, -72.), to2=(-40, -320, 170.), lens=26, fs=0)
    if n == 'nights': return dict(a=(-3.6, -7.0, .55), b=(-3.0, -6.6, .62), to=(.15, 1.6, 3.3), lens=24, fs=0)
    if n == 'empty': return dict(a=(.55, -4.4, 1.35), b=(1.7, -8.6, 2.0), to=(.05, 1.0, 1.8), lens=30, fs=4., sharp=(0, .4, 1.5))
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); va = stage.load('va', 'cave_valley/blender.py'); hl_ = stage.load('hl', 'cave_hills/blender.py'); mo = stage.load('mo', 'alive_mouth/blender.py'); ns = stage.load('nightset', 'alive_night/blender.py'); import cast, town as T; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 40; K = Kit(bpy); g = np.random.default_rng(12); sets = {}; seen = set(); st = dict(K=K, cv=cv, T=T, ns=ns, now=None, F=[])
    def mine(n): sets[n] = [o for o in bpy.context.scene.collection.all_objects if o.name not in seen]; seen.update(o.name for o in sets[n])
    # the foot of the mountain
    gf = mount.foot(K, T, cast, AT, mo.rock(T, cast, 'farrock', 26., (.60, .46, .37)), va.soil(cast, T)); st['gf'] = gf; x0, y0 = AT; track = lambda y: x0 + 26 * ((y - y0) / 95) + 2.2 * math.sin((y - y0) / 15); o = bpy.data.objects['plain']; v = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); q = o.data.attributes.new('bed', 'FLOAT', 'POINT'); q.data.foreach_set('value', np.exp(-((v[:, 0] - x0 - 26 * ((v[:, 1] - y0) / 95) - 2.2 * np.sin((v[:, 1] - y0) / 15)) / (1.1 + np.abs(v[:, 1] - y0) * .012)) ** 4).astype(np.float32))
    RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09', 'namaqualand_boulder_03')) if m]; SH = [m for m in (prop(K, q) for q in ('wild_rooibos_bush', 'shrub_03')) if m]
    for i in range(1500):
        x, y = x0 + g.normal() * 38, y0 + 26 + g.normal() * 34; bush = i % 9 == 0; m = (SH if bush else RK)[i % (2 if bush else 4)]; s = (g.uniform(.5, 1.3) if bush else .05 * 22 ** (g.random() ** 2.6)) / max(m['size'])
        if abs(x - track(y)) < 1.6 and (bush or s * max(m['size']) > .12): continue
        if bush and y < y0 - 2: continue
        K.add('bush' if bush else 'stone', m, loc=(x, y, gf(x, y) - (0 if bush else s * m['size'][2] * .3)), rot=(0, 0, g.uniform(0, 6.3)) if bush else (g.uniform(-.4, .4), g.uniform(-.4, .4), g.uniform(0, 6.3))).scale = (s,) * 3
    G1 = hl_.Grass(bpy, cast, 2200, lambda q, i: (x0 + 2 + q.normal() * 15, y0 + 9 + q.normal() * 13), ground=gf); C1 = cast.Cast()
    for k, mv, x, y, f, go, sz, ph, fur in hl_.herd(15, x0 + 5.5, y0 + 15., 4.5, 4.5, 20, 31, .35, 30.): C1.add(k, mv, (), at=(x, y, 0), face=f, go=go, size=sz, phase=ph, ground=gf, fur=fur, smooth=1)
    C2 = cast.Cast(); D = ['linen', 'rust', 'wool', 'olive', 'cream', 'indigo', 'madder']
    for i in range(13): x, y = x0 - 30 + i * 4.6 + g.normal() * .4, y0 + 40 + .9 * i + g.normal() * .7; C2.add('camel', 'walk', ('halter', ['sacks', 'silk', 'jars', 'rugs'][i % 4]), at=(x, y, 0), face=98, go=True, phase=int(g.integers(24)), ground=gf, smooth=1); (i % 3 == 1) and C2.add(['man', 'elder'][i % 2], ['m_walk_neutral', 'm_walk_stroll_01'][i % 2], ('turban', 'veil'), at=(x + .3, y - 1.5, 0), face=98, go=True, phase=i * 7, ground=gf, robe=D[i % 7], head=D[(i + 3) % 7], smooth=1)
    d1 = cv.Dust(70, lambda k, t: tuple(C2.where(C2.actors[k % len(C2.actors)], t))[:3], size=(.4, 2.6), dens=.38, life=2.8, seed=3); v1 = mk.Doves(11, (x0 - 10, y0 + 24, gf(x0, y0) + 7), (x0 + 22, y0 + 34, gf(x0, y0) + 13), 7., 3.2, 1.1, 5); mine('foot')
    # the path up
    rk = mo.rock(T, cast, 'cliff', 2.3, (.84, .64, .49)); mount.slope(K, prop, rk); sz = lambda x, y: float(mount.steep(x, y)); G2 = hl_.Grass(bpy, cast, 420, lambda q, i: (lambda y: (1.2 * math.sin(y / 5) + (-1) ** i * (.75 + abs(q.normal()) * 1.8), y))(q.uniform(-2, 34)), 5, sz); C3 = cast.Cast()
    for i, (k, mv, x, y, f) in enumerate((('goat2', 'stand', 2.55, 7.6, 235), ('goat', 'graze', -2.7, 9.6, 120), ('goat2', 'walk', 2.9, 19.4, 215), ('goat', 'stand', -2.3, 18.2, 160), ('goat2', 'graze', 2.4, 20.5, 250))): C3.add(k, mv, (), at=(x, y, 0), face=f, go=False if mv != 'walk' else True, ground=sz, phase=i * 11, smooth=1)
    v2 = mk.Doves(8, (2.5, 9, sz(2, 9) + 1.6), (-9, 22, sz(0, 20) + 9), 3.2, .9, .9, 7); st['roll'] = [(K.add('rolls', RK[i % 4], loc=(0, 0, -99)), g.uniform(-.55, .55), g.uniform(17.5, 21.5), g.uniform(-.2, 5.6), g.uniform(1.7, 3.0), g.uniform(.03, .10) / max(RK[i % 4]['size'])) for i in range(34)]
    d2 = cv.Dust(26, lambda k, t: (lambda q: (q[1] + 1.2 * math.sin(q[2] / 5), q[2] - 1, sz(q[1], q[2] - 1)))(st['roll'][k % 34]), size=(.15, .9), dens=.26, life=1.8, seed=9); mine('slope')
    # near the top
    rt = mo.rock(T, cast, 'crestrock', 2.0, (.84, .65, .50)); _, gt = mount.top(K, prop, rt); st['gt'] = gt; _, st['fires'] = mount.town(bpy, K, T, cast); G3 = hl_.Grass(bpy, cast, 300, lambda q, i: ((-1) ** i * (.9 + abs(q.normal()) * 3.2), -2.2 + q.normal() * 2.2), 8, gt); C4 = cast.Cast(); C4.add('goat2', 'stand', (), at=(-5.0, -3.2, 0), face=200, ground=gt, smooth=1, phase=4); C4.add('goat', 'graze', (), at=(-7.4, -4.4, 0), face=130, ground=gt, smooth=1, phase=14)
    C5 = cast.Cast(); [C5.add('sparrow', 'rest', (), at=(x, y, 0), face=f, ground=gt, phase=i * 9, smooth=1) for i, (x, y, f) in enumerate(((.18, -1.2, 220), (-.25, -.6, 100), (.42, -2.0, 160)))]
    v3 = mk.Doves(9, (-14, 9, 9), (13, 5, 11), 6.5, 2.6, 1., 9); v4 = mk.Doves(1, (-9, 6, 8.5), (11, 3, 9.5), 8., .1, 1.1, 2); far = stage.hills(1500., 5200., 1.25, 6); far.location = (0, 0, -240); mine('top')
    st.update(sets=sets, C={'foot': (C1, C2), 'slope': (C3,), 'top': (C4, C5)}, G={'foot': G1, 'slope': G2, 'top': G3}, V={'foot': (v1,), 'slope': (v2,), 'top': (v3,)}, v4=v4, D={'foot': d1, 'slope': d2}, cam=K.cam(35, 4.), sky=cv.heaven(sun=(-.8, .5), high=.3, warm=(1., .76, .5), power=9.), C2=C2, C1=C1, C4=C4, C5=C5); return st
def hide(L, y):
    for o in L: o.hide_render = bool(y)
def sky(bpy, st, n, **k): st['sky'] = st['cv'].heaven(old=st['sky'], **{**LIGHT[n], **k}); return st['sky']['w']
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']; p = PLACE.get(n, 'top'); dark = n in ('stars', 'nights', 'down')
    if st['now'] != n:
        st['now'] = n; [hide(L, k != p) for k, L in st['sets'].items()]; w = sky(bpy, st, n); T.haze(**{**AIR[p], **DARK.get(n, {}), **(dict(power=1.) if n in DARK else {})}); T.finish(); bpy.context.scene.view_settings.exposure = EXPO.get(n, .25)
        if dark: st['ns'].night(bpy, w); st['turn'] = mount.stars(bpy, w, k={'stars': 1.0, 'nights': .9, 'down': .8}[n], rot=SKY.get(n, (4.5, 3.679, 3.561)))
        if p == 'foot': hide([a['o'] for a in st['C2'].actors], n != 'wide'); hide(st['D']['foot'].o, n != 'wide'); hide([a['o'] for a in st['C1'].actors], n != 'path')
        if p == 'slope': hide([a['o'] for a in st['C']['slope'][0].actors], n == 'down'); hide([r[0] for r in st['roll']], n != 'down'); hide(st['D']['slope'].o, n != 'down'); hide([o[0] for o in st['V']['slope'][0].o], n != 'climb')
        if p == 'top': hide([a['o'] for a in st['C4'].actors], n != 'top'); hide([a['o'] for a in st['C5'].actors], n != 'gap'); hide([o[0] for o in st['V']['top'][0].o], n != 'top'); hide([o[0] for o in st['v4'].o], n != 'empty')
    if n == 'nights':  # one night, then many: the stars turn, days pass over the rocks
        k = max(0., u - .34) / .66; ph = k * 3.; d = math.sin(math.pi * 2 * ph - math.pi / 2) * .5 + .5 if k > 0 else 0; a = math.pi * (1 - (ph * 1.0 - .0) % 1); w = sky(bpy, st, n, sun=(math.cos(a), -.55), high=.25 + .6 * math.sin(a), warm=mix((.50, .66, 1.), (1., .70, .44), d), power=.8 + 5.5 * d, sky=mix((.006, .012, .034), (.13, .29, .60), d), low=mix((.02, .03, .05), (.9, .62, .40), d), mid=mix((.012, .02, .045), (.60, .56, .54), d), glow=1.6 * d); bpy.context.scene.view_settings.exposure = 1.3 - 1.0 * d
        if d < .5: st['ns'].night(bpy, w); mount.stars(bpy, w, k=.9 * (1 - 2 * d)).inputs['Rotation'].default_value = mount.milky(80, 48, 35, 8 * u + 130 * k)
    elif n == 'stars': st['turn'].inputs['Rotation'].default_value = mount.milky(-97, 33, 40, .8 * u)
    c = cam(n, S_(u) if n in ('stars', 'gap', 'empty') else u, st); loc = stage.aim(st['K'], st['cam'], S_(u) if n in ('stars', 'gap', 'empty') else u, **c); cm = st['cam']; cm.data.clip_end = 9000
    if n == 'down': f = tt * 2 * math.pi * 1.55; cm.location.z += .045 * abs(math.sin(f)) + .012 * math.sin(f * 2.7); cm.location.x += .035 * math.sin(f * .5); cm.rotation_euler.z += .012 * math.sin(f * .5 + 1) + .005 * math.sin(f * 1.9); cm.rotation_euler.x += .010 * math.sin(f + .6)
    [C.set(tt + 1.) for C in st['C'][p]]; st['G'][p](t); [v(tt + (.4 if n == 'climb' else 0)) for v in st['V'][p]]
    if n == 'empty': st['v4'](tt)
    if p in st['D'] and n in ('wide', 'down'): st['D'][p](tt + 5, tuple(cm.location))
    for k, f in enumerate(st['fires']): f.data.energy = 16000 * (1 + .12 * math.sin(t * 9 + k * 2) + .08 * math.sin(t * 17 + k))
    if n == 'down':
        for o, x, y, t0, v, s in st['roll']: a = tt - t0; y_ = y - (max(0, a) * v + .25 * max(0, a) ** 2); x_ = x + 1.2 * math.sin(y_ / 5); o.scale = (s,) * 3; o.location = (x_, y_, float(mount.steep(x_, y_)) + .02 + .16 * abs(math.sin(a * 6.5 + x * 9)) * (a > 0)); o.rotation_euler = (-a * 9 if a > 0 else 0, x * 5, x * 9)
