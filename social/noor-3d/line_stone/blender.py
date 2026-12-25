"""One Line, "Do not step on it twice" (Sahih al-Bukhari 6133): a hole at the foot of a wall, a glove in front of it. Something in there strikes, and strikes again. The third time it comes out and finds no hand; it goes home, and a stone comes down from the wall and shuts the hole."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-stone', lead=.9, wait={4: 1.9}, top=True, up=272, srcy=212, logo=280, src=1); DURATION = W.dur
SETTINGS = {'samples': 52, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .75}
G = np.random.default_rng(17); B1 = .95; B2 = W.b(0) - .55; OUT_ = W.a(1) + .3; HOME = W.a(3) + .2; FALL = W.b(4) + .25; HZ = .052; HR = .043; L = .62; r0 = .0112
def reach(t):
    """how much of it is out of the hole, how far the head is lifted, how straight it is"""
    e = keys(t, (-.2, .012), (.5, .050), (B1 - .12, .036)); a = keys(t, (0, 0), (B1 - .1, 1)); st = 0.
    for b in (B1, B2):
        if t >= b - .02: u = t - b; k = min(1, max(0, (u + .02) / .085)) if u < .085 else 1 - ease(.16, .62, u); st = max(st, k); e = max(e, .036 + .205 * k) if u < .9 else .030
    if t > B1 + .9 and t < B2 - .02: e = keys(t, (B1 + .8, .030), (B2 - .5, .052), (B2 - .1, .036)); 
    if t > B2 + .9: e = keys(t, (B2 + .8, .030), (OUT_, .040), (OUT_ + 3.4, .330), (HOME, .345), (HOME + 1.9, -.06)); st = 0
    lift = .030 * ease(OUT_ + .3, OUT_ + 2., t) * (1 - ease(HOME - .2, HOME + .6, t)); return e, lift, st
def spine(t):
    e, lift, st = reach(t); q = np.linspace(0, L, 150); p = e - q; m = ease(OUT_, OUT_ + 2.5, t) * (1 - st); env = np.clip(p / .10, 0, 1); env = env * env * (3 - 2 * env)
    look = (-.022 + .034 * math.sin(1.25 * (t - OUT_))) * ease(OUT_ + 1.6, OUT_ + 2.8, t) * (1 - ease(HOME, HOME + .8, t)); x = (.030 * m + .004) * np.sin(p * 27 + 1.4) * env + .10 * st * np.clip(p / .24, 0, 1) ** 1.4 + look * np.clip((p - .16) / .18, 0, 1) ** 1.5 - .012 * env; y = -p * .97 - .002
    z = mix(HZ - .012, r0 * .92, 0) * (1 - env) + r0 * .92 * env + (lift + .022 * st) * np.exp(-(q / .075) ** 2) * np.clip((e) / .05, 0, 1) + .010 * (1 - env) * (e < .09) * np.exp(-(q / .03) ** 2); return q, np.stack([x, y, z], -1)
QR = lambda q: np.interp(q, [0, .003, .010, .020, .030, .040, .052, .08, .16, .45, .62], [.0028, .0060, .0090, .0118, .0128, .0106, .0076, .0088, r0, r0 * .92, .003])
NS = 20; AS = np.linspace(0, 2 * math.pi, NS, endpoint=False)
def tube(q, P):
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; S_ = np.cross(T, (0, 0, 1.)); S_ /= np.linalg.norm(S_, axis=1)[:, None]; U = np.cross(S_, T); r = QR(q)[:, None, None]; hd = np.exp(-(np.clip(q - .012, 0, 9) / .026) ** 2)[:, None, None]
    return P[:, None] + r * (S_[:, None] * np.cos(AS)[None, :, None] * (1 + .16 * hd) + U[:, None] * np.sin(AS)[None, :, None] * (1 - .40 * hd)), T, S_, U
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#a8b8d4', .75); s = lambda a, b, n, w: a + (b - a) * (lambda u: u + w * np.sin(2 * math.pi * u) / (2 * math.pi) * -1 * 0)(np.linspace(0, 1, n))
    xs = np.unique(np.r_[np.linspace(-1.2, -.09, 110), np.linspace(-.09, .09, 150), np.linspace(.09, 1.2, 110)]); zs = np.unique(np.r_[np.linspace(-.05, .13, 150), np.linspace(.13, 1.3, 150)]); X, Z = np.meshgrid(xs, zs); a = np.arctan2(Z - HZ, X); rad = np.hypot(X * .92, Z - HZ) / HR + .16 * (noise(np.cos(a) * 1.6 + 4, np.sin(a) * 1.6 + 4, 6, 4) - .5) * 2; dp = np.clip((1.08 - rad) / .30, 0, 1); dp = dp * dp * (3 - 2 * dp)
    Y = .24 * dp + .012 * (noise(X * 5 + 9, Z * 5 + 9, 2, 6) - .5) - .006 * np.exp(-((rad - 1.15) / .18) ** 2); K.grid('wall', X, Y, Z, tile(K, 'wall', 'clay_plaster', .9, '#d9aa78', rough=.95, bump=1.6, sat=.8))
    gx = np.r_[np.linspace(-1.3, -.3, 90), np.linspace(-.295, .295, 260), np.linspace(.3, 1.3, 90)]; gy = np.r_[np.linspace(-1.4, -.36, 110), np.linspace(-.355, .02, 200)]; A, B = np.meshgrid(gx, gy); S['g'] = (A, B); h = .012 * (noise(A * 4 + 9, B * 4 + 9, 3, 6) - .5) + .016 * np.exp(-((B + .005) / .030) ** 2) * (1 - np.exp(-(A / .05) ** 2)) + .008 * np.exp(-(A / .10) ** 2 - ((B + .075) / .035) ** 2) + .0007 * np.sin(B * 190 + 30 * A + 14 * noise(A * 5 + 2, B * 5 + 2, 4, 3)) - .003
    K.grid('sand', A, B, h, tile(K, 'sand', 'sand_03', .55, '#f0cf9c', rough=.95, bump=1.1))
    me = prop(K, 'garden_gloves_01'); S['glove'] = K.add('glove', me); k = .66; S['gk'] = k; print('glove', list(me['size']))
    def tx(n, l, p):
        a_ = n.new('ShaderNodeAttribute'); a_.attribute_name = 'q'; b_ = n.new('ShaderNodeAttribute'); b_.attribute_name = 'top'; c = n.new('ShaderNodeTexCoord'); ns = n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 60; l.new(c.outputs['Object'], ns.inputs[0])
        def m(op, x, y=0., cl=False): z = n.new('ShaderNodeMath'); z.operation = op; z.use_clamp = cl; [l.new(v, z.inputs[i]) if hasattr(v, 'links') else setattr(z.inputs[i], 'default_value', v) for i, v in enumerate((x, y))]; return z.outputs[0]
        band = m('MULTIPLY', m('ADD', m('SINE', m('MULTIPLY', a_.outputs['Fac'], 270.)), .05), m('MULTIPLY', b_.outputs['Fac'], 1.5), True); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(m('MULTIPLY', band, m('ADD', ns.outputs[0], .35), True), mx.inputs[0]); mx.inputs[6].default_value = lin('#a67a46'); mx.inputs[7].default_value = lin('#3d2412'); l.new(mx.outputs[2], p.inputs['Base Color'])
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1.; cb = n.new('ShaderNodeCombineXYZ'); l.new(m('MULTIPLY', a_.outputs['Fac'], 420.), cb.inputs[0]); w_ = n.new('ShaderNodeAttribute'); w_.attribute_name = 'ang'; l.new(m('MULTIPLY', w_.outputs['Fac'], 22.), cb.inputs[1]); l.new(cb.outputs[0], v.inputs[0]); bp = n.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .0012; l.new(v.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], p.inputs['Normal'])
    n = 150; F = [(i * NS + j, i * NS + (j + 1) % NS, i * NS + NS + (j + 1) % NS, i * NS + NS + j) for i in range(n - 1) for j in range(NS)] + [tuple(range(NS))[::-1]]; o = K.mesh('snake', np.zeros((n * NS, 3)), F, K.mat('skin', '#c9a070', .42, tex=tx)); S['sn'] = o.data; q = np.linspace(0, L, n)
    for nm, v in (('q', np.repeat(q, NS)), ('top', np.tile(np.clip(np.sin(AS) * 1.6 - .1, 0, 1), n)), ('ang', np.tile(np.abs(((AS + math.pi / 2) % (2 * math.pi)) / math.pi - 1), n))): o.data.attributes.new(nm, 'FLOAT', 'POINT').data.foreach_set('value', v.astype(np.float32))
    ey = K.mat('eye', '#d9a21a', .05, Coat_Weight=1.); pu = K.mat('pupil', '#050402', .1); S['eye'] = [(K.lathe('eye', [(.0024 * math.sin(x), .0024 * math.cos(x)) for x in np.linspace(math.pi, 0, 12)], ey, 20), K.lathe('pu', [(.0010 * math.sin(x), .0021 * math.cos(x)) for x in np.linspace(math.pi, 0, 10)], pu, 12)) for _ in (0, 1)]
    S['to'] = K.mesh('tongue', [(0, -.0009, 0), (0, .0009, 0), (.012, .0008, 0), (.012, -.0008, 0), (.021, .0050, .001), (.021, -.0050, .001), (.012, 0, 0)], [(0, 1, 2, 3), (6, 2, 4), (3, 6, 5)], K.mat('tongue', '#2a0d10', .4)); q_ = S['to'].modifiers.new('s', 'SOLIDIFY'); q_.thickness = .0008
    ms = prop(K, 'rock_07' if False else 'stone_01'); sz = np.array(ms['size']); S['stone'] = K.add('stone', ms); S['ss'] = .205 / sz.max(); S['sz'] = sz * S['ss']; ms.transform(mathutils.Matrix.Translation((0, 0, -sz[2] / 2)))
    bl = K.mat('straw', '#c9a865', .8, Subsurface_Weight=.2); v, f = [], []; S['gb'] = []
    for i in range(170):
        c = (-.36, .30, .52, -.62)[i % 4] + G.normal(0, .035); y0 = -.012 + G.normal(0, .012); hh = G.uniform(.05, .19); a = G.uniform(0, 6.28); ln = G.uniform(.02, .09); w = .0011; b = len(v)
        for u in np.linspace(0, 1, 6): v += [(c + ln * u * u * math.cos(a) - w * (1 - u) * math.sin(a), y0 - abs(ln * u * u * math.sin(a)) - w * (1 - u) * math.cos(a), hh * u - .004), (c + ln * u * u * math.cos(a) + w * (1 - u) * math.sin(a), y0 - abs(ln * u * u * math.sin(a)) + w * (1 - u) * math.cos(a), hh * u - .004)]
        f += [(b + 2 * k, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2) for k in range(5)]
    S['gv'] = np.array(v); S['gr'] = K.mesh('straw', v, f, bl).data; gr = K.mat('grain', '#d9b27a', .95); c = K.lathe('grain', [(0, -1), (.9, 0), (0, 1)], gr, 6); c.hide_render = True; S['gn'] = [K.add('grain', c.data) for _ in range(190)]; S['gvv'] = [(G.normal(0, .06), G.uniform(-.09, 0), G.normal(0, .22), G.uniform(-.55, .02), G.uniform(.1, .75), G.uniform(.0008, .0028), i % 5) for i in range(190)]
    K.sun((.78, .42, -.40), 7.5, '#ffd08a', .010); e = K.box('eave', (9, .02, 3), K.mat('dark', '#000000', 1), 0, loc=(-1.2, -.72, 1.5 + 1.02)); e.visible_camera = e.visible_diffuse = e.visible_glossy = False; S['motes'] = motes(K, ((-.4, -.45, .0), (.4, .0, .45)), 45, .0005); S['cam'] = K.cam(50, 3.2); return S
CAM = [(0, (.095, -.40, .115), (.0, -.03, .062), 50, 3.2), (B2, (.09, -.46, .125), (.0, -.05, .062), 48, 3.6), (OUT_ + 3., (.05, -.62, .175), (.005, -.12, .055), 46, 4.5), (HOME + 1.5, (.02, -.60, .160), (.005, -.09, .060), 47, 4.), (FALL + .2, (.0, -.58, .150), (.0, -.07, .066), 48, 4.), (DURATION, (-.02, -.62, .155), (.0, -.07, .066), 48, 4.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; q, P = spine(t); V, T, Sd, U = tube(q, P); setv(S['sn'], V); k = 8; f = -T[k]; R = mathutils.Matrix((f, Sd[k] * -1, U[k])).transposed()
    for s, (a, b) in zip((-1, 1), S['eye']):
        c = P[k] + Sd[k] * s * .0090 + U[k] * .0034; a.location = c; b.location = c + (Sd[k] * s * .0011 + f * .0004); b.rotation_euler = a.rotation_euler = R.to_euler()
    fl = 0.
    for a in np.r_[.25, 2.0, OUT_ - .2, np.arange(OUT_ + .7, HOME + .6, .85)]: x = t - a; fl = max(fl, math.sin(math.pi * x / .42) if 0 < x < .42 else 0)
    S['to'].location = P[0] - T[0] * -.001; S['to'].rotation_euler = (R @ mathutils.Matrix.Rotation(.45 * math.sin(38 * t), 3, 'Y')).to_euler(); S['to'].scale = (max(.001, fl),) * 3; S['to'].hide_render = fl < .05
    j = sum((1 - math.exp(-max(0, t - b - .06) / .05)) for b in (B1, B2)); w = sum(math.exp(-max(0, t - b - .06) / .12) * math.sin(30 * max(0, t - b - .06)) for b in (B1, B2)); S['glove'].location = (.072 + .004 * j, -.268 - .013 * j, .004 + .010 * abs(w)); S['glove'].rotation_euler = (.10 * w, .05 * w, 2.35 + .05 * j); S['glove'].scale = (S['gk'],) * 3
    u = t - FALL; g = 9.8 * .6; z1 = S['sz'][2] / 2 * 0 + .067; Tt = .40; o = S['stone']; b = max(0, u - Tt); o.hide_render = u < 0
    z = z1 + max(0, .5 * g * (Tt * Tt - min(max(u, 0), Tt) ** 2) + 0) + .020 * abs(math.sin(12 * b)) * math.exp(-6 * b); st = 1 - math.exp(-b / .10); o.location = (.004, -.058 + .012 * st, z); o.scale = (S['ss'],) * 3; o.rotation_euler = (math.radians(62) + .5 * (1 - min(1, max(0, u) / Tt)) + .10 * math.exp(-5 * b) * math.sin(15 * b), .10 * math.exp(-4 * b) * math.cos(12 * b) if b > 0 else .3 * (1 - u / Tt) + .1, .12)
    gv = S['gv'].copy(); hh = np.clip(gv[:, 2], 0, 1); gv[:, 0] += hh ** 1.5 * (.30 * nz(t * .22, 1) + .12 * np.sin(5 * t + 30 * gv[:, 0])); setv(S['gr'], gv)
    for o, (x0, y0, vx, vy, vz, sc, kd) in zip(S['gn'], S['gvv']):
        t0 = (B1 + .03, B2 + .03, FALL + Tt, FALL + Tt, FALL + Tt)[kd]; v = t - t0; big = 1. if kd > 1 else .5; yy = -.23 if kd < 2 else -.05; tl = 2 * vz * big / 9.8 * 1.3; w = min(max(0, v), tl); o.hide_render = bool(v < 0 or v > tl + 1.5); o.location = (x0 * big + vx * big * w, yy + y0 * big + vy * big * w, max(.001, .004 + vz * big * w - 4.9 / 1.3 * w * w)); o.scale = (sc,) * 3
    S['motes'](t); sk = .004 * math.exp(-b / .10) * math.sin(70 * b) if b > 0 else 0; shoot(S, CAM, t, .10 + sk, focus=(0, mix(-.06, -.17, ease(OUT_ + 1, OUT_ + 3, t) * (1 - ease(HOME + .3, HOME + 1.6, t))), .04))
