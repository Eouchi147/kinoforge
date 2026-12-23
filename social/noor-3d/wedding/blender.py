"""Faith or Culture, a preview: one unbroken move along a wedding table that never ends. The gold rises, the lamps go out one by one, and the table ends in plain wood, daylight and a single iron ring. Metres. Nobody is shown."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
DURATION = 14.; SETTINGS = {'samples': 56, 'denoise': True, 'look': 'AgX - Medium High Contrast', 'max_bounces': 6, 'exposure': .65}
T, END, RING = .76, 14.6, np.array([0, 15.9, .77]); CH = (1.6, 4.8, 8.0, 11.2, 14.2)
def build(bpy, ctx):
    K = Kit(bpy); r = np.random.default_rng(6); K.world('#0b0a08', .25); P = lambda *n: [m for m in (prop(K, q) for q in n) if m]; has = lambda t: os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', t, 'diff.jpg'))
    sf = lambda name, tex, *a, **k: tile(K, name, tex, *a, **k) if has(tex) else K.mat(name, k.get('tint', '#998877'), k.get('rough') or .7)
    gold = K.mat('gold', '#e2a83a', .24, 1, bump=(60, .12, .001)); china = K.mat('china', '#f4efe6', .18, Coat_Weight=.6); wax = K.mat('wax', '#f3e6cc', .5, Subsurface_Weight=.4); iron = K.mat('iron', '#5d5a57', .42, 1, bump=(220, .35, .0006)); flame = K.mat('flame', '#ffb04a', 1, emit=34)
    # the feast: a cloth with a fall at each side, and a gold runner
    cloth = sf('cloth', 'rough_linen', .45, tint='#fff0d8', rough=.75, sat=.08); x = np.concatenate([[-1.02, -1.0, -.97], np.linspace(-.92, .92, 70), [.97, 1.0, 1.02]]); y = np.linspace(-3, END, 900); X, Y = np.meshgrid(x, y); Z = np.where(np.abs(X) > .95, T - .62, T) + 0.; k = np.clip((np.abs(X) - .90) / .10, 0, 1); Z = T - .75 * k ** 1.6 + .004 * noise(X * 5, Y * 5, 3, 4); X = X + np.sign(X) * k * .035 * np.sin(Y * 21 + 2 * noise(Y * 2, Y * 0, 5, 3)); K.grid('cloth', X, Y, Z, cloth)
    K.box('runner', (.34, END + 3, .003), sf('runner', 'velour_velvet', .5, tint='#96504a', rough=.95), .001, loc=(0, (END - 3) / 2, T + .006))
    K.box('floor', (14, 40, .1), sf('floor', 'herringbone_parquet', 1.4, tint='#9a8060', rough=.35), 0, loc=(0, 8, -.05)); drape = sf('drape', 'velour_velvet', .8, tint='#4c4a30', rough=.95)
    for s in (-1, 1): yy, zz = np.meshgrid(np.linspace(-5, 13.6, 1100), np.linspace(0, 6, 8)); K.grid('drape', s * (3.6 + .13 * np.sin(yy * 9.5 + 1.5 * noise(yy * .8, zz * 0, 8, 3)) + .05 * np.sin(yy * 23)), yy, zz, drape)
    # each place: plates with a gold rim, a folded cloth, a glass, a chair
    plate = lambda R: [(0, .004), (R * .62, .004), (R * .72, .010), (R, .022), (R, .026), (R * .72, .015), (R * .60, .009), (0, .009)]; pl = K.lathe('pl', plate(.15), china, 96, loc=(0, 0, -50)).data; rim = K.lathe('rim', [(.1455, .0252), (.1505, .0252), (.1505, .0272), (.1455, .0272), (.1455, .0252)], gold, 96, loc=(0, 0, -50)).data; ps = K.lathe('ps', plate(.105), china, 96, loc=(0, 0, -50)).data
    glass = K.mat('glass', '#ffffff', .02, Transmission_Weight=1., IOR=1.45); gl = K.lathe('gl', [(0, 0), (.032, 0), (.034, .004), (.037, .11), (.0355, .11), (.0325, .008), (0, .007)], gold, 64, loc=(0, 0, -50)).data; nap = sf('nap', 'rough_linen', .25, tint='#fff0d8', rough=.9, sat=.08); a = np.linspace(0, 1, 40); u, v = np.meshgrid(a, a); th = (u - .5) * 2.6; np_ = K.grid('np', np.sin(th) * .045 * (1 - v) + .012 * np.sin(u * 19) * (1 - v), np.cos(th) * .03 * (1 - v), .15 * v + .01, nap, loc=(0, 0, -50)).data
    chairs = P('dining_chair_02', 'gallinera_chair', 'painted_wooden_chair_01'); ch = chairs[0] if chairs else None
    for i in range(23):
        py = -2.2 + i * .72
        for s in (-1, 1):
            q = (s * .72, py, T + .003); K.add('p', pl, loc=q); K.add('r', rim, loc=q); K.add('s', ps, loc=(q[0], q[1], q[2] + .012)); K.add('n', np_, loc=(q[0], q[1], q[2] + .018), rot=(0, 0, r.uniform(-.3, .3))); K.add('g', gl, loc=(s * .50, py + .19, T + .004))
            if ch: h = ch['size']; o = K.add('c', ch, loc=(s * 1.22, py, 0), rot=(0, 0, s * math.pi / 2 + r.uniform(-.06, .06))); o.scale = (.98 / h[2],) * 3
    # candles and flowers down both sides of the runner
    cd = P('brass_candleholders'); vs = P('brass_vase_01', 'brass_vase_02', 'brass_vase_03', 'antique_ceramic_vase_01', 'ceramic_vase_01'); pt = P('anthurium_botany_01', 'periwinkle_plant', 'potted_plant_01', 'calathea_orbifolia_01'); tea = P('tea_set_01'); cakes = P('strawberry_chocolate_cake', 'carrot_cake'); F = []
    can = K.lathe('can', [(0, 0), (.011, 0), (.0105, .2), (.004, .203), (0, .2)], wax, 32, loc=(0, 0, -50)).data; hold = K.lathe('hold', [(0, 0), (.05, 0), (.048, .008), (.012, .016), (.009, .05), (.016, .06), (.009, .07), (.009, .15), (.02, .165), (.016, .18), (.012, .18), (.012, .17), (0, .17)], gold, 64, loc=(0, 0, -50)).data; import bmesh; fm = bpy.data.meshes.new('f'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=3, radius=1); [setattr(w, 'co', (w.co.x * .0055 * (1 - .55 * max(0, w.co.z)), w.co.y * .0055 * (1 - .55 * max(0, w.co.z)), w.co.z * .019)) for w in b.verts]; b.to_mesh(fm); b.free(); fm.materials.append(flame)
    for i, py in enumerate(np.arange(-1.6, END - .7, .62)):
        for s in (-1, 1):
            hh = r.uniform(.8, 1.25); X_ = s * (.27 + .02 * (i % 2)); o = K.add('h', hold, loc=(X_, py, T)); o.scale = (1, 1, hh); K.add('k', can, loc=(X_, py, T + .17 * hh)); F.append((K.add('f', fm, loc=(X_, py, T + .17 * hh + .219)), py, r.uniform(0, 9)))
            if i % 3 == 1 and (vs or cakes or tea): m = (vs + cakes + tea)[(i // 3 * 2 + (s > 0)) % len(vs + cakes + tea)]; h = m['size']; o = K.add('v', m, loc=(s * .36, py + .31, T), rot=(0, 0, r.uniform(0, 6))); o.scale = (min(1, .24 / max(h[:2]), .34 / h[2]),) * 3
    # gold, rising as the table goes on
    coin = K.lathe('coin', [(0, 0), (.0135, 0), (.0145, .0006), (.0145, .0022), (.0135, .0028), (.0122, .0022), (0, .0022)], gold, 40, loc=(0, 0, -50)).data
    for i, py in enumerate(np.arange(1.2, END - .5, .115)):
        w = (py - 1.2) / (END - 1.7); n = int(3 + 95 * w ** 1.7 * r.uniform(.55, 1.1)); s = (-1) ** i; x0, dx, dy = s * (.115 + .035 * r.random()), r.uniform(-.0006, .0006), r.uniform(-.0006, .0006)
        for j in range(n): K.add('c', coin, loc=(x0 + dx * j + r.normal(0, .0007), py + dy * j + r.normal(0, .0007), T + .008 + j * .0028), rot=(0, 0, r.uniform(0, 6)))
        for j in range(int(5 * w)): K.add('c', coin, loc=(s * r.uniform(.03, .16), py + r.uniform(-.06, .06), T + .0085), rot=(r.uniform(-.12, .12), r.uniform(-.12, .12), 0))
    # chandeliers, each with its own light
    L = []; cm = P('Chandelier_01')[:1]
    for cy in CH:
        if cm: h = cm[0]['size']; o = K.add('ch', cm[0], loc=(0, cy, 2.15)); o.scale = (1.25 / max(h[:2]),) * 3
        L.append((K.point((0, cy, 2.05), 1, '#ffc27a', .22), cy, 90)); L.append((K.area((0, cy, 3.4), (0, cy, 0), 2.2, 1, '#ffcf96'), cy, 70))
    # the end of it: an old plain table, a wall, a window's daylight, a ring of iron
    wood = sf('wood', 'wood_table_worn', 1.1, tint='#d8c0a0', bump=1.6); K.box('plain', (1.5, 2.6, .045), wood, .006, loc=(0, END + 1.42, T - .0225)); K.box('wall', (14, .2, 7), sf('wall', 'plastered_wall_04' if has('plastered_wall_04') else 'beige_wall_001', 2.2, tint='#e8dcc4'), 0, loc=(0, END + 5.2, 3)); K.box('side', (.2, 7, 7), sf('wall2', 'plastered_wall_04' if has('plastered_wall_04') else 'beige_wall_001', 2.2, tint='#e8dcc4'), 0, loc=(3.7, END + 3.2, 3))
    a = np.linspace(0, 2 * math.pi, 200, endpoint=False); b_ = np.linspace(0, 2 * math.pi, 40, endpoint=False); A, B = np.meshgrid(a, b_, indexing='ij'); wob = 1 + .02 * noise(np.cos(A) * 2 + 3, np.sin(A) * 2 + 3, 9, 3); rr = .0098 * wob + .00135 * np.cos(B) * (1 + .1 * np.sin(A * 7)); v = np.stack([rr * np.cos(A), rr * np.sin(A), .0023 * np.sin(B) + .0024], -1).reshape(-1, 3); n, m = 200, 40; f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)]; K.mesh('ring', v, f, iron, loc=(0, RING[1], T + .0042), rot=(0, 0, .4))
    gx, gy = np.meshgrid(np.linspace(-.17, .17, 260), np.linspace(-.13, .13, 200)); fold = noise(gx * 9, gy * 9, 15, 5); lz = .0062 + .014 * fold * np.clip(np.hypot(gx * 5, gy * 6.5), .12, 1) ** 1.5; K.grid('linen', gx * (1 + .05 * noise(gy * 14, gy * 0, 4, 3)), gy, lz, sf('linen', 'rough_linen', .2, tint='#fff2dc', rough=.95, sat=.08), loc=(.0, RING[1] + .012, T - .0045), rot=(0, 0, .22))
    win = K.area((-2.6, RING[1] + .7, 2.3), (0, RING[1], T), .7, 1, '#ffe3b8', 1.3); sky = K.area((-1.5, RING[1] + 2.4, 2.6), (0, RING[1], T), 2.5, 1, '#cfe0ff')
    return dict(K=K, cam=K.cam(32, 2.4), L=L, F=F, win=win, sky=sky)
def frame(bpy, ctx, S, i, t):
    K = S['K']; y = mix(-1.35, RING[1] - .33, ease(-1.6, 10.6, t)); near = ease(7.4, 10.9, t); push = ease(9.5, 16.5, t); z = mix(1.24, 0.945, near); x = .05 * math.sin(t * .55) * (1 - near); y += .10 * push
    loc = np.array([x, y, z - .03 * push]); far = np.array([0, y + 2.6, .92]); to = far * (1 - near) + np.array([0, RING[1] + .01, T + .012]) * near; foc = mix(2.1, float(np.linalg.norm(RING - loc)), near); K.look(S['cam'], loc, to, lens=mix(27, 62, near), up=(0, 0, 1)); S['cam'].data.dof.focus_distance = foc; S['cam'].data.dof.aperture_fstop = mix(3.2, 2.2, near)
    for l, cy, p in S['L']: k = 1 - ease(cy - .9, cy + 1.6, y); k *= 1 - .9 * ease(7.2, 9.4, t); l.data.energy = p * max(.002, k)
    for o, py, a in S['F']: on = 1 - ease(7.0 + .13 * (END - py), 7.5 + .13 * (END - py), t) if py > 6 else 1; s = max(.001, on); w = 1 + .12 * math.sin(t * 13 + a) + .07 * math.sin(t * 29 + a * 2); o.scale = (s, s, s * w)
    d = ease(6.6, 10.4, t); S['win'].data.energy = 330 * d; S['sky'].data.energy = 60 * d
