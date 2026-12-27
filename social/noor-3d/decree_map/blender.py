"""The old map in The Night of Decree: the fires of new towns spread from Madinah over half the world; perfect copies go from Madinah to the great cities; a ship crosses the ocean from West Africa to America. The second sheet (map.jpg, fine.jpg, land.npz here: AWS terrain tiles, zoom 5, through alive_map/paper.py, folded only from top to bottom) lies in the same plane, so one projection serves both."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('roads', 'alive_roads/blender.py'); M, P, S_, mix = R.M, R.P, stage.soft, stage.mix; SHOTS = stage.shots('decree', 'map'); SETTINGS = R.SETTINGS; HERE = os.path.dirname(os.path.abspath(__file__)); M.H_ = os.path.join(HERE, '..', 'road_map'); M.YB = M.T_(121) - M.Y0
MAKKAH, MADINAH, DAMASCUS, KUFA, BASRA = (39.83, 21.42), (39.61, 24.47), (36.30, 33.51), (44.40, 32.03), (47.75, 30.40); M.SYRIA = P(*DAMASCUS)
WAYS = [[MADINAH, (39.40, 23.72), (39.16, 23.24), (39.02, 22.78), (39.12, 22.36), (39.40, 21.92), MAKKAH], [MADINAH, (38.95, 25.4), (37.95, 26.5), (37.3, 27.4), (36.57, 28.4), (36.1, 29.8), (36.2, 31.6), DAMASCUS], [MADINAH, (40.6, 25.4), (41.7, 26.8), (42.6, 28.4), (43.5, 30.2), KUFA], [MADINAH, (41.0, 25.0), (42.8, 25.9), (44.6, 27.2), (46.4, 28.8), BASRA]]
R.LINES[:] = [R.curve(L) for L in WAYS]; M.RS, M.RW = R.LINES[0][0], np.concatenate([l[1] for l in R.LINES])
SAIL = [(-13.3, 16.0), (-16.9, 15.9), (-23., 15.6), (-34., 17.6), (-47., 21.4), (-60., 25.6), (-71., 29.6), (-79.6, 32.6)]; OCEAN = R.curve(SAIL)  # from the land of the scholar to Charleston
POINTS = dict(madinah=MADINAH, makkah=MAKKAH, damascus=DAMASCUS, kufa=KUFA, basra=BASRA, africa=(-13.3, 16.0), america=(-81.5, 33.8), ocean=(-42., 27.))  # for the names (films/anchors.py)
L0, L1, T0, T1 = -112.5, 33.75, 55.77657301866769, -11.178401873711781; OX = 0.  # the two sheets overlap a little: only one of them is seen at a time
lat_ = M.lat_; X0, X1, YT, YB = L0 - 38.5, L1 - 38.5, lat_(T0) - M.Y0, lat_(T1) - M.Y0
def build(bpy, ctx):
    st = R.build(bpy, ctx); K, wear = st['K'], st['wear']; import cast, town as T, bmesh; gz0 = st['gz']; r = np.random.default_rng(11)
    q = P(*DAMASCUS)
    for o in [o for o in bpy.data.objects if o.name.split('.')[0] in ('house', 'palm')]:  # the houses of one town once more for the two towns by the rivers
        v = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); c = v.reshape(-1, 3).mean(0)
        if math.hypot(c[0] - q[0], c[1] - q[1]) < .8:
            for c_ in (KUFA, BASRA): dx, dy = P(*c_) - q; n = o.copy(); n.location = (dx, dy, float(gz0(c[0] + dx, c[1] + dy)) - float(gz0(c[0], c[1]))); bpy.context.scene.collection.objects.link(n)
    # fires of camps and towns, the nearer ones first
    em = bpy.data.materials.new('mapfire'); em.use_nodes = True; b = em.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (1., .42, .10, 1); b.inputs['Emission Strength'].default_value = 60.; me = bpy.data.meshes.new('f'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.030); bm.to_mesh(me); bm.free(); me.materials.append(em); st['fires'] = []; m = P(*MADINAH); F = [tuple(P(*c)) for c in (MADINAH, MAKKAH, DAMASCUS, KUFA, BASRA, (35.23, 31.78), (31.23, 30.0), (43.13, 36.34), (44.2, 15.4), (45.0, 13.0), (50.6, 26.2), (37.16, 36.2), (30.0, 31.1), (51.7, 32.6), (48.5, 34.8), (40.4, 21.27))]
    for i in range(9000):
        if len(F) > 74: break
        x, y = r.uniform(-12.6, 14.2), r.uniform(P(0, 13)[1], P(0, 37)[1]); d = math.hypot(x - m[0], y - m[1]); lon = x + 38.5
        if float(gz0(x, y)) < .004 or any(math.hypot(x - a, y - b_) < .62 for a, b_ in F) or (y < P(0, 21)[1] and lon < 42) or (lon < 30 and y < P(0, 29)[1]) or (r.random() > .30 and 45 < lon < 53 and P(0, 17)[1] < y < P(0, 23)[1]): continue
        F.append((x, y))
    for x, y in F: z = float(gz0(x, y)); o = bpy.data.objects.new('mapfire', me); o.location = (x, y, z + .05); bpy.context.scene.collection.objects.link(o); l = bpy.data.lights.new('mapfire', 'POINT'); l.color = (1., .50, .18); l.shadow_soft_size = .04; p = bpy.data.objects.new('mapfirel', l); p.location = (x, y, z + .20); bpy.context.scene.collection.objects.link(p); st['fires'].append((o, p, math.hypot(x - m[0], y - m[1]), r.uniform(0, 6)))
    # the second sheet: Africa, the ocean, America
    Z = np.load(HERE + '/land.npz')['z'].astype(float); Zs = (np.clip(Z, 0, None) / 1000) ** .8 * .62; h, w = Zs.shape; xs, ys = np.linspace(X0, X1, w), np.linspace(YT, YB, h); X, Y = np.meshgrid(xs, ys)
    def gz2(x, y): i = np.clip((np.asarray(x) - X0) / (X1 - X0) * (w - 1), 0, w - 1.001); j = np.clip((np.asarray(y) - YT) / (YB - YT) * (h - 1), 0, h - 1.001); a, b = i.astype(int), j.astype(int); u, v = i - a, j - b; return (Zs[b, a] * (1 - u) + Zs[b, a + 1] * u) * (1 - v) + (Zs[b + 1, a] * (1 - u) + Zs[b + 1, a + 1] * u) * v
    x = cast.Net('map2', .92); g = x.n('NewGeometry'); mp = x.n('Mapping'); mp.inputs['Scale'].default_value = (1 / (X1 - X0), 1 / (YT - YB), 1); mp.inputs['Location'].default_value = (-(X0 + OX) / (X1 - X0), -YB / (YT - YB), 0); x.l(g.outputs['Position'], mp.inputs[0]); c = x.tex(HERE + '/map.jpg', vec=mp.outputs[0]).outputs[0]; x.l(x.mul(c, (.92, .86, .80)), x.p.inputs['Base Color']); fi = x.tex(HERE + '/fine.jpg', True, mp.outputs[0]).outputs[0]; pp = x.n('Mapping'); pp.inputs['Scale'].default_value = (12,) * 3; x.l(g.outputs['Position'], pp.inputs[0]); x.l(x.bump(fi, .30, 1., x.bump(x.noise(pp.outputs[0], 1., 8), .020)), x.p.inputs['Normal']); K.grid('land2', X[::-1] + OX, Y[::-1], Zs[::-1], x.m)
    # a small ship with full sails that hide its masts
    k = np.linspace(-1, 1, 40); hull = np.array([np.stack([k * 1.5 * (1 + .10 * a), s * .40 * a ** .6 * np.clip(1 - np.abs(k) ** 3.2, 0, 1), .10 + .42 * a + .16 * k ** 2 * a], -1) for s, a in ((-1, 1.), (-1, .7), (-1, .3), (1, .001), (1, .3), (1, .7), (1, 1.))]); H = [wear.grid(hull, 'ship', False, (1, 1)), wear.grid(np.stack([hull[0] - [0, 0, .06], hull[-1] - [0, 0, .06]]), 'ship', False, (1, 1))]; U, V = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(0, 1, 24))
    for a, w_, z0, z1 in ((-.72, .52, .62, 1.75), (.05, .66, .62, 2.30), (.80, .50, .62, 1.80)): q_ = w_ * (1 - .34 * V); B_ = .34 * np.sin(np.pi * np.clip(V * .92 + .06, 0, 1)) * (1 - .55 * U ** 2); H += [wear.grid(np.stack([a + B_, U * q_, z0 + (z1 - z0) * V - .06 * U ** 2 * (1 - V)], -1), 'sail', False, (1, 1)), wear.tube([(a - .03, 0, .4), (a - .03, 0, z1 - .05)], .022, 'ship', 7)]
    T._t['ship'] = K.mat('shipm', '#4a2f1c', .8); T._t['sail'] = K.mat('sailm', '#e6d6b4', .9); o = T.put(H, 'ship'); o.data.materials[0].use_backface_culling = False; st['ship'] = o; o.scale = (1.55,) * 3; st['gz0'], st['gz2'] = gz0, gz2; st['gz'] = lambda x, y: gz2(np.asarray(x), y) if np.max(x) < -19 else gz0(x, y); st['sel'] = None; return st
def frame(bpy, ctx, st, i, t):
    import mathutils, town as T; q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; e = S_(u); K = st['K']; sea = n == 'ocean'; off = OX if sea else 0.; gz = st['gz2'] if sea else st['gz0']
    x, y, D, el = {'lands': lambda: mix((1.1, -1.5, 5.4, 56.), (1.3, 1.7, 22.5, 77.), S_(tt / 5.0)), 'copies': lambda: mix((1.3, -.6, 8.2, 60.), (3.1, 1.85, 21.6, 73.), S_(tt / 4.4)), 'ocean': lambda: mix((-60., -11.5, 26., 52.), (-87.5, -1.5, 86., 70.), S_(tt / 3.4))}[n](); el = math.radians(el); z = float(gz(x, y)); loc = (x + off, y - D * math.cos(el), z + D * math.sin(el)); c = st['cam']; K.look(c, loc, (x + off, y, z)); c.data.lens = 35; c.data.clip_start = .005; c.data.clip_end = 4000; c.data.dof.focus_distance = D; c.data.dof.aperture_fstop = .16 if not sea else .05
    for o in st['o']: bpy.data.objects.remove(o)
    st['o'] = []; w = .0050 * D
    def tube(l, a, b, m, wd): v = np.linspace(a, b, max(4, int((b - a) / (.02 if not sea else .25)))); p = np.array([l(k) for k in v]); return st['wear'].tube(np.column_stack([p[:, 0] + off, p[:, 1], gz(p[:, 0], p[:, 1]) + (.003 if not sea else .02)]), wd, m, 8, squash=1.)
    if n == 'copies':
        for j, a in enumerate((.10, .35, .60, .85)):  # four roads leave the town, one after the other
            s, _, l = R.LINES[j]; k = S_((tt - .55 - a) / (1.5 + .25 * (j > 0))); b = .46; en = b + (s[-1] - (.50 if j == 0 else .36) - b) * k
            if en > b + .03: st['o'].append(T.put([tube(l, b, en, 'ink_', w)], 'line'))
    sh = st['ship']; sh.hide_render = not sea
    if sea:
        s, _, l = OCEAN; k = S_((tt - .15) / 3.35) * .985; en = 1.2 + (s[-1] - 1.2) * k; st['o'].append(T.put([tube(l, .4, max(.6, en - 2.2), 'ink_', w * .55)], 'line')); d = [tube(l, a, a + 1.0, 'dots_', w * .30) for a in np.arange(.6, s[-1] - 1, 2.2) if a > en + 2.0]; d and st['o'].append(T.put(d, 'dots')); p, p2 = l(en), l(min(s[-1], en + .4)); sh.scale = (1.55 * (D / 40.) ** .7,) * 3; sh.location = (p[0] + off, p[1], .02 + .10 * math.sin(tt * 3.1)); sh.rotation_euler = (.07 * math.sin(tt * 2.6), .06 * math.sin(tt * 3.1 + 1), math.atan2(p2[1] - p[1], p2[0] - p[0]))
    for o in bpy.data.objects:
        if o.name.startswith('land2'): o.hide_render = not sea
        elif o.name.split('.')[0] in ('land', 'house', 'palm', 'stonehouse'): o.hide_render = sea
    night = n == 'lands'; m = P(*MADINAH)
    for o, p, d, a in st['fires']:
        k = S_((tt - .25 - d * .235) / .7) if night else 0.; o.hide_render = p.hide_render = k < .02; o.scale = (max(.02, k) * D ** .30 * .55,) * 3; p.data.energy = .55 * k * (1 + .16 * math.sin(t * 11 + a) + .10 * math.sin(t * 17.3 + 2 * a))
    st['near'].outputs[0].default_value = 0; st['fb'].inputs['Strength'].default_value = 1; L = st['sun']; az = math.radians(-62 + (30 * u if night else 8 * u)); L.rotation_euler = (-mathutils.Vector((math.sin(az), math.cos(az), .56))).to_track_quat('-Z', 'Y').to_euler(); L.data.energy = 1.35 if night else 6.6; L.data.color = (.50, .66, 1.) if night else (1., .80, .58); B = bpy.context.scene.world.node_tree.nodes['Background'].inputs; B[0].default_value = (.20, .30, .62, 1) if night else (.60, .66, .80, 1); B[1].default_value = .18 if night else .55; bpy.context.scene.view_settings.exposure = 1.0 if night else .08
