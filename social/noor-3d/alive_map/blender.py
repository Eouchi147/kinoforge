"""The map of the caravan's road (The Wells of Badr): an old map with real mountains, small towns, a line that runs from Syria toward Makkah, and a tiny caravan on it; the camera dives until the tiny caravan is the real one of alive_caravan."""
import json, math, os, sys
H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, p)) for p in ('..', '../alive')]
import numpy as np
DURATION = 6.5
SETTINGS = {'samples': 24, 'look': 'AgX - Medium High Contrast', 'exposure': .08, 'max_bounces': 3, 'denoising_prefilter': 'FAST'}
K_ = .012; FILES = (-19.5, -6.5, 6.5, 19.5); GAP = 4.8
S_ = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))
lat_ = lambda a: math.degrees(math.log(math.tan(math.radians(45 + a / 2)))); Y0 = lat_(26.); P = lambda lon, a: np.array([lon - 38.5, lat_(a) - Y0])
X0, X1 = 25.3125 - 38.5, 53.4375 - 38.5; n_ = 256.; T_ = lambda y: math.degrees(math.pi * (1 - 2 * y / n_)); YT, YB = T_(100) - Y0, T_(117) - Y0
ROAD = [(36.48, 32.52), (35.95, 31.2), (35.75, 30.2), (36.1, 29.2), (36.57, 28.4), (37.3, 27.4), (37.95, 26.5), (38.35, 25.6), (38.5, 24.8), (38.78, 23.78), (38.95, 22.9), (39.35, 22.1), (39.83, 21.42)]
MAKKAH, MADINAH, SYRIA = P(39.83, 21.42), P(39.61, 24.47), P(36.48, 32.52)
OLD = False  # True for a map of the years before about 605
def road():
    from scipy.interpolate import CubicSpline
    q = np.array([P(*a) for a in ROAD]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; c = CubicSpline(d, q); u = np.linspace(0, d[-1], 2000); w = c(u); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(w, axis=0), axis=1))]; return s, w
RS, RW = road(); at = lambda s: np.array([np.interp(s, RS, RW[:, 0]), np.interp(s, RS, RW[:, 1])])
STOP = float(RS[np.argmin(np.linalg.norm(RW - P(38.42, 25.25), axis=1))])
def tip(t): return STOP * (.02 + .98 * S_((t - 1.9) / 3.1) ** .9) + max(0, t - 5.0) * 1.2667 * K_
def build(bpy, ctx):
    from kit3d import Kit; import cast, wear, town as T
    K = Kit(bpy); Z = np.load(H_ + '/land.npz')['z'].astype(float); h, w = Z.shape; xs = np.linspace(X0, X1, w); ys = np.linspace(YT, YB, h); Zs = (np.clip(Z, 0, None) / 1000) ** .85 * .13; X, Y = np.meshgrid(xs, ys)
    from scipy.ndimage import gaussian_filter as gf; from scipy.spatial import cKDTree
    d = cKDTree(RW).query(np.stack([X, Y], -1).reshape(-1, 2))[0].reshape(X.shape); q = np.exp(-(d / .42) ** 4); Zs = Zs * (1 - q) + gf(Zs, 26) * q  # a caravan goes where the ground is easy
    for c_, R_ in ((MADINAH, .5), (MAKKAH, .7), (SYRIA, .5)): q = np.exp(-(np.hypot(X - c_[0], Y - c_[1]) / R_) ** 6); Zs = Zs * (1 - q) + gf(Zs, 26) * q
    def gz(x, y): i = np.clip((np.asarray(x) - X0) / (X1 - X0) * (w - 1), 0, w - 1.001); j = np.clip((np.asarray(y) - YT) / (YB - YT) * (h - 1), 0, h - 1.001); a, b = i.astype(int), j.astype(int); u, v = i - a, j - b; return (Zs[b, a] * (1 - u) + Zs[b, a + 1] * u) * (1 - v) + (Zs[b + 1, a] * (1 - u) + Zs[b + 1, a + 1] * u) * v
    x = cast.Net('map', .92); g = x.n('NewGeometry'); mp = x.n('Mapping'); mp.inputs['Scale'].default_value = (1 / (X1 - X0), 1 / (YT - YB), 1); mp.inputs['Location'].default_value = (-X0 / (X1 - X0), -YB / (YT - YB), 0); x.l(g.outputs['Position'], mp.inputs[0]); c = x.tex(H_ + '/map.jpg', vec=mp.outputs[0]).outputs[0]
    pn = x.n('Mapping'); pn.inputs['Scale'].default_value = (1 / (2.2 * K_),) * 3; x.l(g.outputs['Position'], pn.inputs[0]); sd = x.tex(f'{H_}/../assets/coast_sand_01/diff.jpg', vec=pn.outputs[0], box=True).outputs[0]; near = x.n('Value'); near.name = 'near'; sd = x.mul(sd, (.80, .62, .46)); mx = x.n('Mix', data_type='RGBA'); x.l(near.outputs[0], mx.inputs[0]); x.l(x.mul(c, (.92, .86, .80)), mx.inputs[6]); x.l(sd, mx.inputs[7]); x.l(mx.outputs[2], x.p.inputs['Base Color'])
    fi = x.tex(H_ + '/fine.jpg', True, mp.outputs[0]).outputs[0]; pp = x.n('Mapping'); pp.inputs['Scale'].default_value = (60,) * 3; x.l(g.outputs['Position'], pp.inputs[0]); fb = x.bump(fi, .055, 1., x.bump(x.noise(pp.outputs[0], 1., 8), .004)); x.l(fb, x.p.inputs['Normal']); K.grid('land', X[::-1], Y[::-1], Zs[::-1], x.m)
    red = cast.Net('ink', .95); red.p.inputs['Base Color'].default_value = (.36, .022, .016, 1); dk = cast.Net('dots', .8); dk.p.inputs['Base Color'].default_value = (.10, .055, .03, 1)
    st = dict(K=K, gz=gz, cast=cast, wear=wear, near=near, cam=K.cam(35, 4.), C=cast.Cast(), red=red.m, dk=dk.m, line=None, dots=None, fb=fb.node); r = np.random.default_rng(7)
    mini = lambda L: [(v, f, u, {'door': 'minidoor', 'roof': 'miniroof', 'stones': 'ministone'}.get(m, 'mini' if m[:5] == 'house' else 'minidoor')) for v, f, u, m in L]
    def town(c, n, R, stone=False, palms=0):
        p = []; k = .024
        for i in range(n):
            for _ in range(60):
                a, q = r.uniform(0, 6.28), R * math.sqrt(r.random()); x_, y_ = c[0] + q * math.cos(a) * 1.2, c[1] + q * math.sin(a)
                if (not stone or math.hypot(x_ - c[0], y_ - c[1]) > .21 * R / .5 + .10) and all(math.hypot(x_ - u, y_ - v) > .155 for u, v in p): break
            p.append((x_, y_)); hh = T.house(-2.8, -2.6, 2.8, 2.6, r.choice([3.2, 3.8, 5.6]), 70 + i, 's', None, False); T.put(T.moved(mini(hh), (x_, y_, float(gz(x_, y_)) - .002), r.uniform(-25, 25), k), 'house')
        if stone:  # the Kaaba: low walls without a roof before about 605 (OLD), twice as high and with a flat roof since then
            hk = 5.2 if OLD else 8.6; s_ = []; cc = [(-5.9, -5.2), (5.9, -5.2), (5.9, 5.2), (-5.9, 5.2)]; [s_.extend(T.wall(cc[i], cc[(i + 1) % 4], -.4, hk, 'stones', (), 40 + i, .9, .1, .22, .05)) for i in range(4)]; OLD or s_.append(wear.grid(np.stack([*np.meshgrid(np.linspace(-5.6, 5.6, 14), np.linspace(-4.9, 4.9, 12)), np.full((12, 14), hk - .30)], -1), 'roof')); T.put(T.moved(mini(s_), (c[0], c[1], float(gz(*c))), 12, k * .9), 'stonehouse')
        for i in range(palms):
            a, q = r.uniform(0, 6.28), R * r.uniform(.75, 1.35); x_, y_ = c[0] + q * math.cos(a) * 1.2, c[1] + q * math.sin(a); z = float(gz(x_, y_)); H = r.uniform(.13, .21); tq = [wear.tube([(x_, y_, z), (x_ + .008, y_, z + H * .5), (x_ + .02, y_ + .005, z + H)], [.007, .0055, .005], 'palmwood', 7)]
            for j in range(11): b = j / 11 * 6.28 + r.uniform(-.2, .2); L = .075 * r.uniform(.85, 1.15); u = np.linspace(0, 1, 7)[:, None]; mid = np.concatenate([x_ + .02 + L * u * math.cos(b), y_ + .005 + L * u * math.sin(b), z + H + .022 * np.sin(u * 2.2) - .055 * u ** 2.4], 1); sd_ = np.array([-math.sin(b), math.cos(b), 0]) * .013; wd = np.sin(np.clip(u * .92 + .08, 0, 1) * math.pi) ** .6; tq.append(wear.grid(np.stack([mid - sd_ * wd - [0, 0, .006], mid, mid + sd_ * wd - [0, 0, .006]], 1), 'palmleaf'))
            T.put(tq, 'palm')
    town(MADINAH, 17, .36, palms=26); town(MAKKAH, 24, .50, True); town(SYRIA, 14, .34, palms=6)
    LO = ['sacks', 'silk', 'jars', 'rugs']; st['cars'] = []
    for j in range(4):
        for i in range(64): ph = int(r.integers(9)) * 4; a = st['C'].add('camel', 'walk', (LO[int(r.integers(4))], 'halter'), size=K_, phase=ph, smooth=0, fur=[(1, 1, 1), (.78, .64, .54), (1.22, 1.16, 1.06), (.52, .42, .36)][int(r.integers(4))]); st['cars'].append((a, j, i))
    import mathutils; L = bpy.data.lights.new('sun', 'SUN'); L.angle = .012; L.color = (1., .80, .58); o = bpy.data.objects.new('sun', L); bpy.context.scene.collection.objects.link(o); st['sun'] = o; w_ = bpy.data.worlds.new('w'); bpy.context.scene.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = (.60, .66, .80, 1); w_.node_tree.nodes['Background'].inputs[1].default_value = .55; return st
def view(t, gz):
    """camera place, aim and turn at time t"""
    s = tip(t); q = at(s); e = at(s + .01) - at(s - .01); hd = math.atan2(e[0], e[1])  # the way it goes, from north, clockwise
    m = MADINAH; keys = [(0.0, (m[0] + .1, m[1] + .1), 2.6, 38.), (2.2, (1.15, .95), 24.6, 75.), (3.3, (.95, .85), 23., 75.), (4.9, (q[0] + .3, q[1] - .3), 5.6, 72.), (6.5, tuple(at(s - .35)), 27 * K_, 86.8)]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]: break
    u = (t - a[0]) / (b[0] - a[0]); u = S_(u) if b[0] < 6 else 1 - (1 - min(1, u)) ** 2.2 if False else S_(u) ** 1.0; mix = lambda p, r_: p + (r_ - p) * u; c = np.array([mix(a[1][0], b[1][0]), mix(a[1][1], b[1][1])]); D = math.exp(mix(math.log(a[2]), math.log(b[2]))); el = math.radians(mix(a[3], b[3])); turn = hd * S_((t - 4.75) / 1.65)
    if t > 4.9: right = np.array([math.cos(hd), -math.sin(hd)]); c = c + right * 2. * K_ * u
    z = float(gz(*c)); bk = np.array([-math.sin(turn), -math.cos(turn)]); loc = (c[0] + bk[0] * D * math.cos(el), c[1] + bk[1] * D * math.cos(el), z + D * math.sin(el)); return loc, (c[0], c[1], z), D, turn, hd
def frame(bpy, ctx, st, i, t):
    import mathutils; gz = st['gz']; loc, to, D, turn, hd = view(t, gz); c = st['cam']; st['K'].look(c, loc, to, up=(math.sin(turn), math.cos(turn), .0)); c.data.lens = 35; c.data.clip_start = .005; c.data.dof.focus_distance = D; c.data.dof.aperture_fstop = .11 * max(1, 2.6 / D) ** 1.6 if D < 2.6 else max(.035, .11 * 2.6 / D)
    s = tip(t); v = 1.2667 * K_
    for a, j, k in st['cars']:
        q = s - .004 - (k * GAP + j * 1.7 + 2.0) * K_; a['o'].hide_render = q < .01 or D > 11.9 and k % 2 == 1
        if q < .01: continue
        p = at(q); e = at(q + .004) - at(q - .004); e /= np.linalg.norm(e); p = p + np.array([e[1], -e[0]]) * FILES[j] * K_; a['path'] = lambda _, p=p, e=e: (p[0], p[1], math.degrees(math.atan2(e[0], -e[1]))); a['at'][2] = float(gz(*p))
    st['C'].set(t)
    for k in ('line', 'dots'):
        if st[k]: bpy.data.objects.remove(st[k])
        st[k] = None
    w = .0042 * D * S_((D - .5) / 1.6); import town as T
    def tube(a, b, m, wd):
        q = np.linspace(a, b, max(4, int((b - a) / .02))); p = np.array([at(x) for x in q]); pts = np.column_stack([p, gz(p[:, 0], p[:, 1]) + .002]); return st['wear'].tube(pts, wd, m, 8, squash=1.)
    T._t['ink_'] = st['red']; T._t['dots_'] = st['dk']
    if w > .002 and s > .05: st['line'] = T.put([tube(0, s, 'ink_', w)], 'line')
    sh = S_((t - 1.6) / .9)
    if w > .002 and sh > 0:
        L = RS[-1] - .55; n = int(L / .17); d = [tube(k * .17, k * .17 + .085, 'dots_', w * .62) for k in range(n) if k * .17 > s + .10 and k / n < sh * 1.02]
        if d: st['dots'] = T.put(d, 'dots')
    st['near'].outputs[0].default_value = S_((1.6 - D) / 1.1); st['fb'].inputs['Strength'].default_value = 1 - .93 * S_((2.4 - D) / 1.8); L = st['sun']; # light from the camera's right at the end, as on the real caravan; from the west before
    az = hd + math.pi / 2; d = mathutils.Vector((math.sin(az), math.cos(az), .27 + .20 * S_((D - .6) / 3))); L.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); L.data.energy = 6.8 + 1.2 * S_((1.6 - D) / 1.1)
    from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update(); A = {}
    for k, p in dict(makkah=MAKKAH, madinah=MADINAH, syria=SYRIA, sea=P(37.2, 23.4), tip=at(s)).items(): q = wv(bpy.context.scene, c, mathutils.Vector((p[0], p[1], float(gz(*p)) + (.0 if k in ('sea', 'tip') else .12)))); A[k] = [q.x, 1 - q.y, q.z]
    os.makedirs(ctx['out'] + '/anchors', exist_ok=True) if 'out' in ctx else None
    if 'out' in ctx: json.dump(A, open(f"{ctx['out']}/anchors/{i:05d}.json", 'w'))
