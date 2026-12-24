"""The Road, inside the houses: the clay room of The Cave (house/blender.py) in its hardest years: two lamps that go out one after the other, the paper on the wall, the empty pot, the bags of gold, the bed with the green cloak, the bag tied with a belt, the prayer mat then and now. No person, no shadow of one; metres."""
import importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
from drape import drape, finish
q = importlib.util.spec_from_file_location('housescene', os.path.join(HERE, '..', 'house', 'blender.py')); HS = importlib.util.module_from_spec(q); q.loader.exec_module(HS); V, NIGHT, DAWN, DAY, GOLD, WARM, STAR = HS.V, HS.NIGHT, HS.DAWN, HS.DAY, HS.GOLD, HS.WARM, HS.STAR
SETTINGS = HS.SETTINGS; EACH = 10.; W_, C_ = '#ffd2a0', '#9fbce6'; LOW = dict(NIGHT, lamp=15, sky=NIGHT['sky'] * 3.2)
SHOTS = [
 # the year of sadness
 V('lampa lampb', LOW, ((-.75, -1.1, .72), (.1, .75, .16)), ((-.45, -.75, .6), (.1, .75, .15)), (36, 38)),                              # two lamps
 V('lampa! lampb', LOW, ((-.45, -.75, .6), (.1, .75, .15)), ((-.05, -.5, .5), (.2, .75, .14)), (38, 42)),                                # the first goes out
 V('cloak lampb', dict(LOW, sun=1.7, sunc=C_, sky=LOW['sky'] * 5), ((.06, -.58, .84), (.02, .86, .14)), ((.0, -.40, .74), (-.02, .87, .13)), (29, 31), door=1.5),                            # the folded cloak
 V('lampb! two2', LOW, ((.10, -.45, .52), (.26, .55, .09)), ((.16, -.22, .42), (.28, .57, .08)), (38, 41)),                               # the second goes out
 V('', dict(DAY, sun=14), ((.75, -1.3, 1.2), (-.7, .9, .4)), ((.45, -.9, 1.1), (-.6, .7, .3)), (30, 32), door=1.5),                       # joy: the light of the door runs over the floor
 V('water folded', DAY, ((-.05, .85, .52), (-.92, 1.75, .06)), ((-.35, 1.05, .42), (-.92, 1.75, .05)), (38, 42), door=1.45),              # clean water, a folded cloth
 V('hang', dict(GOLD, sun=6), ((.55, .3, 1.45), (1.96, .5, 1.5)), ((.95, .25, 1.48), (1.96, .5, 1.5)), (36, 40), key=((-1.2, -1.4, 2.1), (1.95, .5, 1.45), 46, .10, '#ffd8a6')),
 V('empty leaves', dict(DAY, sky=1.3, sun=0), ((-.5, -.55, .8), (0, .35, .10)), ((-.2, -.35, .92), (0, .35, .08)), (38, 42), door=1.2),
 V('table round lamp3', LOW, ((-1.15, -1.2, 1.35), (.15, .5, .28)), ((-.6, -1.45, 1.55), (.15, .5, .25)), (32, 32)),                      # the meeting: many empty seats
 # the bags of the people who hated him
 V('gold lamp2', NIGHT, ((-.65, -.45, 1.2), (-1.98, .2, 1.10)), ((-1.05, -.1, 1.14), (-1.98, .2, 1.08)), (40, 46), key=((.2, -.9, 1.9), (-2, .2, 1.1), 5, .5, W_)),
 V('row', DAY, ((-.1, 1.0, .48), (-1.0, 2.22, .05)), ((-.62, 1.05, .40), (-1.12, 2.22, .05)), (36, 40), door=1.5),
 # the bed
 V('bedgreen lamp', NIGHT, ((-.8, -.75, .82), (.45, 1.05, .22)), ((-.35, -.4, .7), (.5, 1.05, .22)), (36, 40)),
 V('bed thrown', DAY, ((-.7, -.6, .95), (.45, 1.1, .15)), ((-.2, -.5, .9), (.5, 1.1, .15)), (34, 38), door=1.45),
 V('torch', dict(NIGHT, lamp=0, sky=.4), ((-.35, .75, .22), (-1.02, 2.5, .10)), ((-.55, 1.15, .16), (-1.02, 2.5, .07)), (36, 42), key=((-1.0, 3.6, .25), (-1.0, 1.5, .0), 60, .5, '#ff9a48')),  # torchlight under the door
 # food for the road
 V('belt milk2 lamp', NIGHT, ((-.35, -.35, .5), (-.05, .62, .12)), ((-.12, -.15, .4), (-.05, .62, .11)), (40, 46)),
 V('saddle', dict(GOLD, sun=9), ((.1, .3, .72), (-.95, 1.95, .25)), ((-.35, .35, .66), (-.95, 1.95, .24)), (32, 34), door=1.5),
 # the prayer mat, that dawn and today
 V('mat', DAWN, ((-.25, -1.6, .85), (.45, .55, .02)), ((-.05, -1.25, .72), (.5, .6, .02)), (34, 36), door=0),
 V('mat glass', dict(DAWN, sun=6), ((.0, -1.5, .75), (.7, 1.2, .35)), ((.2, -1.75, .85), (.75, 1.4, .55)), (30, 28), door=0),
 # one cloak, seen from closer, for the upright films
 V('cloak', DAY, ((.10, -.55, .84), (-.20, .86, .14)), ((.02, -.40, .76), (-.22, .87, .13)), (27, 29), door=1.5)]
HS.SHOTS = SHOTS; DURATION = EACH * len(SHOTS); THREAD = ('#b5382a', '#2f6b8a', '#d9a441', '#4c7a44', '#e6dcc8', '#7a3b6b')
def build(bpy, ctx):
    S = HS.build(bpy, ctx); K, G, M = S['K'], S['G'], bpy.data.materials; g = lambda k, *o: (G.setdefault(k, []).extend(x for x in o if x), o[0])[1]; rng = np.random.default_rng(23); linen, wool, wood, dark, pot, leather = M['linen'], M['wool'], M['wood'], M['beam'], M['pot'], M['leather'] if 'leather' in M else K.mat('leather', '#7a4b2b', .6, bump=(40, .4, .004))
    fl = K.box('fl2', (4, 5, .1), None, 0, loc=(0, 0, -.044)); fl.hide_render = True; hid = []; bump = lambda *a, **k: hid.append(K.box('u', *a, bevel=.03, **k)) or hid[-1]
    # two lamps of its own kind, each with its light, so that one can go out
    fm = K.mat('flamer', '#ff9d3c', 1, emit=26); prof = [(.0001, 0), (.0062, .006), (.0074, .013), (.0052, .024), (.002, .036), (0, .043)]; S['RL'] = {}
    for k, x, y in (('lampa', -.28, .72), ('lampb', .52, .78)):
        g(k, K.lathe('lamp', [(0, 0), (.036, 0), (.058, .016), (.06, .03), (.034, .042), (.018, .042), (0, .03)], pot, 48, loc=(x, y, .004)), K.lathe('spout', [(.017, 0), (.014, .045), (.009, .05), (0, .05)], pot, 20, loc=(x + .045, y, .028), rot=(0, 1.25, 0))); f = K.lathe('fl', prof, fm, 24, loc=(x + .092, y, .046)); f.visible_shadow = False; g(k, f); S['RL'][k] = (K.point((x + .092, y, .09), 0, '#ff9f4a', .012), f)
    g('water', K.lathe('basin', [(0, 0), (.09, 0), (.095, .012), (.17, .05), (.21, .10), (.203, .102), (.162, .056), (0, .022)], M['pale'], 96, loc=(-.92, 1.75, .004)), K.lathe('wt', [(0, .078), (.186, .078)], M['water'], 64, loc=(-.92, 1.75, .004)))
    [g('folded', K.box('fd', (.30 - .012 * i, .21 - .01 * i, .022), linen, .010, loc=(-.52 + .004 * i, 1.72, .016 + .023 * i), rot=(0, 0, .10 + .02 * i))) for i in range(4)]
    # the paper of the boycott: worms ate all of it but its first words, "In Your name, O God" (set in code: words.png); the other lines are only stains and holes
    def ink(n, l, p):
        a = np.full((900, 660, 3), (224, 200, 152), np.float32); yy, xx = np.mgrid[:900, :660]; a *= (.80 + .34 * noise(xx / 160., yy / 160., 7, 6))[..., None]; r = np.random.default_rng(5)
        for j in range(17):
            y0 = 90 + j * 43; x = 590
            while x > 80 + (180 if j == 16 else 0):
                w = int(r.uniform(18, 74)); t = np.arange(w); y = y0 + 6 * np.sin(t / r.uniform(5, 11) + r.uniform(0, 6)) + r.normal(0, 1.5)
                for q, v in zip(x - t, y): a[int(v) - 2:int(v) + 3, int(q) - 1:int(q) + 2] = (46, 32, 22)
                if r.random() < .5: a[int(y0 - 17):int(y0 - 12), x - w // 2:x - w // 2 + 5] = (46, 32, 22)
                if r.random() < .3: a[int(y0 - 20):int(y0 + 2), x - 4:x] = (46, 32, 22)
                x -= w + int(r.uniform(7, 22))
        import cv2
        base = np.full_like(a, 0); base[:] = (224, 200, 152); base *= (.80 + .34 * noise(xx / 160., yy / 160., 7, 6))[..., None]; a = base * .78 + cv2.GaussianBlur(a, (0, 0), 4.) * .22; hole = noise(xx / 46. + 3, yy / 46., 19, 5) - .16 * np.clip(yy / 900. - .25, 0, .75) * 2.2; k = np.clip((.37 - hole) / .022, 0, 1) * (yy > 285); a = a * (1 - .62 * np.clip((.42 - hole) / .05, 0, 1) * (yy > 285))[..., None]; a = a * (1 - k)[..., None] + np.array((26, 17, 10)) * k[..., None]
        w_ = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.png'), -1); al = (w_[..., 3:].astype(np.float32) / 255) * (.72 + .5 * noise(xx[:220] / 9., yy[:220] / 9., 23, 4))[..., None].clip(0, 1); a[60:280] = a[60:280] * (1 - al) + np.array((40, 26, 16)) * al
        c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / .44, 1 / .60, 1); m.inputs['Location'].default_value = (.5, .5, 0); l.new(c.outputs['Object'], m.inputs[0]); t = n.new('ShaderNodeTexImage'); t.image = K.image(np.clip(a, 0, 255).astype(np.uint8), 'skin'); l.new(m.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Base Color'])
    xx, yy = np.meshgrid(np.linspace(-.22, .22, 90), np.linspace(-.30, .30, 120)); ed = .012 * (noise(xx * 0 + np.sign(xx) * 2 + 4, yy * 14, 33, 4) - .5) * np.clip(np.abs(xx) / .22, 0, 1) ** 6; zz = .012 + .05 * np.clip(-yy / .30, 0, 1) ** 3 + .014 * np.sin(xx * 9 + 1) * np.clip(.35 - yy, 0, 1) + .03 * np.clip(np.abs(xx) / .22, 0, 1) ** 5 * np.clip(.1 - yy, 0, 1); g('hang', K.grid('skin', xx + ed * 2, yy, zz, K.mat('skinm', '#e0c898', .85, tex=ink, Subsurface_Weight=.1), loc=(1.94, .5, 1.5), rot=(math.pi / 2, 0, -math.pi / 2)), *[K.lathe('peg', [(0, 0), (.007, 0), (.009, .03), (.013, .034), (.010, .045), (0, .047)], dark, 20, loc=(1.95, .5 + s, 1.775), rot=(0, -math.pi / 2, 0)) for s in (-.17, .17)])
    # the empty pot, dry leaves
    g('empty', K.lathe('potb', [(0, 0), (.1, 0), (.19, .07), (.215, .15), (.18, .235), (.135, .265), (.15, .295), (.138, .297), (.122, .265), (.17, .22), (.19, .15), (.12, .04), (0, .03)], M['sooty'], 96, loc=(0, .35, .004))); lm = [K.mat('lf%d' % i, c, .9, bump=(60, .4, .002)) for i, c in enumerate(('#8a7440', '#6f6a3a', '#9a7a46'))]
    for i in range(46):
        a, r = rng.uniform(0, 6.3), .05 + .55 * rng.random(); inside = i < 9; x, y, z = (.07 * math.cos(a), .35 + .07 * math.sin(a), .055) if inside else (r * math.cos(a), .35 + r * math.sin(a) * .8, .012); u, v = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(-1, 1, 7)); wd = (1 - u ** 2) ** .8 * .011; g('leaves', K.grid('lf', u * .034, v * wd, .010 * u ** 2 * rng.uniform(-.3, 1.2) + .35 * (v * wd) ** 2 * 60, lm[i % 3], loc=(x, y, z + .004), rot=(rng.normal(0, .35), rng.normal(0, .35), rng.uniform(0, 6))))
    # flat cushions around the table
    for i in range(9): a = i / 9 * 6.283 + .2; g('round', K.box('cu', (.30, .26, .075), (wool, M['red'], linen)[i % 3], .034, loc=(.15 + .78 * math.cos(a), .5 + .78 * math.sin(a), .040), rot=(0, 0, a + math.pi / 2)))
    # the bags again, set in a row by the door
    src = [o for o in G['goldt'] if o.name.startswith('pouch')][:1]
    for i, c in enumerate(THREAD):
        o = src[0].copy(); K.C.objects.link(o); s = (1.25, 1.45, 1.1)[i % 3]; o.scale = (s,) * 3; o.location = (-1.36 + .15 * i, 2.22 + .02 * (i % 2), .004); o.rotation_euler = (0, 0, i * 1.3); g('row', o, K.lathe('th', [(.0185 * s, .090 * s), (.0225 * s, .0965 * s), (.0185 * s, .103 * s)], K.mat('thr%d' % i, c, .8), 32, loc=o.location))
    # the bed again: a green cloak drawn over it, then thrown aside
    green = tile(K, 'green', 'rough_linen', .17, '#4f6b34', rough=.96, bump=1.5)
    def spread(name, s, t, mat, up, seed):
        """A cloth lying smooth over a low mattress with a pillow at its head, hanging over the sides. s, t: how far it reaches along and across, measured on the cloth."""
        A, B, H = .60, .31, .145 + up; X, Y = np.meshgrid(np.linspace(*s, 200), np.linspace(*t, 130)); soft = lambda q: .016 * np.logaddexp(0, q / .016); ox, oy = soft(np.abs(X) - A), soft(np.abs(Y) - B); d = np.hypot(ox, oy); n1 = noise(X * 9 + seed, Y * 9 + seed, seed, 3) - .5
        hang = np.clip(d / .12, 0, 1); w = .012 * np.sin(np.where(oy > ox, X * 38, Y * 38) + 5 * n1 + seed) * hang + .10 * d; sx, sy = np.sign(X), np.sign(Y); x = sx * (np.abs(X) - ox) + sx * (w + up) * (ox > .004); y = sy * (np.abs(Y) - oy) + sy * (w + up) * (oy > .004)
        k = lambda q: 1 / (1 + np.exp(-q / .018)); head = k(X + .53) * k(-.27 - X) * k(.23 - np.abs(Y)); z = np.maximum(.010 + up, H - d) + .055 * head * (1 - hang) + .006 * n1 * (1 - hang) + .004 * np.sin(X * 17 + Y * 5 + 6 * n1) * (1 - hang)
        c, q = math.cos(.1), math.sin(.1); return finish(K.grid(name, .55 + x * c - y * q, 1.05 + x * q + y * c, z, mat), .004)
    G['bed'][0].hide_render = True; G['bed'][0] = spread('sheet2', (-.71, .71), (-.42, .42), linen, 0, 3); m = K.box('matt', (1.16, .58, .10), wool, .03, loc=(.55, 1.05, .055), rot=(0, 0, .1)); mb = m.copy(); K.C.objects.link(mb)
    o = spread('cover2', (-.17, .73), (-.445, .445), green, .014, 3); g('bedgreen', o, m); sh = G['bed'][0].copy(); K.C.objects.link(sh); g('bedgreen', sh)
    g('thrown', drape(K, 'r_thrown', (1.0, .85), (-.32, .62, .28), [fl], green, .8, 110, 50, crumple=.16, seed=21)); bc = G['bed'].pop(1); G['bedcover'] = [bc]; G['bed'].append(mb)
    # food tied with half a belt; a bowl of milk
    sk = bump((.30, .24, .16), loc=(-.10, .66, .09), rot=(0, 0, .2)); g('belt', drape(K, 'r_bag', (.62, .56), (-.10, .66, .30), [sk, fl], linen, .3, 90, 45, crumple=.03, seed=17)); bl = K.mat('belt', '#8c2f26', .8, bump=(90, .5, .001))
    def band(name, pts, w): c = K.D.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.extrude = w; c.bevel_depth = .0012; sp = c.splines.new('NURBS'); sp.points.add(len(pts) - 1); [setattr(a, 'co', (*b, 1)) for a, b in zip(sp.points, pts)]; sp.use_endpoint_u = True; sp.order_u = 4; c.materials.append(bl); o = K.D.objects.new(name, c); K.C.objects.link(o); return o
    ca, sa = math.cos(.2), math.sin(.2); P = lambda a, b, z: (-.10 + a * ca - b * sa, .66 + a * sa + b * ca, z); g('belt', band('b1', [P(-.02, -.20, .006), P(-.015, -.158, .05), P(-.01, -.146, .14), P(0, -.10, .196), P(0, 0, .202), P(0, .10, .196), P(.01, .146, .14), P(.01, .16, .05), P(.01, .20, .006)], .017), band('b2', [P(-.004, -.01, .205), P(-.05, -.05, .226), P(-.09, -.11, .205), P(-.12, -.17, .13), P(-.15, -.215, .03), P(-.17, -.25, .006)], .015), band('b3', [P(.004, -.01, .205), P(.05, -.03, .228), P(.10, -.07, .200), P(.15, -.12, .12), P(.19, -.18, .02), P(.24, -.20, .006)], .015), K.box('kn', (.042, .036, .022), bl, .009, loc=P(0, -.008, .214), rot=(0, 0, .5)))
    g('milk2', K.lathe('bowl', [(0, 0), (.05, 0), (.052, .01), (.10, .046), (.125, .085), (.119, .086), (.094, .049), (0, .016)], M['pale'], 72, loc=(.26, .55, .004)), K.lathe('mk', [(0, .066), (.107, .066)], M['milk'], 64, loc=(.26, .55, .004)))
    # two saddles by the door: a frame of wood, a pad, a blanket
    for i, (x, y, a) in enumerate(((-1.18, 2.02, .25), (-.52, 1.86, -.2))):
        pd = bump((.52, .34, .20), loc=(x, y, .11), rot=(0, 0, a)); g('saddle', drape(K, 'r_sad%d' % i, (.80, .66), (x, y, .34), [pd, fl], (M['red'], wool)[i], a, 90, 45, crumple=.03, seed=31 + i))
        for s in (-1, 1): e = K.empty('sf', (x + s * .19 * math.cos(a), y + s * .19 * math.sin(a), .21)); e.rotation_euler = (0, 0, a); g('saddle', e, *[K.box('arm', (.04, .035, .36), wood, .01, loc=(0, d * .075, .12), rot=(d * .52, 0, 0), par=e) for d in (-1, 1)])
        for d in (-1, 1): g('saddle', K.box('bar', (.56, .035, .045), wood, .012, loc=(x - d * .13 * math.sin(a), y + d * .13 * math.cos(a), .27), rot=(0, 0, a)))
    # the mat of palm leaves; later a woven one, a glass of water and a window of today
    def weave(n, l, p):
        c = n.new('ShaderNodeTexCoord'); w = [n.new('ShaderNodeTexWave') for _ in range(2)]
        for q, d in zip(w, ('X', 'Y')): q.bands_direction = d; q.inputs['Scale'].default_value = 16; l.new(c.outputs['Object'], q.inputs['Vector'])
        m = n.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; l.new(w[0].outputs['Fac'], m.inputs[0]); l.new(w[1].outputs['Fac'], m.inputs[1]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#85693a'); r.color_ramp.elements[1].color = lin('#d9c08a'); l.new(m.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .7; b.inputs['Distance'].default_value = .005; l.new(m.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    xx, yy = np.meshgrid(np.linspace(-.36, .36, 100), np.linspace(-.66, .66, 160)); g('mat', K.grid('mat', xx, yy, .012 + .012 * noise(xx * 2.5, yy * 2.5, 6, 3) + .02 * np.clip((np.abs(yy) - .6) / .06, 0, 1) ** 2, K.mat('strawr', '#c9ad75', .9, tex=weave), loc=(.55, .55, 0), rot=(0, 0, -.12)))
    gl = K.mat('glassr', '#ffffff', .02, Transmission_Weight=1., IOR=1.45); g('glass', K.lathe('gls', [(0, 0), (.028, 0), (.033, .11), (.031, .11), (.0265, .006), (0, .006)], gl, 64, loc=(1.12, 1.2, .004)), K.lathe('w', [(0, .008), (.026, .008), (.0295, .075), (0, .075)], gl, 64, loc=(1.12, 1.2, .004)))
    S['tc'] = K.point((-1.35, 3.0, .35), 0, '#ff9a48', .05)
    for o in hid: o.hide_render = True
    return S
def shot(S, n, u):
    s = SHOTS[n]; out = [t for t in s['things'] if str(t).endswith('!')] if not isinstance(s['things'], str) else []; base = {str(t).rstrip('!') for t in s['things']}; keep = s['things']; s['things'] = base; HS.shot(S, n, u); s['things'] = keep
    for k, (p, f) in S['RL'].items(): v = 0 if k not in base else (1 - ease(.42, .72, u)) if k + '!' in out else 1; p.data.energy = 3.2 * v; f.hide_render = v < .03; f.scale = (max(.02, v) ** .5,) * 2 + (max(.02, v),)
    if S['RL']['lampa'][0].data.energy or S['RL']['lampb'][0].data.energy or 'lampa' in base or 'lampb' in base: S['fill'].data.energy = .25 * (S['RL']['lampa'][0].data.energy + S['RL']['lampb'][0].data.energy)
    S['tc'].data.energy = 0
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
