"""The mountain above Makkah today (The Cave, 'That cave is still there'): people of our time climb to the rocks that lean on each other; between them only a small empty space. Below, the city as it is now, towers and all. Everybody is of today, nameless, seen from behind or from far."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('cave', 'today'); SETTINGS = {'samples': 36, 'look': 'AgX - Medium High Contrast', 'exposure': .3, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
DAY = dict(warm=(1., .80, .58), power=8.6, sky=(.16, .34, .66), low=(.90, .78, .64), mid=(.66, .66, .66)); RED = dict(warm=(1., .58, .34), power=5.4, sky=(.13, .23, .48), low=(.98, .60, .38), mid=(.56, .46, .48), glow=1.3)
LIGHT = {'mountain': dict(DAY, sun=(-.72, -.46), high=.46), 'cave': dict(DAY, sun=(.10, -.75), high=.95), 'cave2': dict(DAY, sun=(-.60, -.62), high=.62), 'dawn': dict(RED, sun=(.86, -.30), high=.13), 'people': dict(RED, sun=(.95, -.12), high=.20)}
AIR = {'dawn': dict(col=(.86, .58, .42), far=2300., most=.76), 'people': dict(col=(.90, .60, .42), far=1700., most=.80)}; EXPO = {'cave': 2.15, 'dawn': .5, 'people': .45}
def city(bpy, K, T, cast, seed=5, n=2600):
    """today's city below: white and sand-coloured blocks with rows of windows, a few tall towers in its middle"""
    g = np.random.default_rng(seed); cx, cy, _ = mount.TOWN; G = lambda x, y: float(mount.crest(x, y)); V, F, UV, P = [], [], [], []
    for i in range(16000):
        if len(P) >= n: break
        r = 40 + 460 * g.random() ** .7; a = g.uniform(0, 6.28); x, y = r * math.cos(a) * 1.4, r * math.sin(a) * .8; big = i % 4 == 0; w, d = (g.uniform(14, 28), g.uniform(12, 22)) if big else (g.uniform(8, 14), g.uniform(8, 13)); h = (g.uniform(16, 32) if big else g.uniform(7, 17)) + 46 * math.exp(-(r / 120) ** 2) * g.random()
        if i < 7: a = i * .5 + .4; x, y, w, d, h = 58 * math.cos(a), 34 * math.sin(a) - 40, 20, 20, (88, 100, 178, 104, 92, 70, 64)[i]
        elif any(abs(x - q[0]) < (w + q[2]) / 2 + 1 and abs(y - q[1]) < (d + q[3]) / 2 + 1 for q in P): continue
        P.append((x, y, w, d)); z = G(cx + x, cy + y) - 3; t = .06 * (r % 7) - .2; c, s = math.cos(t), math.sin(t); k = len(V)
        B = [(cx + x + (sx * w * c - sy * d * s) / 2, cy + y + (sx * w * s + sy * d * c) / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; V += [(*b, z) for b in B] + [(*b, z + h + 3) for b in B]
        for j in range(4): L = w if j % 2 == 0 else d; F.append((k + j, k + (j + 1) % 4, k + 4 + (j + 1) % 4, k + 4 + j)); UV += [(0, 0), (L, 0), (L, h + 3), (0, h + 3)]
        F.append((k + 4, k + 5, k + 6, k + 7)); UV += [(-9, -9)] * 4
    me = bpy.data.meshes.new('city'); me.from_pydata(V, [], F); u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.array(UV, np.float32).reshape(-1)); m = cast.Net('blocks', .8); c = m.n('TexCoord'); b = m.n('Brick' if False else 'TexBrick'); b.offset = 0; b.inputs['Scale'].default_value = 1.; b.inputs['Brick Width'].default_value = 3.4; b.inputs['Row Height'].default_value = 3.3; b.inputs['Mortar Size'].default_value = 1.05; b.inputs['Mortar Smooth'].default_value = .1; m.l(c.outputs['UV'], b.inputs['Vector'])
    w = m.ramp(m.noise(T.pos(m, 1.), .035, 2), [(.35, (.70, .54, .38)), (.50, (.86, .74, .58)), (.65, (.62, .47, .33))]); m.l(m.mul((.30, .27, .25), w, b.outputs['Fac'], 'MIX'), m.p.inputs['Base Color']); me.materials.append(m.m); o = bpy.data.objects.new('city', me); bpy.context.scene.collection.objects.link(o); return o
def cam(n, u, st):
    G = st['gt']
    if n == 'mountain': return dict(a=(-6.6, -14.2, G(-3, -8) + 1.9), b=(-5.2, -12.8, G(-3, -8) + 1.7), to=(.2, .6, 1.7), lens=34, fs=5.6, sharp=9.)
    if n == 'cave': return dict(a=(.22, -.70, .92), b=(.16, -.35, .88), to=(-.06, 1.8, .52), lens=24, fs=5.6, sharp=1.9)
    if n == 'cave2': return dict(a=(.5, -3.4, 2.4), b=(1.7, -8.6, 6.8), to=(.0, .7, .95), lens=30, fs=0)
    if n == 'dawn': return dict(a=(-3.2, -7.8, 1.15), b=(-2.4, -6.6, 1.20), to=(.1, 1.2, 1.75), lens=32, fs=5.6, sharp=7.)
    if n == 'people': return dict(a=(1.6, -1.9, 2.35), b=(1.0, -2.6, 2.25), to=(mount.TOWN[0] * .06, -40, -8.6), lens=27, fs=0)
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); hl_ = stage.load('hl', 'cave_hills/blender.py'); mo = stage.load('mo', 'alive_mouth/blender.py'); import cast, town as T; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 24; K = Kit(bpy); rock = mo.rock(T, cast, 'crestrock', 2.0, (.84, .65, .50)); O, gt = mount.top(K, prop, rock); city(bpy, K, T, cast); far = stage.hills(1500., 5200., 1.25, 6); far.location = (0, 0, -240)
    G = hl_.Grass(bpy, cast, 260, lambda q, i: ((-1) ** i * (1.2 + abs(q.normal()) * 3.4), -3.0 + q.normal() * 2.6), 8, gt); CO = [(1, 1, 1), (.80, .88, 1.), (.95, .80, .66), (.72, .80, .66), (1.1, .9, .7)]; SO = (0, 0, 0, 0.)
    def crowd(L):
        C = cast.Cast()
        for i, (who, x, y, f, mv) in enumerate(L):
            fem = who in ('scarf', 'abaya', 'girl'); go = mv == 'walk'; m = (['f_walk_slow_01', 'f_walk_neutral'] if fem else ['m_walk_slow_01', 'm_walk_neutral'])[i % 2] if go else ('f' if fem else 'm') + '_idle_look_around_01'
            C.add('now-' + who, m, (), at=(x, y, 0), face=f, go=go, phase=(i * 7) % 24 if go else i * 17 % 90, ground=gt, smooth=1, size={'boy': .84, 'girl': .82}.get(who, 1.), coat=CO[i % 5], socks=SO)
        return C
    up = crowd([('kameez', -.9, -9.6, 188, 'walk'), ('boy', -.25, -9.2, 188, 'walk'), ('scarf', -1.7, -10.6, 190, 'walk'), ('thobe', -2.6, -12.6, 193, 'walk'), ('hood', .9, -8.4, 180, 'walk'), ('abaya', .35, -5.6, 178, 'look'), ('shirt', 1.05, -5.0, 170, 'look'), ('kameez', -.55, -4.4, 182, 'look'), ('scarf', -1.25, -4.9, 190, 'look'), ('girl', -.85, -5.3, 186, 'look'), ('thobe', 1.9, -6.0, 200, 'look'), ('shirt', 3.4, -5.8, 20, 'look'), ('abaya', 4.0, -6.4, 330, 'look')])
    wait = crowd([('kameez', 1.35, -2.5, 160, 'look'), ('boy', 1.75, -3.2, 165, 'look'), ('scarf', -1.35, -2.9, 200, 'look'), ('thobe', 1.0, -4.3, 172, 'look'), ('abaya', -.75, -4.1, 184, 'look'), ('hood', -2.1, -3.6, 205, 'look'), ('shirt', 2.4, -4.0, 158, 'look'), ('girl', -1.6, -4.5, 196, 'look')])
    see = crowd([('kameez', -1.1, -6.6, 2, 'look'), ('boy', -.45, -6.9, 358, 'look'), ('scarf', .25, -6.7, 4, 'look'), ('thobe', 1.75, -7.2, 352, 'look'), ('abaya', 2.5, -7.0, 350, 'look'), ('girl', 2.95, -7.5, 356, 'look'), ('hood', -2.6, -7.4, 8, 'look'), ('shirt', -3.4, -6.9, 14, 'look')])
    C5 = cast.Cast(); [C5.add('sparrow', 'rest', (), at=(x, y, 0), face=f, ground=gt, phase=i * 9, smooth=1) for i, (x, y, f) in enumerate(((.25, -2.0, 220), (-.30, -2.6, 100), (.62, -3.1, 160)))]
    v1 = mk.Doves(9, (-14, 9, 9), (13, 5, 11), 6.5, 2.6, 1., 9); v2 = mk.Doves(12, (-9, -30, 1.5), (13, -34, 4.5), 7., 2.4, 1.2, 4)
    return dict(K=K, cv=cv, T=T, gt=gt, C={'mountain': up, 'cave2': wait, 'people': see, 'dawn': C5}, V={'mountain': v1, 'dawn': v1, 'people': v2}, G=G, cam=K.cam(30, 2.8), sky=cv.heaven(sun=(-.7, -.4), high=.4, **DAY), now=None)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['cv'].heaven(old=st['sky'], **{**DAY, 'sun': (-.7, -.4), 'high': .4, **LIGHT[n]}); T.haze(**{**dict(col=(.86, .76, .66), far=2300., most=.74, power=.9), **AIR.get(n, {})}); T.finish(); bpy.context.scene.view_settings.exposure = EXPO.get(n, .3); V = st['V'].get(n)
        for k, C in st['C'].items(): [setattr(a['o'], 'hide_render', k != n) for a in C.actors]
        for W in {id(v): v for v in st['V'].values()}.values(): [setattr(o[0], 'hide_render', W is not V) for o in W.o]
    k = S_(u) if n == 'cave2' else u; stage.aim(st['K'], st['cam'], k, **cam(n, u, st)); st['cam'].data.clip_end = 9000; st['cam'].data.clip_start = .02
    if n in st['C']: st['C'][n].set(tt + .5)
    if n in st['V']: st['V'][n](tt + .8)
    st['G'](t)
