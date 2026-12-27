"""The sky and the earth in The Cave: stars, the breaking day, the light that fills the horizon, the thin moon; the land from very high; the earth at night. Nothing in the sky is ever a figure: only light. The night land of that time has no lamps but two far cities; the last shot is tonight's earth (NASA, public domain)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import heavens
from kit3d import *
from heavens import *
SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 2}; EACH = 10.; MW = (5.229, 5.985, 3.294)
def D(el, az=0): e, a = math.radians(el), math.radians(az); return (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))
def V(sky, a, b, lens=(30, 31), on='', to=None, **k): return dict(sky=sky, a=a, b=b, lens=lens, on=on, to=to, k=k)
SHOTS = [
 V('night', D(24), D(26), (28, 28), glow=0), V('night', D(6, -10), D(52, 0), (28, 25), milky=MW), V('night', D(10, 30), D(12, 30), (28, 28), glow=0),
 V('night', D(16, -30), D(16, 10), (28, 28), to='dawn', milky=MW, toward=(0, 1)), V('night', D(30, -14), D(62, 8), (26, 22), milky=MW), V('cloud', D(24), D(26), (30, 30), glow=0),
 V('dusk', D(3), D(13), (26, 22), to='gold', toward=(0, 1), on='fill'), V('day', D(30, 40), D(32, 40), (28, 28), glow=0),
 V('night', D(30), D(30), (30, 38), on='one', glow=0), V('dusk', D(13, 2), D(8, -13), (38, 34), on='moon', toward=(.1, 1)), V('night', D(8, -13), D(9.5, -14), (34, 32), on='moon', glow=.3),
 # the land from very high, long ago
 V('night', None, None, (34, 34), on='land', glow=0, land=((41.5, 33.5, 3600), (40.5, 31.0, 3300))), V('night', None, None, (34, 34), on='land', glow=0, land=((41.0, 28.5, 2900), (40.0, 22.0, 900))),
 # tonight
 V('space', None, None, (38, 34), on='tonight', glow=0, land=((41.5, 24.0, 2600), (48.0, 24.0, 15500))),
 # the morning of Eid: the day is there already, blue above, gold low down
 V('dawn', D(9, -6), D(17, 6), (27, 25), to='gold', toward=(0, 1), glow=.35), V('cloud', D(12, 30), D(20, 42), (28, 26), glow=.2)]
STEP = {13: 6}; DURATION = EACH * len(SHOTS); SKY['space'] = (('#02040a',) * 5, '#02040a', 0) + SKY['night'][3:5] + (0,) + SKY['night'][6:]; RE = 100.  # the earth's radius here; 6371 km
def ll(lon, lat, r=RE): a, b = math.radians(lon), math.radians(lat); return np.array((r * math.cos(b) * math.cos(a), r * math.cos(b) * math.sin(a), r * math.sin(b)))
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 3000.); G = {}; g = lambda k, *o: G.setdefault(k, []).extend(o)
    for o in H.stars: q = o.copy(); q.scale = (1, 1, -1); K.C.objects.link(q); g('tonight', q)  # out in space there are stars below us too
    X, Y = np.meshgrid(np.linspace(-2600, 2600, 1000), np.linspace(-300, 2200, 420)); Z = -60 + 150 * np.clip((Y - 500) / 600, 0, 1) * noise(X / 420 + 3, Y / 420, 21, 7, ridge=True); hm = K.mat('hills', '#5b4a3c', .95, haze=(300, 2000, '#1f3c60', .93)); g('hills', K.grid('hills', X, Y, Z, hm))
    # the thin moon: a sphere lit from the side, the rest of it barely seen
    mm = K.mat('moon', '#e9e2d2', 1, bump=(.12, .35, .5)); m = K.D.materials['moon'].node_tree; mo = K.lathe('moon', [(19 * math.cos(a), 19 * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 90)], None, 128, loc=tuple(1000 * np.array(D(16.5, 5)))); n, l = m.nodes, m.links; ge = n.new('ShaderNodeNewGeometry'); dt = n.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; s = np.array((-.42, .86, -.30)); s = s / np.linalg.norm(s); dt.inputs[1].default_value = s; l.new(ge.outputs['Normal'], dt.inputs[0]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = -.02; r.inputs['From Max'].default_value = .22; r.inputs['To Min'].default_value = 0; r.inputs['To Max'].default_value = 7.; l.new(dt.outputs['Value'], r.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = lin('#fff2da'); bf = n.new('ShaderNodeMath'); bf.operation = 'SUBTRACT'; bf.inputs[0].default_value = 1; l.new(ge.outputs['Backfacing'], bf.inputs[1]); fr = n.new('ShaderNodeMath'); fr.operation = 'MULTIPLY'; l.new(r.outputs[0], fr.inputs[0]); l.new(bf.outputs[0], fr.inputs[1]); l.new(fr.outputs[0], e.inputs[1]);  # only the side turned to us
    t = n.new('ShaderNodeBsdfTransparent'); a = n.new('ShaderNodeAddShader'); l.new(e.outputs[0], a.inputs[0]); l.new(t.outputs[0], a.inputs[1]); l.new(a.outputs[0], n['Material Output'].inputs['Surface']); mo.modifiers.clear(); mo.data.materials.append(mm); g('moon', mo)
    om = K.mat('onem', '#fff4df', 1, emit=70)  # a few stars that stay, never one alone
    for a, e_, k in ((-9, 38, .8), (-5.5, 27.5, 1.1), (-1.5, 34, .7), (2.5, 24.5, .9), (4.5, 31.5, 1.2), (8.5, 37, .75), (9.5, 27, .85)): one = K.lathe('one', [(0, -1), (1, 0), (0, 1)], om, 24, loc=tuple(900 * np.array(D(e_, a)))); one.scale = (k,) * 3; g('one', one)
    # the earth, a finer piece of it over Arabia
    def globe(name, tex, lon, lat, nx, ny, r, night):
        A, B = np.meshgrid(np.radians(np.linspace(*lon, nx)), np.radians(np.linspace(*lat, ny))); o = K.grid(name, r * np.cos(B) * np.cos(A), r * np.cos(B) * np.sin(A), r * np.sin(B), None); me = o.data; uv = me.uv_layers.new(name='u'); i = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', i); U, W = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny)); uv.data.foreach_set('uv', np.stack([U.reshape(-1)[i], W.reshape(-1)[i]], -1).reshape(-1).astype(np.float32)); m = K.mat(name, '#000000', 1, Specular_IOR_Level=0); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; t = n.new('ShaderNodeTexImage'); t.image = K.D.images.load(f'{AS}/earth/{tex}.jpg', check_existing=True); em = n.new('ShaderNodeEmission')
        if night:  # tonight's lights, warm, over a dark blue land
            t2 = n.new('ShaderNodeTexImage'); t2.image = K.D.images.load(f'{AS}/earth/day.jpg', check_existing=True); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin('#23405e'); hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .55; hs.inputs['Value'].default_value = 1.15; l.new(t2.outputs[0], hs.inputs['Color']); l.new(hs.outputs[0], a.inputs[6]); b = n.new('ShaderNodeRGBToBW'); l.new(t.outputs[0], b.inputs[0]); q = n.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value = .035; q.inputs['From Max'].default_value = .75; q.inputs['To Max'].default_value = 1; l.new(b.outputs[0], q.inputs[0]); k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.name = 'LIGHTS'; k.inputs[1].default_value = 5; l.new(q.outputs[0], k.inputs[0]); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'ADD'; c.inputs[0].default_value = 1; v = n.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; v.inputs[0].default_value = lin('#ffbe6e')[:3]; l.new(k.outputs[0], v.inputs['Scale']); l.new(a.outputs[2], c.inputs[6]); l.new(v.outputs[0], c.inputs[7]); l.new(c.outputs[2], em.inputs[0])
        else: a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin('#5c7ba6'); l.new(t.outputs[0], a.inputs[6]); l.new(a.outputs[2], em.inputs[0])
        em.inputs[1].default_value = .8 if night else 1.0; l.new(em.outputs[0], n['Material Output'].inputs['Surface']); o.data.materials.append(m); return o, m
    if os.path.exists(f'{AS}/earth/day.jpg'):
        w, m1 = globe('world', 'day', (-180, 180), (-90, 90), 721, 361, RE * .9995, False); g('land', w)
        if os.path.exists(f'{AS}/earth/arabia.jpg'): g('land', globe('arabia', 'arabia', (18, 68), (6, 48), 400, 340, RE, False)[0])
        t, m2 = globe('tonight', 'night', (-180, 180), (-90, 90), 721, 361, RE, True); g('tonight', t)
        for k, lon, lat, s in (('land', 28.97, 41.01, 1.), ('land', 44.58, 33.09, 1.)):  # Constantinople, Ctesiphon: the two empires, as far glows
            r = np.random.default_rng(int(lon)); v = [ll(lon + r.normal(0, .22), lat + r.normal(0, .16), RE * 1.0004) for i in range(60)]; g(k, *[K.lathe('cl', [(0, -.02), (.02, 0), (0, .02)], K.D.materials.get('cl') or K.mat('cl', '#ffb765', 1, emit=8), 8, loc=tuple(p)) for p in v])
        at = K.D.meshes.new('air'); air = K.mat('air', '#000000', 1); n, l = air.node_tree.nodes, air.node_tree.links; lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .28; q = n.new('ShaderNodeMath'); q.operation = 'POWER'; q.inputs[1].default_value = 3.; l.new(lw.outputs['Facing'], q.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = lin('#4f8fd8'); k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .8; l.new(q.outputs[0], k.inputs[0]); l.new(k.outputs[0], e.inputs[1]); tr = n.new('ShaderNodeBsdfTransparent'); a = n.new('ShaderNodeAddShader'); l.new(e.outputs[0], a.inputs[0]); l.new(tr.outputs[0], a.inputs[1]); l.new(a.outputs[0], n['Material Output'].inputs['Surface']); A, B = np.meshgrid(np.linspace(0, 2 * math.pi, 361), np.linspace(-math.pi / 2, math.pi / 2, 181)); o = K.grid('air', 100.9 * np.cos(B) * np.cos(A), 100.9 * np.cos(B) * np.sin(A), 100.9 * np.sin(B), air); g('land', o); g('tonight', o)
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), hm=hm)
def blend(a, b, k):
    h = lambda p, q: '#' + ''.join('%02x' % round(mix(int(p[i:i + 2], 16), int(q[i:i + 2], 16), k)) for i in (1, 3, 5)); A, B = SKY[a], SKY[b]; SKY['_'] = (tuple(h(p, q) for p, q in zip(A[0], B[0])), h(A[1], B[1])) + tuple(mix(p, q, k) for p, q in zip(A[2:], B[2:])); return '_'
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; k = dict(s['k']); land = k.pop('land', None); sky = s['sky']; w = 0
    if s['to']: w = ease(.05, .95, u) if 'fill' in on else (.5 - .5 * math.cos(2 * math.pi * 2 * min(1, u / .98))) * .9 if False else ease(.35, .95, u); sky = blend(s['sky'], s['to'], w)
    S['H'].set(sky, **k)
    if 'fill' in on: S['H'].pw.inputs[1].default_value = 1 + 5 * w; S['H'].z.inputs['From Min'].default_value = .15 + .75 * w; S['H'].g.inputs['From Min'].default_value = mix(.35, -.9, w)  # the light goes from edge to edge
    for g, obs in S['G'].items():
        for o in obs: o.hide_render = not (g in on or (g == 'hills' and not land and s['a'] and max(s['a'][2], s['b'][2]) > 0))
    for g in on:
        for o in S['G'].get(g, []): o.hide_render = False
    haze(K, [S['hm']], 300, 2000, SKY[sky][0][0], .93); e = u * u * (3 - 2 * u) * .35 + u * .65
    if land:
        a, b = land; e = e if 'tonight' not in on else u ** 1.7; lon, lat = mix(a[0], b[0], e), mix(a[1], b[1], e); hgt = a[2] * (b[2] / a[2]) ** e; p = ll(lon, lat, RE * (1 + hgt / 6371)); S['K'].look(S['cam'], tuple(p), (0, 0, 0), lens=mix(*s['lens'], e), up=(0, 0, 1))
        for o in S['H'].stars: o.hide_render = 'tonight' not in on
        if 'tonight' in on: S['K'].D.materials['tonight'].node_tree.nodes['LIGHTS'].inputs[1].default_value = mix(3.5, 7, ease(0, .7, u))
    else: a, b = np.array(s['a']), np.array(s['b']); d = mix(a, b, e); K.look(S['cam'], (0, 0, 0), tuple(d * 50), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
