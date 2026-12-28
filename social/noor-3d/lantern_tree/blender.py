"""Little Lantern: the tree that cried (Bukhari 3583 to 3585), in felt, wool and wood. The first mosque: palm trunks, a roof of palm leaves, a floor of sand. The old trunk is the toy to love; a grey kitten is our eyes. The Prophet is never shown, nor a shadow, nor a thing of his: under the words about him there is no kitten, only the hall and the old trunk by itself, and at last the spots its tears left on the sand. The people are only spoken of. One unbroken shot, timed on the narrator (time.json)."""
import json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..'), os.path.join(H, '..', 'lantern_branch')]
from kit3d import *
import more
from more import A, L2, LN, key, gone, rod, egg, soft, stitches
T = json.load(open(H + '/time.json')); st, w = T['st'], T['w']; DURATION = T['end']; SETTINGS = dict(L2.SETTINGS); EVE = st[8] - .9
OLD = A([0., 1.0]); TALL = 3.15; ROOF = 5.35  # the old trunk
WEEP = st[4] - .1; HELD = w[6][-1] + .5; QUIET = w[7][-1] + .2
PASS = w[3][1]; CAME = w[6][11]
def sand(X, Y): return .10 * (noise(X * .35 + 7, Y * .35 + 3, 31, 3) - .5) + .012 * np.sin(Y * 9 + 2.5 * noise(X * .5, Y * .5, 12, 2) * 6)
sz = lambda x, y: float(sand(A([[float(x)]]), A([[float(y)]]))[0, 0])
NOOK = (-2.3, .05, -1.2)  # from here the kitten sees everything, and we see neither the trunk nor the steps behind it: only its face
KEYS = [(0, (-.98, .52, -1.35)), (w[0][-1] - .1, (-.98, .52, -1.35)), (w[1][0] - .15, (-3.2, .05, -1.2)), (w[1][-1] - .95, (-3.2, .05, -1.2)), (w[1][-1] + .3, (-.98, .52, -1.35)), (w[2][0] + .3, (-.98, .52, -1.35)), (w[2][3], (-.4, -.40, -.2)), (w[2][6], (1.45, -.15, -.45)), (w[2][12], (1.45, -.15, -.45)), (w[2][12] + .4, (1.3, -.25, -2.9)), (st[3] - .55, (-2.1, 0, -2.8)), (st[3] - .1, NOOK), (w[4][13] + .2, NOOK), (w[5][3] - .1, (-1.02, .50, -.35)), (w[5][-1] + .15, (-1.02, .50, -.35)), (st[6] + .3, NOOK), (w[8][1], NOOK), (w[8][6], (-1.5, .35, .1)), (w[8][9], (-1.05, .80, .08))]
def place(t):
    """the kitten's place and heading; it goes in small hops"""
    v = [key(t, [(a, p[i]) for a, p in KEYS]) for i in range(3)]; q = [key(t + .06, [(a, p[i]) for a, p in KEYS]) for i in range(2)]; go = min(1, math.hypot(q[0] - v[0], q[1] - v[1]) / .05); return *v, go
def gaze(t):
    """head: turned to the side (minus is to the left of the picture when it faces us), raised; ears; eyes shut"""
    p = [w[3][8], w[3][8] + .45, w[3][9] + .5]; climb = sum(ease(a, a + .22, t) for a in p) / 3
    yaw = [(0, .1), (1.2, 0), (w[0][11], .5), (w[0][14], 0), (w[1][8] - .3, 0), (w[1][10], .75), (w[1][-1], .6), (w[2][0], 0), (w[2][6], 0), (w[2][12], .2), (st[3] - .4, 0), (PASS - .3, -.60), (PASS + .1, -.60), (w[3][7], .75), (w[3][9], 1.0), (WEEP, .95), (w[4][3], .1), (w[4][6], -.7), (w[4][8], .85), (w[4][10], -.2), (w[4][12], .95), (w[5][3], .35), (w[6][3], .35), (w[6][6], .95), (w[6][10], .95), (w[6][13], .80), (w[6][15], .90), (w[6][-1] + .6, .70), (st[7], .5), (w[8][1], .6), (w[8][5], 0), (w[8][11], -.1), (w[8][-1], -.60)]
    pit = [(0, .05), (w[0][10], .0), (w[0][13], .35), (w[0][-1], .05), (w[2][0], .05), (w[2][6], -.35), (st[3] - .5, -.35), (st[3] - .1, .25), (w[3][7], .30)]; pit = key(t, pit) + .30 * climb if t < WEEP + .3 else key(t, [(WEEP + .3, .60), (w[4][3], .10), (w[4][8], .10), (w[5][3] - .2, .50), (w[6][3], .5), (w[6][6], .62), (w[6][10], .62), (w[6][13], .25), (w[6][-1] + .6, .28), (st[7], .0), (w[8][5], .15), (w[8][-1], .10)])
    ears = .15 * math.sin(t * 2.1) + key(t, [(w[4][3] - .1, 0), (w[4][3] + .15, 1), (w[5][0], 1), (w[5][3], -.8), (w[6][5], -.6), (w[6][10], .8), (w[6][-1], 0)]); shut = max(ease(w[6][-1] + .5, w[6][-1] + 1.3, t) * (1 - ease(w[8][0] - .2, w[8][0], t)), ease(w[8][-1] + .1, w[8][-1] + .6, t), ease(w[1][10] + .1, w[1][10] + .4, t) * (1 - ease(w[1][-1] - .4, w[1][-1] - .1, t)), *[1. * (0 <= t - b < .13) for b in (.9, 5.2, 17.9, 23.4, 29.0, 34.6, 40.2)]); return key(t, yaw), pit, ears, shut
def build(bpy, ctx):
    S = more.world(bpy, ctx, True); K, F, tube, wool, merge, bez, felt, fuzz = (S[k] for k in ('K', 'F', 'tube', 'wool', 'merge', 'bez', 'felt', 'fuzz')); r = np.random.default_rng(4)
    for o in list(K.D.objects):  # the hills and the sky stay, for the doorway and the gaps in the roof
        if o.name.split('.')[0] in ('hill', 'dome') or o.name.split('.')[0] == 'stitch' and o.location.y > 10: o.hide_render = False
    # low rounded shape for the many
    a = np.linspace(0, 2 * math.pi, 10, endpoint=False); b = np.linspace(-1.3, 1.3, 6); lv = np.stack([np.cos(b)[:, None] * np.cos(a), np.cos(b)[:, None] * np.sin(a), np.sin(b)[:, None] * np.ones(10)], -1).reshape(-1, 3); lf = np.array([q for i in range(5) for j in range(10) for q in ((i * 10 + j, i * 10 + (j + 1) % 10, i * 10 + 10 + (j + 1) % 10), (i * 10 + j, i * 10 + 10 + (j + 1) % 10, i * 10 + 10 + j))])
    def scales(R, H_, n, step, size, tilt, q, skip=lambda a, z: False):
        out_ = []
        for i, z in enumerate(np.arange(.12, H_ - .1, step)):
            for j in range(n):
                a = (j + .5 * (i % 2)) * 2 * math.pi / n + q.uniform(-.06, .06)
                if skip(a, z): continue
                v = lv * A(size) * q.uniform(.88, 1.12, 3); c, s = math.cos(tilt), math.sin(tilt); v = np.stack([v[:, 0] * c + v[:, 2] * s, v[:, 1], -v[:, 0] * s + v[:, 2] * c], 1) + (R(z) - .01, 0, 0); c, s = math.cos(a), math.sin(a); out_.append((np.stack([v[:, 0] * c - v[:, 1] * s, v[:, 0] * s + v[:, 1] * c, v[:, 2] + z], 1), lf))
        return out_
    pillar = [felt('pil%d' % i, c, .95, 18) for i, c in enumerate(('#8b6f55', '#9c7f62', '#7a604a'))]; hair = felt('coir', '#b79c78', .95)
    def trunk(R, H_, mat, hm, q, n=9, step=.21, size=(.075, .20, .19), nf=9000, L=.10, **kw):
        z = np.linspace(-.3, H_, 40); aa = np.linspace(0, 2 * math.pi, 40); AA, Z = np.meshgrid(aa, z); RR = np.vectorize(R)(Z); core = K.grid('core', RR * np.cos(AA), RR * np.sin(AA), Z, mat, **kw); s = merge('scale', scales(R, H_, n, step, size, .30, q, kw.pop('skip', lambda a, z: False)), mat, **kw)
        u, zz = q.uniform(0, 2 * math.pi, nf), q.uniform(0, H_, nf); P = np.stack([(np.vectorize(R)(zz) + .05) * np.cos(u), (np.vectorize(R)(zz) + .05) * np.sin(u), zz], 1); f = merge('coir', [fuzz(P, np.stack([np.cos(u), np.sin(u), 0 * u + .8], 1) / 1.28, L, .005, q, wild=1.1)], hm, **kw); return core, s, f
    base = [trunk(lambda z, k=k: .40 - .012 * z + .035 * math.sin(z * 1.3 + k), 5.4, pillar[k], hair, np.random.default_rng(60 + k)) for k in range(3)]
    PIL = [(-3.2, 3.3), (-6.3, 3.4), (1.55, 4.1), (4.9, 3.6), (8.0, 3.8), (-1.3, 5.2), (-4.9, 5.6), (6.4, 5.7), (3.2, 5.9)]
    for i, (x, y) in enumerate(PIL):
        for o in base[i % 3]: c = o.copy(); K.C.objects.link(c); c.location = (x, y, sz(x, y)); c.rotation_euler = (r.uniform(-.02, .02), r.uniform(-.02, .02), r.uniform(0, 6))
    [gone(o) for q in base for o in q]
    # the floor: sand of pale wool
    X, Y = np.meshgrid(np.linspace(-14, 14, 520), np.linspace(-7, 8, 330)); K.grid('floor', X, Y, sand(X, Y), felt('sandm', '#d9c49c', .97, 26)); n = 230000; px, py = r.uniform(-7, 7, n), -4.5 + 11 * r.random(n) ** 1.3; merge('sandf', [fuzz(np.stack([px, py, sand(px[None], py[None])[0]], 1), np.tile((0., 0., 1.), (n, 1)), .045, .006, r, wild=1.8)], felt('sandh', '#ecdcb8'))
    # the wall: bricks of felt, laid by hand, with a doorway to the day outside
    bm = [felt('bri%d' % i, c, .97, 12) for i, c in enumerate(('#cdb08a', '#c2a37c', '#d8bf9b', '#c7a882'))]; parts = [[], [], [], []]; DX = (-2.75, -.55); bv = lv
    import bmesh; b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.bevel(b, geom=b.edges[:] + b.verts[:], offset=.13, segments=3, profile=.6, affect='EDGES'); bmesh.ops.triangulate(b, faces=b.faces[:]); b.verts.ensure_lookup_table(); bv = np.array([q.co for q in b.verts]); bf = np.array([[q.index for q in p.verts] for p in b.faces]); b.free()
    for i in range(12):
        z = .20 + i * .455
        for j in range(-11, 12):
            x = (j + .5 * (i % 2)) * .98; l, h_ = x - .46, x + .46
            if z < 3.25 and h_ > DX[0] and l < DX[1]:
                if l < DX[0] - .12: h_ = DX[0]
                elif h_ > DX[1] + .12: l = DX[1]
                else: continue
            v = bv * (h_ - l, .55, .43) + ((h_ + l) / 2, 7.0 + r.uniform(-.03, .03), z + r.uniform(-.012, .012)); parts[int(r.integers(4))].append((v, bf))
    for q, m in zip(parts, bm): merge('brick', q, m)
    K.box('lintel', (2.75, .75, .30), S['wood'], .05, loc=((DX[0] + DX[1]) / 2, 6.92, 3.50)); K.box('mortar', (26, .3, 5.4), felt('mortar', '#b0936c', .97), 0, loc=(12.45 , 7.15, 2.7)); K.box('mortar', (24, .3, 5.4), K.D.materials['mortar'], 0, loc=(-14.75, 7.15, 2.7))
    X, Y = np.meshgrid(np.linspace(-20, 14, 60), np.linspace(7.2, 17, 40)); K.grid('out', X, Y, 0 * X - .1, F['moss2'])
    # the roof: beams of palm wood, and leaves laid over them with the light between
    for y in (-2.6, -.4, 2.2, 3.6, 5.3, 6.6): merge('beam', [tube([(x, y + .04 * math.sin(x), ROOF - .02 + .03 * math.sin(x * 1.7 + y)) for x in np.linspace(-12, 12, 30)], .15, 12)], pillar[1])
    gm = [K.mat('frond%d' % i, c, .75, bump=(40, .15, .004), Specular_IOR_Level=.25, Transmission_Weight=.0, Subsurface_Weight=.0) for i, c in enumerate(('#7f8f3e', '#98994c', '#b59d58', '#5f7234'))]; FR = []
    for k in range(4):
        q = np.random.default_rng(90 + k); P = []
        for u in np.linspace(.10, 1, 46):
            for s in (-1, 1):
                L = .95 * math.sin(math.pi * min(1, u * .78 + .18)) ** .7 * q.uniform(.85, 1.1); W_ = .055; a = .75 - .35 * u + q.uniform(-.07, .07); d = A([math.cos(a), s * math.sin(a), 0]); p = A([4.2 * u, 0, .10 * math.sin(u * 3)]); m = np.cross(d, (0, 0, 1)); dr = q.uniform(.08, .20)
                P.append((A([p - m * W_ * .5, p + m * W_ * .5, p + d * L * .45 + m * W_ + (0, 0, .02), p + d * L * .45 - m * W_ + (0, 0, .02), p + d * L * .45 + (0, 0, -.02), p + d * L - (0, 0, dr), p + (0, 0, -.015)]), np.array([(0, 6, 4), (0, 4, 3), (6, 1, 2), (6, 2, 4), (3, 4, 5), (4, 2, 5)])))
        P.append(tube([(4.2 * u, 0, .10 * math.sin(u * 3)) for u in np.linspace(-.05, 1, 14)], np.linspace(.055, .012, 14), 7)); FR.append(merge('frm', P, None, smooth=False))
    S['frond'] = []
    for i in range(128):
        m = FR[i % 4].copy(); m.materials.clear(); m.materials.append(gm[int(r.integers(4))]); s = r.choice([-1, 1]); x = -8.5 + 17 * ((i * .618) % 1); y = r.uniform(-3.2, 3.6) if s > 0 else r.uniform(1.0, 7.4); o = K.add('frond', m, loc=(x, y, ROOF + .16 + .05 * (i % 7)), rot=(r.uniform(-.15, .15), r.uniform(-.03, .05), s * math.pi / 2 + r.uniform(-.30, .30))); o.scale = (1.0, 1, 1); S['frond'].append((o, tuple(o.rotation_euler), r.uniform(0, 6)))
    # the old trunk, honey brown and a little crooked; two knots in the bark; cut flat, without a leaf
    hero = K.empty('old', (*OLD, sz(*OLD))); S['old'] = hero; hm = felt('oldb', '#c0935f', .95, 20); R = lambda z: .47 - .035 * z + .03 * math.sin(z * 1.7 + 1) + .10 * max(0, .5 - z) ** 1.5; KN = [(-.17, 2.02), (.17, 1.98)]; S['R'] = R
    keep = lambda a, z: any(abs(math.sin(a) + 1) < .35 and abs(math.cos(a) * R(z) - x) < .20 and abs(z - zz) < .17 for x, zz in KN); q = np.random.default_rng(71); z = np.linspace(-.3, TALL, 60); AA, Z = np.meshgrid(np.linspace(0, 2 * math.pi, 60), z); RR = np.vectorize(R)(Z); K.grid('ocore', RR * np.cos(AA), RR * np.sin(AA), Z, hm, par=hero); merge('oscale', scales(R, TALL, 10, .20, (.060, .185, .17), .24, q, keep), hm, par=hero); u, zz = q.uniform(0, 2 * math.pi, 7000), q.uniform(0, TALL, 7000); ok = ~((np.abs(np.sin(u) + 1) < .3) & (np.abs(zz - 2.0) < .2)); u, zz = u[ok], zz[ok]; P = np.stack([(np.vectorize(R)(zz) + .05) * np.cos(u), (np.vectorize(R)(zz) + .05) * np.sin(u), zz], 1); merge('ocoir', [fuzz(P, np.stack([np.cos(u), np.sin(u), 0 * u + .6], 1) / 1.17, .075, .004, q, wild=1.1)], felt('coir2', '#dcb987', .95), par=hero)
    K.lathe('otop', [(0, .03), (.30, .035), (R(TALL) - .01, .0), (R(TALL) + .02, -.08)], K.mat('cut', '#e6c48c', .8, bump=(30, .3, .01)), 60, loc=(0, 0, TALL), par=hero); a = np.linspace(0, 2 * math.pi, 60); merge('oring', [tube(np.stack([k * np.cos(a) * (1 + .04 * np.sin(3 * a + k * 9)), k * np.sin(a), 0 * a + .036], 1), .008, 5) for k in (.07, .14, .21, .28)], hm, par=hero, loc=(0, 0, TALL))
    for x, zz in KN: y = -math.sqrt(R(zz) ** 2 - x * x); e = K.empty('knot', (x, y - .035, zz), hero); e.rotation_euler = (0, 0, math.atan2(x, -y)); merge('knot', [tube(np.stack([k * 1.1 * np.cos(a), .012 * np.sin(2 * a) - .02 * (.1 - k) * 8, k * np.sin(a)], 1), .017, 6) for k in (.035, .066, .096)], felt('knotm', '#6d4222', .9), par=e); K.lathe('knh', [(0, .0), (.10, .012)], hm, 30, par=e, rot=(math.radians(90), 0, 0))
    for zz in (1.18, 1.24, 1.30): merge('wrap', [tube(np.stack([(R(zz) + .085) * np.cos(a), (R(zz) + .085) * np.sin(a), 0 * a + zz + .012 * np.sin(5 * a + zz * 40)], 1), .030, 8)], felt('wrapm', '#d9694a', .9), par=hero)
    # tears of glass, and the dark spots they leave on the sand
    gl = K.mat('tear', '#6fc3ee', .04, Transmission_Weight=.55, IOR=1.36, Specular_IOR_Level=.9, Coat_Weight=1.); wet = felt('wet', '#b39a70', .75); S['tear'] = []; n0 = [WEEP + .2 + .62 * i + .11 * (i % 3) for i in range(60)]; S['tt'] = [x for x in n0 if x < HELD - .5] + [w[7][1], w[7][3] + .5, w[7][6]]
    for i, x in enumerate(S['tt']):
        o = K.lathe('tear', [(0, .095), (.012, .075), (.034, .035), (.044, 0), (.034, -.032), (0, -.045)], gl, 28); o.scale = (1.25, 1.1, 1.25); s = K.lathe('spot', [(0, .0), (.07, -.002), (.10, -.012)], wet, 24); q = r.normal(0, 1, 2); S['tear'].append((o, s, KN[i % 2], x, q))
    # the new place to stand: three steps of tamarisk wood, pegs, a rail; the shavings of the carpenter around it
    e = K.empty('minbar', (3.35, 1.75, sz(3.3, 1.7))); e.rotation_euler = (0, 0, -.38); wd = [K.mat('mw%d' % i, c, .5, bump=(12, .22, .012)) for i, c in enumerate(('#d6a267', '#c58d52', '#e3b67c'))]
    for i in range(3): K.box('step', (.66, 1.15, .12), wd[i % 3], .025, par=e, loc=(-.75 + .66 * i, 0, .52 + .50 * i)); K.box('riser', (.09, 1.05, .50 + .50 * i), wd[(i + 1) % 3], .02, par=e, loc=(-1.03 + .66 * i, 0, .25 + .25 * i - .02)); [K.box('sidep', (.60, .08, .46 + .5 * i), wd[(i + 2) % 3], .02, par=e, loc=(-.74 + .66 * i, s * .50, .23 + .25 * i)) for s in (-1, 1)]; [K.lathe('peg', [(0, .02), (.035, .015), (.04, 0)], wd[1], 18, par=e, loc=(-.75 + .66 * i + x, y, .585 + .50 * i)) for x in (-.22, .22) for y in (-.45, .45)]
    for s in (-1, 1): K.lathe('postm', [(0, 0), (.075, 0), (.075, 2.35), (.11, 2.40), (.12, 2.5), (.08, 2.6), (0, 2.62)], wd[1], 36, par=e, loc=(.98, s * .56, 0)); K.lathe('postm', [(0, 0), (.06, 0), (.06, 1.05), (.09, 1.10), (.09, 1.17), (0, 1.22)], wd[1], 36, par=e, loc=(-1.02, s * .56, 0)); merge('rail', [tube([(-1.02, s * .56, 1.0), (.98, s * .56, 2.2)], .045, 10)], wd[2], par=e)
    K.box('back', (.09, 1.05, .75), wd[0], .03, par=e, loc=(.98, 0, 1.98)); S['curl'] = []
    for i in range(14):
        q = r.uniform(1.5, 2.6) * 2 * math.pi; a = np.linspace(0, q, 40); R_ = .030 + .0065 * a; v = np.linspace(-.07, .07, 3); G = R_[:, None] * np.cos(a)[:, None] * np.ones(3), v[None] + .10 * a[:, None] / q, R_[:, None] * np.sin(a)[:, None] * np.ones(3); x, y = (2.25, -.22) if i == 0 else (r.uniform(1.6, 4.3), r.uniform(-.25, .75)); o = K.grid('curl', *G, wd[2], loc=(x, y, sz(x, y) + .12), rot=(r.uniform(-.2, .2), 0, r.uniform(0, 6))); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .008; S['curl'].append(o)
    m = K.empty('mallet', (2.75, .30, sz(2.75, .3) + .13)); m.rotation_euler = (0, 0, .5); K.lathe('mh', [(0, -.21), (.12, -.21), (.14, -.18), (.14, .18), (.12, .21), (0, .21)], wd[1], 40, par=m, rot=(math.radians(90), 0, 0)); K.lathe('mst', [(0, 0), (.035, 0), (.04, .85), (0, .87)], wd[2], 20, par=m, rot=(0, math.radians(96), 0))
    # the kitten: grey wool with darker stripes and a cream bib
    k = K.empty('kit'); S['kit'] = k; b = K.empty('kb', par=k); g1, g2, cr = felt('kg1', '#a9b3ba', .95), felt('kg2', '#6d7883', .95), F['cream']
    def fur(name, parts, base, n, L, fn, par, vox=.032, it=6, bare=()):
        o = soft(S, name, parts, base, None, vox, it, par=par); me = o.data; me.calc_loop_triangles(); T_ = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', T_); T_ = T_.reshape(-1, 3); V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); a, b_, c = V[T_[:, 0]], V[T_[:, 1]], V[T_[:, 2]]; N = np.cross(b_ - a, c - a); ar = np.linalg.norm(N, axis=1) + 1e-12; q = np.random.default_rng(len(V)); i = q.choice(len(T_), n, p=ar / ar.sum()); u, v = q.random((2, n)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; P = a[i] + (b_ - a)[i] * u[:, None] + (c - a)[i] * v[:, None]; NN = (N / ar[:, None])[i]
        if (NN * (P - V.mean(0))).sum(1).mean() < 0: NN = -NN
        ok = np.all([np.linalg.norm(P - A(c), axis=1) > q_ for c, q_ in bare], 0) if bare else np.ones(len(P), bool)
        if bare: S['klidf'] = merge(name + 'l', [fuzz(P[~ok], NN[~ok], .024, .0036, q, wild=.5)], g1, par=par)  # the short wool of the eyelids, seen when the eyes are shut
        P, NN = P[ok], NN[ok]; z = fn(P)
        for j, mt in enumerate((g1, g2, cr)):
            if (z == j).any(): merge(name + 'f', [fuzz(P[z == j], NN[z == j], L, .0034, q, wild=1.0)], mt, par=par)
        return o
    fb = lambda P: np.where((P[:, 0] > .17) & (np.abs(P[:, 1]) < .17) & (P[:, 2] > .3), 2, np.where((np.sin(P[:, 2] * 24 + 3 * np.abs(P[:, 1])) > .35) & (P[:, 0] < .16), 1, 0))
    fur('kbody', [egg(S, (.04, 0, .58), (.27, .25, .36)), egg(S, (-.17, 0, .32), (.35, .32, .31)), egg(S, (-.08, .23, .22), (.26, .13, .21)), egg(S, (-.08, -.23, .22), (.26, .13, .21)), egg(S, (.22, .28, .065), (.17, .075, .065)), egg(S, (.22, -.28, .065), (.17, .075, .065)), egg(S, (.09, 0, .86), (.20, .20, .18))], g1, 26000, .055, fb, b); S['kb'] = b; S['kleg'] = []
    for s in (-1, 1): j = K.empty('kl', (.21, s * .125, .60), b); fur('kleg', [rod(S, [(0, 0, 0), (.03, 0, -.28), (.05, 0, -.50)], (.095, .075, .07)), egg(S, (.09, 0, -.535), (.11, .078, .065))], g1, 4200, .04, lambda P: np.where(P[:, 2] < -.42, 2, np.where(np.sin(P[:, 2] * 30) > .5, 1, 0)), j, .026, 4); S['kleg'].append((j, s))
    h = K.empty('kh', (.12, 0, .98), b); S['kh'] = h; fh = lambda P: np.where((P[:, 0] > .20) & (P[:, 2] < .16) & (np.abs(P[:, 1]) < .20), 2, np.where((np.sin(P[:, 1] * 38 + 1.57) > .35) & (P[:, 2] > .30) | (P[:, 0] < .10) & (np.sin(P[:, 2] * 32) > .45), 1, 0)); fur('khead', [egg(S, (.04, 0, .18), (.30, .335, .275)), egg(S, (.15, .16, .10), (.16, .15, .13)), egg(S, (.15, -.16, .10), (.16, .15, .13)), egg(S, (.27, .055, .075), (.10, .085, .070)), egg(S, (.27, -.055, .075), (.10, .085, .070)), egg(S, (.23, 0, .03), (.09, .08, .05))], g1, 13000, .042, fh, h, .028, 5, [((.292, s * .138, .205), .118) for s in (-1, 1)])
    S['kear'] = []
    for s in (-1, 1):
        j = K.empty('ke', (.03, s * .20, .37), h); G = np.linspace(0, 1, 12)[:, None], np.linspace(-1, 1, 11)[None]; W_ = .165 * (1 - G[0]) ** .8 + .004; Y = W_ * G[1]; X = -.09 * (G[1] ** 2) * (1 - G[0]) + .05; o = K.grid('kear', X, Y, .33 * G[0] * np.ones(11) - .05, g1, par=j); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .045; m.offset = -1; m = o.modifiers.new('b', 'SUBSURF'); m.levels = m.render_levels = 1; K.grid('kin', X + .012, Y * .68, .33 * G[0] * np.ones(11) * .76 - .02, F['coral'], par=j); n = 1500; q = np.random.default_rng(3); u, v = q.random(n) ** 1.4, q.uniform(-1, 1, n); W_ = .165 * (1 - u) ** .8; merge('kef', [fuzz(np.stack([-.09 * v * v * (1 - u) + .0, W_ * v, .33 * u - .05], 1), np.tile((-.8, 0, .6), (n, 1)), .045, .0034, q, wild=.9)], g1, par=j); S['kear'].append((j, s))
    am, S['keye'], S['kshut'] = K.mat('iris', '#dc9c2c', .35, Coat_Weight=.25), [], []
    for s in (-1, 1):
        j = K.empty('key', (.306, s * .140, .205), h); j.rotation_euler = (0, -.16, s * .34); rr = (0, math.radians(90), 0); K.lathe('iris', [(0, .040), (.045, .034), (.072, .014), (.080, -.02), (.070, -.05)], am, 36, par=j, rot=rr); o = K.lathe('pupil', [(0, .048), (.034, .042), (.056, .031), (.058, .02)], S['bead'], 30, par=j, rot=rr); K.lathe('kspk', [(0, .008), (.012, .005), (.017, 0)], K.mat('kspark', '#ffffff', .3, emit=1.2), 16, par=j, loc=(.046, -.022, .026), rot=rr); K.lathe('rim', [(.072, .012), (.084, .010), (.092, -.02)], S['bead'], 36, par=j, rot=rr); S['keye'].append(j)
        j2 = K.empty('ksh', (.316, s * .138, .20), h); j2.rotation_euler = (0, -.16, s * .34); merge('lid', [tube([(.028 - .9 * y * y, y, -.035 + 5.5 * y * y) for y in np.linspace(-.075, .075, 11)], .012, 7)], S['bead'], par=j2); S['kshut'].append(j2)
    merge('knose', [egg(S, (.368, 0, .118), (.022, .036, .024))], F['coral'], par=h); merge('kmouth', [tube(bez((.365, 0, .095), (.362, 0, .06), (.35, s * .035, .040), (.33, s * .07, .060)), .0075, 6) for s in (-1, 1)], S['bead'], par=h); merge('kwh', [tube(bez((.32, s * .09, .075 + .02 * i), (.33, s * .24, .085 + .04 * i), (.27, s * .40, .06 + .055 * i)), .0032, 4) for s in (-1, 1) for i in (-1, 0, 1)], F['linen'], par=h)
    S['ktail'] = []; p = K.empty('kt', (-.44, 0, .15), b)
    for i in range(9): q = .078 - .003 * i; fur('ktl', [egg(S, (-.07, 0, 0), (.115, q, q))], (g1, g2)[i % 2 if i < 8 else 1], 900, .05, lambda P, i=i: np.full(len(P), 1 if i % 2 or i == 8 else 0), p, .03, 2); S['ktail'].append(p); p = K.empty('kt', (-.135, 0, 0), p)
    # the little lamp of the series
    e = [o for o in K.D.objects if o.name.split('.')[0] == 'lamp' and o.type == 'EMPTY'][0]; e.location = (-1.9, 1.95, sz(-1.9, 1.95)); back = lambda o: (setattr(o, 'hide_render', False), [back(c) for c in o.children]); back(e); L = K.D.lights.new('lp2', 'POINT'); L.color = lin('#ffa64d')[:3]; L.shadow_soft_size = .07; S['lp'] = K.add('lp2', L, loc=(0, 0, .40), par=e)
    # the light: the sun behind the leaves and the doorway, the open court behind us
    S['sunl'] = K.sun((.32, -.80, -.72), 9.0, '#ffdca6', .012); S['court'] = K.area((-3.5, -9, 5.2), (0, 1.5, 1.2), 8, 560, '#fdf3e6'); S['side'] = K.area((8, -3, 3.5), (0, 1, 1.5), 4, 90, '#ffdcae'); [setattr(o, 'visible_camera', False) for o in K.D.objects if o.type == 'LIGHT']
    # the sand in front stays calm where the words stand: an unseen cloth close over it keeps the bright spots of the sun away, softly
    me = K.D.meshes.new('shade'); me.from_pydata([(0, 0, -30)] * 12, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(5)]); at = me.color_attributes.new('a', 'FLOAT_COLOR', 'POINT'); ma = K.D.materials.new('shade'); ma.use_nodes = True; n, l = ma.node_tree.nodes, ma.node_tree.links
    c = n.new('ShaderNodeVertexColor'); c.layer_name = 'a'; tr = n.new('ShaderNodeBsdfTransparent'); l.new(c.outputs[0], tr.inputs[0]); l.new(tr.outputs[0], n['Material Output'].inputs['Surface']); me.materials.append(ma); o = K.D.objects.new('shade', me); bpy.context.scene.collection.objects.link(o); S['shade'] = o
    for q in ('camera', 'diffuse', 'glossy', 'transmission', 'volume_scatter'): setattr(o, 'visible_' + q, False)
    cl = K.D.collections.new('not the sun'); cl.objects.link(o); cl.collection_objects[0].light_linking.link_state = 'EXCLUDE'  # only the sun is held back, not the light of the open court
    for q in (S['court'], S['side']): q.light_linking.blocker_collection = cl
    return S
def camera(t):
    o = A([*OLD, 0]); k = lambda s: A([*place(s)[:2], 0]); a, m = k(0), k(st[3]); mb = A([3.35, 1.75, 0])
    K = [(0, (a + (.32, -2.10, 1.05), a + (.16, 0, 1.02), 33, a + (.1, -.2, 1.0))), (1.3, (a + (.36, -2.25, 1.05), a + (.25, 0, 1.05), 33, a + (.1, -.2, 1.0))), (w[0][7], (o + (-.35, -3.9, 1.5), o + (-.10, 0, 1.55), 29, o + (0, -.5, 1.5))), (w[0][13], (o + (.1, -3.7, 2.3), o + (0, 0, 2.55), 29, o + (0, -.5, 2.6))), (w[0][16], (o + (.1, -3.7, 2.3), o + (0, 0, 2.6), 29, o + (0, -.5, 2.6))),
         (w[0][-1], (o + (.7, -5.0, 1.45), o + (.05, 0, 1.75), 25, o + (0, -.5, 1.5))), (w[1][0], (o + (.55, -4.0, 1.4), o + (.20, 0, 1.70), 28, o + (0, -.5, 1.5))), (w[1][-1] - .85, (o + (.25, -3.6, 1.45), o + (.10, 0, 1.85), 28, o + (0, -.5, 1.6))), (w[1][-1] + .5, (o + (-.4, -3.3, 1.3), o + (-.18, 0, 1.45), 30, o + (-.2, -.5, 1.4))), (w[2][0], (o + (-.3, -3.4, 1.3), o + (-.10, 0, 1.45), 30, o + (-.2, -.5, 1.4))),
         (w[2][6], (mb + (-1.35, -4.5, 1.2), mb + (-1.10, 0, 1.0), 27, mb + (-1.4, -1.3, .8))), (w[2][9], (mb + (-1.2, -4.4, 1.2), mb + (-.90, 0, 1.05), 27, mb + (-1.0, -1.0, .8))), (w[2][13], (mb + (-.8, -4.6, 1.9), mb + (-.25, 0, 1.75), 28, mb + (0, -.4, 1.5))), (w[2][-1] + .1, (mb + (-1.2, -4.9, 2.0), mb + (-.55, 0, 1.75), 27, mb + (0, -.4, 1.5))),
         (st[3] + .5, (o + (1.0, -4.0, 1.4), o + (.62, 0, 1.6), 28, o + (0, -.5, 1.5))), (w[3][-1] + .35, (o + (.62, -3.6, 1.45), o + (.42, 0, 1.75), 28, o + (0, -.5, 1.6))), (st[4] + .3, (m + (.55, -1.62, .90), m + (.04, 0, 1.06), 32, m + (.1, -.25, 1.0))), (w[4][5], (m + (.58, -1.62, .95), m + (.05, 0, 1.03), 32, m + (.1, -.25, 1.0))), (w[4][-1] + .3, (m + (.70, -2.2, .95), m + (.06, 0, 1.0), 32, m + (.1, -.2, .9))),
         (w[5][3] + .1, (o + (-.25, -3.2, 1.25), o + (-.32, 0, 1.45), 30, o + (-.1, -.5, 1.5))), (w[5][-1], (o + (-.14, -2.95, 1.45), o + (-.12, 0, 1.62), 32, o + (0, -.5, 1.8))), (w[6][2], (o + (.05, -2.70, 1.40), o + (.02, 0, 1.76), 33, o + (0, -.5, 1.9))), (w[6][7], (o + (.06, -2.55, 1.30), o + (0, 0, 1.72), 33, o + (0, -.5, 1.9))),
         (w[6][10], (o + (.22, -2.7, 1.15), o + (.08, 0, .95), 36, o + (0, -.7, .4))), (w[6][-1] + .4, (o + (-.05, -2.3, .95), o + (-.02, 0, .70), 38, o + (0, -.7, .3))), (st[7] + .1, (m + (1.2, -3.1, 1.1), m + (-.6, 0, 1.9), 28, m + (.1, -.2, .9))), (w[7][6] + .3, (m + (1.05, -2.6, 1.1), m + (-.6, 0, 1.9), 28, m + (.1, -.2, .9))),
         (w[7][-1] + .45, (o + (-.45, -3.8, 1.35), o + (-.65, 0, 1.55), 28, o + (0, -.5, 1.5))), (st[8] + .3, (o + (-.6, -3.8, 1.25), o + (-.85, 0, 1.30), 28, o + (-.8, -.5, 1.1))), (w[8][-1], (o + (-.55, -2.9, 1.15), o + (-.45, 0, 1.20), 30, o + (-.6, -.4, 1.0))), (w[8][-1] + 1.0, (o + (-.52, -2.9, 1.15), o + (-.43, 0, 1.22), 30, o + (-.6, -.4, 1.0))), (DURATION, (o + (-.25, -4.5, 1.25), o + (-.25, 0, 1.70), 28, o + (-.4, -.4, 1.0)))]
    kit = lambda s: k(s) + A([.33 * math.cos(place(s)[2]), .33 * math.sin(place(s)[2]), .03]); tr = o + (0, -.68, .02)  # the foot of the kitten, of the trunk, of the steps
    foot = lambda s: kit(s) if s < 1.4 or st[4] <= s < st[5] or st[7] < s < w[7][7] else A([3.0, -.35, .05]) if w[2][13] - .01 < s < st[3] + .4 else tr if s < w[2][0] + .1 or st[3] + .4 < s < st[4] or st[5] < s < st[7] or w[7][-1] < s < DURATION - .1 else None
    K = [(s, more.seat(x, foot(s), .60 if w[6][9] < s < w[6][-1] + .6 else .63, .085) if foot(s) is not None else x) for s, x in K]; return more.glide(K, t, .085)
def frame(bpy, ctx, S, i, t):
    K = S['K']; h = math.floor(t * 12 + 1e-6) / 12; n = int(round(h * 12)); q = np.random.default_rng(n + 9)
    # the sun: three Fridays pass over the sand while he speaks of them; at the end it goes down
    F0, F1 = st[1] - .1, w[1][8] - .2; d = 3 * ease(F0, F1, h); day = d - math.floor(d) if 0 < d < 3 else 0; sw = (day if day < .5 else day - 1) * 2; e = ease(EVE, EVE + 3.2, h); low = abs(sw) ** 2
    import mathutils; S['sunl'].rotation_euler = mathutils.Vector((.32 + 1.5 * sw - .35 * (h / DURATION - .3), -.80, -.72 + .30 * e)).to_track_quat('-Z', 'Y').to_euler(); S['sunl'].data.energy = 10.0 * (1 - .93 * low) * (1 - .72 * e); S['sunl'].data.color = [mix(a, b, max(low * .6, e)) for a, b in zip(lin('#ffd899')[:3], lin('#9fb2ea')[:3])]; dim = (1 - .45 * low) * (1 - .48 * e)
    S['court'].data.energy = 560 * dim; S['court'].data.color = [mix(a, b, e) for a, b in zip(lin('#fdf3e6')[:3], lin('#8ea6e6')[:3])]; S['side'].data.energy = 90 * dim; k = S['skym'].inputs; kn = max(e, low * .5); k['Base Color'].default_value = [mix(x, y, kn) for x, y in zip(lin('#f5d9a0'), lin('#33475f'))]; k['Emission Color'].default_value = [mix(x, y, kn) for x, y in zip(lin('#ffe7b8'), lin('#3a5270'))]; k['Emission Strength'].default_value = mix(1.1, .30, kn); S['bg'].inputs[0].default_value = [mix(x, y, kn) for x, y in zip(lin('#f3dfb8'), lin('#5a78b8'))]; S['bg'].inputs[1].default_value = mix(.42, .16, kn); more.lit(S, h, EVE + 1.0, 330)
    loc, to, lens = [A(x) if np.ndim(x) else x for x in camera(t)[:3]]; f = to - loc; f = f / np.linalg.norm(f); rt = np.cross(f, (0, 0, 1)); rt /= np.linalg.norm(rt); up = np.cross(rt, f); on = ease(w[0][-1] - .1, w[1][0] - .1, h) * (1 - ease(w[6][-1] + .5, w[6][-1] + 1.8, h))
    for i, (v, a) in enumerate([(-.36, 0), (-.46, .5), (-.56, 1), (-.75, 1), (-1.0, 1), (-1.3, 1)]):
        for j, u in enumerate((-1.3, 1.3)): d = f + (rt * u * 9 / 16 + up * v) * 18 / lens; p = loc + d * (.17 - loc[2]) / min(-.02, d[2]); S['shade'].data.vertices[2 * i + j].co = p; k = 1 - a * on; S['shade'].data.color_attributes['a'].data[2 * i + j].color = (k, k, k, 1)
    S['shade'].data.update()
    # the old trunk: it listens, it trembles, it grows still
    cry = ease(WEEP, WEEP + .5, h) * (1 - .55 * ease(HELD, w[7][3], h)) * (1 - .6 * ease(w[7][4], w[7][6] + .3, h)) * (1 - ease(w[7][7], QUIET, h)); ls = ease(w[1][11] - .1, w[1][-1] + .1, h) * (1 - ease(st[2] + .3, st[2] + 1.2, h)); S['old'].rotation_euler = (.010 * cry * q.normal(), .045 + .075 * ls + .012 * cry * q.normal() + .03 * cry * math.sin(h * 2.6), .012 * cry * q.normal())
    R = S['R']; z0 = sz(*OLD); wm = S['old'].matrix_basis if False else None; rot = mathutils.Euler(S['old'].rotation_euler).to_matrix()
    for o, s, (x, zk), a, r_ in S['tear']:
        u = h - a; slide = 1.05; fall = 1.45
        if u < 0: o.location = s.location = (0, 0, -40); continue
        if u < .35: z = zk - .06; g = ease(0, .35, u)
        else: v = u - .35; z = zk - .06 - .55 * v - 1.15 * v * v; g = 1
        if z > .05: xx = x + .02 * math.sin(z * 7 + x * 9); y = -math.sqrt(max(.01, (R(z) + .075) ** 2 - xx * xx)); p = rot @ mathutils.Vector((xx, y - .012, z)); o.location = (OLD[0] + p.x, OLD[1] + p.y, z0 + p.z); o.scale = (1.75 * g, 1.5 * g, 1.75 * g); s.location = (0, 0, -40)
        else: o.location = (0, 0, -40); sx, sy = OLD[0] + x + .10 * r_[0], OLD[1] - .66 - .09 * abs(r_[1]); s.location = (sx, sy, sz(sx, sy) + .020); dry = 1 - ease(QUIET, QUIET + 5, h) * .5; g = ease(0, .2, u - 1.2) * dry; s.scale = (max(.01, g * .72), max(.01, g * .55), 1)
    for o, r0, p in S['frond']: k = .018 + .05 * cry * (h > w[6][-1]); o.rotation_euler = (r0[0] + k * math.sin(h * 1.9 + p), r0[1] + k * .6 * math.sin(h * 1.4 + p * 2) + .010 * cry * q.normal(), r0[2])
    # the kitten
    x, y, a, go = place(h); yaw, pit, ears, shut = gaze(h); hop = abs(math.sin(h * 8.2)) * go; lean = 0; hug = ease(w[8][10], w[8][13], h); lie = ease(w[6][-1] + 1.4, w[7][0], h) * (1 - ease(st[8] - .4, st[8] + .1, h)); play = ease(w[2][6] + .1, w[2][6] + .4, h) * (1 - ease(st[3] - 1.3, st[3] - 1.0, h)); start = max(0, 1 - abs(h - w[4][3] - .1) * 4)
    S['kit'].location = (x + .08 * lean, y + .10 * lean, sz(x, y) + .20 * hop + .06 * start); S['kit'].rotation_euler = (0, 0, a); S['kit'].scale = (1.05,) * 3; br = .012 * math.sin(h * 3.2); S['kb'].scale = (1 + .10 * lie, 1 + .08 * lie, 1 - .20 * lie + br); S['kb'].rotation_euler = (-.20 * lean, -.16 * hop + .24 * hug + .10 * play, 0); S['kb'].location = (.04 * hug, 0, .03 * hug)
    for j, s in S['kleg']: pat = play * (s > 0) * (.55 + .55 * math.sin(h * 7.5)); j.rotation_euler = (s * .10 * lie, -.45 * hop - pat - 1.22 * hug, s * (.52 * hug)); j.scale = (1, 1, 1 + .12 * hug)
    tilt = .22 * math.sin(h * .9) * .4 + .30 * ease(w[4][8] - .1, w[4][9], h) * (1 - ease(w[4][10] + .2, w[4][10] + .6, h)) - .28 * lean + .22 * hug; S['kh'].rotation_euler = (tilt, -pit + .12 * hop - .22 * hug * 0 + .25 * lie * 1, yaw); S['kh'].location = (.12 + .05 * hug + .05 * lie, 0, .98 - .05 * lie)
    for j, s in S['kear']: tw = .5 * max(0, math.sin(h * 1.7 + s) - .93) * 10 * .4; j.rotation_euler = (-s * (.14 + .42 * max(0, -ears) + tw * .4), .10 * ears - .35 * max(0, -ears) * 0 - .12 * max(0, ears), s * -.20)
    for o in S['keye']: vis = shut < .5; [setattr(c, 'hide_render', not vis) for c in o.children]
    S['klidf'].hide_render = shut < .5
    for o in S['kshut']: [setattr(c, 'hide_render', shut < .5) for c in o.children]
    wide = 1 + .22 * max(0, ears) * (h > w[4][2])
    for o in S['keye']: o.children[1].scale = (1, mix(.78, 1.10, min(1, wide - .75)), 1)
    for m, j in enumerate(S['ktail']): cu = .22 * (1 - go) + .06 * math.sin(h * 1.8 - m * .5); j.rotation_euler = (0, (.34 if m == 0 else .30 * go * (m < 5) + .0) - .06 * (m in (1, 2, 3)) * (1 - go) * 0, (cu + .10 * hug) * (-1 if hug < .01 or 1 else 1) * (-1))
    S['curl'][0].location.x = 2.25 + .10 * play * math.sin(h * 7.5 - .6); S['curl'][0].rotation_euler.y = .8 * play * math.sin(h * 7.5 - .6)
    loc, to, lens, foc = camera(t); K.look(S['cam'], tuple(loc), tuple(to), 0, focus=tuple(foc), lens=lens)
