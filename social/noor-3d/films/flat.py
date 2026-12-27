"""Rooms of today, corner by corner (The Night of Decree, the Eid film): every corner is a set of its own at a place of its own, with its own lamps; only the one in the picture is drawn. Made from the home in badr_now."""
import math, os
import numpy as np
DUSK = ('#ff9a4a', '#ffb468', '#f6cfa0', '#b9bfc8', '#6d8fc0'); NIGHT = ('#33477c', '#22335f', '#152347', '#0e1a38', '#0a142c'); DAWN = ('#ffb98a', '#f3b7a0', '#b9a9b8', '#7f8fb8', '#4a659e'); DAY = ('#dfe6e4', '#c6d8e0', '#a8c6dc', '#86b0d4', '#6a9bcb')
class Flat:
    def __init__(s, bpy, at, look, seed=5):
        """at: corner -> (x, y); look: corner -> (sky colour, strength of the sky, exposure)"""
        import cast, town as T, wear, things as I; from kit3d import Kit, tile, prop, lin; s.bpy, s.at, s.lookup, s.T, s.I, s.wear, s.lin, s._prop, s._tile = bpy, at, look, T, I, wear, lin, prop, tile; K = s.K = Kit(bpy); I.mats(); s.g = np.random.default_rng(seed); s.W = T.Winds(); K.world('#8fa0bc', .5); s.sets, s.now, s.f, s.o = {}, None, [], {}; C = bpy.context.scene.cycles; C.transmission_bounces = 14; C.transparent_max_bounces = 32
        s.oak = tile(K, 'oak', 'oak_veneer_01', .9, '#dcc6a2', rough=.42, sat=.72); s.dark = tile(K, 'walnut', 'dark_wood', .8, '#a5714a', rough=.45); s.floor = tile(K, 'floor', 'herringbone_parquet', 1.7, '#d2b490'); s.white = K.mat('white', '#ece6da', .5); s.iron = K.mat('iron', '#1b1814', .45, .8); s.brass = K.mat('brass2', '#b88a3e', .3, .9); s.steel = K.mat('steel', '#c9ccca', .22, 1.); s.linen = tile(K, 'linen', 'rough_linen', .5, '#efe7d8', .95, .8)
        s.glass = s.glassy('glass', '#ffffff', 1.45); s.water = s.glassy('water2', '#f4fbff', 1.333)
    def paint(s, col): return s._tile(s.K, 'pn' + col, 'beige_wall_001', 1.9, col, .92, .35, sat=.12)
    def voile(s, x0, x1, y, z0, z1, seed=3, amp=.5):
        """a thin white curtain across the whole window: the street behind it is only light and colour"""
        if 'voile' not in s.T._t:
            m = s.bpy.data.materials.new('voile'); m['noair'] = 1; m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); N = n.new; a, b, c, d = N('ShaderNodeBsdfTransparent'), N('ShaderNodeBsdfTranslucent'), N('ShaderNodeBsdfDiffuse'), N('ShaderNodeMixShader'); e, p = N('ShaderNodeMixShader'), N('ShaderNodeLightPath'); k = N('ShaderNodeMapRange'); [setattr(q.inputs[0], 'default_value', (.92, .90, .86, 1)) for q in (b, c)]; d.inputs[0].default_value = .35
            l.new(b.outputs[0], d.inputs[1]); l.new(c.outputs[0], d.inputs[2]); l.new(p.outputs['Is Shadow Ray'], k.inputs[0]); k.inputs[3].default_value = .74; k.inputs[4].default_value = .16; l.new(k.outputs[0], e.inputs[0]); l.new(a.outputs[0], e.inputs[1]); l.new(d.outputs[0], e.inputs[2]); l.new(e.outputs[0], n['Material Output'].inputs[0]); s.T._t['voile'] = m
        s.W.add(s.T.hanging(x0, y, x1, y, z1, z1 - z0, int((x1 - x0) * 9), .022, seed, amp, 150, 40), 'voile', (1, 1))
    def plaster(s, col, size=2.2): return s._tile(s.K, 'pl' + col, 'white_plaster_02', size, col, .9, .6)
    def tile(s, name, tex, size, col='#ffffff', rough=None, bump=1., coat=0, sat=1.): return s._tile(s.K, name, tex, size, col, rough, bump, coat, sat)
    def glassy(s, name, col, ior, rough=.0):
        """clear for the light that makes shadows, so that a glass does not cast a black one"""
        m = s.K.mat(name, col, rough, Transmission_Weight=1., IOR=ior); n, l = m.node_tree.nodes, m.node_tree.links; o = n['Material Output']; a = o.inputs[0].links[0].from_socket; x = n.new('ShaderNodeMixShader'); t = n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.93, .95, .95, 1); p = n.new('ShaderNodeLightPath'); l.new(p.outputs['Is Shadow Ray'], x.inputs[0]); l.new(a, x.inputs[1]); l.new(t.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); return m
    def put(s, name, loc, rot=0., h=None, w=None, tilt=(0, 0)): p = s._prop(s.K, name); k = h / p['size'][2] if h else w / max(p['size'][:2]); o = s.K.add(name, p, loc=loc, rot=(*tilt, rot)); o.scale = (k,) * 3; return o
    def picture(s, file, e=0., rough=.85):
        """a printed picture, or with e > 0 one that shines by itself"""
        def f(n, l, p):
            i = n.new('ShaderNodeTexImage'); i.image = s.K.D.images.load(file, check_existing=True)
            if e: l.new(i.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = e
            else: l.new(i.outputs[0], p.inputs['Base Color'])
        return s.K.mat('pic' + os.path.basename(file) + str(e), '#020202' if e else '#ffffff', .20 if e else rough, tex=f)
    def sheet(s, file, w, h, loc, rot=0., curl=.006, par=None, e=0., mat=None, tilt=(0, 0), wave=0., rag=0.):
        U, V = np.meshgrid(np.linspace(-1, 1, 44), np.linspace(-1, 1, 44)); Z = .0012 + curl * np.clip(np.abs(U) - .45, 0, 1) ** 2 * 4 + curl * .6 * np.clip(-V - .55, 0, 1) + wave * np.sin(U * 3 + V * 2.2 + w * 90); kw = dict(par=par) if par else {}; nz = s.T.nz; EX, EY = (1 + rag * (nz(V * 2.6 + w * 50, U * 0 + 1.5, 5) + .5 * nz(V * 9, U * 0 + 4.5, 7)) * np.abs(U), 1 + rag * .8 * (nz(U * 2.6 + w * 50, V * 0 + 7.5, 6) + .5 * nz(U * 9, V * 0 + 2.5, 8)) * np.abs(V)) if rag else (1, 1); o = s.K.grid('sheet', w / 2 * U * EX, h / 2 * V * EY, Z, mat or s.picture(file, e), loc=loc, rot=(*tilt, rot), **kw)
        u = o.data.uv_layers.new(name='uv'); vi = np.zeros(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', vi); u.data.foreach_set('uv', np.stack([(U.reshape(-1)[vi] + 1) / 2, (V.reshape(-1)[vi] + 1) / 2], -1).astype(np.float32).reshape(-1)); return o
    def phone(s, loc, rot, file=None, e=4., name='phone', k=1.):
        K = s.K; a = K.empty(name, loc); a.rotation_euler = rot; a.scale = (k,) * 3; w, h, r = .0735, .152, .0105; out = lambda w, h, r: [(sx * (w / 2 - r) + r * math.cos(q), sy * (h / 2 - r) + r * math.sin(q)) for sx, sy, q0 in ((1, 1, 0), (-1, 1, 1.5708), (-1, -1, 3.1416), (1, -1, 4.7124)) for q in np.linspace(q0, q0 + 1.5708, 9)]; K.flat('body', [out(w, h, r)], .0055, .0014, K.mat('pbody', '#101214', .25, .6), par=a, loc=(0, 0, .0042)); K.flat('front', [out(w - .003, h - .003, r - .001)], .0004, 0, K.mat('pglass', '#030303', .08, Coat_Weight=.3), par=a, loc=(0, 0, .0085))
        if file: o = s.sheet(file, w - .008, h - .009, (0, 0, .0079), curl=0, par=a, e=e); s.o[name + ':screen'] = o
        return a
    def wall(s, x0, y0, x1, y1, h, m, holes=(), deep=.14):
        """a wall along x or y with holes (a, b, z0, z1) measured from its start"""
        L = math.hypot(x1 - x0, y1 - y0); d = ((x1 - x0) / L, (y1 - y0) / L); cuts = sorted({0, L, *[q for a in holes for q in a[:2]]})
        for a, b in zip(cuts, cuts[1:]):
            ho = [q for q in holes if q[0] <= a and q[1] >= b]; zs = [(0, h)] if not ho else [(0, ho[0][2]), (ho[0][3], h)]
            for z0, z1 in zs:
                if z1 - z0 > .01: c = (a + b) / 2; s.K.box('wall', (b - a if abs(d[0]) > .5 else deep, deep if abs(d[0]) > .5 else b - a, z1 - z0), m, 0, loc=(x0 + d[0] * c, y0 + d[1] * c, (z0 + z1) / 2))
    def shell(s, x, y, w, d, h, m, win=None, sky=None, floor=None, curtain=True, sides=(1, 1), sill=True, high=1., homes=.30):
        """floor, ceiling, the wall behind (y) and two sides; win = (from, to, z0, z1) measured from the middle; sky = the five colours of the evening outside"""
        K, g = s.K, s.g; K.box('floor', (w + .4, d + .4, .1), floor or s.floor, 0, loc=(x, y - d / 2, -.05)); K.box('ceil', (w + .4, d + .4, .1), s.white, 0, loc=(x, y - d / 2, h + .05)); s.wall(x - w / 2, y + .07, x + w / 2, y + .07, h, m, [(win[0] + w / 2, win[1] + w / 2, win[2], win[3])] if win else ())
        for a, on in zip((-1, 1), sides):
            if on: s.wall(x + a * (w / 2 + .07), y - d, x + a * (w / 2 + .07), y + .1, h, m); K.box('skirt', (.02, d, .10), s.white, .003, loc=(x + a * (w / 2 - .01), y - d / 2, .05))
        K.box('skirt', (w, .02, .10), s.white, .003, loc=(x, y - .01, .05))
        if win:
            a, b, c, e = win; [K.box('fr', (.05, .07, e - c), s.white, .004, loc=(x + q, y + .07, (c + e) / 2)) for q in ((a, a + (b - a) * .5, b) if b - a > .8 else (a, b))]; [K.box('fr', (b - a + .05, .076, .05), s.white, .004, loc=(x + (a + b) / 2, y + .07, q)) for q in (c, e)]
            if sill: K.box('sill', (b - a + .24, .22, .035), s.white, .006, loc=(x + (a + b) / 2, y - .04, c - .012))
            if curtain:
                K.lathe('rod', [(.011, -(b - a) / 2 - .35), (.011, (b - a) / 2 + .35)], s.brass, 12, loc=(x + (a + b) / 2, y - .10, e + .16), rot=(0, math.pi / 2, 0))
                for i, q in enumerate((a - .30, b - .06)): s.W.add(s.T.hanging(x + q, y - .10, x + q + .36, y - .10, e + .15, e + .1 - max(.1, c - .5), 4, .036, 40 + i + int(x), .4, 40, 56), curtain if isinstance(curtain, str) else 'dye-silkwhite', (1, 4))
            if sky: s.outside(x, y, sky, high, homes)
    def outside(s, x, y, sky, high=1., homes=.30, lit=70):
        K, g, lin = s.K, s.g, s.lin; U, V = np.meshgrid(np.linspace(-1, 1, 3), np.linspace(0, 1, 60)); o = K.grid('sky', x + U * 420, 0 * U + y + 300, V * 260 - 30, None); m = s.bpy.data.materials.new('dusk'); m['noair'] = 1; m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); e = n.new('ShaderNodeEmission'); r = n.new('ShaderNodeValToRGB'); c = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -5; q.inputs[2].default_value = 190; l.new(c.outputs['Object'], a.inputs[0]); l.new(a.outputs[2], q.inputs[0]); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], e.inputs[0]); l.new(e.outputs[0], n['Material Output'].inputs[0]); e.inputs[1].default_value = 1.4 * high
        E = r.color_ramp.elements; E[0].position = 0; E[0].color = lin(sky[0]); E[1].position = 1; E[1].color = lin(sky[4]); [setattr(E.new(p_), 'color', lin(c_)) for p_, c_ in ((.14, sky[1]), (.34, sky[2]), (.62, sky[3]))]; o.data.materials.append(m); o.visible_shadow = False; o.visible_diffuse = False; h0 = (np.array(lin(sky[0])[:3]) * .55 + np.array(lin(sky[3])[:3]) * .45) * .8; h1 = h0 * .28 + np.array([.02, .012, .01]); wi = K.mat('litw', '#000000', 1., emit=0) if 0 else None
        if sky is DAY: return s.streets(x, y, h0, lin)
        for i in range(48): far = i % 3; w_ = g.uniform(6, 13); h_ = (g.uniform(4.5, 8.5), g.uniform(7, 12), g.uniform(10, 17))[far]; yy = (38, 74, 125)[far]; k = far / 2 * .8 + .15 * g.random(); o = K.box('ho', (w_, 5, 30), K.mat(f'hs{int(x)}_{i}', (*[float(p + (q - p) * k) for p, q in zip(h1, h0 * .85)], 1), .95, emit=.42), 0, loc=(x + (i - 24) * 3.4 + g.uniform(-1.5, 1.5), y + yy, h_ - 15 - 7.4)); o.visible_shadow = False; 
        if lit:
            for i in range(lit): far = i % 3; yy = (38, 74, 125)[far] - 2.6; o = K.box('lw', (.9, .02, 1.2), K.mat(f'lw{i % 4}', ('#ffc27a', '#ffdca4', '#ffb060', '#ffe8c8')[i % 4], 1., emit=2.2 * high + .6), 0, loc=(x + g.uniform(-40, 40) * (1 + far * .5), y + yy, g.uniform(-6, -2.5 + far * 1.6))); o.visible_diffuse = False
    def streets(s, x, y, h0, lin):
        """the houses across the street by day: plaster in the sun, windows, balconies, laundry, crowns of trees; pale with distance, always out of focus"""
        K, g = s.K, s.g; C = ('#f0dcc0', '#e6c9a6', '#e9e0d0', '#d9b795', '#cfd2c6', '#f3e6cf'); hz = np.array(lin('#d9e2e4')[:3]); M = {}
        def m(i, k, e, c): 
            if (i, k) not in M: q = np.array(lin(c)[:3]); M[i, k] = K.mat(f'st{int(x)}_{i}_{k}', (*[float(v) for v in q + (hz - q) * (.12, .42, .70)[k]], 1), .95, emit=e)
            return M[i, k]
        for i in range(40):
            k = i % 3; yy = (34, 68, 118)[k]; w = g.uniform(8, 14); h = (g.uniform(1.5, 5.5), g.uniform(4, 9), g.uniform(7, 15))[k]; cx = x + (i - 20) * 3.7 * (1 + .5 * k) + g.uniform(-1, 1); o = [K.box('ho', (w, 6, 40), m(i % 6, k, .95, C[i % 6]), 0, loc=(cx, y + yy, h - 20)), K.box('par', (w + .3, 6.3, .35), m(9, k, .95, '#fff4e0'), 0, loc=(cx, y + yy, h))]
            for a in np.arange(-w / 2 + 1.3, w / 2 - .8, 2.3):
                for b in np.arange(h - 2.2, max(h - 14, -9), -3.1): o.append(K.box('wi', (1.05, .1, 1.5), m(7, k, .75, '#6f7f88'), 0, loc=(cx + a, y + yy - 3.05, b))); (g.random() < .25 and k == 0) and o.append(K.box('sh', (1.3, .3, .5), m(8, k, .9, ('#c8643c', '#5f8a78', '#d9a441')[int(g.integers(3))]), 0, loc=(cx + a, y + yy - 3.2, b + .9)))
            for q in o: q.visible_shadow = False; q.visible_diffuse = False
        leaf = K.mat(f'tr{int(x)}', '#7f9a58', 1., emit=.7)
        for i in range(9):
            cx, r = x + (i - 4) * 6.5 + g.uniform(-1.5, 1.5), g.uniform(1.6, 2.6)
            for j in range(9): o = K.lathe('crown', [(0, -1)] + [(math.cos(q), math.sin(q)) for q in np.linspace(-1.4, 1.4, 9)] + [(0, 1)], leaf, 14, loc=(cx + g.normal() * r * .5, y + 25 + g.normal() * .6, g.uniform(-3.4, -1.6) + r * .5)); o.scale = (r * g.uniform(.35, .6),) * 3; o.visible_shadow = False; o.visible_diffuse = False
    def tumbler(s, loc, r=.036, h=.118, full=.80):
        q = lambda t: (r * .80 + (r * .93 - r * .80) * min(1, (t - .010) / (h * .5 - .010)) if t < h * .5 else r * .93 + (r - r * .93) * (t - h * .5) / (h * .5)) - .0021 + .0003; f = h * full; s.K.lathe('glass', [(0, .0), (r * .80, .0), (r * .84, .003), (r * .93, h * .5), (r, h - .001), (r - .0010, h), (r - .0021, h - .001), (r * .93 - .0021, h * .5), (r * .80, .010), (0, .008)], s.glass, 96, loc=loc)
        if full: s.K.lathe('water', [(0, .0081), (q(.0101), .0101), (q(h * .3), h * .3), (q(h * .5), h * .5), (q(f), f), (q(f) - .0008, f - .0008), (0, f - .0008)], s.water, 96, loc=loc)
    def cup(s, loc, col='#3f7a7c', r=.040, h=.085, tea='#5a2408', rot=0., full=.8):
        K = s.K; ce = K.mat('ce' + col, col, .22, Coat_Weight=.8); K.lathe('cup', [(0, .004), (r * .62, 0), (r * .70, .004), (r * .92, h * .35), (r, h), (r - .0014, h + .0015), (r - .003, h - .001), (r * .92 - .003, h * .38), (r * .62, .009), (0, .008)], ce, 80, loc=loc)
        a = np.linspace(-1.15, 1.15, 26); wv = np.array([(math.cos(q) * h * .27, math.sin(q) * h * .33) for q in a]); P = np.array([[r * .90 + max(0, x) * .95 - .004, 0, h * .52 + z] for x, z in wv]); s.T._t['ce' + col] = ce; s.T.put(s.T.moved([s.wear.tube(P, .0042, 'ce' + col)], loc, rot), 'ear')
        if tea: K.lathe('tea', [(0, h * full), (r * .955 - .002, h * full)], K.mat('tea' + tea, tea, .04, Coat_Weight=1.), 60, loc=loc)
    def spectacles(s, loc, rot=0., r=.0215):
        K = s.K; e = K.empty('specs', loc); e.rotation_euler.z = rot; m = K.mat('horn', '#4a2a16', .25, Coat_Weight=.6); [K.lathe('rim', [(r + .0016 * math.cos(t), .0016 * math.sin(t)) for t in np.linspace(0, 6.2832, 12)], m, 60, par=e, loc=(a * .031, 0, r + .002), rot=(math.pi / 2 - .12, 0, 0)) for a in (-1, 1)]; [K.lathe('lens', [(0, 0), (r, 0), (r, .0012), (0, .0016)], s.glass, 48, par=e, loc=(a * .031, 0, r + .002), rot=(math.pi / 2 - .12, 0, 0)) for a in (-1, 1)]
        s.T._t['horn_'] = m; Z_ = 2 * r * .62
        def t_(P): o = s.T.put([s.wear.tube(np.array(P), .0016, 'horn_')], 'w'); K.add('wire', o.data, par=e); s.bpy.data.objects.remove(o)
        t_([[-.010, 0, Z_], [0, .001, Z_ + .004], [.010, 0, Z_]]); [t_([[a * (.031 + r), 0, Z_], [a * (.034 + r), .004, Z_ + .001], [a * (.030 + r), .07, Z_ - .010], [a * (.024 + r), .115, .004]]) for a in (-1, 1)]; return e
    def laptop(s, loc, rot=0., file=None, e=2., tilt=1.92):
        K = s.K; a = K.empty('laptop', loc); a.rotation_euler.z = rot; al = K.mat('alu', '#a9adae', .35, .9); kb = K.mat('keys', '#16181a', .6); K.box('base', (.31, .22, .013), al, .005, par=a, loc=(0, 0, .0075)); K.box('well', (.275, .105, .0012), kb, .001, par=a, loc=(0, .035, .0140)); K.box('pad', (.105, .068, .0006), K.mat('padm', '#9a9e9f', .3, .8), .002, par=a, loc=(0, -.062, .0140))
        for j in range(5): [K.box('key', (.0165, .0165, .0016), K.mat('keyt', '#24272a', .55), .0012, par=a, loc=(-.127 + .0195 * i + .003 * (j % 2), .078 - .0195 * j, .0152)) for i in range(14)]
        h = K.empty('lid', (0, .108, .013), par=a); h.rotation_euler.x = tilt - math.pi / 2; K.box('lidb', (.31, .006, .21), al, .003, par=h, loc=(0, .004, .105)); K.box('bez', (.302, .001, .202), kb, 0, par=h, loc=(0, .0008, .105)); s.sheet(file, .288, .182, (0, .0002, .108), curl=0, par=h, e=e, tilt=(math.pi / 2, 0)) if file else K.box('scr', (.288, .0006, .182), K.mat('scr', '#0a0d10', .1, Coat_Weight=1.), 0, par=h, loc=(0, .0001, .108)); return a
    def mushaf(s, loc, rot=0., right=None, left=None, cover='#1c4a3c'):
        """the Qur'an open on its folding stand, with two real pages (pictures); the stand touches z = loc[2]"""
        import stage, sys, mathutils; ln = os.path.join(stage.N3, 'line'); mine = sys.modules.pop('things', None); sys.modules.pop('things_c', None); sys.path[:0] = [ln, stage.N3]; b = stage.load('best', 'line_best/blender.py'); sys.path.remove(ln); sys.modules['things'] = mine or sys.modules.get('things'); K = s.K
        def pic(p):
            def f(n, l, q): i = n.new('ShaderNodeTexImage'); i.image = K.D.images.load(p, check_existing=True); l.new(i.outputs[0], q.inputs['Base Color'])
            return f
        [K.mat(k, '#ffffff', .7) for k in ('pr', 'pl')]; own = {k: K.mat(k + os.path.basename(f), '#ffffff', .7, tex=pic(f)) for k, f in (('pr', right), ('pl', left))}; K.mat('leaves', '#d9c69c', .9, bump=(900, .5, .0006)); e = K.empty('book', (0, 0, 0)); P = [b.shelf(K, s.dark, 1, 'shr'), b.shelf(K, s.dark, -1, 'shl')] + [o for q in (1, -1) for o in b.pages(K, q)]; cov = K.mat('cover', cover, .5, bump=(200, .3, .0004))
        for o in P[2:]:
            if o.data.materials and o.data.materials[0].name in own: o.data.materials[0] = own[o.data.materials[0].name]
        for q in (1, -1): o = K.box('cover', (.158, .226, .0026), cov, .0008); h = b.half(.0118 + .077, .0080); o.location = (q * h[0], 0, h[1]); o.rotation_euler = (0, -q * b.B, 0); P.append(o)
        s.bpy.context.view_layer.update()
        for o in P: M = o.matrix_world.copy(); o.parent = e; o.matrix_local = M
        s.bpy.context.view_layer.update(); z = min((o.matrix_world @ mathutils.Vector(v)).z for o in P for v in o.bound_box); e.location = (loc[0], loc[1], loc[2] - z); e.rotation_euler = (0, 0, rot); s.bpy.context.view_layer.update(); s.o['pages'] = [s.leaf(o) for o in (P[2], next(o for o in P if o.data.materials and o.data.materials[0].name.startswith('pl')))]; return e
    def line(s, name):
        """a set of the One Line films, for the things it knows how to make (their folder holds a things.py of its own)"""
        import stage, sys; ln = os.path.join(stage.N3, 'line'); mine = sys.modules.pop('things', None); sys.modules.pop('things_c', None); sys.path[:0] = [ln, stage.N3]; b = stage.load(name, name + '/blender.py'); sys.path.remove(ln); sys.modules['things'] = mine or sys.modules.get('things'); return b
    def shoes(s, x, y, z=0., rot=0., k=1., sandal=None, gap=.052, only=None, spread=.06):
        """a pair of shoes with laces, or of sandals in a colour, toes to -y; only = 0 or 1: one of the two; k = 1 for a grown man"""
        b = s.line('line_beauty'); K = s.K; out = []
        for i in (0, 1):
            if only not in (None, i): continue
            a = (2 * i - 1) * gap * k; at = (x + a * math.cos(rot), y + a * math.sin(rot), z); n = f'sh{len(s.o)}'; r = rot + (2 * i - 1) * spread; s.o[n] = e = b.sandal(K, at, r, not i, K.mat('sole' + sandal, sandal, .8, bump=(300, .4, .0006)), K.mat('strap' + sandal, sandal, .55, bump=(420, .4, .0005))) if sandal else b.shoe(K, {}, n, not i, at, r); e.scale = (k,) * 3; out.append(e)
        return out
    def leaf(s, pg):
        """where a page of the open book lies: its middle, its right, its up, away from it"""
        n, m = 26, 14; V = lambda j, i: np.array(pg.matrix_world @ pg.data.vertices[j * n + i].co); c = V(7, 13); a = V(7, 20) - V(7, 6); b = V(10, 13) - V(4, 13); a = a / np.linalg.norm(a) * (1 if a[0] > 0 else -1); b /= np.linalg.norm(b); return c, a, b, np.cross(a, b)
    def read(s, cam, u, pg, a, b, to, to2=None, lens=56, fs=5.6):
        """the reader's eye over a page: the lines stand level; a, b, to = (right, up, away) measured on the page"""
        import stage, mathutils; c, x, y, z = pg; at = lambda q: tuple(c + x * q[0] + y * q[1] + z * q[2]); mx = lambda p, q: at(tuple(i + (j - i) * u for i, j in zip(p, q))); loc = stage.aim(s.K, cam, 0., mx(a, b), mx(a, b), mx(to, to2 or to), None, lens, fs); f = mathutils.Vector(mx(to, to2 or to)) - mathutils.Vector(loc); f.normalize(); r = mathutils.Vector(x) - f * f.dot(mathutils.Vector(x)); r.normalize(); cam.rotation_euler = mathutils.Matrix((r, r.cross(f), -f)).transposed().to_euler(); return loc
    def rug(s, x, y, z=0., w=.72, d=1.20, col='#7a2f24', rot=0., sat=1.):
        """a prayer mat: plain, with a woven border and fringes"""
        K, T, g = s.K, s.T, s.g; T._t['rug' + col] = s._tile(K, 'pr' + col, 'quatrefoil_jacquard_fabric', .5, col, .95, sat=sat); T._t['rugb'] = K.mat('rugb', '#c9a45c', .95, bump=(420, .6, .002)); U, V = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 90)); H_ = lambda U, V: .012 + .004 * np.sin(U * 6 + V * 3) + .004 * np.sin(V * 9); P = [s.wear.grid(np.stack([w / 2 * U, d / 2 * V, H_(U, V)], -1), 'rug' + col, False, (1, 1.6))]
        for k in (.80, .90):
            for a, b_ in (((-1, 1), None), (None, (-1, 1))):
                q = np.linspace(-1, 1, 80); [P.append(s.wear.tube(np.stack([w / 2 * k * (q if b_ is None else np.full(80, h)), d / 2 * (1 - (1 - k) * w / d) * (np.full(80, h) if b_ is None else q), H_(k * (q if b_ is None else np.full(80, h)), (np.full(80, h) if b_ is None else q)) + .001], -1), .0035, 'rugb', 5, squash=.4)) for h in (-1, 1)]
        for i in range(56): a = -w / 2 + .005 + (w - .01) * i / 55; P += [s.wear.tube([(a, q * d / 2, .013), (a + g.normal() * .006, q * (d / 2 + .055), .004)], .0022, 'rope', 4) for q in (-1, 1)]
        return T.put(T.moved(P, (x, y, z), math.degrees(rot)), 'rug')
    def shade(s, x, y, z, k=1., power=20., col='#ffbf78', glow=2.6): s.K.lathe('shade', [(.06 * k, .15 * k), (.13 * k, 0.), (.126 * k, 0.), (.056 * k, .148 * k)], s.K.mat('shade%.1f' % glow, '#ffd49a', .8, emit=glow), 48, loc=(x, y, z)); return s.K.point((x, y, z + .03 * k), power, col, .05 * k)
    def table(s, x, y, w, d, z=.74, m=None, leg=.05): m = m or s.oak; s.K.box('top', (w, d, .035), m, .006, loc=(x, y, z - .0175)); [s.K.box('leg', (leg, leg, z - .03), m, .004, loc=(x + a * (w / 2 - .06), y + b * (d / 2 - .06), (z - .03) / 2)) for a in (-1, 1) for b in (-1, 1)]
    def books(s, x, y, z, n, flat=False, seed=1, h=.22):
        g = np.random.default_rng(seed); C = ('#7a2f22', '#274a42', '#b98a3a', '#46506a', '#8a6a4a', '#d8cdb4', '#5b6b3a'); q = 0.
        for i in range(n):
            t, a, b = g.uniform(.018, .040), h * g.uniform(.82, 1.08), .15 * g.uniform(.9, 1.1); m = s.K.mat(f'bk{(i * 3 + seed) % 7}', C[(i * 3 + seed) % 7], .75)
            if flat: s.K.box('book', (a, b, t), m, .003, loc=(x + g.normal() * .008, y + g.normal() * .008, z + q + t / 2), rot=(0, 0, g.normal() * .12)); s.K.box('leaves', (a - .006, b - .004, t - .008), s.white, 0, loc=(x + .002, y - .003, z + q + t / 2))
            else: s.K.box('book', (t, b, a), m, .003, loc=(x + q + t / 2, y, z + a / 2))
            q += t + .0008
        return q
    def group(s, n, fn): old = {o.name for o in s.bpy.data.objects}; fn(*s.at[n]); s.sets[n] = [o for o in s.bpy.data.objects if o.name not in old]
    def show(s, k, n, expo=None):
        """the corner k is in the picture n"""
        if s.now == n: return False
        s.now = n; c, e, ex = s.lookup[k]; b = s.bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = s.lin(c); b.inputs[1].default_value = e; s.bpy.context.scene.view_settings.exposure = ex if expo is None else expo; [setattr(o, 'hide_render', j != k) for j, L in s.sets.items() for o in L]; return True
