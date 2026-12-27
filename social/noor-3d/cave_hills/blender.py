"""The stony hills outside Makkah with sheep and goats on thin grass (The Cave, 'He looks after other people's sheep'; 'By the morning brightness'). The shepherd is never shown, not even as a shadow or a stick: only the animals, the wind and the light."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('cave', 'hills'); SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .25, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
GOLD = dict(warm=(1., .70, .42), power=8.5); DAY = dict(warm=(1., .84, .64), power=9., low=(.88, .76, .60), mid=(.66, .72, .78)); BLUE = dict(warm=(1., .52, .28), power=.9, sky=(.035, .075, .19), low=(.62, .34, .24), mid=(.20, .22, .34), gain=.75, glow=.8)
LIGHT = {'lamb': dict(BLUE, sun=(-.55, .85), high=.10), 'flock': dict(GOLD, sun=(.62, .80), high=.30), 'walk': dict(GOLD, sun=(-.62, .78), high=.36), 'rest': dict(DAY, sun=(-.80, .30), high=.62), 'last': dict(GOLD, sun=(.40, .92), high=.26), 'days': dict(DAY, sun=(-.8, .3), high=.5), 'before': dict(BLUE, sun=(.30, .95), high=.045), 'morning': dict(GOLD, sun=(.30, .95), high=.16, power=7.), 'valley': dict(DAY, sun=(-.62, -.40), high=.86)}
AIRS = {'lamb': dict(col=(.44, .32, .32), far=700., most=.74), 'before': dict(col=(.42, .32, .34), far=460., most=.84), 'morning': dict(col=(1., .72, .46), far=640., most=.82, power=.9), 'valley': dict(col=(.86, .74, .60), far=700., most=.70)}; AIR = dict(col=(.95, .74, .50), far=900., most=.72, power=.90); EXPO = {'lamb': 1.35, 'before': 1.2, 'morning': .15, 'valley': .75, 'last': .3}
def _g(x, y):
    import town as T
    x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot(x, y - 10); z = 1.5 * T.nz(x * .030 + 2, y * .030, 3) + .34 * T.nz(x * .11, y * .11 + 4, 4) + .06 * T.nz(x * .6, y * .6, 5); far = np.clip((r - 34) / 70, 0, 1); z = z + far * far * 9 * (T.nz(x * .014, y * .014 + 7, 9) + .55)
    gx = np.clip((np.abs(x - 160 - 3.5 * np.sin(y / 13)) - 3.1) / 6., 0, 1); w = np.exp(-((x - 160) / 60.) ** 6); return z * (1 - w) + w * (gx * .6 + .03 * y + .10 * T.nz(x * .5, y * .5, 14))  # beside the hills, a narrow gorge
def ground(x, y): return float(_g(x, y))
class Grass:
    """thin dry grass in tufts, moving in the wind"""
    def __init__(s, bpy, cast, n, where, seed=1, ground=None, cols=None, high=1.):
        ground = ground or globals()['ground']
        g = np.random.default_rng(seed); s.M = []; s.O = []
        for j, (c0, c1) in enumerate(cols or (((.42, .33, .15), (.62, .50, .26)), ((.26, .27, .10), (.52, .45, .21)), ((.50, .38, .18), (.70, .56, .30)), ((.20, .23, .085), (.44, .42, .18)), ((.44, .34, .16), (.60, .50, .27)))):
            x = cast.Net('grass%d%s' % (j, 'g' if cols else ''), .7); u = x.n('TexCoord'); z = x.n('SeparateXYZ'); x.l(u.outputs['UV'], z.inputs[0]); c = x.ramp(z.outputs[1], [(0, c0), (1, c1)]); x.l(c, x.p.inputs['Base Color']); t = x.n('BsdfTranslucent'); x.l(c, t.inputs[0]); m = x.n('MixShader'); m.inputs[0].default_value = .45; x.l(x.p.outputs[0], m.inputs[1]); x.l(t.outputs[0], m.inputs[2]); x.l(m.outputs[0], x.t.nodes['Material Output'].inputs[0])
            V, F, U = [], [], []
            for b in range(46):
                a = g.uniform(0, 6.28); r = .13 * math.sqrt(g.random()); h = g.uniform(.10, .30) * (1.25 - r * 4); q = np.linspace(0, 1, 5); ln = g.uniform(.15, .75); d = np.array([math.cos(a), math.sin(a)]); w = .0042 * (1 - q ** 2.5) + .0004; p = np.stack([r * d[0] + ln * h * q ** 1.7 * d[0], r * d[1] + ln * h * q ** 1.7 * d[1], h * q * (1 - .16 * q)], -1); sd = np.array([-d[1], d[0], 0]); k = len(V)
                for i in range(5): V += [p[i] - sd * w[i], p[i] + sd * w[i]]; U += [(0, q[i]), (1, q[i])]
                F += [(k + 2 * i, k + 2 * i + 1, k + 2 * i + 3, k + 2 * i + 2) for i in range(4)]
            me = bpy.data.meshes.new('tuft'); me.from_pydata([tuple(v) for v in V], [], F); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', np.array([U[i] for f in F for i in f], np.float32).reshape(-1)); me.materials.append(x.m); s.M.append((me, np.array(V, np.float32), j))
        for i in range(n):
            x_, y_ = where(g, i); o = bpy.data.objects.new('tuft', s.M[i % 5][0]); bpy.context.scene.collection.objects.link(o); k = g.uniform(.6, 1.5); o.location = (x_, y_, ground(x_, y_) - .01); o.scale = (k, k, k * high * g.uniform(.8, 1.2)); o.rotation_euler.z = 0; s.O.append(o)
    def __call__(s, t, cam=None):
        for me, v, j in s.M: k = (v[:, 2] / .3) ** 1.6; q = v.copy(); w = .035 + .045 * math.sin(t * 2.3 + j * 1.3) + .020 * math.sin(t * 5.9 + j * 2.1); q[:, 0] += k * w; q[:, 1] += k * .5 * w; q[:, 2] -= k * abs(w) * .3; me.vertices.foreach_set('co', q.reshape(-1)); me.update()
WOOL = [(1.05, 1.0, .94), (.92, .86, .78), (1.18, 1.14, 1.08), (.80, .72, .62), (.30, .24, .20), (1.1, 1.05, .98), (.98, .92, .85)]
def herd(n, cx, cy, sx, sy, face, seed, walk=.8, spread=14., gap=.92):
    """places for n animals that don't stand in one another"""
    g = np.random.default_rng(seed); P = []
    for _ in range(20000):
        if len(P) >= n: break
        x, y = cx + g.normal() * sx, cy + g.normal() * sy
        if all(math.hypot(x - p[0], y - p[1]) > gap for p in P): P.append((x, y))
    L = []
    for i, (x, y) in enumerate(P): go = g.random() < walk; k = i % 6; L.append((['sheep', 'sheep', 'goat', 'sheep', 'sheep', 'goat2'][k], 'walk' if go else ('graze' if g.random() < .75 else 'stand'), x, y, face + g.normal() * spread if go or walk > .5 else g.uniform(0, 360), go, g.uniform(.86, 1.08) * (.60 if i % 11 == 3 else 1), int(g.integers(24)), WOOL[int(g.integers(7))] if k not in (2, 5) else [(1, 1, 1), (.6, .5, .42), (1.3, 1.2, 1.1)][i % 3]))
    return L
HERD = {'lamb': [('sheep', 'stand', .15, 9.0, 205, False, .52, 5, (1.25, 1.2, 1.14))], 'flock': herd(52, -3., 9.5, 6.5, 2.6, 96, 3, .94, 7.), 'walk': herd(70, -1., 17., 3.4, 7., 176, 4, .96, 9.), 'rest': herd(58, 1., 17., 7.5, 6.5, 0, 5, .06), 'last': herd(46, .6, 14.5, 2.4, 2.9, 180, 6, 1., 7.) + [('sheep', 'walk', .10, 7.2, 178, True, .50, 3, (1.25, 1.2, 1.14))],
        'days': herd(64, 2., 19., 8.5, 6., 0, 8, .10), 'before': herd(30, 3., 17., 6.5, 4., 0, 9, .0), 'morning': [('sheep', 'graze', -2.35, 8.2, 118, False, 1., 9, WOOL[2]), ('sheep', 'graze', 2.9, 9.6, 250, False, .97, 40, WOOL[0]), ('sheep', 'stand', 1.75, 11.6, 200, False, .55, 18, WOOL[2])] + herd(44, 2., 21., 8., 5.5, 0, 10, .0), 'valley': []}
def cam(n, u):
    g = ground
    if n == 'lamb': return dict(a=(-1.6, 4.6, g(-1.6, 4.6) + .72), b=(-1.25, 5.3, g(-1.25, 5.3) + .66), to=(.25, 9.2, g(.15, 9.) + .55), lens=42, fs=2.8)
    if n == 'flock': return dict(a=(.6, 3.6, g(.6, 3.6) + .62), b=(1.2, 3.7, g(1.2, 3.7) + .66), to=(-.4, 9.4, g(0, 9.4) + .75), lens=32, fs=3.2, sharp=4.6)
    if n == 'walk': return dict(a=(-6.5, 1.8, g(-6.5, 1.8) + 3.0), b=(-5.6, 2.4, g(-5.6, 2.4) + 3.4), to=(.5, 21, g(0, 20) + 1.4), lens=30)
    if n == 'rest': return dict(a=(-4.2, 4.6, g(-4.2, 4.6) + .95), b=(-3.5, 4.7, g(-3.5, 4.7) + 1.0), to=(2.5, 19, g(2, 19) + 1.3), lens=32, fs=4.5, sharp=9.)
    if n == 'last': return dict(a=(1.0, 3.4, g(1., 3.4) + .55), b=(.9, 3.9, g(.9, 3.9) + .50), to=(.2, 12., g(.2, 12) + .85), to2=(.15, 10., g(.15, 10.) + .45), lens=38, fs=2.8, sharp=11., sharp2=4.5)
    if n == 'days': return dict(a=(-7.5, -1.5, g(-7.5, -1.5) + 3.6), b=(-6.9, -1.2, g(-6.9, -1.2) + 3.7), to=(3, 24, g(3, 22) + 2.0), lens=27)
    if n == 'before': return dict(a=(-2.5, 1.0, g(-2.5, 1.) + 1.6), b=(-2.2, 1.5, g(-2.2, 1.5) + 1.6), to=(4.5, 26, g(4, 24) + 3.6), lens=30)
    if n == 'morning': return dict(a=(-1.0, 1.6, g(-1., 1.6) + 1.02), b=(-.3, 3.0, g(-.3, 3.) + 1.10), to=(3.6, 26, g(3, 24) + 2.9), lens=30, fs=5.6, sharp=8.)
    if n == 'valley': x = lambda y: 160 + 3.5 * math.sin(y / 13); return dict(a=(x(-14) - .3, -14, g(x(-14), -14) + 1.3), b=(x(-11.8), -11.8, g(x(-11.8), -11.8) + 1.35), to=(x(6), 8, g(x(6), 6) + 3.4), lens=27)
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); va = stage.load('va', 'cave_valley/blender.py'); import cast, town as T; from kit3d import Kit, noise, prop
    bpy.context.scene.cycles.transparent_max_bounces = 40; K = Kit(bpy); g = np.random.default_rng(5); a = 330 * np.sinh(3.7 * np.linspace(-1, 1, 760)) / math.sinh(3.7); X, Y = np.meshgrid(a, a + 10); K.grid('hill', X, Y, _g(X, Y), va.soil(cast, T)); mo = stage.load('mo', 'alive_mouth/blender.py'); rk = mo.rock(T, cast, 'gorge', 3.4, (.74, .60, .49)); gl = []
    for sd in (-1, 1):  # the two walls of the gorge: beds of stone, one a little further out than the next, broken by cracks
        y, z = np.meshgrid(np.linspace(-26, 62, 900), np.linspace(-.8, 23, 420)); c_ = 160 + 3.5 * np.sin(y / 13); n1 = noise(y * .10 + 30 * sd, z * .13, 41, 6, .5, ridge=True); n2 = noise(y * .55 + 9 * sd, z * .75, 42, 7, .56, ridge=True); bed = z * .62 + 1.1 * noise(y * .07, z * .02 + sd, 43, 3); st = (bed % 1); led = np.clip(st / .82, 0, 1) ** 2.2 - np.clip((st - .82) / .18, 0, 1); ck = np.clip(1 - np.abs(noise(y * .23 + 5 * sd, z * .035, 44, 4, .5) - .5) / .035, 0, 1)
        d = 2.6 + z * .16 + (z / 23) ** 2 * 5 + 2.6 * (n1 - .3) + .75 * (n2 - .35) - .42 * led + 1.0 * ck; gl.append(K.grid('wall', c_ + sd * d, y, z + .03 * y + .25 * (n2 - .4), rk))
    hl = stage.hills(170., 1300., .50, 4); RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09', 'namaqualand_boulder_03')) if m]; SH = [m for m in (prop(K, q) for q in ('wild_rooibos_bush', 'shrub_03')) if m]
    for i in range(2600):
        x, y = (g.normal() * 26, 12 + g.normal() * 24) if i < 2000 else (160 + 3.5 * math.sin((yy := g.uniform(-20, 40)) / 13) + g.normal() * 4, yy); bush = i % 13 == 0 and i < 2000; m = (SH if bush else RK)[i % (2 if bush else 4)]; s = (g.uniform(.35, .85) if bush else .05 * 18 ** (g.random() ** 2.8)) / max(m['size'])
        if abs(x) < 4 and 2 < y < 14 and not bush: s = min(s, .22 / max(m['size']))
        if bush and y < 9: continue
        K.add('bush' if bush else 'stone', m, loc=(x, y, ground(x, y) - (0 if bush else s * m['size'][2] * .3)), rot=(0, 0, g.uniform(0, 6.3)) if bush else (g.uniform(-.4, .4), g.uniform(-.4, .4), g.uniform(0, 6.3))).scale = (s,) * 3
    gr = Grass(bpy, cast, 6500, lambda q, i: (q.normal() * 15, 11 + q.normal() * 11) if i < 5200 else (q.normal() * 34, 16 + q.normal() * 26) if i < 6200 else (160 + 3.5 * math.sin((yy := q.uniform(-14, 40)) / 13) + (-1) ** i * q.uniform(1.3, 2.6), yy)); sets = {}
    for n, L in HERD.items():
        C = cast.Cast()
        for k, mv, x, y, f, go, sz, ph, fur in L: C.add(k, mv, (), at=(x, y, 0), face=f, go=go, size=sz, phase=ph, ground=ground, fur=fur, smooth=1 if y < 16 else 0)
        sets[n] = C
    P = [(a_, g.uniform(-.2, .2)) for a_ in sets['flock'].actors + sets['walk'].actors + sets['last'].actors]; ds = {n: cv.Dust(80, (lambda C: lambda k, t: (lambda p: (p[0], p[1], p[2]))(C.where(C.actors[k % len(C.actors)], t)))(sets[n]), size=(.2, 1.7), dens=.34, life=2.6, seed=3) for n in ('flock', 'walk', 'last')}
    dv = mk.Doves(9, (-9, 34, 9), (14, 30, 13), 12., 3., 1.2, 6); dv2 = mk.Doves(7, (158.5, -6, 3.2), (163, 34, 9.), 4.2, 1.1, .8, 8); st = dict(K=K, cv=cv, T=T, sets=sets, ds=ds, dv=dv, dv2=dv2, gr=gr, hl=hl, gl=gl, cam=K.cam(35, 4.), sky=cv.heaven(sun=(-.8, .5), high=.3, warm=(1., .76, .5), power=9.), now=None); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; T = st['T']
    if st['now'] != n:
        st['now'] = n; [setattr(a['o'], 'hide_render', k != n) for k, C in st['sets'].items() for a in C.actors]; [setattr(o, 'hide_render', k != n) for k, D in st['ds'].items() for o in D.o]; [setattr(o[0], 'hide_render', n not in ('morning', 'rest', 'days')) for o in st['dv'].o]; [setattr(o[0], 'hide_render', n != 'valley') for o in st['dv2'].o]
        st['sky'] = st['cv'].heaven(old=st['sky'], **LIGHT[n]); T.haze(**{**AIR, **AIRS.get(n, {})}); T.finish(); bpy.context.scene.view_settings.exposure = EXPO.get(n, .25); st['hl'].visible_shadow = False; [setattr(w_, 'hide_render', n != 'valley') for w_ in st['gl']]
    if n == 'days': a = math.radians(158 - 136 * u); st['sky'] = st['cv'].heaven(old=st['sky'], **{**LIGHT[n], 'sun': (math.cos(a), .25), 'high': .16 + .75 * math.sin(a)})  # a whole day goes by
    if n == 'morning': k = .125 + .085 * u; st['sky'] = st['cv'].heaven(old=st['sky'], **{**LIGHT[n], 'high': k, 'power': 5.5 + 3.0 * u})
    loc = stage.aim(st['K'], st['cam'], S_(u) if n == 'morning' else u, **cam(n, u)); st['sets'][n].set(tt * (4. if n == 'days' else 1.) + 1.); st['gr'](t * (2.5 if n == 'days' else 1.)); st['dv'](tt); st['dv2'](tt)
    if n in st['ds']: st['ds'][n](tt + 5, loc)
