"""Made by Muslims: an astrolabe, drawn with the real geometry for the latitude of Makkah, opens in the air, turns, and closes again."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
DURATION = 11.; SETTINGS = {'samples': 40, 'denoise': True, 'look': 'AgX - Medium High Contrast', 'max_bounces': 5}
EPS = math.radians(23.44); LAT = math.radians(21.42); RE = .86 / math.tan(math.pi / 4 + EPS / 2)  # outer edge of the plate = tropic of Capricorn
def dec(d): return RE * math.tan(math.pi / 4 - d / 2)
def almu(h):  # circle of equal height h, seen from the south pole (stereographic)
    d = math.sin(LAT) + math.sin(h); return RE * math.cos(LAT) / d, RE * math.cos(h) / d
def plate_img(N=2400):
    from PIL import Image, ImageDraw
    S = 2; I = Image.new('L', (N * S // 1, N * S // 1), 0); d = ImageDraw.Draw(I); c = N * S / 2; k = c / .9; w = lambda x: max(1, int(x * S))
    def circ(x, y, r, t): d.ellipse([c + (x - r) * k, c - (y + r) * k, c + (x + r) * k, c - (y - r) * k], outline=255, width=w(t))
    for h in range(0, 90, 5): y, r = almu(math.radians(h)); circ(0, y, r, 7 if h == 0 else 4 if h % 15 == 0 else 2)
    zen = dec(LAT); nad = -RE * math.tan(math.pi / 4 + LAT / 2); m = (zen + nad) / 2; R = (zen - nad) / 2; H = almu(0)
    L = Image.new('L', I.size, 0); q = ImageDraw.Draw(L)
    for a in range(10, 180, 10):
        if a == 90: continue
        x = R / math.tan(math.radians(a)); r = R / math.sin(math.radians(a)); q.ellipse([c + (x - r) * k, c - (m + r) * k, c + (x + r) * k, c - (m - r) * k], outline=255, width=w(2.4))
    M = Image.new('L', I.size, 0); ImageDraw.Draw(M).ellipse([c + (0 - H[1]) * k, c - (H[0] + H[1]) * k, c + H[1] * k, c - (H[0] - H[1]) * k], fill=255); I.paste(255, (0, 0), Image.composite(L, Image.new('L', I.size, 0), M))
    circ(0, 0, RE, 5); circ(0, 0, dec(EPS), 5); circ(0, 0, .86, 7); d.line([c, c - .86 * k, c, c + .86 * k], fill=255, width=w(4)); d.line([c - .86 * k, c, c + .86 * k, c], fill=255, width=w(4)); 
    return np.asarray(I.resize((N, N), Image.LANCZOS))
def limb_img(N=2400):
    from PIL import Image, ImageDraw
    S = 2; I = Image.new('L', (N * S, N * S), 0); d = ImageDraw.Draw(I); c = N * S / 2; k = c / 1.02
    for r in (.905, .975, .945): d.ellipse([c - r * k, c - r * k, c + r * k, c + r * k], outline=255, width=6)
    for i in range(360): a = math.radians(i); r0 = .905 if i % 15 == 0 else .945; r1 = .975; d.line([c + r0 * k * math.cos(a), c + r0 * k * math.sin(a), c + r1 * k * math.cos(a), c + r1 * k * math.sin(a)], fill=255, width=12 if i % 15 == 0 else 8 if i % 5 == 0 else 4)
    return np.asarray(I.resize((N, N), Image.LANCZOS))
def rete_loops():
    import cv2
    N = 3000; c = N // 2; k = c / .92; I = np.zeros((N, N), np.uint8); P = lambda x, y: (int(c + x * k), int(c - y * k)); ring = lambda x, y, r, t: cv2.circle(I, P(x, y), int(r * k), 255, int(t * k), cv2.LINE_AA)
    ring(0, 0, .835, .05); rn, rs = dec(EPS), dec(-EPS); ey, er = -(rs - rn) / 2 * -1, (rs + rn) / 2; ring(0, ey, er - .028, .056); cv2.rectangle(I, P(-.835, .022), P(.835, -.022), 255, -1); ring(0, 0, .058, .05); cv2.circle(I, P(0, 0), int(.03 * k), 0, -1)
    ring(0, 0, RE, .026)
    # star pointers: slim leaves whose tips are real stars, placed by right ascension and declination
    st = [(4.60, 16.5), (5.92, 7.4), (6.75, -16.7), (7.65, 5.2), (10.14, 12.), (14.26, 19.2), (18.62, 38.8), (19.85, 8.9), (20.69, 45.3), (0.14, 29.1), (3.14, 40.9), (13.42, -11.2), (17.58, 12.6), (5.24, -8.2), (16.49, -26.4 + 4)]
    for ra, de in st:
        r = dec(math.radians(de)); a = math.radians(ra * 15 - 90); x, y = r * math.cos(a), r * math.sin(a); dx, dy = x, y - ey; q = math.hypot(dx, dy); s = 1 if q < er - .03 else -1; b = er - .03 if abs(q - er) < abs(math.hypot(x, y) - .82) else None
        if b is not None: ux, uy = dx / q, dy / q; bx, by = ux * b, ey + uy * b
        else: h = math.hypot(x, y); ux, uy = x / h, y / h; bx, by = ux * .82, uy * .82
        L = math.hypot(x - bx, y - by)
        if L < .03: continue
        nx, ny = -(y - by) / L, (x - bx) / L; pts = []; 
        for u in np.linspace(0, 1, 26): w = .03 * (1 - u) ** .7 * (1 + .9 * math.sin(u * math.pi * 1.0)) ; sw = .035 * math.sin(u * math.pi) * (1 if ra % 2 < 1 else -1); pts.append((mix(bx, x, u) + nx * (sw + w), mix(by, y, u) + ny * (sw + w), mix(bx, x, u) + nx * (sw - w), mix(by, y, u) + ny * (sw - w)))
        poly = [P(p[0], p[1]) for p in pts] + [P(p[2], p[3]) for p in reversed(pts)]; cv2.fillPoly(I, [np.array(poly, np.int32)], 255, cv2.LINE_AA); cv2.circle(I, P(mix(bx, x, .3), mix(by, y, .3)), int(.022 * k), 255, -1, cv2.LINE_AA)
    I = (I > 127).astype(np.uint8); C, _ = cv2.findContours(I, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); out = []
    for q in C:
        if len(q) < 30: continue
        p = q[:, 0, :].astype(float); z = np.arange(-6, 7); g = np.exp(-z ** 2 / 14.); g /= g.sum(); p = np.stack([np.convolve(np.r_[p[-6:, i], p[:, i], p[:6, i]], g, 'valid') for i in (0, 1)], 1)[::5]; out.append([((x - c) / k, (c - y) / k) for x, y in p])
    return out
def build(bpy, ctx):
    K = Kit(bpy); K.world('#1b2a26', .25)
    def engraved(img):
        def f(n, l, p):
            t = n.new('ShaderNodeTexImage'); t.image = img; t.interpolation = 'Cubic'; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = .004; b.invert = True; x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = lin('#d9a441'); x.inputs[7].default_value = lin('#3a2208'); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5; nz.inputs['Detail'].default_value = 9; r = n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .2; r.inputs['To Max'].default_value = .46
            l.new(t.outputs['Color'], b.inputs['Height']); l.new(t.outputs['Color'], x.inputs[0]); l.new(x.outputs[2], p.inputs['Base Color']); l.new(b.outputs['Normal'], p.inputs['Normal']); l.new(nz.outputs['Fac'], r.inputs['Value']); l.new(r.outputs['Result'], p.inputs['Roughness'])
        return f
    brass = K.mat('brass', '#d9a441', .3, 1, bump=(7, .12, .01)); gold = K.mat('gold', '#f0c25c', .2, 1, bump=(9, .08, .006)); steel = K.mat('steel', '#c9d2d0', .22, 1)
    def disc(name, r, z, img, sc):  # a face with the drawing on it, over a turned body
        m = K.mat(name, '#d9a441', .3, 1, tex=engraved(img)); n = 160; v = [(0, 0, z)] + [(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]; o = K.mesh(name, v, [(0, i + 1, (i + 1) % n + 1) for i in range(n)], m); u = o.data.uv_layers.new(); 
        for L in o.data.loops: x, y, _ = o.data.vertices[L.vertex_index].co; u.data[L.index].uv = (.5 + x / sc / 2, .5 + y / sc / 2)
        return o
    root = K.empty('root'); P = {k: K.empty(k, par=root) for k in ('mater', 'plate', 'rete', 'rule', 'pin')}
    b = K.lathe('body', [(0, -.075), (.985, -.075), (1.0, -.06), (1.0, .03), (.99, .04), (.9, .04), (.895, .034), (.895, -.02), (0, -.02)], brass, 200); b.parent = P['mater']; li = K.image(np.repeat(limb_img()[..., None], 3, 2), 'limb', True)
    m = K.mat('limb', '#d9a441', .3, 1, tex=engraved(li)); n = 200; A = np.linspace(0, 2 * math.pi, n, endpoint=False); v = [(r * math.cos(a), r * math.sin(a), .0405) for a in A for r in (.9, .989)]; o = K.mesh('limb', v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)], m, par=P['mater']); u = o.data.uv_layers.new()
    for L in o.data.loops: x, y, _ = o.data.vertices[L.vertex_index].co; u.data[L.index].uv = (.5 + x / 1.02 / 2, .5 + y / 1.02 / 2)
    # the crown at the top, with its shackle and ring
    T = np.linspace(0, 1, 60); w = .30 * (1 - T) ** .8 + .05 + .035 * np.abs(np.sin(T * math.pi * 3)); y = .965 + .36 * T; cr = [(-a, c) for a, c in zip(w, y)] + [(a, c) for a, c in zip(w[::-1], y[::-1])]; hole = lambda x, y_, r, q=1.: [(x + r * math.cos(a), y_ + q * r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
    K.flat('crown', [cr, hole(0, 1.08, .055, 1.25), hole(-.13, 1.05, .032), hole(.13, 1.05, .032), hole(0, 1.255, .026)], .06, .008, gold, par=P['mater'], loc=(0, 0, -.015))
    for r, t, z in ((.075, .014, 1.335), (.14, .017, 1.52)): c = K.D.curves.new('ring', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = t; c.bevel_resolution = 6; s = c.splines.new('NURBS'); s.points.add(23); s.use_cyclic_u = True; [setattr(p, 'co', (r * math.cos(a), r * math.sin(a), 0, 1)) for p, a in zip(s.points, np.linspace(0, 2 * math.pi, 24, endpoint=False))]; K.add('ring', c, steel if r < .1 else gold, loc=(0, z, 0), rot=(0, math.radians(90 if r < .1 else 8), 0), par=P['mater'])
    pi = K.image(np.repeat(plate_img()[..., None], 3, 2), 'plate', True); q = K.lathe('pbody', [(0, -.016), (.865, -.016), (.868, -.012), (.868, .012), (.865, .0155), (0, .0155)], brass, 200); q.parent = P['plate']; disc('pface', .86, .0162, pi, .9).parent = P['plate']
    K.flat('rete', rete_loops(), .018, .005, gold, par=P['rete'])
    ru = [(-.88, .0), (-.86, .022), (-.1, .03), (-.07, .06), (.07, .06), (.1, .03), (.86, .022), (.88, 0), (.86, -.004), (.1, -.004), (.07, -.06), (-.07, -.06), (-.1, -.004), (-.86, -.004)]; K.flat('rule', [ru, hole(0, 0, .028)], .02, .004, steel, par=P['rule'])
    K.lathe('pin', [(0, .1), (.03, .095), (.044, .07), (.044, .045), (.026, .04), (.026, -.12), (0, -.12)], steel, 64).parent = P['pin']
    # a deep green studio: a soft floor of light behind, three cards that give the metal its edges
    bg = K.mat('bg', '#0d1f1b', 1, tex=lambda n, l, p: None); g = K.mat('glow', '#2f6b58', 1, emit=.0); 
    def glow(n, l, p): t = n.new('ShaderNodeTexGradient'); t.gradient_type = 'SPHERICAL'; c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeMapping'); s.inputs['Scale'].default_value = (.16, .11, 1); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#071310'); r.color_ramp.elements[1].color = lin('#2f7a62'); e = n.new('ShaderNodeEmission'); l.new(c.outputs['Object'], s.inputs['Vector']); l.new(s.outputs[0], t.inputs['Vector']); l.new(t.outputs['Fac'], r.inputs['Fac']); im = n.new('ShaderNodeTexImage'); im.image = pi; im.extension = 'CLIP'; ms = n.new('ShaderNodeMapping'); ms.inputs['Location'].default_value = (.5, .5, 0); ms.inputs['Scale'].default_value = (.085, .085, 1); ms.inputs['Rotation'].default_value = (0, 0, .4); l.new(c.outputs['Object'], ms.inputs['Vector']); l.new(ms.outputs[0], im.inputs['Vector']); ad = n.new('ShaderNodeMix'); ad.data_type = 'RGBA'; ad.blend_type = 'ADD'; ad.inputs[0].default_value = 1; mu = n.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; mu.inputs[7].default_value = lin('#5d8a5a'); l.new(im.outputs['Color'], mu.inputs[6]); l.new(r.outputs[0], ad.inputs[6]); l.new(mu.outputs[2], ad.inputs[7]); l.new(ad.outputs[2], e.inputs['Color']); l.new(e.outputs[0], n['Material Output'].inputs['Surface'])
    K.mesh('back', [(-14, -14, 0), (14, -14, 0), (14, 14, 0), (-14, 14, 0)], [(0, 1, 2, 3)], K.mat('back', '#000000', 1, tex=glow), loc=(0, 0, -5.5))
    K.area((-3.2, 2.6, 3.4), (0, 0, 0), 2.2, 120, '#fff0d0', 4); K.area((3.6, -1.2, 2.4), (0, 0, 0), .7, 110, '#ffd08a', 5); K.area((.5, -4.2, 1.2), (0, 0, 0), 4, 50, '#9fe0cc', 1); sw = K.area((-4, 0, 4.4), (0, 0, 0), .35, 120, '#ffffff', 6)
    # wide soft cards all round, so that brass always has something bright to mirror when the parts turn
    for a in range(0, 360, 60): K.area((6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a)), 1.5 + 2 * (a % 120 == 0)), (0, 0, 0), 3.2, 85, '#ffe9c4' if a % 120 else '#d9fff2', 1.6)
    rng = np.random.default_rng(2); dust = []; dm = K.mat('dust', '#ffe2a0', 1, emit=3); ico = None
    import bmesh; me = bpy.data.meshes.new('d'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.005); bm.to_mesh(me); bm.free()
    for i in range(46): p = rng.uniform([-1.8, -3, -2.5], [1.8, 3, 2.2]); dust.append((K.add('d', me, dm, loc=p), p, rng.uniform(0, 6)))
    return dict(K=K, P=P, root=root, cam=K.cam(62, 3.2), sw=sw, dust=dust)
def frame(bpy, ctx, S, i, t):
    P, K = S['P'], S['K']; ex = ease(1.5, 3.4, t) - ease(7.9, 9.3, t); Z = {'mater': -.95, 'plate': -.3, 'rete': .32, 'rule': .85, 'pin': 1.3}; z0 = {'mater': 0, 'plate': .012, 'rete': .045, 'rule': .075, 'pin': .06}
    for n in P: P[n].location.z = z0[n] + ex * Z[n] * 1.05
    P['rete'].rotation_euler.z = math.radians(-20 + 24 * t + 60 * ease(9.2, 11, t)); P['rule'].rotation_euler.z = math.radians(35 - 40 * ease(3.6, 7.5, t) + 70 * ease(9.2, 10.6, t)); S['root'].rotation_euler = (math.radians(mix(-6, -30, ex)), math.radians(mix(-30 + 24 * ease(0, 1.6, t), 40 - 12 * (t - 3.4) / 4, ex) + 8 * ease(8.6, 11, t)), math.radians(mix(3, -6, ex)))
    d = mix(mix(2.6, 5.4, ease(0, 2, t)), 6.0, ex); K.look(S['cam'], (0, mix(.05, .1, ex), d), (0, mix(.2, .12, ex) - .12 * ease(8.4, 9.6, t) + .05 * ease(0, 2, t), 0), focus=(0, 0, .1 + .3 * ex), up=(0, 1, 0)); S['cam'].data.dof.aperture_fstop = mix(3.2, 6, ex)
    S['sw'].location.x = -5 + 10 * ((t * .22) % 1)
    for o, p, a in S['dust']: o.location = (p[0] + .08 * math.sin(t * .5 + a), p[1] + .05 * t - .2, p[2])
    # where the words may point: the parts, as seen by the camera
    import json, mathutils; from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update(); A = {}
    for n, p in {'mater': (-.93, -.35, 0), 'plate': (-.5, -.6, 0), 'rete': (.62, .55, 0), 'rule': (.8, .01, 0)}.items():
        o = P[n]; q = mathutils.Vector(p) if n != 'rete' else mathutils.Matrix.Rotation(-o.rotation_euler.z, 3, 'Z') @ mathutils.Vector(p); c = w2c(bpy.context.scene, S['cam'], o.matrix_world @ q); A[n] = [round(c.x, 4), round(1 - c.y, 4)]
    os.makedirs(ctx['out'] + '/anchors', exist_ok=True); json.dump(A, open(f"{ctx['out']}/anchors/{i:05d}.json", 'w'))
