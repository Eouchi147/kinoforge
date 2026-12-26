# ---- The Last Days, parts 13 to 22 (numbers 3000 to 3199): the white plain, the book, the scale, the scrolls, the bridge, the far side.
# Nobody is ever drawn here: only the ground, what was written, what was left lying. No garden of the next world is shown either.
LOAF = lambda x, y: -(x * x + y * y) / 9000. + .012 * (noise(np.asarray(x) * .35 + 40, np.asarray(y) * .35 + 40, 5, 4) - .5)  # white and round, like a loaf of clean bread
def bread(K, name='bread', hz=(45, 190, '#f7dfbf', .86), col='#f3ebdd'):
    """The white ground: fine as flour, a soft crust over it, long shallow waves that only a low light shows."""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); t = [n.new('ShaderNodeTexNoise') for _ in range(3)]; q = None
        for x, sc, de, st, di in zip(t, (1.1, 7., 60.), (6, 9, 4), (.55, .45, .30), (.11, .020, .0020)):
            x.inputs['Scale'].default_value = sc; x.inputs['Detail'].default_value = de; l.new(c.outputs['Object'], x.inputs['Vector']); w = n.new('ShaderNodeBump'); w.inputs['Strength'].default_value = st; w.inputs['Distance'].default_value = di; l.new(x.outputs['Fac'], w.inputs['Height']); q and l.new(q.outputs[0], w.inputs['Normal']); q = w
        l.new(q.outputs[0], p.inputs['Normal']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .30, .62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = [tuple(a * k for a in lin(col)[:3]) + (1.,) for k in (.80, 1.)]; l.new(t[1].outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    m = K.mat(name, col, .95, tex=f); hz and far_off(m, *hz); return m
def glowsky(K, stops, power, az, el, col='#ffe0a8', wide=7., most=.9):
    """The same sky, brighter round the place where the sun stands: the light has somewhere to come from."""
    w = sky(K, stops, power); n, l = w.node_tree.nodes, w.node_tree.links; g = n['Background']; old = g.inputs[0].links[0].from_socket; c = n.new('ShaderNodeTexCoord'); d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; l.new(c.outputs['Generated'], d.inputs[0]); d.name = 'SUNDIR'; a, e = math.radians(az), math.radians(el); d.inputs[1].default_value = (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)); x = n.new('ShaderNodeMath'); x.operation = 'MAXIMUM'; x.inputs[1].default_value = 0; l.new(d.outputs['Value'], x.inputs[0]); y = n.new('ShaderNodeMath'); y.operation = 'POWER'; y.inputs[1].default_value = wide; y.name = 'WIDE'; l.new(x.outputs[0], y.inputs[0]); z = n.new('ShaderNodeMath'); z.operation = 'MULTIPLY'; z.inputs[1].default_value = most; z.name = 'MOST'; l.new(y.outputs[0], z.inputs[0]); q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.name = 'GLOW'; l.new(z.outputs[0], q.inputs[0]); l.new(old, q.inputs[6]); q.inputs[7].default_value = lin(col); l.new(q.outputs[2], g.inputs[0]); return w
def aim(T, el, az, p, col, ang=.012, glow=True):
    a, e = math.radians(az), math.radians(el); d = mathutils.Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); T['sun'].rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); L = T['sun'].data; L.energy = p; L.color = lin(col)[:3]; L.angle = ang
    if 'SUNDIR' in T['w'].node_tree.nodes: T['w'].node_tree.nodes['SUNDIR'].inputs[1].default_value = d; T['w'].node_tree.nodes['MOST'].inputs[1].default_value = .9 if glow else 0.
def bare(Z, xs, ys, steps):
    """Presses bare feet into a field of heights: steps = (x, y, heading, size, side, depth); side 1 is a left foot."""
    dx = xs[1] - xs[0]; E_ = [(-.086, 0, .037, .029), (-.012, .013, .085, .019), (.058, .001, .041, .041), (.120, -.026, .017, .0135), (.121, -.004, .0115, .0088), (.114, .012, .0105, .0082), (.104, .025, .0098, .0078), (.091, .036, .0092, .0076)]
    for x, y, a, s, q, dp in steps:
        R = .19 * s; i0, i1 = np.searchsorted(xs, (x - R, x + R)); j0, j1 = np.searchsorted(ys, (y - R, y + R))
        if i1 - i0 < 2 or j1 - j0 < 2: continue
        X, Y = np.meshgrid(xs[i0:i1] - x, ys[j0:j1] - y); c, d = math.cos(a), math.sin(a); u, v = (X * c + Y * d) / s, (-X * d + Y * c) / s * q; f = np.max([1 - np.hypot((u - p) / r1, (v - w) / r2) for p, w, r1, r2 in E_], 0); pit = np.clip(f / .34 + .12, 0, 1); pit = pit * pit * (3 - 2 * pit); Z[j0:j1, i0:i1] += s * dp * (-pit + .30 * np.exp(-((f + .16) / .15) ** 2))
    return Z
def trail(P, stride=.66, wide=.085, size=1., dp=.016, seed=1, j=.02, side=1):
    """Steps along a line of points."""
    P = np.array(P, float); r = np.random.default_rng(seed); q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; out = []
    for i, s in enumerate(np.arange(.1, q[-1], stride)): x, y = np.interp(s, q, P[:, 0]), np.interp(s, q, P[:, 1]); x2, y2 = np.interp(s + .05, q, P[:, 0]), np.interp(s + .05, q, P[:, 1]); a = math.atan2(y2 - y, x2 - x) if s + .05 < q[-1] else out[-1][2]; k = side * (1 if i % 2 else -1); out.append((x - math.sin(a) * wide * k + r.normal(0, j), y + math.cos(a) * wide * k + r.normal(0, j), a + .10 * k + r.normal(0, .05), size, k, dp))
    return out
def field(K, m, x0, x1, y0, y1, d, steps, w=90., far=170., f=LOAF): xs, ys = np.arange(x0, x1 + d / 2, d), np.arange(y0, y1 + d / 2, d); X, Y = np.meshgrid(xs, ys); Z = bare(f(X, Y), xs, ys, steps); o = K.grid('fi', X, Y, Z, m); skirt(K, m, xs[0], xs[-1], ys[0], ys[-1], f, w, far); return o
MORN = ((-1, '#d9c7b0'), (-.01, '#ffe2b6'), (.05, '#f6cfa4'), (.24, '#a9b4cf'), (.55, '#6d8bbd'), (1, '#3f62a0'))
@stage
def white(b, K):
    """The white plain and nothing on it. On it, by turns: a folded cloth, a dead branch whose shadow goes, a sun as big as half the sky, and what people left behind."""
    T = {'w': glowsky(K, MORN, .75, 58, 12)}; m = bread(K); xs = np.concatenate([-np.geomspace(170, 6.05, 150), np.linspace(-6, 6, 420), np.geomspace(6.05, 170, 150)]); ys = np.concatenate([-np.geomspace(20, 6.05, 40), np.linspace(-6, 8, 480), np.geomspace(8.05, 190, 170)]); X, Y = np.meshgrid(xs, ys); K.grid('gr', X, Y, LOAF(X, Y), m); T['m'] = m; T['sun'] = K.sun((.8, .5, -.5), 3.2, '#ffe2bd', .02); T['cam0'] = 0
    li = K.mat('li', '#f4efe4', .95, bump=(320, .35, .0012), Sheen_Weight=.4); T['cl'] = [K.empty('cl', (0, 0, .004))]; T['cl'][0].rotation_euler = (0, 0, .35)
    P, h, z = [], .0085, .005
    for i in range(12):
        w = .243 - .010 * (i * 7 % 5) / 4; d = 1 if i % 2 == 0 else -1; P += [(d * x, z + .0022 * math.sin(9 * x + i)) for x in np.linspace(-w, w, 40)]
        if i < 11: P += [(d * (w + .0072 * math.sin(a)), z + h / 2 * (1 - math.cos(a))) for a in np.linspace(0, math.pi, 9)[1:-1]]
        z += h
    P = np.array(P); V_ = np.linspace(-.178, .178, 70); Yc, Xc = np.meshgrid(V_, P[:, 0], indexing='xy'); Zc = np.repeat(P[:, 1][:, None], 70, 1); Xc = Xc + .010 * (noise(Yc * 9 + 5, Zc * 160 + 3, 6, 3) - .5); Yc = Yc * (1 + .035 * (noise(Zc * 200, Xc * 6 + 4, 8, 3) - .5)); Zc = Zc * (1 + .10 * (noise(Xc * 5 + 3, Yc * 5 + 3, 4, 3) - .5)); T['cl'].append(K.grid('fo', Xc, Yc, Zc, li, par=T['cl'][0])); T['cl'][-1].modifiers.new('t', 'SOLIDIFY').thickness = .0026; T['z0'] = z + .001
    U, W_ = np.meshgrid(np.linspace(-.25, .25, 170), np.linspace(-.18, .18, 130)); T['U'] = (U, W_); T['top'] = K.grid('tp', U, W_, U * 0 + T['z0'], li, par=T['cl'][0]); T['top'].modifiers.new('t', 'SOLIDIFY').thickness = .0022; T['cl'].append(T['top'])
    bk = tile(K, 'bk', 'wood_table_worn', .35, '#b5a48c', .95, 1.6, sat=.35); r = np.random.default_rng(12); T['br'] = [K.empty('br')]
    def limb(p, d, L, th, n):
        P = [np.array(p, float)]; d = np.array(d, float)
        for _ in range(7): d = d + r.normal(0, .16, 3); d /= np.linalg.norm(d); P.append(P[-1] + d * L / 7)
        T['br'].append(tube(K, [(*q, 1 - .55 * i / 7) for i, q in enumerate(P)], th, bk, par=T['br'][0], order=3))
        if n: [limb(P[j], d * .45 + r.normal(0, .75, 3) + (0, 0, .25), L * r.uniform(.45, .68), th * .52, n - 1) for j in (3, 4, 6, 7)]
    limb((0, 0, -.15), (.12, .02, 1), 1.55, .030, 3)
    def sun(n, l, p):
        c = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 60; t.inputs['Detail'].default_value = 10; t.inputs['Roughness'].default_value = .72; l.new(c.outputs['Generated'], t.inputs[0]); r_ = n.new('ShaderNodeValToRGB'); r_.color_ramp.elements[0].position, r_.color_ramp.elements[1].position = .18, .74; r_.color_ramp.elements[0].color, r_.color_ramp.elements[1].color = lin('#ff6a0c'), lin('#ffc24e'); l.new(t.outputs['Fac'], r_.inputs[0]); w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .42; x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; l.new(w.outputs['Facing'], x.inputs[0]); l.new(r_.outputs[0], x.inputs[6]); x.inputs[7].default_value = lin('#d23a04'); l.new(x.outputs[2], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.9
    import bmesh; me = K.D.meshes.new('su'); q = bmesh.new(); bmesh.ops.create_uvsphere(q, u_segments=128, v_segments=64, radius=1); q.to_mesh(me); q.free(); me.shade_smooth(); T['su'] = K.add('su', me, K.mat('su', '#000000', 1, tex=sun)); T['su'].visible_diffuse = T['su'].visible_shadow = False
    go = K.mat('go', '#e6bd62', .26, 1); T['left'] = [K.empty('le')]; e = T['left'][0]; pts = 10; th = np.linspace(0, 2 * math.pi, 601); v = np.linspace(0, 1, 26); TH, VV = np.meshgrid(th, v); hh = .075 + .065 * np.abs(np.cos(TH * pts / 2)) ** 1.6; T['left'].append(K.grid('cr', -.46 + (.108 + .012 * VV) * np.cos(TH), .02 + (.108 + .012 * VV) * np.sin(TH), .002 + VV * hh, go, par=e)); T['left'][-1].modifiers.new('t', 'SOLIDIFY').thickness = .004
    for z_ in (.010, .048): T['left'].append(tube(K, [(-.46 + (.112 + .012 * z_ * 7) * math.cos(a), .02 + (.112 + .012 * z_ * 7) * math.sin(a), z_) for a in np.linspace(0, 6.283, 60, endpoint=False)], .0055, go, par=e, cyc=True))
    for i in range(pts): a = 2 * math.pi * i / pts; T['left'].append(K.lathe('ba', [(0, 0), (.009, .004), (.011, .011), (.007, .019), (0, .021)], go, 24, loc=(-.46 + .121 * math.cos(a), .02 + .121 * math.sin(a), .139), par=e)); T['left'].append(K.lathe('st', [(0, -.010), (.010, 0), (0, .010)], K.mat(f'je{i}', ('#1f6b52', '#7a1f2b')[i % 2], .08, Coat_Weight=1.), 6, loc=(-.46 + .1165 * math.cos(a), .02 + .1165 * math.sin(a), .029), rot=(0, math.pi / 2, a), par=e))
    cr = K.mat('crust', '#d39a58', .8, bump=(34, .7, .006)); q = np.linspace(0, 2 * math.pi, 220); rr = np.linspace(0, 1, 60); Q, RR = np.meshgrid(q, rr); top = .060 * (1 - RR ** 4) ** .5 * (1 + .05 * (noise(RR * np.cos(Q) * 4 + 9, RR * np.sin(Q) * 4 + 9, 3, 4) - .5)); T['left'].append(K.grid('lo', .02 + .125 * RR * np.cos(Q), -.03 + .125 * RR * np.sin(Q), .004 + top - .010 * np.exp(-((np.abs(np.sin(2 * Q)) * RR) / .06) ** 2) * (RR < .8), cr, par=e))
    return T
@moves
def mv_white(T, K, k, u):
    on = k.get('on', ''); S = lambda L, v: [setattr(o, 'hide_render', not v) for o in L]; S(T['cl'], on == 'cloth'); S(T['br'], on == 'branch'); S(T['left'], on == 'left'); S([T['su']], 'big' in k); c = K.b.context.scene.view_settings; t = u * k['secs']
    el, az, p, col = k.get('sun', (13, 62, 5.2, '#ffd3a0')); el = mix(*el, ease(.0, 1., u)) if isinstance(el, tuple) else el; aim(T, el, az, p, col, k.get('ang', .012)); T['w'].node_tree.nodes['GLOW'].inputs[7].default_value = lin('#ff9a48' if 'big' in k else '#ffe0a8'); T['w'].node_tree.nodes['WIDE'].inputs[1].default_value = 2.6 if 'big' in k else 7.; T['w'].node_tree.nodes['Background'].inputs[1].default_value = k.get('sky', .62)
    if 'big' in k: R, z = [mix(a, b_, ease(0, 1, u)) for a, b_ in k['big']]; T['su'].location = (0, 900, z); T['su'].scale = (R,) * 3
    if on == 'cloth':
        U, W_ = T['U']; n = (1 / math.sqrt(2),) * 2; g = ease(.10, .80, u); d = (U + W_) * n[0] - .150; a1 = g * 2.5 + .10 * g * math.sin(t * 5.2); R_ = .045; ph = np.clip(d / R_, 0, a1); s = np.clip(d, 0, None) - R_ * ph; f = R_ * np.sin(ph) + s * np.cos(ph); z = R_ * (1 - np.cos(ph)) + s * np.sin(ph); dd = np.where(d > 0, f - d, 0); Z = T['z0'] * (1 + .10 * (noise(U * 5 + 3, W_ * 5 + 3, 4, 3) - .5)) + z + .004 * g * np.sin(U * 40 + t * 6) * np.clip(d / .05 + 1, 0, 1); T['top'].data.vertices.foreach_set('co', np.stack([U + dd * n[0], W_ + dd * n[1], Z], -1).reshape(-1).astype(np.float32)); T['top'].data.update()
V(3000, 'white', ((0, -3.0, .05), (0, 6, .22)), ((0, -3.4, 1.70), (0, 6, 1.25)), (30, 30), 0, secs=4.)                                                              # 3000 a white plain, and nothing breaks its line; the eye stands up
V(3001, 'white', ((-1.0, -1.35, .62), (.02, .0, .06)), ((-.55, -1.05, .52), (.03, .02, .07)), (42, 46), 4., focus=(0, 0, .12), step=2, on='cloth', sun=(16, 118, 5., '#ffd3a0'))   # 3001 a folded white cloth on the white ground, the wind opens a corner
V(3002, 'white', ((-1.3, -4.6, 1.15), (.10, 0, .78)), ((-1.0, -4.2, 1.10), (.10, 0, .76)), (38, 40), 8., focus=(0, 0, .8), step=3, on='branch', sun=((15, 88), 60, 5., '#ffe0b4'))  # 3002 a dead branch: its shadow grows short, and goes
V(3003, 'white', ((0, -3.2, .16), (0, 40, 11.)), ((0, -3.0, .20), (0, 40, 12.)), (30, 30), 0, step=4, big=((520, 585), (500, 560)), sun=(10, 0, 5., '#ff9a4a'), ang=.7, sky=.34)     # 3003 a sun that fills half the sky, no shadow anywhere
V(3004, 'white', ((0, -3.0, .9), (0, 40, 10.)), ((0, -3.0, .5), (0, 40, 11.)), (32, 31), 0, step=4, big=((52, 430), (300, 420)), sun=((18, 12), 0, 4.4, '#ffb06a'), ang=.4, sky=.48)       # 3004 the sun comes closer
V(3005, 'white', ((-.95, -1.45, .55), (-.18, .0, .07)), ((-.70, -1.40, .42), (-.18, .0, .07)), (38, 42), 5.6, focus=(-.2, -.02, .06), on='left', sun=(14, -70, 5., '#ffd3a0'))              # 3005 a crown and a loaf of bread, side by side on the white ground
@stage
def feet(b, K):
    """The white ground with bare footprints in it: many streams that run one way; two lines that meet and turn; one that runs and one that walks; two feet that stand."""
    T = {'w': glowsky(K, MORN, .62, 62, 12)}; m = bread(K, hz=(70, 240, '#f7dfbf', .8)); r = np.random.default_rng(8); T['sun'] = K.sun((.8, .5, -.5), 5., '#ffd3a0', .012)
    def part(k, *a): old = set(K.D.objects); field(K, m, *a); T[k] = [o for o in K.D.objects if o not in old]
    S = []
    for i in range(54): x0 = r.uniform(-11, 11); y = np.linspace(-14, 21, 46); S += trail(list(zip(x0 * (.30 + .70 * np.abs((y - 6) / 15) ** 1.3) + .8 * np.sin(y * .22 + 1) + .25 * np.sin(y * .5 + i), y)), r.uniform(.56, .78), size=r.choice((.62, .8, .92, 1., 1.06)), dp=.034, seed=i, side=r.choice((-1, 1)))
    part('river', -8, 8, -13, 17, .020, S)
    A = trail([(-3.2, -.9), (-1.6, -.35), (-.34, 0)], .62, seed=2, dp=.018) + [(-.13, .085, .02, 1, 1, .024), (-.12, -.085, -.02, 1, -1, .024)] + trail([(-.34, .30), (-.9, 1.1), (-1.9, 2.9), (-2.5, 4.6)], .98, .07, seed=3, dp=.026, j=.03); B = trail([(3.2, .7), (1.7, .30), (.48, 0)], .56, seed=4, size=.92, dp=.018) + [(.36, .080, math.pi, .92, -1, .022), (.36, -.080, math.pi, .92, 1, .022)] + trail([(.62, .28), (1.1, 1.0), (1.9, 2.7), (2.3, 4.6)], .92, .07, size=.92, seed=5, dp=.026, j=.03)
    part('meet', -3.4, 3.4, -2.2, 5.0, .0075, A + B); part('two', -2.4, 2.4, -2.6, 7.0, .0075, trail([(-.42, -2.8), (-.42, 7.2)], .60, .085, seed=6, dp=.016, j=.006) + trail([(.35, -2.8), (.62, -1), (.36, .4), (.80, 1.6), (.42, 3.0), (.85, 4.6), (.5, 7.2)], 1.02, .08, seed=7, dp=.034, j=.06)); part('you', -.9, .9, -.8, 1.4, .0032, [(-.11, 0, math.pi / 2 + .10, 1, 1, .020), (.11, .015, math.pi / 2 - .10, 1, -1, .020)])
    return T
@moves
def mv_feet(T, K, k, u): [setattr(o, 'hide_render', q != k['on']) for q in ('river', 'meet', 'two', 'you') for o in T[q]]; aim(T, *[mix(*a, u) if isinstance(a, tuple) else a for a in k.get('sun', (11, 62, 5.2))], '#ffd3a0'); T['w'].node_tree.nodes['Background'].inputs[1].default_value = k.get('sky', .62)
V(3010, 'feet', ((0, -1.6, 1.3), (0, .4, 0)), ((0, -5.2, 14.5), (0, 3.4, 0)), (32, 30), 0, on='river', secs=4., sun=(9, 74, 5.2))                                           # 3010 bare footprints, one, ten, thousands: from high they run like rivers
V(3011, 'feet', ((-.6, -5.6, .42), (0, 8, .1)), ((.2, -5.0, .55), (0, 8, .1)), (30, 30), 0, on='river', sun=(9, -48, 5.2))                                     # 3011 along the river of steps to the horizon
V(3012, 'feet', ((.10, -1.9, 1.55), (.10, .36, 0)), ((.12, -1.35, 2.5), (.10, .95, 0)), (34, 32), 0, on='meet')                                              # 3012 two lines of steps come to each other, stop, and run apart
V(3013, 'feet', ((-.1, -2.9, .75), (.05, 1.6, 0)), ((-.2, -1.2, .85), (.05, 2.6, 0)), (32, 32), 8., focus=(0, .6, 0), on='two')                              # 3013 side by side: one trail calm and even, the other torn and running
V(3014, 'feet', ((0, -1.7, 3.4), (0, 1.5, 0)), ((0, .8, 3.8), (0, 3.6, 0)), (32, 32), 0, on='two')                                                               # 3014 the same two trails from above
V(3015, 'feet', ((0, -1.15, .85), (0, .06, 0)), ((0, -.85, .62), (0, .30, .02)), (36, 34), 4., focus=(0, 0, 0), on='you')                                       # 3015 two bare feet have stood here, side by side: your place
V(3016, 'feet', ((-.30, -2.0, 1.5), (-.42, .3, 0)), ((-.30, -1.4, 1.35), (-.42, .9, 0)), (40, 40), 0, step=4, on='two', sun=((12, 86), 60, (5.2, 2.4)))               # 3016 the sun climbs, the shadow in every step grows short and goes
# ---- the writing: "On such a day you did such a thing" (the words the angels read out, Sahih Muslim 190), line under line
DEED = 'عملت يوم كذا وكذا كذا وكذا'
def lines(w, h, n, mx=.09, my=.07, seed=1, col=(38, 26, 20), paper=(240, 232, 212), one=None, edge=.0):
    """A written page: ruled by hand, the same sentence line after line, one ink, never quite the same strength."""
    r = np.random.default_rng(seed); yy, xx = np.mgrid[:h, :w].astype(np.float32); a = np.array(paper, np.float32) * (.93 + .12 * noise(xx / 260, yy / 260, seed, 5))[..., None].astype(np.float32); F = os.path.join(D, 'assets', 'rasm', 'Amiri.ttf'); step = h * (1 - 2 * my) / n; fs = int(step * .56); f = ImageFont.truetype(F, fs); M = Image.new('L', (w, h)); d = ImageDraw.Draw(M); W = w * (1 - 2 * mx)
    for i in range(n):
        t = one or DEED; L_ = [t]; 
        while d.textlength(' '.join(L_ + [t]), font=f, direction='rtl') < W * 1.02: L_.append(t)
        words = ' '.join(L_).split(); tw = [d.textlength(x, font=f, direction='rtl') for x in words]; gap = (W - sum(tw)) / max(1, len(words) - 1) if not one else fs * .3; x = w - w * mx if not one else (w + sum(tw) + gap * (len(words) - 1)) / 2; y = h * my + step * (i + .5)
        for q, v in zip(words, tw): d.text((x - v, y + r.uniform(-.03, .03) * fs), q, font=f, fill=int(r.uniform(205, 255)), direction='rtl', anchor='lm'); x -= v + gap
    k = (np.asarray(M).astype(np.float32) / 255 * (.80 + .28 * noise(xx / 40, yy / 40, seed + 5, 3)).astype(np.float32)).clip(0, 1)[..., None]; base = a.clip(0, 255); return base.astype(np.uint8), (base * (1 - k) + np.array(col, np.float32) * k).clip(0, 255).astype(np.uint8)
from PIL import ImageFont
def fade(K, name, clean, ink, rough=.85, **kw):
    """A page that can lose its writing: the node INK runs from 1 (written) to 0 (clean)."""
    A, B = K.image(clean, name + 'a'), K.image(ink, name + 'b')
    def f(n, l, p):
        u = n.new('ShaderNodeUVMap'); t = []
        for im in (A, B): x = n.new('ShaderNodeTexImage'); x.image = im; x.extension = 'EXTEND'; l.new(u.outputs[0], x.inputs[0]); t.append(x)
        s_ = n.new('ShaderNodeSeparateXYZ'); l.new(u.outputs[0], s_.inputs[0]); r = n.new('ShaderNodeMapRange'); r.name = 'INK'; r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = 2., 2.2; r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = 1, 0; q = n.new('ShaderNodeMath'); q.operation = 'SUBTRACT'; q.inputs[0].default_value = 1.; l.new(s_.outputs['Y'], q.inputs[1]); q2 = n.new('ShaderNodeMath'); q2.operation = 'SUBTRACT'; q2.name = 'SHIFT'; q2.inputs[1].default_value = 0; l.new(q.outputs[0], q2.inputs[0]); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = -.12, 0.; r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = 0, 1; l.new(q2.outputs[0], r.inputs['Value'])
        m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; l.new(r.outputs['Result'], m.inputs[0]); l.new(t[0].outputs[0], m.inputs[6]); l.new(t[1].outputs[0], m.inputs[7]); l.new(m.outputs[2], p.inputs['Base Color'])
    return K.mat(name, '#ffffff', rough, tex=f, **kw)
def leaves_(n, l, p):
    c = n.new('ShaderNodeTexCoord'); q = n.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = (.25, .25, 1); l.new(c.outputs['Object'], q.inputs[0]); w = n.new('ShaderNodeTexNoise'); w.noise_dimensions = '3D'; w.inputs['Scale'].default_value = 26; w.inputs['Detail'].default_value = 3; l.new(q.outputs[0], w.inputs[0]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .36, .56; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = lin('#a8946c'), lin('#eee4cb'); q.inputs['Scale'].default_value = (.02, .02, 1.); l.new(w.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
def leafarc(t, w, bend=1.25, n=60):
    """A page on its way over: t 0 lies on the right, 1 on the left; it bends as it goes. Returns x, z along it."""
    q = np.linspace(0, 1, n); base = math.pi * t; b = bend * math.sin(math.pi * t); a = base - b * (q - .15) * 1.1 if t < 1 else base + 0 * q; a = np.clip(a, 0, math.pi); d = w / (n - 1); x = np.r_[0, np.cumsum(np.cos((a[1:] + a[:-1]) / 2) * d)]; z = np.r_[0, np.cumsum(np.sin((a[1:] + a[:-1]) / 2) * d)]; return x, z
@stage
def tome(b, K):
    """A book as big as a house on the white plain. The wind lifts its cover, its pages turn like slow waves; written lines one can walk along; lines that fade until the paper is clean."""
    T = {'w': glowsky(K, MORN, .62, 62, 12)}; m = bread(K); xs = np.concatenate([-np.geomspace(170, 14, 90), np.linspace(-13.9, 13.9, 300), np.geomspace(14, 170, 90)]); ys = np.concatenate([-np.geomspace(110, 12.1, 50), np.linspace(-12, 14, 280), np.geomspace(14.1, 190, 110)]); X, Y = np.meshgrid(xs, ys); K.grid('gr', X, Y, LOAF(X, Y), m); T['sun'] = K.sun((.8, .5, -.5), 5., '#ffd3a0', .012); W, H_ = 7.4, 10.2; T['WH'] = W, H_
    le = K.mat('le', '#4a2a1c', .55, bump=(3.2, .5, .03), Coat_Weight=.25); go = K.mat('gt', '#d8ac58', .3, 1); T['pg'] = [K.empty('pg')]; e = T['pg'][0]; clean, ink = lines(2400, 3300, 20, seed=3); c2, i2 = lines(2400, 3300, 20, seed=8); T['pr'], T['pl'] = fade(K, 'pr', clean, ink), fade(K, 'pl', c2, i2); blank_ = K.mat('edge', '#e4d8bc', .9, tex=leaves_)
    def cover(par, s): K.box('cv', (W + .30, H_ + .5, .13), le, .05, loc=(s * (W + .30) / 2 + s * .10, 0, .065), par=par); [K.box('cg', q, go, .004, loc=(s * (W / 2 + .25) + l[0], l[1], l[2]), par=par) for z_ in (.133, -.003) for q, l in (((W - .9, .035, .006), (0, H_ / 2 - .35, z_)), ((W - .9, .035, .006), (0, -H_ / 2 + .35, z_)), ((.035, H_ - .70, .006), (-(W - .9) / 2, 0, z_)), ((.035, H_ - .70, .006), ((W - .9) / 2, 0, z_)))]
    T['back'] = K.empty('back', (0, 0, .10), par=e); cover(T['back'], 1); T['front'] = K.empty('front', (0, 0, .10), par=e); cover(T['front'], 1); K.box('spine', (.55, H_ + .5, .10), le, .04, loc=(0, 0, .06), par=e)
    # the block of pages on either side: its top curves down into the middle
    q = np.linspace(0, 1, 60); T['top'] = lambda t, h: h * (1 - np.exp(-q / .045)) + .02 + h * .05 * np.sin(math.pi * q)
    for k, s_, mt in (('R', 1, T['pr']), ('L', -1, T['pl'])):
        Yg, Xg = np.meshgrid(np.linspace(-H_ / 2, H_ / 2, 40), q, indexing='ij'); x = s_ * Xg * W; z = T['top'](0, 1.) [None] + 0 * x; T[k] = uvgrid(K, k, x if s_ > 0 else x[:, ::-1], Yg, z if s_ > 0 else z[:, ::-1], mt, par=e); T[k + 's'] = []
        for y in (-H_ / 2, H_ / 2): Zg, Xq = np.meshgrid(np.linspace(0, 1, 8), q, indexing='ij'); T[k + 's'].append(K.grid('sd', s_ * Xq * W, Xq * 0 + y, Zg * (T['top'](0, 1.)[None]), blank_, par=e))
        Yq, Zq = np.meshgrid(np.linspace(-H_ / 2, H_ / 2, 30), np.linspace(0, 1, 8)); T[k + 's'].append(K.grid('sd', Yq * 0 + s_ * W, Yq, Zq * T['top'](0, 1.)[-1], blank_, par=e))
    T['lv'] = []
    for i in range(5): Yg, Xg = np.meshgrid(np.linspace(-H_ / 2, H_ / 2, 30), np.linspace(0, W, 60), indexing='ij'); o = uvgrid(K, 'lv', Xg, Yg, Xg * 0, fade(K, f'lf{i}', *( (clean, ink) if i % 2 else (c2, i2))), par=e); T['lv'].append(o)
    T['press'] = [K.empty('pr')]; P_ = T['press'][0]; cz = 1.09
    coin = K.mat('co', '#c9a24a', .3, 1, bump=(30, .4, .01)); T['press'] += [K.lathe('coin', [(0, 0), (.30, 0), (.315, .012), (.315, .030), (.30, .040), (.27, .034), (0, .034)], coin, 120, loc=(1.95, -2.35, cz), par=P_)]; pc = [K.mat(f'pt{i}', c, .8, Sheen_Weight=.3) for i, c in enumerate(('#b5563c', '#c97a4a', '#6f7d43'))]
    for i in range(6): a = i / 6 * 6.283 + .2; u_, v_ = np.meshgrid(np.linspace(0, 1, 16), np.linspace(-1, 1, 10)); wd = .115 * np.sin(math.pi * u_ ** .8) ** .8; T['press'].append(K.grid('pe', 4.7 + (.05 + .34 * u_) * math.cos(a) - wd * v_ * math.sin(a), -.65 + (.05 + .34 * u_) * math.sin(a) + wd * v_ * math.cos(a), cz + .012 + .008 * np.sin(u_ * 5 + i) + .006 * v_ ** 2, pc[i % 2], par=P_))
    T['press'] += [K.lathe('pc', [(0, 0), (.07, .0), (.06, .03), (0, .04)], K.mat('pcc', '#d9b04a', .8, bump=(60, .6, .01)), 30, loc=(4.7, -.65, cz + .012), par=P_), tube(K, [(4.62, -.98, cz + .02), (4.45, -1.6, cz + .015), (4.52, -2.2, cz + .02)], .016, pc[2], par=P_, order=3)]
    ir = K.mat('ir', '#5a4a3c', .5, .9, bump=(40, .5, .008)); T['press'] += [tube(K, [(3.0 + .17 * math.cos(a), .95 + .17 * math.sin(a), cz + .035) for a in np.linspace(0, 6.283, 40, endpoint=False)], .035, ir, par=P_, cyc=True), tube(K, [(3.17, .95, cz + .035), (4.05, 1.02, cz + .035)], .034, ir, par=P_)] + [K.box('bi', (.075, .20, .05), ir, .01, loc=(3.80 + .16 * i, .88 + .013 * i, cz + .035), par=P_) for i in range(2)]
    return T
def seth(T, k, s, h, X0=None):  # the height of one block of pages
    W, H_ = T['WH']; q = np.linspace(0, 1, 60); z = T['top'](0, h) + .23; x = s * q * W; o = T[k]; Yg = np.repeat(np.linspace(-H_ / 2, H_ / 2, 40)[:, None], 60, 1); Xg, Zg = np.repeat(x[None], 40, 0), np.repeat(z[None], 40, 0)
    if s < 0: Xg, Zg = Xg[:, ::-1], Zg[:, ::-1]
    o.data.vertices.foreach_set('co', np.stack([Xg, Yg, Zg], -1).reshape(-1).astype(np.float32)); o.data.update()
    for i, sd in enumerate(T[k + 's']):
        if i < 2: Zq = .23 + np.linspace(0, 1, 8)[:, None] * (z - .23)[None]; Xq = np.repeat(x[None], 8, 0); Yq = Xq * 0 + (-H_ / 2, H_ / 2)[i]
        else: Yq = np.repeat(np.linspace(-H_ / 2, H_ / 2, 30)[None], 8, 0); Zq = .23 + np.linspace(0, 1, 8)[:, None] * (z[-1] - .23) + 0 * Yq; Xq = Yq * 0 + s * W
        sd.data.vertices.foreach_set('co', np.stack([Xq, Yq, Zq], -1).reshape(-1).astype(np.float32)); sd.data.update()
@moves
def mv_tome(T, K, k, u):
    W, H_ = T['WH']; sh = lambda o, v: setattr(o, 'hide_render', not v); t = u * k['secs']; aim(T, *k.get('sun', (15, 62, 5.2)), '#ffd3a0'); T['w'].node_tree.nodes['Background'].inputs[1].default_value = k.get('sky', .62); op = 'open' not in k; [sh(o, 'press' in k) for o in T['press']]; hl, hr = k.get('h', (.62, .78)); T['pg'][0].rotation_euler = (0, 0, k.get('rz', 0))
    if 'open' in k:  # the cover goes over, then the pages after it
        a = mix(*k['open'], ease(.02, .98, u)); T['front'].location = (0, 0, .10 + mix(1.52, 0, min(1, a / math.pi))); T['front'].rotation_euler = (0, -a, 0); hl, hr = 0., 1.34
    else: T['front'].location = (0, 0, .24); T['front'].rotation_euler = (0, -math.pi, 0)
    [sh(o, hl > .01) for o in (T['L'], *T['Ls'])]; seth(T, 'R', 1, hr); hl > .01 and seth(T, 'L', -1, hl)
    for i, o in enumerate(T['lv']):
        L = k.get('turn', ()); v = i < len(L); sh(o, v)
        if not v: continue
        p = min(1, max(0, L[i][0] + L[i][1] * u)); p = p * p * (3 - 2 * p); x, z = leafarc(p, W - .05, k.get('bend', 1.25)); z = z + .25 + mix(hr, hl, p) * (1 - np.exp(-np.linspace(0, 1, 60) / .045)) + .03 + .012 * i; Yg = np.linspace(-H_ / 2 + .04, H_ / 2 - .04, 30)[:, None]; rip = .10 * math.sin(math.pi * p) * np.sin(Yg * .9 + t * 2.2 + i) * np.linspace(0, 1, 60)[None] ** 2; o.data.vertices.foreach_set('co', np.stack([x[None] + 0 * Yg, Yg + 0 * x[None], z[None] + rip], -1).reshape(-1).astype(np.float32)); o.data.update()
    if 'curl' in k:  # the uppermost page on the left wants to close
        o = T['lv'][0]; sh(o, True); q = np.linspace(0, 1, 60); Xg, Yg = np.meshgrid(-q * (W - .04), np.linspace(-H_ / 2 + .03, H_ / 2 - .03, 30)); Z = np.repeat((T['top'](0, hl) + .275)[None], 30, 0); d = np.clip((-Xg - (W - 3.3)) + (-Yg - (H_ / 2 - 3.3)), 0, None) / math.sqrt(2); g = .30 + .70 * (.5 + .5 * math.sin(t * 1.7 - 1.2)); Z = Z + .17 * g * d ** 1.7; o.data.vertices.foreach_set('co', np.stack([Xg + .07 * g * d ** 1.8, Yg + .07 * g * d ** 1.8, Z], -1).reshape(-1).astype(np.float32)); o.data.update()
    s_ = mix(*k.get('fade', (0, 0)), u)
    for q in (T['pr'], T['pl']): q.node_tree.nodes['SHIFT'].inputs[1].default_value = s_ * 1.14 - .12 if 'fade' in k else -.2
V(3020, 'tome', ((-3.4, -13.5, .42), (2.6, 0, 1.35)), ((-2.4, -11.6, .60), (2.2, 0, 2.5)), (27, 27), 0, step=2, open=(.0, 1.75), secs=4.)                       # 3020 a closed book as big as a house on the white plain; the wind lifts its cover
V(3021, 'tome', ((1.2, -15.5, 4.2), (0, .3, .9)), ((.6, -13.2, 5.4), (0, .3, .9)), (28, 28), 0, step=2, turn=((-.25, 1.), (.0, 1.), (.30, .9), (.65, .7)))         # 3021 it lies wide open, the pages go over like slow waves
V(3022, 'tome', ((3.6, -4.3, 1.75), (3.2, .3, 1.02)), ((3.5, -2.9, 1.72), (3.2, 1.6, 1.02)), (30, 30), 8., focus=(3.3, -1.4, 1.05), press=1)                       # 3022 along its lines as along a road: a coin, a flower, a key, pressed between them
V(3023, 'tome', ((1.55, -3.35, 1.62), (1.98, -2.25, 1.08)), ((1.72, -3.05, 1.50), (1.98, -2.28, 1.08)), (34, 36), 4., focus=(1.95, -2.35, 1.1), press=1)           # 3023 the coin
V(3024, 'tome', ((-8.8, -9.6, 3.6), (-5.0, -3.0, 1.0)), ((-8.3, -8.8, 3.3), (-5.2, -3.2, 1.05)), (30, 32), 11, focus=(-6.2, -4.4, 1.), step=3, curl=1, sun=(10, 74, 4.6), sky=.40)   # 3024 the page on the left lies in shadow, its corner curls and cannot close
V(3025, 'tome', ((0, -5.4, 9.8), (0, -.25, .8)), ((0, -4.4, 9.2), (0, -.1, .8)), (24, 24), 0, step=2, turn=((-.15, 1.25),))                                              # 3025 from above: page after page, one at a time
V(3026, 'tome', ((3.7, -5.6, 3.2), (3.6, -.6, 1.)), ((3.7, -4.6, 3.6), (3.6, .2, 1.)), (28, 28), 0, step=3, fade=(0, 1.), secs=4.)                                      # 3026 the lines grow pale, line after line, until the paper is clean
V(3027, 'tome', ((2.6, -12.4, 1.1), (.9, 0, 1.5)), ((4.2, -11.2, 1.5), (.9, 0, 1.6)), (27, 28), 0, step=2, fade=(1., 1.), turn=((.18, .42), (.34, .40)), sun=(20, 150, 5.6), sky=.75)   # 3027 the clean book, open in the full light for everyone to read
V(3028, 'tome', ((-17, -33, 3.4), (0, 0, 3.)), ((-14, -28, 2.8), (0, 0, 3.4)), (34, 36), 0, step=2, open=(.2, 2.6), secs=4.)                                             # 3028 far away on the plain something flat and huge begins to open
# ---- the scale, as tall as a tower
@stage
def balance(b, K):
    """An ordinary market scale of brass, seen by somebody very small: it stands on the white plain like a tower. What people think is heavy, and what is."""
    T = {'w': glowsky(K, MORN, .62, 62, 12)}; m = bread(K); xs = np.concatenate([-np.geomspace(170, 12, 90), np.linspace(-11.9, 11.9, 300), np.geomspace(12, 170, 90)]); ys = np.concatenate([-np.geomspace(60, 14.1, 40), np.linspace(-14, 10, 300), np.geomspace(10.1, 190, 120)]); X, Y = np.meshgrid(xs, ys); K.grid('gr', X, Y, LOAF(X, Y), m); T['sun'] = K.sun((.8, .5, -.5), 5., '#ffd3a0', .012)
    br = K.mat('brass', '#c99f4e', .27, 1, bump=(5., .10, .02)); dk = K.mat('brd', '#8d6a2c', .42, 1, bump=(9., .25, .02)); Hh = 8.6; T['H'] = Hh; A = 4.1; T['A'] = A
    K.lathe('ft', [(0, 0), (1.75, 0), (1.78, .10), (1.70, .20), (1.30, .30), (.95, .42), (.60, .62), (.42, .95), (.34, 1.4), (.30, 1.5), (.36, 1.58), (.36, 1.72), (.27, 1.80), (.22, 3.2), (.21, 5.0), (.27, 5.08), (.27, 5.22), (.20, 5.30), (.165, 7.7), (.24, 7.8), (.30, 7.95), (.30, 8.10), (.20, 8.2), (0, 8.2)], br, 160)
    for s_ in (-1, 1): K.box('fk', (.10, .10, 1.1), br, .03, loc=(0, s_ * .22, 8.5)); K.lathe('fb', [(0, -.16), (.11, -.12), (.16, 0), (.11, .12), (0, .16)], br, 40, loc=(0, s_ * .22, 9.12))
    T['beam'] = K.empty('beam', (0, 0, Hh)); e = T['beam']; t = np.linspace(-1, 1, 121); a = np.linspace(0, 2 * math.pi, 28); TT, AA = np.meshgrid(t, a); R_ = .055 + .15 * (1 - np.abs(TT)) ** 1.3 + .05 * np.exp(-(TT / .05) ** 2); cz = .10 * (1 - np.abs(TT) ** 2); K.grid('bm', TT * A, R_ * .62 * np.cos(AA), cz + R_ * np.sin(AA), br, par=e); [K.lathe('eb', [(0, -.10), (.08, -.08), (.12, 0), (.08, .08), (0, .10)], br, 40, loc=(s_ * A, 0, 0), par=e) for s_ in (-1, 1)]
    K.lathe('ax', [(0, -.34), (.09, -.34), (.09, .34), (0, .34)], dk, 40, loc=(0, 0, .02), rot=(math.pi / 2, 0, 0), par=e); K.lathe('nd', [(0, 0), (.06, 0), (.035, 1.0), (0, 1.35)], br, 30, loc=(0, 0, .20), par=e)
    q = np.linspace(0, 2 * math.pi, 30, endpoint=False); link = K.D.curves.new('lk', 'CURVE'); link.dimensions = '3D'; link.bevel_depth = .020; link.bevel_resolution = 3; sp = link.splines.new('NURBS'); sp.points.add(11); [setattr(p, 'co', (.050 * math.cos(x), 0, .085 * math.sin(x), 1)) for p, x in zip(sp.points, np.linspace(0, 6.283, 12, endpoint=False))]; sp.use_cyclic_u = True; link.materials.append(dk); L_ = 5.8; T['L'] = L_; T['pan'] = []; Rp = 1.72
    for s_ in (-1, 1):
        P = K.empty('pan', (s_ * A, 0, Hh)); T['pan'].append(P); prof = [(0, -L_ - .32), (.7, -L_ - .27), (1.25, -L_ - .14), (Rp - .02, -L_ + .10), (Rp + .05, -L_ + .11), (Rp + .05, -L_ + .15), (Rp - .04, -L_ + .15), (1.22, -L_ - .10), (.68, -L_ - .23), (0, -L_ - .28)]; K.lathe('pn', prof, br, 180, par=P); K.lathe('hk', [(0, -.62), (.10, -.60), (.13, -.52), (.10, -.44), (.03, -.40), (.03, -.05), (0, 0)], br, 40, par=P)
        for j in range(3):
            g = math.radians(72 + 120 * j); p0, p1 = np.array((.09 * math.cos(g), .09 * math.sin(g), -.54)), np.array(((Rp + .01) * math.cos(g), (Rp + .01) * math.sin(g), -L_ + .15)); n = int(np.linalg.norm(p1 - p0) / .138); d = mathutils.Vector(p1 - p0).to_track_quat('Z', 'Y')
            for i in range(n + 1): o = K.add('l', link, loc=tuple(p0 + (p1 - p0) * i / n), par=P); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d @ mathutils.Quaternion((0, 0, 1), math.pi / 2 * (i % 2))
    # where a thing lies in a pan: height of the dish at a distance from its middle
    dish = T['dish'] = lambda r_: float(np.interp(r_, (0, .68, 1.22, Rp - .04), (-.28, -.23, -.10, .15))) - L_; T['on'] = {}
    def have(k, side, f): e_ = K.empty(k, (0, 0, 0), par=T['pan'][side]); old = set(K.D.objects); f(e_); T['on'][k] = (e_, [o for o in K.D.objects if o not in old])
    go = K.mat('gold', '#ecc062', .16, 1, bump=(6, .05, .01)); rg = [K.mat(f'rg{i}', c, .95, Sheen_Weight=.4, bump=(60, .6, .01)) for i, c in enumerate(('#8a2a25', '#d9b67a', '#27405a'))]
    def riches(e_):
        K.lathe('cup', [(0, 0), (.36, 0), (.38, .04), (.30, .08), (.10, .16), (.07, .34), (.12, .42), (.07, .50), (.10, .60), (.34, .74), (.47, .98), (.50, 1.28), (.475, 1.28), (.44, 1.0), (.31, .79), (0, .70)], go, 140, loc=(-.52, -.35, dish(.62)), par=e_)
        c = K.empty('cp', (.30, .36, dish(.9) + .37), par=e_); c.rotation_euler = (0, 0, .5); th = np.linspace(0, 5.2 * 2 * math.pi, 420); rr = .07 + .0078 * th; v = np.linspace(-.80, .80, 60); TH, VV = np.meshgrid(th, v); RR = .07 + .0078 * TH; sp_ = K.grid('rl', VV, RR * np.cos(TH), RR * np.sin(TH), rg[0], par=c); sp_.modifiers.new('t', 'SOLIDIFY').thickness = .030
        for i, x in enumerate((-.68, -.56, .56, .68)): K.lathe('bd', [(.327, -.035), (.332, -.035), (.332, .035), (.327, .035)], rg[1 + i % 2], 90, loc=(x, 0, 0), rot=(0, math.pi / 2, 0), par=c)
        for i in range(15): x = -.27 + .54 * i / 14; [tube(K, [(s_ * .80, x, -.2 + .08 * math.cos(i)), (s_ * .88, x * 1.05, -.23), (s_ * .93, x * 1.08, -.24)], .010, rg[1], par=c, res=2, order=3) for s_ in (-1, 1)]
        r = np.random.default_rng(4); [K.lathe('cn', [(0, 0), (.13, 0), (.135, .008), (.135, .022), (.13, .03), (0, .03)], go, 50, loc=(x, y, dish(math.hypot(x, y)) + .012), rot=(r.normal(0, .06), r.normal(0, .06) + .18 * (x > 0), 0), par=e_) for x, y in ((-.05, -.72), (.22, -.62), (.10, -.95), (.46, -.80), (-1.05, .25), (-.92, .52))]
    have('riches', 0, riches)
    sm = K.mat('seed', '#c98a2e', .45, bump=(60, .3, .004), Coat_Weight=.4)
    def seed(e_): T['seed'] = K.lathe('sd', [(.066 * math.sin(a), -.070 * math.cos(a)) for a in np.linspace(0, math.pi, 24)], sm, 48, par=e_)
    have('seed', 1, seed)
    bk = K.mat('tw', '#b48a5c', .85, bump=(9., .9, .03)); lf = K.mat('lf', '#557a34', .75)
    def twig(e_): z = dish(.4) + .10; P = [(-1.05, -.30, z + .16), (-.55, -.10, z + .02), (0, 0, z), (.5, .16, z + .02), (1.0, .22, z + .15)]; tube(K, P, .072, bk, par=e_); tube(K, [(.18, .06, z), (.42, -.14, z + .10), (.62, -.40, z + .16)], .040, bk, par=e_, order=3); [K.grid('lv', *(lambda u_, v_: (.62 + .10 * i + (u_ - .5) * .34 * math.cos(i * 1.7) - v_ * .10 * np.sin(math.pi * u_) * math.sin(i * 1.7), -.40 - .02 * i + (u_ - .5) * .34 * math.sin(i * 1.7) + v_ * .10 * np.sin(math.pi * u_) * math.cos(i * 1.7), z + .19 + .03 * np.sin(u_ * 3)))(*np.meshgrid(np.linspace(0, 1, 16), np.linspace(-1, 1, 6))), lf, par=e_) for i in range(3)]
    have('twig', 0, twig)
    rk = K.mat('rk', '#b8634a', .95, bump=(5., .9, .06))
    def hill(e_): x, y = np.meshgrid(np.linspace(-1.42, 1.42, 260), np.linspace(-.72, .72, 150)); r_ = np.hypot(x / 1.42, y / .72); n_ = noise(x * 2.2 + 3, y * 2.2, 5, 6, ridge=True); h = np.clip(1 - r_ ** 1.7, 0, 1) ** .8 * (.42 + .95 * n_) * (.75 + .5 * noise(x * 1.1 + 8, y * .6, 9, 3)); dz = np.interp(np.hypot(x, y), (0, .68, 1.22, Rp - .04), (-.28, -.23, -.10, .15)) - L_ + .012; K.grid('hl', x, y, np.where(r_ < 1, dz + h * 1.25, dz), rk, par=e_)
    have('hill', 1, hill)
    pap = K.mat('pe', '#e8dcc0', .9, bump=(12, .3, .01)); _, ink = lines(1200, 900, 14, seed=5); pin = pic(K, 'pin', ink, .9)
    def roll(e_, x, y, z, a, L, R, tilt=0.):
        c = K.empty('ro', (x, y, z), par=e_); c.rotation_euler = (0, tilt, a); th = np.linspace(0, 7 * math.pi, 200); v = np.linspace(-L / 2, L / 2, 6); TH, VV = np.meshgrid(th, v); RR = R * (.25 + .75 * TH / th[-1]); K.grid('sp', VV, RR * np.cos(TH), RR * np.sin(TH), pap, par=c).modifiers.new('t', 'SOLIDIFY').thickness = .006; a1 = np.linspace(-1.2, 1.4, 30); A_, V2 = np.meshgrid(a1, np.linspace(-L / 2 + .02, L / 2 - .02, 20)); R2 = R + .010 + .10 * np.clip(A_ - .6, 0, None) ** 2; uvgrid(K, 'fl', V2.T, -(R2 * np.cos(A_)).T * -1, (R2 * np.sin(A_)).T, pin, par=c).modifiers.new('t', 'SOLIDIFY').thickness = .004; K.lathe('bnd', [(R + .012, -.03), (R + .018, -.03), (R + .018, .03), (R + .012, .03)], rg[0], 60, rot=(0, math.pi / 2, 0), par=c)
    def scrolls(e_):
        r = np.random.default_rng(6); z0 = dish(.5)
        for lv in range(6):
            n = (6, 6, 5, 4, 3, 1)[lv]
            for i in range(n): w = 1.05 - .06 * lv; p_ = (i - (n - 1) / 2) * .40; q_ = lv % 2; roll(e_, *((r.normal(0, .06), p_) if q_ == 0 else (p_, r.normal(0, .06))), z0 + .20 + .345 * lv + (.22 if abs(p_) > .8 else .03), (0 if q_ == 0 else math.pi / 2) + r.normal(0, .06), 2.1 * w * (1.0 if abs(p_) < .7 else .82), .185)
    have('scrolls', 0, scrolls)
    say = 'أشهد أن لا إله إلا الله وأن محمدا عبده ورسوله'; W2, H2 = 1500, 900; yy, xx = np.mgrid[:H2, :W2]; im = Image.fromarray((np.array((250, 245, 230.)) * (.95 + .08 * noise(xx / 200., yy / 200., 4, 5))[..., None]).clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); f = ImageFont.truetype(os.path.join(D, 'assets', 'rasm', 'Amiri.ttf'), 150); w_ = say.split(); [d.text((W2 / 2, 300 + 260 * i), ' '.join(x), font=f, fill=(34, 26, 20), direction='rtl', anchor='mm') for i, x in enumerate((w_[:6], w_[6:]))]
    def card(e_): x, y = np.meshgrid(np.linspace(-.42, .42, 40), np.linspace(-.25, .25, 26)); T['card'] = uvgrid(K, 'card', x, y, .012 + .020 * (x / .42) ** 2 + .010 * (y / .25) ** 2, pic(K, 'cdp', np.array(im), .85), par=e_, loc=(0, 0, dish(0) + .01), rot=(0, 0, .10)); T['card'].modifiers.new('t', 'SOLIDIFY').thickness = .006
    have('card', 1, card)
    wa = K.mat('drop', '#ffffff', .0, Transmission_Weight=1., IOR=1.33); T['dr'] = [K.lathe('dr', [(0, -.115), (.060, -.100), (.098, -.050), (.106, .0), (.088, .055), (.050, .115), (.022, .170), (.008, .21), (0, .22)], wa, 60) for _ in range(2)]
    r = np.random.default_rng(9); T['fall'] = [(uvgrid(K, 'fp', *np.meshgrid(np.linspace(-.5, .5, 12), np.linspace(-.36, .36, 10)), .05 * np.sin(np.linspace(0, 3, 12))[None] * np.ones((10, 1)), pin), r.uniform(-6.5, 6.5), r.uniform(-5, 7), r.uniform(0, 9), r.uniform(0, 6.3), r.uniform(.7, 1.3)) for _ in range(46)]; T['dust'] = dust(K, '#ffe9cc', 1400, (-3.5, -3.5, 0), (3.5, 3.5, 1.), r=.012, power=.7); return T
@moves
def mv_balance(T, K, k, u):
    on = k.get('on', '').split(); [setattr(o, 'hide_render', q not in on) for q, (_, L) in T['on'].items() for o in L]; t = u * k['secs']; aim(T, *k.get('sun', (14, 60, 5.2)), '#ffd3a0'); T['w'].node_tree.nodes['Background'].inputs[1].default_value = k.get('sky', .62)
    a0, a1 = k.get('tip', (0, 0)); w0, w1 = k.get('at', (.2, .9)); p = min(1, max(0, (u - w0) / (w1 - w0))); a = a0 + (a1 - a0) * (1 - math.exp(-4.2 * p) * math.cos(7.5 * p)) if a0 != a1 else a0 + k.get('sway', 0) * math.sin(t * 1.7)  # it swings past its place and comes to rest
    if k.get('slow'): a = mix(a0, a1, ease(w0, w1, u))
    T['beam'].rotation_euler = (0, a, 0); T['a'] = a; [setattr(P, 'location', (s_ * T['A'] * math.cos(a), 0, T['H'] - s_ * T['A'] * math.sin(a))) for s_, P in zip((-1, 1), T['pan'])]  # a > 0: the right pan goes down
    if 'seed' in on: q = k.get('seed', (1, 1)); v = mix(*q, u); g = 3.6 - 1.6 * v; rr = 1.70 if v < .55 else mix(1.70, .0, ease(.55, 1, v)); T['seed'].location = (rr * math.cos(g), rr * math.sin(g), (T['dish'](rr) if v >= .55 else .15 - T['L']) + .07); T['seed'].rotation_euler = (v * 26, 0, g)
    for i, o in enumerate(T['dr']):
        o.hide_render = 'drops' not in k
        if 'drops' in k: f = max(0, u - (.30 + .16 * i)) * k['secs'] if k['drops'] else 0; z = T['H'] + .03 - 4.9 * f * f; o.location = (3.55 + .42 * i, 0, z - .24 + .012 * math.sin(t * 7 + i)); o.scale = (1, 1, 1 + .05 * math.sin(t * 9 + i * 2)); o.hide_render = z < T['pan'][1].location.z - T['L']
    for o, x, y, z, f, v in T['fall']: o.hide_render = 'fall' not in k; o.location = (x + .7 * math.sin(t * v + f), y + .5 * math.cos(t * v * .8 + f), max(.03, z + 1.2 - .75 * v * t) if z > 2. else .04); o.rotation_euler = (.5 * math.sin(t * v * 1.3 + f), .6 * math.cos(t * v + f), f + .4 * t) if o.location.z > .3 else (0, 0, f)
    T['dust'].hide_render = 'dust' not in k
    if 'dust' in k: g = max(0, u - k['dust']); T['dust'].location = (T['pan'][1].location.x, 0, .02); T['dust'].scale = (.6 + 1.3 * g ** .5,) * 2 + (.05 + 1.1 * g ** .6,)
V(3040, 'balance', ((-2.0, -9.4, .30), (0, 0, 5.3)), ((-1.2, -8.6, .45), (0, 0, 5.5)), (22, 22), 0, step=4, sway=.035, secs=4.)                             # 3040 a brass scale, tall as a tower, on the white plain, both pans empty
V(3041, 'balance', ((-6.5, -4.4, 4.3), (-4.1, 0, 3.20)), ((-5.8, -4.0, 4.2), (-4.1, 0, 3.22)), (32, 33), 8., focus=(-4.1, -.3, 3.2), on='riches')               # 3041 a golden cup and a rolled carpet on one pan: it does not move at all
V(3042, 'balance', ((-2.4, -9.2, .5), (-.2, 0, 5.2)), ((-1.8, -8.6, .6), (-.2, 0, 5.2)), (22, 22), 0, on='riches')                                                 # 3042 the whole scale with gold on it, still level
V(3043, 'balance', ((2.9, -3.3, 3.75), (4.0, -.7, 2.92)), ((3.3, -3.0, 3.70), (4.05, -.5, 2.86)), (38, 38), 5.6, focus=(3.8, -1.3, 2.95), step=1, on='seed riches', seed=(.05, 1.))   # 3043 one mustard seed runs along the edge of the pan and drops in
V(3044, 'balance', ((3.0, -8.9, .45), (.3, 0, 5.0)), ((2.4, -8.5, .45), (.3, 0, 5.0)), (22, 22), 0, step=1, on='seed riches', tip=(0, .30), at=(.12, .95), secs=4.)     # 3044 and the great arm begins to move
V(3045, 'balance', ((-6.1, -3.0, 4.3), (-4.1, 0, 2.95)), ((-5.6, -2.8, 4.1), (-4.1, 0, 2.93)), (34, 35), 5.6, focus=(-4.1, -.2, 2.95), on='twig hill')                  # 3045 a thin twig lies on one pan
V(3046, 'balance', ((-2.6, -9.0, .45), (0, 0, 5.1)), ((-2.0, -8.5, .45), (0, 0, 5.1)), (22, 22), 0, step=1, on='twig hill', tip=(.04, -.34), at=(.10, .95), secs=4.)     # 3046 a red mountain on the other, and it is the twig that goes down
V(3047, 'balance', ((3.0, -2.2, 8.75), (3.78, 0, 8.40)), ((3.2, -1.9, 8.70), (3.78, 0, 8.40)), (46, 48), 4., focus=(3.76, 0, 8.4), step=2, drops=0)                  # 3047 two drops hang from the arm of the scale, trembling
V(3048, 'balance', ((-1.2, -9.0, .4), (.6, 0, 5.0)), ((-.8, -8.6, .4), (.6, 0, 4.9)), (22, 22), 0, step=1, drops=1, tip=(0, .37), at=(.42, .98), secs=4., dust=.60)  # 3048 they fall into the pan, and the arm goes down like a drawbridge
V(3049, 'balance', ((6.9, -3.3, .7), (4.0, 0, 1.9)), ((6.4, -3.2, .6), (4.0, 0, 1.8)), (28, 28), 0, tip=(.37, .37))                                                 # 3049 the pan rests low, close to the ground
V(3050, 'balance', ((-6.8, -4.5, 4.2), (-4.1, 0, 3.75)), ((-6.2, -4.5, 4.3), (-4.1, 0, 3.8)), (30, 31), 8., focus=(-4.1, -.6, 3.7), on='scrolls card')                  # 3050 scroll upon scroll on one pan, a mountain of paper
V(3051, 'balance', ((3.2, -2.0, 4.15), (4.1, 0, 2.56)), ((3.6, -1.4, 3.95), (4.1, 0, 2.54)), (34, 36), 4., focus=(4.1, 0, 2.56), on='card')                          # 3051 a small card, alone on the other
V(3052, 'balance', ((4.06, -.80, 3.55), (4.11, .02, 2.54)), ((4.08, -.60, 3.40), (4.11, .02, 2.54)), (38, 40), 0, ex=.7, on='card')                                           # 3052 the sentence that is written on it
V(3053, 'balance', ((-.6, -9.3, .4), (0, 0, 5.2)), ((-.2, -8.7, .4), (0, 0, 5.2)), (22, 22), 0, step=1, on='scrolls card', tip=(-.10, .37), at=(.14, .96), secs=4.)     # 3053 the scrolls fly up, the card is heavier
V(3054, 'balance', ((6.6, -4.2, .6), (3.9, 0, 1.9)), ((6.0, -4.4, .6), (3.6, 0, 2.1)), (27, 27), 0, step=2, on='card scrolls', tip=(.37, .37), fall=1)                 # 3054 loose paper comes down over the plain like slow snow, the card stays where it is
# ---- ninety-nine scrolls, each as long as a road
@stage
def rolls(b, K):
    """Scrolls lie side by side on the white plain, unrolled like roads as far as the eye can see, black with writing."""
    T = {'w': glowsky(K, MORN, .62, 62, 12)}; m = bread(K); xs = np.concatenate([-np.geomspace(170, 8, 90), np.linspace(-7.9, 7.9, 200), np.geomspace(8, 170, 90)]); ys = np.concatenate([-np.geomspace(30, 6.1, 30), np.linspace(-6, 10, 200), np.geomspace(10.1, 190, 120)]); X, Y = np.meshgrid(xs, ys); K.grid('gr', X, Y, LOAF(X, Y), m); T['sun'] = K.sun((.8, .5, -.5), 5., '#ffd3a0', .012); w, pitch = 1.0, 1.55; T['wp'] = w, pitch
    _, ink = lines(1100, 2200, 26, seed=21, mx=.08, my=.0); im = K.image(ink, 'scr')
    def f(n, l, p):
        g = n.new('ShaderNodeNewGeometry'); q = n.new('ShaderNodeMapping'); q.inputs['Location'].default_value = (.5, 0, 0); q.inputs['Scale'].default_value = (1 / w, .5 / w, 1); s_ = n.new('ShaderNodeVectorMath'); l.new(g.outputs['Position'], q.inputs[0]); x = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], x.inputs[0]); a = n.new('ShaderNodeMath'); a.operation = 'ADD'; a.inputs[1].default_value = pitch * 60 + w / 2; l.new(x.outputs['X'], a.inputs[0]); md = n.new('ShaderNodeMath'); md.operation = 'MODULO'; md.inputs[1].default_value = pitch; l.new(a.outputs[0], md.inputs[0]); fl = n.new('ShaderNodeMath'); fl.operation = 'FLOOR'; dv = n.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = pitch; l.new(a.outputs[0], dv.inputs[0]); l.new(dv.outputs[0], fl.inputs[0]); mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = .73; l.new(fl.outputs[0], mu.inputs[0]); l.new(x.outputs['Y'], mu.inputs[2]); y2 = n.new('ShaderNodeMath'); y2.operation = 'MULTIPLY'; y2.inputs[1].default_value = .5 / w; l.new(mu.outputs[0], y2.inputs[0]); c = n.new('ShaderNodeCombineXYZ'); l.new(md.outputs[0], c.inputs[0]); l.new(y2.outputs[0], c.inputs[1]); t = n.new('ShaderNodeTexImage'); t.image = im; l.new(c.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Base Color'])
    pm = K.mat('sc', '#ffffff', .9, tex=f); far_off(pm, 45, 190, '#f7dfbf', .80); pe = K.mat('pe', '#e4d6b6', .9, bump=(12, .3, .01)); T['st'], T['rl'] = [], []; th = np.linspace(0, 8 * math.pi, 220)
    for i in range(-24, 25):
        x0 = i * pitch; u_, y = np.meshgrid(np.linspace(-w / 2, w / 2, 14), np.concatenate([np.linspace(0, 12, 60), np.geomspace(12.2, 186, 70)])); r = np.random.default_rng(i + 60); e = K.empty('se', (x0, 0, 0)); Z = .030 + .035 * (np.abs(u_) / (w / 2)) ** 4 + .020 * np.sin(y * 1.1 + i) * np.sin(y * .37 + i * 2) + LOAF(x0 + u_, y + 0.); st = K.grid('st', u_, y, Z, pm, par=e); st.modifiers.new('t', 'SOLIDIFY').thickness = .006; T['st'].append((i, e, st)); c = K.empty('rc', (x0, 0, 0)); v = np.linspace(-w / 2, w / 2, 6); TH, VV = np.meshgrid(th, v); RR = .24 * (.22 + .78 * TH / th[-1]); K.grid('ro', VV, RR * np.cos(TH), RR * np.sin(TH), pe, par=c).modifiers.new('t', 'SOLIDIFY').thickness = .007; T['rl'].append((i, c, r.uniform(0, 1), r.uniform(.8, 1.2)))
    return T
@moves
def mv_rolls(T, K, k, u):
    aim(T, *k.get('sun', (14, 60, 5.2)), '#ffd3a0'); T['w'].node_tree.nodes['Background'].inputs[1].default_value = k.get('sky', .62); t = u * k['secs']; gap = k.get('gap', 0)
    for (i, e, st), (_, c, r0, v) in zip(T['st'], T['rl']):
        if 'come' in k: q_ = 1 - (1 - max(0, min(1, (u - .035 * abs(i) - .05 * r0 * (i != 0)) * 1.15))) ** 2; y = mix(*k['come'], q_) + (0 if i == 0 else 1.5 + 2.2 * r0); y = min(y, 170)
        else: y = -7. + r0 * 1.0
        x0 = i * T['wp'][1] + (math.copysign(gap, i) if gap and i else 0); hid = bool(gap) and i == 0; st.hide_render = hid; [setattr(o, 'hide_render', hid) for o in c.children]
        e.location = (x0, y, LOAF(x0, y) - 0. if False else 0); e.scale = (1, (186 - y) / 186., 1); c.location = (x0, y, .24 + float(LOAF(np.array([x0]), np.array([y]))[0])); c.rotation_euler = (-y / .24, 0, 0)
V(3060, 'rolls', ((-.2, -4.4, 1.05), (.2, 9, .2)), ((.0, 2.6, .80), (.2, 16, .4)), (27, 27), 0)                                                             # 3060 low along one of them, and its end never comes
V(3061, 'rolls', ((0, -4.0, 5.2), (0, 12, 0)), ((0, -5.0, 13.), (0, 13, 0)), (24, 24), 0, secs=4.)                                                               # 3061 from high: they cover the plain to the horizon
V(3062, 'rolls', ((-.4, -5.6, .55), (0, 12, .7)), ((-.4, -5.4, .60), (0, 12, .6)), (27, 27), 0, step=2, come=(30, -3.), secs=4.)                                  # 3062 from the horizon a long roll of paper comes, then another beside it, then many
V(3063, 'rolls', ((-1.5, -1.9, .42), (.3, 2.4, .02)), ((-1.35, -1.4, .38), (.3, 2.8, .02)), (34, 34), 5.6, focus=(-.3, .6, .05))                                # 3063 near: line under line, no end of it
V(3064, 'rolls', ((0, -5.2, 2.3), (0, 2.0, 0)), ((0, -4.4, 1.9), (0, 2.6, 0)), (27, 27), 0, gap=1.1)                                                              # 3064 an empty strip of white ground between them
# ---- the bridge
@stage
def span(b, K):
    """Night. A deep valley with a dull red glow far down in it, and one narrow dark bridge over it. Iron hooks at its sides; a post on the right, a post on the left."""
    T = {'w': sky(K, ((-1, '#0a0607'), (-.02, '#5a3a34'), (.06, '#3a3a52'), (.22, '#27304e'), (.6, '#141b30'), (1, '#0a0e1c')), 1.5)}; r = np.random.default_rng(3); S_ = T['S'] = 64.; rk = tile(K, 'rk', 'rock_face_03', 7., '#8a7f7c', .8, 1.5, sat=.3); tp = tile(K, 'tp', 'rocky_terrain_02', 4.5, '#77706c', .85, 1.4, sat=.2)
    ex = lambda x, sd: 1.6 * (noise(x * .16 + sd, x * 0 + sd * 2., 5, 5) - .5) * np.clip(np.abs(x) / 3 - .3, 0, 1)
    for sd, y0, dr in ((0, 0., -1), (40, S_, 1)):  # the two edges: the ground on top, the wall below it
        X, Y = np.meshgrid(np.concatenate([-np.geomspace(160, 9.1, 60), np.linspace(-9, 9, 240), np.geomspace(9.1, 160, 60)]), np.concatenate([np.linspace(0, 8, 160), np.geomspace(8.1, 170, 60)])); K.grid('top', X, y0 + ex(X, sd) + dr * Y, (.5 * (noise(X * .35 + sd, Y * .35, 7, 6) - .45) + .10 * noise(X * 3, Y * 3, 9, 4)) * np.clip((np.abs(X) - .4) / 2.4, .08, 1) * np.clip(Y / .8, 0, 1) - .02 + (5. * np.clip((Y - 20) / 120, 0, 1) * noise(X * .04 + sd, Y * .04, 5, 5)), tp)
        X, Z = np.meshgrid(np.concatenate([-np.geomspace(160, 20.2, 70), np.linspace(-20, 20, 300), np.geomspace(20.2, 160, 70)]), np.concatenate([np.linspace(0, 1, 40) ** 1.5 * 6, np.linspace(6.2, 62, 200)])); d_ = 5.5 * noise(X * .10 + sd, Z * .06, 11, 6, ridge=True) * np.clip(Z / 9, 0, 1) + .06 * Z; K.grid('wl', X, y0 + ex(X, sd) - dr * 0 + dr * -d_ * 0 + -dr * (d_ - .0) * 1., -Z - .02, rk)
    def coal(n, l, p):
        c = n.new('ShaderNodeTexCoord'); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = .055; q.inputs['Detail'].default_value = 9; q.inputs['Roughness'].default_value = .62; l.new(c.outputs['Object'], q.inputs[0]); q.name = 'COAL'; q.noise_dimensions = '4D'; e_ = n.new('ShaderNodeValToRGB'); E = e_.color_ramp.elements; E[0].position, E[0].color = .47, lin('#120302'); E[1].position, E[1].color = .72, lin('#ff5a10'); E.new(.56).color = lin('#7a1204'); l.new(q.outputs['Fac'], e_.inputs[0]); l.new(e_.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 5.
    T['coal'] = K.mat('coal', '#0a0403', 1, tex=coal); X, Y = np.meshgrid(np.linspace(-160, 160, 60), np.linspace(-14, S_ + 14, 30)); K.grid('fire', X, Y, X * 0 - 60, T['coal'])
    st = tile(K, 'st', 'rock_boulder_dry', 1.9, '#8d8a90', .16, 1.1, coat=.9, sat=.2); L_ = T['Z'] = lambda y: .55 * np.sin(np.pi * np.clip(y / S_, 0, 1)) ** .8 * 0 - 1.1 * np.sin(np.pi * np.clip(y / S_, 0, 1)) + .02
    y, a = np.meshgrid(np.concatenate([np.linspace(-1.2, 14, 500), np.linspace(14.1, S_ + 1.2, 260)]), np.linspace(0, 2 * math.pi, 56)); hw = .52 + .10 * (noise(y * .5, y * 0 + 3, 4, 4) - .5) * 2; cx = .26 * np.sin(y * .11) * np.sin(np.pi * np.clip(y / S_, 0, 1)); ca, sa = np.cos(a), np.sin(a); xx = np.sign(ca) * np.abs(ca) ** .45 * hw; zz = np.where(sa > 0, .10 * np.abs(sa) ** .5, -.55 * np.abs(sa) ** .8 * (1 + .5 * noise(y * .9, a * 2, 8, 4))); n_ = .035 * (noise(xx * 5 + 3, y * 5, 6, 5) - .5) + .10 * (noise(xx * 1.3, y * 1.3, 8, 3) - .5) * (sa < .2); K.grid('br', xx + cx + n_ * ca, y, zz + n_ + L_(y) - .10, st)
    ir = K.mat('ir', '#6b6560', .36, 1, bump=(38, .6, .01)); T['hook'] = []
    def hook(x, y0, z, s_, rz):
        e = K.empty('hk', (x, y0, z)); e.rotation_euler = (0, 0, rz); e.scale = (s_,) * 3; P = [(0, 0, .62, 1), (.0, 0, .34, 1), (.0, 0, .10, 1), (.05, 0, -.12, 1), (.22, 0, -.24, .95), (.42, 0, -.14, .8), (.48, 0, .08, .5), (.45, 0, .22, .10)]; tube(K, P, .034, ir, par=e, order=4); [tube(K, [(q[0], 0, q[2], .9), (q[0] + .10 * d_, .0, q[2] + .10, .05)], .014, ir, par=e, order=2) for q, d_ in ((P[3], -1), (P[4], .4), (P[5], 1))]
        for i in range(14): o = K.D.curves.new('ch', 'CURVE'); tube(K, [(.045 * math.cos(t), 0, .075 * math.sin(t)) for t in np.linspace(0, 6.283, 12, endpoint=False)], .013, ir, par=e, cyc=True, res=3, loc=(0, 0, .70 + .118 * i), rot=(0, 0, math.pi / 2 * (i % 2)))
        T['hook'].append(e); return e
    for x, y0, z, s_, rz in ((.84, 3.4, .42, .9, 2.8), (-.88, 5.6, .40, 1., .3), (.88, 8.6, .30, 1.1, 3.3), (-.84, 11.8, .25, 1., 0.), (.92, 16., .1, 1.2, 3.), (-.92, 22., 0., 1.2, .2)):
        hook(x, y0, z, s_, rz); sgn = 1 if x > 0 else -1; tube(K, [(x, y0, z + 2.32 * s_), (x - sgn * .06, y0, z + 2.44 * s_), (x - sgn * .30, y0, z + 2.3 * s_), (x - sgn * .52, y0, z + 1.4 * s_), (x - sgn * .60, y0, float(L_(y0)) - .25)], .035, ir, order=3)
    wd = tile(K, 'wd', 'wood_table_worn', .7, '#6a5646', .8, 1.5, sat=.5); rp = K.mat('rp', '#a08a66', .95, bump=(160, .6, .003))
    for s_ in (-1, 1): K.lathe('po', [(0, -.4), (.105, -.4), (.10, .2), (.085, 1.26), (.075, 1.31), (0, 1.33)], wd, 40, loc=(s_ * .92, -.75, 0), rot=(.02 * s_, .03 * s_, 0)); K.lathe('pg', [(.012, -.06), (.016, -.05), (.016, .05), (.012, .06)], ir, 20, loc=(s_ * .92, -.87, 1.13), rot=(math.pi / 2, 0, 0))
    ir = K.mat('ik', '#b3a493', .34, 1, bump=(60, .5, .004)); k_ = T['key'] = K.empty('key', (.92, -.93, 1.12)); tube(K, [(0, 0, 0), (.004, 0, -.10), (0, 0, -.21)], .0035, rp, par=k_, order=3); tube(K, [(.036 * math.cos(t), 0, -.245 + .036 * math.sin(t)) for t in np.linspace(0, 6.283, 24, endpoint=False)], .0085, ir, par=k_, cyc=True); tube(K, [(0, 0, -.28), (0, 0, -.46)], .0085, ir, par=k_); [K.box('bt', (.046, .010, .016), ir, .002, loc=(.026, 0, -.415 - .026 * i), par=k_) for i in range(2)]
    c = T['band'] = K.empty('band', (-.92, -.93, 1.12)); tw = [K.mat('t1', '#c8452f', .95, bump=(300, .5, .001)), K.mat('t2', '#e9dcc0', .95, bump=(300, .5, .001))]; tube(K, [(0, 0, 0), (.003, 0, -.05), (0, 0, -.10)], .0025, rp, par=c, order=3); t = np.linspace(0, 2 * math.pi, 220, endpoint=False)
    for j in (0, 1): f_ = t * 17 + j * math.pi; R_ = .046 + .0052 * np.cos(f_); tube(K, [(q * math.cos(a_), .0052 * math.sin(f2), -.150 + q * 1.12 * math.sin(a_)) for q, a_, f2 in zip(R_, t, f_)], .0050, tw[j], par=c, cyc=True, res=4)
    T['moon'] = K.sun((-.45, -.62, -.55), 1.1, '#9fb6e6', .03); T['fl'] = K.sun((-.25, .35, -.9), 0, '#dfe8ff', .01); T['fg'] = spot(K, (-1.5, -4.6, 2.6), (0, -.6, .9), 0, '#ffb070', 40, .8, .2)
    bm = K.mat('bolt', '#cfdcff', 1, emit=26.); P = [np.array((-9., S_ + 60, 74.))]
    while P[-1][2] > 1: P.append(P[-1] + (r.normal(.5, 2.6), 0, -r.uniform(2.2, 5.)))
    T['bolt'] = [tube(K, [tuple(q) for q in P], .11, bm, order=99, name='bolt')]
    for j in (4, 8, 12):
        Q = [P[min(j, len(P) - 2)]]
        for _ in range(6): Q.append(Q[-1] + (r.normal(2.2 * (-1) ** j, 1.6), 0, -r.uniform(1.6, 3.4)))
        T['bolt'].append(tube(K, [tuple(q) for q in Q], .07, bm, order=99, name='bolt'))
    T['dust'] = dust(K, '#b9b2aa', 900, (-1.6, -4, -.6), (1.6, 34, 1.6), r=.010, power=.25); T['ember'] = dust(K, '#ff8a3a', 420, (-22, 2, -40), (22, S_ - 4, 3), seed=4, r=.045, power=16.)
    X, Y = np.meshgrid(np.linspace(-160, 160, 2), np.linspace(0, 1, 2)); T['glow'] = [K.area((x, S_ / 2, -26), (x, S_ / 2, 0), 60, 26000, '#ff5a1c', 40) for x in (-34, 34)]; [setattr(o, 'visible_camera', False) for o in T['glow']]; [setattr(o, 'visible_glossy', False) for o in T['glow']]; T['dawn'] = K.area((0, S_ + 26, 9), (0, S_, 0), 26, 0, '#dfe6ee', 8); return T
@moves
def mv_span(T, K, k, u):
    t = u * k['secs']; f = 0.
    for a, p in k.get('flash', ()): f = max(f, p * (math.exp(-max(0, t - a) * 11) if t >= a else 0), .75 * p * (math.exp(-max(0, t - a - .16) * 9) if t >= a + .16 else 0))
    T['fl'].data.energy = 3.4 * f; [setattr(o, 'hide_render', f < .22) for o in T['bolt']]; T['w'].node_tree.nodes['Background'].inputs[1].default_value = 1.5 + 3.4 * f + k.get('dawn', 0) * 2; T['fg'].data.energy = k.get('near', 0); T['dawn'].data.energy = 1500 * k.get('dawn', 0); T['coal'].node_tree.nodes['COAL'].inputs['W'].default_value = .05 * t
    for i, e in enumerate(T['hook']): e.rotation_euler[1] = .05 * math.sin(t * 1.3 + i * 1.7)
    for q, e in ((0, T['key']), (1, T['band'])): e.rotation_euler = (.10 * math.sin(t * 1.5 + q), 0, 1.0 * math.sin(t * .9 + q * 2) + (.3, -.4)[q])
    T['dust'].hide_render = 'wind' not in k; T['dust'].location = (0, k.get('wind', 0) * t - 6, 0); T['ember'].location = (.4 * math.sin(t * .5), 0, .8 * t)
V(3080, 'span', ((-.5, -4.2, 2.3), (0, 16, -2.6)), ((-.2, -3.0, 2.0), (0, 18, -2.2)), (24, 24), 0, ex=.5, step=1, flash=((1.1, 1.),), secs=4.)                       # 3080 one narrow dark bridge over a valley with a red glow; lightning shows how far it goes
V(3081, 'span', ((.05, 1.6, .55), (.05, 3.6, -.15)), ((.05, 2.3, .50), (.05, 4.3, -.18)), (30, 30), 4., focus=(.05, 3.0, 0), step=2, near=0, flash=((.9, .8),))      # 3081 its surface: wet black stone
V(3082, 'span', ((-.35, 1.75, .62), (.62, 3.4, .52)), ((-.15, 2.1, .56), (.62, 3.4, .46)), (34, 36), 4., focus=(.64, 3.4, .4), step=2, flash=((1.6, .7),))        # 3082 an iron hook hangs at its side
V(3083, 'span', ((0, .5, .72), (.05, 9, -.35)), ((.05, 34., .30), (.05, 46, -.55)), (24, 24), 0, step=1, wind=30, flash=((.2, 1.),))                             # 3083 across it like the wind
V(3084, 'span', ((0, 3., .95), (.05, 12, -.35)), ((.0, 10., .85), (.05, 20, -.5)), (26, 26), 0, step=1, bob=1)                                               # 3084 across it at a run
V(3085, 'span', ((0, 6., .16), (.02, 7.4, -.10)), ((.02, 6.5, .14), (.04, 7.9, -.12)), (28, 28), 2.8, focus=(0, 6.9, -.05), step=1, crawl=1)                       # 3085 close to the stone, slowly, on hands
V(3086, 'span', ((0, -4.0, 1.18), (0, 2, .72)), ((0, -3.2, 1.15), (0, 2, .72)), (27, 27), 0, near=1500, step=2)                                            # 3086 the start of the bridge: a post on the right, a post on the left
V(3087, 'span', ((1.12, -1.75, .92), (.93, -.93, .84)), ((1.05, -1.62, .90), (.93, -.93, .84)), (44, 46), 2.8, focus=(.92, -.93, .80), near=2300, step=2)           # 3087 an old key hangs on the one
V(3088, 'span', ((-1.10, -1.62, 1.04), (-.92, -.93, .97)), ((-1.03, -1.50, 1.02), (-.92, -.93, .97)), (46, 48), 2.8, focus=(-.92, -.93, .97), near=1100, step=2)     # 3088 on the other two threads, twisted into one bracelet
V(3089, 'span', ((-34, 31, 4.6), (0, 32, 5.)), ((-28, 31, 4.), (0, 32, 5.)), (22, 22), 0, step=3)                                                            # 3089 the whole bridge from the side, tiny under a huge dark sky
V(3090, 'span', ((0, 47, .75), (0, 66, .9)), ((0, 53, .85), (0, 70, 1.4)), (28, 28), 0, step=2, dawn=.6)                                                        # 3090 the far end of it, a first grey light
# ---- the far side: black burnt ground, a grey plain, a tree far away
@stage
def ashes(b, K):
    """Black burnt ground, still smoking, up to a sharp edge; beyond it an empty grey plain, and far away one green tree with a thread of water at its foot."""
    import lands
    T = {'w': sky(K, ((-1, '#8d8378'), (-.01, '#e9d9c0'), (.05, '#d9cdbf'), (.25, '#a2a9b5'), (1, '#66758c')), .85)}; hz = (30, 210, '#e3d5c0', .80); T['sun'] = K.sun((.75, .25, -.42), 4.2, '#ffe0b0', .015); r = np.random.default_rng(5)
    E_ = lambda x: .8 * np.sin(x * .55 + 1) + 1.3 * (noise(np.asarray(x) * .5, np.asarray(x) * 0 + 2., 6, 5) - .5)  # the edge
    f = lambda X, Y: .10 * (noise(X * .3, Y * .3, 5, 5) - .5) + .03 * (noise(X * 2.2, Y * 2.2, 8, 5) - .5)
    def two(n, l, p):  # black before the edge, grey behind it, both of the same dust
        c = n.new('ShaderNodeTexCoord'); t = [n.new('ShaderNodeTexNoise') for _ in range(2)]; q = None
        for x, sc, st, di in zip(t, (3., 40.), (.8, .5), (.05, .006)): x.inputs['Scale'].default_value = sc; x.inputs['Detail'].default_value = 8; l.new(c.outputs['Object'], x.inputs[0]); w = n.new('ShaderNodeBump'); w.inputs['Strength'].default_value = st; w.inputs['Distance'].default_value = di; l.new(x.outputs['Fac'], w.inputs['Height']); q and l.new(q.outputs[0], w.inputs['Normal']); q = w
        l.new(q.outputs[0], p.inputs['Normal']); a = n.new('ShaderNodeAttribute'); a.attribute_name = 'burnt'; dk = n.new('ShaderNodeValToRGB'); dk.color_ramp.elements[0].color, dk.color_ramp.elements[1].color = lin('#0d0b0a'), lin('#3a3431'); dk.color_ramp.elements[0].position, dk.color_ramp.elements[1].position = .35, .75; l.new(t[0].outputs['Fac'], dk.inputs[0]); lt = n.new('ShaderNodeValToRGB'); lt.color_ramp.elements[0].color, lt.color_ramp.elements[1].color = lin('#968c7e'), lin('#c2b7a5'); l.new(t[0].outputs['Fac'], lt.inputs[0]); m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; l.new(a.outputs['Fac'], m.inputs[0]); l.new(lt.outputs[0], m.inputs[6]); l.new(dk.outputs[0], m.inputs[7]); l.new(m.outputs[2], p.inputs['Base Color'])
    gm = K.mat('gm', '#888888', .95, tex=two); far_off(gm, *hz)
    steps = trail([(-.25, -6), (.15, -3.6), (-.10, -1.9)], .55, .10, seed=3, dp=.030, j=.05); after = trail([(.05, .15), (-.2, 1.6), (.1, 3.4), (0, 6.)], .50, .10, seed=4, dp=.026, j=.05)
    def land(name, xs, ys, st, fall=False):
        X, Y = np.meshgrid(xs, ys); Z = f(X, Y); Z = bare(Z, xs, ys, st) if len(xs) > 400 else Z
        if fall: g = lambda x, y, a, b_, d_: d_ * np.exp(-((X - x) / a) ** 4 - ((Y - y) / b_) ** 4); Z -= g(-.02, -.95, .23, .62, .050) + g(-.36, -.42, .07, .22, .028) + g(.32, -.36, .07, .24, .028) + g(-.10, -1.72, .10, .28, .034) + g(.13, -1.70, .10, .28, .030); Z += .022 * np.exp(-((np.hypot((X + .02) / .33, (Y + .95) / .78) - 1) / .10) ** 2)
        o = K.grid(name, X, Y, Z, gm); d = np.clip((E_(X) + 7.2 - Y) / .30 + .5 + .8 * (noise(X * 6, Y * 6, 3, 4) - .5), 0, 1); q = o.data.attributes.new('burnt', 'FLOAT', 'POINT'); q.data.foreach_set('value', d.reshape(-1).astype(np.float32)); return o
    xs, ys = np.arange(-2.4, 2.4, .0075), np.arange(-4.6, 4.4, .0075); land('near', xs, ys, steps + after, True)
    for a, b_ in ((np.concatenate([-np.geomspace(150, 2.41, 130)]), np.linspace(-4.6, 4.4, 200)), (np.geomspace(xs[-1], 150, 130), np.linspace(-4.6, 4.4, 200)), (np.concatenate([-np.geomspace(150, 2.41, 130), np.linspace(-2.4, 2.4, 60), np.geomspace(2.41, 150, 130)]), np.concatenate([np.linspace(ys[-1], 14, 240), np.geomspace(14.1, 230, 130)])), (np.concatenate([-np.geomspace(150, 2.41, 100), np.linspace(-2.4, 2.4, 40), np.geomspace(2.41, 150, 100)]), np.linspace(-40, -4.6, 90))): land('fa', a, b_, ())
    sm = K.mat('smoke', '#8f8a86', 1); T['smoke'] = dust(K, '#cfc6ba', 1500, (-9, -4, .02), (9, 6.8, 1.3), r=.008, power=.35); coal = K.mat('cl', '#1a1614', .9, bump=(20, .9, .02)); st = prop(K, 'namaqualand_boulder_04').copy(); st.materials.clear(); st.materials.append(coal)
    for i in range(160):
        x, y = r.uniform(-9, 9), r.uniform(-4, 6.6)
        if y > E_(x) + 7 or (abs(x) < .6 and y < 4.6): continue
        o = K.add('ck', st, loc=(x, y, float(f(np.array([x]), np.array([y]))[0]) + .01), rot=tuple(r.uniform(0, 6, 3))); o.scale = (r.uniform(.03, .20) / .5,) * 3
    bark = K.mat('bark', '#5d4c3b', .95, bump=(9, .8, .03)); leaf = K.mat('leaf', '#5f8038', .55, Subsurface_Weight=.0, haze=hz); fl = K.mat('flo', '#f7f0e6', .7, haze=hz); T['t1'] = K.add('t1', lands.tree(K, 't1', 35, bark, leaf, h=2.1, r0=.21, spread=1.05, leaves=42000, size=.065, blob=(1.05, 1.05, .62)), loc=(1.2, 74, 0)); T['t1'].scale = (1.7,) * 3
    wa = K.mat('wa', '#5f7f8c', .04, Coat_Weight=.6); y, v = np.meshgrid(np.linspace(0, 1, 90), np.linspace(-1, 1, 8)); T['wat'] = K.grid('wat', 1.2 - 12 * y + 3 * np.sin(y * 7) + v * (.55 + .3 * np.sin(y * 9)), 71.5 - 9 * y + 2 * np.sin(y * 4), y * 0 + .10, wa); return T
@moves
def mv_ashes(T, K, k, u): t = u * k['secs']; T['smoke'].location = (.25 * t, .1 * t, .10 * t); T['smoke'].hide_render = True; p = k.get('tree', (1.2, 74, 1.7)); T['t1'].location = (p[0], p[1], 0); T['t1'].scale = (p[2],) * 3; aim(T, *k.get('sun', (26, -66, 4.2)), '#ffe0b0')
V(3100, 'ashes', ((-.2, -4.3, 1.15), (0, 2.6, .2)), ((-.1, -3.2, 1.05), (0, 4., .35)), (30, 30), 0, step=4)                                              # 3100 black burnt ground; one trail in the ash
V(3101, 'ashes', ((.55, -3.0, .95), (-.02, -1.0, -.02)), ((.42, -2.6, .85), (0, -.8, -.02)), (34, 35), 5.6, focus=(0, -1., 0), step=6)                         # 3101 steps, the mark of a fall, steps again
V(3102, 'ashes', ((-.3, 1.6, 1.35), (.4, 40, 1.6)), ((-.1, 3.6, 1.45), (.6, 40, 1.9)), (30, 32), 0, step=4)                                                  # 3102 beyond the edge a grey plain, and far away one green tree
# ---- a tree, near: its shade and its water; then another one, white with flowers; of the third one branch only
@stage
def shade(b, K):
    import lands
    T = {'w': sky(K, ((-1, '#9c9285'), (-.01, '#f0dfc2'), (.06, '#e3d6c4'), (.3, '#a9bad0'), (1, '#6585b0')), .9)}; hz = (30, 210, '#ead9c0', .80); T['sun'] = K.sun((.5, .35, -.75), 4.6, '#ffe6bd', .012); r = np.random.default_rng(6); gm = tile(K, 'gm', 'sandy_gravel', 2.0, '#b9ad9a', .95, 1., sat=.35); far_off(gm, *hz); pool = lambda X, Y: np.hypot((X - 1.15) / 1.25, (Y + .55) / .72) + .16 * (noise(X * 1.6, Y * 1.6, 4, 4) - .5)
    X, Y = np.meshgrid(np.concatenate([-np.geomspace(150, 6.05, 110), np.linspace(-6, 6, 460), np.geomspace(6.05, 150, 110)]), np.concatenate([-np.geomspace(40, 7.05, 40), np.linspace(-7, 6, 480), np.geomspace(6.05, 220, 140)])); d = pool(X, Y); Z = .10 * (noise(X * .4, Y * .4, 5, 5) - .5) * np.clip(d - .9, 0, 1) + .03 * (noise(X * 3, Y * 3, 8, 4) - .5) - .20 * np.clip(1.12 - d, 0, 1) ** .7; K.grid('gr', X, Y, Z, gm)
    w = K.mat('wa', '#33504f', .015, Transmission_Weight=.55, IOR=1.33, bump=(3.4, .10, .006)); u_, v = np.meshgrid(np.linspace(0, 2 * math.pi, 120), np.linspace(0, 1, 20)); K.grid('wat', 1.15 + 1.45 * v * np.cos(u_), -.55 + .95 * v * np.sin(u_), u_ * 0 - .055, w)
    bark = K.mat('bark', '#6a5645', .95, bump=(7, .9, .04)); leaf = K.mat('leaf', '#6b8f3a', .5); lf2 = K.mat('leaf2', '#7fa04a', .5); T['t'] = K.add('t', lands.tree(K, 't', 35, bark, leaf, h=2.1, r0=.21, spread=1.05, leaves=90000, size=.045, blob=(1.05, 1.05, .62)), loc=(-.55, 1.1, 0)); T['t'].scale = (1.25,) * 3
    fm = K.mat('flo', '#fbf3ea', .6, Subsurface_Weight=.2, Subsurface_Scale=.01); ce = K.mat('ce', '#e4b64a', .7); me = K.D.meshes.new('fl'); V_, F_, M_ = [], [], []
    for i in range(5):
        a = i * 1.2566; q, p_ = np.meshgrid(np.linspace(0, 1, 7), np.linspace(-1, 1, 5)); wd = .42 * np.sin(math.pi * np.clip(q * .92 + .06, 0, 1)) ** .7; x, y, z = q, wd * p_, .30 * q ** 1.6 - .10 * p_ ** 2 * q; n0 = len(V_); V_ += [(x_ * math.cos(a) - y_ * math.sin(a), x_ * math.sin(a) + y_ * math.cos(a), z_) for x_, y_, z_ in zip(x.ravel(), y.ravel(), z.ravel())]; F_ += [(n0 + j * 7 + k_, n0 + j * 7 + k_ + 1, n0 + (j + 1) * 7 + k_ + 1, n0 + (j + 1) * 7 + k_) for j in range(4) for k_ in range(6)]
    M_ = [0] * len(F_); n0 = len(V_)
    for i in range(9): a, q = i * 2.4, .07 * math.sqrt(i); c = (q * math.cos(a), q * math.sin(a), .22); V_ += [(c[0] + .03, c[1], c[2]), (c[0], c[1] + .03, c[2]), (c[0] - .03, c[1], c[2]), (c[0], c[1] - .03, c[2]), (c[0], c[1], c[2] + .05), (q * .3 * math.cos(a), q * .3 * math.sin(a), 0)]; m_ = n0 + 6 * i; F_ += [(m_, m_ + 1, m_ + 4), (m_ + 1, m_ + 2, m_ + 4), (m_ + 2, m_ + 3, m_ + 4), (m_ + 3, m_, m_ + 4), (m_ + 1, m_, m_ + 5), (m_ + 3, m_ + 2, m_ + 5)]; M_ += [1] * 6
    me.from_pydata(V_, [], F_); me.materials.append(fm); me.materials.append(ce); me.polygons.foreach_set('material_index', M_); me.shade_smooth(); T['fl'] = me
    lm = K.D.meshes.new('lf'); q, p_ = np.meshgrid(np.linspace(0, 1, 10), np.linspace(-1, 1, 5)); wd = .24 * np.sin(math.pi * q ** .85) ** .9; lm.from_pydata([tuple(map(float, c)) for c in zip(q.ravel(), (wd * p_).ravel(), (-.16 * q ** 2 + .10 * np.abs(p_) * wd * 2).ravel())], [], [(j * 10 + k_, j * 10 + k_ + 1, (j + 1) * 10 + k_ + 1, (j + 1) * 10 + k_) for j in range(4) for k_ in range(9)]); lm.materials.append(lf2); lm.shade_smooth()
    def bough(k, org, d0, L, flowers, seed, fruit=0):
        rr = np.random.default_rng(seed); e = K.empty(k, org); T[k] = [e]
        def run(p, d, L, th, n):
            P = [np.array(p, float)]; d = np.array(d, float); d /= np.linalg.norm(d)
            for _ in range(9): d = d + rr.normal(0, .10, 3) + (0, 0, -.012); d /= np.linalg.norm(d); P.append(P[-1] + d * L / 9)
            T[k].append(tube(K, [(*q_, 1 - .6 * i / 9) for i, q_ in enumerate(P)], th, bark, par=e, order=3))
            for j in range(2, 10):
                for _ in range(3 if n < 2 else 1):
                    fl_ = rr.random() < flowers; o = K.add('b', me if fl_ else lm, loc=tuple(P[j] + rr.normal(0, .012, 3)), par=e); o.rotation_euler = tuple(rr.uniform(-1.1, 1.1, 2)) + (rr.uniform(0, 6.3),); o.scale = (rr.uniform(.030, .044) if fl_ else rr.uniform(.07, .12),) * 3; T[k].append(o)
            if n: [run(P[j], d * .8 + rr.normal(0, .62, 3), L * rr.uniform(.40, .62), th * .55, n - 1) for j in (3, 4, 6, 7, 9)]
        run((0, 0, 0), d0, L, .022, 2)
    bough('white', (-2.05, 2.5, 1.62), (1, -.05, .16), 2.6, .72, 4); bough('last', (2.0, 2.3, 2.62), (-1, .05, -.22), 2.5, .30, 9)
    T['pet'] = [(K.grid('pt', *(lambda q, v: (q * .030, v * .016 * np.sin(math.pi * np.clip(q * .9 + .08, 0, 1)), .010 * q ** 2))(*np.meshgrid(np.linspace(0, 1, 8), np.linspace(-1, 1, 5))), fm), r.uniform(-1.4, 1.4), r.uniform(.6, 3.4), r.uniform(.6, 2.6), r.uniform(0, 6.3), r.uniform(.6, 1.3)) for _ in range(60)]
    for x, y, s_ in ((-.35, -.9, .42), (2.55, -.2, .36), (.35, .35, .30), (2.2, -1.35, .28), (-2.4, .3, .5)): rough(K, (x, y, -.08), (s_, s_ * .8, s_ * .55), (0, 0, x * 3), int(abs(y) * 10) % 4)
    gs = [K.mat(f'gs{i}', c, .7) for i, c in enumerate(('#6f8f3c', '#87a24c', '#5a7a30'))]
    for i in range(320):
        a, q = r.uniform(0, 6.283), r.uniform(1.02, 1.5); x, y = 1.15 + 1.32 * q * math.cos(a), -.55 + .80 * q * math.sin(a); L_ = r.uniform(.05, .17); tube(K, [(x, y, -.02), (x + .3 * L_ * math.cos(a * 7), y + .3 * L_ * math.sin(a * 7), .6 * L_), (x + .8 * L_ * math.cos(a * 7), y + .8 * L_ * math.sin(a * 7), L_)], .0028, gs[i % 3], res=1, order=3)
    return T
@moves
def mv_shade(T, K, k, u):
    t = u * k['secs']; on = k.get('on', 'tree'); S = lambda L, v: [setattr(o, 'hide_render', not v) for o in L if o.data]; S([T['t']], on == 'tree'); S(T['white'], on == 'white'); S(T['last'], on == 'last'); aim(T, *k.get('sun', (42, -125, 4.6)), '#ffe6bd')
    for q in ('white', 'last'): T[q][0].rotation_euler = (.012 * math.sin(t * 1.3), .018 * math.sin(t * 1.7 + 1), .02 * math.sin(t * 1.1))
    for o, x, y, z, f, v in T['pet']: o.hide_render = 'petals' not in k; o.location = (x - 1.6 + .85 * v * t, y - .25 * t * v, z + .4 - .22 * t * v + .06 * math.sin(3 * t + f)); o.rotation_euler = (f + 2.1 * t * v, 1.6 * math.sin(2 * t + f), f)
V(3110, 'shade', ((-.6, -6.6, 1.15), (.1, .6, 1.65)), ((-.3, -5.6, 1.10), (.1, .6, 1.65)), (28, 28), 0, step=6)                                              # 3110 the tree is near: its shade on the ground, its water
V(3111, 'shade', ((.3, -2.6, .75), (1.0, -.4, .0)), ((.55, -2.3, .60), (1.05, -.3, .0)), (32, 33), 5.6, focus=(1.0, -.8, 0), step=6)                             # 3111 the water under it
V(3112, 'shade', ((-.7, -.2, 1.55), (-.35, 2.4, 1.92)), ((-.4, .2, 1.60), (-.25, 2.4, 1.92)), (40, 42), 2.8, focus=(-.3, 2.35, 1.9), step=3, on='white')       # 3112 a second tree, white with flowers: one branch of it
V(3113, 'shade', ((-.25, .7, 1.70), (-.15, 2.4, 1.86)), ((-.10, .9, 1.74), (-.10, 2.4, 1.86)), (46, 50), 2., focus=(-.15, 2.3, 1.88), step=2, on='white', petals=1)     # 3113 its flowers from near, petals go by
V(3114, 'shade', ((.35, -.1, 1.30), (.35, 2.3, 2.05)), ((.30, .3, 1.32), (.30, 2.3, 2.08)), (38, 40), 2.8, focus=(.4, 2.2, 2.), step=3, on='last', petals=1)       # 3114 of the third tree only a branch
def timber(K, name, col, dark, grain=(1.2, 26., 26.), rough=.75, dist=.004, **kw):
    """Old wood: long grain along x, a few dark lines."""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); q = n.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = grain; l.new(c.outputs['Object'], q.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.; t.inputs['Detail'].default_value = 9; t.inputs['Distortion'].default_value = .6; l.new(q.outputs[0], t.inputs[0]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .34, .60; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = lin(dark), lin(col); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = dist; l.new(t.outputs['Fac'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return K.mat(name, col, rough, tex=f, **kw)
# ---- small still things
@stage
def ram(b, K):
    """A bare strip of pale ground in the morning mist, and on it, alone, a ram, black and white. Later the strip is empty."""
    T = {'w': glowsky(K, ((-1, '#d5bfa4'), (-.01, '#ffe0b4'), (.08, '#ecc9a4'), (.30, '#a5aabd'), (1, '#54709f')), .62, 40, 12)}; m = bread(K, hz=(9, 60, '#f3d6b0', .90)); X, Y = np.meshgrid(np.concatenate([-np.geomspace(120, 5.05, 80), np.linspace(-5, 5, 360), np.geomspace(5.05, 120, 80)]), np.concatenate([-np.geomspace(20, 5.05, 30), np.linspace(-5, 5, 360), np.geomspace(5.05, 140, 90)])); K.grid('gr', X, Y, LOAF(X, Y), m); T['sun'] = K.sun((.6, -.5, -.42), 3.4, '#ffe2b8', .03); r = np.random.default_rng(2)
    wh = K.mat('wh', '#f1e9da', .95, bump=(90, .8, .006), Sheen_Weight=.5); bk = K.mat('bk', '#191513', .80, bump=(120, .7, .003), Sheen_Weight=.3); ho = K.mat('ho', '#8c7352', .55, bump=(26, .5, .004)); ey = K.mat('ey', '#c58a2c', .08, Coat_Weight=1.); pu = K.mat('pu', '#080605', .1, Coat_Weight=1.); nz_ = K.mat('nz', '#4a3a34', .5); T['ram'] = e = K.empty('ram', (0, 0, 0)); T['obj'] = []
    A = lambda o: (T['obj'].append(o), o)[1]; import bmesh; bl = K.D.meshes.new('curl'); q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=2, radius=1); q.to_mesh(bl); q.free(); bl.shade_smooth(); wb, bb = bl.copy(), bl.copy(); wb.materials.append(wh); bb.materials.append(bk)
    def egg(c, s_, mat, rot=(0, 0, 0), par=None, sub=4): me = K.D.meshes.new('egg'); q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=sub, radius=1); q.to_mesh(me); q.free(); me.shade_smooth(); me.materials.append(mat); o = A(K.add('egg', me, loc=c, rot=rot, par=par or e)); o.scale = s_; return o
    # body: along x, the head at +x; the fleece is thousands of small curls
    for c, s_, n_ in (((0, 0, .72), (.50, .235, .255), 2300), ((-.30, 0, .72), (.25, .225, .245), 700), ((.36, 0, .78), (.23, .19, .24), 800), ((.52, 0, .93), (.16, .135, .20), 520)):
        egg(c, s_, wh); d = r.normal(0, 1, (n_, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; P = np.array(c) + d * np.array(s_) * r.uniform(.97, 1.05, n_)[:, None]
        for p_ in P: o = A(K.add('cu', wb, loc=tuple(p_), rot=tuple(r.uniform(0, 6, 3)), par=e)); q_ = r.uniform(.017, .034); o.scale = (q_, q_ * r.uniform(.6, 1), q_ * .8)
    h = T['head'] = K.empty('head', (.60, 0, 1.06), par=e); prof = [(0, -.02), (.052, -.012), (.074, .035), (.082, .09), (.078, .15), (.062, .215), (.052, .265), (.046, .30), (.028, .325), (0, .332)]; o = A(K.lathe('fc', prof, bk, 60, loc=(.02, 0, .035), rot=(0, 2.10, 0), par=h)); o.scale = (1.0, .84, 1); egg((-.01, 0, .02), (.095, .078, .098), bk, par=h)
    for _ in range(150): d = r.normal(0, 1, 3); d /= np.linalg.norm(d); d[2] = abs(d[2]); o = A(K.add('cu', wb, loc=(-.035 + .085 * d[0], .075 * d[1], .045 + .085 * d[2]), par=h)); o.scale = (r.uniform(.014, .026),) * 3
    for s_ in (-1, 1):
        o = A(K.lathe('ear', [(0, 0), (.018, .015), (.027, .055), (.020, .10), (0, .135)], bk, 24, loc=(-.03, s_ * .078, .005), rot=(-s_ * 1.85, .25, 0), par=h)); o.scale = (.55, 1, 1); egg((.112, s_ * .054, .012), (.019, .013, .017), ey, par=h, sub=4); egg((.118, s_ * .0640, .013), (.012, .0045, .0060), pu, par=h, sub=3); egg((.262, s_ * .020, -.132), (.010, .007, .007), pu, par=h, sub=2)
        t = np.linspace(0, 1, 46); a = -.6 + t * 6.1; R_ = .155 * (1 - .52 * t); P = [(-.035 - R_[i] * math.cos(a[i]) * .92 + .055, s_ * (.050 + .125 * t[i] ** .9 + .03 * math.sin(3 * t[i])), .055 + R_[i] * math.sin(a[i]) * .92 + .035, (1 - t[i]) ** .75 * (1 + .10 * math.sin(i * 2.1)) + .06) for i in range(46)]; A(tube(K, P, .040, ho, par=h, order=3, res=8))
    for x, y in ((-.34, -.115), (-.34, .115), (.32, -.105), (.32, .105)): back = x < 0; P = [(x, y, .60, 1.9), (x + (.02 if back else 0), y, .46, 1.35), (x - (.045 if back else 0), y, .32, .92), (x - (.02 if back else 0), y, .15, .78), (x, y, .055, .95)]; A(tube(K, P, .036, bk, par=e, order=3)); A(K.lathe('hf', [(0, 0), (.040, 0), (.034, .05), (.028, .07), (0, .07)], ho, 24, loc=(x + .008, y, 0), par=e))
    A(tube(K, [(-.52, 0, .80, 1), (-.60, 0, .72, 1.1), (-.61, 0, .58, .9), (-.59, 0, .50, .3)], .035, wh, par=e, order=3)); T['breath'] = dust(K, '#ffffff', 260, (-.5, -.5, -.5), (.5, .5, .5), r=.02, power=.5); return T
@moves
def mv_ram(T, K, k, u):
    t = u * k['secs']; [setattr(o, 'hide_render', 'gone' in k) for o in T['obj']]; T['ram'].rotation_euler = (0, 0, k.get('rz', -1.25)); T['head'].rotation_euler = (.04 * math.sin(t * .9), .05 * math.sin(t * .7) - .06, mix(*k.get('look', (-.30, -.12)), ease(.2, .8, u))); T['breath'].hide_render = True; aim(T, *k.get('sun', (15, 118, 4.8)), '#ffd3a0')
V(3120, 'ram', ((-.5, -6.2, 1.0), (0, 0, .95)), ((-.3, -5.2, 1.0), (0, 0, .95)), (34, 36), 0, step=3)                                                        # 3120 alone on a bare strip of ground, in the mist: a ram, black and white
V(3121, 'ram', ((.35, -2.5, 1.10), (.18, -.5, 1.02)), ((.30, -2.2, 1.10), (.19, -.5, 1.03)), (44, 47), 4., focus=(.2, -.6, 1.05), step=3)                         # 3121 it looks straight at us
V(3122, 'ram', ((-.5, -6.2, 1.0), (0, 0, .95)), ((-.5, -6.4, 1.1), (0, 0, 1.0)), (34, 34), 0, gone=1)                                                            # 3122 the strip is empty
# ---- a bowl of water that waits
@stage
def bowl(b, K):
    """Red dawn over an endless dry plain. One clay bowl of water stands on the ground, and the whole sky lies in it."""
    T = {'w': glowsky(K, ((-1, '#3a2622'), (-.01, '#ff9a5a'), (.05, '#f0744a'), (.20, '#a8556a'), (.45, '#4d4a7c'), (1, '#1c2450')), .80, 20, 3, '#ffc27a', 9.)}; hz = (14, 150, '#e88a5c', .78); gm = tile(K, 'gm', 'mud_cracked_dry_03', 1.5, '#b88a68', .95, 1.3, sat=.8); far_off(gm, *hz); X, Y = np.meshgrid(np.concatenate([-np.geomspace(150, 3.02, 110), np.linspace(-3, 3, 260), np.geomspace(3.02, 150, 110)]), np.concatenate([-np.geomspace(20, 3.02, 30), np.linspace(-3, 3, 260), np.geomspace(3.02, 220, 140)])); d = np.hypot(X, Y); K.grid('gr', X, Y, (.05 * (noise(X * .5, Y * .5, 5, 5) - .5) + .8 * np.clip((d - 60) / 120, 0, 1) * noise(X * .03, Y * .03, 6, 4)) * np.clip(d / .8 - .3, 0, 1), gm); T['sun'] = K.sun((.8, .5, -.3), 2.4, '#ff9f62', .03)
    c = clay(K, 'cl', '#b5673f', .55); K.lathe('bo', [(0, 0), (.075, 0), (.080, .010), (.105, .030), (.152, .070), (.178, .115), (.182, .125), (.176, .130), (.168, .120), (.140, .074), (.095, .038), (0, .022)], c, 180, loc=(0, 0, .004)); r_, a = np.meshgrid(np.linspace(0, 1, 70), np.linspace(0, 2 * math.pi, 160)); T['ra'] = r_, a; T['wat'] = K.grid('wat', .1605 * r_ * np.cos(a), .1605 * r_ * np.sin(a), r_ * 0 + .110, K.mat('wt', '#1d120f', .0, Coat_Weight=1.)); st = prop(K, 'namaqualand_boulder_04'); r = np.random.default_rng(4)
    for i in range(90): x, y = r.uniform(-2.6, 2.6), r.uniform(-1.6, 3.); o = K.add('pb', st, loc=(x, y, .0), rot=tuple(r.uniform(0, 6, 3))); o.scale = (r.uniform(.01, .045) / max(st['size'][:2]),) * 3; o.hide_render = math.hypot(x, y) < .32
    return T
@moves
def mv_bowl(T, K, k, u):
    t = u * k['secs']; r_, a = T['ra']; z = r_ * 0
    for t0, A in k.get('rip', ()):
        q = t - t0
        if q > 0: z = z + A * math.exp(-1.5 * q) * np.cos(52 * r_ - 26 * q) * np.exp(-1.4 * r_) * np.clip(6 * q - r_ + .3, 0, 1) + A * 1.6 * math.exp(-7 * q) * math.cos(17 * q) * np.exp(-(r_ / .20) ** 2)
    T['wat'].data.vertices.foreach_set('co', np.stack([.1605 * r_ * np.cos(a), .1605 * r_ * np.sin(a), .110 + z], -1).reshape(-1).astype(np.float32)); T['wat'].data.update(); T['wat'].data.shade_smooth(); aim(T, *k.get('sun', (6, 20, 2.4)), '#ff9f62'); T['w'].node_tree.nodes['Background'].inputs[1].default_value = k.get('sky', .80)
V(3130, 'bowl', ((-.4, -3.4, 1.25), (0, .4, .35)), ((-.2, -1.9, .72), (0, .1, .16)), (30, 32), 0, secs=4.)                                                 # 3130 dawn over a dry plain, one clay bowl of water on it, perfectly still
V(3131, 'bowl', ((-.12, -.92, .50), (0, .02, .09)), ((-.06, -.72, .42), (0, .02, .09)), (38, 40), 4., focus=(0, -.10, .12))                                    # 3131 the whole red sky lies in it
V(3132, 'bowl', ((.10, -.70, .40), (0, .02, .10)), ((.06, -.62, .37), (0, .02, .10)), (42, 44), 4., focus=(0, -.08, .11), step=1, rip=((.5, .0016), (1.7, .0020)))   # 3132 it trembles: rings run over it
V(3133, 'bowl', ((0, -.58, .34), (0, .01, .11)), ((0, -.55, .33), (0, .01, .11)), (44, 44), 4., focus=(0, -.05, .11), step=1, rip=((.8, .0060),))                  # 3133 it leaps once, and goes flat
V(3134, 'bowl', ((-1.5, -4.2, .26), (0, .6, .55)), ((-1.1, -3.9, .26), (0, .6, .55)), (28, 28), 0)                                                             # 3134 the bowl, small, under the whole sky
# ---- a jar that nobody opens
@stage
def sealed(b, K):
    """A small clay jar, sealed, on a shelf of palm wood in a clay room. The light of many days and nights goes over it."""
    T = {}; K.world('#6a5a4c', .55); m = wall(K, 'clay_plaster', 1.9, '#d0a982', y=.42, rough=.95, bump=1.1); ground(K, 'brown_mud_dry', 2., '#a98c6c', .95); wd = timber(K, 'wd', '#b88c5e', '#7a5738', (3., 34., 34.), .8, .002); K.box('sh', (1.5, .30, .045), wd, .008, loc=(0, .26, 1.18)); [K.lathe('pg', [(0, 0), (.022, 0), (.020, .30), (0, .30)], wd, 24, loc=(s_ * .52, .12, 1.10), rot=(-math.pi / 2, 0, 0)) for s_ in (-1, 1)]; cl = clay(K, 'cl', '#a65a38', .6); z = 1.2045
    K.lathe('jar', [(0, 0), (.050, 0), (.054, .006), (.078, .040), (.090, .085), (.084, .130), (.060, .165), (.044, .180), (.042, .200), (.052, .212), (.050, .218), (0, .218)], cl, 160, loc=(0, .25, z)); li = K.mat('li', '#d9cbac', .95, bump=(260, .6, .0015)); q, a = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 2 * math.pi, 180)); R_ = np.interp(q, (0, .55, .72, 1), (0, .053, .050, .066)); zz = np.interp(q, (0, .50, .60, .75, 1), (.226, .223, .214, .196, .166)); fo = np.clip((q - .6) / .4, 0, 1); K.grid('cp', (R_ + .007 * fo * np.sin(a * 13)) * np.cos(a), .25 + (R_ + .007 * fo * np.sin(a * 13)) * np.sin(a), z + zz + .006 * fo * np.sin(a * 7 + 1), li).modifiers.new('t', 'SOLIDIFY').thickness = .0018
    rp = K.mat('rp', '#7c5f3c', .95, bump=(200, .7, .002)); [tube(K, [(.0535 * math.cos(t), .25 + .0535 * math.sin(t), z + .196 + .0042 * i) for t in np.linspace(0, 6.283, 40, endpoint=False)], .0024, rp, cyc=True) for i in (-1, 0, 1)]; tube(K, [(-.01, .196, z + .196), (-.03, .180, z + .178), (-.036, .176, z + .140), (-.030, .172, z + .110)], .0024, rp, order=3); wx = K.mat('wx', '#7a1f1a', .35, Coat_Weight=.5); K.lathe('se', [(0, 0), (.0155, 0), (.0165, .003), (.013, .006), (.009, .0045), (0, .0045)], wx, 60, loc=(0, .1925, z + .196), rot=(math.pi / 2, 0, 0))
    K.lathe('cup', [(0, 0), (.028, 0), (.036, .03), (.040, .062), (.037, .062), (.032, .03), (0, .008)], clay(K, 'c2', '#c08a5c', .6), 90, loc=(-.42, .22, z)); T['src'] = K.empty('src', (0, -.2, 1.3)); T['L'] = K.area((0, -2, 2.4), (0, .3, 1.3), .5, 0); T['sun'] = K.sun((.8, .5, -.3), 0, '#ffd9a4', .012); shd = K.mat('shade', '#000000', 1); T['win'] = window(K, (-2.2, -1.8, 2.5), (.02, .3, 1.28), shd, .62, .95, 1, 0 + 3, .30, .03); T['fill'] = K.area((1.2, -2.0, 1.9), (0, .3, 1.3), 1.8, 5, '#b9c4d8'); return T
@moves
def mv_sealed(T, K, k, u):
    n = k.get('days', 0); x = (u * n) % 1. if n else k.get('hour', .38); day_ = x < .62; h = x / .62 if day_ else (x - .62) / .38; az = mix(-1.05, 1.05, h); p = np.array((2.7 * math.sin(az), -1.9 - .7 * math.cos(az), 1.55 + 1.25 * math.sin(math.pi * h))); d = np.array((.02, .3, 1.28)) - p; T['sun'].location = tuple(p); q = mathutils.Vector(d).to_track_quat('-Z', 'Y').to_euler(); T['sun'].rotation_euler = q; T['win'].location = tuple(p + d * .30); T['win'].rotation_euler = q; T['sun'].data.energy = (6.5 if day_ else 1.5) * math.sin(math.pi * min(1, max(0, h))) ** .6; w = 1 - abs(2 * h - 1); c0, c1 = lin('#ff9f5a')[:3], lin('#ffe6c4')[:3]; T['sun'].data.color = [a_ + (b_ - a_) * w for a_, b_ in zip(c0, c1)] if day_ else lin('#9db8ee')[:3]; T['fill'].data.energy = 34 + (50 * w if day_ else 0); T['fill'].data.color = lin('#d9d6cc' if day_ else '#8fa6d8')[:3]
V(3140, 'sealed', ((.16, -1.15, 1.52), (0, .25, 1.30)), ((.08, -.95, 1.46), (0, .25, 1.30)), (40, 42), 4., focus=(0, .2, 1.3), hour=.22, ex=.4)                        # 3140 a small clay jar on a shelf, sealed
V(3141, 'sealed', ((-.10, -.95, 1.42), (0, .25, 1.30)), ((-.02, -.70, 1.40), (0, .25, 1.31)), (40, 42), 4., focus=(0, .2, 1.3), step=2, days=3, secs=4., ex=.5)             # 3141 day and night go over it, years of them; nobody opens it
V(3142, 'sealed', ((.05, -.36, 1.48), (0, .20, 1.40)), ((.0, -.30, 1.46), (0, .20, 1.40)), (44, 46), 2.8, focus=(0, .19, 1.40), hour=.80, ex=1.1)                        # 3142 its seal by night, unbroken
# ---- what stands far apart on the white plain
@stage
def signs(b, K):
    """On the white plain, far apart: a ring of cold ash; a staff; a cradle, empty; the hull of a huge wooden ship, dry."""
    T = {'w': glowsky(K, MORN, .62, 62, 12)}; m = bread(K); xs = np.concatenate([-np.geomspace(170, 9, 90), np.linspace(-8.9, 8.9, 420), np.geomspace(9, 170, 90)]); ys = np.concatenate([-np.geomspace(60, 6.1, 40), np.linspace(-6, 9, 360), np.geomspace(9.1, 190, 120)]); X, Y = np.meshgrid(xs, ys); K.grid('gr', X, Y, LOAF(X, Y), m); T['sun'] = K.sun((.8, .5, -.5), 5., '#ffd3a0', .012); r = np.random.default_rng(3); part = lambda k, f: (lambda old: (f(), T.__setitem__(k, [o for o in K.D.objects if o not in old])))(set(K.D.objects))
    ash = K.mat('ash', '#8f8881', 1, bump=(14, .9, .02)); ch = K.mat('ch', '#16120f', .95, bump=(18, 1., .02))
    def fire():
        q, a = np.meshgrid(np.linspace(0, 1, 90), np.linspace(0, 2 * math.pi, 320)); R0 = 1.75 * (1 + .09 * (noise(np.cos(a) * 2 + 5, np.sin(a) * 2 + 5, 4, 4) - .5) * 2); x, y = q * R0 * np.cos(a), q * R0 * np.sin(a); z = (.075 * np.exp(-((q - .74) / .17) ** 2) + .012) * (.35 + 1.3 * noise(x * 4, y * 4, 6, 6)) * np.clip((1 - q) / .30, 0, 1) ** 1.3 - .014 * q ** 6 - .002; K.grid('as', x, y, z, ash)
        for i in range(24): a_, q_ = r.uniform(0, 6.283), r.uniform(.60, .95); L_ = r.uniform(.18, .55); c = (1.7 * q_ * math.cos(a_), 1.7 * q_ * math.sin(a_)); d = a_ + r.normal(0, .7); tube(K, [(c[0] - L_ / 2 * math.cos(d), c[1] - L_ / 2 * math.sin(d), r.uniform(.03, .10)), (c[0] + r.normal(0, .02), c[1] + r.normal(0, .02), .10 + r.uniform(0, .05)), (c[0] + L_ / 2 * math.cos(d), c[1] + L_ / 2 * math.sin(d), r.uniform(.02, .16))], r.uniform(.014, .034), ch, order=2, res=3)
    part('fire', fire); wd = timber(K, 'wd', '#b98f60', '#7d5937', (2., 60., 60.), dist=.002)
    def staff(): tube(K, [(-.86, -.20, .035, .9), (-.5, -.10, .030, .85), (0, .02, .026, .9), (.45, .12, .030, 1.), (.78, .18, .040, 1.15), (.92, .24, .050, 1.3)], .021, wd, order=4); [K.lathe('kn', [(0, -.016), (.012, -.012), (.016, 0), (.012, .012), (0, .016)], wd, 20, loc=(x, y, .05), rot=(.4, 1.3, 0)) for x, y in ((-.3, -.05), (.30, .09))]
    part('staff', staff); w2 = timber(K, 'w2', '#c79c69', '#8d6740', (3., 40., 40.), dist=.0015); wo = K.mat('wo', '#efe5d0', .95, bump=(120, .8, .004), Sheen_Weight=.4)
    def cradle():
        for s_ in (-1, 1):
            K.box('sd', (.80, .018, .22), w2, .005, loc=(0, s_ * .21, .27), rot=(s_ * -.16, 0, 0)); K.flat('en', [[(-.17, 0), (.17, 0), (.225, .26), (.12, .33 + .06 * (s_ > 0)), (0, .36 + .10 * (s_ > 0)), (-.12, .33 + .06 * (s_ > 0)), (-.225, .26)]], .020, .004, w2, loc=(s_ * .41, 0, .15), rot=(math.pi / 2, 0, math.pi / 2)); t = np.linspace(-.40, .40, 15); tube(K, [(s_ * .33, x, .026 + .55 * x ** 2) for x in t], .020, w2, order=3); [K.box('lg', (.03, .03, .12), w2, .004, loc=(s_ * .33, q_ * .13, .10)) for q_ in (-1, 1)]
        K.box('bt', (.80, .36, .018), w2, .003, loc=(0, 0, .165)); x, y = np.meshgrid(np.linspace(-.385, .385, 90), np.linspace(-.185, .185, 50)); K.grid('wl', x, y, .215 + .045 * noise(x * 6 + 3, y * 6, 5, 4) - .02 * np.exp(-((x / .22) ** 2 + (y / .10) ** 2)) + .06 * np.clip(np.abs(y) / .185 - .7, 0, 1), wo)
    part('cradle', cradle); w3 = timber(K, 'w3', '#a88058', '#6b4c30', (.5, 7., 7.), .85, .02); pi_ = K.mat('pi', '#2a2019', .8, bump=(6, .6, .03)); rp = K.mat('rp', '#9a8058', .95, bump=(60, .8, .006))
    def hull():  # 34 m long, planks laid edge to edge from the keel up
        n = 17; t = np.linspace(0, 1, 90); half = lambda t: 4.6 * np.sin(np.pi * np.clip(t, 0, 1) ** .85) ** .62; keel = lambda t: .4 + 5.2 * np.abs(2 * t - 1) ** 3.4; top = lambda t: 7.6 + 2.6 * np.abs(2 * t - 1) ** 2.2
        for s_ in (-1, 1):
            for i in range(n):
                a0, a1 = i / n, (i + 1.06) / n; q, v = np.meshgrid(t, np.linspace(a0, a1, 4)); wv = half(q) * np.sin(np.clip(v, 0, 1) * math.pi / 2) ** .72; zz = keel(q) + (top(q) - keel(q)) * (1 - np.cos(np.clip(v, 0, 1) * math.pi / 2)) ** .85; wv = wv + .05 * (1 - (v - a0) / (a1 - a0)); K.grid('pl', -17 + 34 * q, s_ * (wv + .04), zz, w3).modifiers.new('t', 'SOLIDIFY').thickness = .09
            for i in (5, 10, 15): v = np.full(90, i / n); tube(K, [(-17 + 34 * q, s_ * (float(half(q)) * math.sin(i / n * math.pi / 2) ** .72 + .13), float(keel(q) + (top(q) - keel(q)) * (1 - math.cos(i / n * math.pi / 2)) ** .85)) for q in np.linspace(.03, .97, 30)], .13, w3, order=3)
        tube(K, [(-17 + 34 * q, 0, float(keel(q)) - .12) for q in np.linspace(0, 1, 30)], .26, w3, order=3); [tube(K, [(s_ * 17, 0, 5.4), (s_ * 17.5, 0, 8.4), (s_ * 18.0, 0, 11.4)], .30, w3, order=3) for s_ in (-1, 1)]
        for x in np.linspace(-13, 13, 9): h0 = float(keel((x + 17) / 34)); [tube(K, [(x + s_ * .2, s_ * 6.4, 0), (x, s_ * (1.4 + .22 * (4.6 - abs(x) / 4)), h0 + 2.3)], .16, w3, order=2) for s_ in (-1, 1)]; K.box('bl', (.9, .9, max(.3, h0 - .1)), w3, .04, loc=(x, 0, (h0 - .1) / 2))
        for x in (-6., 4.): tube(K, [(x, -float(half((x + 17) / 34)) - .15, 7.8), (x + .1, -float(half((x + 17) / 34)) - .45, 5.4), (x - .1, -float(half((x + 17) / 34)) - .35, 2.6), (x + .5, -float(half((x + 17) / 34)) - .8, .10), (x + 1.6, -float(half((x + 17) / 34)) - 1.4, .08)], .055, rp, order=4)
    part('hull', hull); return T
@moves
def mv_signs(T, K, k, u): [setattr(o, 'hide_render', q != k['on']) for q in ('fire', 'staff', 'cradle', 'hull') for o in T[q]]; aim(T, *k.get('sun', (13, 62, 5.2)), '#ffd3a0')
V(3150, 'signs', ((-1.6, -5.2, 1.55), (0, .2, .1)), ((-1.0, -4.4, 1.35), (0, .3, .1)), (30, 31), 0, on='fire', sun=(15, -70, 5.2))                                               # 3150 a ring of cold ash on the white plain
V(3151, 'signs', ((-.9, -1.9, .62), (.05, .05, .03)), ((-.4, -1.75, .55), (.10, .05, .03)), (36, 38), 5.6, focus=(0, 0, .03), on='staff', sun=(15, -70, 5.2))                         # 3151 a wooden staff lies on the ground
V(3152, 'signs', ((-1.1, -1.7, .82), (0, 0, .26)), ((-.7, -1.7, .74), (0, 0, .27)), (38, 40), 5.6, focus=(0, -.1, .3), on='cradle', sun=(15, -70, 5.2))                              # 3152 a cradle, empty
V(3153, 'signs', ((-15, -25, 1.3), (-2, 0, 6.4)), ((-9, -25, 1.3), (1, 0, 6.6)), (24, 24), 0, on='hull', sun=(17, -118, 5.2))                                                         # 3153 the hull of a huge wooden ship, dry and silent
V(3154, 'signs', ((-10, -9.5, 1.1), (4, -2.0, 4.6)), ((-3, -9.5, 1.1), (11, -2.0, 4.6)), (24, 24), 0, on='hull', sun=(17, -118, 5.2))                                                   # 3154 along its side, plank after plank
# ---- what nobody needs any more
@stage
def left(b, K):
    """Early light on the white ground: a hospital wristband, a walking stick, a pair of thick glasses, left behind."""
    q = importlib.util.spec_from_file_location('last_omens', D + '/omens/blender.py'); OM = importlib.util.module_from_spec(q); q.loader.exec_module(OM)
    T = {'w': glowsky(K, MORN, .62, 62, 12)}; m = bread(K); X, Y = np.meshgrid(np.concatenate([-np.geomspace(150, 2.02, 90), np.linspace(-2, 2, 420), np.geomspace(2.02, 150, 90)]), np.concatenate([-np.geomspace(20, 2.02, 40), np.linspace(-2, 2.5, 440), np.geomspace(2.52, 190, 130)])); K.grid('gr', X, Y, LOAF(X, Y), m); T['sun'] = K.sun((.8, .5, -.5), 5., '#ffd3a0', .012)
    im = Image.new('RGB', (1500, 150), (246, 247, 244)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1500, 16), fill=(74, 139, 158)); d.text((420, 58), 'WARD 7', font=fnt(52, 700), fill=(28, 34, 40)); d.text((420, 104), 'BED 12', font=fnt(38, 500), fill=(60, 66, 72)); r = np.random.default_rng(5); x = 760
    while x < 1120: w = int(r.choice((4, 6, 10))); d.rectangle((x, 40, x + w, 132), fill=(20, 22, 26)); x += w + int(r.choice((5, 8, 12)))
    a, v = np.meshgrid(np.linspace(-.35, 2 * math.pi - .5, 200), np.linspace(-1, 1, 8)); R_ = .036 + .004 * np.sin(2 * a) + .0010 * (a > 5.); e = K.empty('wb', (-.21, -.06, .0135)); e.rotation_euler = (0, 0, .5); wb = uvgrid(K, 'wb', 1.22 * R_ * np.sin(a), -R_ * np.cos(a), .0125 * v + .0008 * np.sin(5 * a), pic(K, 'wbi', np.array(im), .30, Coat_Weight=.4), par=e); wb.modifiers.new('t', 'SOLIDIFY').thickness = .0006; K.lathe('sn', [(0, 0), (.0055, 0), (.005, .0025), (0, .003)], K.mat('sn', '#eef0ee', .3), 30, loc=(1.22 * .036 * math.sin(-.40), -.0372 * math.cos(-.40) - .0015, 0), rot=(math.pi / 2, 0, -.35), par=e)
    wd = timber(K, 'wd', '#9a6236', '#6a3d1e', (4., 90., 90.), .30, .0006, Coat_Weight=.6); c = K.empty('cane', (.03, .22, .014)); c.rotation_euler = (0, 0, -.16); tube(K, [(-.42, 0, 0, .75), (-.1, .004, .0, .9), (.30, 0, 0, 1), (.40, .003, .001, 1.02), (.455, .035, .002, 1.05), (.46, .085, .002, 1.08), (.415, .118, .002, 1.1), (.355, .108, .002, 1.12)], .0125, wd, par=c, order=4); K.lathe('fe', [(0, 0), (.0125, 0), (.0125, .034), (.011, .036), (0, .036)], K.mat('ru', '#2b2623', .8), 30, loc=(-.45, 0, 0), rot=(0, math.pi / 2, 0), par=c)
    g = K.empty('sg', (.20, -.12, .002)); g.scale = (1.35,) * 3; g.rotation_euler = (0, 0, .35); OM.specs(K, g); return T
@moves
def mv_left(T, K, k, u): aim(T, *k.get('sun', (15, -58, 5.2)), '#ffd3a0')
V(3160, 'left', ((-.55, -1.05, .60), (0, .05, .02)), ((-.35, -.95, .52), (.02, .05, .02)), (40, 42), 5.6, focus=(0, 0, .02))                                  # 3160 a wristband from a hospital, a walking stick, thick glasses, left lying in the first light
V(3161, 'left', ((-.34, -.40, .20), (-.21, -.05, .014)), ((-.28, -.36, .17), (-.205, -.05, .014)), (44, 46), 2.8, focus=(-.21, -.09, .014))                       # 3161 the wristband
V(3162, 'left', ((.10, -.48, .20), (.20, -.10, .025)), ((.15, -.42, .17), (.20, -.10, .028)), (42, 44), 2.8, focus=(.20, -.12, .03))                             # 3162 the glasses, the stick behind them
# ---- an ordinary day: a cloth between two people
@stage
def counter(b, K):
    """A cloth seller's table in the morning: a bolt of blue cloth half unrolled, a wooden measure, scissors, a cup of tea on either side."""
    T = {}; K.world('#d8d0c4', .8); wall(K, 'clay_plaster', 2.1, '#e6cba6', y=2.3, rough=.95); ground(K, 'brown_mud_dry', 2., '#a98c6c', .95); wd = timber(K, 'wd', '#a87a4c', '#6a4627', (2.2, 26., 26.), .6, .0015); K.box('tp', (2.3, .92, .05), wd, .008, loc=(0, .15, .875)); [K.box('lg', (.08, .08, .85), wd, .006, loc=(x, y, .425)) for x in (-1.05, 1.05) for y in (-.22, .52)]; z = .9005
    sh = timber(K, 'sh', '#7c5a3a', '#4b3320', (2.2, 20., 20.)); [K.box('sf', (3.2, .42, .04), sh, .006, loc=(0, 2.05, h)) for h in (.55, 1.08, 1.61, 2.14)]; [K.box('up', (.05, .42, 2.2), sh, .006, loc=(x, 2.05, 1.1)) for x in (-1.6, 0, 1.6)]; r = np.random.default_rng(4); cols = ('#8a2f2a', '#c98f3a', '#e6dcc6', '#2f5d62', '#5c6b34', '#7a4a6a', '#c96f4a', '#e0c890'); M = [K.mat(f'c{i}', c, .85, bump=(260, .5, .0012), Sheen_Weight=.5) for i, c in enumerate(cols)]
    def bolt(loc, rot, L, R, m): th = np.linspace(0, 9 * math.pi, 220); v = np.linspace(-L / 2, L / 2, 5); TH, VV = np.meshgrid(th, v); RR = R * (.25 + .75 * TH / th[-1]); K.grid('bo', VV, RR * np.cos(TH), RR * np.sin(TH), m, loc=loc, rot=rot).modifiers.new('t', 'SOLIDIFY').thickness = .002
    for h in (.55, 1.08, 1.61):
        x = -1.50
        while x < 1.45: R = r.uniform(.055, .085); x += R; (abs(x) > .10) and bolt((x, 2.02, h + .02 + R), (0, 0, math.pi / 2), .40, R, M[int(r.integers(8))]); x += R + .012
    m = K.mat('blue', '#27486f', .72, bump=(330, .6, .0010), Sheen_Weight=.7); bolt((-.62, .16, z + .082), (0, 0, math.pi / 2 + .04), .70, .080, m); X, Y = np.meshgrid(np.linspace(-.60, .74, 260), np.linspace(-.34, .34, 130)); f_ = np.clip((X + .56) / .22, 0, 1); f_ = f_ * f_ * (3 - 2 * f_); fold = .020 * np.exp(-((X - .10 - .10 * Y) / .030) ** 2) + .026 * np.exp(-((X - .30 + .22 * Y) / .034) ** 2) + .016 * np.exp(-((X - .52 - .3 * Y) / .030) ** 2) + .010 * noise(X * 5 + 3, Y * 5 + 3, 6, 4); K.grid('cl', X, .16 + Y * (1 - .03 * np.sin(X * 9)), z + .003 + (1 - f_) * .012 + f_ * fold, m).modifiers.new('t', 'SOLIDIFY').thickness = .0018
    me = timber(K, 'me', '#d8b47a', '#b08a52', (6., 80., 80.), .5, .0004); e = K.empty('me', (.16, -.205, z + .006)); e.rotation_euler = (0, 0, .06); K.box('m', (.95, .032, .010), me, .0015, par=e); ik = K.mat('ik', '#2a1a10', .8); [K.box('t', (.0016, .010 + .010 * (i % 5 == 0), .0004), ik, 0, loc=(-.45 + .0225 * i, .011 - .005 * (i % 5 == 0), .0052), par=e) for i in range(41)]
    st = K.mat('st', '#c9a45a', .25, 1); s_ = K.empty('sc', (.62, -.06, z + .030)); s_.rotation_euler = (0, 0, 2.5); [(lambda q: (setattr(q, 'rotation_euler', (0, 0, d * .17)), K.flat('bl', [[(0, -.012 * d), (.16, d * .001), (.165, d * .003), (0, .010 * d)]], .003, .0008, K.D.materials.get('sb') or K.mat('sb', '#c9ccd0', .2, 1), par=q), tube(K, [(0, 0, 0), (-.05, -d * .006, 0), (-.085, -d * .010, 0)], .006, st, par=q, order=3), tube(K, [(-.115 + .033 * math.cos(a), -d * .018 + .022 * math.sin(a), 0) for a in np.linspace(0, 6.283, 30, endpoint=False)], .0055, st, par=q, cyc=True)))(K.empty('h', (0, 0, .004 * d), par=s_)) for d in (-1, 1)]; K.lathe('pv', [(0, -.008), (.007, -.008), (.007, .008), (0, .009)], st, 24, par=s_)
    T['tea'] = [teaglass(K, (-.80, -.20, z)), teaglass(K, (.92, .40, z))]; spot(K, (-2.6, -1.6, 3.0), (.1, .2, .9), 900, '#ffe0b4', 60, .8, .12); spot(K, (-1.2, .2, 3.2), (.0, 2.1, 1.2), 360, '#ffdcae', 80, .9, .4); K.area((2.2, -1.2, 2.2), (.2, .2, .9), 1.4, 60, '#c3d2e6'); return T
V(3170, 'counter', ((-.75, -1.55, 1.78), (.05, .20, .95)), ((-.35, -1.50, 1.70), (.10, .20, .95)), (34, 35), 5.6, focus=(.1, 0, .92))                            # 3170 a cloth lies open on a seller's table
V(3171, 'counter', ((.85, -.75, 1.32), (.30, .10, .92)), ((.62, -.80, 1.28), (.24, .08, .92)), (40, 42), 4., focus=(.35, -.05, .92))                              # 3171 the measure and the scissors on it; nobody has cut yet
V(3172, 'counter', ((-1.32, -1.0, 1.36), (-.30, .10, .94)), ((-1.22, -.92, 1.28), (-.28, .10, .94)), (34, 35), 5.6, focus=(-.78, -.2, .93))                               # 3172 a cup of tea on either side
# ---- the question turns round
@stage
def compass(b, K):
    """An old brass compass on a worn table. Its needle turns, slowly, all the way round, and stops at us."""
    T = {}; K.world('#4a4f5c', .35); K.box('fl', (4, 4, .1), timber(K, 'wd', '#7a5636', '#452d1a', (1.6, 22., 22.), .55, .0012), 0, loc=(0, 0, -.05)); br = K.mat('br', '#c79a48', .24, 1, bump=(40, .10, .0006)); K.lathe('bx', [(0, 0), (.088, 0), (.092, .004), (.092, .026), (.089, .031), (.084, .032), (.081, .028), (.080, .010), (0, .010)], br, 200); W = 1400; im = np.array(blank(W, W, (240, 230, 206), 3, .05)); im = Image.fromarray(im); d = ImageDraw.Draw(im)
    for i in range(72): a = math.radians(i * 5); r0, r1 = 640, (560 if i % 18 == 0 else 590 if i % 6 == 0 else 612); d.line([(W / 2 + r0 * math.sin(a), W / 2 - r0 * math.cos(a)), (W / 2 + r1 * math.sin(a), W / 2 - r1 * math.cos(a))], fill=(52, 38, 26), width=7 if i % 6 == 0 else 3)
    d.ellipse((50, 50, W - 50, W - 50), outline=(52, 38, 26), width=5); [d.text((W / 2 + 480 * x, W / 2 - 480 * y), t, font=fnt(120, 600, True), fill=(120, 40, 28) if t == 'N' else (52, 38, 26), anchor='mm') for t, x, y in (('N', 0, 1), ('E', 1, 0), ('S', 0, -1), ('W', -1, 0))]
    q, a = np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 2 * math.pi, 121)); X, Y = .0798 * q * np.cos(a), .0798 * q * np.sin(a); o = uvgrid(K, 'dl', X, Y, q * 0 + .0108, pic(K, 'dlp', np.array(im), .7)); c_ = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', c_); o.data.uv_layers['u'].data.foreach_set('uv', np.stack([X.reshape(-1)[c_] / .1596 + .5, Y.reshape(-1)[c_] / .1596 + .5], -1).astype(np.float32).reshape(-1)); T['n'] = K.empty('n', (0, 0, .020)); ste = K.mat('ne', '#2d3f63', .22, 1); red = K.mat('nr', '#a8281c', .35, Coat_Weight=.6); [K.flat('nd', [[(-.0070, 0), (.0070, 0), (0, sg * .066)]] if sg > 0 else [[(-.0070, 0), (0, -.066), (.0070, 0)]], .0012, .0003, mt, par=T['n']) for sg, mt in ((1, red), (-1, ste))]; K.lathe('pv', [(0, -.010), (.0025, -.010), (.0050, -.001), (.0060, .002), (.004, .004), (0, .005)], br, 40, par=T['n']); g = K.lathe('gl', [(0, .0300), (.082, .0285)], K.mat('gls', '#ffffff', .0, Transmission_Weight=1., IOR=1.12), 120); g.visible_shadow = False
    K.lathe('lp', [(0, 0), (.016, 0), (.016, .006), (0, .006)], br, 40, loc=(0, .108, .012)); tube(K, [(.020 * math.cos(t), .126 + .020 * math.sin(t), .013) for t in np.linspace(0, 6.283, 30, endpoint=False)], .0028, br, cyc=True); spot(K, (-1.0, .9, 1.1), (0, 0, 0), 90, '#ffd9a6', 40, .7, .05); K.area((.9, -.4, .8), (0, 0, 0), .5, 9, '#a9bfe2'); return T
@moves
def mv_compass(T, K, k, u): p = min(1, max(0, (u - .12) / .80)); T['n'].rotation_euler = (0, 0, -math.pi * (1 - math.exp(-4.6 * p) * math.cos(7.5 * p)) + .04 * math.sin(u * 9) * (1 - p))
V(3180, 'compass', ((.02, -.40, .30), (0, .005, .015)), ((.0, -.33, .24), (0, -.005, .015)), (46, 48), 2.8, focus=(0, -.03, .02), step=1, secs=4.)                 # 3180 the needle of a compass turns all the way round and stops at us
