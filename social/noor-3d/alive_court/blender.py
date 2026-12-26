"""The courtyard of a mosque tonight in Ramadan: the imam alone in front, the men in straight rows behind, the women in their own rows behind the men, and all bow together (the trailer, 'It is coming back'; The Night of Decree).
Everybody is of today, nameless and seen from behind."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='rows', dur=2.7)]
SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': .75, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
W, Y0, Y1 = 11.2, -9.5, 16.4; BAY = 3.5
def load(name, path): s = importlib.util.spec_from_file_location(name, os.path.join(H, '..', path)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def arch(w, z0, z1, n=18):
    """half the outline of a pointed arch, from its foot to its tip: (distance from the middle, height)"""
    r = w * 1.32; a1 = math.acos((r - w) / r); k = (z1 - z0) / (r * math.sin(a1)); return [(r * math.cos(a) - (r - w), z0 + k * r * math.sin(a)) for a in np.linspace(0, a1, n)]
def arcade(K, m, L, bays, top=5.6, w=1.32, foot=2.35, tip=3.95):
    """one wall of open pointed arches, as an outline from left to right"""
    p = [(-L / 2, 0)]; b = L / bays
    for i in range(bays): c = -L / 2 + b * (i + .5); A = arch(w, foot, tip); p += [(c - w, 0)] + [(c - x, z) for x, z in A] + [(c + x, z) for x, z in A[::-1]][1:] + [(c + w, 0)]
    return p + [(L / 2, 0), (L / 2, top), (-L / 2, top)]
class Lamps:
    """glass lamps on chains, hanging in the arches; they swing a little"""
    def __init__(s, K, P, power=40.):
        g = K.mat('lampglass', '#ffd9a0', .2, emit=5.5); b = K.mat('lampbrass', '#a87a35', .35, .9); s.o = []; me = None
        for i, (x, y, z, lit) in enumerate(P):
            e = K.empty('lamp', (x, y, z + 1.0)); 
            if me is None: me = [K.lathe('glass', [(.0, -.17), (.05, -.165), (.10, -.10), (.105, -.03), (.075, .04), (.10, .11)], g, 28).data, K.lathe('brass', [(.0, -.21), (.03, -.20), (.02, -.17)], b, 20).data, K.lathe('ring', [(.098, .10), (.112, .115), (.098, .13)], b, 28).data, K.lathe('chain', [(.006, .12), (.006, 1.0)], b, 6).data]; [setattr(o, 'hide_render', True) for o in list(bpy_.data.objects) if o.name.split('.')[0] in ('glass', 'brass', 'ring', 'chain')]
            for d in me: o = K.add('l', d, par=e, loc=(0, 0, -1.0))
            if lit: q = K.point((0, 0, -1.02), power, '#ffb468', .10, par=e)
            s.o.append((e, i))
    def __call__(s, t):
        for e, i in s.o: e.rotation_euler = (.025 * math.sin(t * 1.3 + i), .02 * math.sin(t * 1.1 + i * 2), 0)
def build(bpy, ctx):
    global bpy_; bpy_ = bpy; import cast, town as T, wear, mathutils; nt = load('nt', 'alive_night/blender.py'); cv = load('cv', 'alive_caravan/set.py'); from kit3d import Kit, tile
    K = Kit(bpy); C = cast.Cast(); g = np.random.default_rng(3); cv.heaven(sun=(-.5, -.6), high=.7, power=.55, warm=(.50, .64, 1.), glow=0.); nt.night(bpy, bpy.context.scene.world); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .62
    st = tile(K, 'stone', 'beige_wall_001', 2.6, '#ecd9ba', bump=1.); st2 = tile(K, 'stone2', 'plaster_stone_wall_01', 2.2, '#e2c9a2', bump=1.2); fl = tile(K, 'marble', 'marble_01', 1.8, '#e9dfcf', rough=.28); wood = tile(K, 'wood', 'dark_wood', .9, '#8a5a34'); dark = K.mat('dark', '#1a110b', .9); trim = K.mat('trim', '#3f6f66', .35)
    K.box('floor', (60, 70, .2), fl, 0, loc=(0, 3, -.1))
    LY = Y1 - Y0; nb = 7
    for s in (-1, 1):  # the two long sides
        o = K.flat('side', [arcade(K, st, LY, nb)], .55, .02, st); o.rotation_euler = (math.pi / 2, 0, math.pi / 2); o.location = (s * W, (Y0 + Y1) / 2, 0)
        K.box('back', (.3, LY + 8, 5.6), st2, 0, loc=(s * (W + 3.6), (Y0 + Y1) / 2, 2.8)); K.box('roof', (4.2, LY + 8, .3), st, .03, loc=(s * (W + 1.8), (Y0 + Y1) / 2, 5.6)); K.box('band', (.12, LY, .30), trim, .01, loc=(s * (W - .28), (Y0 + Y1) / 2, 4.75)); [K.box('merlon', (.30, .46, .55), st, .03, loc=(s * (W + .02), y, 6.0)) for y in np.arange(Y0 + .4, Y1, .92)]
    o = K.flat('front', [arcade(K, st, 2 * W, 5, top=6.6, w=1.5, foot=2.6, tip=4.5)], .6, .02, st); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, Y1, 0); K.box('band', (2 * W, .12, .34), trim, .01, loc=(0, Y1 - .32, 5.55)); K.box('frontback', (2 * W + 8, .3, 6.6), st2, 0, loc=(0, Y1 + 5.0, 3.3)); K.box('frontroof', (2 * W + 7.9, 5.6, .3), st, .03, loc=(0, Y1 + 2.7, 6.6)); [K.box('end', (.3, 5.2, 6.6), st, 0, loc=(q * (W + 3.75), Y1 + 2.6, 3.3)) for q in (-1, 1)]; [K.box('wing', (3.9, .5, 6.6), st, .02, loc=(q * (W + 1.95), Y1, 3.3)) for q in (-1, 1)]; [K.box('merlon', (.46, .30, .60), st, .03, loc=(x, Y1, 7.0)) for x in np.arange(-W + .3, W, .92)]
    n = K.flat('niche', [arcade(K, st, 3.4, 1, top=4.6, w=.95, foot=2.1, tip=3.5)], .35, .03, tile(K, 'niche', 'marble_01', 1.1, '#cfe0d6', rough=.3)); n.rotation_euler = (math.pi / 2, 0, 0); n.location = (0, Y1 + 4.7, 0); K.box('nichein', (2.2, .1, 4.), K.mat('tiles', '#2f5a5c', .85), 0, loc=(0, Y1 + 4.86, 1.9))
    dome = K.lathe('dome', [(3.3 * math.cos(a) * (1 + .06 * math.sin(3 * a)), 3.5 * math.sin(a)) for a in np.linspace(0, 1.45, 30)] + [(.22, 3.72), (.10, 4.0), (.14, 4.2), (.03, 4.5), (0, 4.7)], st, 90); dome.location = (0, Y1 + 9, 8.0); K.lathe('drum', [(3.45, -1.8), (3.45, 0), (3.2, .02)], st2, 90).location = (0, Y1 + 9, 8.0)
    mi = K.lathe('minaret', [(1.35, 0), (1.35, 11.0), (1.5, 11.2), (1.9, 11.7), (1.9, 12.0), (1.82, 12.02), (1.82, 12.7), (1.76, 12.7), (1.76, 12.05), (1.0, 12.05), (.98, 15.6), (1.2, 15.8), (1.2, 16.0), (1.0, 16.05), (.75, 16.9), (.30, 17.9), (.05, 18.6), (.05, 19.3), (0, 19.3)], st, 60); mi.location = (15.6, Y1 + 8.5, 0)
    for a in np.linspace(0, 2 * math.pi, 9)[:-1]: K.point((15.6 + 1.6 * math.cos(a), Y1 + 8.5 + 1.6 * math.sin(a), 12.25), 26, '#ffb060', .12)
    # carpets, one strip for every row
    MEN = [10.1 - 1.32 * i for i in range(6)]; WOMEN = [-.35 - 1.32 * i for i in range(5)]; rows = [(12.7, 0)] + [(y, 1) for y in MEN] + [(y, 2) for y in WOMEN]
    x = cast.Net('carpet', .95); u = x.n('TexCoord'); s_ = x.n('SeparateXYZ'); x.l(u.outputs['UV'], s_.inputs[0]); rug = x.tex(cast.TEX + 'rug-red.jpg', vec=u.outputs['UV']).outputs[0]; v = x.n('Math', operation='PINGPONG'); x.l(s_.outputs[1], v.inputs[0]); v.inputs[1].default_value = .5; e = x.ramp(v.outputs[0], [(.0, (1, 1, 1)), (.115, (1, 1, 1)), (.118, (0, 0, 0)), (1, (0, 0, 0))]); c = x.mul(x.ramp(x.noise(T.pos(x, 1.), 5., 7), [(.3, (.20, .022, .020)), (.7, (.30, .040, .032))]), rug, e, 'MIX'); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(x.noise(T.pos(x, 1.), 260, 2), .004), x.p.inputs['Normal'])
    for y, k in rows: w = .75 if k == 0 else 9.7; P = np.array([[(-w, y - .86, .012), (w, y - .86, .012)], [(-w, y + .42, .012), (w, y + .42, .012)]]); gv = wear.grid(P, 'x', False, (2 * w / 1.28, 1)); me = bpy.data.meshes.new('carpet'); me.from_pydata(gv[0].tolist(), [], [tuple(int(q) for q in f) for f in gv[1]]); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', np.array(gv[2], np.float32).reshape(-1)); me.materials.append(x.m); K.add('carpet', me)
    # the people: shoulder to shoulder, feet on one line
    soft = [(1, 1, 1), (.92, .86, .74), (.70, .78, .86), (.80, .74, .66), (.62, .68, .60), (.97, .97, 1.), (.55, .55, .62)]; SO = [(.05, .05, .055), (.55, .53, .50), (.16, .17, .20), (.70, .68, .64)]
    def one(who, x_, y, late): i = int(g.integers(1000)); C.add('now-' + who, 'bow', (), at=(x_, y, 0), face=180 + g.normal() * 1.2, phase=int(round(-late * 24)), size=g.uniform(.955, 1.03), smooth=1 if y < 3 else 0, coat=soft[i % 7] if who in ('kameez', 'thobe', 'scarf', 'shirt', 'hood') else (1, 1, 1), socks=(*SO[i % 4], 1.))
    one('kameez', 0, 12.7, -14 / 24)
    for r, y in enumerate(MEN + WOMEN):
        fem = r >= len(MEN); n = 27; order = ['scarf', 'abaya', 'scarf', 'girl', 'abaya', 'scarf'] if fem else ['kameez', 'shirt', 'thobe', 'hood', 'kameez', 'thobe', 'shirt', 'kameez', 'thobe', 'hood', 'boy']
        for j in range(n):
            who = order[int(g.integers(len(order)))]
            if who in ('girl', 'boy') and j in (n // 2 - 1, n // 2, n // 2 + 1): who = 'scarf' if fem else 'kameez'
            one(who, (j - (n - 1) / 2) * .68 + g.normal() * .012, y - .10 + g.normal() * .012, [-8, -6, -5, -3][int(g.integers(4))] / 24)
    print('people', len(C.actors), 'sets', len(C.sets), flush=True)
    b = LY / nb; P = [(s * (W + .0), Y0 + b * (i + .5), 2.95, 1) for s in (-1, 1) for i in range(nb)] + [(-W + 2 * W / 5 * (i + .5), Y1, 3.3, 1) for i in range(5)] + [(x_, Y1 + 2.8, 3.4, 1) for x_ in (-5, 0, 5)]; L = Lamps(K, P)
    bulb = K.mat('bulb', '#ffd08a', .3, emit=16); cord = K.mat('cord', '#15110d', .8); bm = K.lathe('bulb0', [(0, -.045), (.028, -.030), (.034, 0), (.022, .03), (.012, .05), (0, .05)], bulb, 12); bm.hide_render = True; S = []
    for i, y in enumerate((-7.5, -3.6, .3, 4.2, 8.1, 12.)):  # strings of small lights from side to side
        k = np.linspace(-1, 1, 29); X = k * (W - .2); Z = 5.05 - 1.05 * (1 - k ** 2) + 0 * k; T.put([wear.tube(np.stack([X, 0 * X, Z], 1), .008, 'rope', 5)], 'cord', (0, y, 0)); S.append((y, [K.add('b', bm.data, loc=(a, y, z - .05)) for a, z in zip(X[1:-1], Z[1:-1])], X[1:-1], Z[1:-1])); [K.point((a, y, 4.0), 52, '#ffc98c', .5) for a in (-5.5, 0, 5.5)]
    for x_, y, z, tx, ty, tz, w_, sz in ((0, Y1 + 1.0, 7.2, 0, Y1 + 9, 10.5, 900, 1.2), (-7, Y1 + 3, 7.2, 0, Y1 + 9, 10., 500, 1.), (11.5, Y1 + 3.5, 7.2, 15.6, Y1 + 8.5, 11, 700, 1.), (0, Y1 + 3.2, .5, 0, Y1 + 4.9, 2.6, 60, .5), (0, Y1 - 2.2, 6.4, 0, Y1 - 4.2, 0, 120, 1.)): K.area((x_, y, z), (tx, ty, tz), sz, w_, '#ffb870')
    T.haze(col=(.050, .050, .070), far=300., most=.6, power=.8); T.finish(); return dict(K=K, C=C, L=L, cam=K.cam(26, 5.6))
def frame(bpy, ctx, st, i, t):
    u = t / 2.7; e = u * u * (3 - 2 * u); c = st['cam']; loc = (-2.6 + 1.5 * e, -12.4 + 2.6 * e, 9.4 - .6 * e); st['K'].look(c, loc, (.4 - .3 * e, 9.0, 1.7)); c.data.lens = 25; c.data.dof.aperture_fstop = 8; c.data.dof.focus_distance = 16; c.data.clip_end = 4000; st['C'].set(t + .75); st['L'](t)
