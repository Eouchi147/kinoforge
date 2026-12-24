"""The Road, the green places: the garden wall with its vines and the plate of grapes, one palm in the evening, the city of palms with every door open, the mat with bread and dates, the first mosque of mud and palm trunks. No person, no shadow of one; metres. The city stands around 0, 0; the garden is a place of its own at y = 3000."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from drape import drape
SETTINGS = {'samples': 56, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 5}; EACH = 10.; GY = 3000.
def V(on, sky, a, b, lens=(30, 32), hz=(50, 900, '#cdbb9d', .88), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
NOON = dict(toward=(.5, -.6), sun=6.5, height=1.3, sunc='#fff2da', soft=.01); LATE = dict(toward=(-.9, -.35), sun=5.5, height=.30, sunc='#ffc894'); DUSKH = (50, 900, '#586d86', .9)
SHOTS = [
 # the garden
 V('garden', 'gold', ((-3.6, -5.4, 1.6), (.4, .2, .9)), ((-1.6, -3.9, 1.45), (.5, .2, .8)), (32, 36), toward=(-.8, -.7), sun=5.5, height=.62, sunc='#ffd9a4'),
 V('garden', 'gold', ((-1.9, -2.3, .75), (.5, .1, .35)), ((-.7, -2.5, .65), (1.0, .1, .35)), (34, 38), DUSKH, toward=(-.95, -.35), sun=5, height=.30, sunc='#ffc08a'),
 V('garden', 'gold', ((.3, -1.5, .9), (.6, .1, 1.5)), ((.5, -1.1, 1.05), (.8, .5, 2.7)), (34, 34), toward=(.35, .9), sun=6, height=.75, sunc='#ffe2b0'),
 V('garden grapes', 'gold', ((.0, -1.75, .62), (.42, -.75, .10)), ((.28, -1.38, .42), (.42, -.75, .09)), (42, 48), **LATE),
 V('garden grapes', 'gold', ((1.35, -1.35, .52), (.42, -.75, .09)), ((1.02, -1.28, .40), (.42, -.75, .09)), (44, 52), **LATE),
 # one palm, far away
 V('one', 'dusk', ((-6, -58, 2.6), (2, 0, 7.5)), ((-3, -52, 2.6), (2, 0, 7.8)), (32, 34), (80, 1500, '#6b7288', .9), toward=(.1, 1), sun=2.4, height=.08),
 # the city of palms
 V('city', 'day', ((1.2, -46, 1.8), (.0, 10, 3.2)), ((.6, -36, 1.8), (.0, 10, 3.0)), (32, 38), (24, 330, '#eadfc8', .93), **NOON),
 V('city', 'day', ((.6, -24.5, 1.7), (-4.6, -9.0, 3.0)), ((.9, -21.5, 1.7), (-4.8, -8.0, 4.4)), (30, 32), (40, 500, '#eadfc8', .9), **NOON),
 V('city', 'day', ((.9, -24, 1.9), (.1, 12, 2.2)), ((.2, -8, 1.9), (.1, 20, 2.0)), (27, 28), (40, 500, '#eadfc8', .9), toward=(.7, -.35), sun=6.5, height=.85, sunc='#ffecc9', soft=.01),
 V('city', 'gold', ((3.4, -17.5, 1.5), (8.0, -9.0, 8.8)), ((2.5, -16.5, 1.6), (8.0, -9.0, 8.4)), (32, 34), (40, 500, '#e4c79c', .9), toward=(.65, .9), sun=6, height=.75, sunc='#ffdc9e'),
 V('city', 'gold', ((-7.5, 7.5, 1.9), (3, 21, 1.6)), ((-5.6, 9.0, 1.8), (3, 21, 1.5)), (30, 33), (40, 500, '#dcbf98', .88), **LATE),
 V('city mat', 'gold', ((-1.1, 11.6, 1.05), (.4, 14.0, .06)), ((.9, 11.5, .95), (.3, 14.0, .06)), (32, 36), (40, 500, '#dcbf98', .88), **LATE),
 V('city lit', 'night', ((-6.4, 8.5, 1.8), (4, 24, 2.6)), ((-5.6, 9.6, 1.8), (4, 24, 6.4)), (28, 27), (50, 700, '#1c3450', .9), moon=3.2, moonto=(.6, .5, -.55), milky=(5.229, 5.985, 3.294)),
 V('site', 'day', ((26.5, 6.6, 1.5), (31, 13, .4)), ((29.0, 6.4, 1.3), (32.5, 13, .4)), (32, 34), (40, 500, '#eadfc8', .9), toward=(-.6, -.6), sun=6, height=.8, sunc='#ffecc9'),
 V('site two', 'gold', ((29.0, 8.1, .85), (30.3, 9.7, .06)), ((30.6, 8.0, .75), (30.4, 9.7, .06)), (38, 42), (40, 500, '#dcbf98', .88), **LATE),
 V('mosque', 'dawn', ((22, -30, 1.7), (34, -10, 2.6)), ((25, -28, 2.2), (34, -10, 4.0)), (30, 32), (50, 700, '#d8bda2', .86), toward=(-.9, -.35), sun=5.5, height=.34, sunc='#ffc78a'),
 V('city mat', 'gold', ((-.25, 12.15, 1.5), (.35, 14.0, .28)), ((.75, 12.3, 1.3), (.4, 13.95, .28)), (27, 30), (40, 500, '#e4c79c', .9), toward=(-.8, -.15), sun=7, height=.55, sunc='#ffd9a4')]
DURATION = EACH * len(SHOTS)
def lod(n, far, k): u = np.linspace(-1, 1, n); return far * np.sinh(k * u) / math.sinh(k)
def palm(K, name, h, seed, trunk, leaf, dry):
    """A date palm: a trunk with the feet of old leaves, a crown of long bent fronds made of narrow blades. One mesh."""
    r = np.random.default_rng(seed); V_, F_, M_ = [], [], []; n = 0
    def add(v, f, m): nonlocal n; V_.append(v); F_.extend([tuple(q + n for q in p) for p in f]); M_.extend([m] * len(f)); n += len(v)
    bx, by = r.normal(0, .35, 2); mid = lambda t: np.array((bx * t * t, by * t * t, h * t)); rings, seg = int(h * 14), 14; v = []
    for i in range(rings + 1): t = i / rings; c = mid(t); w = (.19 - .05 * t + .07 * math.exp(-t * 12)) * (1 + .16 * ((i % 4) / 4)); a = np.linspace(0, 2 * math.pi, seg, endpoint=False) + .4 * i; v.append(np.stack([c[0] + w * np.cos(a) * (1 + .1 * np.cos(3 * a + i)), c[1] + w * np.sin(a), np.full(seg, c[2])], -1))
    add(np.concatenate(v), [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(rings) for j in range(seg)], 0); top = mid(1.)
    for k in range(62):
        old = k < 12; a = k * 2.39996 + r.normal(0, .1); el = (-.75 + r.uniform(-.2, .2)) if old else 1.30 - 1.42 * ((k - 12) / 50) ** 1.0 + r.normal(0, .08); L = r.uniform(2.6, 3.5) * (.75 if old else 1); s = np.linspace(0, 1, 34); bend = (1.05 if not old else .35) * r.uniform(.8, 1.2); an = el - bend * s ** 1.4; dx = np.cumsum(np.cos(an)) * L / 34; dz = np.cumsum(np.sin(an)) * L / 34; c = np.stack([top[0] + dx * math.cos(a), top[1] + dx * math.sin(a), top[2] + dz], -1); sd = np.array((-math.sin(a), math.cos(a), 0)); rw = .022 * (1 - .8 * s)[:, None]
        add(np.concatenate([c - sd * rw, c + sd * rw]), [(i, i + 1, 35 + i, 34 + i) for i in range(33)], 2 if old else 1); bl, bf = [], []; j = 0
        for i in range(4, 34):
            tn = c[min(33, i + 1)] - c[i - 1]; tn = tn / np.linalg.norm(tn); nr = np.cross(tn, sd); ll = .50 * math.sin(math.pi * (.16 + .80 * i / 34)) ** .7 * r.uniform(.85, 1.1)
            for q in (-1, 1):
                for h_ in (0, .5): p = c[i - 1] + (c[i] - c[i - 1]) * h_; d = sd * q * .80 + tn * .62 + nr * (.34 + r.normal(0, .12)); d = d / np.linalg.norm(d); e = p + d * ll - np.array((0, 0, .10 * ll)); w = tn * .014; bl += [p - w, p + w, (p + e) / 2 + w * 1.3, e, (p + e) / 2 - w * 1.3]; bf.append((j, j + 1, j + 2, j + 3, j + 4)); j += 5
        add(np.array(bl), bf, 2 if old else 1)
    for k in range(5):  # dates, in heavy amber strings
        a = k * 1.26 + .5; b0 = top + np.array((.35 * math.cos(a), .35 * math.sin(a), -.15)); q = []; f = []; j = 0
        for i in range(90): c = b0 + np.array((r.normal(0, .10), r.normal(0, .10), -r.uniform(.05, .62))); w = .017; q += [c + np.array(p) * w for p in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1.6), (0, 0, -1.6))]; f += [(j + x, j + (x + 1) % 4, j + 4) for x in range(4)] + [(j + (x + 1) % 4, j + x, j + 5) for x in range(4)]; j += 6
        add(np.array(q), f, 3)
    me = K.D.meshes.new(name); me.from_pydata(np.concatenate(V_).tolist(), [], F_); [me.materials.append(m) for m in (trunk, leaf, dry, K.D.materials['date'])]; me.polygons.foreach_set('material_index', np.array(M_, np.int32)); me.update(); return me
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 6000.); G = {}; rng = np.random.default_rng(12); hz = (50, 900, '#cdbb9d', .88); T = lambda n, t, s, c, **k: tile(K, n, t, s, c, **k)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    def ground(name, tex, size, tint):
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; l.new(c.outputs['Object'], m.inputs[0]); o = {}
            for k in ('diff', 'disp'): x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{tex}/{k}.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .3; l.new(m.outputs[0], x.inputs[0]); o[k] = x
            o['disp'].image.colorspace_settings.name = 'Non-Color'; a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); l.new(o['diff'].outputs[0], a.inputs[6]); l.new(a.outputs[2], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = size * .012; l.new(o['disp'].outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
        return K.mat(name, '#c39c74', .95, tex=f, haze=hz, Specular_IOR_Level=.15)
    dirt = ground('dirt', 'sandy_gravel', 2.4, '#ecd0ac'); field = ground('field', 'rocky_terrain_02', 6., '#93a35c'); mats = [dirt, field]
    trunk = K.mat('trunk', '#7d6248', .95, bump=(9, .8, .03), haze=hz); leaf = K.mat('leaf', '#5f7a34', .55, haze=hz); dry = K.mat('dry', '#a98a55', .9, haze=hz); K.mat('date', '#b5712c', .4, haze=hz); mats += [trunk, leaf, dry, K.D.materials['date']]; PM = [palm(K, 'palm%d' % i, h, i + 3, trunk, leaf, dry) for i, h in enumerate((6.2, 7.6, 9.2, 5.0))]
    clays = [T('clay', 'plastered_wall_04', 3.2, '#cfa67c', bump=1.5, sat=.85), T('clay2', 'plastered_wall_04', 3.7, '#bb946c', bump=1.6, sat=.85), T('clay3', 'plastered_wall_04', 3., '#d9bb94', bump=1.4, sat=.85)]; wood = T('wood', 'wood_table_worn', .9, '#8a6242', bump=1.4); door = T('door', 'wood_table_worn', 1.2, '#6d4a31', bump=1.4); dark = K.mat('dark', '#120d0a', 1, Specular_IOR_Level=0); linen = T('linen', 'rough_linen', .3, '#e2d2b2', rough=.95); lampm = K.mat('lampm', '#ffab4d', 1, emit=12); stone = T('stone', 'rock_boulder_dry', 1.6, '#e0c7a6', bump=1.6)
    RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m]
    # the city: flat ground, a street along y, an open place at y = 14, gardens of palms behind the houses
    u = lod(900, 4200, 5.2); X, Y = np.meshgrid(u, u); gz = lambda x, y: .05 * (noise(x / 3, y / 3, 50, 5) - .5) + 260 * np.clip((np.hypot(x, y) - 420) / 2600, 0, 1) ** 1.3 * noise(x / 700 + 1, y / 700, 52, 7, ridge=True); la = K.grid('land', X, Y, gz(X, Y), dirt); la.data.materials.append(field); g('_city', la)
    def house(x, y, w, d, h, an, k='_city'):
        e = K.empty('h', (x, y, -.05)); e.rotation_euler = (0, 0, an); m = clays[int(rng.integers(3))]; P = [e, K.box('b', (w, d, h), m, .12, loc=(0, 0, h / 2), par=e)]
        for sx, sy, bx, by in ((0, 1, w, .28), (0, -1, w, .28), (1, 0, .28, d), (-1, 0, .28, d)): P.append(K.box('par', (bx, by, .5), m, .09, loc=(sx * (w / 2 - .14), sy * (d / 2 - .14), h + .18), par=e))
        dx = rng.uniform(-w / 5, w / 5); P += [K.box('dk', (1.0, .06, 1.95), dark, 0, loc=(dx, d / 2 + .0, 1.02), par=e), K.box('lt', (1.3, .14, .13), door, .02, loc=(dx, d / 2 + .02, 2.05), par=e), *[K.box('jb', (.11, .14, 2.0), door, .02, loc=(dx + s * .56, d / 2 + .02, 1.02), par=e) for s in (-1, 1)]]; hg = K.empty('hg', (dx - .5, d / 2 + .06, 1.02), par=e); hg.rotation_euler = (0, 0, 1.75); P += [hg, *[K.box('dr', (.192, .045, 1.9), wood, .008, loc=(.10 + .196 * i, 0, 0), par=hg) for i in range(5)], *[K.box('db', (.94, .03, .11), door, .008, loc=(.49, .035, z), par=hg) for z in (-.6, .6)]]  # the door stands open
        for sy, sx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for f in (-.34, .34):
                if rng.random() < .75 and not (sy == 1 and abs(f * w - dx) < 1.0): o = (f * w if sy else sx * (w / 2 + .01), sy * (d / 2 + .01) if sy else f * d, h - rng.uniform(.9, 1.3)); P.append(K.box('win', (.44, .08, .56) if sy else (.08, .44, .56), dark, 0, loc=o, par=e)); L = K.box('glow', (.36, .10, .48) if sy else (.10, .36, .48), lampm, 0, loc=o, par=e); g('lit', L)
        for i in range(int(w / .8)): P.append(K.lathe('beam', [(0, 0), (.06, 0), (.06, .5), (0, .5)], door, 10, loc=(-w / 2 + .5 + i * .8, d / 2 - .1, h - .30), rot=(-math.pi / 2, 0, 0), par=e))
        g(k, *P); return e
    y = -40.; boxes = []
    while y < 8:
        w = rng.uniform(5.5, 8)
        for s in (-1, 1): d = rng.uniform(5, 7); h = 5.4 if s < 0 and -14 < y + w / 2 < -6 else rng.choice([2.9, 3.2, 3.6]); x = s * (3.6 + d / 2 + rng.uniform(0, .9)); house(x, y + w / 2, w - .7, d, h, math.pi / 2 * -s); boxes.append((x, y + w / 2, d / 2 + .6, w / 2 + .2))
        y += w + rng.uniform(.4, 2.2)
    for i in range(13): a = -.35 + i * 3.85 / 12; r = 17.5 + rng.uniform(-1, 2.5); x, yy = r * 1.05 * math.cos(a), 17 + r * math.sin(a) * .9; w = rng.uniform(5.5, 7.5); (house(x, yy, w, 5.5, rng.choice([2.9, 3.2, 3.6]), math.atan2(17 - yy, -x) - math.pi / 2), boxes.append((x, yy, 4, 4))) if yy > 12 and not (x > 20 and yy < 20) else None
    n = 0
    for i in range(2600):
        x, yy = rng.uniform(-170, 170), rng.uniform(-150, 220)
        if abs(x) < 3.4 and yy < 9 or np.hypot(x, yy - 16) < 11.5 or any(abs(x - a) < c + .5 and abs(yy - b) < d + .5 for a, b, c, d in boxes) or (19 < x < 50 and -34 < yy < 20) or noise(np.array([x / 30 + 9]), np.array([yy / 30 + 9]), 81, 3)[0] < .42: continue
        o = g('_city', K.add('p', PM[i % 4], loc=(x, yy, -.1), rot=(rng.normal(0, .04), rng.normal(0, .04), rng.uniform(0, 6)))); o.scale = (rng.uniform(.85, 1.15),) * 3; n += 1
    for x, yy, i in ((2.55, -31, 0), (-2.7, -26, 3), (2.6, -13.2, 1), (8., -9., 2), (-2.6, 1.2, 0), (-6.2, 12.5, 1), (7.6, 21.5, 2), (-5.4, 23, 3), (9.4, 13.4, 0)): g('_city', K.add('p', PM[i], loc=(x, yy, -.1), rot=(0, 0, x + yy)))
    print('palms', n)
    for i in range(700): r = 1.5 + 50 * rng.random() ** 1.6; a = rng.uniform(0, 6.3); m = RK[i % 3]; o = g('_city', K.add('r', m, loc=(r * math.cos(a), -6 + r * math.sin(a), -.01), rot=(rng.uniform(-.3, .3), rng.uniform(-.3, .3), rng.uniform(0, 6)))); o.scale = (rng.uniform(.03, .10) / max(m['size']),) * 3
    # bread and dates for everybody, on a woven mat
    def weave(n, l, p):
        c = n.new('ShaderNodeTexCoord'); w = [n.new('ShaderNodeTexWave') for _ in range(2)]
        for q, d in zip(w, ('X', 'Y')): q.bands_direction = d; q.inputs['Scale'].default_value = 14; l.new(c.outputs['Object'], q.inputs['Vector'])
        m = n.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; l.new(w[0].outputs['Fac'], m.inputs[0]); l.new(w[1].outputs['Fac'], m.inputs[1]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#8f7443'); r.color_ramp.elements[1].color = lin('#d6bd86'); l.new(m.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .7; b.inputs['Distance'].default_value = .006; l.new(m.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    straw = K.mat('straw', '#c9ad75', .9, tex=weave); crust = K.mat('crust', '#b9803f', .85, bump=(22, .6, .006)); pot = K.mat('pot', '#a4643f', .75, bump=(18, .3, .006)); dm = K.mat('dt', '#4a2412', .32, bump=(50, .3, .001))
    def mat_(k, cx, cy, w, d, a=0): xx, yy = np.meshgrid(np.linspace(-w / 2, w / 2, 120), np.linspace(-d / 2, d / 2, 90)); return g(k, K.grid('mat', xx, yy, .035 + .02 * noise(xx * 1.4, yy * 1.4, 5, 3), straw, loc=(cx, cy, 0), rot=(0, 0, a)))
    bowl = lambda k, x, y, z, s, m=pot: (g(k, K.lathe('bowl', [(0, 0), (.06, 0), (.062, .012), (.12, .055), (.15, .10), (.144, .101), (.113, .058), (0, .018)], m, 72, loc=(x, y, z))), G[k][-1].__setattr__('scale', (s,) * 3))
    def dates(k, x, y, z, r, num):
        for i in range(num): a, q = rng.uniform(0, 6.3), r * math.sqrt(rng.random()); o = g(k, K.lathe('d', [(0, -.019), (.006, -.0175), (.0105, -.006), (.0105, .006), (.006, .0175), (0, .019)], dm, 14, loc=(x + q * math.cos(a), y + q * math.sin(a), z + (r - q) * .45 * rng.random()), rot=(math.pi / 2 + rng.uniform(-.4, .4), 0, rng.uniform(0, 6))))
    def loaf(k, x, y, z, i): g(k, K.lathe('br', [(0, 0), (.105, .001), (.122, .012), (.112, .028), (.05, .037), (0, .036)], crust, 72, loc=(x, y, z), rot=(rng.normal(0, .03), rng.normal(0, .03), i)))
    mat_('mat', .3, 14.0, 2.9, 1.7, .05); [loaf('mat', -.55 + .03 * i, 14.05, .055 + .03 * i, i) for i in range(4)]; [loaf('mat', .95, 13.75 + .02 * i, .055 + .03 * i, i) for i in range(3)]; bowl('mat', .18, 14.05, .05, 1.35); dates('mat', .18, 14.05, .13, .15, 130); bowl('mat', -.95, 13.6, .05, .8); bowl('mat', 1.45, 14.25, .05, .8)
    for x, yy in ((-.2, 13.5), (.62, 13.45), (.6, 14.55), (-.35, 14.6), (1.35, 13.5)): g('mat', K.lathe('cup', [(0, 0), (.028, 0), (.036, .02), (.042, .075), (.038, .075), (.032, .02), (0, .008)], pot, 48, loc=(x, yy, .05)))
    # the yard: mud bricks drying in rows, palm trunks beside them; two mats side by side
    adobe = T('adobe', 'plastered_wall_04', 1.1, '#b58a62', bump=1.8, sat=.9); BB = []
    for i in range(6): o = K.box('brk', (.36, .19, .12), adobe, .018); bpy.context.view_layer.update(); me = o.data; BB.append((me, [q for q in o.modifiers])); o.hide_render = True; BB[-1] = o
    for r in range(9):
        for c in range(20): b = BB[(r * 3 + c) % 6]; o = b.copy(); K.C.objects.link(o); o.hide_render = False; o.location = (26.6 + c * .47 + rng.normal(0, .012), 10.6 + r * .42 + rng.normal(0, .012), .06); o.rotation_euler = (0, 0, rng.normal(0, .035)); g('site', o)
    for l_ in range(6):
        for c in range(11 - l_): b = BB[(l_ + c) % 6]; o = b.copy(); K.C.objects.link(o); o.hide_render = False; o.location = (36.4 + (c + l_ / 2) * .38, 12.4 + rng.normal(0, .01), .06 + l_ * .122); o.rotation_euler = (0, 0, rng.normal(0, .02)); g('site', o)
    log = [(0, 0)] + [(.17 * (1 + .13 * ((i % 4) / 4)), i * .07) for i in range(72)] + [(0, 71 * .07)]
    for i, (x, z) in enumerate(((0, .17), (.37, .17), (.74, .17), (.19, .48), (.56, .48))): g('site', K.lathe('log', log, trunk, 20, loc=(26.6, 15.6 + x, z), rot=(0, math.pi / 2 + .01, 0)))
    for i, x in enumerate((29.75, 30.95)): mat_('two', x, 9.75, .92, 1.55, .03 * (i * 2 - 1)); bowl('two', x + .02, 9.6, .05, 1.0); g('two', K.lathe('cup', [(0, 0), (.028, 0), (.036, .02), (.042, .075), (.038, .075), (.032, .02), (0, .008)], pot, 48, loc=(x + .26, 9.75, .05))); loaf('two', x - .2, 9.95, .055, i)
    # the first mosque: walls of mud brick, trunks of palms for pillars, a roof of palm leaves; no tower, no dome
    mx, my, wd, dp, ht = 34., -8., 20., 15., 3.3
    def wall(x0, y0, x1, y1, h): L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0); g('mosque', K.box('wl', (L, .7, h), adobe, .1, loc=((x0 + x1) / 2, (y0 + y1) / 2, h / 2 - .05), rot=(0, 0, a)))
    wall(mx - wd / 2, my - dp / 2, mx - 2.2, my - dp / 2, ht); wall(mx + 2.2, my - dp / 2, mx + wd / 2, my - dp / 2, ht); wall(mx - wd / 2, my - dp / 2, mx - wd / 2, my + dp / 2, ht); wall(mx + wd / 2, my - dp / 2, mx + wd / 2, my + dp / 2, ht); wall(mx - wd / 2, my + dp / 2, mx + wd / 2, my + dp / 2, ht)
    for s in (-1, 1): g('mosque', K.lathe('post', log, trunk, 20, loc=(mx + s * 2.0, my - dp / 2, -.1), rot=(0, 0, 0))); G['mosque'][-1].scale = (1.1, 1.1, .72)
    g('mosque', K.lathe('lint', log, trunk, 20, loc=(mx - 2.7, my - dp / 2, 3.45), rot=(0, math.pi / 2, 0))); G['mosque'][-1].scale = (1, 1, 1.08)
    for i in range(7):
        for j in range(3): o = g('mosque', K.lathe('pil', log, trunk, 20, loc=(mx - 8.4 + i * 2.8, my + 1.0 + j * 2.8, -.1), rot=(0, 0, i + j))); o.scale = (1, 1, .74)
    fr = K.D.meshes.new('fr'); r3 = np.random.default_rng(4); v, f = [], []
    for i in range(46): q = i / 45; y0 = q * 3.0; [(v.extend([(0, y0 - .02, .0), (0, y0 + .02, .0), (s * .42 * math.sin(math.pi * (.12 + .8 * q)), y0 + .30, .03 + r3.normal(0, .02))]), f.append((len(v) - 3, len(v) - 2, len(v) - 1))) for s in (-1, 1)]
    fr.from_pydata(v, [], f); fr.materials.append(dry); fr.update()
    for i in range(1150): o = g('mosque', K.add('fr', fr, loc=(mx + rng.uniform(-wd / 2 - .3, wd / 2 + .1), my + rng.uniform(-.8, dp / 2 - .6), ht + .22 + rng.uniform(0, .22)), rot=(rng.normal(0, .05), rng.normal(0, .06), rng.choice([0, math.pi / 2, math.pi, -math.pi / 2]) + rng.normal(0, .15))))
    for i in range(12): g('mosque', K.lathe('bm', log, trunk, 16, loc=(mx - 9.6 + i * 1.75, my - .9, ht + .05), rot=(-math.pi / 2, 0, 0))); G['mosque'][-1].scale = (.7, .7, 1.75)
    for x, yy, i in ((21.6, -14, 2), (47.5, -12, 1), (45, -20, 0), (24, 4.5, 1), (41, 3, 2), (36, 4, 3), (30, 3.5, 0)): g('_city', K.add('p', PM[i], loc=(x, yy, -.1), rot=(0, 0, x)))
    g('one', K.add('p', PM[2], loc=(0, 0, -.1)), K.grid('land1', X, Y, gz(X, Y) + 2.5 * noise(X / 60, Y / 60, 91, 4) * np.clip(np.hypot(X, Y) / 40, 0, 1) - .1, dirt))
    # the garden outside the town: a wall of field stones, vines over a frame, the ground in shade
    gl = K.grid('gland', X, Y, gz(X, Y), dirt, loc=(0, GY, 0)); g('garden', gl); IC = []
    import bmesh
    for i in range(10): me = K.D.meshes.new('fs'); b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=9, use_grid_fill=True); b.to_mesh(me); b.free(); v = np.array([q.co[:] for q in me.vertices]); n_ = np.linalg.norm(v, axis=1, keepdims=True); v = v * (.62 + .38 * .5 / n_ * 1.15); v = v * (1 + .16 * (noise(v[:, 0] * 3 + i * 2 + 5, v[:, 1] * 3 + v[:, 2] * 3 + 5, 100 + i, 5) - .5))[:, None]; me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); me.update(); me.shade_smooth(); me.materials.append(stone); IC.append(me)
    z = 0.
    for row in range(7):
        h = rng.uniform(.20, .27); x = -5.5 - rng.random() * .4
        while x < 6: w = rng.uniform(.26, .56); o = g('garden', K.add('fs', IC[int(rng.integers(10))], loc=(x + w / 2, GY + .32 + rng.normal(0, .02), z + h / 2), rot=(rng.choice([0, math.pi]), 0, rng.normal(0, .04)))); o.scale = (w * 1.1, .52, h * 1.14); x += w
        z += h * .96
    g('garden', K.box('core', (11.6, .30, z - .1), dark, 0, loc=(.2, GY + .36, z / 2 - .06)))
    vl, vf = [], []; vm = K.mat('vine', '#6d8c36', .6, haze=hz, Subsurface_Weight=.12, Subsurface_Radius=(.03, .05, .01)); mats.append(vm); lf = K.D.meshes.new('vl'); ang = np.linspace(0, 2 * math.pi, 48, endpoint=False); rad = .075 * (1 + .14 * np.abs(np.cos(2.5 * ang)) ** .7 + .045 * np.cos(15 * ang) + .02 * np.cos(24 * ang)) * (1 - .55 * np.exp(-((ang - math.pi) / .28) ** 2)); lv = [(0, 0, 0)] + [(q * math.cos(a) + .03, q * math.sin(a), -.9 * q * q * 3 + .012 * math.cos(5 * a)) for a, q in zip(ang, rad)]; lf.from_pydata(lv, [], [(0, i + 1, (i + 1) % 48 + 1) for i in range(48)]); lf.materials.append(vm); lf.update(); vb = K.mat('bark', '#5b4330', .95, bump=(30, .7, .008))
    def tube(name, pts, r, m): c = K.D.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; sp = c.splines.new('POLY'); sp.points.add(len(pts) - 1); [setattr(sp.points[i], 'co', (*p, 1)) for i, p in enumerate(pts)]; c.materials.append(m); o = K.D.objects.new(name, c); K.C.objects.link(o); return o
    for i in range(26):  # stems over the wall and along a frame above it
        x0 = rng.uniform(-5, 5.5); t = np.linspace(0, 1, 60); side = rng.normal(0, .9); front = i % 3 != 0; px = x0 + side * t + .09 * np.sin(11 * t + i); py = GY + .32 - (.42 * np.clip(t * 2.2, 0, 1) if front else -.35) - .03 * np.sin(7 * t); pz = (z + .12 + .25 * np.sin(math.pi * np.clip(t * 2.2, 0, 1)) - 1.35 * np.clip(t - .25, 0, 1) ** 1.1 * rng.uniform(.4, 1.1)) if front else z + .1 + 1.5 * t ** .8; g('garden', tube('stem', list(zip(px, py, pz)), .010, vb))
        for j in range(64): q = int(rng.integers(3, 60)); o = g('garden', K.add('l', lf, loc=(px[q] + rng.normal(0, .06), py[q] - .03 + rng.normal(0, .05), pz[q] + rng.normal(0, .06)), rot=(rng.normal(1.05 if front else .3, .45), rng.normal(0, .4), rng.uniform(-1.5, 1.5) + math.pi / 2))); o.scale = (rng.uniform(.6, 1.25),) * 3
    for x in (-4.4, -1.4, 1.6, 4.6): g('garden', K.lathe('post', [(0, 0), (.05, 0), (.042, 2.9), (0, 2.9)], wood, 16, loc=(x, GY + .95, 0)), K.lathe('post', [(0, 0), (.05, 0), (.042, 2.9), (0, 2.9)], wood, 16, loc=(x, GY + 3.2, 0)), K.lathe('bar', [(0, 0), (.035, 0), (.03, 2.9), (0, 2.9)], wood, 12, loc=(x, GY + .6, 2.85), rot=(-math.pi / 2, 0, 0)))
    for yy in (.95, 1.7, 2.45, 3.2): g('garden', K.lathe('rail', [(0, 0), (.03, 0), (.028, 10.4), (0, 10.4)], wood, 12, loc=(-5., GY + yy, 2.92), rot=(0, math.pi / 2, 0)))
    for i in range(3600): x, yy = rng.uniform(-5.2, 5.6), rng.uniform(.5, 3.6); o = g('garden', K.add('l', lf, loc=(x, GY + yy, 2.95 + rng.normal(0, .07) - .25 * (rng.random() < .15)), rot=(rng.normal(0, .5), rng.normal(0, .5), rng.uniform(0, 6)))); o.scale = (rng.uniform(.7, 1.35),) * 3
    gm = K.mat('grape', '#4b2346', .22, Coat_Weight=.25, Subsurface_Weight=.25, Subsurface_Radius=(.01, .004, .006)); gm2 = K.mat('grape2', '#8aa03e', .22, Coat_Weight=.25, Subsurface_Weight=.35, Subsurface_Radius=(.01, .012, .004)); gb = []
    for m in (gm, gm2): me = K.D.meshes.new('gr'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=3, radius=.0118); b.to_mesh(me); b.free(); me.shade_smooth(); me.materials.append(m); gb.append(me)
    def bunch(k, x, y, z0, L, i, hang=True):
        for j in range(95): t = rng.random() ** .8; r = .052 * (1 - t) ** .6 + .006; a = rng.uniform(0, 6.3); q = r * rng.uniform(.65, 1); o = g(k, K.add('g', gb[i % 2], loc=(x + q * math.cos(a), GY + y + q * math.sin(a), z0 - L * t))); o.scale = (rng.uniform(.88, 1.12),) * 3
    for i in range(16): bunch('garden', rng.uniform(-4.6, 5), rng.uniform(.6, 2.6), 2.86, rng.uniform(.17, .25), i)
    # the plate: a low clay dish on a flat stone, one bunch lying, some grapes loose
    fs = K.add('fst', IC[2], loc=(.42, GY - .75, -.01), rot=(0, 0, .2)); fs.scale = (.86, .62, .10); g('grapes', fs, K.lathe('dish', [(0, 0), (.10, 0), (.105, .008), (.17, .022), (.20, .042), (.196, .046), (.165, .030), (.10, .018), (0, .016)], pot, 96, loc=(.42, GY - .75, .045)))
    for j in range(150):
        t = rng.random(); a = rng.uniform(0, 6.3); w = .050 * (1 - t) ** .55 + .012; q = w * rng.uniform(.4, 1); cx = .33 + .19 * t; o = g('grapes', K.add('g', gb[0], loc=(cx, GY - .77 + q * math.cos(a), .078 + abs(q * math.sin(a)) * .95 + .002))); o.scale = (rng.uniform(.9, 1.12),) * 3
    for x, yy in ((.30, -.64), (.52, -.66), (.545, -.70), (.36, -.88), (.47, -.89)): g('grapes', K.add('g', gb[0], loc=(x, GY + yy, .083)))
    g('grapes', tube('stalk', [(.33, GY - .77, .125), (.30, GY - .765, .135), (.265, GY - .75, .128), (.235, GY - .73, .10)], .0028, vb)); lo = g('grapes', K.add('l', lf, loc=(.27, GY - .70, .115), rot=(.2, .25, 2.4))); lo.scale = (.95,) * 3
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); org = GY if 'garden' in on else 0; city = bool({'city', 'site', 'mosque'} & set(on)); on = set(on) | ({'mosque', 'site'} if city else set())
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            for o in obs: o.hide_render = not (k in on or (k == '_city' and city))
        S['H'].set(s['sky'], **s['k']); haze(S['K'], S['mats'], *s['hz'])
        for o in S['H'].stars: o.location = (0, org, 0)
    e = u * u * (3 - 2 * u) * .35 + u * .65; q = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]
    for p in q: p[1] += org
    S['K'].look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
