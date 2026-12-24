"""The Road, one night: the wide pale platform of the holy house in Jerusalem, empty, under the moon and by day, old olive trees and arches; the desert far below, going fast; then only light, one layer after another, each another colour, and at the end light without edges. No form is ever shown in the light, no person, no creature; the seven heavens are not described, only named. Metres; the layers stand far away at y = 20000."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 4}; EACH = 10.; STEP = {3: 1, 4: 1, 5: 1, 6: 1}; MW = (5.229, 5.985, 3.294); LY = 20000.
def V(on, sky, a, b, lens=(30, 32), hz=(80, 1500, '#1b3552', .9), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
SHOTS = [
 V('quds', 'night', ((-13, -27, 2.0), (4, 18, 3.6)), ((-7, -20, 1.8), (4, 18, 4.2)), (27, 30), moon=4.6, moonto=(.72, .45, -.50), milky=MW),
 V('quds', 'gold', ((14, -24, 3.4), (-3, 16, 2.6)), ((5, -26, 3.8), (-1, 16, 2.8)), (28, 30), (80, 1500, '#d9c3a0', .85), toward=(-.8, .55), sun=5.5, height=.30, sunc='#ffdcae'),
 V('land', 'night', ((0, -900, 330), (0, 900, -30)), ((60, 1900, 300), (90, 3700, -40)), (26, 26), (600, 5200, '#1c3857', .94), moon=4.2, moonto=(.7, -.35, -.38), milky=MW),
 # layers of light: how far each has opened at the start and at the end
 V('rise', 'night', ((0, 0, 0), (0, 60, 22)), ((0, 0, 62), (0, 30, 150)), (24, 24), open=((0, 95), (0, 0), None, None), milky=MW),
 V('rise white', 'night', ((0, 0, 62), (0, 32, 150)), ((0, 0, 268), (0, 32, 360)), (24, 24), open=((95, 150), (0, 190), (0, 120), None), veil=(0, .62)),
 V('rise white', 'night', ((0, 0, 268), (0, 34, 360)), ((0, 0, 330), (0, 34, 420)), (24, 25), open=(None, None, (120, 170), (0, 130)), veil=(.62, .9)),
 V('rise white', 'night', ((0, 0, 330), (0, 34, 420)), ((0, 0, 372), (0, 34, 460)), (25, 27), open=(None, None, None, (130, 260)), veil=(.9, 1.))]
DURATION = EACH * len(SHOTS); LZ = (110., 190., 290., 400.); LC = (('#2f7fb8', '#9fd8ff'), ('#1f9a86', '#c5ffe6'), ('#d98a2e', '#ffe3a6'), ('#f3e6cf', '#ffffff'))
def lod(n, far, k): u = np.linspace(-1, 1, n); return far * np.sinh(k * u) / math.sinh(k)
def olive(K, name, seed, bark, leaf):
    """An old olive tree: a thick twisted trunk that divides, thousands of narrow leaves, silver below. One mesh."""
    r = np.random.default_rng(seed); VV, FF, MM, n = [], [], [], 0
    def put(v, f, m): nonlocal n; VV.append(v); FF.append(f + n); MM.append(np.full(len(f), m)); n += len(v)
    def limb(p, d, L, r0, r1, bend):
        N, Q = 26, 28; t = np.linspace(0, 1, N); c = [np.array(p, float)]; dd = np.array(d, float)
        for i in range(N - 1): dd = dd + r.normal(0, bend, 3) + (0, 0, .015); dd /= np.linalg.norm(dd); c.append(c[-1] + dd * L / (N - 1))
        c = np.array(c); a = np.linspace(0, 2 * math.pi, Q, endpoint=False); rr = mix(r0, r1, t ** .8); tw = 2.6 * t[:, None] + a[None]; R = rr[:, None] * (1 + .20 * np.sin(3 * tw + seed) + .13 * np.sin(5 * tw + 2) + .10 * np.sin(9 * tw)) * (1 + .55 * np.exp(-t[:, None] * 9) * (r0 > .2)); w = np.gradient(c, axis=0); w /= np.linalg.norm(w, axis=1)[:, None]; x = np.cross(w, (.3, 1, .1)); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross(w, x)
        v = c[:, None] + R[..., None] * (np.cos(a)[None, :, None] * x[:, None] + np.sin(a)[None, :, None] * y[:, None]); i, j = np.meshgrid(np.arange(N - 1), np.arange(Q), indexing='ij'); q = (i * Q + j, i * Q + (j + 1) % Q, (i + 1) * Q + (j + 1) % Q, (i + 1) * Q + j); put(v.reshape(-1, 3), np.stack(q, -1).reshape(-1, 4), 0); return c[-1], dd, c
    top, d, _ = limb((0, 0, -.2), (.12 * r.normal(), .12 * r.normal(), 1), 1.75, .46, .30, .07); tips = []
    for i in range(5):
        a = i * 1.257 + r.uniform(-.3, .3); e, dd, _ = limb(top - d * .12, (math.cos(a) * .75, math.sin(a) * .75, .8), r.uniform(1.2, 1.8), .19, .09, .10)
        for j in range(4): b = a + r.uniform(-1.1, 1.1); e2, _, c2 = limb(e, (math.cos(b) * .8, math.sin(b) * .8, r.uniform(.15, .95)), r.uniform(.8, 1.4), .07, .018, .10); tips += [e2, c2[14], c2[20]]
    tips = np.array(tips); N = 26000; k = r.integers(0, len(tips), N); p = tips[k] + r.normal(0, 1, (N, 3)) * (.44, .44, .33); d = r.normal(0, 1, (N, 3)) + (0, 0, .2); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, r.normal(0, 1, (N, 3))); s /= np.linalg.norm(s, axis=1)[:, None]; L = r.uniform(.05, .085, N)[:, None]; w = L * .16
    v = np.stack([p - d * L, p + s * w, p + d * L, p - s * w], 1).reshape(-1, 3); put(v, np.arange(4 * N).reshape(-1, 4), 1); F = np.concatenate(FF); me = K.D.meshes.new(name); me.from_pydata(np.concatenate(VV), [], F); [me.materials.append(m) for m in (bark, leaf)]; me.polygons.foreach_set('material_index', np.concatenate(MM).astype(np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(); return me
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 9000.); G = {}; rng = np.random.default_rng(6); hz = (80, 1500, '#1b3552', .9)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    def st(name, tex, size, tint, pave=0):  # worn pale stone; pave: laid in large slabs, no two alike
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; l.new(c.outputs['Object'], m.inputs[0]); o = {}
            for k in ('diff', 'disp'): x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{tex}/{k}.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .3; l.new(m.outputs[0], x.inputs[0]); o[k] = x
            o['disp'].image.colorspace_settings.name = 'Non-Color'; hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .55; hs.inputs['Value'].default_value = 1.25; l.new(o['diff'].outputs[0], hs.inputs['Color']); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); l.new(hs.outputs[0], a.inputs[6]); out = a.outputs[2]; hh = o['disp'].outputs[0]; dist = size * .02
            if pave:
                b = n.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = 1.5; b.inputs['Row Height'].default_value = .92; b.inputs['Mortar Size'].default_value = .012; b.inputs['Mortar Smooth'].default_value = .6; b.inputs['Color1'].default_value = (.70, .68, .64, 1); b.inputs['Color2'].default_value = (1, 1, 1, 1); b.inputs['Mortar'].default_value = (.30, .27, .22, 1); wn = n.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value = 1.4; mv = n.new('ShaderNodeMix'); mv.data_type = 'VECTOR'; mv.inputs[0].default_value = .035; l.new(c.outputs['Object'], wn.inputs['Vector']); l.new(c.outputs['Object'], mv.inputs[4]); l.new(wn.outputs['Color'], mv.inputs[5]); l.new(mv.outputs[1], b.inputs['Vector']); a2 = n.new('ShaderNodeMix'); a2.data_type = 'RGBA'; a2.blend_type = 'MULTIPLY'; a2.inputs[0].default_value = 1; l.new(out, a2.inputs[6]); l.new(b.outputs['Color'], a2.inputs[7]); out = a2.outputs[2]; q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = -1.2; l.new(b.outputs['Fac'], q.inputs[0]); l.new(hh, q.inputs[2]); hh = q.outputs[0]; ro = n.new('ShaderNodeMapRange'); ro.inputs['To Min'].default_value = .62; ro.inputs['To Max'].default_value = .35; l.new(o['diff'].outputs[0], ro.inputs[0]); l.new(ro.outputs[0], p.inputs['Roughness'])
            b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = dist; l.new(hh, b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal']); l.new(out, p.inputs['Base Color'])
        return K.mat(name, '#d8cbb0', .8, tex=f, haze=hz, Specular_IOR_Level=.3)
    pave, stone, dirt = st('pave', 'beige_wall_001', 2.2, '#f2e4c8', 1), st('stone', 'plastered_wall_04', 3.0, '#f0dfc0'), st('dirt', 'sandy_gravel', 2.4, '#cdb489'); bark = K.mat('bark', '#6b5c4a', .95, bump=(14, .9, .03), haze=hz); leaf = K.mat('leaf', '#77835a', .55, haze=hz); far = K.mat('far', '#a08a68', .95, haze=hz); sand = K.mat('dune', '#b08d64', .95, bump=(.12, .9, 1.6), haze=hz); mats = [pave, stone, dirt, bark, leaf, far, sand]
    # the platform
    u = lod(420, 46, 1.2); X, Y = np.meshgrid(u, u); g('quds', K.grid('pave', X, Y, .035 * (noise(X / 3, Y / 3, 3, 4) - .5), pave)); g('quds', K.box('edge', (92, 92, 3.2), stone, .05, loc=(0, 0, -1.68)))
    u = lod(700, 6000, 4.2); X, Y = np.meshgrid(u, u); r = np.hypot(X, Y); g('quds', K.grid('hills', X, Y, -3.4 - 34 * np.clip((r - 60) / 260, 0, 1) + 210 * np.clip((r - 330) / 1700, 0, 1) * noise(X / 520 + 3, Y / 520, 12, 6) + 1.2 * noise(X / 20, Y / 20, 13, 4), dirt))
    # a row of arches, standing free
    def arch(cx, cy, n_, ang, span=3.3, h=3.4, pil=.62, dep=.62, kk='quds'):
        W = n_ * span + (n_ + 1) * pil; e = K.empty('ar', (cx, cy, 0)); e.rotation_euler = (0, 0, ang); lo = [[(-W / 2, h), (W / 2, h), (W / 2, h + 2.55), (-W / 2, h + 2.55)]]; loop = [(-W / 2, 0), (-W / 2, h + 2.6), (W / 2, h + 2.6), (W / 2, 0)]
        for i in reversed(range(n_)): x0 = -W / 2 + pil + i * (span + pil); a = np.linspace(0, math.pi, 40); R = span / 2; pts = [(x0 + R + R * math.cos(q), h + R * 1.06 * math.sin(q)) for q in a]; loop += [(x0 + span, 0)] + pts + [(x0, 0)]
        o = K.flat('arw', [loop], dep, .02, stone, rot=(math.pi / 2, 0, 0), par=e); g(kk, e, o, K.box('cor', (W + .3, dep + .34, .24), stone, .05, loc=(0, 0, h + 2.7), par=e))
        for i in range(n_ + 1): x = -W / 2 + pil / 2 + i * (span + pil); g(kk, K.box('imp', (pil + .16, dep + .16, .17), stone, .03, loc=(x, 0, h - .06), par=e), K.box('bs', (pil + .22, dep + .22, .30), stone, .03, loc=(x, 0, .15), par=e))
        for i in range(n_):  # the stones of each arch, standing a finger proud
            x = -W / 2 + pil + i * (span + pil) + span / 2
            for q in np.linspace(.08, math.pi - .08, 13): R = span / 2 + .24; g(kk, K.box('vs', (.46, dep + .05, .385), stone, .018, loc=(x + R * math.cos(q), 0, h + R * 1.03 * math.sin(q)), rot=(0, -q, 0), par=e))
    arch(4, 18, 4, 0); arch(-24, 30, 3, .0); arch(31, 4, 4, math.pi / 2)
    for i in range(4): g('quds', K.box('step', (13 + 0 * i, .42, .18 * (4 - i)), stone, .02, loc=(4, 17.2 - 1.2 + .42 * i - .4, .09 * (4 - i) - .3 + .0), rot=(0, 0, 0)))
    T = [olive(K, 'ol%d' % i, i + 2, bark, leaf) for i in range(4)]
    for i, (x, y, s) in enumerate(((-9.5, 4, 1.15), (-14, 14, 1.3), (13.5, 8, 1.2), (18, -6, 1.1), (-19, -5, 1.25), (22, 22, 1.4), (-6, 31, 1.4), (9, 34, 1.3), (-28, 14, 1.4), (28, -16, 1.2), (-31, 40, 1.5), (36, 34, 1.5))): g('quds', K.add('ol', T[i % 4], loc=(x, y, .06), rot=(0, 0, i * 1.9)), K.lathe('ring', [(.95, 0), (1.35, 0), (1.35, .20), (1.05, .22), (.95, .1), (0, .06)], stone, 40, loc=(x, y, .0))); G['quds'][-2].scale = (s,) * 3
    # low quiet houses of stone far away, a few lamps
    lm = K.mat('lamp', '#ffb35c', 1, emit=10)
    for i in range(420):
        a = rng.uniform(0, 6.283); q = rng.uniform(170, 430); x, y = q * math.cos(a), q * math.sin(a); w, h = rng.uniform(6, 12), rng.uniform(4, 9); z = -3.4 - 34 * min(1, max(0, (q - 60) / 260)); g('quds', K.box('hs', (w, w * .9, h + 6), stone, .2, loc=(x, y, z + h / 2 - 2), rot=(0, 0, rng.normal(0, .3))))
        if i % 9 == 0: g('quds', K.box('lp', (.6, .6, .8), lm, 0, loc=(x * (1 - (w * .53) / q), y * (1 - (w * .53) / q), z + h * .55)))
    # the land far below
    X, Y = np.meshgrid(np.linspace(-5200, 5200, 1300), np.linspace(-1200, 8800, 1300)); dn = 74 * noise(X / 420 + .25 * np.sin(Y / 300), Y / 1500 + 4, 41, 5, .45, ridge=True) ** 1.6 + 9 * noise(X / 60, Y / 160, 42, 5, ridge=True); rk = np.clip(noise(X / 1300 + 2, Y / 1300 + 7, 43, 4) - .56, 0, 1) * 6; g('land', K.grid('land', X, Y, dn - 60 + 330 * np.clip(rk, 0, 1) * noise(X / 340, Y / 340, 44, 8, ridge=True), sand))
    # layers of light
    LM = []
    for i, z in enumerate(LZ):
        m = K.D.materials.new('L%d' % i); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; N = lambda k, **kw: (lambda x: ([setattr(x, a, b) for a, b in kw.items()], x)[1])(n.new('ShaderNode' + k))
        ge = N('NewGeometry'); mp = N('Mapping'); mp.inputs['Location'].default_value = (31.7 * i, -LY + 17 * i, 0); l.new(ge.outputs['Position'], mp.inputs[0]); sc = N('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .0105; l.new(mp.outputs[0], sc.inputs[0]); w = N('TexNoise', noise_dimensions='4D'); w.name = 'W1'; w.inputs['Scale'].default_value = .8; w.inputs['Detail'].default_value = 3; l.new(sc.outputs[0], w.inputs['Vector']); mv = N('Mix', data_type='VECTOR'); mv.inputs[0].default_value = .62; l.new(sc.outputs[0], mv.inputs[4]); l.new(w.outputs['Color'], mv.inputs[5]); f = N('TexNoise', noise_dimensions='4D'); f.name = 'W2'; f.inputs['Scale'].default_value = 3.4; f.inputs['Detail'].default_value = 9; f.inputs['Roughness'].default_value = .52; st_ = N('VectorMath', operation='MULTIPLY'); st_.inputs[1].default_value = (1., .34, 1.); l.new(mv.outputs[1], st_.inputs[0]); l.new(st_.outputs[0], f.inputs['Vector'])
        d = N('VectorMath', operation='DISTANCE'); cm = N('CombineXYZ'); cm.name = 'CEN'; cm.inputs[1].default_value = LY + 60; cm.inputs[2].default_value = z; l.new(ge.outputs['Position'], d.inputs[0]); l.new(cm.outputs[0], d.inputs[1]); ed = N('Math', operation='MULTIPLY_ADD'); ed.inputs[1].default_value = 70; l.new(w.outputs['Fac'], ed.inputs[0]); neg = N('Math', operation='SUBTRACT'); l.new(d.outputs['Value'], neg.inputs[0]); hole = N('Value'); hole.name = 'HOLE'; hole.outputs[0].default_value = 0; ed.inputs[2].default_value = -35; ad = N('Math', operation='ADD'); l.new(hole.outputs[0], ad.inputs[0]); l.new(ed.outputs[0], ad.inputs[1]); l.new(ad.outputs[0], neg.inputs[1])
        op = N('MapRange', interpolation_type='SMOOTHERSTEP'); op.inputs['From Min'].default_value = 0; op.inputs['From Max'].default_value = 70; l.new(neg.outputs[0], op.inputs[0]); rim = N('MapRange', interpolation_type='SMOOTHERSTEP'); rim.inputs['From Min'].default_value = 110; rim.inputs['From Max'].default_value = 0; l.new(neg.outputs[0], rim.inputs[0]); fa = N('MapRange', interpolation_type='SMOOTHERSTEP'); fa.inputs['From Min'].default_value = 1500; fa.inputs['From Max'].default_value = 300; l.new(d.outputs['Value'], fa.inputs[0]); fi = N('MapRange', interpolation_type='SMOOTHERSTEP'); fi.inputs['From Min'].default_value = .34; fi.inputs['From Max'].default_value = .70; l.new(f.outputs['Fac'], fi.inputs[0])
        den = N('MapRange'); den.inputs['To Min'].default_value = .16 if i < 3 else .55; den.inputs['To Max'].default_value = .92; l.new(fi.outputs[0], den.inputs[0]); a1 = N('Math', operation='MULTIPLY'); l.new(den.outputs[0], a1.inputs[0]); l.new(op.outputs[0], a1.inputs[1]); a2 = N('Math', operation='MULTIPLY'); l.new(a1.outputs[0], a2.inputs[0]); l.new(fa.outputs[0], a2.inputs[1]); co = N('Mix', data_type='RGBA'); co.inputs[6].default_value = lin(LC[i][0]); co.inputs[7].default_value = lin(LC[i][1]); cf = N('Math', operation='MULTIPLY_ADD'); cf.inputs[1].default_value = .6; l.new(fi.outputs[0], cf.inputs[0]); rm = N('Math', operation='MULTIPLY'); rm.inputs[1].default_value = .8; l.new(rim.outputs[0], rm.inputs[0]); l.new(rm.outputs[0], cf.inputs[2]); l.new(cf.outputs[0], co.inputs[0]); pw = N('Math', operation='MULTIPLY_ADD'); pw.inputs[1].default_value = 1.0; pw.inputs[2].default_value = .10 if i < 3 else .45; l.new(cf.outputs[0], pw.inputs[0]); em = N('Emission'); l.new(co.outputs[2], em.inputs[0]); l.new(pw.outputs[0], em.inputs[1]); t = N('BsdfTransparent'); mx = N('MixShader'); l.new(a2.outputs[0], mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs['Surface'])
        g('rise', K.grid('layer', *np.meshgrid([-2600., 2600.], [-2600., 2600.]), np.zeros((2, 2)), m, loc=(0, LY, z))); LM.append(m)
    # light without edges: a round sky of its own, breathing slowly
    m = K.D.materials.new('veil'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; c = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexNoise'); w.noise_dimensions = '4D'; w.name = 'W1'; w.inputs['Scale'].default_value = 1.6; w.inputs['Detail'].default_value = 5; w.inputs['Roughness'].default_value = .42; w.inputs['Distortion'].default_value = .5; l.new(c.outputs['Object'], w.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .30; e[0].color = lin('#c98a3a'); e[1].position = .72; e[1].color = lin('#fffaf0'); e.new(.50).color = lin('#f2d3a0'); l.new(w.outputs['Fac'], r.inputs[0]); em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = .95; l.new(r.outputs[0], em.inputs[0]); t = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader'); mx.name = 'MIX'; l.new(t.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs['Surface']); s = K.lathe('veil', [(math.cos(a), math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 60)], m, 90, loc=(0, LY, 300)); s.scale = (4500,) * 3; g('white', s)
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats, LM=LM, veil=m)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; k = dict(s['k']); op, veil = k.pop('open', None), k.pop('veil', (0, 0))
    if S.get('n') != n:
        S['n'] = n; S['H'].set(s['sky'], **k); haze(K, S['mats'], *s['hz']); K.b.context.scene.cycles.transparent_max_bounces = 16
        for q, obs in S['G'].items():
            for o in obs: o.hide_render = q not in on
        for o in S['H'].stars: o.location = (0, LY if op else 0, 0)
    e = u * u * (3 - 2 * u) if op else u * u * (3 - 2 * u) * .35 + u * .65; q = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]
    if op:
        t = 40 + (n - 3) * 14 + u * 14
        for o, v in zip(S['G']['rise'], op): o.hide_render = v is None
        for i, m in enumerate(S['LM']):
            if not op[i]: continue
            nd = m.node_tree.nodes; nd['HOLE'].outputs[0].default_value = mix(*op[i], ease(.05, .95, u)) - 40 * (op[i][0] == 0 and 1 - ease(0, .3, u)); nd['W1'].inputs['W'].default_value = .035 * t + i; nd['W2'].inputs['W'].default_value = .05 * t + i; nd['CEN'].inputs[1].default_value = LY + (LZ[i] - q[0][2]) * (q[1][1] - q[0][1]) / max(1, q[1][2] - q[0][2]) * .8
        nd = S['veil'].node_tree.nodes; nd['MIX'].inputs[0].default_value = mix(*veil, ease(0, 1, u)); nd['W1'].inputs['W'].default_value = .03 * t
        for p in q: p[1] += LY
    K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
