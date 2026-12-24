"""The Cave, a preview of the Ramadan film: the real mountain above Makkah at nightfall, the town's lamps far below it, the stars, and the small cave near its top, seen from outside and then from within. No person is ever shown.
The mountain is the real one: relief.npz holds its measured heights (open elevation data, AWS terrain tiles), one unit is ten metres, the top at 0, 0. The rock is photoscanned (polyhaven.com, CC0), the sky is NASA's star map. The inside of the cave is its own set far below, in metres."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..')); AS = os.path.join(HERE, '..', 'assets')
from kit3d import *
A1, B1, DURATION = 7.0, 13.2, 20.  # the mountain, the cave, inside
SETTINGS = {'samples': 40, 'denoise': True, 'look': 'AgX - Medium High Contrast', 'max_bounces': 4, 'exposure': .6}
IN = -400.  # where the inside is built
PX = .89; R = np.load(os.path.join(HERE, 'relief.npz')); NEAR, FAR = R['near'] / 10., R['far'] / 10.; BASE = 350.
def blur(a, s):
    r = int(s * 3); k = np.exp(-(np.arange(-r, r + 1) / s) ** 2 / 2); k /= k.sum(); f = lambda v: np.convolve(np.pad(v, r, mode='edge'), k, 'valid'); return np.apply_along_axis(f, 0, np.apply_along_axis(f, 1, a))
def sample(A, X, Y, px):  # smooth (cubic) reading of a height picture, north up
    h, w = A.shape; x, y = np.clip(X / px + w / 2, 1, w - 3.01), np.clip(-Y / px + h / 2, 1, h - 3.01); i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; W = lambda t: ((1 - t) ** 3 / 6, (3 * t ** 3 - 6 * t * t + 4) / 6, (-3 * t ** 3 + 3 * t * t + 3 * t + 1) / 6, t ** 3 / 6); s = 0
    for q, b in enumerate(W(v)):
        for p, a in enumerate(W(u)): s = s + a * b * A[j + q - 1, i + p - 1]
    return s
def sample_grid(G, C, Z, x, y): i, j = np.searchsorted(G + C[0], x), np.searchsorted(G + C[1], y); return Z[np.clip(j, 0, len(G) - 1), np.clip(i, 0, len(G) - 1)]
gy_, gx_ = np.gradient(blur(NEAR, 2.)); SL = np.clip((np.hypot(gx_, gy_) / 8.9 - .10) / .28, 0, 1); NS = NEAR * SL + blur(NEAR, 4.) * (1 - SL); SL = blur(SL, 2.)  # flat ground is smoothed: today's buildings are in the data
TX = ('rock_face_03', 'aerial_rocks_02', 'rock_boulder_dry'); SKYROT, SKYIN = (4.5, 3.679, 3.561), (5.229, 5.985, 3.294)
def height(X, Y, fine=True, near=None):
    z = (sample(NS, X, Y, PX) - BASE) / 10; s = sample(SL, X, Y, PX); w = (noise(X * .09, Y * .09, 5, 4) - .5) * 6; r = noise((X + w) * .16, (Y - w) * .16, 21, 9 if fine else 5, .56, ridge=True); z = z + (r - .33) * 2.3 * s
    if fine and near is not None: z = z - (r - .33) * 2.3 * s * near + (noise((X + w) * .16, (Y - w) * .16, 21, 3, .5, ridge=True) - .33) * 2.3 * s * near
    if fine: z = z + (1 - .85 * (near if near is not None else 0)) * (noise(X * 1.3 + w, Y * 1.3, 22, 7, .58, ridge=True) - .35) * .42 * (.12 + s); led = z * 1.15 + noise(X * .3, Y * .3, 9, 3) * 2; z = z + (np.abs((led % 1) - .5) - .25) * .7 * s * (1 - .6 * (near if near is not None else 0))  # broken ledges
    return z

def pic(bpy, f, data=False):
    i = bpy.data.images.load(os.path.abspath(f), check_existing=True)
    if data: i.colorspace_settings.name = 'Non-Color'
    return i
def rockmat(K, name, sets, tint='#ffffff', dark=.55, haze=None, bump=1.):
    """Photoscanned rock laid on from three sides at two sizes, so it never repeats to the eye. sets: [(texture, size in units)]"""
    def tex(n, l, p):
        c = n.new('ShaderNodeTexCoord'); cols, nor, hs = [], None, None
        for t, size in sets:
            m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; m.inputs['Rotation'].default_value = (.3 * len(cols), .2, .7 * len(cols)); l.new(c.outputs['Object'], m.inputs[0]); o = {}
            for k in ('diff', 'disp'): x = n.new('ShaderNodeTexImage'); x.image = pic(K.b, f'{AS}/{t}/{k}.jpg', k != 'diff'); x.projection = 'BOX'; x.projection_blend = .35; l.new(m.outputs[0], x.inputs[0]); o[k] = x
            cols.append(o['diff'].outputs[0]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .85 * bump; b.inputs['Distance'].default_value = size * .06; l.new(o['disp'].outputs[0], b.inputs['Height'])
            if nor: l.new(nor.outputs[0], b.inputs['Normal'])
            nor = b
        q = cols[0]
        for i_, x in enumerate(cols[1:]): a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'OVERLAY'; a.inputs[0].default_value = (.7, .3)[min(i_, 1)]; l.new(q, a.inputs[6]); l.new(x, a.inputs[7]); q = a.outputs[2]
        g = n.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value = .16; g.inputs['Detail'].default_value = 9; l.new(c.outputs['Object'], g.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[0].color = (dark, dark * .92, dark * .85, 1); r.color_ramp.elements[1].position = .68; r.color_ramp.elements[1].color = lin(tint); l.new(g.outputs['Fac'], r.inputs[0])
        a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; l.new(q, a.inputs[6]); l.new(r.outputs[0], a.inputs[7]); l.new(a.outputs[2], p.inputs['Base Color']); l.new(nor.outputs[0], p.inputs['Normal'])
    return K.mat(name, '#8a6b52', .93, tex=tex, haze=haze)
def scans(bpy, K, names):  # photoscanned boulders, each brought to one unit across
    out = []
    for a in names:
        f = f'{AS}/{a}/{a}.gltf'
        if not os.path.exists(f): continue
        old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath(f)); new = [o for o in bpy.data.objects if o not in old]
        for o in new:
            if o.type == 'MESH':
                v = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T; lo, hi = v.min(0), v.max(0); v = (v - (lo + hi) / 2) / (hi - lo).max(); o.data.vertices.foreach_set('co', v.reshape(-1)); o.data.update(); me = o.data; me['h'] = float((hi - lo)[2] / (hi - lo).max()); out.append(me)
        for o in new: bpy.data.objects.remove(o)
    return out
def build(bpy, ctx):
    K = Kit(bpy); S = {}; rng = np.random.default_rng(4); W = K.world('#0a1a3a', 1.); n, l = W.node_tree.nodes, W.node_tree.links; bg = n['Background']
    # the sky: the last light of the day low in the south west, deep blue above, and the real Milky Way
    c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Generated'], s.inputs[0]); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = lin('#4d7396'); e[1].position = .8; e[1].color = lin('#050b1c')
    for p, h in ((.09, '#2f5a86'), (.22, '#153463'), (.42, '#0a1a3c')): r.color_ramp.elements.new(p).color = lin(h)
    l.new(s.outputs['Z'], r.inputs[0]); dt = n.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = (-.86, -.51, 0); l.new(c.outputs['Generated'], dt.inputs[0]); g = n.new('ShaderNodeMapRange'); g.interpolation_type = 'SMOOTHERSTEP'; g.inputs['From Min'].default_value = .35; g.inputs['From Max'].default_value = 1; l.new(dt.outputs['Value'], g.inputs[0]); z = n.new('ShaderNodeMapRange'); z.interpolation_type = 'SMOOTHERSTEP'; z.inputs['From Min'].default_value = .15; z.inputs['From Max'].default_value = -.10; l.new(s.outputs['Z'], z.inputs[0]); m = n.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; l.new(g.outputs[0], m.inputs[0]); l.new(z.outputs[0], m.inputs[1]); w = n.new('ShaderNodeMix'); w.data_type = 'RGBA'; l.new(m.outputs[0], w.inputs[0]); l.new(r.outputs[0], w.inputs[6]); w.inputs[7].default_value = lin('#d98a4c'); sky = w.outputs[2]; mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = SKYROT; l.new(c.outputs['Generated'], mp.inputs[0])
    for f, k in (('milkyway_2020_4k', .24), ('starmap_2020_8k', 0)):
        f = f'{AS}/{f}.jpg'
        if not k or not os.path.exists(f): continue
        x = n.new('ShaderNodeTexEnvironment'); x.image = pic(bpy, f); l.new(mp.outputs[0], x.inputs[0]); fd = n.new('ShaderNodeMapRange'); fd.inputs['From Min'].default_value = .02; fd.inputs['From Max'].default_value = .4; fd.inputs['To Max'].default_value = k; l.new(s.outputs['Z'], fd.inputs[0]); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'ADD'; l.new(fd.outputs[0], a.inputs[0]); l.new(sky, a.inputs[6]); l.new(x.outputs[0], a.inputs[7]); sky = a.outputs[2]
    l.new(sky, bg.inputs[0]); S['mp'] = mp
    import bmesh
    def ico(name, rad, sub=1): me = bpy.data.meshes.new(name); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=rad); b.to_mesh(me); b.free(); return me
    stars = K.empty('stars'); bm = ico('s', 1.); bv = np.array([v.co[:] for v in bm.vertices]); bf = np.array([p.vertices[:] for p in bm.polygons])
    for g, (num, sz, col, em) in enumerate(((5200, .95, '#dfe8ff', 2.2), (900, 1.35, '#cfe0ff', 5), (110, 1.9, '#ffe9c8', 12), (60, 2.0, '#bcd2ff', 12))):
        v, f = [], []; z = rng.uniform(0, 1, num); a = rng.uniform(0, 2 * math.pi, num); d = np.stack([np.sqrt(1 - z * z) * np.cos(a), np.sqrt(1 - z * z) * np.sin(a), z], -1); q = sz * rng.uniform(.55, 1.2, num); o = K.mesh('stars%d' % g, (bv[None] * q[:, None, None] + d[:, None] * 3000).reshape(-1, 3), (bf[None] + (np.arange(num) * len(bv))[:, None, None]).reshape(-1, 3), K.mat('star%d' % g, col, 1, emit=em), smooth=False, par=stars); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    HZ = (30, 620, '#3c5f86', .93); rock = rockmat(K, 'rock', [(TX[0], 7.), (TX[2], 1.3), (TX[0], .30)], '#ffe9d2', haze=HZ)  # the smallest size holds when the eye is close
    # where the cave is: a little below the top, on the side the camera comes from
    dr = np.array([.52, .854]); rr = np.arange(0, 14, .05); zz = sample(NS, rr * dr[0], rr * dr[1], PX) / 10; k = int(np.nonzero(zz > zz.max() - 2.2)[0][-1]); C = np.array([rr[k] * dr[0], rr[k] * dr[1]]); print('fall', [round(float(q), 1) for q in height(C[0] + rr[:200:20] * dr[0], C[1] + rr[:200:20] * dr[1], False)]); N = 1900; u = np.linspace(-1, 1, N); G = 1.873 * np.sinh(5 * u);  # ten centimetres between points at the cave's mouth
    X, Y = np.meshgrid(C[0] + G, C[1] + G); Z = height(X, Y, True, np.clip(1.35 - np.hypot(X - C[0], Y - C[1]) / 14, 0, 1))
    shelf = np.clip(1 - np.hypot(X - C[0], Y - C[1]) / 1.1, 0, 1) ** .7; cz = float(sample(NS, C[:1], C[1:], PX)[0] - BASE) / 10; cz = float(Z[N // 2, N // 2]); rc = np.hypot(X - C[0], Y - C[1]); nc = np.clip(1.6 - rc / 3.5, 0, 1); Z = Z * (1 - shelf) + (cz + .1 * noise(X * 3, Y * 3, 77, 5) * np.clip(rc / .6 - .15, 0, 1)) * shelf + nc * (.030 * (noise(X * 7, Y * 7, 78, 6, .55, ridge=True) - .4) + .008 * (noise(X * 30, Y * 30, 79, 4) - .5)) * np.clip(rc / .5, .25, 1); cave = np.array([C[0], C[1], cz]); H_ = lambda x, y: float(Z[np.abs(G + C[1] - y).argmin(), np.abs(G + C[0] - x).argmin()]); print('cave', cave, 'top', Z.max())
    K.grid('ter', X, Y, Z, rock); fx = (np.arange(448) - 224 + .5) * PX * 4; ox, oy = (896 - 784) * PX, -(896 - 964) * PX; FX, FY = np.meshgrid(np.linspace(-690, 890, 1000), np.linspace(-720, 850, 1000)); FZ = (sample(FAR, FX - ox, FY - oy, PX * 4) - BASE) / 10; FZ += (noise(FX * .05, FY * .05, 31, 6, ridge=True) - .33) * 2.5 * np.clip((FZ + 2) / 9, 0, 1); hole = np.clip((np.maximum(np.abs(FX - C[0]), np.abs(FY - C[1])) - 118) / 12, 0, 1); FZ = FZ * hole - 30 * (1 - hole); K.grid('far', FX, FY, FZ, rockmat(K, 'farrock', [(TX[1], 60.)], '#ffe9d2', haze=HZ, bump=.6))
    def boulder(loc, size, rot, seed, mat, sub=5):
        me = ico('b', 1, sub); v = np.array([q.co[:] for q in me.vertices]); nn = noise(v[:, 0] * 1.3 + v[:, 2] * .9 + seed, v[:, 1] * 1.3 - v[:, 2] * .7 + 5, seed, 6, .5, ridge=True); pl = np.sign(v) * np.abs(v) ** .62; v2 = pl * (.8 + .42 * (nn[:, None] - .4)) + .035 * (noise(v[:, 0] * 6 + v[:, 2] * 5, v[:, 1] * 6 - v[:, 2] * 4, seed + 1, 4)[:, None] - .5)
        me.vertices.foreach_set('co', (v2 * size).reshape(-1).astype(np.float32)); me.update(); me.shade_smooth(); return K.add('boulder', me, mat, loc=loc, rot=rot)
    # rocks: thousands of photoscanned boulders, small ones thick around the cave, great ones down the slopes
    B = scans(bpy, K, ['namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06', 'boulder_01', 'rock_09']); print('scans', len(B)); slab = rockmat(K, 'slab', [(TX[0], .9), (TX[2], .35)], '#ffe9d2')
    for m in {m for me in B for m in me.materials if m}:  # one mountain, one stone: every scan leans to the same warm brown
        q, L = m.node_tree.nodes, m.node_tree.links; p = q.get('Principled BSDF') or next(x for x in q if x.type == 'BSDF_PRINCIPLED'); i = p.inputs['Base Color']; f = i.links[0].from_socket; a = q.new('ShaderNodeHueSaturation'); a.inputs['Saturation'].default_value = .45; L.new(f, a.inputs['Color']); b = q.new('ShaderNodeMix'); b.data_type = 'RGBA'; b.blend_type = 'MULTIPLY'; b.inputs[0].default_value = 1; b.inputs[7].default_value = lin('#c79a78'); L.new(a.outputs[0], b.inputs[6]); L.new(b.outputs[2], i); p.inputs['Specular IOR Level'].default_value = .12
    if not B: B = [boulder((0, 0, -900), (.5, .5, .4), (0, 0, 0), 3 + i, slab, 5).data for i in range(4)]
    r2 = np.random.default_rng(9); put = lambda p, s, rot, i=None: K.add('b', B[int(r2.integers(len(B))) if i is None else i % len(B)], loc=p, rot=rot)
    for num, rad, lo, hi, near in ((9000, 11, .09, 1.2, .8), (3200, 70, .4, 2.2, 9)):
        a = r2.uniform(0, 2 * math.pi, num); q = near + (rad - near) * r2.random(num) ** .8; sz = lo * (hi / lo) ** (r2.random(num) ** 2.6); px, py = C[0] + q * np.cos(a), C[1] + q * np.sin(a); pz = sample_grid(G, C, Z, px, py)
        for x, y, z, s_ in zip(px, py, pz, sz): o = put((x, y, z - s_ * .22), s_, (r2.uniform(-.5, .5), r2.uniform(-.5, .5), r2.uniform(0, 6.3))); o.scale = (s_, s_ * r2.uniform(.8, 1.2), s_ * r2.uniform(.8, 1.25))
    side = np.array([-dr[1], dr[0]]); W3 = lambda a, b, c: (C[0] + side[0] * a + dr[0] * b, C[1] + side[1] * a + dr[1] * b, cz + c); yaw = math.atan2(side[1], side[0])
    for i, (p, s_, rot) in enumerate([((-.27, -.12, .10), (.36, .62, .52), (.1, .5, .1)), ((.27, -.10, .10), (.38, .60, .56), (-.1, -.45, -.12)), ((.02, -.14, .33), (.95, .72, .30), (.12, .08, .1)), ((-.55, .05, .02), (.5, .5, .42), (.2, .1, .8)), ((.58, .06, .02), (.52, .46, .4), (.1, .2, 1.8)), ((.12, -.42, .42), (1.5, .6, .6), (0, .1, .4)), ((-.62, -.28, .16), (.55, .6, .8), (.1, .2, .5)), ((.66, -.26, .16), (.6, .6, .85), (.1, -.2, 1.2)), ((-.34, .34, -.05), (.3, .26, .2), (.3, .2, 2)), ((.36, .36, -.06), (.3, .24, .18), (.1, .3, 3))]): o = put(W3(*p), 1, (rot[0], rot[1], rot[2] + yaw), i); o.scale = s_
    K.box('dark', (.62, .02, .56), K.mat('black', '#000000', 1, Specular_IOR_Level=0), 0, loc=W3(0, -.36, .1), rot=(0, 0, yaw)); clay = K.mat('clay', '#a8623c', .7, bump=(14, .25, .01)); bread = K.mat('bread', '#c99355', .85, bump=(22, .5, .01)); cloth = K.mat('cloth', '#5a4733', .97, bump=(60, .3, .004))
    # what stands in the cave, seen from outside: a small oil lamp that gives the light, a mat, a water skin, a jar, a little bread. Real sizes, a tenth of a metre is .01
    def on(a, b): x, y, _ = W3(a, b, 0); return (x, y, H_(x, y))
    k_ = .15; P_ = lambda pts: [(x * k_, y * k_) for x, y in pts]; lx = on(-.06, .02); K.lathe('o_lamp', P_([(0, 0), (.04, 0), (.06, .02), (.058, .035), (.03, .04), (0, .038)]), clay, 40, loc=lx); fo = K.lathe('o_flame', P_([(.0001, 0), (.0078, .008), (.0094, .018), (.0066, .034), (.0026, .050), (0, .060)]), K.mat('o_fl', '#ff9d3c', 1, emit=26), 32, loc=(lx[0], lx[1], lx[2] + .037 * k_)); fo.scale = (1.5, 1.5, 1.5); fo.visible_shadow = False
    K.lathe('o_jar', P_([(0, 0), (.1, 0), (.135, .05), (.15, .13), (.13, .22), (.075, .27), (.06, .31), (.08, .335), (.066, .335), (.05, .31), (.06, .27), (0, .2)]), clay, 64, loc=on(.075, -.045)); K.lathe('o_bowl', P_([(0, 0), (.05, 0), (.11, .045), (.12, .06), (.108, .055), (.045, .015), (0, .012)]), clay, 48, loc=on(.03, .0)); q_ = on(.03, .0); K.lathe('o_bread', P_([(0, 0), (.075, 0), (.085, .012), (.06, .026), (0, .03)]), bread, 40, loc=(q_[0], q_[1], q_[2] + .05 * k_))
    def bag(name, k, loc, yaw):  # a leather bag for the food, standing, its mouth gathered and tied
        prof = np.array([(0, 0), (.09, 0), (.125, .03), (.135, .08), (.12, .14), (.08, .19), (.035, .215), (.030, .225), (.036, .235), (.062, .265), (.066, .275), (.05, .262), (.02, .235)]); q = np.linspace(0, len(prof) - 1, 110); pr, pz = (np.interp(q, np.arange(len(prof)), prof[:, d]) for d in (0, 1)); pr, pz = (np.convolve(np.pad(v, 3, 'edge'), np.ones(7) / 7, 'valid') for v in (pr, pz)); pr[0] = 0
        t, a = np.meshgrid(q, np.linspace(0, 2 * math.pi, 145)); r, z = pr[None] * np.ones_like(t), pz[None] * np.ones_like(t); g_ = np.exp(-((z - .225) / .055) ** 2); r = r * (1 + .16 * g_ * np.sin(a * 13 + 2 * np.sin(a * 2)) + .06 * np.sin(a * 2 + 1) * (z < .2) + .05 * np.sin(a * 3 + z * 14)); lt = K.mat('hide', '#7a4a2c', .62, bump=(30, .35, .004)); x, y = r * np.cos(a + yaw) + z * .10, r * np.sin(a + yaw); K.grid(name, x * k, y * k, z * k, lt, loc=loc)
        K.lathe(name + 'c', [(.030 * k, -.007 * k), (.041 * k, 0), (.030 * k, .007 * k)], K.mat('cord', '#cdb288', .9), 40, loc=(loc[0] + .0225 * k, loc[1], loc[2] + .225 * k))
    bag('o_bag', k_, on(.118, -.01), yaw + .5); S['bag'] = lambda z: bag('foodbag', 1., (1.02, 2.12, z), .7)
    ma, mb = np.meshgrid(np.linspace(-.055, .055, 60), np.linspace(-.11, .05, 80)); mx, my, _ = W3(ma - .135, mb + .02, 0); mz = np.array([H_(x, y) for x, y in zip(mx.ravel(), my.ravel())]).reshape(mx.shape); mz = blur(mz, 5.) + .006 + .004 * noise(ma * 60, mb * 60, 60, 3); K.grid('o_mat', mx, my, mz, cloth)
    glow = K.point((lx[0], lx[1], lx[2] + .013), .75, '#ffab55', .004)
    # the town: lamps in the valley, where Makkah stands, four kilometres away
    lv, lf = [], []
    for i in range(210): g = r2.normal(0, 1, 2) * (15, 11); x, y = -341 + g[0] * .9 - g[1] * .5, -390 + g[1] + g[0] * .5; z = float((sample(FAR, np.array([x - ox]), np.array([y - oy]), PX * 4)[0] - BASE) / 10); lv.append(bv * r2.uniform(.16, .40) + (x, y, z + .8 + r2.uniform(0, 1.2))); lf.append(bf + i * len(bv))
    K.mesh('lamps', np.concatenate(lv), np.concatenate(lf), K.mat('lamp', '#ffab4d', 1, emit=16), smooth=False)
    K.sun(tuple(-.72 * side - .50 * dr) + (-.48,), 3.4, '#a9c4ff', .012); K.sun(tuple(.35 * side + .9 * dr) + (-.10,), .8, '#ff9f5e', .12)  # the moon; the last light
    # inside, in metres: slabs leaning on each other, a gap to the sky, a cloth, a water skin, a small lamp
    I = rockmat(K, 'inner', [(TX[0], 2.6), (TX[2], .9)], '#ffe2c4', .5); O = np.array([0, 0, IN]); 
    fx_, fy_ = np.meshgrid(np.linspace(-4, 4, 260), np.linspace(-5, 5.6, 340)); fz_ = -.06 + .16 * (noise(fx_ * .9, fy_ * .9, 71, 6, ridge=True) - .4) * np.clip(np.hypot(fx_ + .1, (fy_ - 1.4) * .7) - .7, 0, 1) - .6 * np.clip(fy_ - 5.3, 0, 1); K.grid('floor', fx_, fy_, fz_ + IN, I); FL = lambda x, y: float(fz_[int(round((y + 5) / 10.6 * 339)), int(round((x + 4) / 8 * 259))]) + IN  # the height of the floor: whatever lies in the cave touches it
    for loc, size, rot, j in [((-1.95, 1.5, 1.0), (2.2, 5.6, 4.6), (.1, .30, .1), 3), ((2.0, 1.5, 1.0), (2.2, 5.6, 4.8), (0, -.42, 2.9), 3), ((.1, 1.9, 2.72), (5.2, 5.6, 2.3), (.10, .06, .5), 3), ((-.5, 3.6, 2.75), (3.6, 2.6, 1.7), (.1, -.1, 1.4), 0), ((-1.25, 4.1, .15), (1.5, 1.2, 1.1), (.2, .1, .4), 1), ((1.5, 4.2, .15), (1.6, 1.3, 1.3), (.1, .2, 1), 2), ((.3, -3.6, 1), (6, 2, 6), (0, 0, 0), 3), ((.1, 4.9, .02), (3.2, 1.4, .95), (0, 0, .2), 0), ((-1.15, 2.9, -.02), (.5, .4, .3), (0, 0, 1), 1), ((1.2, 2.9, -.02), (.6, .5, .36), (0, 0, 2), 2), ((-2.3, 4.6, .6), (2.4, 1.6, 2.6), (0, .2, 2), 2), ((2.6, 4.7, .6), (2.4, 1.6, 2.6), (0, -.2, .5), 1)]: o = K.add('in', B[j % len(B)], loc=tuple(np.array(loc) + O), rot=rot); o.scale = size
    def soft(P, n=9):  # a turned profile without corners
        P = [np.array(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
        for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
            for u in np.arange(n) / n: q = .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3); o.append((max(0., q[0]), q[1]))
        return o + [tuple(P[-2])]
    K.lathe('jar', soft([(0, 0), (.1, 0), (.135, .05), (.15, .13), (.13, .22), (.075, .27), (.06, .31), (.08, .335), (.066, .335), (.05, .31), (.06, .27), (0, .2)]), clay, 64, loc=(.62, 1.95, FL(.62, 1.95) - .004)); K.lathe('bowl', [(0, 0), (.05, 0), (.11, .045), (.12, .06), (.108, .055), (.045, .015), (0, .012)], clay, 64, loc=(.36, 1.72, FL(.36, 1.72) - .002)); K.lathe('bread', soft([(0, .0), (.075, .0), (.085, .012), (.06, .026), (0, .03)]), bread, 48, loc=(.36, 1.72, FL(.36, 1.72) + .034))
    def weave(n, l, p):
        c = n.new('ShaderNodeTexCoord'); w = [n.new('ShaderNodeTexWave') for _ in range(2)]
        for q, d in zip(w, ('X', 'Y')): q.bands_direction = d; q.inputs['Scale'].default_value = 64; l.new(c.outputs['Object'], q.inputs['Vector'])
        m = n.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; l.new(w[0].outputs['Fac'], m.inputs[0]); l.new(w[1].outputs['Fac'], m.inputs[1]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#7f6638'); r.color_ramp.elements[1].color = lin('#d0b57e'); l.new(m.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = .0016; l.new(m.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    palm = K.mat('palm', '#b0925f', .92, tex=weave)  # a mat of plaited palm leaf
    gx, gy = np.meshgrid(np.linspace(-.36, .36, 90), np.linspace(-.72, .72, 120)); rim = np.clip(np.minimum((.36 - np.abs(gx)) / .10, (.72 - np.abs(gy)) / .10), 0, 1); gz = .007 + rim * (.012 * noise(gx * 3, gy * 3, 60, 4) + .005 * (1 + np.sin(gx * 17 + 3 * noise(gx * 2, gy * 2, 61, 3)))); fl_ = np.vectorize(FL)(gx - .22, gy + 1.75); S['bag'](FL(1.02, 2.12) - .006); K.grid('mat', gx - .22, gy + 1.75, gz + fl_, palm, rot=(0, 0, 0))
    lz = FL(-.72, 2.5) - .002; lampb = K.lathe('oil', soft([(0, 0), (.036, 0), (.058, .016), (.06, .03), (.034, .042), (.018, .042), (0, .03)]), clay, 64, loc=(-.72, 2.5, lz)); K.lathe('oilspout', [(.017, 0), (.014, .045), (.009, .05), (0, .05)], clay, 24, loc=(-.675, 2.5, lz + .024), rot=(0, 1.25, 0)); K.lathe('oilwick', [(.0028, 0), (.0024, .012), (0, .012)], K.mat('wick', '#1a120c', 1), 12, loc=(-.630, 2.5, lz + .036)); fl = K.add('flame', ico('f', .008, 3), K.mat('flame', '#ffb347', 1, emit=60), loc=(-.628, 2.5, lz + .060)); fl.scale = (1, 1, 2.2); fl.visible_shadow = False; fp = K.point((-.628, 2.5, lz + .085), 5, '#ff9d45', .012)  # the flame stands at the lamp's mouth
    rx = np.linspace(-900, 900, 500); rh = -30 + 95 * noise(rx * .006, rx * 0 + 3.3, 88, 8, .55, ridge=False); K.mesh('ridge', np.concatenate([np.stack([rx, rx * 0 + 900, IN - 500 + 0 * rx], -1), np.stack([rx, rx * 0 + 900, IN + rh], -1)]), [(i, i + 1, i + 501, i + 500) for i in range(499)], K.mat('ridge', '#25476e', 1, emit=.55), smooth=False)
    beam = K.area((.4, 6.4, IN + 3.1), (0, 1.2, IN), .9, 60, '#bcd2ff', 1.2); dm = K.mat('dust', '#dfe9ff', 1); du = ico('d', .0021); dust = []
    for i in range(170): p = rng.uniform([-1, .4, .05], [1.1, 4.6, 1.9]); dust.append((K.add('dust', du, dm, loc=p + O), p + O, rng.uniform(0, 6)))
    return dict(H=H_, K=K, cam=K.cam(30, 0), cave=cave, W3=W3, dr=dr, side=side, glow=glow, fp=fp, fl=fl, dust=dust, stars=stars, beam=beam, mp=S['mp'])
def frame(bpy, ctx, S, i, t):
    K, C, W3 = S['K'], S['cave'], S['W3']; f = 1 + .13 * math.sin(t * 11) + .08 * math.sin(t * 23.7) + .06 * math.sin(t * 5.1); S['glow'].data.energy = .75 * f; S['fp'].data.energy = 13 * f; S['fl'].scale = (1, 1, 2.2 * (.85 + .3 * (f - .8)))
    S['stars'].rotation_euler.z = math.radians(-.3 * t); inside = t >= B1; S['stars'].location.z = IN if inside else 0; S['mp'].inputs['Rotation'].default_value = SKYIN if inside else SKYROT
    unit = lambda v: np.array(v) / np.linalg.norm(v); turn = lambda p, q, k: (lambda w: (math.sin((1 - k) * w) * p + math.sin(k * w) * q) / math.sin(w))(math.acos(float(np.clip(p @ q, -1, .99999)))); sky = unit(np.array(W3(-17, 0, 0)) - np.array(W3(-46, 68, 0))); sky = unit((sky[0], sky[1], .98))  # both shots meet on the same stars
    if t < A1:  # beside the mountain, the town's lamps beyond it; then the eye goes up to the stars
        u = ease(-2.5, A1 + 2.5, t); loc = np.array(W3(mix(-52, -40, u), mix(74, 62, u), mix(3, 7, u))); d = turn(unit(np.array(W3(mix(-26, -17, u), 0, mix(-5, -1, u))) - loc), sky, ease(3.4, A1, t)); K.look(S['cam'], loc, loc + d * 50, lens=31)
    elif t < B1:  # down from the same stars to the cave, and into its dark
        q = (t - A1) / (B1 - A1); e = ease(-.05, 1.12, q) * .5 + q ** 1.8 * .5; r = 5.2 * (.62 / 5.2) ** min(1, e * 1.02); loc = W3(-.34 * r * (1 - q), r - .02, .075 + .16 * r * (1 - .5 * q)); loc = np.array((loc[0], loc[1], max(loc[2], S['H'](loc[0], loc[1]) + .07 + .12 * r))); d = turn(sky, unit(np.array(W3(0, -.1, mix(.30, .075, min(1, q * 1.3)))) - loc), ease(0, .52, q)); K.look(S['cam'], loc, loc + d * max(.3, r), lens=mix(31, 30, q))
    else:  # from the dark at the back, slowly towards the light
        u = ease(-1, 8.2, t - B1); K.look(S['cam'], (mix(.12, .02, u), mix(-1.5, .1, u), IN + mix(.72, .86, u)), (.05, 4, IN + mix(.92, 1.12, u)), lens=mix(24, 26, u))
        for o, p, a in S['dust']: o.location = (p[0] + .07 * math.sin(t * .35 + a), p[1] + .05 * math.cos(t * .3 + a), p[2] + .05 * math.sin(t * .22 + a * 2))
