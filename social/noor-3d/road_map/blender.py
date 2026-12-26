"""The old map in The Road: across the sea to Africa; one night over Arabia, from Makkah to Jerusalem, and the road of the camels that takes a month; the road north that everybody will watch. Land and sea reach further south than in alive_map (same makers: alive_map/paper.py).
Nothing on the map stands for the Prophet: the night journey has no line, only the road that camels need."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('roads', 'alive_roads/blender.py'); M, P, S_ = R.M, R.P, stage.soft; SHOTS = stage.shots('road', 'map'); SETTINGS = R.SETTINGS; HERE = os.path.dirname(os.path.abspath(__file__))
MAKKAH, AKSUM, QUDS = (39.83, 21.42), (38.72, 14.13), (35.23, 31.78); M.H_ = HERE; M.YB = M.T_(121) - M.Y0; M.SYRIA = P(*QUDS)
SEA = [MAKKAH, (39.62, 21.0), (39.35, 20.55), (39.15, 19.6), (39.20, 18.2), (39.62, 16.9), (39.72, 15.75), (39.45, 15.2), (39.0, 14.6), AKSUM]
CAMEL = [MAKKAH, (39.35, 22.1), (38.95, 22.9), (38.78, 23.78), (38.95, 24.45), (38.30, 25.6), (37.95, 26.5), (37.3, 27.4), (36.57, 28.4), (36.1, 29.2), (35.62, 30.2), (35.50, 31.0), QUDS]
NORTH = R.NORTH[2:]; NORTH = [MAKKAH, (39.62, 21.72)] + R.NORTH[4:]
R.LINES[:] = [R.curve(L) for L in (SEA, CAMEL, NORTH)]; M.ROAD = SEA; M.RS, M.RW = R.LINES[0][0], np.concatenate([l[1] for l in R.LINES])
POINTS = dict(makkah=MAKKAH, madinah=(39.61, 24.47), africa=AKSUM, jerusalem=QUDS, sea=(37.8, 20.2))  # for the names (films/anchors.py)
def build(bpy, ctx):
    st = R.build(bpy, ctx); gz = st['gz']; a, q = P(*AKSUM), P(*QUDS); dx, dy = a - q; import town as T
    for o in [o for o in bpy.data.objects if o.name.split('.')[0] in ('house', 'palm')]:  # the town of the king: the houses of the last town once more, across the sea
        v = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); c = v.reshape(-1, 3).mean(0)
        if math.hypot(c[0] - q[0], c[1] - q[1]) < .8: n = o.copy(); n.location = (dx, dy, float(gz(c[0] + dx, c[1] + dy)) - float(gz(c[0], c[1]))); bpy.context.scene.collection.objects.link(n)
    w = st['w'] = bpy.context.scene.world.node_tree.nodes['Background'].inputs; st['fires'] = []; em = bpy.data.materials.new('mapfire'); em.use_nodes = True; b = em.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (1., .42, .10, 1); b.inputs['Emission Strength'].default_value = 60.; r = np.random.default_rng(5); import bmesh; me = bpy.data.meshes.new('f'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.010); bm.to_mesh(me); bm.free(); me.materials.append(em)
    for c, n in ((P(*MAKKAH), 9), (P(39.61, 24.47), 5), (q, 6)):  # small fires in the towns at night
        for i in range(n):
            a_ = i / n * 6.28 + r.uniform(-.3, .3); k = r.uniform(.17, .34); x, y = c[0] + k * math.cos(a_) * 1.2, c[1] + k * math.sin(a_); z = float(gz(x, y)); o = bpy.data.objects.new('mapfire', me); o.location = (x, y, z + .045); bpy.context.scene.collection.objects.link(o); l = bpy.data.lights.new('mapfire', 'POINT'); l.color = (1., .50, .18); l.shadow_soft_size = .02; p = bpy.data.objects.new('mapfirel', l); p.location = (x, y, z + .10); bpy.context.scene.collection.objects.link(p); st['fires'].append((o, p, r.uniform(0, 6)))
    st['kn'] = next(n_ for n_ in bpy.data.materials if n_.name.startswith('dots')); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; go = lambda name: R.frame(bpy, dict({k: v for k, v in ctx.items() if k != 'out'}, timeline=type('n', (), dict(at=lambda s, t: dict(q, name=name)))()), st, i, t); mix = stage.mix; night = n == 'jerusalem'
    def show(cam, line, k, dots, kd=1.):
        R.cam = lambda n, u: (*cam, 0.); L = R.LINES[:]; sm = R.S_; R.S_ = lambda x: k; L0 = L[line]
        if dots and kd < 1: R.LINES[0] = (L0[0] * 1., L0[1], L0[2]); s = L0[0]; R.LINES[0] = (s[s <= max(.2, s[-1] * kd)], L0[1], L0[2])
        else: R.LINES[0] = L0
        go('north'); R.LINES[:] = L; R.S_ = sm
    if n == 'sea': e = S_(u); show(mix((1.25, -5.6, 7.6, 62.), (.35, -9.25, 17.0, 70.), e), 0, S_((tt - .35) / 2.5), False)
    if n == 'jerusalem':
        e = S_(tt / 3.1); f = S_((tt - 2.9) / 2.6); a = mix((1.2, -5.25, 3.9, 50.), (-3.05, 6.55, 4.6, 52.), e); a = (*a[:2], a[2] + 6.4 * math.sin(math.pi * e) ** 1.2, a[3] + 14 * math.sin(math.pi * e)); show(mix(a, (-1.2, .35, 20.6, 77.), f), 1, -1., True, S_((tt - 3.5) / 2.2))
    if n == 'south': e = S_(u); show(mix((.95, -4.7, 3.7, 50.), (.80, -3.35, 7.3, 60.), e), 2, S_((tt - 1.9) / 2.3), True)
    for o, p, a in st['fires']: o.hide_render = p.hide_render = not night; p.data.energy = .055 * (1 + .16 * math.sin(t * 11 + a) + .10 * math.sin(t * 17.3 + 2 * a))
    s = st['sun']; s.data.color = (.50, .66, 1.) if night else (1., .80, .58); s.data.energy = 1.15 if night else 6.8; st['w'][0].default_value = (.20, .30, .62, 1) if night else (.60, .66, .80, 1); st['w'][1].default_value = .16 if night else .55; bpy.context.scene.view_settings.exposure = 1.0 if night else .08; st['kn'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.62, .46, .24, 1) if night else (.10, .055, .03, 1)
    if night:  # the moon goes over the land while we look: the shadows of the mountains turn
        import mathutils; az = math.radians(-62 + 74 * u); s.rotation_euler = (-mathutils.Vector((math.sin(az), math.cos(az), .52))).to_track_quat('-Z', 'Y').to_euler()
