"""Made by Muslims: the phone of a thousand years ago. The astrolabe of ../astrolabe, for a whole film: it opens, its plate is changed for another city, its star map turns, it is found again in a hundred copies, and it reads the hour at night. Timed on the narrator (time.json)."""
import importlib.util, json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path.insert(0, D)
from kit3d import *
def load(n): q = importlib.util.spec_from_file_location(n, D + '/astrolabe/blender.py'); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
AS = load('as1'); T = json.load(open(H + '/time.json')); st, w = T['st'], T['w']; DURATION = T['end']; SETTINGS = dict(AS.SETTINGS)
STARS = {'aldebaran': (4.60, 16.5), 'vega': (18.62, 38.8), 'arcturus': (14.26, 19.2)}
def key(t, K):  # a value that rests on each key and glides to the next
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return mix(x, y, ease(a, b, t))
    return K[-1][1]
def build(bpy, ctx):
    S = AS.build(bpy, ctx); K, P = S['K'], S['P']; D_ = bpy.data
    # a second plate, drawn for Cordoba
    A2 = load('as2'); A2.LAT = math.radians(37.88); img = K.image(np.repeat(A2.plate_img()[..., None], 3, 2), 'plate2', True); p2 = K.empty('plate2', par=S['root'])
    for o in list(P['plate'].children):
        c = o.copy(); K.C.objects.link(c); c.parent = p2
        if o.name.startswith('pface'):
            c.data = o.data.copy(); m = o.data.materials[0].copy(); c.data.materials[0] = m
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE': n.image = img
    P['plate2'] = p2
    # many more of them, for the hundreds of ways and the makers of every city
    S['many'] = []; r = np.random.default_rng(4); parts = [n for n in ('mater', 'plate', 'rete', 'rule', 'pin')]
    for j in range(-4, 5):
        for i in range(-2, 3):
            x, y = 2.35 * i, 3.1 * j + (1.55 if i % 2 else 0)
            if i == 0 and j == 0: continue
            e = K.empty('m', (x, y, 0)); a, b = r.uniform(0, 6.28, 2)
            for n in parts:
                g = K.empty('mp', par=e); g.location.z = {'mater': 0, 'plate': .012, 'rete': .045, 'rule': .075, 'pin': .06}[n]; g.rotation_euler.z = a if n == 'rete' else b if n == 'rule' else 0
                for o in P[n].children: c = o.copy(); K.C.objects.link(c); c.parent = g
            S['many'].append((e, x, y, r.uniform(-1, 1, 2)))
    # the night behind it: NASA's map of the real stars, and one star to find
    def night(n, l, p):
        t = n.new('ShaderNodeTexImage'); t.image = D_.images.load(D + '/assets/starmap_2020_8k.jpg'); e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs['Strength'].default_value = 0; g = n.new('ShaderNodeMix'); g.data_type = 'RGBA'; g.blend_type = 'ADD'; g.inputs[0].default_value = 1; g.inputs[7].default_value = lin('#0b1630'); l.new(t.outputs['Color'], g.inputs[6]); l.new(g.outputs[2], e.inputs['Color'])
        x = n.new('ShaderNodeMixShader'); x.name = 'X'; x.inputs[0].default_value = 0; q = n.new('ShaderNodeBsdfTransparent'); l.new(q.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs['Surface'])
    m = K.mat('night', '#000000', 1, tex=night); o = K.mesh('night', [(-9, -14, 0), (9, -14, 0), (9, 14, 0), (-9, 14, 0)], [(0, 1, 2, 3)], m, loc=(0, 0, -5.2)); u = o.data.uv_layers.new(); [setattr(u.data[k], 'uv', c) for k, c in enumerate(((.10, .28), (.27, .28), (.27, .81), (.10, .81)))]; S['night'] = (o, m.node_tree.nodes); S['star'] = K.add('star', D_.meshes['d'], K.mat('star', '#fff3cf', 1, emit=60), loc=(1.15, 3.35, -4.9)); S['star'].scale = (7,) * 3
    S['lights'] = [(o, o.data.energy) for o in D_.objects if o.type == 'LIGHT']; S['big'] = K.area((0, 6, 14), (0, 0, 0), 16, 0, '#fff0d0'); return S
def pose(t):
    s = st; op = w[1][6]; trav = w[2][18]; chg = w[2][24]; cl = w[4][6]; asm = w[5][21]; nt = s[6] - .9; bow = w[7][7]
    return dict(ex=key(t, [(op - .15, 0), (op + 1.7, 1), (cl - .1, 1), (cl + 1.5, 0), (asm - 1.7, 0), (asm - .3, .8), (asm + .5, .8), (asm + 2.1, 0)]),
        ry=key(t, [(0, -74), (2.0, -8), (s[1], 14), (op + 1.7, 40), (s[3], 30), (w[3][14] - .2, 30), (cl, 22), (cl + 1.8, -6), (s[5], 8), (asm - 1.4, 6), (asm, 38), (asm + 2.2, -10), (s[6], -4), (s[7] + 1, 6)]),
        rx=key(t, [(0, -4), (s[1], -6), (op + 1.7, -30), (s[3], -30), (cl, -26), (cl + 1.8, -4), (asm - 1.4, -4), (asm, -28), (asm + 2.2, -4), (bow - .5, 0), (bow + 1.7, -68)]),
        d=key(t, [(0, 4.5), (2.4, 5.0), (s[1], 5.0), (op + 1.7, 6.0), (w[2][13], 5.6), (chg + .8, 5.8), (s[3], 5.6), (s[3] + 1.6, 4.5), (cl, 4.7), (cl + 1.8, 5.6), (s[5], 5.6), (w[5][12], 15.), (w[5][18], 15.6), (asm, 6.6), (asm + 2.2, 6.1), (s[6], 5.6), (w[6][11], 5.7), (s[7], 5.7), (bow + 1.7, 6.4)]),
        lo=key(t, [(0, .10), (2.4, -.16), (s[1], -.20), (op + 1.7, -.34), (s[3], -.34), (s[3] + 1.6, -.30), (cl + 1.8, -.16), (s[5], -.16), (w[5][12], -.9), (w[5][18], -.9), (asm, -.10), (asm + 2.2, -.08), (s[6], -.16), (s[7], -.24), (bow + 1.7, .75)]),
        foc=key(t, [(s[2] - .4, .1), (s[2] + .5, -.6), (s[3], -.3), (s[3] + 1.2, .5), (cl, .5), (cl + 1., .05)]),
        swap=ease(trav, chg + .75, t), many=ease(s[5] - .2, w[5][11], t) * (1 - ease(w[5][18], asm, t)), night=ease(nt, nt + 1.6, t),
        rete=key(t, [(0, -20), (s[3], 25), (w[3][14], 32), (w[4][2], 150), (cl, 158), (s[6] + 1.6, 190), (w[6][5], 200), (w[6][10] + .15, 268)]) + (0 if t > w[6][5] else 1.2 * t),
        rule=key(t, [(0, 35), (1.6, 30), (2.6, 62), (3.4, 62), (4.6, 18), (s[1], 10), (s[3], -14), (w[4][12], -60)] + [(w[4][13 + k] + .02, -60 + 34 * (k + 1)) for k in range(5) for _ in (0,)] + [(w[4][21], 110), (s[5], 118), (s[6], 60), (w[6][0] + .9, 78), (w[6][11], 78), (w[6][15], 40)]))
def frame(bpy, ctx, S, i, t):
    P, K = S['P'], S['K']; q = pose(t); ex = q['ex']; Z = {'mater': -.95, 'plate': -.3, 'plate2': -.3, 'rete': .32, 'rule': .85, 'pin': 1.3}; z0 = {'mater': 0, 'plate': .012, 'plate2': .012, 'rete': .045, 'rule': .075, 'pin': .06}; sw = q['swap']
    for n in P: P[n].location.z = z0[n] + ex * Z[n] * 1.05
    P['plate'].location.x = -4.6 * sw; P['plate2'].location.x = 4.6 * (1 - sw); P['plate'].rotation_euler.z = 1.1 * sw; P['plate2'].rotation_euler.z = -1.1 * (1 - sw)
    for n, hid in (('plate', sw > .999), ('plate2', sw < .001)): [setattr(o, 'hide_render', hid) for o in P[n].children]
    P['rete'].rotation_euler.z = math.radians(q['rete']); P['rule'].rotation_euler.z = math.radians(q['rule']); S['root'].rotation_euler = (math.radians(q['rx']), math.radians(q['ry'] + 2.2 * math.sin(t * .7)), math.radians(3 * math.sin(t * .5)))
    m = q['many']; far = 1 + 1.4 * (1 - m)
    for e, x, y, a in S['many']:
        e.location = (x * far, y * far, -.6 * (1 - m)); e.rotation_euler = (.10 * a[0] - .05, .22 * a[1] + .10 * math.sin(t * .8 + x + y), 0); hid = m < .02
        for g in e.children: [setattr(o, 'hide_render', hid) for o in g.children]
    n = q['night']; o, N = S['night']; o.hide_render = n < .002; N['X'].inputs[0].default_value = n; N['E'].inputs['Strength'].default_value = 1.7; S['star'].hide_render = n < .5
    for L, p in S['lights']: L.data.energy = p * (1 - .42 * n)
    bpy.data.objects['back'].scale = (1 + 1.1 * m,) * 3; S['big'].data.energy = 900 * m; S['big'].hide_render = m < .02
    C = S['cam']; d = q['d']; K.look(C, (0, q['lo'] + .06, d), (0, q['lo'], 0), focus=(0, 0, 0), up=(0, 1, 0)); C.data.dof.aperture_fstop = mix(mix(3.4, 6.5, max(ex, ease(0, 2, t) * .3)), 14, max(m, n * .5)); C.data.dof.focus_distance = max(.5, d - q['foc'])
    S['sw'].location.x = -5 + 10 * ((t * .19) % 1)
    for o, p, a in S['dust']: o.location = (p[0] + .08 * math.sin(t * .5 + a), p[1] + .05 * ((t * 1.) % 40) - .6, p[2])
    import mathutils; from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update(); A = {}; V = mathutils.Vector
    pt = {'mater': ('mater', (-.80, -.52, .04)), 'plate': ('plate', (-.5, -.6, .02)), 'plate2': ('plate2', (-.5, -.6, .02)), 'rule': ('rule', (.8, .01, 0)), 'city': ('plate2', (0, .0, .02))}
    for k, (ra, de) in STARS.items(): r = AS.dec(math.radians(de)); a = math.radians(ra * 15 - 90); pt[k] = ('rete', (r * math.cos(a), r * math.sin(a), .01))
    for k, (b, p) in pt.items(): c = w2c(bpy.context.scene, C, P[b].matrix_world @ V(p)); A[k] = [round(c.x, 4), round(1 - c.y, 4)]
    c = w2c(bpy.context.scene, C, S['star'].matrix_world.translation); A['star'] = [round(c.x, 4), round(1 - c.y, 4)]
    if ctx and ctx.get('out'): os.makedirs(ctx['out'] + '/anchors', exist_ok=True); json.dump(A, open(f"{ctx['out']}/anchors/{i:05d}.json", 'w'))
