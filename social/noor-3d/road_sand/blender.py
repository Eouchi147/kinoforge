"""Noon on the sand of Makkah (The Road, 'They have put a heavy stone on his chest'): the shade where the animals lie, the stone dragged over the hot sand, the ring of men seen from behind. The man under the stone is never shown and nothing stands for him: the ring is closed, the stone lies on bare sand. Later the same stone alone, at sunrise."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('road', 'sand'); SETTINGS = {'samples': 30, 'look': 'AgX - Medium High Contrast', 'exposure': .3, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft; TV = ('turban', 'veil')
NOON = dict(sun=(-.30, .42), high=1.05, power=11., warm=(1., .90, .74), sky=(.20, .38, .66), low=(.98, .84, .64), mid=(.72, .74, .74), glow=1.4); DAWN = dict(sun=(-.62, .80), high=.15, power=7.5, warm=(1., .58, .34), sky=(.12, .22, .44), low=(.98, .62, .38), mid=(.60, .52, .56))
AIR = dict(col=(1., .84, .62), far=360., most=.84); AIRD = dict(col=(1., .66, .46), far=420., most=.80); D_ = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'olive', 'madder', 'indigo', 'saffron', 'brown']; RING = (0., 9.5); DROP = (-.15, 4.6)
def build(bpy, ctx):
    sd = stage.load('sd', 'cave_sand/blender.py'); M = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); mo = stage.load('mo', 'alive_mouth/blender.py'); import cast, town as T, wear, things as I, mount; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 60; K = Kit(bpy); g = np.random.default_rng(6); st = dict(K=K, M=M, T=T, now=None, sky=M.heaven(**NOON)); I.mats()
    x = cast.Net('finesand', .92); p = T.pos; c = x.ramp(x.noise(p(x, 1.), .7, 5), [(.3, (.56, .36, .20)), (.7, (.72, .50, .30))]); c = x.mul(c, x.ramp(x.noise(p(x, 1.), 420, 2), [(.35, (.80, .76, .72)), (.65, (1.12, 1.10, 1.08))])); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(x.noise(p(x, 1.), 260, 3), .0022, 1.), x.p.inputs['Normal'])
    f = lambda X, Y: .16 * T.nz(np.asarray(X, float) * .10, np.asarray(Y, float) * .10, 5) + .035 * T.nz(np.asarray(X, float) * .55, np.asarray(Y, float) * .55, 6) + np.clip((np.hypot(np.asarray(X, float), np.asarray(Y, float) - 8) - 26) / 90, 0, 1) * 2.4 * T.nz(np.asarray(X, float) * .03, np.asarray(Y, float) * .03, 8); gz = lambda a, b: float(f(a, b))
    a = np.concatenate([-np.geomspace(6.03, 900, 260)[::-1], np.linspace(-6, 6, 860), np.geomspace(6.03, 900, 260)]); b = np.concatenate([-np.geomspace(2.6, 500, 90)[::-1], np.linspace(-2.58, 14.4, 1180), 14.4 + np.geomspace(.02, 900, 300)]); X, Y = np.meshgrid(a, b); Z = f(X, Y) + .35 * sd.ripples(X, Y) * np.clip(1.4 - np.hypot(X, Y - 6) / 18, 0, 1)
    L = [(g.normal() * 2.6, 6.5 + g.normal() * 3.4, g.uniform(0, 6.3), g.uniform(.26, .29), i % 2) for i in range(330)]; Z = sd.press(X, Y, Z, L, .022)  # many people have walked here this morning
    tr = np.exp(-((X - DROP[0]) / .42) ** 6) * np.clip((Y - DROP[1]) / .2, 0, 1) * np.clip((13.5 - Y) / 1., 0, 1); Z2 = Z - .045 * tr * (1 + .5 * np.sin(X * 34 + 2 * np.sin(Y * 3))) + .05 * np.exp(-((np.abs(X - DROP[0]) - .50) / .07) ** 2) * np.clip((Y - DROP[1]) / .2, 0, 1) * np.clip((13.5 - Y) / 1., 0, 1); o = K.grid('sand', X, Y, Z, x.m); st['me'] = o.data; st['Z'] = [np.stack([X, Y, z], -1).reshape(-1).astype(np.float32) for z in (Z, Z2)]
    st['hl'] = stage.hills(190., 1700., .62, 8); st['hl'].visible_shadow = False; tw = []
    for i in range(46):  # the first houses of the town, behind the men
        q = g.uniform(-1, 1); y = 62 + 26 * g.random() + 14 * abs(q); w, d = g.uniform(5, 9), g.uniform(5, 8); xx = q * 78; tw += T.moved(T.house(-w / 2, -d / 2, w / 2, d / 2, g.choice([3.2, 3.8, 5.8, 6.4]), 40 + i, 's', None, False), (xx, y, gz(xx, y) - .1), g.uniform(-22, 22))
    T.put(tw, 'house'); pal = prop(K, 'date_palm') if os.path.isdir(f'{stage.N3}/assets/date_palm') else None
    rk = mo.rock(T, cast, 'slabrock', .9, (.62, .54, .48)); st['rock'] = mount.slab(K, rk, (*DROP, 0), (.50, .34, .25), (0, .05, .3), 5, 'rock', 200); st['ropes'] = None; st['wear'] = wear
    for i in range(420):  # small stones
        m = prop(K, ['namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09'][i % 3]); xx, yy = g.normal() * 14, g.uniform(-1, 50); s = .02 * 14 ** (g.random() ** 2.4)
        if not m or abs(xx) < 1.6 and yy < 9 and s > .05: continue
        K.add('stone', m, loc=(xx, yy, gz(xx, yy) - s * .2), rot=(0, 0, g.uniform(0, 6.3))).scale = (s / max(m['size']),) * 3
    # four who drag the stone toward us, seen up to the belt
    P = cast.Cast(); st['P'] = P; st['v'] = None
    for i, (dx, dy, who, mv, rb) in enumerate(((-.62, -2.0, 'man', 'm_walk_slow_01', 'rust'), (.55, -2.5, 'elder', 'm_walk_slow_01', 'wool'), (-.30, -3.3, 'elder', 'm_walk_neutral', 'indigo'), (.62, -3.7, 'man', 'm_walk_neutral', 'olive'))): q = P.add(who, mv, TV, at=(DROP[0] + dx, DROP[1] + 3.3 + dy, 0), face=0 + (4 if dx < 0 else -5), go=True, phase=i * 11, ground=gz, smooth=1, robe=rb, head=D_[i * 2], robes=float(i % 2)); q['v'] = .62; q['o']['robes'] = float(i % 2)
    # the ring, closed: they stand shoulder to shoulder and look down
    R = cast.Cast(); st['R'] = R
    for r, n, off in ((1.65, 15, 0.), (2.25, 18, .5), (3.0, 20, .2), (3.9, 9, .1)):
        for i in range(n):
            an = (i + off + g.normal() * .10) / n * 2 * math.pi; rr = r + g.normal() * .10; xx, yy = RING[0] + rr * math.sin(an), RING[1] - rr * math.cos(an)
            if r > 3.5 and abs(an - math.pi) < 1.9: continue
            k = int(g.integers(2)); cl = i % 4 == 1; mv = ('m_gestic_listen_neutral_01' if k == 0 else 'm_idle_look_around_01') if cl else ['m_gestic_listen_neutral_01', 'm_idle_look_around_01', 'm_gestic_talk_neutral_01'][int(g.integers(3)) if r > 2.5 else 0]; R.add(['man', 'elder'][k], mv, TV, at=(xx, yy, 0), face=180 - math.degrees(an) * -1 + 0, phase=[0, 31, 67][int(g.integers(3))], ground=gz, smooth=1, cloak=cl, robe=D_[int(g.integers(11))], head=D_[int(g.integers(11))], mantle=D_[int(g.integers(11))], robes=float(i % 3 == 0), mantles=float(i % 2))
    # the shade at the edge of the town: a cloth on poles, animals that will not leave it
    W = T.Winds(); st['W'] = W; N = -15.; aw = T.awning((-3.4, N + 2.2, 2.35), (3.6, N + 2.5, 2.25), (3.5, N - 2.6, 2.7), (-3.5, N - 2.6, 2.75), .30, seed=3, amp=1.4); W.add(aw, 'dye-rust', (6, 4)); st['N'] = N; po = []
    for q in ((-3.4, N + 2.2, 2.4), (3.6, N + 2.5, 2.3)): z = gz(*q[:2]); po += [wear.tube([(q[0], q[1], z - .2), (q[0] + .02, q[1], z + 1.3), (q[0], q[1], q[2] + .10)], .045, 'pole', 8), wear.tube(wear.rope((q[0], q[1], q[2]), (q[0] * 1.32, q[1] + 1.5, gz(q[0] * 1.32, q[1] + 1.5)), .05), .012, 'rope', 6)]
    jz = gz(1.9, N + .9); po += T.jar((1.75, N + 1.05, jz), .62, seed=2) + T.jar((2.25, N + .75, gz(2.25, N + .75)), .50, seed=5, kind=1) + T.basket((-2.35, N + 1.0, gz(-2.35, N + 1)), .26, .24, 'spice-dates', 4); T.put(po, 'shade'); A = cast.Cast(); st['A'] = A
    for who, mv, xx, yy, fc, ph in (('goat', 'stand', -1.3, 1.5, 65, 0), ('goat2', 'stand', -.55, .85, 110, 20), ('goat', 'graze', .95, 1.75, 200, 40), ('goat2', 'stand', .35, 2.15, 20, 60), ('sheep', 'stand', -2.35, 1.95, 95, 15), ('hen', 'rest', 1.05, .95, 40, 0), ('hen', 'rest', .55, .70, 130, 0)): A.add(who, mv, at=(xx, N + yy - 1.15, 0), face=fc, phase=ph, ground=gz, smooth=1)
    for xx, yy, fc in ((-13, 24, 60), (-10.4, 25, 95), (15, 27, 250)): A.add('camel', 'stand', ('halter',), at=(xx, yy, 0), face=fc, ground=gz, phase=int(xx) % 9, smooth=1)
    st['dv'] = mk.Doves(9, (4., 9., 3.2), (-.4, 5.6, .5), 2.6, 1.0, 1., 5); st['birds'] = [A.add('sparrow', 'rest', at=(DROP[0] + dx, DROP[1] + dy, dz), face=fc, smooth=1) for dx, dy, dz, fc in ((-.16, .02, .255, 70), (.10, -.05, .245, 210), (.62, -.30, .0, 160))]
    ln = []
    for q in ([(.30, -.30), (.42, -.62), (.20, -.92), (-.15, -1.02), (-.42, -.86), (-.40, -.62)], [(-.45, -.10), (-.80, -.25), (-1.05, -.05), (-.98, .30), (-.70, .42)]):  # the ropes they left
        P_ = np.array([(DROP[0] + a, DROP[1] + b) for a, b in q]); k = np.linspace(0, len(q) - 1, 60); xx, yy = (np.interp(k, range(len(q)), P_[:, j]) for j in (0, 1)); xx, yy = (np.convolve(np.pad(v, 6, 'edge'), np.ones(13) / 13, 'valid') for v in (xx, yy)); ln.append(wear.tube([(a, b, gz(a, b) + .022) for a, b in zip(xx, yy)], .014, 'rope', 7))
    st['cut'] = T.put(ln, 'cutropes'); st['gz'] = gz; st['D'] = M.Dust(80, lambda k, t: (DROP[0] + .7 * math.sin(k * 7.7), DROP[1] + 1.2 + .5 * math.sin(k * 3.1), .03), col=(.95, .72, .50), size=(.18, 1.1), dens=.42, life=1.8, seed=3); st['puff'] = M.Dust(46, lambda k, t: (DROP[0] + .55 * math.sin(k * 9.7), DROP[1] + .34 * math.cos(k * 5.3), .03), col=(.95, .74, .52), size=(.15, .95), dens=.5, life=1.7, seed=7); st['far'] = M.Dust(60, lambda k, t: (60 * math.sin(k * 12.9), 34 + 24 * math.sin(k * 4.7), .1), col=(1., .84, .62), size=(1.4, 8.), dens=.16, life=4., wind=(2.2, .4), seed=5); st['cam'] = K.cam(35, 4.); T.haze(**AIR); T.finish(); return st
def cam(n, st):
    g = st['gz']; N = st['N']; x, y = DROP
    if n == 'noon': return dict(a=(.35, N - 2.6, g(0, N) + 1.18), b=(.15, N - 2.0, g(0, N) + 1.24), to=(-.4, 14., 1.30), lens=27, fs=5.6, sharp=3.0, sharp2=24.)
    if n == 'rope': return dict(a=(x + 1.75, y - 2.9, .42), b=(x + 1.60, y - 2.75, .40), to=(x - .30, y + 1.2, .56), lens=32, fs=4., sharp=(x, y + .9, .25))
    if n == 'stone': return dict(a=(x + 1.15, y - 2.5, .34), b=(x + 1.10, y - 2.4, .33), to=(x, y + .1, .30), lens=38, fs=3.2, sharp=(x, y, .2))
    if n == 'men': return dict(a=(.8, RING[1] - 6.6, 1.42), b=(.30, RING[1] - 4.9, 1.45), to=(0, RING[1], 1.45), lens=36, fs=3.2, sharp=(0, RING[1] - 3., 1.5))
    if n == 'stone2': return dict(a=(x - 1.75, y - 2.0, .26), b=(x - 1.45, y - 1.70, .26), to=(x + .12, y + .3, .34), lens=42, fs=2.4, sharp=(x - .2, y - .3, .22))
    if n == 'heat': return dict(a=(-.6, RING[1] - 6.2, 1.42), b=(-.3, RING[1] - 5.6, 1.50), to=(0, RING[1], 1.75), to2=(1.5, RING[1] + 14, 13.5), lens=30, fs=5.6, sharp=6.)
    return dict(a=(x - 1.15, y - 1.7, .42), b=(x - .95, y - 1.45, .46), to=(x + .25, y + 1.2, .36), lens=35, fs=3.2, sharp=(x, y - .2, .2))
SHOW = {'noon': 'AW', 'rope': 'P', 'stone': 'R', 'men': 'R', 'stone2': 'R', 'heat': 'R', 'stone3': 'A'}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']; M, x, y = st['M'], *DROP; dawn = n == 'stone3'
    if st['now'] != n:
        st['now'] = n; st['sky'] = M.heaven(old=st['sky'], **(DAWN if dawn else NOON)); T.haze(**(AIRD if dawn else AIR), power=.95); T.finish(); bpy.context.scene.view_settings.exposure = .35 if dawn else .12 if n == 'noon' else .05; st['me'].vertices.foreach_set('co', st['Z'][int(n in ('stone', 'stone2', 'stone3', 'rope'))]); st['me'].update()
        for k in 'PR': [setattr(a['o'], 'hide_render', k not in SHOW[n]) for a in st[k].actors]
        [setattr(a['o'], 'hide_render', not dawn) for a in st['birds']]; [setattr(o[0], 'hide_render', True) for o in st['dv'].o]; st['cut'].hide_render = not dawn; [setattr(o, 'hide_render', n != 'rope') for o in st['D'].o]; [setattr(o, 'hide_render', n not in ('stone', 'stone2')) for o in st['puff'].o]; st['rock'].hide_render = n in ('men', 'heat', 'noon')
        if n in ('stone', 'stone2'):  # behind the stone the feet of those who stand round
            for k, a in enumerate(st['R'].actors): a['at'][1] = a.setdefault('y0', a['at'][1]) - 2.4; a['o'].hide_render = bool(a['at'][1] < y + 1.25)
        elif 'y0' in st['R'].actors[0]: [a['at'].__setitem__(1, a['y0']) for a in st['R'].actors]
    loc = stage.aim(st['K'], st['cam'], S_((u - .30) / .55) if n == 'heat' else u, **cam(n, st)); st['cam'].data.clip_end = 6000; st['cam'].data.clip_start = .02
    st['A'].set(t); st['W'].set(t * 1.1); st['far'](tt + 9, loc); ro = st['rock']
    if n in ('rope', 'stone'):
        st['P'].set(tt * .75 + (0 if n == 'rope' else 3.0)); ry = y + 1.9 - .465 * tt if n == 'rope' else y; h = .0 if n == 'rope' else max(0, .42 - 4.6 * max(0, tt - .30) ** 2); ro.location = (x + .02 * math.sin(tt * 9) * (n == 'rope'), max(y, ry), st['gz'](x, max(y, ry)) + .16 + h); ro.rotation_euler = (.02 * math.sin(tt * 7), .05 + .03 * math.sin(tt * 5.3) + h * .3, .3)
        if n == 'stone': st['R'].set(tt + 2)
        st['D'](tt * 1. + 4, loc); st['puff'](max(0, tt - .62) + (0 if tt > .62 else -9), loc); [o.__setitem__('a', 0.) for o in st['puff'].o] if tt < .62 else None
        if st['ropes']: bpy.data.objects.remove(st['ropes']); st['ropes'] = None
        if n == 'rope':
            L = []
            for k, a in enumerate(st['P'].actors): X = st['P'].where(a, tt * .75); s = 1 if a['at'][0] > x else -1; L.append(st['wear'].tube([(X[0] + .212 * math.cos(b), X[1] - .01 + .185 * math.sin(b), X[2] + 1.0 + .02 * math.sin(b)) for b in np.linspace(0, 6.4, 28)], .017, 'rope', 7)); L.append(st['wear'].tube(st['wear'].rope((ro.location.x + s * .28, ro.location.y - .20, .22), (X[0], X[1] + .13, X[2] + 1.02), .03), .014, 'rope', 7))
            st['ropes'] = T.put(L, 'ropes')
    else: ro.location = (x, y, st['gz'](x, y) + .14); ro.rotation_euler = (0, .05, .3); st['R'].set(tt + 2) if n in ('men', 'stone2', 'heat') else None; st['puff'](tt * .5 + 3, loc)
    if n not in ('rope', 'stone') and st['ropes']: bpy.data.objects.remove(st['ropes']); st['ropes'] = None
    if st.get('nr') != n:
        st['nr'] = n; bpy.context.view_layer.update()
        if dawn:  # the sparrows sit on the top of the stone
            I_ = ro.matrix_world.inverted()
            for b in st['birds'][:2]:
                o_ = I_ @ __import__('mathutils').Vector((b['at'][0], b['at'][1], 3)); ok, p, _, _ = ro.ray_cast(o_, I_.to_3x3() @ __import__('mathutils').Vector((0, 0, -1)))
                if ok: b['at'][2] = (ro.matrix_world @ p)[2] - .004
            st['A'].set(t)
        for a in st['R'].actors: [setattr(z, 'show_render', math.dist(a['o'].location[:2], loc[:2]) < 6.5) for z in a['o'].modifiers]
