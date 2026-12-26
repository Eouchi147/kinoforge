"""The small hill beside the house of stone (The Cave, 'And he calls out to everyone'): the people of Makkah come, stand, listen, and walk away. Who stands on the hill is never shown, no shadow and no light stands for him: the picture is always among the people, behind them, or looks down on them. They are nameless, from behind or with the cloth across the face."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('cave', 'hill'); SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .3, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft; TV = ('turban', 'veil')
D_ = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'teal', 'olive', 'madder', 'indigo', 'saffron', 'brown']; HC, HR, HH = (35., -1.), 15., 7.2
MORN = dict(sun=(.30, -.92), high=.34, warm=(1., .74, .48), power=8.8); LATE = dict(sun=(-.55, -.80), high=.40, warm=(1., .76, .52), power=8.6)
LIGHT = {'rise': dict(MORN, high=.26), 'leave': LATE, 'empty': LATE, 'turn': dict(MORN, sun=(.62, -.75), high=.42), 'sky': dict(MORN, sun=(-.70, .55), high=.40)}; AIR = dict(col=(.93, .71, .49), far=420., most=.78, power=.95)
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); mo = stage.load('mo', 'alive_mouth/blender.py'); hls = stage.load('hl', 'cave_hills/blender.py'); import cast, town as T, wear, stonehouse as SH; from kit3d import noise, prop; bpy.context.scene.cycles.transparent_max_bounces = 48
    m = mk.City(near=(14, -20, 40), stone=False); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('hills') or o.type == 'LIGHT']; hl = stage.hills(150., 1300., .66); G = m.ground; g = np.random.default_rng(7); SH.stone(); T.put(SH.blocks(4.6), 'stonehouse', (0, 0, G(0, 0) - .06))
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):  # room for the hill and for the people in front of it
        if o.type != 'MESH' or o.name.startswith(('street', 'hills', 'stonehouse')) or len(o.data.vertices) == 0: continue
        n = len(o.data.vertices); v = np.zeros(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); c = o.matrix_world @ __import__('mathutils').Vector(((v.min(0) + v.max(0)) / 2).tolist())
        if math.hypot(c.x - HC[0], c.y - HC[1]) < 23 or (10 < c.x < 30 and -17 < c.y < 15): o.hide_render = True
    for a in m.C.actors:
        x, y = a['at'][:2]; bad = math.hypot(x - HC[0], y - HC[1]) < 22 or (9 < x < 30 and -18 < y < 16) or a['at'][2] > 1.5
        if bad: a['o'].hide_render = True; a['dead'] = 1
    def hill(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot((x - HC[0]) * 1.0, (y - HC[1]) * .82) + 2.2 * T.nz(x * .12, y * .12, 5); k = np.clip(1 - r / HR, 0, 1); f = k ** 1.15 * (1.25 - .25 * k); z = HH * f; led = z * .8 + 1.6 * T.nz(x * .1, y * .1, 8); s = np.clip(k * 5, 0, 1); return z + s * (.55 * (np.abs((led % 1) - .5) - .25) + 1.0 * (noise(x * .34, y * .34, 6, 8, .60, ridge=True) - .4) + .42 * (noise(x * 1.1, y * 1.1, 9, 6, .55, ridge=True) - .4))
    a = np.linspace(-19, 19, 620); X, Y = np.meshgrid(HC[0] + a, HC[1] + a); GG = .5 * T.nz(X * .02, Y * .02, 8) + .10 * T.nz(X * .2, Y * .2, 9); r_ = np.hypot(X - HC[0], (Y - HC[1]) * .82); rk = mo.rock(T, cast, 'safa', 2.2, (.82, .64, .50)); m.K.grid('hill', X, Y, GG + hill(X, Y) - .5 * np.clip((r_ - HR + 2) / 2.4, 0, 1), rk); top = lambda x, y: G(x, y) + float(hill(x, y)); B = [q for q in (prop(m.K, n) for n in ('namaqualand_boulder_03', 'namaqualand_boulder_04', 'namaqualand_boulder_06', 'boulder_01', 'namaqualand_boulder_02')) if q]
    for i in range(1000):
        an = g.uniform(0, 6.28); r = HR * 1.2 * math.sqrt(g.random()); x, y = HC[0] + r * math.cos(an), HC[1] + r * math.sin(an); s = .20 * 14 ** (g.random() ** 1.7); q = B[i % len(B)]; q.materials.clear(); q.materials.append(rk); m.K.add('boulder', q, loc=(x, y, top(x, y) - s * .20), rot=(g.uniform(-.5, .5), g.uniform(-.5, .5), g.uniform(0, 6.3))).scale = (s / max(q['size']),) * 3
    gr = hls.Grass(bpy, cast, 260, lambda q, i: (lambda an, r: (HC[0] + r * math.cos(an), HC[1] + r * math.sin(an)))(q.uniform(1.6, 5.2), HR * q.uniform(.35, 1.1)), 4, top)
    # three crowds: those who come, those who listen, those who leave
    def spots(n, x0, x1, y0, y1, gap, seed):
        q = np.random.default_rng(seed); P = []
        for _ in range(30000):
            if len(P) >= n: break
            p = (q.uniform(x0, x1), q.uniform(y0, y1))
            if all(math.hypot(p[0] - z[0], p[1] - z[1]) > gap for z in P) and math.hypot(p[0] - HC[0], (p[1] - HC[1]) * .82) > HR + .4: P.append(p)
        return P
    CO, LI, LE = cast.Cast(), cast.Cast(), cast.Cast()
    for i, (x, y) in enumerate(spots(64, 8.5, 22, -15, 13, 1.15, 1) + spots(26, -4, 8, -17, -8, 1.3, 2) + spots(22, -4, 8, 8, 16, 1.3, 3)):  # they come out of the lanes, all toward the hill
        f = 90 + math.degrees(math.atan2((HC[1] - y) * .6, HC[0] - x)); wm = i % 9 == 5; k = i % 2; CO.add('woman' if wm else ['man', 'elder'][k], ['f_walk_neutral'][0] if wm else [('m_walk_neutral', 'm_walk_slow_01'), ('m_walk_stroll_01', 'm_walk_neutral_02')][k][i // 2 % 2], () if wm else TV, at=(x - 2.2, y, 0), face=f + g.normal() * 5, go=True, phase=[0, 7, 13, 19][int(g.integers(4))], ground=G, smooth=1 if x > 14 else 0, cloak=not wm and i % 4 == 0, robe=D_[int(g.integers(12))], head=D_[int(g.integers(12))], mantle=D_[int(g.integers(12))], mantles=float(i % 2), robes=float(i % 3 == 0))
    L = spots(74, 11, 20.5, -11, 10, .92, 5)
    for i, (x, y) in enumerate(L):
        f = 90 + math.degrees(math.atan2((HC[1] - y) * .5, HC[0] - x)); wm = False; k = i % 2; mv = 'f_gestic_talk_neutral_01' if wm else ['m_gestic_listen_neutral_01', 'm_idle_look_around_01', 'm_gestic_listen_neutral_01', 'm_gestic_talk_neutral_01'][i % 4]; LI.add('woman' if wm else ['man', 'elder'][k], mv, () if wm else TV, at=(x, y, 0), face=f + g.normal() * 7, phase=[0, 31, 67][int(g.integers(3))], ground=G, smooth=1, robe=D_[int(g.integers(12))], head=D_[int(g.integers(12))], robes=float(i % 3 == 0))
    ST = cast.Cast()  # the moment it breaks: heads turn to each other, arms go up
    for i, (x, y) in enumerate(L): f = 90 + (g.uniform(60, 150) * (-1) ** i if i % 5 < 3 else g.normal() * 14); k = i % 2; ST.add(['man', 'elder'][k], ['m_gestic_talk_neutral_01', 'm_gestic_presentation_right_01', 'm_gestic_talk_relaxed_01', 'm_idle_look_around_01'][i % 4], TV, at=(x, y, 0), face=f, phase=[0, 31, 67][int(g.integers(3))], ground=G, smooth=1, robe=LI.actors[i].get('robe_', D_[(i * 5 + 1) % 12]), head=D_[(i * 7 + 3) % 12], robes=float(i % 3 == 0))
    for i, (x, y) in enumerate(spots(84, 7.5, 21.0, -11, 10, .98, 6)): f = 270 + (y * 1.5) + g.normal() * 9; wm = i % 11 == 7; k = i % 2; LE.add('woman' if wm else ['man', 'elder'][k], 'f_walk_neutral' if wm else [('m_walk_neutral', 'm_walk_slow_01'), ('m_walk_stroll_01', 'm_walk_neutral_02')][k][i // 2 % 2], () if wm else TV, at=(x, y, 0), face=f, go=True, phase=[0, 7, 13, 19][int(g.integers(4))], ground=G, smooth=1 if x > 13 else 0, cloak=not wm and i % 4 == 0, robe=D_[int(g.integers(12))], head=D_[int(g.integers(12))], mantle=D_[int(g.integers(12))], mantles=float(i % 2), robes=float(i % 3 == 0))
    feet = lambda C: (lambda k, t: tuple(C.where(C.actors[k % len(C.actors)], t))[:3]); st = dict(m=m, K=m.K, cv=cv, T=T, G=G, top=top, hl=hl, gr=gr, C=dict(come=CO, listen=LI, stir=ST, leave=LE), now=None, cam=m.K.cam(35, 4.), sky=cv.heaven(**MORN)); st['D'] = {'come': cv.Dust(90, feet(CO), size=(.25, 1.9), dens=.32, life=2.6, seed=2), 'leave': cv.Dust(110, feet(LE), size=(.25, 2.1), dens=.36, life=2.8, seed=3), 'empty': cv.Dust(50, lambda k, t: (13 + 9 * math.sin(k * 12.9) * .5 + 3, 14 * math.sin(k * 7.7), G(15, 0) + .05), size=(.5, 3.), dens=.24, life=3.4, wind=(-1.2, .5), seed=5)}
    st['dv'] = {'rise': mk.Doves(12, (18, -12, 6.), (40, 14, 13.5), 5.5, 2.4, 1.1, 4), 'sky': mk.Doves(16, (6, 8, 11.), (30, 22, 19.), 8., 3.2, 1.2, 6), 'empty': mk.Doves(3, (14, 1, .4), (24, 8, 5.), 3., .6, .9, 8)}; T.haze(**AIR); T.finish(); return st
WHO = {'come': 'come', 'crowd': 'listen', 'answer': 'listen', 'sky': 'listen', 'turn': 'stir', 'leave': 'leave'}
def cam(n, u, st):
    G, top = st['G'], st['top']; z = G(15, 0)
    if n == 'rise': return dict(a=(14.5, -20.5, z + 1.5), b=(15.4, -19.0, z + 1.7), to=(5.5, 0, z + 2.6), to2=(30.5, -1.5, z + 1.9), lens=26, fs=5.6, sharp=16.)
    if n == 'come': x, y = 28.5, -4.5; return dict(a=(x + .9, y, top(x, y) + 2.0), b=(x, y + .5, top(x, y) + 2.4), to=(9., -1., z + .6), lens=29)
    if n == 'crowd': return dict(a=(9.0, -12.6, z + 2.75), b=(9.8, -11.6, z + 3.05), to=(17.8, 6., z + 1.9), lens=36, fs=4., sharp=8., sharp2=70.)
    if n == 'answer': return dict(a=(11.0, -5.9, z + 1.72), b=(11.5, -5.5, z + 1.70), to=(16.2, -1.0, z + 1.52), lens=42, fs=2.8, sharp=3.4)
    if n == 'sky': return dict(a=(12.0, -10.8, z + 1.45), b=(12.2, -10.4, z + 1.50), to=(16., 4., z + 1.7), to2=(16.5, 4., z + 12.5), lens=28, fs=5.6, sharp=8.)
    if n == 'turn': return dict(a=(10.4, 4.6, z + 1.74), b=(11.2, 3.9, z + 1.70), to=(16., -1.4, z + 1.45), lens=36, fs=2.8, sharp=3.6)
    if n == 'leave': x, y = 25.5, 3.4; return dict(a=(x, y, top(x, y) + 3.1), b=(x + 1.2, y + .2, top(x, y) + 3.7), to=(9., -.8, z + .7), lens=31)
    if n == 'empty': return dict(a=(22.2, -8.2, z + .72), b=(21.8, -8.6, z + .80), to=(12.5, 1.5, z + .7), lens=30, fs=4., sharp=6.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['cv'].heaven(old=st['sky'], **{**MORN, **LIGHT.get(n, {})}); st['hl'].visible_shadow = False; bpy.context.scene.view_settings.exposure = {'sky': .25, 'come': .25}.get(n, .3); who = WHO.get(n)
        for k, C in st['C'].items(): [setattr(a['o'], 'hide_render', k != who) for a in C.actors]
        for k, D in st['D'].items(): [setattr(o, 'hide_render', k != (n if n == 'empty' else who)) for o in D.o]
        for k, V in st['dv'].items(): [setattr(o[0], 'hide_render', k != n) for o in V.o]
    loc = stage.aim(st['K'], st['cam'], S_(u) if n in ('sky', 'rise') else u, **cam(n, S_(u) if n in ('sky', 'rise') else u, st)); st['cam'].data.clip_end = 5000; k = tt + (0 if n != 'leave' else .2); st['m'].set(t + 1.5, loc); st['gr'](t)
    if n in WHO: st['C'][WHO[n]].set(k + ({'answer': 6., 'sky': 11.}.get(n, 0.)))
    if st.get('near') != n:  # only the people close to the camera are drawn with rounded cloth: the others share their meshes
        st['near'] = n; bpy.context.view_layer.update()
        for C in [*st['C'].values(), st['m'].C]:
            for a in C.actors: [setattr(z, 'show_render', math.dist(a['o'].location[:2], loc[:2]) < 6.5) for z in a['o'].modifiers]
    for D in st['D'].values(): D(tt + 6, loc)
    for V in st['dv'].values(): V(tt + .6)
