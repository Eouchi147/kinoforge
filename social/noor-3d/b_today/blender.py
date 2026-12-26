"""The Wells of Badr, today: a table by a window just before sunset, a glass of water nobody touches, a clock, a dark phone, the city behind the glass, one date and half a glass. No person; metres. The window looks along +y, toward the sun."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from lands import *
SETTINGS = {'samples': 80, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 9}; EACH = 10.; TZ = .74
def V(on, sky, a, b, lens=(40, 44), room=1., **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, room=room, k=k)
SUN = dict(toward=(-.16, 1), sun=7, height=.17, sunc='#ffb870', glow=1.2); LOW = dict(toward=(-.10, 1), sun=4.2, height=.085, sunc='#ff9a55', glow=1.3)
SHOTS = [
 V('glass plate', 'gold', ((.52, -1.05, 1.16), (.0, .05, TZ + .06)), ((.26, -.74, .98), (.0, .05, TZ + .06)), (38, 44), **SUN),
 V('glass plate', 'gold', ((-.62, -.55, .93), (.03, .08, TZ + .05)), ((-.40, -.66, .90), (.03, .08, TZ + .05)), (42, 44), **LOW),
 V('glass plate', 'gold', ((.06, -.52, .885), (.0, .08, TZ + .062)), ((.0, -.36, .865), (.0, .08, TZ + .064)), (50, 58), **LOW),
 V('glass plate', 'dusk', ((.0, -.36, .865), (.0, .08, TZ + .064)), ((.0, -.33, .862), (.0, .08, TZ + .064)), (58, 60), toward=(-.06, 1), sun=1.6, height=.05, sunc='#ff8c48', glow=1.3, power=1.5),
 V('clock', 'gold', ((-.25, .25, 1.62), (-1.92, .75, 1.72)), ((-.62, .42, 1.66), (-1.92, .75, 1.72)), (44, 50), 14, **SUN),
 V('phone', 'dusk', ((-.40, -.62, 1.02), (.0, .02, TZ)), ((-.20, -.48, .95), (.0, .02, TZ)), (44, 50), 10, toward=(.2, 1), sun=.5, height=.06, glow=.9, power=2.2),
 V('city', 'night', ((.35, -.1, 1.45), (-.35, 3.2, 1.36)), ((.12, .55, 1.42), (-.45, 3.2, 1.30)), (28, 30), .5, glow=1.),
 V('half one', 'gold', ((-.30, -.56, 1.00), (.03, .03, TZ + .03)), ((-.12, -.44, .97), (.03, .03, TZ + .03)), (46, 52), **LOW)]
DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 3000.); G = {}; rng = np.random.default_rng(3)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    wall = tile(K, 'wall', 'white_plaster_02', 2.4, '#d9cdb8', .92, .5); fl = tile(K, 'floor', 'herringbone_parquet', 1.5, '#a87c55', .45, .8); wood = tile(K, 'tab', 'oak_veneer_01', 1.1, '#b98a5c', .42, .7); fr = K.mat('frame', '#2d2b27', .5); lin_ = tile(K, 'lin', 'rough_linen', .3, '#d8d0bf', .97, 1.2); X0, X1, Y0, Y1 = -2., 2.2, -2.6, 1.6
    g('_', K.box('floor', (4.4, 4.4, .1), fl, 0, loc=(.1, -.5, -.05)), K.box('ceil', (4.4, 4.4, .1), wall, 0, loc=(.1, -.5, 2.75)), K.box('left', (.1, 4.4, 2.8), wall, 0, loc=(X0 - .05, -.5, 1.35)), K.box('right', (.1, 4.4, 2.8), wall, 0, loc=(X1 + .05, -.5, 1.35)), K.box('back', (4.4, .1, 2.8), wall, 0, loc=(.1, Y0 - .05, 1.35)))
    wx, ww, z0, z1 = 0., 2.3, .55, 2.35; g('_', K.box('wl', (wx - ww / 2 - X0, .22, 2.8), wall, 0, loc=((X0 + wx - ww / 2) / 2, Y1 + .11, 1.35)), K.box('wr', (X1 - wx - ww / 2, .22, 2.8), wall, 0, loc=((X1 + wx + ww / 2) / 2, Y1 + .11, 1.35)), K.box('wb', (ww, .22, z0), wall, 0, loc=(wx, Y1 + .11, z0 / 2)), K.box('wt', (ww, .22, 2.75 - z1), wall, 0, loc=(wx, Y1 + .11, (z1 + 2.75) / 2)), K.box('sill', (ww + .16, .34, .04), wall, .008, loc=(wx, Y1 + .08, z0 + .01)))
    for x in (-ww / 2 + .03, -ww / 6 - .08, ww / 2 - .03): g('_', K.box('mu', (.055, .07, z1 - z0), fr, .006, loc=(wx + x, Y1 + .15, (z0 + z1) / 2)))
    for z in (z0 + .05, z1 - .03): g('_', K.box('mh', (ww, .07, .055), fr, .006, loc=(wx, Y1 + .15, z)))
    # curtains, thin linen that lets the sun through
    cm = K.mat('curt', '#efe3cc', .9, Subsurface_Weight=0); n, l = cm.node_tree.nodes, cm.node_tree.links; tl = n.new('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value = lin('#f0dcb8'); mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .5; l.new(n['Principled BSDF'].outputs[0], mx.inputs[1]); l.new(tl.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs['Surface'])
    for s in (-1, 1): q, z = np.meshgrid(np.linspace(0, 1, 200), np.linspace(.04, 2.52, 60)); x = wx + s * (ww / 2 + .24 - .52 * q); y = Y1 - .09 + .035 * np.sin(q * 46 + .8 * np.sin(z * 1.3)) * (.75 + .25 * np.sin(z * 2 + s)) + .012 * np.sin(q * 90); g('_', K.grid('curtain', x, y, z, cm))
    g('_', K.lathe('rod', [(0, -1.55), (.011, -1.55), (.011, 1.55), (0, 1.55)], fr, 16, loc=(wx, Y1 - .09, 2.54), rot=(0, math.pi / 2, 0)))
    # the table and its things
    g('_', K.lathe('top', [(0, 0), (.60, 0), (.625, .010), (.627, .022), (.615, .032), (0, .032)], wood, 160, loc=(0, .1, TZ - .032)), K.lathe('leg', [(0, 0), (.27, 0), (.27, .018), (.05, .05), (.038, .30), (.04, TZ - .06), (.16, TZ - .032), (0, TZ - .032)], fr, 90, loc=(0, .1, 0)))
    for q, x, y, a in (('dining_chair_02', .85, .45, -1.9), ('dining_chair_02', -.72, .62, 2.3)):
        m = prop(K, q)
        if m: s = .86 / m['size'][2]; o = g('_', K.add('chair', m, loc=(x, y, 0), rot=(0, 0, a))); o.scale = (s,) * 3
    m = prop(K, 'potted_plant_01')
    if m: s = .75 / m['size'][2]; o = g('_', K.add('plant', m, loc=(1.62, 1.05, 0))); o.scale = (s,) * 3
    gl = K.mat('glass', '#ffffff', .0, Transmission_Weight=1., IOR=1.48); wt = K.mat('water', '#ffffff', .0, Transmission_Weight=1., IOR=1.33); cer = K.mat('cer', '#c9b99a', .45, bump=(40, .15, .002)); K.mat('dt', '#451f0d', .26, bump=(260, .35, .0006), Coat_Weight=.5, Coat_Roughness=.2)
    def tumbler(k, x, y, full):
        R, h, t = .036, .112, .0016; P = [(0, 0), (R * .86, 0), (R * .90, .003)] + [(R * (.90 + .10 * q), .003 + (h - .003) * q) for q in np.linspace(.05, 1, 12)] + [(R - t / 2, h + t * .5), (R - t, h)] + [((R * (.90 + .10 * q)) - t, .003 + (h - .003) * q) for q in np.linspace(.95, .06, 12)] + [(R * .84, .009), (0, .008)]; a = g(k, K.lathe('glass', P, gl, 160, loc=(x, y, TZ))); top = .009 + (h - .012) * full; r = lambda z: R * (.90 + .10 * z / h) - t * .55; b = g(k, K.lathe('water', [(0, .0085), (R * .83, .0085)] + [(r(z), z) for z in np.linspace(.012, top, 14)] + [(r(top) - .0012, top - .0006), (0, top - .0007)], wt, 160, loc=(x, y, TZ))); a.visible_shadow = b.visible_shadow = False
    tumbler('glass', .0, .05, .86); tumbler('half', .055, .03, .42)
    g('plate', K.lathe('plate', [(0, 0), (.055, 0), (.058, .004), (.095, .014), (.100, .018), (.098, .019), (.057, .008), (0, .006)], cer, 120, loc=(.155, .16, TZ)))
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import importlib.util; q = importlib.util.spec_from_file_location('bthings', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b_things', 'blender.py')); BT = importlib.util.module_from_spec(q); q.loader.exec_module(BT); dme = BT.date(K, K.D.materials['dt'])
    for i in range(5): a = i * 1.26 + .4; g('plate', K.add('date', dme, loc=(.155 + .028 * math.cos(a), .16 + .026 * math.sin(a), TZ + .0175), rot=(math.pi / 2, rng.uniform(0, 6), a * 1.7)))
    g('one', K.add('date', dme, loc=(-.045, .02, TZ + .0105), rot=(math.pi / 2, 1., 1.1))); u, v = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(-1, 1, 70)); o = g('plate', K.grid('nap', u * .085, v * .06 * (1 + .03 * np.sin(u * 4)), .004 + .007 * np.sqrt(np.clip(1 - np.abs(v) ** 6, 0, 1)), lin_, loc=(.345, .10, TZ), rot=(0, 0, -.35))); o.modifiers.new('t', 'SOLIDIFY').thickness = .006
    # the phone, its screen dark
    bk = K.mat('ph', '#0c0d10', .06, Coat_Weight=1.); ed = K.mat('phe', '#5b6067', .3, 1); g('phone', K.box('pe', (.0735, .150, .0080), ed, .0036, loc=(0, .02, TZ + .0042), rot=(0, 0, .35)), K.box('ps', (.0700, .1465, .0012), bk, .0005, loc=(0, .02, TZ + .0083), rot=(0, 0, .35)))
    # the clock: a plain round one; twelve strokes, no numbers; a few minutes before sunset
    e = g('clock', K.empty('ck', (X0 + .012, .75, 1.72))); e.rotation_euler = (0, math.pi / 2, 0); face = K.mat('face', '#efe8d9', .6); g('clock', K.lathe('rim', [(.150, 0), (.166, 0), (.168, .022), (.160, .034), (.150, .034), (.148, .012)], wood, 160, par=e), K.lathe('fc', [(0, .010), (.150, .010)], face, 120, par=e))
    g('clock', K.point((-.95, -.25, 2.05), 9, '#ffb066', .05))
    for i in range(12): a = i * math.pi / 6; r = .132; b = i % 3 == 0; g('clock', K.box('tk', (.022 if b else .012, .0042 if b else .0026, .0016), fr, 0, loc=(r * math.cos(a) * 1, r * math.sin(a), .0112), rot=(0, 0, a), par=e))
    hd = lambda L, w, a, z: g('clock', K.box('hd', (L, w, .0014), fr, .0004, loc=(math.cos(a) * L * .40, math.sin(a) * L * .40, z), rot=(0, 0, a), par=e)); up = math.pi; cw = lambda deg: up - math.radians(deg); hd(.085, .0062, cw(30 * (6 + 38 / 60)), .0135); mh = hd(.125, .0042, cw(38 * 6), .0155); g('clock', K.lathe('hub', [(0, .018), (.0055, .017), (.006, .012)], fr, 30, par=e)); red = K.mat('sec', '#b2512f', .5); sh = g('clock', K.box('sd', (.150, .0018, .0010), red, 0, par=e))
    # the city outside: many windows, some lit
    def win(n, l, p):
        c = n.new('ShaderNodeTexCoord'); b = n.new('ShaderNodeTexBrick'); b.offset = 0; b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = 2.6; b.inputs['Row Height'].default_value = 3.1; b.inputs['Mortar Size'].default_value = .55; b.inputs['Color1'].default_value = (0, 0, 0, 1); b.inputs['Color2'].default_value = (1, 1, 1, 1); b.inputs['Mortar'].default_value = (0, 0, 0, 1); m = n.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value = (math.pi / 2, 0, 0); l.new(c.outputs['Object'], m.inputs[0]); l.new(m.outputs[0], b.inputs['Vector']); r = n.new('ShaderNodeMath'); r.operation = 'GREATER_THAN'; r.inputs[1].default_value = .62; l.new(b.outputs['Color'], r.inputs[0]); e = n.new('ShaderNodeMath'); e.name = 'LIT'; e.operation = 'MULTIPLY'; e.inputs[1].default_value = 2; l.new(r.outputs[0], e.inputs[0]); p.inputs['Emission Color'].default_value = lin('#ffc27a'); l.new(e.outputs[0], p.inputs['Emission Strength'])
    bm = [K.mat('bld%d' % i, c, .8, tex=win, haze=(120, 1500, '#d2b28e', .9)) for i, c in enumerate(('#8b7f73', '#a08d79', '#6f6a68', '#94735b'))]
    for i in range(170):
        y = 45 + 900 * rng.random() ** 1.5; x = rng.uniform(-1, 1) * (y * .85 + 20); w, d, h = rng.uniform(12, 26), rng.uniform(12, 22), rng.uniform(9, 26) * (1 + .7 * (rng.random() < .12)); g('_', K.box('b', (w, d, h), bm[i % 4], 0, loc=(x, y, h / 2 - 20), rot=(0, 0, rng.normal(0, .08))))
    g('_', K.box('gr', (3000, 3000, 1), K.mat('gr', '#5c5a55', .95, haze=(120, 1500, '#d2b28e', .9)), 0, loc=(0, 1500, -20.5))); a = K.area((.2, -2.2, 2.2), (.0, .3, .8), 1.8, 0, '#cfdcf2')
    return dict(K=K, H=H, G=G, cam=K.cam(45, 5.6), bm=bm, fill=a, sh=sh)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']
    if S.get('n') != n:
        S['n'] = n
        for q, obs in S['G'].items():
            for o in obs: o.hide_render = not (q == '_' or q in on)
        S['H'].set(s['sky'], **s['k']); nt = s['sky'] == 'night'; S['fill'].data.energy = 7 * s['room']; haze(K, S['bm'] + [K.D.materials['gr']], 120, 1500, {'gold': '#d8b48c', 'dusk': '#6f7488'}.get(s['sky'], '#1f3550'), .9)
        for m in S['bm']: m.node_tree.nodes['LIT'].inputs[1].default_value = {'gold': .5, 'dusk': 1.6}.get(s['sky'], 3.2)
    a = math.pi - math.radians(6 * math.floor(20 + u * 10)); S['sh'].location = (math.cos(a) * .045, math.sin(a) * .045, .0170); S['sh'].rotation_euler = (0, 0, a)
    e, q = camera_move(s, u); c = S['cam'].data; f = float(np.linalg.norm(q[1] - q[0])); c.dof.use_dof = True; c.dof.focus_distance = f; c.dof.aperture_fstop = 4. if f < 1.2 else 8.; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
