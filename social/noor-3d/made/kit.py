"""The studio of Made by Muslims: one thing at a time on a round plinth, a coloured backdrop with the drawing of the machine behind it, warm light from the left. B = Bench(b, K, name) holds the tools; felt/kit.py lends its shapes (tube, bez, egg, rod, merge).
Nobody is ever drawn, only what people made. Words of the film stand on the front of the plinth: the things keep to the upper two thirds.
Pictures (backdrops, pages, maps) are made by draw.py into img/, letters by letters.py into letters.json, so that no font is needed on the farm."""
import importlib.util, json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [D]
_q = importlib.util.spec_from_file_location('felt_kit', D + '/felt/kit.py'); FK = importlib.util.module_from_spec(_q); _q.loader.exec_module(FK)
from kit3d import *
tube, bez, egg, rod, brick, rotm, show_, key, bump = FK.tube, FK.bez, FK.egg, FK.rod, FK.brick, FK.rotm, FK.show_, FK.key, FK.bump
A = np.array; TAU = 2 * math.pi
LET = json.load(open(H + '/letters.json')) if os.path.exists(H + '/letters.json') else {}
def circ(r, n=48, c=(0, 0), a0=0., a1=TAU, k=1.): return [(c[0] + r * math.cos(a), c[1] + k * r * math.sin(a)) for a in np.linspace(a0, a1, n, endpoint=abs(a1 - a0) < TAU - 1e-6)]
def ring(r, z=0., n=80, c=(0, 0)): a = np.linspace(0, TAU, n); return np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), 0 * a + z], 1)
def rect(w, h, x=0., y=0., r=0.):
    if r <= 0: return [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)]
    return [p for i, (sx, sy) in enumerate(((1, -1), (1, 1), (-1, 1), (-1, -1))) for p in circ(r, 8, (x + sx * (w / 2 - r), y + sy * (h / 2 - r)), (i - 1) * math.pi / 2, i * math.pi / 2)]
def cog(r, n, h=.09, w=.5): return [p for i in range(n) for a in (TAU * i / n,) for p in ((r * math.cos(a), r * math.sin(a)), (r * math.cos(a + TAU / n * (1 - w)), r * math.sin(a + TAU / n * (1 - w))), ((r + h) * math.cos(a + TAU / n * (1 - w * .82)), (r + h) * math.sin(a + TAU / n * (1 - w * .82))), ((r + h) * math.cos(a + TAU / n * (1 - w * .18)), (r + h) * math.sin(a + TAU / n * (1 - w * .18))))]
def wave(x, y, t=0., a=.010, f=1.):
    """water that runs: waves of several sizes that never make a pattern"""
    return a * (np.sin(9.1 * f * x + 3.7 * f * y - 2.9 * t) * .55 + np.sin(-4.3 * f * x + 11.7 * f * y - 2.1 * t + 1.7) * .42 + np.sin(17.3 * f * x - 6.1 * f * y - 4.6 * t + .6 + 1.3 * np.sin(3.1 * f * y)) * .34 + np.sin(23.9 * f * x + 19.4 * f * y - 5.3 * t + 2.2) * .20)
def orb(az, el, d, q=(0, 0, .5)):
    """the camera on a sphere around the thing it looks at: az 0 is the front, el how high, d how far"""
    a, e = math.radians(az), math.radians(el); return ((q[0] + d * math.sin(a) * math.cos(e), q[1] - d * math.cos(a) * math.cos(e), q[2] + d * math.sin(e)), tuple(q))
class Bench(FK.Box):
    METAL = dict(brass=('#d9a441', .27), gold=('#f0b848', .2), copper=('#c4683a', .3), steel=('#c6cad1', .25), iron=('#55565c', .48), bronze=('#8a5a2a', .38), silver=('#dfe0e2', .22))
    def m(s, n, c=None, rough=None):
        """a material by its name: metals, 'wood', 'dark', 'oak', 'clay', 'paper', 'skin', 'leather', 'ink', 'glass', 'water', 'stone', 'plaster', 'enamel'; c changes its colour"""
        q = n + (c or '') + str(rough or '')
        if q in s.M: return s.M[q]
        K = s.K
        if n in s.METAL: x = s.METAL[n]; m = K.mat(q, c or x[0], rough or x[1], 1, bump=(38, .10, .004))
        elif n in ('wood', 'dark', 'oak', 'plank'): t, sz, tint = dict(wood=('dark_wood', 1.3, '#d8a070'), dark=('dark_wood', 1.5, '#8a6248'), oak=('oak_veneer_01', 1.2, '#e8c79a'), plank=('weathered_brown_planks', 1.6, '#c8a27a'))[n]; m = tile(K, q, t, sz, c or tint, rough or .42, .5, coat=.12)
        elif n == 'glass':
            def f(N, L, p): w = N.new('ShaderNodeLayerWeight'); w.inputs['Blend'].default_value = .28; t, g, x = N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeBsdfGlossy'), N.new('ShaderNodeMixShader'); t.inputs[0].default_value = lin(c or '#dff0ec'); g.inputs['Roughness'].default_value = rough or .04; L.new(w.outputs['Fresnel'], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(g.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs['Surface'])
            m = K.mat(q, '#ffffff', .1, tex=f)
        elif n == 'water': m = K.mat(q, c or '#2f8ea0', rough or .05, bump=(5, .25, .02), Transmission_Weight=.25, IOR=1.33, Coat_Weight=1.)
        elif n == 'enamel': m = K.mat(q, c or '#1f6f8b', rough or .16, Coat_Weight=.8, Coat_Roughness=.05)
        elif n == 'clay': m = K.mat(q, c or '#b0623a', rough or .72, bump=(26, .22, .02))
        elif n == 'paper': m = K.mat(q, c or '#efe2c2', rough or .85, bump=(60, .12, .004), Sheen_Weight=.15)
        elif n == 'skin': m = K.mat(q, c or '#e3c795', rough or .55, bump=(14, .15, .01), Subsurface_Weight=.1)
        elif n == 'leather': m = K.mat(q, c or '#6b2f1c', rough or .46, bump=(44, .28, .006), Coat_Weight=.1)
        elif n == 'silk': m = K.mat(q, c or '#a83248', rough or .38, bump=(90, .05, .002), Sheen_Weight=.6, Sheen_Roughness=.3)
        elif n == 'stone': m = tile(K, q, 'white_plaster_02', 1.1, c or '#d8c6a4', rough or .85, .9)
        elif n == 'plaster': m = tile(K, q, 'white_plaster_02', 1.4, c or '#efe6d4', rough or .9, .5)
        elif n == 'sand': m = tile(K, q, 'coast_sand_01', 1.0, c or '#e8c48c', rough or .95, .8)
        elif n == 'glow': m = K.mat(q, c or '#ffd28a', 1., emit=rough or 2.)
        else: m = K.mat(q, c or dict(ink='#17120e', linen='#f3e9d2', gold='#EDAD33').get(n, n), rough or .6)
        s.M[q] = m; return m
    def img(s, name, c=None, rough=.8, on='#efe2c2', ink='#2a1c12', emit=0., metal=0, gen=False, wear=0.):
        """a drawing of img/ as a material: its lines are ink on paper; a picture in colours keeps them (on=None). gen: laid on by the box of the thing, else by its UV"""
        q = f'i{name}{on}{ink}{emit}{gen}'
        if q in s.M: return s.M[q]
        im = s.K.D.images.load(f'{H}/img/{name}.png', check_existing=True)
        def f(N, L, p):
            t = N.new('ShaderNodeTexImage'); t.image = im; t.extension = 'EXTEND'; o = t.outputs[0]
            if gen: u = N.new('ShaderNodeTexCoord'); L.new(u.outputs['Generated'], t.inputs[0])
            if on: im.colorspace_settings.name = 'Non-Color'; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = lin(on); x.inputs[7].default_value = lin(ink); L.new(t.outputs[0], x.inputs[0]); o = x.outputs[2]
            L.new(o, p.inputs['Base Color'])
            if emit: L.new(o, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
        s.M[q] = s.K.mat(q, '#ffffff', rough, metal, tex=f, bump=None if emit else (60, .1, .004)); return s.M[q]
    # ---- the studio
    TOPS = dict(walnut=('dark', None), oak=('wood', None), marble=('t', 'marble_01', 2.2, '#e8e4da'), green=('t', 'marble_01', 2.2, '#4f7a5c'), slate=('t', 'concrete_wall_003', 2.0, '#4a5058'), stone=('t', 'white_plaster_02', 1.6, '#cdb488'), brick=('t', 'clay_plaster', 1.6, '#a8593c'), cloth=('t', 'rough_linen', .7, '#cdbd9c'), sand=('t', 'sand_01', 1.6, '#e0b67c'), night=('t', 'concrete_wall_003', 2.0, '#26304e'), blue=('t', 'blue_plaster_weathered', 1.8, '#6fa0b4'))
    def studio(s, dark, light, art=None, line='#EDAD33', top='walnut', R=1.75, power=1., inlay='brass', cool='#a9c8ff', key='#ffe0b0', glow=.8, lines=.34, warm=.62):
        """The backdrop: a round wall of light; the glow stands behind the thing wherever the camera goes, the drawing stays where it is."""
        K, b = s.K, s.b; s.R = R; h = lambda c: A([int(c[i:i + 2], 16) for i in (1, 3, 5)]); room = '#%02x%02x%02x' % tuple(int(v) for v in h(light) * (1 - warm) + h('#e9cfa6') * warm); K.world(room, .20)  # what metal mirrors is warmer than the wall, or brass would look green
        def f(N, L, p):
            c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-.5 * 1.15, -.64 * 1.35, 0); mp.inputs['Scale'].default_value = (1.15, 1.35, 1); g = N.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'EASE'; r.color_ramp.elements[0].color = lin(dark); r.color_ramp.elements[1].color = lin(light); r.color_ramp.elements[1].position = .85
            L.new(c.outputs['Window'], mp.inputs[0]); L.new(mp.outputs[0], g.inputs[0]); L.new(g.outputs['Fac'], r.inputs[0]); o = r.outputs[0]
            if art:
                t = N.new('ShaderNodeTexImage'); t.image = K.D.images.load(f'{H}/img/{art}.png', check_existing=True); t.image.colorspace_settings.name = 'Non-Color'; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[7].default_value = lin(line); k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = lines; L.new(t.outputs[0], k.inputs[0]); L.new(k.outputs[0], x.inputs[0]); L.new(o, x.inputs[6]); o = x.outputs[2]
            lp = N.new('ShaderNodeLightPath'); y = N.new('ShaderNodeMix'); y.data_type = 'RGBA'; y.inputs[6].default_value = lin(room); L.new(lp.outputs['Is Camera Ray'], y.inputs[0]); L.new(o, y.inputs[7]); e = N.new('ShaderNodeEmission'); e.inputs[1].default_value = glow; L.new(y.outputs[2], e.inputs[0]); L.new(e.outputs[0], N['Material Output'].inputs['Surface'])
        n, W = 96, 15.; a = np.linspace(0, TAU, n + 1); V = [(W * math.sin(q), -W * math.cos(q), z) for q in a for z in (-40., 40.)]; o = K.mesh('wall', V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], K.mat('wall', '#000000', 1, tex=f)); u = o.data.uv_layers.new(); # the drawing is a square, five of them stand around
        for i, p in enumerate(o.data.polygons):
            for l, (q, z) in zip(p.loop_indices, ((i, 0), (i + 1, 0), (i + 1, 1), (i, 1))): u.data[l].uv = ((.5 - q / n * 5), .5 + (z * 80 - 40 - 1.2) / (TAU * W / 5))
        o.visible_diffuse = o.visible_shadow = False
        q = s.TOPS[top]; tm = s.m(q[0], q[1]) if q[0] != 't' else tile(K, 'top', q[1], q[2], q[3], .5, .5, coat=.2); K.lathe('plinth', [(0, 0), (R - .05, 0), (R - .015, -.012), (R, -.045), (R, -.30), (R - .05, -.34), (R - .05, -7)], tm, 200); s.top = tm
        if inlay: s.merge('inlay', [tube(ring(R * .94, .001), .009, 6), tube(ring(R + .002, -.10), .010, 6), tube(ring(R + .002, -.255), .010, 6)], s.m(inlay))
        P = lambda *q, **k: K.area(*q, **k); L = s.L = dict(key=P((-3.6, -3.4, 4.6), (0, 0, .4), 1.7, 300 * power, key), rim=P((3.4, 3.2, 3.0), (0, 0, .5), 1.6, 260 * power, cool), back=P((-3.2, 3.6, 2.2), (0, 0, .5), 1.4, 130 * power, key), fill=P((3.8, -4.4, 1.6), (0, 0, .3), 4.5, 90 * power, room), top=P((0, 0, 6.5), (0, 0, 0), 3., 90 * power, '#fff4e2'))
        for o in L.values(): o.visible_camera = False
        q = np.random.default_rng(4); s.dust = []; me = s.D.meshes.new('d'); V, F = FK.ico(1); me.from_pydata([tuple(v * .004) for v in V], [], [tuple(map(int, f)) for f in F]); dm = K.mat('dust', '#ffe2a0', 1, emit=1.1)
        for i in range(34): p = q.uniform([-2.2, -1.6, .1], [2.2, 2.6, 3.4]); s.dust.append((K.add('dust', me, dm, loc=p), p, q.uniform(0, 6)))
        return s
    def rest(s):
        """remembers where everything stands; base(t) puts it back before each picture"""
        s.R0 = [(o, o.location.copy(), o.rotation_euler.copy(), o.scale.copy(), o.hide_render) for o in s.D.objects if o.type != 'CAMERA' and not o.name.startswith('dust')]; s.E0 = [(l, l.data.energy) for l in s.L.values()]; s.puts = getattr(s, 'puts', [])
        def base(t):
            for o, l, r, c, h in s.R0: o.location, o.rotation_euler, o.scale, o.hide_render = l, r, c, h
            for l, e in s.E0: l.data.energy = e
            for p, P in s.puts: p(P)
            for o, p, a in s.dust: o.location = (p[0] + .10 * math.sin(t * .4 + a), p[1] + .08 * math.cos(t * .33 + a), p[2] + .06 * math.sin(t * .5 + 2 * a))
        return base
    # ---- shapes
    def turn(s, name, prof, mat, seg=96, **kw): return s.K.lathe(name, prof, s.m(mat) if isinstance(mat, str) else mat, seg, **kw)
    def pot(s, name, R, h, mat, neck=.45, lip=.55, belly=.45, th=.03, foot=.5, **kw):
        """a jar turned on the wheel: outside, lip, and in again"""
        z = np.linspace(0, 1, 30); r = np.interp(z, [0, belly * .35, belly, .78, .90, 1], [foot, .86, 1., .78, neck, lip]); r = np.convolve(np.r_[r[0], r, r[-1]], [.25, .5, .25], 'same')[1:-1]; o = [(R * a, h * b) for a, b in zip(r, z)]; i = [(max(.004, R * a - th), max(th, h * b)) for a, b in zip(r[::-1], z[::-1])]; return s.turn(name, [(0, 0)] + o + i + [(0, th)], mat, **kw)
    def dish(s, name, R, h, mat, th=.025, foot=.35, **kw): t = np.linspace(0, 1, 18); o = [(R * (foot + (1 - foot) * math.sin(x * math.pi / 2)), h * x ** 1.6) for x in t]; return s.turn(name, [(0, 0)] + o + [(a - th, b + (th if b < th else 0)) for a, b in o[::-1]] + [(0, th)], mat, **kw)
    def bar(s, name, a, b, r, mat, seg=20, par=None):
        """a round bar from a to b"""
        import mathutils; a, b = A(a, float), A(b, float); l = float(np.linalg.norm(b - a)); o = s.turn(name, [(0, 0), (r * .9, 0), (r, r * .12), (r, l - r * .12), (r * .9, l), (0, l)], mat, seg, par=par); o.location = tuple(a); o.rotation_euler = mathutils.Vector(b - a).to_track_quat('Z', 'Y').to_euler(); return o
    def aim(s, o, a, b):
        """lays a bar made by bar() (its length stays) from a towards b"""
        import mathutils; o.location = tuple(map(float, a)); o.rotation_euler = mathutils.Vector(tuple(map(float, A(b, float) - A(a, float)))).to_track_quat('Z', 'Y').to_euler()
    def cut(s, name, loops, th, mat, bevel=.006, **kw): return s.K.flat(name, loops, th, bevel, s.m(mat) if isinstance(mat, str) else mat, **kw)
    def box(s, name, size, mat, bevel=.012, **kw): return s.K.box(name, size, s.m(mat) if isinstance(mat, str) else mat, bevel, **kw)
    def cord(s, P, r, mat, seg=8, **kw):
        """a cord or thread through the points P; o['put'](P) moves it (as many points as at first)"""
        P = A(P, float); o = s.merge('cord', [tube(P, r, seg)], s.m(mat) if isinstance(mat, str) else mat, **kw); s.puts = getattr(s, 'puts', [])
        def put(Q, R=r): v, _ = tube(A(Q, float), R, seg); o.data.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); o.data.update()
        s.puts.append((put, P)); return o, put
    def text(s, t, size, mat, th=.08, font='young', bevel=.008, mid=True, par=None, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0)):
        """letters cut out of metal or wood (letters.py draws them once); each letter group is one piece"""
        q = LET[f'{font}|{t}']; w = q['w']; L = [[((x - (w / 2 if mid else 0)) * size, y * size) for x, y in l] for l in q['loops']]; return s.cut('txt', L, th, mat, bevel, par=par, loc=loc, rot=rot)
    def pic(s, name, w, h, mat, par=None, loc=(0, 0, 0), rot=(0, 0, 0), curl=0., n=14, th=0.):
        """a sheet lying flat with a picture on it (its lower edge towards us); curl lifts its corners"""
        X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-h / 2, h / 2, n)); Z = curl * (np.abs(X / w * 2) ** 3 * .6 + np.abs(Y / h * 2) ** 3 * .4) + .002; o = s.K.grid(name, X, Y, Z, s.m(mat) if isinstance(mat, str) else mat, loc=loc, rot=rot, par=par); s.uv(o, n, n)
        if th: q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = th; q.offset = -1
        return o
    def uv(s, o, h, w):
        u = o.data.uv_layers.new(); i = np.zeros(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', i); u.data.foreach_set('uv', np.stack([(i % w) / (w - 1), (i // w) / (h - 1)], 1).reshape(-1).astype(np.float32)); return o
    def sheet_(s, name, n, m, mat, f, th=0., **kw):
        """a cloth or page of n by m points: f(U, V, *what) gives X, Y, Z; put(*what) moves it"""
        U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m)); o = s.K.grid(name, *f(U, V), s.m(mat) if isinstance(mat, str) else mat, **kw); s.uv(o, m, n)
        if th: q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = th; q.offset = 0
        def put(*a): o.data.vertices.foreach_set('co', np.stack(f(U, V, *a), -1).reshape(-1).astype(np.float32)); o.data.update()
        return o, put
    # ---- things
    def mound(s, H=.6, R=.8, flat=.25, par=None, loc=(0, 0, 0), c='#b98a55', seed=1., rough=1.):
        """a bare hill with a level top (flat: how wide), its foot R wide"""
        w, v = np.meshgrid(np.linspace(0, TAU, 150), np.linspace(0, 1, 70)); r = R * 1.12 * v; X, Y = r * np.cos(w), r * np.sin(w); n = lambda f: np.sin(f * X * 7 + 1.3 * np.sin(f * Y * 5 + seed)) * np.cos(f * Y * 6.3 + np.sin(f * X * 4)); t = np.clip((R * (1 + .10 * np.sin(w * 3 + seed) + .06 * np.sin(w * 5 + 2 * seed)) - r) / (R - flat), 0, 1.6); Z = H * t ** 1.15 * (1 + rough * .14 * n(1.3 / R)) + rough * H * (.035 * n(4 / R) + .018 * n(9 / R)) * np.clip(t * 2, 0, 1); e = H * .05; Z = -e * np.log(np.exp(-Z / e) + math.exp(-H / e)) - .003; return s.K.grid('mound', X, Y, Z, tile(s.K, 'rock' + c, 'white_plaster_02', .8, c, .95, 1.), par=par, loc=loc)
    def pale(s, *C):
        """walls of light limestone: from now on 'plaster' of these colours is drawn in its true colour, not browned by the photographed surface"""
        def f(c):
            def g(N, L, p): n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5.; n.inputs['Detail'].default_value = 8; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .32, .68; a = lin(c); r.color_ramp.elements[0].color = (a[0] * .70, a[1] * .66, a[2] * .60, 1); r.color_ramp.elements[1].color = a; L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .012; m = N.new('ShaderNodeTexNoise'); m.inputs['Scale'].default_value = 34.; m.inputs['Detail'].default_value = 6; L.new(m.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal'])
            return g
        for c in C: s.M['plaster' + c] = s.K.mat('pale' + c, c, .92, tex=f(c))
        return s
    def crown(s, par=None, loc=(0, 0, 0), k=1., mat='gold', gem='#a8202c'):
        """a crown with eight round points"""
        e = s.K.empty('crown', loc, par); e.scale = (k,) * 3; m = s.m(mat); s.turn('kr', [(.20, 0), (.215, 0), (.215, .07), (.20, .07), (.20, 0)], m, 80, par=e); s.merge('kb', [tube(ring(.216, z, 80), .009, 8) for z in (.006, .066)], m, par=e); V = []
        for i in range(8): a = TAU * i / 8; c, d = math.cos(a), math.sin(a); s.cut('kp', [[(-.075, 0), (.075, 0), (.030, .055), (0, .14), (-.030, .055)]], .012, m, .003, par=e, loc=(.208 * c, .208 * d, .062), rot=(math.pi / 2, 0, a + math.pi / 2)); V += [egg((.208 * c, .208 * d, .215), (.018,) * 3)]
        s.merge('ko', V, m, par=e); s.merge('kg', [egg((.218 * math.cos(a), .218 * math.sin(a), .036), (.013, .013, .016)) for a in np.linspace(0, TAU, 9)[:-1]], s.m('enamel', gem, .12), par=e); return e
    def balance(s, par=None, arm=.78, h=1.36):
        """a pair of scales; tilt(a) leans the beam (a > 0: the right side goes down) and keeps both pans level; pans: two empties to put things on"""
        B = s; K = B.K; e = K.empty('bal', (0, 0, 0), par); br = B.m('brass'); B.turn('ft', [(0, 0), (.34, 0), (.35, .03), (.28, .07), (.10, .10), (.06, .16), (.045, .22), (.045, h - .16), (.07, h - .12), (.05, h - .06), (.05, h), (0, h + .02)], br, 80, par=e); bm = K.empty('bm', (0, 0, h), e); B.cut('be', [[(-arm, .0), (-arm * .5, .055), (0, .085), (arm * .5, .055), (arm, .0), (arm * .5, -.030), (0, -.05), (-arm * .5, -.030)], circ(.022, 20)], .045, br, .008, par=bm, rot=(math.pi / 2, 0, 0)); B.bar('nd', (0, 0, .06), (0, 0, .30), .010, br, par=bm); B.turn('kn', [(0, -.05), (.05, -.045), (.05, .045), (0, .05)], 'steel', 32, par=bm, rot=(math.pi / 2, 0, 0)); pans = []
        for s_ in (-1, 1): p = K.empty('pan', (s_ * arm, 0, h), e); B.dish('pd', .36, .07, br, .012, .5, par=p, loc=(0, 0, -.86)); B.merge('pc', [tube([(0, 0, 0), (.345 * math.cos(q), .345 * math.sin(q), -.79)], .006, 5) for q in (math.pi / 2, math.pi / 2 + TAU / 3, math.pi / 2 + 2 * TAU / 3)], br, par=p); pans.append(p)
        def tilt(a): bm.rotation_euler = (0, a, 0); pans[0].location = (-arm * math.cos(a), 0, h + arm * math.sin(a)); pans[1].location = (arm * math.cos(a), 0, h - arm * math.sin(a))
        return pans, tilt, e
    def steam(s, w=.5, h=.8, par=None, loc=(0, 0, 0), k=.5, seed=0., col='#fff4e6'):
        """warm steam standing over a cup or a pot, seen from the front; put(t) lets it rise"""
        K = s.K; hold = []
        def f(N, L, p):
            c = N.new('ShaderNodeTexCoord'); x = N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['UV'], x.inputs[0]); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.3 * w / .5, 1.5 * h / .8, 1.); L.new(c.outputs['UV'], mp.inputs[0]); hold.append(mp); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.5; n.inputs['Detail'].default_value = 3.; n.inputs['Distortion'].default_value = 1.4; L.new(mp.outputs[0], n.inputs['Vector'])
            def r(o, a, b, v0=0., v1=1.): q = N.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; [setattr(q.inputs[i], 'default_value', v) for i, v in ((1, a), (2, b), (3, v0), (4, v1))]; L.new(o, q.inputs[0]); return q.outputs[0]
            def mul(a, b): q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; L.new(a, q.inputs[0]); L.new(b, q.inputs[1]) if hasattr(b, 'links') else setattr(q.inputs[1], 'default_value', b); return q.outputs[0]
            a = mul(mul(mul(r(x.outputs[0], 0., .42), r(x.outputs[0], .58, 1., 1., 0.)), mul(r(x.outputs[1], 0., .16), r(x.outputs[1], .30, 1., 1., 0.))), mul(r(n.outputs[0], .40, .72), k)); t, e, m = N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeEmission'), N.new('ShaderNodeMixShader'); e.inputs[0].default_value = lin(col); e.inputs[1].default_value = .75; L.new(a, m.inputs[0]); L.new(t.outputs[0], m.inputs[1]); L.new(e.outputs[0], m.inputs[2]); L.new(m.outputs[0], N['Material Output'].inputs['Surface'])
        o, _ = s.sheet_('steam', 9, 14, K.mat('steam%s%s' % (seed, loc), '#ffffff', 1, tex=f), lambda U, V: ((U - .5) * w * (.55 + .45 * V), .03 * np.sin(V * 5 + seed), V * h), par=par, loc=loc); o.visible_shadow = o.visible_glossy = False
        def put(t): hold[0].inputs['Location'].default_value = (seed + .06 * math.sin(t), -.42 * t * 1.5, .16 * t + seed)
        put(0.); return put
    def fire(s, loc=(0, 0, 0), h=.5, n=7, r=.16, power=60., par=None, seed=1):
        """a wood fire: tongues of flame that sway, tear and close again; put(t, k)"""
        e = s.K.empty('fire', loc, par); q = np.random.default_rng(seed); M, S_ = 26, 14; z, a = np.linspace(0, 1, M), np.linspace(0, TAU, S_, endpoint=False); T_ = []
        for i in range(n): w, d = q.uniform(0, TAU), r * math.sqrt((i + .3) / n); T_.append((d * math.cos(w), d * math.sin(w), h * (1.1 - .55 * d / r) * q.uniform(.75, 1.05), q.uniform(0, 9)))
        def f(N, L, p):
            c = N.new('ShaderNodeTexCoord'); g = N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'], g.inputs[0]); y = N.new('ShaderNodeMapRange'); y.inputs[2].default_value = h * 1.05; L.new(g.outputs['Z'], y.inputs[0]); w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; m = N.new('ShaderNodeMath'); m.operation = 'MULTIPLY_ADD'; m.inputs[1].default_value = .55; L.new(w.outputs['Facing'], m.inputs[0]); L.new(y.outputs[0], m.inputs[2]); r_ = N.new('ShaderNodeValToRGB'); E = r_.color_ramp.elements; E[0].color = lin('#ffd24a'); E[1].color = lin('#f07800'); E[1].position = 1.; E.new(.32).color = lin('#ffb81e'); E.new(.66).color = lin('#ff9500'); L.new(m.outputs[0], r_.inputs[0]); em = N.new('ShaderNodeEmission'); L.new(r_.outputs[0], em.inputs[0]); st = N.new('ShaderNodeMapRange'); st.inputs[2].default_value = 1.2; st.inputs[3].default_value = 1.5; st.inputs[4].default_value = .55; L.new(m.outputs[0], st.inputs[0]); L.new(st.outputs[0], em.inputs[1])
            al = N.new('ShaderNodeMapRange'); al.interpolation_type = 'SMOOTHSTEP'; al.inputs[1].default_value = .35; al.inputs[2].default_value = 1.; al.inputs[3].default_value = .60; al.inputs[4].default_value = 0.; L.new(m.outputs[0], al.inputs[0]); tr = N.new('ShaderNodeBsdfTransparent'); ms = N.new('ShaderNodeMixShader'); L.new(al.outputs[0], ms.inputs[0]); L.new(tr.outputs[0], ms.inputs[1]); L.new(em.outputs[0], ms.inputs[2]); L.new(ms.outputs[0], N['Material Output'].inputs['Surface'])
        def co(t, k=1.):
            P = []
            for x, y, H_, b in T_: H = H_ * k * (.82 + .16 * math.sin(t * 7.3 + b * 5) + .10 * math.sin(t * 12.1 + b * 3)); R = H_ * k * .24 * np.sin(np.pi * z ** .62) ** .9 * (1 + .22 * np.sin(z * 8 - t * 9 + b)) + .0005; cx = x * (1 - .45 * z) + H * z ** 1.4 * .20 * np.sin(z * 4.5 - t * 6 + b); cy = y * (1 - .45 * z) + H * z ** 1.4 * .14 * np.cos(z * 4 - t * 5.2 + 2 * b); P.append(np.stack([cx[:, None] + R[:, None] * np.cos(a), cy[:, None] + R[:, None] * np.sin(a), np.repeat((H * z)[:, None], S_, 1)], -1).reshape(-1, 3))
            return P
        i, j = np.meshgrid(np.arange(M - 1), np.arange(S_), indexing='ij'); v = lambda i, j: i * S_ + j % S_; F = np.concatenate([np.stack([v(i, j), v(i, j + 1), v(i + 1, j + 1)], -1).reshape(-1, 3), np.stack([v(i, j), v(i + 1, j + 1), v(i + 1, j)], -1).reshape(-1, 3)]); o = s.merge('fl', [(p_, F) for p_ in co(0.)], s.K.mat('fire', '#ff8a2a', 1, tex=f), par=e); o.visible_shadow = False; p = s.K.point((0, 0, h * .55), power, '#ff9a3e', .10, par=e)
        def put(t, k=1.): o.data.vertices.foreach_set('co', np.concatenate(co(t, max(.001, k))).reshape(-1).astype(np.float32)); o.data.update(); p.data.energy = power * k * (.85 + .1 * math.sin(t * 11) + .07 * math.sin(t * 17.3))
        put(0.); return put
    def sack(s, name, r=.24, h=.42, c='#d8bd8a', par=None, loc=(0, 0, 0), rot=(0, 0, 0), fill=None, seed=1):
        """a sack of rough cloth, open at the top; fill: the colour of what is in it (beans, grains)"""
        q = np.random.default_rng(seed); a = q.uniform(0, TAU, 4); m = tile(s.K, 'sk' + c, 'hessian_230', .35, c, .95, 1.2); U, V = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, 1, 26)); R = r * np.interp(V, [0, .06, .30, .62, .84, .93, 1.], [.70, .92, 1.06, 1., .90, 1.02, .98]) * (1 + .07 * np.sin(3 * U + a[0] + 2 * V) + .05 * np.sin(5 * U + a[1] - 3 * V) + .035 * np.sin(11 * U + a[2] + 2.2 * np.sin(V * 5)) * (.4 + V) + .02 * np.sin(17 * U + a[3] - V * 6)); e = s.K.empty(name, loc, par); e.rotation_euler = rot; o = s.K.grid('sk', R * np.cos(U), R * np.sin(U), V * h + .035 * np.sin(4 * U + a[3]) * V ** 3 + .015 * np.sin(9 * U + a[1]) * V ** 4, m, par=e); x = o.modifiers.new('t', 'SOLIDIFY'); x.thickness = .014
        if fill: p = [(math.sqrt(i / 170) * r * .92, i * 2.39996) for i in range(170)]; s.merge('bn', [egg((d * math.cos(b), d * math.sin(b), h * .88 + .05 * (1 - (d / r) ** 2) + q.uniform(-.004, .008)), (.024, .017, .013)) for d, b in p], s.m(fill, None, .35), par=e); s.turn('bb', [(0, h * .90), (r * .90, h * .86), (r * .90, h * .5), (0, h * .5)], s.m(fill, None, .5), 40, par=e)
        return e
    def cup(s, r=.17, h=.17, c='#efe6d2', line='#2a5d7c', fill='#1c0d06', par=None, loc=(0, 0, 0), k=1.):
        """a small cup without a handle, filled"""
        e = s.K.empty('cup', loc, par); e.scale = (k,) * 3; z = np.linspace(0, 1, 16); w = lambda x: r * (.44 + .56 * x ** .55); m = s.m('enamel', c, .2); s.turn('cu', [(0, .012), (r * .40, .012), (r * .42, 0), (r * .47, 0), (r * .46, .02)] + [(w(x), .02 + (h - .02) * x) for x in z] + [(w(x) - .014, .02 + (h - .02) * x) for x in z[::-1][:-1]] + [(0, .035)], m, 72, par=e); L = s.m('enamel', line, .25); [s.turn('cl', [(w(x) - .003, .02 + (h - .02) * x - d), (w(x) + .0025, .02 + (h - .02) * x - d), (w(x + .01) + .0025, .02 + (h - .02) * x + d), (w(x) - .003, .02 + (h - .02) * x + d)], L, 72, par=e) for x, d in ((.86, .006), (.30, .009))]
        if fill: s.turn('cf', [(0, h * .84), (w(.82) - .012, h * .84), (w(.82) - .012, h * .80), (0, h * .80)], s.K.mat('cof' + fill, fill, .22, Specular_IOR_Level=.25), 60, par=e)
        return e
    def book(s, w=.62, d=.86, h=.14, c='#7a2e22', par=None, loc=(0, 0, 0), rot=(0, 0, 0), bands=True, title=None, clasp=False):
        """a closed book lying on its back cover; its spine is on the left"""
        e = s.K.empty('book', loc, par); e.rotation_euler = rot; L = s.m('leather', c); s.box('pages', (w * .95, d * .94, h * .80), 'paper', .004, par=e, loc=(.012, 0, h / 2)); [s.box('cover', (w, d, h * .10), L, .006, par=e, loc=(0, 0, z)) for z in (h * .05, h * .95)]
        s.cut('spine', [circ(h / 2, 20, (0, 0), math.pi / 2, 3 * math.pi / 2, 1.) + [(.012, -h / 2), (.012, h / 2)]], d, L, .002, par=e, loc=(-w / 2, 0, h / 2), rot=(math.pi / 2, 0, 0)).scale = (.5, 1, 1)
        if bands: s.merge('gilt', [tube([(x * (w / 2 - .04), y * (d / 2 - .04), h + .001) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .004, 5), tube(np.stack([w * .16 * np.cos(np.linspace(0, TAU, 40)), d * .16 * np.sin(np.linspace(0, TAU, 40)), 0 * np.linspace(0, 1, 40) + h + .001], 1), .004, 5)], s.m('gold'), par=e)
        if clasp: s.box('clasp', (.10, .09, h * 1.12), 'brass', .01, par=e, loc=(w / 2 - .02, 0, h / 2))
        return e
    def open_(s, w=.78, d=1.02, h=.10, left=None, right=None, c='#6b2f1c', par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
        """an open book: two blocks of pages that fall away from the middle, a picture of img/ on each; e['L'], e['R'] are the two upper pages. turn(o, k) lets a leaf turn"""
        e = s.K.empty('open', loc, par); e.rotation_euler = rot; n, m = 26, 8; pz = lambda u, H=h: H * (.55 + .75 * np.sin(np.clip(u, 0, 1) * math.pi) ** .8 * (1 - .55 * u) - .25 * u) * (u > -1); s.box('cv', (2 * w + .06, d + .06, .02), s.m('leather', c), .008, par=e, loc=(0, 0, .010)); paper = s.m('paper')
        for k, im in ((-1, left), (1, right)):
            u = np.linspace(0, 1, n); U, Y = np.meshgrid(u, np.linspace(-d / 2, d / 2, m)); X = k * U * w; o = s.K.grid('page', X if k > 0 else X[:, ::-1], Y, (pz(U) if k > 0 else pz(U)[:, ::-1]) + .02, s.img(im) if im else paper, par=e); s.uv(o, m, n); e['L' if k < 0 else 'R'] = o.name
            top = [(k * x * w, float(pz(x)) + .0185) for x in u]; s.cut('block', [[(top[0][0], .02)] + top + [(top[-1][0], .02)]], d * .995, paper, 0, par=e, rot=(math.pi / 2, 0, 0))
        s.pz = pz; return e
    def leaf(s, w=.78, d=1.02, h=.10, a=None, par=None):
        """a leaf of open_ that turns: put(k) with k from 0 (right) to 1 (left)"""
        pz = s.pz
        def f(U, V, k=0.): t = math.pi * k; b = .55 * math.sin(t); th = t + b * (U - .5) * 1.2; X = np.cumsum(np.cos(th), 1) / U.shape[1] * w; Z = np.cumsum(np.sin(th), 1) / U.shape[1] * w; z0 = pz(U, h) + .024; return X, (V - .5) * d, np.maximum(Z + z0 * abs(math.cos(t)) + h * .55 * (1 - abs(math.cos(t))), z0)
        return s.sheet_('leaf', 26, 8, s.img(a) if a else 'paper', f, par=par)
    def phone(s, img=None, par=None, loc=(0, 0, 0), rot=(0, 0, 0), k=1., emit=1.4, mat=None):
        """a phone of today lying on its back; e.scr is its picture"""
        e = s.K.empty('phone', loc, par); e.rotation_euler = rot; e.scale = (k,) * 3; s.cut('body', [rect(.74, 1.52, r=.10)], .06, s.K.mat('pb', '#1a1c20', .3, .6) if 'pb' not in s.M else s.M['pb'], .012, par=e, loc=(0, 0, .042)); o = s.K.mesh('scr', [(x, y, .0862) for x, y in rect(.70, 1.48, r=.08)], [tuple(range(32))], s.K.mat('off', '#050608', .06), smooth=False, par=e)
        if img or mat:
            o.data.materials.clear(); o.data.materials.append(mat or s.img(img, on=None, rough=.1, emit=emit)); u = o.data.uv_layers.new()
            for l in o.data.loops: x, y, _ = o.data.vertices[l.vertex_index].co; u.data[l.index].uv = (x / .70 + .5, y / 1.48 + .5)
        return e
    def lamp(s, loc=(0, 0, 0), k=2.6, power=18., rot=0., par=None, on=True):
        """the old clay oil lamp and its flame"""
        e = s.K.empty('lamp', loc, par); e.rotation_euler = (0, 0, rot); e.scale = (k,) * 3; s.K.siraj(par=e)
        if on: f = s.K.flame('fl', loc=(.0715, 0, .0375), par=e); p = s.K.point((.0715, 0, .068), power, '#ffb45e', .02 * k, par=e); s.fl = getattr(s, 'fl', []) + [(e, p)]
        return e
    def coin(s, loc=(0, 0, 0), r=.10, mat='gold', par=None, rot=(0, 0, 0)): return s.turn('coin', [(0, 0), (r * .96, 0), (r, .006), (r, .022), (r * .96, .028), (r * .88, .028), (r * .86, .022), (0, .022)], mat, 48, loc=loc, rot=rot, par=par)
    def leaf_(s, name, L, W, mat, par=None, loc=(0, 0, 0), rot=(0, 0, 0), bend=.15, n=9):
        """one leaf of a plant, from its stalk along x"""
        x = np.linspace(0, 1, n); w = W * np.sin(np.pi * x ** .8) ** .9; X = np.stack([x * L] * 3); Y = np.stack([-w / 2, 0 * w, w / 2]); Z = np.stack([bend * np.sin(x * 2.2) * L + .12 * w, bend * np.sin(x * 2.2) * L, bend * np.sin(x * 2.2) * L + .12 * w]); return s.K.grid(name, X, Y, Z, mat, par=par, loc=loc, rot=rot)
    def fly(s, o, P, k):
        """o goes along the points P, k from 0 to 1"""
        q = A(bez(*P)); k = float(np.clip(k, 0, 1)) * 11; o.location = tuple(float(np.interp(k, range(12), q[:, i])) for i in range(3))
    def drops(s, n, r, mat, sub=1, stretch=1.):
        """n small balls in one piece; put(P, k) moves them (k: size of each, 0 hides)"""
        V, F = FK.ico(sub); V = V * (r, r, r * stretch); P0 = np.tile((0., 0., -30.), (n, 1)); o = s.merge('drops', [(V + p, F) for p in P0], s.m(mat) if isinstance(mat, str) else mat); s.puts = getattr(s, 'puts', [])
        def put(P, k=1.): k = np.broadcast_to(np.asarray(k, float), (n,)); P = np.where(k[:, None] > .001, A(P, float), (0., 0., -30.)); o.data.vertices.foreach_set('co', (V[None] * k[:, None, None] + P[:, None]).reshape(-1).astype(np.float32)); o.data.update()
        s.puts.append((put, P0)); return put
    def bush(s, name, c, r, mat, n=260, leaf=.05, seed=1, **kw):
        """leaves on a loose ball: a bush, the crown of a tree"""
        q = np.random.default_rng(seed); r = np.broadcast_to(A(r, float), (3,)); d = FK.ball(q, n); p = A(c, float) + d * r * q.uniform(.55, 1.05, (n, 1)); u = np.cross(d, q.normal(size=(n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; w = np.cross(d, u) * .45 + d * .5; l = leaf * q.uniform(.7, 1.3, (n, 1)); v = np.stack([p, p + u * l * .5 + w * l * .32, p + u * l, p + u * l * .5 - w * l * .32], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 4; return s.merge(name, [(v, np.concatenate([i + (0, 1, 2), i + (0, 2, 3)]))], mat, smooth=False, **kw)
    def house(s, loc, w, d, h, c='#ead6b0', floors=1, par=None, lit=True, dome=False, win=.10):
        """a house of clay: flat roof with an edge, small arched windows (one opening each, never a cross)"""
        e = s.K.empty('house', loc, par); m = s.m('plaster', c); s.box('hb', (w, d, h), m, .012, par=e, loc=(0, 0, h / 2)); s.merge('hr', [brick((w + .03, .03, .06), (0, k * (d / 2), h + .02)) for k in (-1, 1)] + [brick((.03, d, .06), (k * w / 2, 0, h + .02)) for k in (-1, 1)], m, par=e); g = s.m('glow', '#ffc46a', 2.6) if lit else s.m('#2a2016')
        for i in range(floors):
            for x in np.linspace(-w / 2, w / 2, max(2, int(w / win / 2.4)) + 2)[1:-1]: s.cut('wn', [[(-win * .3, -win * .55), (win * .3, -win * .55), (win * .3, win * .3), (0, win * .68), (-win * .3, win * .3)]], .012, g, 0, par=e, loc=(float(x), -d / 2 - .002, h * (i + .62) / floors), rot=(math.pi / 2, 0, 0))
        if dome: s.turn('hd', [(w * .42, 0), (w * .43, .03), (w * .40, w * .20), (w * .28, w * .38), (w * .10, w * .48), (0, w * .50)], m, 48, par=e, loc=(0, 0, h))
        return e
    def nought(s, r=.4, mat='brass', th=.12, par=None, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0)):
        """the small circle: round outside, a little oval inside, so that it can roll"""
        return s.cut('zero', [circ(r, 90), circ(r * .56, 80, k=1.36)], th, mat, .012, par=par, loc=loc, rot=rot)

# ---- things that more than one film needs
TE = '#1f6a70'
def pillow(B, w, d, h, m, par=None, loc=(0, 0, 0), rot=(0, 0, 0)): V_, F_ = FK.ico(4); Q = np.sign(V_) * np.abs(V_) ** A((.42, .42, .8)); o = B.merge('pi', [(Q * (w / 2, d / 2, h / 2), F_)], m, par=par, loc=loc); o.rotation_euler = rot; return o
def arch(w, h, n=24): return [(-w, 0), (w, 0), (w, h)] + [(w * math.cos(t), h + w * 1.25 * math.sin(t) ** .8) for t in np.linspace(0, math.pi, n)[1:-1]] + [(-w, h)]
def covered(B, par=None, loc=(0, 0, 0), k=1., c='#f0e6d0', line=TE, fill='#c98a3a'):
    """a bowl with its own cover: (bowl, cover)"""
    e = B.K.empty('cb', loc, par); e.scale = (k,) * 3; m, L = B.m('enamel', c, .25), B.m('enamel', line, .25); x = np.linspace(0, 1, 18); w = lambda z: .10 + .20 * np.sin(z * 1.45) ** .8
    B.turn('bo', [(0, .02), (.09, .02), (.095, 0), (.115, 0), (.11, .03)] + [(w(z), .03 + .20 * z) for z in x[1:]] + [(w(z) - .016, .03 + .20 * z) for z in x[::-1]] + [(0, .05)], m, 80, par=e); [B.turn('bl', [(w(z) - .004, .03 + .2 * z - d), (w(z) + .003, .03 + .2 * z - d), (w(z + .01) + .003, .03 + .2 * z + d), (w(z) - .004, .03 + .2 * z + d)], L, 80, par=e) for z, d in ((.88, .008), (.40, .005))]; fill and B.turn('bs', [(0, .185), (w(.78) - .012, .185), (w(.78) - .012, .16), (0, .16)], B.K.mat('sou' + fill, fill, .25), 60, par=e)
    c_ = B.K.empty('co', (0, 0, .23), e); B.turn('cv', [(0, .135), (.06, .13), (.15, .105), (.24, .055), (.30, .012), (.305, 0), (.285, 0), (.22, .045), (.13, .09), (0, .115)], m, 80, par=c_); B.turn('ck', [(0, .13), (.02, .13), (.018, .155), (.036, .175), (.034, .20), (0, .21)], L, 40, par=c_); B.merge('cl', [tube(ring(.262, .042, 80), .005, 6)], L, par=c_); return e, c_
def turban(B, par=None, loc=(0, 0, 0), k=1.):
    """a sultan's turban: white cloth wound round a red cap, one jewel"""
    e = B.K.empty('tu', loc, par); e.scale = (k,) * 3; w = B.K.mat('tw', '#f4ecdc', .75, Sheen_Weight=.5); t = np.linspace(0, TAU, 80); P = []
    for i in range(15): u = i / 14; r = .200 + .030 * math.sin(math.pi * min(1, u * 1.5)) - .125 * u ** 1.6; z = .045 + .215 * u; a = i * 2.2; q = .040 - .008 * u; P.append(tube(np.stack([r * np.cos(t), r * np.sin(t), z + r * .26 * np.cos(t - a)], 1), q, 12))
    B.merge('tw', P, w, par=e); B.turn('tc', [(0, .10), (.15, .12), (.11, .28), (.06, .345), (0, .36)], B.K.mat('tr', '#a02431', .7, Sheen_Weight=.7), 50, par=e); B.merge('tg', [egg((0, -.272, .12), (.032, .018, .042))], B.m('enamel', '#0f7a5a', .1), par=e); B.merge('tb', [tube([(.040 * math.cos(a), -.268, .12 + .052 * math.sin(a)) for a in np.linspace(0, TAU, 40)], .008, 8)] + [egg((0, -.262, .195 + .028 * j), (.010 + .003 * (j == 3),) * 3) for j in range(4)], B.m('gold'), par=e); return e
def cushion(B, par=None, loc=(0, 0, 0), w=.62, d=.50, h=.18, c='#8c1c2c', dent=0.):
    V_, F_ = FK.ico(5); Q = np.sign(V_) * np.abs(V_) ** A((.42, .42, .8)); P = Q * (w / 2, d / 2, h / 2) + (0, 0, h / 2); P[:, 2] -= dent * (P[:, 2] > h / 2) * np.exp(-((P[:, 0] / .17) ** 2 + (P[:, 1] / .15) ** 2)); e = B.K.empty('cu', loc, par); B.merge('cs', [(P, F_)], B.K.mat('cus' + c, c, .55, Sheen_Weight=.9), par=e); x = np.linspace(0, TAU, 100); f = lambda v: np.sign(v) * np.abs(v) ** .42; B.cord(np.stack([w / 2 * f(np.cos(x)), d / 2 * f(np.sin(x)), h / 2 + 0 * x], 1), .010, 'gold', 8, par=e); [B.merge('ta', [egg((sx * w * .45, sy * d * .45, h / 2 - .02), (.022, .022, .035))], B.m('gold'), par=e) for sx in (-1, 1) for sy in (-1, 1)]; return e
def helmet(B, par=None, loc=(0, 0, 0), k=1.): e = B.K.empty('he', loc, par); e.scale = (k,) * 3; x = np.linspace(0, 1, 24); B.turn('hb', [(.20, 0), (.212, 0)] + [(.21 * math.cos(z * math.pi / 2) ** .62 + .004, .02 + .30 * z ** 1.15) for z in x[:-1]] + [(.014, .33), (.010, .40), (0, .405)], B.m('steel'), 80, par=e); B.merge('hr', [tube(ring(.213, z, 80), .009, 8) for z in (.012, .075)], B.m('brass'), par=e); B.box('hn', (.034, .012, .17), 'brass', .004, par=e, loc=(0, -.216, .0)); B.merge('hs', [egg((.214 * math.cos(a), .214 * math.sin(a), .044), (.011,) * 3) for a in np.linspace(0, TAU, 17)[:-1]], B.m('gold'), par=e); return e
def palm(B, loc, h=.6, k=.34, par=None, seed=1):
    q = np.random.default_rng(seed); e = B.K.empty('pm', loc, par); s = np.linspace(0, 1, 14); lean = .05 * q.uniform(-1, 1); B.merge('pt', [tube(np.stack([lean * s ** 2, 0 * s, h * s], 1), .022 - .008 * s, 8)], B.m('#8a6238', rough=.8), par=e); g = B.m('#4f7a3a', rough=.6); [B.leaf_('pl', k * q.uniform(.85, 1.1), .075, g, par=e, loc=(lean, 0, h), rot=(0, -.45 + .25 * (i % 3), TAU * i / 13), bend=-.32) for i in range(13)]; return e
def arches(B, n=3, par=None, loc=(0, 0, 0), r=.25):
    """horseshoe arches with red and white stones on marble columns, as in the great mosque of Cordoba"""
    e = B.K.empty('arch', loc, par); red, wh, mb = B.m('#a8432a', rough=.8), B.m('#efe0c0', rough=.8), B.m('#d9cdb8', rough=.35); R1, R0, h = r * 1.42, r, .62; S_ = {0: [], 1: []}; w = 2 * r * 1.43; a0 = math.radians(-24); N_ = 17
    def stone(c, a, b, z): P = [(c + rr * math.cos(t), z + rr * math.sin(t)) for rr, ts in ((R0, np.linspace(a, b, 5)), (R1, np.linspace(b, a, 5))) for t in ts]; return P
    for i in range(n):
        c = (i - (n - 1) / 2) * w
        for j in range(N_): a, b = a0 + (math.pi - 2 * a0) * j / N_, a0 + (math.pi - 2 * a0) * (j + 1) / N_; S_[j % 2].append(stone(c, a, b, h + .16))
    [B.cut('as', S_[k], .16 + .004 * k, (red, wh)[k], .004, par=e, rot=(math.pi / 2, 0, 0), loc=(0, .08, 0)) for k in (0, 1)]
    for i in range(n + 1): x = (i - n / 2) * w; B.turn('co', [(0, 0), (.085, 0), (.085, .03), (.055, .05), (.050, h - .10), (.055, h - .09), (.085, h - .02), (.095, h), (0, h)], mb, 40, par=e, loc=(x, 0, 0)); B.box('im', (.18, .18, .07), wh, .006, par=e, loc=(x, 0, h + .03))
    B.box('wl', (n * w + .30, .15, .16), wh, .006, par=e, loc=(0, 0, h + .16 + R1 + .06)); return e
def quill(B, col, par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """a pen made of a feather; its point is at 0"""
    K = B.K; e = K.empty('pen', loc, par); e.rotation_euler = rot; x = np.linspace(0, 1, 14); o = .12 * 2.2 * .30; B.cord([(0, 0, 0), (-o * .5, 0, .15)] + [(-o - .12 * .74 * math.sin(2.2 * v), -.004, .30 + .74 * v) for v in x[:12]], .009, B.m('#e9dfc4', rough=.4), par=e); B.leaf_('pf', .74, .20, B.img('f-feather', on=col[0], ink=col[1], rough=.7), par=e, loc=(-o, 0, .30), rot=(0, -math.pi / 2, 0), bend=.12, n=18); return e

SP = ('#6b2f1c', '#1f4f58', '#7a1f2b', '#33502c', '#8a5a1c', '#3a2a5c')  # leather of old books
def case(B, par=None, loc=(0, 0, 0), w=.8, h=1.2, d=.2, rows=5, seed=1, cols=SP, wood='wood', rot=0., fill=1., gap=None):
    """a shelf full of books: (shelf, its rows; a row is a list of pieces, so that it can be emptied); gap: (row, from, to) stays free"""
    q = np.random.default_rng(seed); e = B.K.empty('case', loc, par); e.rotation_euler = (0, 0, rot); t = .024; rh = (h - t) / rows; R = []; m = B.m(wood)
    B.merge('cw', [brick((t, d, h), (s * (w - t) / 2, 0, h / 2)) for s in (-1, 1)] + [brick((w, d, t), (0, 0, t / 2 + rh * r)) for r in range(rows + 1)] + [brick((w, .012, h), (0, d / 2, h / 2))], m, par=e, smooth=False)
    for r in range(rows):
        x = -w / 2 + t + .004; G, g = {}, []
        while x < w / 2 - t - .05:
            bw = q.uniform(.022, .052); bh = (rh - t) * q.uniform(.68, .92)
            if gap and gap[0] == r and gap[1] < x + bw and x < gap[2]: x = gap[2]; continue
            if q.uniform() < fill: c = int(q.integers(len(cols))); G.setdefault(c, []).append(brick((bw - .003, d * .78, bh), (x + bw / 2, -.006, t + r * rh + bh / 2))); g += [brick((bw - .001, .003, .004), (x + bw / 2, -.006 - d * .39, t + r * rh + bh * f)) for f in (.2, .8)]
            x += bw
        R.append([B.merge('cb', P, B.m('leather', cols[c]), par=e, smooth=False) for c, P in G.items()] + ([B.merge('cg', g, B.m('gold'), par=e, smooth=False)] if g else []))
    return e, R
def ladder(B, par=None, loc=(0, 0, 0), h=1.2, w=.20, lean=.22, rot=0.): e = B.K.empty('lad', loc, par); e.rotation_euler = (0, 0, rot); [B.bar('ls', (s * w / 2, 0, 0), (s * w / 2, lean, h), .012, 'oak', par=e) for s in (-1, 1)]; [B.bar('lr', (-w / 2, lean * z, h * z), (w / 2, lean * z, h * z), .009, 'oak', par=e) for z in np.linspace(.08, .94, max(4, int(h / .13)))]; return e
def spread(B, w=.5, d=.7, h=.05, left=None, right=None, c='#6b2f1c', par=None, loc=(0, 0, 0), rot=0.):
    """a book lying open, its two sides flat (so that a line can be uncovered on it)"""
    e = B.K.empty('spr', loc, par); e.rotation_euler = (0, 0, rot); B.box('sc', (2 * w + .05, d + .05, .012), B.m('leather', c), .004, par=e, loc=(0, 0, .006)); [B.box('sp', (w - .006, d, h), 'paper', .010, par=e, loc=(s * w / 2, 0, .012 + h / 2)) for s in (-1, 1)]; [m and B.pic('si', w - .03, d - .02, m, par=e, loc=(s * w / 2, 0, h + .013)) for s, m in ((-1, left), (1, right))]; return e
class Lines:
    """lines of writing that appear as if a pen wrote them: strips of bare paper lie over them and get shorter. L: [(left, right, y, height)] on the page, rtl: Arabic"""
    def __init__(s, B, L, z, par=None, on='#efe2c2', rtl=True): s.L, s.z, s.rtl = L, z, rtl; m = B.m(on, rough=.8); s.O = [B.box('ln', (b - a, h, .0015), m, 0, par=par, loc=((a + b) / 2, y, z)) for a, b, y, h in L]
    def put(s, k):
        """k from 0 (nothing written) to 1; gives the place of the pen's point"""
        n = len(s.L); p = None
        for i, (o, (a, b, y, h)) in enumerate(zip(s.O, s.L)):
            q = 1 - min(1., max(0., k * n - i)); show_(o, q > .004); o.scale = (max(q, .004), 1, 1); o.location.x = a + (b - a) * q / 2 if s.rtl else b - (b - a) * q / 2
            if 0 < q <= 1 and p is None: p = (a + (b - a) * q if s.rtl else b - (b - a) * q, y, s.z)
        return p or (s.L[-1][0] if s.rtl else s.L[-1][1], s.L[-1][2], s.z)
def pen(B, par=None, c='#c8a45c', lean=(.16, .10, .44), r=.012): e = B.K.empty('pen', (0, 0, 0), par); B.bar('pn', (lean[0] * .1, lean[1] * .1, lean[2] * .1), lean, r, B.m(c, rough=.55), par=e); B.merge('pt', [tube(np.linspace((0, 0, 0), A(lean) * .11, 5), np.linspace(.002, r, 5), 10)], B.m('#2a1c12', rough=.4), par=e); return e
def spl(P, n=120):
    """a smooth line through all the points P"""
    P = A(P, float); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); m = len(P) - 1; u = np.linspace(0, m - 1e-6, n); i = u.astype(int); t = (u - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]; return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
def part(P, a, b, n=None): n = n or len(P); g = np.linspace(a, max(a + .002, b), n) * (len(P) - 1); return np.stack([np.interp(g, np.arange(len(P)), P[:, i]) for i in range(3)], 1)  # the piece of a line from a to b (0 to 1), with n points
# ---- the toy lamb of wood and wool (pox, surgery)
def face(B, par, loc=(0, 0, 0), tilt=-.55, awake=False, k=1.):
    """the head of a toy lamb of wood and wool, looking at us; returns it and four lots of red spots"""
    e = B.K.empty('fa', loc, par); e.rotation_euler = (tilt, 0, 0); e.scale = (k,) * 3; wo, fu, bl = B.m('#f3e7d3', rough=.6), B.K.mat('wool', '#fbf5ea', .95, Sheen_Weight=.8, bump=(60, .8, .01)), B.m('#2a1c18', rough=.35); q = np.random.default_rng(7); B.merge('hd', [egg((0, 0, 0), (.088, .098, .098)), egg((0, -.060, -.030), (.056, .058, .048))], wo, par=e); d = FK.ball(q, 60); d = d[(d[:, 1] > -.15) | (d[:, 2] > .62)]; B.merge('wl', [egg(tuple(v * (.088, .098, .102)), (.034, .034, .034)) for v in d if v[2] > -.5], fu, par=e); [B.merge('er', [egg((s * .125, .0, .030), (.052, .020, .026))], wo, par=e) for s in (-1, 1)]
    for s in (-1, 1): awake and B.merge('ey', [egg((s * .040, -.088, .026), (.011, .008, .013))], bl, par=e); awake or B.merge('ey', [tube([(s * .040 + .017 * math.cos(t), -.0905 + .004 * abs(math.cos(t)), .024 - .011 * math.sin(t)) for t in np.linspace(0, math.pi, 12)], .0032, 6)], bl, par=e)
    B.merge('no', [egg((0, -.116, -.020), (.012, .007, .008))], bl, par=e); P = [(-.055, .058, 0), (.030, .066, 0), (.0, .040, 1), (-.022, .076, 2), (.060, .036, 1), (-.070, .010, 2), (.074, .002, 3), (-.034, -.020, 1), (.034, -.022, 3), (.012, .072, 3), (-.012, .012, 0), (.052, .062, 2), (-.046, .034, 3), (.020, .018, 2), (-.030, -.052, 3), (.024, -.056, 0)]; G = [[], [], [], []]
    for x, z, g in P:
        c, r = ((0, 0, 0), (.088, .098, .098)); y = -r[1] * math.sqrt(max(.05, 1 - (x / r[0]) ** 2 - (z / r[2]) ** 2)); m = 1 - (x / .056) ** 2 - ((z + .030) / .048) ** 2; y = min(y, -.060 - .058 * math.sqrt(m)) if m > 0 else y; G[g].append(egg((x, y - .001, z), (.0095, .005, .0095)))
    red = B.m('#c4161c', rough=.5); return e, [B.merge('sp', g, red, par=e) for g in G]
def bow(B, par, loc, k=1.): e = B.K.empty('bo', loc, par); e.scale = (k,) * 3; m = B.K.mat('bw', '#2f6fae', .5, Sheen_Weight=.5); [B.sheet_('bw', 30, 6, m, lambda U, V, s=s: (s * (.008 + .062 * np.sin(U * math.pi)), -.004 + .010 * np.sin(U * TAU), (V - .5) * .030 + .026 * np.sin(U * TAU)), th=.003, par=e) for s in (-1, 1)]; B.merge('bk', [egg((0, -.006, 0), (.014, .012, .014))], m, par=e); return e
def toy(B, par=None, loc=(0, 0, 0), rot=0., ribbon=False):
    """the lamb on its four wheels, awake"""
    K = B.K; e = K.empty('to', loc, par); e.rotation_euler = (0, 0, rot); fu, wo = K.mat('wool', '#fbf5ea', .95, Sheen_Weight=.8, bump=(60, .8, .01)), B.m('#f3e7d3', rough=.6); B.box('bo', (.20, .40, .022), 'oak', .006, par=e, loc=(0, 0, .052)); W = [B.turn('wh', [(0, -.012), (.042, -.012), (.045, 0), (.042, .012), (0, .012)], B.m('#c4161c', rough=.4), 30, par=e, loc=(s * .115, y, .045), rot=(0, math.pi / 2, 0)) for s in (-1, 1) for y in (-.13, .13)]; [B.bar('lg', (s * .050, y, .06), (s * .050, y, .19), .016, B.m('#4a3428', rough=.6), par=e) for s in (-1, 1) for y in (-.09, .10)]; q = np.random.default_rng(5); d = FK.ball(q, 150); B.merge('bd', [egg((0, .01, .25), (.100, .155, .090))] + [egg(tuple(v * (.100, .155, .092) + (0, .01, .25)), (.032, .032, .032)) for v in d], fu, par=e); fa, sp = face(B, e, (0, -.17, .345), .02, True, .95); rb = bow(B, e, (0, -.205, .255), 1.0) if ribbon else None; return dict(e=e, W=W, sp=sp, fa=fa)
def gate(B, c1, c2, loc=(0, .35, 0), line=TE, wood='wood'):
    """a wall with a big arched door of two leaves; returns the two leaves"""
    K = B.K; e = K.empty('ga', loc); st = B.m('plaster', c1); B.cut('wl', [rect(1.56, 1.52, 0, .76), arch(.34, .62, 40)], .24, st, .008, par=e, rot=(math.pi / 2, 0, 0)); B.cut('fr', [arch(.43, .64, 40), arch(.345, .62, 40)], .06, B.m('enamel', line, .3), .006, par=e, loc=(0, -.13, 0), rot=(math.pi / 2, 0, 0)); B.merge('cr', [brick((.12, .20, .11), (x, 0, 1.57)) for x in np.linspace(-.70, .70, 7)], st, par=e); [B.box('ba', (1.58, .02, .05), B.m('plaster', c2), .003, par=e, loc=(0, -.125, z)) for z in (1.24, 1.40)]; D_ = []
    for s in (-1, 1): h = K.empty('hi', (s * .335, -.06, 0), e); a = [(0, 0), (-s * .33, 0)] + [(-s * (.335 - .335 * math.cos(t)), .62 + .42 * math.sin(t) ** .8) for t in np.linspace(math.pi / 2, 0, 16)]; B.cut('le', [a if s > 0 else a[::-1]], .045, wood, .004, par=h, rot=(math.pi / 2, 0, 0)); B.merge('nl', [egg((-s * x, -.028, z), (.013, .010, .013)) for x in (.06, .165, .27) for z in np.arange(.08, .72, .11)], B.m('brass'), par=h); B.merge('rg', [tube([(-s * .27 + .035 * math.cos(q), -.040, .42 + .035 * math.sin(q)) for q in np.linspace(0, TAU, 30)], .007, 8)], B.m('brass'), par=h); D_.append(h)
    return e, D_
