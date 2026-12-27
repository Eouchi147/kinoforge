"""The cave near the top of the mountain, one night of Ramadan (The Cave, 'Read'). Nobody is ever shown, no shape and no light stands for anyone: only the lamps of the cave, its jar and bread, water that trembles, sand that runs from a crack, and the real sky over the sleeping town."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('cave', 'cave'); SETTINGS = {'samples': 44, 'look': 'AgX - Medium High Contrast', 'exposure': .6, 'max_bounces': 6, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
DUSK = dict(warm=(1., .46, .24), power=.5, sky=(.020, .046, .13), low=(.50, .22, .13), mid=(.12, .13, .24), gain=.8, glow=.5, sun=(.72, -.66), high=.05); MOON = dict(glow=.0, warm=(.50, .66, 1.), sky=(.006, .012, .034), sun=(.62, -.70), high=.55, power=.55)
SKY = (78, 44, 150)  # the band of the Milky Way lies across the sky; no bright cloud of stars stands beside the cave
LIGHT = {'in': DUSK, 'sky': dict(MOON, sun=(.75, .35), high=.5, power=.45), 'in2': dict(MOON, power=1.6, sun=(.30, -.92), high=.42), 'dawn': dict(warm=(1., .62, .36), power=6.5, sky=(.12, .20, .42), low=(.95, .58, .36), mid=(.52, .44, .46), gain=1., glow=1.2, sun=(.16, -.96), high=.25)}
AIR = {'in': dict(col=(.13, .11, .17), far=1900., most=.72), 'dawn': dict(col=(.62, .46, .38), far=1900., most=.74)}; EXPO = {'in': 1.15, 'sky': 1.35, 'mouth': 1.35, 'in2': 1.5, 'dawn': .55, 'dark': 1.0, 'sand': .7, 'sand2': .75, 'still': .35, 'still3': .35, 'still2': .9, 'still4': .7}
OUT = (mount.TOWN[0] + 20, mount.TOWN[1], mount.TOWN[2] + 40); LAMP = (-.40, 1.02); JAR = (.44, 1.30); ON = .150; CRACK = (.22, 1.62, 1.16); MORE = dict(still='B', still3='B', still2='B', still4='B', dark='M', mouth='M', sand='N', sand2='N'); MORE['in'] = 'M'
def cam(n, u, st):
    f = st['fl']; lx, ly = LAMP; z = f(lx, ly); zl = z + ON; jx, jy = JAR
    if n == 'in': return dict(a=(.10, 2.55, 1.02), b=(.05, 2.25, 1.02), to=(-.10, -1.2, .66), lens=24, fs=5.6, sharp=1.6)
    if n == 'still': return dict(a=(lx + .56, ly - .62, zl + .16), b=(lx + .50, ly - .56, zl + .14), to=(lx + .13, ly + .02, zl + .035), lens=46, fs=2.8, sharp=(lx + .07, ly, zl + .06))
    if n == 'dark':
        if u < .50: return dict(a=(.05, -.95, .92), b=(.04, -.75, .90), to=(-.02, 1.6, .55), lens=26, fs=4., sharp=(lx, ly, z))
        return dict(a=(.34, .10, .62), b=(.22, .34, .74), to=(-.16, 2.2, .78), to2=(.02, 2.4, 1.05), lens=30, fs=2.8, sharp=1.9)
    if n == 'still2': return dict(a=(jx - .30, jy - .84, z + .30), b=(jx - .27, jy - .76, z + .27), to=(jx - .15, jy - .06, z + .09), lens=40, fs=2.8, sharp=(jx - .08, jy - .14, z + .10))
    if n == 'sand': return dict(a=(-.36, 1.17, z + .32), b=(-.30, 1.20, z + .29), to=(CRACK[0], CRACK[1], z + .30), to2=(CRACK[0], CRACK[1], z + .20), lens=40, fs=2.8, sharp=(CRACK[0], CRACK[1], z + .2))
    if n == 'still3': return dict(a=(lx + .36, ly - .26, zl + .13), b=(lx + .33, ly - .24, zl + .12), to=(lx + .08, ly + .10, zl + .045), lens=46, fs=2.8, sharp=(lx + .0715, ly, zl + .06))
    if n == 'sand2': return dict(a=(.02, 1.32, z + .10), b=(.05, 1.35, z + .13), to=(CRACK[0], CRACK[1], z + .11), lens=42, fs=2.4, sharp=(CRACK[0], CRACK[1] - .05, z + .05))
    if n == 'still4': return dict(a=(jx + .24, jy - .30, z + .165), b=(jx + .21, jy - .29, z + .155), to=(jx - .16, jy - .22, z + .050), lens=40, fs=2.8, sharp=(jx - .11, jy - .22, z + .035))
    if n == 'mouth': return dict(a=(.05, 2.0, 1.02), b=(-.02, .15, 1.22), to=(-20, -170, -14.), to2=(-20, -170, 34.), lens=26, fs=0)
    if n == 'sky': return dict(a=(-3.4, -7.6, .95), b=(-3.0, -9.6, 1.25), to=(-1.3, 2.4, 3.9), to2=(-.8, 2.4, 6.6), lens=22, fs=0)
    if n == 'in2': return dict(a=(.05, -1.05, .95), b=(.05, -.90, .93), to=(-.02, 1.6, .50), lens=26, fs=4., sharp=2.)
    if n == 'dawn': return dict(a=(.16, 2.45, .95), b=(.12, 2.10, 1.00), to=(-.12, -1.2, .72), lens=24, fs=5.6, sharp=2.)
class Sand:
    """sand that runs from a crack above, thicker and thicker, and stops at once; what has fallen lies in a small heap"""
    def __init__(s, bpy, mat, at, floor, secs, n, stop=.80, seed=1, spread=.016, big=0, heap=.12):
        g = np.random.default_rng(seed); s.at = np.array(at, float); s.fl = floor; u = np.sort(g.random(n)); s.t0 = secs * stop * u ** .52; h = s.at[2] - floor; s.fall = math.sqrt(2 * h / 9.8); k = np.arange(n) / n; R = heap * np.maximum(k, .02) ** (1 / 3.); a, r = g.uniform(0, 6.28, n), np.sqrt(g.random(n)); s.end = np.stack([s.at[0] + R * r * np.cos(a) * 1.15, s.at[1] + R * r * np.sin(a), floor + R * .62 * (1 - r) + .002 * g.random(n)], -1)
        out = g.random(n) < .05; s.end[out, :2] = s.at[:2] + g.normal(size=(out.sum(), 2)) * .11; s.end[out, 2] = floor + .002; s.off = g.normal(size=(n, 2)) * spread * (.45 + .55 * k[:, None]); s.sz = g.uniform(.00055, .00125, n); s.sz[: 0] = 0
        if big: j = g.choice(n, big, replace=False); s.sz[j] = g.uniform(.003, .008, big)
        c = np.array([(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)], float) * .62; s.c = c * g.uniform(.6, 1.15, (n, 8, 1)); F = np.array([(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); f = (F[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4)
        me = bpy.data.meshes.new('sand'); me.from_pydata(np.zeros((n * 8, 3)).tolist(), [], f.tolist()); me.materials.append(mat); s.o = bpy.data.objects.new('sand', me); bpy.context.scene.collection.objects.link(s.o); s.me = me
        q, w = np.meshgrid(np.linspace(0, 2 * math.pi, 60), np.linspace(0, 1, 16)); s.cone = (q, w); s.R = R; hm = bpy.data.meshes.new('heap'); i = np.arange(960).reshape(16, 60); hf = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); hm.from_pydata(np.zeros((960, 3)).tolist(), [], hf.tolist()); hm.materials.append(mat); hm.shade_smooth(); s.h = bpy.data.objects.new('heap', hm); bpy.context.scene.collection.objects.link(s.h)
    def __call__(s, t, cam=None):
        a = t - s.t0; fly = (a > 0) & (a < s.fall); done = a >= s.fall; p = np.full((len(a), 3), -50.); k = np.clip(a / s.fall, 0, 1)[:, None]; p[fly, :2] = (s.at[:2] + s.off * (.35 + .65 * k))[fly]; p[fly, 2] = s.at[2] - 4.9 * a[fly] ** 2; p[done] = s.end[done]; st = np.ones((len(a), 1, 3)); st[fly, 0, 2] = 1 + 9.8 * a[fly] * .0042 / (s.sz[fly] * 1.24) * .5; v = p[:, None] + s.c * s.sz[:, None, None] * st; s.me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); s.me.update()
        n = int(done.sum()); R = (s.R[max(n - 1, 0)] if n else .001) * .97; q, w = s.cone; r = R * w * (1 + .05 * np.sin(q * 3 + 1) + .03 * np.sin(q * 7)); s.h.data.vertices.foreach_set('co', np.stack([s.at[0] + 1.15 * r * np.cos(q), s.at[1] + r * np.sin(q), s.fl - .002 + R * .60 * (1 - w) ** 1.05], -1).reshape(-1).astype(np.float32)); s.h.data.update()
class Water:
    """water in a bowl with rings that run in from the rim"""
    def __init__(s, bpy, at, r, mat):
        a, q = np.meshgrid(np.linspace(0, 2 * math.pi, 90), np.linspace(0, 1, 70)); s.at, s.q, s.r, s.a = at, q, r, a; i = np.arange(6300).reshape(70, 90); f = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('water'); me.from_pydata(np.zeros((6300, 3)).tolist(), [], f.tolist()); me.shade_smooth(); me.materials.append(mat); s.me = me; o = bpy.data.objects.new('water', me); bpy.context.scene.collection.objects.link(o)
    def __call__(s, t, k): q = s.q * s.r; z = k * .0011 * (np.sin(s.q * 34 + t * 19) + .5 * np.sin(s.q * 21 + t * 27 + .6 * np.sin(2 * s.a))) * (.35 + .65 * s.q); s.me.vertices.foreach_set('co', np.stack([s.at[0] + q * np.cos(s.a), s.at[1] + q * np.sin(s.a), s.at[2] + z], -1).reshape(-1).astype(np.float32)); s.me.update()
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); hl_ = stage.load('hl', 'cave_hills/blender.py'); mo = stage.load('mo', 'alive_mouth/blender.py'); ns = stage.load('nightset', 'alive_night/blender.py'); import cast, town as T, wear, things as I; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 24; K = Kit(bpy); I.mats(); g = np.random.default_rng(4); rock = mo.rock(T, cast, 'crestrock', 2.0, (.84, .65, .50)); O, gt = mount.top(K, prop, rock); TO, fires = mount.town(bpy, K, T, cast); fl = lambda x, y: gt(x, y); st = dict(K=K, cv=cv, T=T, ns=ns, fl=fl, fires=fires, now=None)
    far = stage.hills(1500., 5200., 1.25, 6); far.location = (0, 0, -240); G = hl_.Grass(bpy, cast, 260, lambda q, i: ((-1) ** i * (1.0 + abs(q.normal()) * 3.2), -2.6 + q.normal() * 2.0), 8, gt)
    lx, ly = LAMP; jx, jy = JAR; z = fl(lx, ly); st['lamp'] = ns.Lamp(K, (lx, ly, z + ON), 13., 1, 1.25, .2); base = [wear.sack((lx + .03, ly + .02, z + .5 * ON - .012), (.34, .27, ON + .024), 'stones', 4, sag=0, e=.5)]
    P = [*base, I.turn((jx, jy, fl(jx, jy) - .006), [(.001, 0), (.075, 0), (.125, .030), (.150, .080), (.142, .130), (.108, .168), (.100, .178), (.112, .190), (.104, .192), (.088, .176), (.110, .130), (.110, .06), (.001, .02)], 'clay', (5, 2), .02, 3), *I.bowl((jx - .13, jy - .22, fl(jx - .13, jy - .22) - .002), .082, .046, 'clay', 2), *I.loaf((jx - .33, jy - .02, fl(jx - .33, jy) + .010), .10, 3), *I.loaf((jx - .32, jy - .01, fl(jx - .33, jy) + .036), .095, 5, .05), *I.waterskin((-.66, 1.44, fl(-.60, 1.44) + .004), 84, .85), *I.satchel((-.60, .58, fl(-.60, .58) + .002), 84, .85, .8, 'hide'), wear.sack((.40, 1.98, fl(.40, 1.98) - .035), (.24, .22, .08), 'stones', 6, sag=0, e=.5)]
    P += [wear.sack((-.45, 1.64, fl(-.45, 1.64) + .03), (.22, .20, .15), 'stones', 9, sag=0, e=.5), wear.sack((.46, .34, fl(.46, .34) + .03), (.24, .21, .16), 'stones', 12, sag=0, e=.5)]; T.put(P, 'cavethings')
    w = cast.Net('stillwater', .03); w.p.inputs['Base Color'].default_value = (.020, .016, .012, 1); w.p.inputs['IOR'].default_value = 1.33; st['water'] = Water(bpy, (jx - .13, jy - .22, fl(jx - .13, jy - .22) + .030), .071, w.m)
    s_ = cast.Net('sandgrain', .85); s_.l(s_.ramp(s_.noise(T.pos(s_, 1.), 900, 2), [(.3, (.50, .33, .18)), (.7, (.80, .60, .38))]), s_.p.inputs['Base Color']); cx, cy, cz = CRACK; D = {q['name']: q['dur'] for q in SHOTS}; st['sand'] = {'sand': Sand(bpy, s_.m, CRACK, fl(cx, cy), D['sand'], 30000, .80, 1), 'sand2': Sand(bpy, s_.m, CRACK, fl(cx, cy), D['sand2'], 36000, .78, 2, .024, 70, .15)}
    st['lamp2'] = ns.Lamp(K, (.40, 1.98, fl(.40, 1.98)), 7.5, 5, 1.25, 2.6)
    # under the words of the Prophet and of the angel no flame burns alone: a second lamp stands behind the first (B), by the mouth (M) or beside the one at the back (N)
    st['more'] = {'B': ns.Lamp(K, (-.45, 1.64, fl(-.45, 1.64) + .10), 7., 3, 1.2, .9), 'M': ns.Lamp(K, (.46, .34, fl(.46, .34) + .105), 7., 4, 1.2, 2.2), 'N': ns.Lamp(K, (.14, 2.06, fl(.14, 2.06)), 5., 6, 1.1, .4)}
    C = cast.Cast(); [C.add('sparrow', 'rest', (), at=(x, y, 0), face=f, ground=gt, phase=i * 9, smooth=1) for i, (x, y, f) in enumerate(((-.20, -1.0, 150), (.12, -1.35, 220)))]; st['C'] = C
    import room as Rm; st['motes'] = Rm.motes(type('r', (), dict(K=K)), 110, ((-.6, .6), (-.8, 2.2), (.1, 1.5)), .0011); st.update(G=G, cam=K.cam(30, 2.8), sky=cv.heaven(**DUSK), out=TO + [far]); [setattr(L.l.data, 'color', (1., .50, .20)) for L in (st['lamp'], st['lamp2'], *st['more'].values())]; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']; lamp = n not in ('in2', 'dawn', 'sky'); lx, ly = LAMP; z = st['fl'](lx, ly)
    if st['now'] != n:
        st['now'] = n; L = LIGHT.get(n, MOON); st['sky'] = st['cv'].heaven(old=st['sky'], **L); w = st['sky']['w']; T.haze(**{**dict(col=(.020, .026, .048), far=1900., most=.72, power=1.), **AIR.get(n, {})}); T.finish(); bpy.context.scene.view_settings.exposure = EXPO.get(n, .6); st['turn'] = None
        if n not in ('in', 'dawn'): st['ns'].night(bpy, w); st['turn'] = mount.stars(bpy, w, k=1.0, rot=mount.milky(-97, 24, 40) if n != 'sky' else mount.milky(*SKY))
        for k, S in st['sand'].items(): S.o.hide_render = S.h.hide_render = k != n
        back = n in ('sand', 'sand2'); st['lamp2'].l.hide_render = not back; [setattr(o, 'hide_render', not back) for o in kids(bpy, st['lamp2'])]; [setattr(o, 'hide_render', not lamp) for o in [st['lamp'].f, st['lamp'].l]]
        for k, L in st['more'].items(): off = k != MORE.get(n); L.l.hide_render = off; [setattr(o, 'hide_render', off) for o in kids(bpy, L)]
        [setattr(a['o'], 'hide_render', n != 'dawn') for a in st['C'].actors]
    k = S_(u) if n in ('mouth', 'sky') else u; loc = stage.aim(st['K'], st['cam'], k if n != 'dark' else ((u / .5) if u < .5 else (u - .5) / .5), **cam(n, u, st)); st['cam'].data.clip_end = 9000; st['cam'].data.clip_start = .02
    st['lamp'](t); st['lamp2'](t); [L(t + 3) for L in st['more'].values()]; f = st['lamp'].f; f.rotation_euler = (0, 0, 0); f2 = st['more']['M'].f; f2.rotation_euler = (0, 0, 0)
    if n == 'dark':  # the air moves once: the flame bows, then stands still again
        a = math.exp(-((tt - 1.15) / .42) ** 2) + .35 * math.exp(-((tt - 2.1) / .4) ** 2); f.rotation_euler = (.9 * a, .25 * a, 0); f2.rotation_euler = (.8 * a, .3 * a, 0); st['lamp'].l.data.energy *= 1 - .55 * a; st['more']['M'].l.data.energy *= 1 - .5 * a
        if u >= .5: st['lamp'].l.data.energy *= .75
    st['water'](tt, {'still2': .30 + .5 * math.exp(-tt * 1.2), 'still4': 1.0 * math.exp(-tt * .9), 'dark': .8}.get(n, .12)); st['G'](t); st['C'].set(tt); st['motes'](t)
    if n in st['sand']: st['sand'][n](tt)
    if n == 'sky': st['turn'].inputs['Rotation'].default_value = mount.milky(*SKY, 5.5 * u)
    for k, f_ in enumerate(st['fires']): f_.data.energy = 16000 * (1 + .12 * math.sin(t * 9 + k * 2) + .08 * math.sin(t * 17 + k))
def kids(bpy, lamp):
    e = lamp.f.parent; return [o for o in bpy.data.objects if o.parent == e]
