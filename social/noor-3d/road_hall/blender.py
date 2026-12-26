"""The palace of the king of Aksum in Africa, about the year 615 (The Road, 'Across the water'), built the way the ruins and the carved stones of Aksum show it: courses of stone with beams between them, beam ends that stand out in rows, square pillars, high windows, tall carved stones outside.
The king, the young man who speaks, the bishops and the two envoys are never shown and nothing stands for them; guards only, nameless, several together, from behind or with the cloth across the face. No cross, no throne."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('road', 'hall'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .6, 'max_bounces': 6, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft; TV = ('turban', 'veil')
W, Q, H = 6., 10., 6.1; PY = [-8, -4.8, -1.6, 1.6, 4.8, 8.]; OUT = 300.
DAY = dict(sun=(.86, -.16), high=.86, power=9., warm=(1., .84, .62), sky=(.20, .38, .70), low=(.92, .78, .58), mid=(.66, .70, .72), glow=1.4); GOLD = dict(sun=(-.80, -.52), high=.40, power=9., warm=(1., .66, .38), sky=(.17, .30, .56), low=(1., .66, .38), mid=(.66, .56, .52), glow=1.6)
DUSK = dict(sun=(-.95, .10), high=.10, power=.5, warm=(1., .46, .24), sky=(.022, .050, .14), low=(.50, .24, .14), mid=(.13, .14, .25), gain=.8, glow=.5); MORN = dict(sun=(-.28, -.95), high=.40, power=9., warm=(1., .74, .48), sky=(.18, .34, .62), low=(1., .76, .50), mid=(.68, .66, .62), glow=1.6)
#        light, exposure, windows (area lights), lamps, door leaves (degrees), guards
SHOW = {'outside': (dict(MORN, sun=(.62, -.62), high=.52), .25, 0, 0, 0, 0), 'leather': (DAY, .75, 1., 1, 0, 1), 'court': (DAY, .85, 1., 1, 0, 1), 'guards': (DAY, .85, 1., 1, 0, 1), 'pillars': (DAY, .85, 1., 1, 0, 1), 'lamps': (DUSK, 1.0, .05, 1, 0, 0), 'still': (GOLD, .75, .25, 0, 0, 0), 'floor': (GOLD, 1.75, .35, 0, 0, 0), 'lamp': (DUSK, .95, .05, 2, 0, 0), 'gifts': (MORN, .45, .6, 0, 96, 0), 'morning': (MORN, .45, .5, 0, 1, 0)}
def courses(p0, p1, zs, gaps=(), step=.62, seed=1):
    """beams laid along a wall between the courses of stone, and the round ends of cross beams that stand out in rows. gaps: (from, to, sill, head)"""
    import town as T, wear; p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = np.array([d[1], -d[0]]); a = math.degrees(math.atan2(d[1], d[0])); P = []; g = np.random.default_rng(seed)
    for z in zs:
        cut = sorted((q[0] - .1, q[1] + .1) for q in gaps if q[2] - .1 < z < q[3] + .1); x = 0.; seg = []
        for c0, c1 in cut: seg.append((x, c0)); x = c1
        seg.append((x, L))
        for s0, s1 in seg:
            if s1 - s0 < .1: continue
            m = p0 + d * (s0 + s1) / 2 + n * .035; P += T.moved([T.box((0, 0, 0), (s1 - s0, .12, .15), 'beam')], (*m, z), a)
            for k in range(int((s1 - s0) / step)):
                q = p0 + d * (s0 + step * (k + .5)) + n * .12; P += T.moved([wear.sack((0, 0, 0), (.17, .26, .17), 'beam', int(g.integers(99)), sag=0, n=10, m=16, e=.35)], (*q, z + (.16 if z < 3.4 else -.16)), a)
    return P
def pillar(x, y, h=5.25, w=.60, m='slab'):
    import town as T; B = lambda z, a, b: T.box((x, y, z + b / 2), (a, a, b), m); return [B(0, w + .34, .20), B(.20, w + .18, .16), B(.36, w, h - .86), B(h - .50, w + .12, .12), B(h - .38, w + .30, .16), B(h - .22, w + .52, .22)]
def build(bpy, ctx):
    import cast, town as T, wear, things as I; from kit3d import Kit, tile, prop; K = Kit(bpy); I.mats(); M = stage.load('cv', 'alive_caravan/set.py'); ns = stage.load('nightset', 'alive_night/blender.py'); R = stage.load('room_', 'films/room.py'); g = np.random.default_rng(4); st = dict(K=K, T=T, M=M, now=None, sky=M.heaven(**DAY))
    T._t['course'] = tile(K, 'course', 'plaster_stone_wall_01', 2.2, '#e2d2bd', bump=2.2, sat=.7); T._t['slab'] = tile(K, 'slab', 'sandstone_cracks', 1.7, '#e6dccd', bump=1.0, sat=.42); T._t['paving'] = tile(K, 'paving', 'stone_floor', 2.4, '#c9bba8', rough=.36, bump=1., sat=.7); T._t['beam'] = tile(K, 'beam', 'dark_wood', 1.3, '#9a6a45', bump=1.); T._t['planks'] = tile(K, 'planks', 'weathered_brown_planks', 1.8, '#8a6244', bump=1.)
    for k, c in enumerate(((.40, .22, .11), (.52, .31, .16), (.30, .15, .08), (.44, .27, .15))):  # the end of a roll of leather: layer on layer
        x = cast.Net('spiral%d' % k, .7); u = x.n('TexCoord'); w = x.n('TexWave'); w.wave_type = 'RINGS'; w.rings_direction = 'X'; w.inputs['Scale'].default_value = 26.; w.inputs['Distortion'].default_value = 1.2; x.l(u.outputs['Object'], w.inputs[0]); x.l(x.ramp(w.outputs[1], [(.25, tuple(q * .18 for q in c)), (.6, c)]), x.p.inputs['Base Color']); T._t['spiral%d' % k] = x.m
    clear = lambda P: [p for p in P if p[3] != 'inside']; hi = [(10 - y - .42, 10 - y + .42, 3.95, 5.05) for y in (-6.4, -3.2, 0., 3.2, 6.4)]; hw = [(y + 10 - .42, y + 10 + .42, 3.95, 5.05) for y in (-6.4, -3.2, 3.2, 6.4)]; low = (9.0, 11.2, .75, 3.35); nic = (14.30, 14.92, 1.28, 1.98); dr = (W - 1.35, W + 1.35, -1, 3.9)
    A, B_, C_, D_ = (-W, Q), (W, Q), (W, -Q), (-W, -Q); P = clear(T.wall(A, B_, -.2, H, 'course', (), 3, .7, .03, .2, 0)) + clear(T.wall(B_, C_, -.2, H, 'course', hi, 4, .7, .03, .2, 0)) + clear(T.wall(C_, D_, -.2, H, 'course', [dr], 5, .9, .03, .2, 0)) + clear(T.wall(D_, A, -.2, H, 'course', hw + [low, nic], 6, .7, .03, .2, 0)); T.put(P, 'hallwall')
    y0 = -Q + nic[0]; T.put([wear.grid(np.array([[(-W - .34, y0 - .1, nic[2] - .1), (-W - .34, y0 + .75, nic[2] - .1)], [(-W - .34, y0 - .1, nic[3] + .1), (-W - .34, y0 + .75, nic[3] + .1)]], float), 'course')], 'nicheback')
    zs = (.95, 2.05, 3.25, 3.72, 5.32); T.put(courses(A, B_, zs, (), .62, 1) + courses(B_, C_, zs, hi, .62, 2) + courses(C_, D_, zs, [dr], .62, 3) + courses(D_, A, zs, hw + [(low[0] - .35, low[1] + .35, 0, 3.8), nic], .62, 4), 'courses')
    P = []
    for y in PY: P += pillar(-2.95, y) + pillar(2.95, y)
    T.put(P, 'pillars', smooth=False); P = [T.box((sx * 2.95, 0, 5.42), (.42, 2 * Q, .36), 'beam') for sx in (-1, 1)] + [T.box((0, y, 5.76), (2 * W, .26, .32), 'beam') for y in np.arange(-9.6, 9.7, .8)] + [T.box((x, 0, 5.80), (.14, 2 * Q, .16), 'beam') for x in np.arange(-5.4, 5.5, .9)] + [T.box((0, 0, 5.97), (2 * W + 1, 2 * Q + 1, .08), 'planks')]
    for a in ((low[0], low[1], low[2], low[3], 0),): P += [T.box((-W - .02, -Q + a[0] - .08, (a[2] + a[3]) / 2), (.30, .16, a[3] - a[2] + .3), 'beam'), T.box((-W - .02, -Q + a[1] + .08, (a[2] + a[3]) / 2), (.30, .16, a[3] - a[2] + .3), 'beam'), T.box((-W - .02, -Q + (a[0] + a[1]) / 2, a[3] + .08), (.32, a[1] - a[0] + .5, .18), 'beam'), T.box((-W + .02, -Q + (a[0] + a[1]) / 2, a[2] - .05), (.42, a[1] - a[0] + .3, .12), 'beam')]
    P += [T.box((sx * 1.45, -Q - .05, 1.95), (.24, .5, 4.1), 'beam') for sx in (-1, 1)] + [T.box((0, -Q - .05, 4.05), (3.5, .5, .30), 'beam')]; T.put(P, 'timber', smooth=False)
    X, Y = np.meshgrid(np.linspace(-W - .4, W + .4, 90), np.linspace(-Q - .9, Q + .4, 150)); K.grid('hallfloor', X, Y, .006 * T.nz(X * .8, Y * .8, 4), T.mat('paving')); T.put([T.box((0, 8.9, .11), (2 * W, 2.6, .22), 'slab'), T.box((0, 9.1, .33), (2 * W, 1.9, .22), 'slab')], 'dais', smooth=False)
    U, V = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(-1, 1, 240)); k = V * 8.2 - .9; T.put([wear.grid(np.stack([U * 1.12 + .02 * np.sin(k), k, .018 + .006 * T.nz(U * 2, k * 1.3, 6) + .014 * np.exp(-((k + 3.2 + .3 * U) / .10) ** 2)], -1), 'rug', False, (3, 16))], 'runner')
    Z = T.Winds(); st['W'] = Z; Z.add(T.hanging(-5.6, 9.35, -2.0, 9.35, 5.0, 4.5, 9, .10, 3, .10, 90, 40), 'dye-madder', (3, 4)); Z.add(T.hanging(-2.1, 9.45, 2.1, 9.45, 5.0, 4.5, 10, .10, 5, .10, 90, 40), 'dye-saffron', (3, 4)); Z.add(T.hanging(2.0, 9.35, 5.6, 9.35, 5.0, 4.5, 9, .10, 7, .10, 90, 40), 'dye-madder', (3, 4))
    Z.add(T.hanging(-W + .20, -1.32, -W + .20, .22, 3.62, 3.35, 7, .085, 6, .55, 110, 90), 'dye-cream', (2, 4)); Z.add(T.hanging(-W + .20, 1.22, -W + .20, 1.62, 3.62, 3.35, 4, .085, 8, .16, 60, 60), 'dye-cream', (1, 4)); T.put([wear.tube([(-W + .16, -1.5, 3.63), (-W + .16, 1.7, 3.63)], .028, 'brass', 10)], 'rod')  # a white curtain before the low window
    st['lv'] = []  # the two leaves of the door open to the outside
    for sx in (-1, 1):
        e = K.empty('leaf', (sx * 1.33, -Q - .28, 0)); L = [T.box((-sx * (.11 + .213 * i), 0, 1.93), (.205, .07, 3.84), 'planks') for i in range(6)] + [T.box((-sx * .65, .06, z), (1.24, .06, .16), 'beam') for z in (.5, 1.9, 3.3)] + [T.box((-sx * (.22 + .43 * i), .10, z), (.06, .04, .06), 'darkiron') for i in range(3) for z in (.5, 1.9, 3.3)]; o = T.put(L, 'leafwood', smooth=False); o.parent = e; st['lv'].append((e, sx))
    # rolls of the best leather, brought as a present
    hx, hy = .10, 3.55; P = [T.box((hx, hy, .42), (1.9, .85, .06), 'planks'), *[T.box((hx + sx * .82, hy + sy * .32, .20), (.10, .10, .40), 'beam') for sx in (-1, 1) for sy in (-1, 1)], wear.sack((hx, hy, .455), (1.98, .93, .03), 'dye-indigo', 4, sag=0, e=.35)]; MT = ['hide', 'hide3', 'leather', 'hide2']; z = .47; n = 0
    a = np.linspace(-1, 1, 46); U, V = np.meshgrid(a, np.linspace(0, 1, 60)); ed = 1 + .10 * np.sin(V * 9 + 1) + .05 * np.sin(V * 21); out_ = np.clip((V - .42) / .10, 0, 1); T_ = wear.grid(np.stack([hx - .28 + U * .50 * ed, hy + .38 - V * 1.02 + .10 * out_ * np.clip((V - .42) * 2, 0, 1) * 0 + np.where(V > .83, (V - .83) * .72, 0), z + .012 + .008 * np.sin(U * 7 + V * 4) - np.where(V > .83, (V - .83) * 2.9, 0) + .018 * np.sin(U * 9) * (V > .83)], -1), 'hide3', False, (3, 3)); P.append(T_)  # one whole hide lies over the edge
    for r_, row in enumerate(((-.20, .02, .24), (-.09, .13))):
        for y in row:
            c_ = (hx - .30 + g.normal() * .03, hy + y * 1.0 + .06, z + .115 + .165 * r_); L_ = .92 + .06 * g.normal(); P += wear.roll(c_, L_, .096, MT[n % 4], 'spiral%d' % (n % 4), (1, .03 * g.normal(), 0), n)
            for e_ in (-.27, .29): P.append(wear.tube([(c_[0] + e_ + .004 * math.sin(b * 3), c_[1] + .103 * math.cos(b), c_[2] + .103 * math.sin(b)) for b in np.linspace(0, 2 * math.pi, 26)], .0075, 'rope', 6))
            n += 1
    P += T.moved(I.folded((0, 0, 0), .50, .46, 4, 'hide3', 0, 3, .034), (hx + .56, hy - .08, z), 6) + T.moved(I.folded((0, 0, 0), .46, .42, 3, 'hide2', 0, 8, .034), (hx + .57, hy - .06, z + .138), -8) + T.moved(I.folded((0, 0, 0), .42, .38, 2, 'leather', 0, 5, .034), (hx + .56, hy - .06, z + .242), 5) + I.satchel((hx + .52, hy - .74, .01), 16, 1.05, .9, 'leather') + T.jar((hx + .98, hy - .62, 0), .62, 'brass', 3, 2) + T.basket((hx - 1.15, hy - .55, 0), .24, .26, 'spice-saffron', 4); st['lea'] = T.put(P, 'leather'); st['h'] = (hx, hy)
    # lamps on tall stands
    def stand(x, y, h=1.35, k=1.): z = .02; return [wear.tube([(x + .26 * k * math.cos(a), y + .26 * k * math.sin(a), z), (x + .11 * k * math.cos(a), y + .11 * k * math.sin(a), h * .28), (x + .02 * math.cos(a), y + .02 * math.sin(a), h * .42)], .016, 'brass', 8) for a in (.5, 2.6, 4.7)] + [I.turn((x, y, h * .36), [(.001, 0), (.026, 0), (.034, .05), (.020, .10), (.017, .5 * h), (.030, .53 * h), (.018, .56 * h), (.020, h * .60), (.10, h * .64 - .012), (.115, h * .64), (.001, h * .64 - .006)], 'brass')]
    LP = [(-1.55, -5.9, 1.35), (1.5, -4.0, 1.25), (-1.6, -2.4, 1.4), (1.62, -.7, 1.35), (-1.5, .9, 1.25), (1.55, 2.5, 1.4), (-1.6, 5.9, 1.35), (1.6, 6.3, 1.3), (-4.6, 3.4, 1.3), (4.5, -2.2, 1.35), (4.6, 4.2, 1.3), (-4.4, -4.6, 1.35)]; P = []; st['L'] = []
    for i, (x, y, h) in enumerate(LP): P += stand(x, y, h); st['L'].append(ns.Lamp(K, (x, y, h * 1.0 + .002), 34., i * 2.1, 1.5, g.uniform(0, 6.3)))
    st['st'] = T.put(P, 'stands'); st['nl'] = ns.Lamp(K, (-W - .20, y0 + .30, nic[2] + .012), 15., 40, 1.75, .05)
    # guards along the pillars, in white with a coloured cloak
    C = cast.Cast(); st['C'] = C; D = ['cream', 'linen', 'cream', 'saffron', 'linen', 'cream']
    for i, y in enumerate((-6.4, -3.2, 0., 3.2, 6.4)):
        for sx in (-1, 1):
            for j, dy in enumerate((-.62, .62)): k = (i * 2 + (sx > 0) + j) % 2; C.add(['man', 'elder'][k], ['m_gestic_listen_neutral_01', 'm_idle_look_around_01'][k], TV, at=(sx * (2.62 + .04 * j), y + dy, 0), face=90 if sx < 0 else 270, phase=[0, 31, 67][(i + j) % 3], smooth=1, cloak=True, robe=D[(i + j) % 6], head=['cream', 'madder'][j], mantle=['madder', 'cream', 'teal'][i % 3], robes=0., mantles=float(i % 2))
    P = []  # their spears lean against the pillars
    for y in PY:
        for sx in (-1, 1):
            for j in range(3): a = y + (-.17 + .16 * j); b0 = (sx * 2.42 - sx * .16 * (j % 2), a - .10 + .05 * j, .01); b1 = (sx * 2.625, a, 2.28 + .05 * j); P += [wear.tube([b0, mix(b0, b1, .5), b1], .0135, 'pole', 8, uv=(1, 6)), wear.tube([b1, mix(b0, b1, 1.02), mix(b0, b1, 1.055), mix(b0, b1, 1.13)], [.014, .030, .026, .002], 'darkiron', 8, squash=.35)]
    T.put(P, 'spears')
    # daylight that comes in by the high windows and the door, never seen itself
    st['A'] = []
    for sx, ys in ((1, (-6.4, -3.2, 0., 3.2, 6.4)), (-1, (-6.4, -3.2, 3.2, 6.4))):
        for y in ys: o = K.area((sx * (W + .1), y, 4.5), (sx * 1.0, y, 1.2), .8, 135., '#ffe6c4', 1.05); o.visible_camera = False; st['A'].append((o, 135.))
    o = K.area((-W - .1, .10, 2.05), (0, .10, 1.4), 2.1, 150., '#ffd2a0', 2.5); o.visible_camera = False; st['A'].append((o, 150.)); st['lowin'] = o
    # wet spots on the stone: drops that fall one after the other
    dk = cast.Net('wet', .06); dk.p.inputs['Base Color'].default_value = (.045, .034, .026, 1); T._t['wet'] = dk.m; dd = cast.Net('drop', .02); dd.p.inputs['Transmission Weight'].default_value = 1.; dd.p.inputs['IOR'].default_value = 1.33; T._t['drop'] = dd.m; st['dr'] = []
    for i in range(9):
        x, y = 1.62 + g.normal() * .10, .35 + g.normal() * .085; a = np.linspace(0, 2 * math.pi, 40, endpoint=False); r = (.011 + .006 * g.random()) * (1 + .16 * np.sin(a * 3 + i) + .10 * np.sin(a * 7 + i * 2)); G_ = np.stack([np.stack([r * q * np.cos(a), r * q * np.sin(a), 0 * a + h], -1) for q, h in ((1.0, .0004), (.93, .0014), (.6, .0020), (.02, .0021))]); o = T.put([wear.grid(G_, 'wet', True)], 'wet', loc=(x, y, .009)); b = T.put([wear.sack((0, 0, 0), (.0062, .0062, .0084), 'drop', i, sag=0, n=12, m=16, e=1.)], 'drop'); st['dr'].append((o, b, x, y, .35 + i * .44 + .12 * g.random()))
    st['mo'] = R.motes(type('r', (), dict(K=K))(), 240, ((-4.5, 4.5), (-7, 7), (.6, 4.8)), .0035, 5)
    # what lies before the door: a terrace, trees, green hills after the rain
    X, Y = np.meshgrid(np.concatenate([-np.geomspace(4, 500, 60)[::-1], np.linspace(-3.9, 3.9, 60), np.geomspace(4, 500, 60)]), np.concatenate([np.linspace(-10.8, -40, 90), -np.geomspace(40.5, 600, 60)])); gz = lambda x, y: -.05 - .16 * np.clip(-y - 15, 0, 60) + .5 * T.nz(np.asarray(x) * .05, np.asarray(y) * .05, 3) * np.clip((-y - 15) / 10, 0, 1); T._t['meadow'] = tile(K, 'meadow', 'farm_soil', 3.5, '#7f9a3c', bump=1.); K.grid('meadow', X, Y, gz(X, Y), T.mat('meadow')); T.put([T.box((0, -12.4, -.10), (9, 3.4, .16), 'slab'), T.box((0, -14.6, -.24), (11, 1.4, .16), 'slab')], 'terrace', smooth=False)
    X, Y = np.meshgrid(np.concatenate([np.linspace(-7, -40, 90), -np.geomspace(40.5, 600, 60)]), np.concatenate([np.linspace(-10.7, 40, 110), np.geomspace(40.5, 500, 40)])); gw = lambda x, y: -.6 - .10 * np.clip(-x - 12, 0, 60) + .5 * T.nz(np.asarray(x) * .05, np.asarray(y) * .05, 5) * np.clip((-x - 10) / 10, 0, 1); K.grid('meadow', X, Y, gw(X, Y), T.mat('meadow'))
    for i in range(30):  # what the low window looks out on
        x, y = -26 - 70 * g.random(), g.uniform(-24, 34); m = prop(K, 'island_tree_02'); s_ = g.uniform(3.4, 6.4) / max(m['size']); K.add('tree', m, loc=(x, y, float(gw(x, y)) - .1), rot=(0, 0, g.uniform(0, 6.3))).scale = (s_,) * 3
    hl = stage.hills(150., 1300., .62, 11, (.46, .50, .30)); hl.location = (0, -60, -14); hl.visible_shadow = False; Gr = stage.load('hills_', 'cave_hills/blender.py').Grass; f = lambda x, y: float(gz(x, y)); st['gr'] = Gr(bpy, cast, 1500, lambda q, i: (q.normal() * 12, -16.5 - abs(q.normal()) * 11), 4, f); tr = [prop(K, n) for n in ('island_tree_02',) if prop(K, n)]
    for i in range(34):
        x, y = g.normal() * 34, -24 - 60 * g.random(); m = tr[i % len(tr)]; s = g.uniform(3.6, 6.8) / max(m['size'])
        if abs(x) < 5 and y > -45: continue
        K.add('tree', m, loc=(x, y, f(x, y) - .1), rot=(0, 0, g.uniform(0, 6.3))).scale = (s,) * 3
    # the palace from outside, and the tall carved stones
    ox = OUT; P = [T.box((ox, 0, .35 + .5 * i), (34 - 1.6 * i, 26 - 1.6 * i, .5), 'course') for i in range(4)]; tw = lambda x, y, w, d, h: (P.extend(sum((T.wall(a, b, 2.0, 2.0 + h, 'course', (), int(abs(x) * 7 + abs(y) * 3 + k) % 50, .4, .03, .5, 0) for k, (a, b) in enumerate((((x - w / 2, y - d / 2), (x + w / 2, y - d / 2)), ((x + w / 2, y - d / 2), (x + w / 2, y + d / 2)), ((x + w / 2, y + d / 2), (x - w / 2, y + d / 2)), ((x - w / 2, y + d / 2), (x - w / 2, y - d / 2))))), [])), P.append(T.box((x, y, 2.0 + h + .10), (w + .5, d + .5, .26), 'beam')), P.extend(sum((courses(a, b, [2 + z for z in np.arange(1.2, h, 1.3)], (), .8, k) for k, (a, b) in enumerate((((x - w / 2, y - d / 2), (x + w / 2, y - d / 2)), ((x + w / 2, y - d / 2), (x + w / 2, y + d / 2)), ((x - w / 2, y + d / 2), (x - w / 2, y - d / 2))))), [])))
    for x, y, w, d, h in ((ox - 11, -8, 6, 6, 11.5), (ox + 11, -8, 6, 6, 11.5), (ox, -5.5, 16, 7, 8.2), (ox, -8.6, 6, 3, 9.6), (ox - 11, 8, 6, 6, 11.5), (ox + 11, 8, 6, 6, 11.5)): tw(x, y, w, d, h)
    for x, y, w, h, z in ((ox, -10.12, 1.7, 3.0, 2.), *((ox + sx * a, b, .9, 1.4, c) for sx in (-1, 1) for a, b, c in ((11, -11.02, 5.4), (11, -11.02, 9.0), (5.4, -9.02, 5.6)))): P += [T.box((x, y, z + h / 2), (w + .36, .10, h + .30), 'beam'), T.box((x, y - .03, z + h / 2), (w, .10, h), 'inside')]
    P += [T.box((ox, -13.2 - .42 * i, 2.0 - .22 * (i + .5)), (7, .44, .22), 'slab') for i in range(9)]; 
    def stele(x, y, h, w):
        out = [T.box((x, y, .3), (w * 2, w * 1.7, .6), 'slab')]; n = int(h / 1.15); k = lambda z: 1 - .34 * z / h
        for i in range(n): z = .6 + h * (i + .5) / n; q = w * k(z); out += [T.box((x, y, z), (q, q * .62, h / n + .01), 'slab'), T.box((x, y - q * .31, z - h / n * .38), (q * 1.05, .10, .10), 'slab')] + [T.box((x + a * q, y - q * .315, z + .06), (q * .16, .05, h / n * .42), 'course') for a in (-.27, 0, .27)]
        z = .6 + h; q = w * k(h); a = np.linspace(0, math.pi, 24); f_ = np.stack([x + q * .62 * np.cos(a), 0 * a, z + q * .72 * np.sin(a)], -1); out.append(wear.grid(np.stack([f_ + [0, y - q * .30, 0], f_ + [0, y + q * .30, 0]]), 'slab')); out += [wear.grid(np.stack([f_ + [0, y + s * q * .30, 0], np.stack([x + 0 * a, 0 * a + y + s * q * .30, z + 0 * a], -1)]), 'slab') for s in (-1, 1)]; return out
    P += stele(ox - 19, -20, 17, 2.1) + stele(ox - 25.5, -15, 11, 1.7) + stele(ox + 21, -17, 13, 1.8) + stele(ox - 31, -23, 7, 1.3); T.put(P, 'palace', smooth=False); T.put([wear.sack((0, 0, 0), (.1, .1, .1), 'slab')], 'x', loc=(ox, 0, -5))
    X, Y = np.meshgrid(ox + np.concatenate([-np.geomspace(30, 280, 40)[::-1], np.linspace(-29.5, 29.5, 120), np.geomspace(30, 500, 40)]), np.concatenate([np.linspace(-60, 20, 160), np.geomspace(20.5, 500, 40)])); K.grid('field', X, Y, .10 * T.nz(X * .3, Y * .3, 3), T.mat('street')); h2 = stage.hills(170., 1300., .6, 14, (.46, .50, .30)); h2.location = (ox, 0, -4); h2.visible_shadow = False
    for i in range(26):
        x, y = ox + g.choice([-1, 1]) * g.uniform(15, 60), g.uniform(-16, 40); m = tr[i % len(tr)]; s = g.uniform(4, 7.5) / max(m['size'])
        if abs(x - ox) < 20 and y < 16: continue
        K.add('tree', m, loc=(x, y, -.1), rot=(0, 0, g.uniform(0, 6.3))).scale = (s,) * 3
    C2 = cast.Cast(); st['C2'] = C2
    for i, (w_, mv, x, y, fc, go, pr) in enumerate((('man', 'm_gestic_listen_neutral_01', -3.9, -17.2, 0, False, ('spear',)), ('elder', 'm_idle_look_around_01', 3.9, -17.2, 0, False, ('spear',)), ('man', 'm_walk_neutral', -2.2, -24, 176, True, ()), ('elder', 'm_walk_stroll_01', -1.0, -24.8, 178, True, ()), ('man', 'm_walk_slow_01', 5.5, -27, 200, True, ()), ('woman', 'f_walk_neutral', 7.5, -23, 262, True, ()), ('woman', 'f_walk_slow_01', 8.3, -23.7, 262, True, ()), ('elder', 'm_walk_neutral_02', -9.5, -22, 95, True, ()), ('donkey', 'walk', -11.0, -22.4, 95, True, ('panniers',)), ('elder', 'm_gestic_talk_neutral_01', 1.9, -21.5, 80, False, ()), ('man', 'm_gestic_listen_neutral_01', 3.0, -21.3, 262, False, ()))):
        C2.add(w_, mv, (TV if w_ in ('man', 'elder') else ()) + pr, at=(ox + x, y, 0), face=fc, go=go, phase=i * 7, smooth=1, **(dict(robe=D[i % 6], head=['cream', 'madder', 'linen'][i % 3], robes=0.) if w_ != 'donkey' else {}), **(dict(cloak=True, mantle='madder') if mv in ('m_gestic_listen_neutral_01', 'm_idle_look_around_01') else {}))
    st['hl'] = hl; st['h2'] = h2; st['dv'] = stage.load('mk', 'alive_market/set.py').Doves(12, (ox - 9, -14, 9), (ox + 12, -10, 14), 4., 1.6, 1.2, 6); st['nic'] = (-W, y0 + .31, nic[2]); st['cam'] = K.cam(30, 4.); return st
def cam(n, u, st):
    hx, hy = st['h']; e = S_(u)
    if n == 'outside': return dict(a=(OUT - 7.5, -33, 1.55), b=(OUT - 6.0, -31.2, 1.75), to=(OUT + 1.0, -8, 7.4), lens=25)
    if n == 'leather': return dict(a=(hx - 1.55, hy - 1.75, 1.16), b=(hx + .25, hy - 1.85, 1.06), to=(hx - .10, hy, .66), to2=(hx + .22, hy + .05, .66), lens=34, fs=2.8, sharp=1.85)
    if n == 'court': return dict(a=(-.55, -8.9, 1.55), b=(.25, -4.4, 1.75), to=(.1, 4., 2.3), lens=24, fs=5.6, sharp=7.)
    if n == 'guards': return dict(a=(4.35, -5.2, 1.62), b=(4.25, -2.6, 1.66), to=(-1.2, 1.4, 1.35), lens=34, fs=2.8, sharp=2.7)
    if n == 'pillars': return dict(a=(-1.25, -6.2, .85), b=(-.8, -5.0, 1.0), to=(1.2, 2.2, 1.6), to2=(1.1, 1.2, 4.9), lens=24, fs=5.6, sharp=6.)
    if n == 'lamps': return dict(a=(-.25, -6.6, 1.36), b=(.05, -4.9, 1.42), to=(.0, 3., 1.42), lens=34, fs=2.4, sharp=2.4, sharp2=5.6)
    if n == 'still': return dict(a=(-.95, -.75, 1.50), b=(-1.85, -.40, 1.60), to=(-W, .32, 1.92), lens=28, fs=4., sharp=(-W, .1, 1.9))
    if n == 'floor': return dict(a=(1.18, -.12, .36), b=(1.26, -.04, .30), to=(1.62, .36, .01), lens=42, fs=2.8)
    if n == 'lamp': x, y, z = st['nic']; return dict(a=(x + 1.75, y - .75, z + .42), b=(x + 1.15, y - .42, z + .34), to=(x - .1, y, z + .26), lens=36, fs=2.8, sharp=(x - .15, y, z + .1))
    if n == 'gifts': return dict(a=(hx + 1.5, hy + 1.9, 1.35), b=(hx + 1.2, hy + 1.7, 1.45), to=(hx - .4, hy - 2.2, .75), lens=28, fs=3.2, sharp=(hx, hy, .6))
    return dict(a=(.55, -4.4, 1.55), b=(.20, -6.6, 1.62), to=(-.05, -16, 1.75), lens=27, fs=5.6, sharp=5.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']; L, ex, win, lamps, door, guards = SHOW[n]
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['M'].heaven(old=st['sky'], **L); out = n in ('outside', 'gifts', 'morning'); T.haze(col=(.74, .78, .72) if out else (.10, .08, .07) if n in ('lamps', 'lamp') else (.80, .66, .50), far=1300. if out else 260., most=.75 if out else .60, power=.9); T.finish(); bpy.context.scene.view_settings.exposure = ex
        for o, p in st['A']: o.data.energy = p * win
        st['lowin'].data.energy = 150. * {'still': .30, 'floor': .5}.get(n, .25 * win)
        for l in st['L']: l.f.hide_render = l.l.hide_render = n not in ('leather', 'court', 'guards', 'pillars', 'lamps')
        st['nl'].f.hide_render = st['nl'].l.hide_render = n != 'lamp'; [setattr(a['o'], 'hide_render', not guards) for a in st['C'].actors]; [setattr(a['o'], 'hide_render', n != 'outside') for a in st['C2'].actors]; st['lea'].hide_render = n not in ('leather', 'gifts', 'court'); [setattr(o, 'hide_render', n != 'floor') for d in st['dr'] for o in d[:2]]
        for o in bpy.data.objects:
            if o.name.startswith('mote'): o.hide_render = n in ('outside', 'lamps', 'lamp', 'floor')
        [setattr(o[0], 'hide_render', n != 'outside') for o in st['dv'].o]; st['hl'].hide_render = n == 'outside'; st['h2'].hide_render = n != 'outside'
    loc = stage.aim(st['K'], st['cam'], S_(u) if n in ('pillars', 'still', 'lamps') else u, **cam(n, u, st)); st['cam'].data.clip_end = 5000; st['cam'].data.clip_start = .02; st['W'].set(t * (1. if n == 'still' else .5) + 2); st['mo'](t); st['gr'](t); k = st['L']
    for l in k: l(t); l.l.data.energy *= .55 if n in ('leather', 'court', 'guards', 'pillars') else 1.
    st['nl'](t)
    if guards: st['C'].set(tt * .8 + 1)
    if n == 'outside': st['C2'].set(tt + 1); st['dv'](tt + 1.)
    d = door if n != 'morning' else 4 + 92 * S_((tt - .5) / 2.9)
    for e, sx in st['lv']: e.rotation_euler.z = math.radians(-sx * -d)
    if n == 'morning': [setattr(o.data, 'energy', p * win * (.25 + .75 * S_((tt - .5) / 2.9))) for o, p in st['A']]
    if n == 'floor':
        for o, b, x, y, a in st['dr']: h = 1.4 - 4.9 * max(0, tt - a + .53) ** 2; b.location = (x, y, h) if tt > a - .53 and h > .012 else (0, 0, -9); s = S_((tt - a) / .10); o.scale = (max(.001, s),) * 3; o.hide_render = tt < a
