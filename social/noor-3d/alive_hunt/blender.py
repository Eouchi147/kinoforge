"""The hunt, year 622 (the trailer and The Road): riders of Makkah spread out between the hills; then men with spears climb the rocks of the mountain where the cave is.
Nameless men only, always several together and from behind, so that nobody stands for one known man; nobody they look for is shown."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='riders', dur=1.75), dict(name='climb', dur=1.75)]
SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .1, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
LIGHT = {'riders': dict(sun=(.50, .86), high=.26, power=9.5, warm=(1., .70, .42)), 'climb': dict(sun=(-.86, -.30), high=.40, power=9., warm=(1., .78, .54), sky=(.16, .34, .68), low=(.86, .72, .56), mid=(.56, .62, .70), glow=1.2)}
AIR = {'riders': dict(col=(1., .66, .40), far=1150., most=.80), 'climb': dict(col=(.90, .76, .60), far=520., most=.80)}
D = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'teal', 'olive', 'madder', 'indigo', 'saffron', 'brown']
def load(name, path): s = importlib.util.spec_from_file_location(name, os.path.join(H, '..', path)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def plain(x, y):
    """the floor between the hills: gravel, low swells, dry stream beds"""
    import town as T
    x, y = np.asarray(x, float), np.asarray(y, float); return 1.1 * T.nz(x * .022 + 5, y * .022, 4) + .10 * T.nz(x * .2, y * .2, 6) + 5.6 * np.exp(-((y + 6) / 13) ** 2 - ((x + 4) / 34) ** 2)
def steep(x, y):
    """the side of the mountain: rises away from us in broken steps"""
    import town as T; from kit3d import noise
    x, y = np.asarray(x, float), np.asarray(y, float); r = np.clip(y, -20, 90) * .54 + 1.15 * np.clip(y - 15, 0, 60); k = np.clip(y / 9, .25, 1); s = r + k * (2.4 * noise(x * .13 + 2, y * .10 + 4, 5, 6, .55, ridge=True) - .8 + 1.1 * noise(x * .45, y * .33, 8, 6, .55, ridge=True)) + .35 * T.nz(x * .38, y * .38, 6) + np.clip(y - 13, 0, 14) * .75 * noise(x * .09 + 9, y * .08, 11, 5, .5, ridge=True) + .16 * T.nz(x * 1.3, y * 1.3, 7); way_ = np.exp(-((x - 1.2 * np.sin(y / 5.)) / 1.9) ** 2); return s * (1 - .8 * way_) + (r + .10 * T.nz(x * 1.3, y * 1.3, 7)) * .8 * way_
def build(bpy, ctx):
    cv = load('cv', 'alive_caravan/set.py'); import cast, town as T, wear; mk = load('mk', 'alive_market/set.py'); mo = load('mo', 'alive_mouth/blender.py')
    from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 48; K = Kit(bpy); g = np.random.default_rng(31); sets = {}; new = lambda n: [c := bpy.data.collections.new(n), bpy.context.scene.collection.children.link(c)][0]
    def mine(n, before):  # everything made since goes to its own picture
        c = new(n)
        for o in [o for o in bpy.context.scene.collection.objects if o.name not in before]: bpy.context.scene.collection.objects.unlink(o); c.objects.link(o)
        return c
    # the riders
    b0 = set(); C = cast.Cast(); gz = lambda x, y: float(plain(x, y)); a = np.concatenate([-np.geomspace(60, 700, 60)[::-1], np.linspace(-59, 59, 320), np.geomspace(60, 700, 60)]); b = np.concatenate([np.linspace(-30, 110, 420), np.geomspace(111, 900, 120)]); X, Y = np.meshgrid(a, b); o = K.grid('plain', X, Y, plain(X, Y), cv.sand()); at = o.data.attributes.new('trail', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.zeros(X.size, np.float32))
    h = mk.hills(5, 95., 1200.); h.location = (10, 40, -2); h.scale = (1.6, 1.6, .52); h.visible_shadow = False; RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m]; SH = [m for m in (prop(K, q) for q in ('wild_rooibos_bush', 'shrub_03')) if m]
    for i in range(1500):
        x, y = g.normal() * 42, g.uniform(-4, 130); bush = False; m = (SH if bush else RK)[i % (len(SH) if bush else len(RK))]; s = (g.uniform(.5, 1.3) if bush else .07 * 20 ** (g.random() ** 2.6)) / max(m['size']); K.add('bush' if bush else 'stone', m, loc=(x, y, gz(x, y) - (0 if bush else s * m['size'][2] * .3)), rot=(0, 0, g.uniform(0, 6.3)) if bush else (g.uniform(-.4, .4), g.uniform(-.4, .4), g.uniform(0, 6.3))).scale = (s,) * 3
    for i in range(17):
        q = (i - 8) / 8; ang = q * 52 + g.normal() * 3; r = 14 + 5 * (1 - q * q) + g.uniform(-2, 13); x, y = r * math.sin(math.radians(ang)) + g.normal(), 1 + r * math.cos(math.radians(ang)); hs = i % 5 != 3; ph = int(g.integers(6)) * 3; f = 180 - ang * .95
        b = C.add(['horse', 'horse2'][i % 2] if hs else 'camel', 'walk', () if hs else ('ride', 'halter'), at=(x, y, 0), face=f, go=True, phase=ph, ground=gz, smooth=1, fur=[(1, 1, 1), (.6, .5, .45), (.35, .28, .25), (1.3, 1.25, 1.2)][i % 4]); r_ = C.add(['man', 'elder'][i % 2], 'ride', ('turban', 'veil', 'spear') if i % 3 else ('turban', 'veil'), at=(x, y, 0), face=f, go=True, phase=ph, ground=gz, smooth=1, robe=D[int(g.integers(12))], head=D[int(g.integers(12))], mantle='brown'); r_['v'] = b['v']; r_['on'] = b; r_['up'] = .74 if hs else 1.30
    act = [a for a in C.actors if 'on' not in a]; q = np.random.default_rng(5); P = [(act[int(q.integers(len(act)))], q.uniform(-.5, .5), q.uniform(-.5, 1.2)) for _ in range(260)]
    d1 = cv.Dust(170, lambda k, t: (lambda a, dx, dy, p: (p[0] + dx, p[1] + dy - .6, p[2]))(*P[k % 260], C.where(P[k % 260][0], t)), size=(.5, 3.4), dens=.40, life=2.6, seed=4); sets['riders'] = (mine('riders', b0), C, d1)
    # the climb
    C = cast.Cast(); gz = lambda x, y: float(steep(x, y)); a = np.concatenate([-np.geomspace(14, 240, 90)[::-1], np.linspace(-13.9, 13.9, 420), np.geomspace(14, 240, 90)]); b = np.concatenate([np.linspace(-9, 34, 640), np.geomspace(34.2, 90, 120)]); X, Y = np.meshgrid(a, b); cl = mo.rock(T, cast, 'cliff', 2.3, (.86, .66, .50)); K.grid('steep', X, Y, steep(X, Y), cl)
    BO = [m for m in (prop(K, q) for q in ('namaqualand_boulder_03', 'namaqualand_boulder_04', 'namaqualand_boulder_06', 'boulder_01', 'namaqualand_boulder_02')) if m]
    for i in range(520):
        x, y = g.normal() * 13, g.uniform(-3, 60); w = abs(x - 1.2 * math.sin(y / 5)); s = .25 * 14 ** (g.random() ** 2.2)
        if w < 1.1 + s * .5: s = min(s, .32)
        if y < 3 and w < 2.2: continue
        m = BO[i % len(BO)]; k = s / max(m['size']); m.materials.clear(); m.materials.append(cl); K.add('boulder', m, loc=(x, y, gz(x, y) - s * .12), rot=(g.uniform(-.5, .5), g.uniform(-.5, .5), g.uniform(0, 6.3))).scale = (k,) * 3
    for i in range(0): x, y = g.normal() * 9, g.uniform(-1, 40); m = SH[i % len(SH)]; s = g.uniform(.4, .9) / max(m['size']); K.add('bush', m, loc=(x, y, gz(x, y) - .03), rot=(0, 0, g.uniform(0, 6))).scale = (s,) * 3
    for i, (who, mv, y0, dx, rb, hd, cl) in enumerate((('man', 'm_walk_slow_01', 3.9, .55, 'wool', 'rust', True), ('elder', 'm_walk_stroll_01', 6.1, -.75, 'madder', 'linen', False), ('man', 'm_walk_neutral', 8.0, .5, 'sand', 'cream', False), ('elder', 'm_walk_neutral_02', 10.4, -.4, 'indigo', 'saffron', False), ('man', 'm_walk_slow_01', 13.2, .3, 'olive', 'wool', True), ('elder', 'm_walk_stroll_01', 16.5, -.3, 'rust', 'linen', False), ('man', 'm_walk_neutral', 20.5, .4, 'linen', 'brown', False))):
        a = C.add(who, mv, ('turban', 'veil', 'spear') if i != 1 else ('turban', 'veil'), at=(1.2 * math.sin(y0 / 5.) + dx, y0, 0), face=180 + 12 * math.cos(y0 / 5.) * -1, go=True, phase=i * 7, ground=gz, smooth=1, cloak=cl, robe=rb, head=hd, mantle='brown', robes=float(i % 2)); a['lean'] = -.20
    d2 = cv.Dust(40, lambda k, t: (lambda a, p: (p[0] + (k % 7 - 3) * .1, p[1] - .2, p[2]))(C.actors[k % 7], C.where(C.actors[k % 7], t)), size=(.15, .9), dens=.30, life=1.8, seed=9); keep = {o.name for c in sets.values() for o in c[0].objects}; sets['climb'] = (mine('climb', keep), C, d2)
    return dict(K=K, cv=cv, T=T, sets=sets, cam=K.cam(35, 4.), now=None, old=None)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, tt, u = q['name'], q['t'], q['u']; c = st['cam']; K = st['K']
    if st['now'] != n:
        for k, (col, _, _) in st['sets'].items(): col.hide_render = k != n
        st['old'] = st['cv'].heaven(**LIGHT[n], old=st['old']); st['T'].haze(**AIR[n]); st['T'].finish(); st['now'] = n
    _, C, dust = st['sets'][n]
    if n == 'riders': C.set(.5 + tt * 1.7); loc = (-2.5 + .5 * u, -7.5 + 1.0 * u, 8.0 + .25 * u); K.look(c, loc, (1.5, 26, 4.2)); c.data.lens = 30; c.data.dof.aperture_fstop = 5.6; c.data.dof.focus_distance = 20; dust(tt * 1.7 + 6, loc)
    else: C.set(.3 + tt * 1.1); z = float(steep(-.9, .6)); loc = (-1.0 + .15 * u, .4 + .35 * u, z + .62 + .20 * u); K.look(c, loc, (.35, 9., z + 7.0)); c.data.lens = 27; c.data.dof.aperture_fstop = 3.2; c.data.dof.focus_distance = 4.2; dust(tt + 5, loc)
    for a in C.actors:
        if 'on' in a: b = a['on']['o']; a['o'].location = b.location; a['o'].location.z += a['up'] + .03 * math.sin((tt * 1.7 + a['on']['q']['ph'] / 24) * 10.7); a['o'].rotation_euler = b.rotation_euler
        elif 'lean' in a: a['o'].rotation_euler.x = a['lean'] * math.cos(0)
    c.data.clip_end = 6000
