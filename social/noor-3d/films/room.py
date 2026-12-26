"""A house of old Makkah from within: one room of stone and clay with a ceiling of palm trunks, a door to a small yard, a window, niches; a poor house, a crowded one and a warm one are the same walls with other things in them. Nobody is ever in it, and nothing in it stands for anybody."""
import math
import numpy as np
import stage
W, Q, H = 3.0, 2.5, 2.75; DOOR = (1.55, 2.60, 1.98)  # along the east wall from the north corner
WIN = (1.35, 1.90, 1.42, 2.02); NICHE = [(3.35, 3.95, 1.05, 1.62), (4.55, 5.15, 1.05, 1.62)]  # along the north wall from the west corner
class Room:
    def __init__(s, bpy, seed=5):
        import cast, town as T, wear, things as I; from kit3d import Kit, prop
        s.b, s.T, s.I, s.wear, s.cast = bpy, T, I, wear, cast; s.K = Kit(bpy); s.C = cast.Cast(); s.W = T.Winds(); s.S = []; s.nt = stage.load('nightset', 'alive_night/blender.py'); s.cv = stage.load('cv', 'alive_caravan/set.py'); s.g = np.random.default_rng(seed); I.mats(); s.sets = {}; bpy.context.scene.cycles.transparent_max_bounces = 24
        m = T.mat('house3').copy(); m.name = 'innerwall'; t = m.node_tree; b = t.nodes['Principled BSDF'].inputs['Base Color']; f = b.links[0].from_socket; q = t.nodes.new('ShaderNodeVectorMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = (1.75, 1.72, 1.62); t.links.new(f, q.inputs[0]); t.links.new(q.outputs[0], b); T._t['innerwall'] = m  # washed with lime, so that the room is bright
        clear = lambda P: [p for p in P if not (p[3] == 'inside')]; P = clear(T.wall((-W, Q), (W, Q), -.2, H + .2, 'innerwall', [WIN, *NICHE], 3, .34, .035, .10, .0)) + clear(T.wall((W, Q), (W, -Q), -.2, H + .2, 'innerwall', [(DOOR[0], DOOR[1], -1, DOOR[2])], 5, .34, .035, .10, .0)) + T.wall((W, -Q), (-W, -Q), -.2, H + .2, 'innerwall', (), 7, .34, .035, .12, .0) + T.wall((-W, -Q), (-W, Q), -.2, H + .2, 'innerwall', (), 9, .34, .035, .12, .0)
        for a, b, z0, z1 in NICHE: P.append(wear.grid(np.array([[(-W + a - .05, Q + .27, z0 - .05), (-W + b + .05, Q + .27, z0 - .05)], [(-W + a - .05, Q + .27, z1 + .05), (-W + b + .05, Q + .27, z1 + .05)]], float), 'innerwall'))
        P += [T.box((sx * (W + .16), sy * (Q + .16), H / 2), (.44, .44, H + .6), 'innerwall') for sx in (-1, 1) for sy in (-1, 1)]; T.put(P, 'walls'); X, Y = np.meshgrid(np.linspace(-W - .3, W + 7, 150), np.linspace(-Q - .3, Q + 2, 110)); s.floor = lambda x, y: float(.012 * T.nz(np.asarray(x) * 1.3, np.asarray(y) * 1.3, 4) + .004 * T.nz(np.asarray(x) * 6, np.asarray(y) * 6, 5)); s.K.grid('floor', X, Y, .012 * T.nz(X * 1.3, Y * 1.3, 4) + .004 * T.nz(X * 6, Y * 6, 5) - .10 * np.clip((X - W) / .3, 0, 1), T.mat('street'))
        B = []  # the ceiling: trunks from wall to wall, branches of palm laid across them, clay on top
        for i, x_ in enumerate(np.linspace(-W + .35, W - .35, 8)): B.append(wear.tube([(x_, -Q - .05, H - .10), (x_ + .02, 0, H - .115), (x_ - .01, Q + .05, H - .10)], .075 + .012 * math.sin(i * 2.3), 'pole', 14, uv=(1, 5)))
        for i, y_ in enumerate(np.linspace(-Q, Q, 118)): B.append(wear.tube([(-W - .05, y_, H - .012), (0, y_ + .012 * math.sin(i * 1.7), H - .008), (W + .05, y_, H - .012)], .021 + .004 * math.sin(i * 2.9), 'mat', 6, uv=(1, 14)))
        T.put(B, 'ceiling'); T.put([T.box((0, 0, H + .16), (2 * W + .9, 2 * Q + .9, .26), 'roof')], 'top')
        T.put([wear.tube([(-W + (WIN[0] + WIN[1]) / 2, Q + .16, WIN[2] - .02), (-W + (WIN[0] + WIN[1]) / 2, Q + .16, WIN[3] + .02)], .016, 'palmwood', 8), T.box((-W + (WIN[0] + WIN[1]) / 2, Q + .10, WIN[3] + .06), (WIN[1] - WIN[0] + .36, .30, .10), 'palmwood')], 'winbar')
        y1, y0 = Q - DOOR[0], Q - DOOR[1]; T.put([T.box((W + .10, y1 + .05, DOOR[2] / 2), (.18, .10, DOOR[2] + .1), 'palmwood'), T.box((W + .10, y0 - .05, DOOR[2] / 2), (.18, .10, DOOR[2] + .1), 'palmwood'), T.box((W + .10, (y0 + y1) / 2, DOOR[2] + .07), (.24, 1.5, .14), 'palmwood'), T.box((W + .14, (y0 + y1) / 2, .02), (.22, 1.05, .07), 'palmwood')], 'frame')
        s.door = s.K.empty('door', (W + .20, y1 - .01, 0)); L = []; w = DOOR[1] - DOOR[0] - .03  # hung on its north side, opens into the yard
        for i in range(6): L.append(T.box((0, -w / 6 * (i + .5), DOOR[2] / 2), (.045, w / 6 - .008, DOOR[2] - .05), 'door'))
        for z in (.35, 1.0, 1.65): L.append(T.box((-.04, -w / 2, z), (.04, w - .06, .10), 'door'))
        o = T.put(L, 'leaf'); o.parent = s.door; P = []  # the yard: a low wall, a jar, firewood
        P += [p for p in T.wall((W + 3.6, 5.5), (W + 3.6, -5.5), -.4, 1.75, 'house', (), 13, .4, .06, .12, .10)] + [p for p in T.wall((-6, Q + 3.1), (W + 3.6, Q + 3.1), -.4, 2.1, 'house2', (), 17, .4, .06, .2, .10)]
        T.put(P, 'yardwall').visible_shadow = False; P = T.jar((W + 1.2, 1.75, -.10), .72, 'clay', 3, 0) + T.jar((W + 1.75, 1.95, -.10), .52, 'clay', 5, 1) + [wear.tube([(W + 2.6 + .1 * i, -1.6 - .04 * i, .0 + .07 * (i % 4)), (W + 2.5 + .1 * i, -.6 - .03 * i, .02 + .07 * (i % 4))], .028, 'pole', 7, uv=(1, 2)) for i in range(11)]; T.put(P, 'yard')
        G_ = np.meshgrid(np.linspace(W + 3.4, 120, 30), np.linspace(-90, 90, 40)); s.K.grid('far', G_[0], G_[1], 0 * G_[0] - .12, T.mat('street')); s.hill = stage.hills(120., 900., .55); g = s.g
        for i in range(9): w_, d_, h_ = g.uniform(5, 8), g.uniform(5, 8), g.choice([3.2, 3.8, 5.8]); x_, y_ = W + 9 + 8 * (i // 3) + g.uniform(-1, 1), -16 + 11 * (i % 3) + g.uniform(-2, 2); T.put(T.house(x_, y_, x_ + w_, y_ + d_, h_, 700 + i, 'w', None, i > 5), 'home').visible_shadow = False
        for i in range(5): w_ = g.uniform(5, 8); x_ = -12 + 7 * i; T.put(T.house(x_, Q + 8, x_ + w_, Q + 14, g.choice([3.4, 5.8]), 720 + i, 's'), 'home').visible_shadow = False
        # light that comes in by the openings, never seen itself
        s.sky = None; D = bpy.data.lights.new('in', 'AREA'); D.shape = 'RECTANGLE'; D.size = .95; D.size_y = 1.8; o = s.K.add('in', D, loc=(W + .30, (y0 + y1) / 2, 1.02)); o.rotation_euler = (0, math.pi / 2, 0); o.visible_camera = False; s.din = o; D = bpy.data.lights.new('win', 'AREA'); D.shape = 'RECTANGLE'; D.size = .5; D.size_y = .55; o = s.K.add('win', D, loc=(-W + (WIN[0] + WIN[1]) / 2, Q + .30, (WIN[2] + WIN[3]) / 2)); o.rotation_euler = (-math.pi / 2, 0, 0); o.visible_camera = False; s.dwin = o
    def set_(s, name): s.sets[name] = {o.name for o in s.b.data.objects}; return s
    def group(s, name, fn):
        """everything fn makes belongs to this group of things"""
        old = {o.name for o in s.b.data.objects}; r = fn(); s.sets.setdefault(name, []); s.sets[name] = list(s.sets[name]) + [o for o in s.b.data.objects if o.name not in old]; return r
    def show(s, names):
        on = set(names)
        for k, L in s.sets.items():
            for o in L:
                o.hide_render = k not in on
    def light(s, kind, sun=(.93, .20), high=.52, power=7., door=1.0, lamp=1.):
        """kind: day, gold (late or early sun), dusk, night, dawn"""
        L = dict(day=dict(warm=(1., .82, .62), power=power, sky=(.22, .42, .74), low=(.88, .74, .58), mid=(.70, .70, .70), gain=1.0, glow=1.), gold=dict(warm=(1., .62, .34), power=power * .9, sky=(.17, .32, .60), low=(.98, .62, .34), mid=(.62, .54, .52), gain=.8, glow=1.2), dawn=dict(warm=(1., .56, .32), power=power * .22, sky=(.06, .11, .26), low=(.80, .40, .24), mid=(.26, .24, .34), gain=.5, glow=.5), night=dict(warm=(.46, .62, 1.), power=.55, sky=(.004, .009, .028), low=(.016, .024, .046), mid=(.010, .016, .036), gain=.9, glow=.0))[kind]
        s.sky = s.cv.heaven(sun=sun, high=high, old=s.sky, **L); c, e = {'day': ((.95, .90, .86), 210.), 'gold': ((1., .76, .54), 150.), 'dawn': ((.66, .60, .80), 34.), 'night': ((.36, .50, .95), 5.)}[kind]; s.din.data.color = c; s.din.data.energy = e * door; s.dwin.data.color = c; s.dwin.data.energy = e * .34; s.hill.visible_shadow = False
        s.T.haze(col=dict(day=(.88, .74, .58), gold=(.96, .66, .42), dawn=(.40, .30, .32), night=(.016, .024, .046))[kind], far=320., most=.80); s.T.finish()
    def open(s, a): s.door.rotation_euler.z = math.radians(a)
    def set(s, t, loc): s.C.set(t); s.W.set(t); [f(t, loc) for f in s.S]
def motes(r, n=170, box=((-1.5, 2.9), (-1.6, 1.6), (.2, 2.2)), size=.0022, seed=3):
    """dust that hangs in the light of a door"""
    import bpy, bmesh; m = bpy.data.materials.new('mote'); m['noair'] = 1; m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.9, .8, .65, 1); me = bpy.data.meshes.new('mote'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1); b.to_mesh(me); b.free(); me.materials.append(m); g = np.random.default_rng(seed); O = []
    for i in range(n): o = r.K.add('mote', me); o.scale = (size * g.uniform(.5, 1.4),) * 3; o.visible_shadow = False; O.append((o, [g.uniform(*b_) for b_ in box], g.uniform(0, 7, 3)))
    def f(t, cam=None):
        for o, p, q in O: o.location = (p[0] + .10 * math.sin(t * .31 + q[0]) - .02 * t, p[1] + .10 * math.sin(t * .27 + q[1]), p[2] + .08 * math.sin(t * .23 + q[2]) - .012 * t)
    return f
class Cradle:
    """a long basket that hangs from a beam on two ropes and rocks"""
    def __init__(s, r, at, z=.74, deg=0., amp=5., linen='dye-cream'):
        T, wear = r.T, r.wear; s.e = r.K.empty('cradle', (at[0], at[1], H - .16)); s.e.rotation_euler.z = math.radians(deg); s.amp = amp; d = z - (H - .16); P = [(np.asarray(v) * [1.62, 1., 1.] + [0, 0, d], f, u, m) for v, f, u, m in T.basket((0, 0, 0), .30, .24, None, 4)]
        a = np.linspace(0, 2 * math.pi, 90, endpoint=False); L = np.array([np.stack([(.30 * 1.62 + q) * np.cos(a) * k, (.30 + q) * np.sin(a) * k, np.full(90, d + h) + .008 * np.sin(a * 9 + i) + (.012 * np.sin(a * 5) if i > 2 else 0)], -1) for i, (q, k, h) in enumerate(((.024, 1., .13), (.032, 1., .19), (.028, 1., .243), (-.01, 1., .262), (-.035, 1., .235), (-.05, .96, .16), (-.06, .80, .115), (-.06, .5, .105), (-.06, .02, .11)))]); P.append(wear.grid(L, linen, True, (6, 2))); P += T.moved(r.I.folded((0, 0, 0), .30, .26, 2, 'dye-sand', 6, 3, .022), (.16, .0, d + .115), 4)
        for q in (-1, 1): P += [wear.tube([(q * .40, w * .22, d + .21), (q * .36, w * .06, d + .62), (q * .36, 0, d + .78)], .0085, 'rope', 7, uv=(1, 9)) for w in (-1, 1)] + [wear.tube([(q * .36, 0, d + .77), (q * .36, 0, -.02)], .0105, 'rope', 7, uv=(1, 22)), wear.tube([(q * .36 + .0, .082 * math.cos(b), .055 + .082 * math.sin(b)) for b in np.linspace(0, 6.28, 16)[:-1]], .0105, 'rope', 6, closed=True)]
        o = T.put(P, 'cradle'); o.parent = s.e
    def __call__(s, t, cam=None): s.e.rotation_euler.x = math.radians(s.amp) * math.sin(t * 1.55)
