"""inkprops.py: things that several pages of What Would You Do? need: ground, a purse, coins, doors, a street, moons, sandals, a string. Metres; made to be read as black and white, so the shapes matter and the colours are only light or dark."""
import math
import numpy as np
from kit3d import noise, ease, out, mix, lin
from shoot import Set, steps, print_
TAU = 2 * math.pi
def land(K):
    """the desert floor, the dry stone well, pebbles and sun of the first comic, for a place of this one"""
    s = Set.__new__(Set); s.K, s.m, s.live = K, {}, []; return s
def tone(K, name, v, rough=1., bump=None, emit=0, **kw):
    m = K.D.materials.get(name)
    return m or K.mat(name, (v, v, v, 1.), rough, bump=bump, emit=emit, Specular_IOR_Level=0, **kw)
def surf(K, name, X, Y, Z, m, thick=0, **kw):
    X, Y, Z = np.broadcast_arrays(X, Y, Z); v = np.stack([X, Y, Z], -1).reshape(-1, 3); h, w = X.shape; i = np.arange(h * w).reshape(h, w); f = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); o = K.mesh(name, v, f, m, **kw)
    if thick: o.modifiers.new('t', 'SOLIDIFY').thickness = thick
    return o
def line(P, n=60):
    """a soft curve through points"""
    from scipy.interpolate import PchipInterpolator as C
    P = np.array(P, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return C(u, P)(np.linspace(0, u[-1], n))
def tube(K, pts, r, m, name='tube', par=None, res=5, cyc=False, sharp=False, **kw):
    c = K.D.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; s = c.splines.new('POLY' if sharp else 'NURBS'); s.points.add(len(pts) - 1); [setattr(p, 'co', (*map(float, q[:3]), 1)) for p, q in zip(s.points, pts)]; s.use_cyclic_u = cyc
    if not sharp: s.use_endpoint_u = not cyc; s.order_u = 4; s.resolution_u = 6
    return K.add(name, c, m, par=par, **kw)
def purse(K, loc=(0, 0, 0), rot=0., s=1., par=None, seed=2, light=.30, tilt=0., shut=True, fill=0):
    """a small leather bag, its neck tied with a string (thing: string); shut=False: open and full of coins (thing: coin)"""
    e = K.empty('purse', loc, par=par); e.rotation_euler = (tilt, 0, rot); e.scale = (s,) * 3; m = tone(K, f'hide{light}', light, bump=(120, .3, .001)); th, v = np.meshgrid(np.linspace(0, TAU, 260), np.linspace(0, 1, 130))
    P = line([(0, 0), (.052, .001), (.078, .018), (.084, .050), (.073, .085), (.044, .115), (.016, .134), (.020, .148), (.036, .164), (.050, .176)] if shut else [(0, 0), (.055, .001), (.080, .018), (.088, .050), (.086, .075), (.080, .098), (.084, .112), (.098, .118), (.104, .108)], 130); r, z = P[:, 0][:, None], P[:, 1][:, None]; k = np.clip((v - .30) / .4, 0, 1); q = 7 * th + 1.3 * np.sin(th * 2 + seed) + .8 * np.sin(th * 3 + seed * 2)
    f = (.10 if shut else .035) * k * np.sin(q) * np.clip(r / .02, .5, 1) + .05 * np.sin(2 * th + seed) * (1 - k) + .16 * (noise(np.cos(th) * 1.3 + 5 + seed, np.sin(th) * 1.3 + v * 2 + 5, seed, 3) - .5); R = r * (1 + f); Z = z + (.010 * np.sin(q * .5 + 1) + .008 * np.sin(q)) * np.clip((v - .80) / .2, 0, 1) - .012 * np.cos(th - 1) * np.clip(v * 2, 0, 1) * (z > .06) * shut
    surf(K, 'hide', R * np.cos(th), R * np.sin(th), Z, m, .0016, par=e); w = tone(K, 'twine', .62, bump=(900, .5, .0005))
    if shut:
        for a, (h, x) in enumerate(((.1295, .0185), (.1335, .0178), (.1375, .0186))): t = np.linspace(0, TAU, 26, endpoint=False); tube(K, [(x * math.cos(p) * 1.02, x * math.sin(p) * 1.02, h - .012 * math.cos(p - 1) + .0008 * math.sin(p * 3 + a)) for p in t], .0021, w, 'string', e, cyc=True)
        bow(K, w, (0, -.0205, .131), e)
    else:
        g = np.random.default_rng(seed)
        for i in range(fill or 100):
            a, d = g.random() * TAU, .074 * math.sqrt(g.random()); coin(K, (d * math.cos(a), d * math.sin(a), .070 + .034 * (1 - (d / .074) ** 2) * (i / 100) + .006 * g.random()), (g.uniform(-.6, .6), g.uniform(-.6, .6), g.random() * 6), e)
    return e
def bow(K, m, at, par=None, s=1., r=.0021):
    """one knot, two loops and two loose ends"""
    x, y, z = at; f = lambda P: [(x + a * s, y + b * s, z + c * s) for a, b, c in P]; tube(K, f([(0, 0, 0), (-.012, -.006, .006), (-.030, -.012, .004), (-.036, -.014, -.008), (-.024, -.012, -.014), (-.008, -.006, -.004), (0, 0, 0)]), r, m, 'string', par); tube(K, f([(0, 0, 0), (.012, -.006, .007), (.031, -.012, .006), (.038, -.014, -.006), (.025, -.012, -.014), (.008, -.006, -.004), (0, 0, 0)]), r, m, 'string', par)
    tube(K, f([(0, -.002, 0), (-.008, -.012, -.014), (-.014, -.022, -.036), (-.010, -.030, -.058), (-.018, -.034, -.078)]), r, m, 'string', par); tube(K, f([(0, -.002, 0), (.007, -.012, -.012), (.016, -.024, -.030), (.022, -.030, -.052), (.016, -.036, -.068)]), r, m, 'string', par); tube(K, f([(-.006, -.003, .003), (-.002, -.008, .006), (.004, -.008, .003), (.006, -.004, -.005), (0, -.009, -.006), (-.006, -.005, -.002)]), r * 1.25, m, 'string', par)
def coin(K, loc, rot=(0, 0, 0), par=None, s=1., r=.0125, name='coin'):
    d = K.D.meshes.get('coin_m')
    if d is None: o = K.lathe('coin_m', [(0, .0006), (.0078, .0006), (.0080, .0010), (.0088, .0010), (.0090, .0006), (.0112, .0006), (.0116, .0013), (.0125, .0012), (.0125, -.0012), (0, -.0012)], tone(K, 'gold', .80), 40); o.modifiers.clear(); d = o.data; K.D.objects.remove(o); d.name = 'coin_m'
    o = K.add(name, d, loc=loc, rot=rot, par=par); o.scale = (s * r / .0125,) * 3; return o
def door(K, loc, rot=0., w=.90, h=1.95, planks=5, light=.42, par=None, ajar=0., ring=True, seed=1, frame=True, step=True):
    """a plank door with nails, a frame of beams, an iron ring; ajar: how far it stands open (radians)"""
    e = K.empty('door', loc, par=par); e.rotation_euler = (0, 0, rot); g = np.random.default_rng(seed); W_, I_, S_ = tone(K, f'plank{light}', light, bump=(30, .3, .002)), tone(K, 'iron', .10), tone(K, 'sill', .70, bump=(26, .5, .01)); p = K.empty('leaf', (-w / 2, 0, 0), par=e); p.rotation_euler = (0, 0, -ajar)
    for i in range(planks): a = w / planks; K.box('plank', (a - .008, .04, h - .02 * g.random()), W_, .004, loc=((i + .5) * a, 0, h / 2 + .01), par=p)
    for z in (.30, h - .32):
        K.box('rail', (w - .03, .025, .11), W_, .004, loc=(w / 2, -.032, z), par=p)
        for i in range(planks): K.lathe('nail', [(0, .012), (.010, .009), (.016, 0)], I_, 14, loc=((i + .5) * w / planks, -.045, z), rot=(math.pi / 2, 0, 0), par=p)
    if ring: t = np.linspace(0, TAU, 20, endpoint=False); tube(K, [(w * .84 + .045 * math.cos(a), -.034 - .008 * (1 - math.sin(a)), h * .50 + .045 * math.sin(a)) for a in t], .0065, I_, 'ring', p, cyc=True); K.lathe('boss', [(0, .02), (.012, .018), (.024, 0)], I_, 20, loc=(w * .84, -.022, h * .50 + .046), rot=(math.pi / 2, 0, 0), par=p)
    if frame: [K.box('frame', q, W_, .008, loc=l, par=e) for q, l in (((.09, .14, h + .06), (-w / 2 - .05, -.02, h / 2)), ((.09, .14, h + .06), (w / 2 + .05, -.02, h / 2)), ((w + .34, .16, .13), (0, -.02, h + .08)))]
    if step: K.box('sill', (w + .26, .34, .12), S_, .02, loc=(0, -.16, -.03), par=e)
    e['leaf'] = p.name; return e
def swing(K, e, a): K.D.objects[e['leaf']].rotation_euler = (0, 0, -a)
def mud(K, name, size, loc, light=.74, seed=1, par=None, rot=0., hole=None, rough=.02):
    """a wall of clay and straw with soft edges; hole: (x, bottom, width, height) of a doorway or window right through it"""
    w, d, h = size; m = tone(K, f'clay{light}', light, bump=(9, .5, .02)); e = K.empty('wall', loc, par=par); e.rotation_euler = (0, 0, rot)
    if hole is None: P = [(0, 0, w, h)]
    else: x, z, a, b = hole; P = [((-w / 2 + x - a / 2) / 2, 0, w / 2 + x - a / 2, h), ((w / 2 + x + a / 2) / 2, 0, w / 2 - x - a / 2, h), (x, z + b, a, h - z - b)] + ([(x, 0, a, z)] if z > 0 else [])
    for x, z, a, b in P: K.box(name, (a, d, b), m, min(rough, a * .2, b * .2) if hole is None else 0, loc=(x, 0, z + b / 2), par=e)
    return e
def house(K, loc, w=3., h=2.9, d=3., rot=0., light=.72, seed=1, lit=(), dark=True, doorat=None, wins=((-.8, 1.75), (.8, 1.75)), beams=True, par=None):
    """a plain house front with beams, a low wall round its roof, windows (lit: which ones shine), a door"""
    e = K.empty('house', loc, par=par); e.rotation_euler = (0, 0, rot); m = tone(K, f'clay{light}', light, bump=(9, .5, .02)); K.box('front', (w, d, h), m, .03, loc=(0, d / 2, h / 2), par=e); K.box('roof', (w + .06, .16, .34), m, .04, loc=(0, .05, h + .15), par=e); N, L = tone(K, 'void', .012), tone(K, 'lamplit', .95, emit=1.); B = tone(K, 'beam', .30)
    for i, (x, z) in enumerate(wins): K.box('lit' if i in lit else 'pane', (.44, .03, .60), L if i in lit else N, 0, loc=(x, -.012, z), par=e); [K.box('bar', q, B, 0, loc=l, par=e) for q, l in (((.03, .03, .60), (x - .075, -.03, z)), ((.03, .03, .60), (x + .075, -.03, z)), ((.44, .03, .03), (x, -.03, z + .10)), ((.44, .03, .03), (x, -.03, z - .10)), ((.56, .10, .06), (x, -.03, z - .34)), ((.56, .08, .06), (x, -.03, z + .33)))]
    if beams: [K.lathe('beam', [(0, -.26), (.05, -.26), (.05, .05)], B, 14, loc=(x, 0, h - .22), rot=(math.pi / 2, 0, 0), par=e).modifiers.clear() for x in np.arange(-w / 2 + .3, w / 2 - .2, .55)]
    if doorat is not None: K.box('dark', (.94, .02, 1.98), N, 0, loc=(doorat, -.002, .99), par=e); q = door(K, (doorat, -.03, 0), par=e, seed=seed, step=True); e['door'] = q.name
    return e
def shoes(K, loc, rot=0., s=1., gap=.11, par=None, light=.40, skew=.06, seed=1, name='sole'):
    """a pair of open sandals: a sole, a strap over the foot and one between the toes"""
    e = K.empty('pair', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; g = np.random.default_rng(seed); L, D_ = tone(K, f'sole{light}', light, bump=(60, .3, .001)), tone(K, 'strap', .16)
    for k in (-1, 1):
        f = K.empty('one', (k * gap / 2, g.uniform(-.015, .015), 0), par=e); f.rotation_euler = (0, 0, k * -skew + g.uniform(-.04, .04)); t = np.linspace(0, TAU, 70, endpoint=False); y = .134 * np.sin(t); x = np.cos(t) * (.036 + .010 * np.clip(y / .134, -1, 1) + .006 * np.sin(y * 24)) + k * -.006 * np.clip(y / .1, 0, 1); K.flat(name, [list(zip(x, y))], .012, .003, L, loc=(0, 0, .011), par=f)
        for y0, h, w in ((.028, .046, .024), (-.030, .050, .016)): u, v = np.meshgrid(np.linspace(0, math.pi, 30), np.linspace(-w / 2, w / 2, 5)); surf(K, 'strap', .043 * np.cos(u), y0 + v + .012 * np.sin(u), .016 + h * np.sin(u) ** .8, D_, .0025, par=f)
        tube(K, [(0, .040, .060), (0, .062, .046), (0, .084, .016)], .0035, D_, 'strap', f)
    return e
def moon(K, loc, r, phase, face, name='moon'):
    """a flat moon in the sky, paper white; phase 0 = thin, 1 = full; face: where it is looked at from"""
    import mathutils; t = np.linspace(-math.pi / 2, math.pi / 2, 50); k = 1 - 2 * phase; P = [(r * math.cos(a), r * math.sin(a)) for a in t] + [(k * r * math.cos(a) if phase < 1 else -r * math.cos(a), r * math.sin(a)) for a in t[::-1]]; o = K.flat(name, [P], .001, 0, tone(K, 'moonlight', .95, emit=1.), loc=loc); o.rotation_euler = (mathutils.Vector(face) - mathutils.Vector(loc)).to_track_quat('Z', 'Y').to_euler(); return o
def sunlight(K, az, el, power=3.2, fill=.12, ang=.004): a, e = math.radians(az), math.radians(el); K.world('#ffffff', fill); return K.sun((-math.cos(a) * math.cos(e), -math.sin(a) * math.cos(e), -math.sin(e)), power, ang=ang)
def slab(K, light=.80, w=12., d=12., loc=(0, 0), name='floor', bump=(7, .35, .01)): return K.box(name, (w, d, .1), tone(K, f'{name}{light}', light, bump=bump), 0, loc=(*loc, -.05))
def blocks(K, n=(14, 14), a=.42, light=.74, loc=(0, 0), seed=1, name='slab', joint=.012, amt=.10):
    """a floor of square stones"""
    g = np.random.default_rng(seed); K.box('floor', (n[0] * a, n[1] * a, .04), tone(K, 'joint', .10), 0, loc=(*loc, -.035))
    for i in range(n[0]):
        for j in range(n[1]): v = round(light * (1 - amt * g.integers(0, 4) / 3), 3); K.box(name, (a - joint, a - joint, .05), tone(K, f'{name}{v}', v, bump=(20, .3, .004)), .006, loc=(loc[0] + (i - n[0] / 2 + .5) * a, loc[1] + (j - n[1] / 2 + .5) * a, -.025 + g.uniform(-.002, .002)))
DISH = [(0, .004), (.055, .004), (.085, .007), (.100, .016), (.130, .024), (.134, .024)]; BOWL = [(0, .010), (.04, .011), (.080, .026), (.108, .055), (.122, .092), (.126, .094)]
def sherds(K, prof, cuts, m, loc=(0, 0, 0), rot=0., s=1., par=None, jag=.10, seed=1, thick=.006, apart=0., line_=None, name='sherd'):
    """a plate or a bowl in pieces: cuts = the angles of its cracks. Gives (whole, [pieces], [their directions]); apart: how far the pieces have moved out; line_: material of a line along every crack (thing: crack)"""
    e = K.empty('dish', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; P = line(prof, 60); r = P[:, 0] / P[-1, 0]; g = np.random.default_rng(seed); C = sorted(cuts); J = [jag * (np.interp(r, np.linspace(0, 1, 9), g.normal(0, 1, 9)) * np.clip(r * 4, 0, 1)) for _ in C]; O, D = [], []
    for i, a in enumerate(C):
        j = (i + 1) % len(C); b = C[j] + (TAU if j <= i else 0); q = K.empty('piece', par=e); v = np.linspace(0, 1, max(8, int((b - a) * 14)))[:, None]; A = (a + J[i]) * (1 - v) + (b + J[j]) * v; surf(K, name, P[:, 0] * np.cos(A), P[:, 0] * np.sin(A), P[:, 1] + 0 * A, m, thick, par=q); d = (math.cos((a + b) / 2), math.sin((a + b) / 2)); q.location = (d[0] * apart, d[1] * apart, 0); O.append(q); D.append(d)
        if line_: A = a + J[i]; tube(K, [(P[k, 0] * math.cos(A[k]), P[k, 0] * math.sin(A[k]), P[k, 1] + thick * .8) for k in range(0, 60, 4)] + [(P[-1, 0] * math.cos(A[-1]), P[-1, 0] * math.sin(A[-1]), P[-1, 1] + thick * .5)], .0042 / s, line_, 'crack', e)
    return e, O, D
def dish(K, loc=(0, 0, 0), light=.86, s=1., prof=DISH, rot=(0, 0, 0), par=None, name='plate', thick=.005):
    P = line(prof, 60); o = K.lathe(name, [(max(a, 0), b - thick) for a, b in P[::-1]] [::-1] + [(a, b) for a, b in P[::-1]], tone(K, f'{name}{light}', light), 90, loc=loc, rot=rot, par=par); o.scale = (s,) * 3; t = np.linspace(0, TAU, 40, endpoint=False); prof is DISH and [tube(K, [(q * math.cos(a), q * math.sin(a), z) for a in t], .0011, tone(K, 'ringline', .05), 'ringline', o, cyc=True) for q, z in ((.112, .0195), (.124, .0225))]; return o
def dates(K, n, r, loc=(0, 0, 0), h=.03, seed=1, light=.24, s=1., par=None, name='date'):
    """a heap of dates"""
    g = np.random.default_rng(seed); d = K.D.meshes.get(f'date_m{light}')
    if d is None: t = np.linspace(0, math.pi, 14); o = K.lathe('x', [(.0095 * math.sin(a) ** .8, -.019 * math.cos(a)) for a in t], tone(K, f'date{light}', light, bump=(300, .4, .001)), 20); o.modifiers.clear(); d = o.data; d.name = f'date_m{light}'; K.D.objects.remove(o)
    for i in range(n): a, q = g.random() * TAU, r * math.sqrt(g.random()); o = K.add(name, d, loc=(loc[0] + q * math.cos(a), loc[1] + q * math.sin(a), loc[2] + .009 * s + h * (1 - (q / r) ** 2) * (i / n)), rot=(math.pi / 2 + g.uniform(-.3, .3), g.uniform(-.3, .3), g.random() * 6), par=par); o.scale = (s,) * 3
def loaf(K, loc, r=.09, light=.70, seed=1, par=None, rot=(0, 0, 0)):
    """a flat round bread"""
    u, a = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, TAU, 70)); q = r * u * (1 + .03 * np.sin(3 * a + seed)); z = .016 * (1 - u ** 6) + .008 * noise(q * np.cos(a) * 40 + 5 + seed, q * np.sin(a) * 40 + 5, seed, 3); return surf(K, 'loaf', q * np.cos(a), q * np.sin(a), z, tone(K, f'loaf{light}', light, bump=(60, .5, .002)), loc=loc, rot=rot, par=par)
def mat_(K, w, d, loc=(0, 0), rot=0., a=.62, b=.36, n=16, name='mat'):
    """a straw mat with stripes"""
    e = K.empty('rug', (*loc, 0)); e.rotation_euler = (0, 0, rot)
    for i in range(n): v = b if i % 4 == 1 else a; K.box(name, (w, d / n - .004, .012), tone(K, f'straw{v}', v, bump=(90, .5, .002)), .003, loc=(0, (i + .5) * d / n - d / 2, .006), par=e)
    return e
def trainer(K, loc, rot=0., s=1., side=1, light=.72, par=None, sole=.9):
    """a modern shoe"""
    e = K.empty('shoe', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; y = np.linspace(0, 1, 60); w = np.interp(y, (0, .04, .15, .4, .7, .86, .95, 1), (.006, .024, .033, .033, .046, .042, .028, .004)); h = np.interp(y, (0, .05, .15, .32, .45, .70, .88, 1), (.050, .078, .086, .080, .078, .050, .036, .012)); w, h = (np.convolve(np.pad(x, 3, 'edge'), np.ones(7) / 7, 'valid') for x in (w, h)); t = np.linspace(0, math.pi, 40)[:, None]; c = np.cos(t); Y = (y * .285 - .14) + 0 * t; cx = side * -.012 * np.clip((y - .55) / .45, 0, 1) ** 2
    surf(K, 'shoe', cx + w * np.sign(c) * np.abs(c) ** .75, Y, .022 + h * np.sin(t) ** .7, tone(K, f'canvas{light}', light), par=e); L = [(cx[i] + k * (w[i] + .004), y[i] * .295 - .145) for k, r in ((1, range(60)), (-1, range(59, -1, -1))) for i in r]; K.flat('rubber', [L], .022, .002, tone(K, f'rubber{sole}', sole), loc=(0, 0, .012), par=e)
    a = np.linspace(0, TAU, 30, endpoint=False); K.flat('void', [[(.024 * math.cos(q), .044 * math.sin(q) - .075) for q in a]], .004, 0, tone(K, 'void', .012), loc=(0, 0, .108), par=e); tube(K, [(.026 * math.cos(q), .047 * math.sin(q) - .075, .108) for q in a], .005, tone(K, f'canvas{light}', light), 'collar', e, cyc=True)
    for i in range(4): u = .46 + i * .075; z = np.interp(u, y, h) + .024; x = np.interp(u, y, w) * .52; tube(K, [(-x, u * .285 - .14, z - .010), (0, u * .285 - .136, z + .002), (x, u * .285 - .14, z - .010)], .0032, tone(K, 'lace', .95), 'lace', e)
    return e
def trainers(K, loc, rot=0., s=1., light=.72, gap=.115, par=None, seed=1):
    e = K.empty('pair', loc, par=par); e.rotation_euler = (0, 0, rot); g = np.random.default_rng(seed); [trainer(K, (k * gap * s / 2, g.uniform(-.02, .02), 0), k * -.08 + g.uniform(-.05, .05), s, k, light, e) for k in (-1, 1)]; return e
def lamp(K, loc, rot=0., s=1., par=None, light=.46, lit=True, power=3.):
    """a small oil lamp of clay: a closed bowl with a spout and a loop to hold it; returns (lamp, flame, light)"""
    e = K.empty('lamp', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; m = tone(K, f'pot{light}', light, bump=(50, .4, .002)); P = line([(0, .002), (.026, .002), (.030, .006), (.046, .020), (.050, .030), (.044, .040), (.030, .045), (.017, .044), (.013, .047), (.010, .044), (.009, .036)], 70); r, z = P[:, 0][:, None], P[:, 1][:, None]; a = np.linspace(-math.pi, math.pi, 160)[None]
    k = np.exp(-(a / .30) ** 2) * np.clip((r - .026) / .02, 0, 1); surf(K, 'clay', (r + .040 * k) * np.cos(a), (r + .040 * k) * np.sin(a), z + .006 * k, m, .0015, par=e); t = np.linspace(-1.9, 1.9, 20); tube(K, [(-.050 - .016 * math.cos(q), 0, .030 + .017 * math.sin(q)) for q in t], .0055, m, 'clay', e); tube(K, [(.060, 0, .032), (.072, 0, .040), (.082, 0, .045)], .0028, tone(K, 'wick', .06), 'wick', e)
    q = np.linspace(0, 1, 30); f = K.lathe('flame', [(max(.0095 * (b ** .5) * (1 - b) ** .9 * 2.1, 0), .044 * b) for b in q], tone(K, 'burning', .95, emit=1.), 30, loc=(.083, 0, .044), par=e); f.modifiers.clear(); L = K.point((.084, 0, .075), power * s * s, '#ffffff', .008, par=e); f.hide_render = L.hide_render = not lit; return e, f, L
def rope(K, pts, r=.012, light=.62, name='rope', par=None, twist=None, strands=3, loose=None):
    """a rope laid of three strands; loose: (from, to, how far) where the strands come apart"""
    P = line(pts, 240) if len(pts) < 100 else np.array(pts, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; U = np.cross(T, (0, 0, 1.)); U /= np.linalg.norm(U, axis=1)[:, None] + 1e-9; V = np.cross(U, T); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; tw = twist or TAU / (6.5 * r); m = tone(K, f'{name}{light}', light, bump=(500, .6, .001)); u = l / l[-1]; O = []
    for i in range(strands): a = l * tw + i * TAU / strands; k = r * .56 * (1 + (loose[2] * np.exp(-((u - (loose[0] + loose[1]) / 2) / (loose[1] - loose[0]) * 2.2) ** 2) if loose else 0)); Q = P + U * (np.cos(a) * k)[:, None] + V * (np.sin(a) * k)[:, None]; O.append(tube(K, Q, r * .60, m, name, par))
    return O
def cushion(K, loc, w=.55, h=.16, rot=0., light=.70, par=None, dent=0., seed=1, name='cushion'):
    X, Y = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 70)); q = (1 - np.abs(X) ** 5) * (1 - np.abs(Y) ** 5); e = K.empty('seat', loc, par=par); e.rotation_euler = (0, 0, rot); m = tone(K, f'cotton{light}', light, bump=(200, .3, .001)); s = 1 - .05 * (1 - q); Z = h * .5 * q ** .42; surf(K, name, X * w / 2 * s, Y * w / 2 * s, h * .5 + Z - dent * np.exp(-(X ** 2 + Y ** 2) / .25) + .006 * np.sin(X * 14 + Y * 5) * q, m, par=e); surf(K, name, X * w / 2 * s, Y * w / 2 * s, h * .5 - Z, m, par=e); [K.lathe('button', [(0, .012), (.014, .008), (.016, 0)], tone(K, 'iron', .10), 14, loc=(0, 0, h - dent + .002 - .004), par=e)]; return e
def bubble(K, loc, w, h, tail=(-.3, -.75), rot=(math.pi / 2, 0, 0), light=.96, name='bubble', par=None, spikes=0, seed=1, flip=1):
    """a speech bubble standing in the air like a card; tail: where its tip points, in halves of its size, None: a plain card (words of the Prophet, an angel or a Companion never hang on a tail); spikes: a shout"""
    t = np.linspace(0, TAU, 220 if not spikes else spikes * 2, endpoint=False); g = np.random.default_rng(seed); n = 2.6; c, s = np.cos(t), np.sin(t); R = 1 / (np.abs(c) ** n + np.abs(s) ** n) ** (1 / n)
    if spikes: R = R * np.where(np.arange(len(t)) % 2, .84 + .05 * g.random(len(t)), 1.02 + .16 * g.random(len(t)))
    x, y = R * c, R * s; ta = math.atan2(*(tail or (0, 1))[::-1]); d = np.abs((t - ta + math.pi) % TAU - math.pi); k = np.clip(1 - d / .16, 0, 1) * bool(tail); tail = tail or (0, 0); x = x * (1 - k) + tail[0] * k * 1.0 + 0 * k; y = y * (1 - k) + tail[1] * k; return K.flat(name, [list(zip(x * w / 2 * flip, y * h / 2))], .02, .004, tone(K, f'{name}{light}', light, emit=1. if light > .9 else 0), loc=loc, rot=rot, par=par)
def scribble(K, loc, w, h, rows, rot=(math.pi / 2, 0, 0), r=.012, name='scrawl', light=.02, seed=1, par=None, wild=1., cover=.9):
    """angry handwriting without a word in it: one tangled line per row; returns the rows"""
    g = np.random.default_rng(seed); e = K.empty('scrawls', loc, par=par); e.rotation_euler = rot; O = []; m = tone(K, f'{name}{light}', light)
    for i in range(rows):
        y = h / 2 - (i + .5) * h / rows; a = w * cover * (1 - .5 * abs(y / h * 2) ** 3) * g.uniform(.86, 1); n = max(10, int(a / (h / rows) * 5.5)); x = np.linspace(-a / 2, a / 2, n) + g.normal(0, .25 * h / rows * wild, n); q = (np.arange(n) % 2 * 2 - 1) * h / rows * .52 * g.uniform(.30, 1.15, n); O.append(tube(K, [(b, y + c, .02 + .004 * (i % 2)) for b, c in zip(x, q)], r, m, name, e, 3, sharp=True))
    return O
def cup(K, loc, s=1., light=.88, tea=True, par=None, handle=True, rot=0.):
    e = K.empty('cup', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; m = tone(K, f'china{light}', light); K.lathe('cup', [(0, .006), (.020, .006), (.022, 0), (.026, .0), (.027, .008), (.036, .030), (.040, .064), (.0375, .064), (.034, .032), (.022, .012), (0, .011)], m, 70, par=e)
    if handle: tube(K, [(.037, 0, .052), (.056, 0, .052), (.060, 0, .036), (.050, 0, .022), (.034, 0, .020)], .0042, m, 'cup', e)
    if tea: K.lathe('tea', [(0, .052), (.0372, .052)], tone(K, 'tea', .16), 50, par=e)
    return e
def palm(K, loc, h=5., seed=1, s=1., light=.42, fronds=20, par=None, name='frond', lean=.0):
    """a date palm: a trunk of old leaf stumps, a crown of long bending leaves"""
    g = np.random.default_rng(seed); e = K.empty('palm', loc, par=par); e.scale = (s,) * 3; e.rotation_euler = (0, 0, g.random() * 6); a = lean + g.uniform(-.05, .05); u = np.linspace(0, 1, 90)[:, None]; th = np.linspace(0, TAU, 40)[None]; r = (.17 + .05 * np.exp(-u * 8) + .022 * ((u * h / .16) % 1)) * (1 + .05 * np.sin(5 * th + 9 * u)); cx = a * h * u ** 1.6; surf(K, 'trunk', cx + r * np.cos(th), r * np.sin(th), u * h, tone(K, 'bark', .34, bump=(20, .6, .01)), par=e); top = np.array([a * h, 0, h]); m = tone(K, f'{name}{light}', light)
    V, F = [], []
    for i in range(fronds):
        az = i * 2.399 + g.uniform(-.2, .2); up = 1.25 - 1.7 * (i / fronds) + g.uniform(-.1, .1); L = g.uniform(1.9, 2.5); t = np.linspace(0, 1, 26); el = up - 1.9 * t ** 1.3; d = np.cumsum(np.stack([np.cos(el), np.sin(el)], 1) * L / 26, 0); D = np.array([math.cos(az), math.sin(az), 0]); S_ = np.array([-math.sin(az), math.cos(az), 0]); P = top + d[:, :1] * D + d[:, 1:] * [0, 0, 1]
        for k in range(1, 26):
            w = .46 * math.sin(math.pi * min(1, (k / 26) ** .55 * .93)) + .05; f = (P[k] - P[k - 1]) / (np.linalg.norm(P[k] - P[k - 1]) + 1e-9)
            for sd in (-1, 1): n = len(V); q = P[k] + (S_ * sd * .82 + f * .62) * w - np.array([0, 0, .20 * w]); V += [P[k] - f * .030, P[k] + f * .030, q]; F.append((n, n + 1, n + 2))
        n = len(V); V += [p for k in range(26) for p in (P[k] - S_ * .016 * (1.2 - k / 26), P[k] + S_ * .016 * (1.2 - k / 26))]; F += [(n + 2 * k, n + 2 * k + 1, n + 2 * k + 3, n + 2 * k + 2) for k in range(25)]
    K.mesh(name, V, F, m, False, par=e); return e
def well(K, loc=(0, 0), r=.62, water=True, seed=2, posts=False):
    """the dry stone well of the first comic, with water in it"""
    s = land(K); s.ground = lambda x, y: 0.; w = s.well(r=r, down=8, seed=seed); w.location = (*loc, 0); q = K.lathe('pool', [(0, -.55), (r + .1, -.55)], tone(K, 'pool', .85), 60, loc=(*loc, 0)) if water else None; return w, q
def paper(K, loc, w=.21, h=.28, rot=0., light=.92, curl=.012, seed=1, par=None, name='paper', n=40, tilt=(0, 0)):
    g = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(-.5, .5, n), np.linspace(-.5, .5, n)); Z = .002 + curl * (4 * np.abs(X * Y)) ** 2 * 1.6 + curl * .5 * noise(X * 3 + seed, Y * 3 + seed, seed, 2); e = .006 * noise(X * 22 + 7, Y * 22 + 7, seed, 2) - .003; return surf(K, name, X * w + e * (np.abs(X) > .49), Y * h + e * (np.abs(Y) > .49), Z, tone(K, f'{name}{light}', light), .0006, loc=loc, rot=(*tilt, rot), par=par)
def sack(K, loc, rot=0., s=1., full=1., light=.62, grain=True, par=None, seed=1, name='sack'):
    """a sack of rough cloth, its mouth rolled back; full 0 = lying empty"""
    e = K.empty('sk', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; m = tone(K, f'{name}{light}', light, bump=(220, .5, .002)); th = np.linspace(0, TAU, 120)[None]; P = line([(0, 0), (.20, .004), (.27, .05), (.29, .22), (.26, .42), (.21, .54), (.23, .60), (.265, .575), (.255, .52)], 80) if full > .2 else line([(0, 0), (.27, .002), (.33, .02), (.31, .06), (.24, .085), (.14, .10), (.13, .115), (.16, .115), (.17, .10)], 80); r, z = P[:, :1], P[:, 1:]; k = np.linspace(0, 1, 80)[:, None]; R = r * (1 + .05 * np.sin(2 * th + seed) + .045 * k * np.sin(9 * th + 2 * np.sin(th * 2 + seed)) + .05 * noise(np.cos(th) * 2 + 5 + 0 * k, np.sin(th) * 2 + k * 3 + 5, seed, 3)); surf(K, name, R * np.cos(th), R * np.sin(th) * .88, z + .012 * np.sin(3 * th + seed) * k + (0 if full > .2 else .03 * noise(np.cos(th) * 3 + 5 + 0 * k, np.sin(th) * 3 + k * 4, seed + 3, 3) * (z > .01)), m, .006, par=e)
    if grain and full > .2: X = np.linspace(0, .225, 24)[:, None]; surf(K, 'grain', X * np.cos(th), X * np.sin(th) * .88, .52 + .07 * (1 - (X / .225) ** 2) + .010 * noise(X * np.cos(th) * 60 + 20, X * np.sin(th) * 60 + 20, 4, 2), tone(K, 'grain', .84, bump=(150, 1., .006)), par=e)
    return e
def key_(K, loc, rot=0., s=1., light=.16, par=None, name='key'):
    """an iron key"""
    e = K.empty('ky', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; m = tone(K, f'{name}{light}', light); t = np.linspace(0, TAU, 24, endpoint=False); tube(K, [(-.052 + .017 * math.cos(a), .017 * math.sin(a), 0) for a in t], .0038, m, name, e, cyc=True); tube(K, [(-.036, 0, 0), (0, 0, 0), (.05, 0, 0)], .0040, m, name, e, sharp=True); K.box(name, (.007, .024, .005), m, .001, loc=(.044, -.014, 0), par=e); K.box(name, (.007, .018, .005), m, .001, loc=(.030, -.011, 0), par=e); K.box(name, (.018, .006, .005), m, .001, loc=(.038, -.024, 0), par=e); return e
def written(K, loc, text, w=.24, h=.30, size=70, rot=0., par=None, lines=5, top=.10, name='page', curl=.010, seed=1, light=236):
    """a sheet with real words on it (letters as they were written then); text: the words, broken into lines by width"""
    import os, sys; from PIL import Image, ImageDraw, ImageFont; import rasm as RA; W, H_ = 900, round(900 * h / w); f = ImageFont.truetype(os.path.join(RA.A, 'Qahiri.ttf'), size); im = Image.new('L', (W, H_), light); d = ImageDraw.Draw(im); ws = RA.rasm(text).split(); L = [[]]
    for x in ws:
        if L[-1] and d.textlength(' '.join(L[-1] + [x]), font=f, direction='rtl') > W * .80: L.append([])
        L[-1].append(x)
    for i, r in enumerate(L[:lines]): d.text((W * .90, H_ * top + i * size * 1.45), ' '.join(r), font=f, fill=4, anchor='ra', direction='rtl', stroke_width=max(1, size // 34))
    X, Y = np.meshgrid(np.linspace(-.5, .5, 40), np.linspace(-.5, .5, 40)); Z = .003 + curl * (4 * np.abs(X * Y)) ** 2 * 1.6 + curl * .5 * noise(X * 3 + seed, Y * 3 + seed, seed, 2); from inkkit import WAYS as Q; o = Q.uvgrid(K, name, X * w, Y * h, Z, Q.pic(K, f'{name}{seed}', np.dstack([np.array(im)] * 3), .9), loc=loc, rot=(0, 0, rot), par=par); return o, len(L), 1.75 * size / W * w
def smear(K, loc, w, h, rot=0., par=None, name='smear', seed=1):
    """what a thumb leaves when it wipes away ink"""
    g = np.random.default_rng(seed); n = 40; x = np.linspace(-.5, .5, n); k = np.sqrt(np.clip(1 - (2 * np.abs(x)) ** 5, 0, 1)); a = [(q * w, h * (.5 * b + g.uniform(-.09, .09))) for q, b in zip(x, k)] + [(q * w + g.uniform(-.004, .02), h * (-.5 * b + g.uniform(-.09, .09))) for q, b in zip(x[::-1], k[::-1])]; return K.flat(name, [a], .0006, 0, tone(K, 'smear', .5), loc=loc, rot=(0, 0, rot), par=par)
def hut(K, y=0, light=.74, hole=(0, 0, .95, 2.0), w=9, h=3.6, x=0., d=.3, name='clay'): return mud(K, name, (w, d, h), (x, y, 0), light, hole=hole)
def tunic(K, loc, rot=0., s=1., light=.86, par=None, stain=0., name='shirt', seed=1, small=False):
    """a child's plain shirt lying flat, as it was cut then: a straight body, wide sleeves; stain: how big the mark on it is"""
    e = K.empty('tn', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; g = np.random.default_rng(seed); B = [(-.055, .30), (-.17, .285), (-.39, .17), (-.335, .055), (-.17, .115), (-.185, -.05), (-.205, -.31), (0, -.325), (.205, -.31), (.185, -.05), (.17, .115), (.335, .055), (.39, .17), (.17, .285), (.055, .30)]; P = []
    for (a, b), (c, d) in zip(B, B[1:]): P += [(a + (c - a) * q + g.normal(0, .0018), b + (d - b) * q + g.normal(0, .0018)) for q in np.linspace(0, 1, 9)[:-1]]
    P += [(.055 * math.cos(a), .30 + .052 * math.sin(-a)) for a in np.linspace(0, math.pi, 12)]; m = tone(K, f'{name}{light}', light); K.flat(name, [P], .012, .003, m, loc=(0, 0, .008), par=e); f = tone(K, 'fold', .60)
    for q in ([(-.17, .115, .016), (-.12, .15, .017), (-.09, .20, .016)], [(.17, .115, .016), (.13, .16, .017), (.10, .19, .016)], [(-.10, .02, .016), (-.115, -.14, .017), (-.12, -.30, .016)], [(.09, -.06, .016), (.10, -.18, .017), (.095, -.31, .016)], [(.0, .245, .016), (.002, .20, .017), (0, .155, .016)], [(-.352, .070, .016), (-.375, .115, .017), (-.398, .160, .016)], [(.352, .070, .016), (.375, .115, .017), (.398, .160, .016)]): tube(K, q, .0022, f, 'fold', e)
    if stain:
        g = np.random.default_rng(seed + 4); t = np.linspace(0, TAU, 90, endpoint=False); R = 1 + .22 * np.sin(3 * t + 1) + .13 * np.sin(5 * t) + .10 * np.sin(11 * t + 2); D = tone(K, 'stain', .03); K.flat('stain', [list(zip(.075 * stain * R * np.cos(t), -.02 + .085 * stain * R * np.sin(t)))], .001, 0, D, loc=(.01, 0, .019), par=e)
        for i in range(9): a, q, r = g.random() * TAU, g.uniform(.12, .19) * stain, g.uniform(.004, .013); K.flat('stain', [[(q * math.cos(a) + r * math.cos(w), -.02 + q * math.sin(a) + r * math.sin(w)) for w in np.linspace(0, TAU, 16, endpoint=False)]], .001, 0, D, loc=(.01, 0, .019), par=e)
    return e
def wheat(K, loc, r, h=.1, n=500, seed=1, s=1., par=None, name='wheat', flat_=False, light=.72, slope=1.):
    """a heap of grain: the heap, and single grains lying on it (thing: grain)"""
    g = np.random.default_rng(seed); th, u = np.meshgrid(np.linspace(0, TAU, 90), np.linspace(0, 1, 50)); f = lambda q: h * np.clip(1 - q ** slope, 0, 1); surf(K, name, r * u * np.cos(th), r * u * np.sin(th), f(u) + .006 * s * noise(u * np.cos(th) * 14 + 20, u * np.sin(th) * 14 + 20, seed, 2) * (u < .98), tone(K, f'{name}{light}', light, bump=(120 / s, .8, .004 * s)), loc=loc, par=par); d = K.D.meshes.get('grain_m')
    if d is None: t = np.linspace(0, math.pi, 12); o = K.lathe('x', [(.0042 * math.sin(a) ** .8, -.0095 * math.cos(a)) for a in t], tone(K, 'grain.8', .80), 14); o.modifiers.clear(); d = o.data; d.name = 'grain_m'; K.D.objects.remove(o)
    for i in range(round(n * .30)): a, q = g.random() * TAU, math.sqrt(g.random()); K.add('grain', d, loc=(loc[0] + r * q * math.cos(a), loc[1] + r * q * math.sin(a), loc[2] + float(f(q)) + .0035 * s), rot=(math.pi / 2 + g.uniform(-.25, .25), g.uniform(-.3, .3), g.random() * 6), par=par).scale = (s,) * 3
def tub(K, loc, r=.13, h=.15, light=.40, par=None, name='measure', hoops=2, rot=0.):
    """a wooden measure for grain, held by hoops"""
    e = K.empty('tb', loc, par=par); e.rotation_euler = (0, 0, rot); K.lathe(name, [(0, .010), (r * .90, .010), (r, h), (r * 1.07, h), (r * .98, 0), (0, 0)], tone(K, f'{name}{light}', light, bump=(40, .5, .003)), 70, par=e); D = tone(K, 'iron', .10)
    for i in range(hoops): z = h * (.18 + .58 * i / max(1, hoops - 1)); q = r * (.98 + .09 * z / h); K.lathe('hoop', [(q, z), (q + .005, z), (q + .005, z + h * .11), (q, z + h * .11)], D, 70, par=e)
    for i in range(14): a = i * TAU / 14; tube(K, [(r * .985 * math.cos(a), r * .985 * math.sin(a), .004), (r * 1.074 * math.cos(a), r * 1.074 * math.sin(a), h)], .0012, D, 'stave', e)
    return e
def bundle_(K, loc, r=.22, rot=0., light=.60, par=None, seed=1, name='bundle'):
    """a household tied in a cloth, its four corners knotted on top"""
    e = K.empty('bd', loc, par=par); e.rotation_euler = (0, 0, rot); th, v = np.meshgrid(np.linspace(0, TAU, 110), np.linspace(0, 1, 60)); q = np.interp(v, (0, .06, .35, .65, .88, 1), (.0, .86, 1.04, .84, .28, .10)); z = np.interp(v, (0, .06, .35, .65, .88, 1), (0, .01, .38, .82, 1.12, 1.20)); q = q * (1 + .07 * np.sin(4 * th + seed) * v + .035 * np.sin(13 * th + 3 * np.sin(2 * th)) * v); surf(K, name, r * q * np.cos(th), r * q * np.sin(th) * .92, r * z, tone(K, f'{name}{light}', light, bump=(160, .4, .002)), par=e)
    for i in range(4): a = i * TAU / 4 + .5 + seed; c, s = math.cos(a), math.sin(a); K.flat(name, [[(-.02, 0), (.10 * r / .22, .05), (.17 * r / .22, .012), (.12 * r / .22, -.045)]], .004, .001, tone(K, f'{name}{light}', light), loc=(0, 0, r * 1.19), rot=(.3 * s, -.35, a), par=e)
    K.lathe('knot', [(0, r * 1.10), (r * .15, r * 1.12), (r * .19, r * 1.20), (r * .13, r * 1.28), (0, r * 1.30)], tone(K, f'{name}{light}', light), 24, par=e); return e
def jar(K, loc, h=.5, light=.55, par=None, rot=0., name='jar'):
    """a tall clay jar with two ears"""
    e = K.empty('jr', loc, par=par); e.rotation_euler = (0, 0, rot); s = h / .5; m = tone(K, f'{name}{light}', light, bump=(40, .3, .003)); K.lathe(name, [(0, 0), (.055 * s, 0), (.13 * s, .14 * s), (.155 * s, .26 * s), (.12 * s, .37 * s), (.055 * s, .43 * s), (.055 * s, .47 * s), (.075 * s, .50 * s), (.06 * s, .50 * s), (.043 * s, .47 * s), (.043 * s, .40 * s)], m, 70, par=e); [tube(K, [(d * .118 * s, 0, .365 * s), (d * .165 * s, 0, .43 * s), (d * .115 * s, 0, .475 * s), (d * .055 * s, 0, .46 * s)], .011 * s, m, name, e) for d in (-1, 1)]; return e
def limp(K, loc, rot=0., s=1., light=.70, par=None, seed=1, patch=True, name='sackcloth'):
    """an empty sack lying flat, its mouth open, one corner patched"""
    e = K.empty('lp', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; g = np.random.default_rng(seed); C = [(-.21, .30), (-.235, .10), (-.225, -.14), (-.265, -.33), (-.20, -.30), (0, -.32), (.20, -.30), (.265, -.33), (.225, -.14), (.235, .10), (.21, .30)]; P = line([(x + g.normal(0, .008), y + g.normal(0, .008), 0) for x, y in C], 90)[:, :2].tolist() + [(.21 * math.cos(a), .30 + .035 * math.sin(a)) for a in np.linspace(.1, math.pi - .1, 14)]; m = tone(K, f'{name}{light}', light, bump=(160, .5, .002)); K.flat(name, [P], .022, .008, m, loc=(0, 0, .016), par=e); D = tone(K, 'void', .012); K.flat('mouth', [[(.185 * math.cos(a), .295 + .026 * math.sin(a)) for a in np.linspace(0, TAU, 40, endpoint=False)]], .002, 0, D, loc=(0, 0, .034), par=e); f = tone(K, 'fold', .60)
    for q in ([(-.12, .24, 0), (-.10, .10, 0), (-.13, -.02, 0)], [(.09, .25, 0), (.115, .12, 0), (.10, .04, 0)], [(-.21, -.27, 0), (-.13, -.20, 0), (-.10, -.12, 0)], [(.02, -.29, 0), (.0, -.21, 0), (.03, -.12, 0)]): tube(K, [(x, y, .035) for x, y, _ in q], .0026, f, 'fold', e)
    if patch:
        K.flat('patch', [[(.055, -.255), (.175, -.245), (.168, -.125), (.050, -.135)]], .004, .001, tone(K, 'patch', .50), loc=(0, 0, .036), par=e)
        for i in range(5):
            for (a, b), (c, d), n in (((.055, -.255), (.175, -.245), (0, 1)), ((.050, -.135), (.168, -.125), (0, 1)), ((.055, -.255), (.050, -.135), (1, 0)), ((.175, -.245), (.168, -.125), (1, 0))): q = (i + .5) / 5; x, y = a + (c - a) * q, b + (d - b) * q; tube(K, [(x - n[0] * .010, y - n[1] * .010, .040), (x, y, .041), (x + n[0] * .010, y + n[1] * .010, .040)], .0022, D, 'stitch', e, 3)
    return e
