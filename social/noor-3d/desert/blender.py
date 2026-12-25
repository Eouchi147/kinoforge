"""The open land of The Cave: dunes, tracks in the sand, the road with its cairns, the caravan's loads, the green hill with the sheep. No person, no shadow of one; metres."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from drape import drape
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 4}; EACH = 10.
def V(on, sky, a, b, lens=(30, 32), hz=(200, 2600, '#7d8da0', .9), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
D = 4000.; W2, H2, C2 = 0., 9000., 18000.  # the dunes; the road and caravan; the hill: three lands, far apart
def at(o, *p): return (p[0] + o, p[1], p[2])
SHOTS = [
 V('dune', 'dusk', ((-20, -60, 22), (30, 90, 6)), ((-20, -56, 24), (24, 90, 48)), (28, 28), (250, 3200, '#5b7596', .9), toward=(.35, 1), sun=3.5, height=.10, soft=.03, moon=.9, moonto=(-.75, .1, -.35)),
 V('dune', 'night', ((-60, -30, 14), (-15, 70, 14)), ((-26, -44, 17), (0, 70, 18)), (24, 25), (150, 2200, '#1f3c60', .9), toward=(.2, 1), moon=6, moonto=(-.85, .1, -.3), milky=(5.229, 5.985, 3.294)),
 V('dune', 'line', ((10, -40, 18), (10, 90, 10)), ((10, -38, 19), (10, 90, 20)), (26, 26), (100, 1800, '#1a3350', .9), toward=(.12, 1), moon=2.6, moonto=(-.85, .1, -.3)),
 V('dune', 'line', ((10, -38, 19), (10, 90, 18)), ((10, -30, 18), (10, 90, 12)), (26, 30), (100, 1800, '#4a5468', .9), toward=(.12, 1), sun=2.2, height=.06, moon=1.2, moonto=(-.85, .1, -.3), power=1.6),
 V('dune out', 'gold', ((-3.1, -9.5, 1.6), (-.1, -2, 0)), ((-2.6, -2.0, 1.35), (.1, 6, .1)), (30, 32), (150, 2600, '#cfae8d', .8), toward=(1, .55), sun=5.5, height=.22),
 V('dune back', 'dusk', ((-3.1, -2.0, 1.4), (.0, 6, 0)), ((-2.7, 2.5, 1.7), (.1, 11, .1)), (30, 30), (150, 2400, '#6d7f95', .85), toward=(1, .8), sun=4.5, height=.17, sunc='#ff9a58', moon=.8, moonto=(-.3, .8, -.6)),
 V('road one', 'gold', ((-3.4, -4.2, .9), (.2, .6, .35)), ((-1.6, -4.9, .8), (.2, .6, .35)), (34, 36), (60, 1500, '#d3b795', .85), toward=(.8, .7), sun=5, height=.25),
 V('road three', 'dusk', ((-.4, -5.0, .85), (.3, 2, .5)), ((-.5, -7.5, 1.5), (.3, 2, 1.7)), (32, 28), (60, 1500, '#5f7892', .9), toward=(.4, 1), sun=2.5, height=.10, moon=1.6, moonto=(-.6, .6, -.5)),
 V('road loads', 'dawn', ((-3.2, -5.5, 1.0), (.6, .5, .5)), ((-.4, -6.2, 1.1), (3.4, .5, .5)), (30, 30), (60, 1500, '#c7ab97', .85), toward=(.5, 1), sun=2.6, height=.12),
 V('road loads more', 'gold', ((4.6, -5.2, 1.3), (1.6, .8, .5)), ((1.4, -5.8, 1.2), (-.4, .8, .5)), (30, 32), (60, 1500, '#dcbf98', .85), toward=(-.7, .7), sun=5.5, height=.2, sunc='#ffa95c'),
 V('hill sheep', 'dawn', ((-9, -13, 2.6), (1.5, 6, 1.5)), ((-3, -14, 2.8), (3, 6, 1.6)), (34, 36), (60, 900, '#c4b5a4', .85), toward=(-.8, .8), sun=3.6, height=.22),
 V('hill sheep', 'gold', ((-5.9, -4.6, .62), (-7.6, .8, .22)), ((-6.6, -2.7, .52), (-7.6, .8, .22)), (42, 46), (60, 900, '#d9c6a6', .85), toward=(-.8, .8), sun=4.5, height=.28),
 V('hill sheep', 'gold', ((1, -15, 2.4), (2, 6, 1.6)), ((1, -15.5, 2.6), (2, 6, 7.5)), (32, 28), (60, 900, '#d9c6a6', .85), toward=(-.8, .8), sun=4.5, height=.28)]
STEP = {11: 6}; DURATION = EACH * len(SHOTS)
def dunes(x, y):
    """Long crescent ridges, steep on one side, as the wind leaves them."""
    wx = x + 26 * (noise(x / 160, y / 160, 3, 3) - .5) * 2; wy = y + 40 * (noise(x / 190, y / 190, 5, 3) - .5) * 2; z = 0
    for lam, amp, sd in ((170, 15, 1), (61, 4.2, 2)):
        p = (wx * .35 + wy) / lam + 1.3 * noise(x / lam / 1.6, y / lam / 1.6, 10 + sd, 2); q = p - np.floor(p); w = np.where(q < .72, q / .72, (1 - q) / .28); w = w * w * (3 - 2 * w); z = z + amp * w * (.25 + 1.1 * noise(x / lam / 2.2, y / lam / 2.2, 20 + sd, 2))
    return z
def lod(n, far, k): u = np.linspace(-1, 1, n); return far * np.sinh(k * u) / math.sinh(k)
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 12000.); G = {}; rng = np.random.default_rng(6); hz = (200, 2600, '#7d8da0', .9)
    def g(k, *o): G.setdefault(k, []).extend(o); return o[0]
    def sandy(name, tex, size, tint, ripple=True):
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; l.new(c.outputs['Object'], m.inputs[0]); x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{tex}/diff.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .3; l.new(m.outputs[0], x.inputs[0]); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); u = n.new('ShaderNodeHueSaturation'); u.inputs['Saturation'].default_value = .85; l.new(x.outputs[0], u.inputs['Color']); l.new(u.outputs[0], a.inputs[6]); g2 = n.new('ShaderNodeTexNoise'); g2.inputs['Scale'].default_value = .05; g2.inputs['Detail'].default_value = 5; l.new(c.outputs['Object'], g2.inputs['Vector']); v = n.new('ShaderNodeMix'); v.data_type = 'RGBA'; v.blend_type = 'MULTIPLY'; v.inputs[0].default_value = .5; l.new(a.outputs[2], v.inputs[6]); l.new(g2.outputs['Fac'], v.inputs[7]); l.new(v.outputs[2], p.inputs['Base Color']); nor = None
            if ripple:
                w = n.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 1.9; w.inputs['Distortion'].default_value = 5; w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = .7; w.bands_direction = 'Y'; l.new(c.outputs['Object'], w.inputs['Vector']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .02; l.new(w.outputs['Fac'], b.inputs['Height']); nor = b
            d = n.new('ShaderNodeTexImage'); d.image = K.D.images.load(f'{AS}/{tex}/disp.jpg', check_existing=True); d.image.colorspace_settings.name = 'Non-Color'; d.projection = 'BOX'; l.new(m.outputs[0], d.inputs[0]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = size * .012; l.new(d.outputs[0], b.inputs['Height'])
            if nor: l.new(nor.outputs[0], b.inputs['Normal'])
            l.new(b.outputs[0], p.inputs['Normal'])
        return K.mat(name, '#d9b083', .95, tex=f, haze=hz, Specular_IOR_Level=.15)
    sand = sandy('sand', 'sand_03', 2.2, '#f0c89c'); dirt = sandy('dirt', 'sandy_gravel', 2.6, '#e8c6a0', False); grass = sandy('grass', 'rocky_terrain_02', 4., '#a9b07a', False); mats = [sand, dirt, grass]
    # the dunes, and the tracks pressed into them
    n = 1500; u = lod(n, 5200, 5.2); X, Y = np.meshgrid(u, u); x0, y0 = 0., 0.; Z = dunes(X, Y); Z -= float(dunes(np.array([0.]), np.array([0.]))[0]); near = np.exp(-(np.hypot(X, Y - 2) / 26) ** 4); flat = .55 * noise(X / 9, Y / 9, 40, 3) - .3 + .05 * Y * np.clip(1 - np.abs(Y - 9) / 60, 0, 1); K_ = None
    base = g('dune', K.grid('dunes', X, Y, Z, sand))
    def patch(name, prints):  # a fine piece of sand, a centimetre and a half a step, with the feet pressed in
        px, py = np.meshgrid(np.arange(-7.5, 7.5, .016), np.arange(-13, 21, .016)); z = .35 * noise(px / 7 + 3, py / 7 + 3, 40, 3) + .012 * noise(px * 3, py * 3, 41, 3); r = .006 * np.sin((py * 58 + 7 * noise(px * .8, py * .8, 42, 3) * 6 + px * 6)); z = z + r * .6
        for fx, fy, L, a, dep in prints:
            m = (np.abs(px - fx) < L) & (np.abs(py - fy) < L); dx, dy = px[m] - fx, py[m] - fy; c, s = math.cos(a), math.sin(a); q, w = (dx * c + dy * s) / L, (-dx * s + dy * c) / L; wid = .17 + .045 * np.clip(w * 2.2, -1, 1); e = np.sqrt((q / wid) ** 2 + (w / .5) ** 2); inn = 1 / (1 + np.exp((e - 1) * 13)); rim = np.exp(-((e - 1.22) / .16) ** 2); z[m] += -dep * inn * (1 + .35 * np.clip(-w * 2, 0, 1)) + dep * .42 * rim * (.7 + .6 * noise(px[m] * 30, py[m] * 30, 9, 2))
        ed = np.clip((np.minimum(7.5 - np.abs(px), np.minimum(py + 13, 21 - py)) - 3.2 * noise(px / 2.6, py / 2.6, 44, 4)) / 2.6, 0, 1); ed = ed * ed * (3 - 2 * ed); b0 = .35 * noise(px / 7 + 3, py / 7 + 3, 40, 3); z = b0 + (z - b0) * ed + .012 * ed + .006 * (1 - ed) - .05 * np.clip(1 - np.minimum(7.5 - np.abs(px), np.minimum(py + 13, 21 - py)) / .25, 0, 1); o = g(name, K.grid(name, px, py, z, sand)); return o
    def walk(x, step, L, dep, y0, y1, back=False, sway=.0):
        out = []; y = y0; i = 0
        while y < y1: s = 1 if i % 2 else -1; out.append((x + s * step * .16 + .22 * math.sin(y * .22) + rng.normal(0, .012), y + rng.normal(0, .02), L, (math.pi if back else 0) - s * .14 + .05 * math.cos(y * .22) + rng.normal(0, .05), dep * rng.uniform(.8, 1.15))); y += step; i += 1
        return out
    big, small = walk(-.05, .66, .27, .036, -12.5, 16.5), walk(.62, .36, .155, .020, -12.5, 16.5); patch('out', big + small); patch('back', big + [q for q in small if q[1] < 3.0] + walk(-.95, .72, .27, .038, -12.5, 16.5, True))
    if True:  # around the tracks the great dunes lie lower, so the fine sand is the ground
        v = np.stack([X, Y, Z - 9 * np.exp(-(np.hypot(X, Y - 2) / 30) ** 4) * 0], -1); S = np.exp(-(np.hypot(X / 1.0, (Y - 2) / 2.2) / 15) ** 4); zt = Z * (1 - S) + (.35 * noise(X / 7 + 3, Y / 7 + 3, 40, 3) - .10 * np.clip((np.minimum(7.5 - np.abs(X), np.minimum(Y + 13, 21 - Y)) - .1) / .6, 0, 1)) * S; o = K.grid('dunes2', X, Y, zt, sand); g('tracksland', o)
    # the road: flat ground, stones, cairns; the caravan's loads
    u = lod(1100, 4200, 5.6); X, Y = np.meshgrid(u, u); far = np.clip((np.hypot(X, Y) - 60) / 900, 0, 1); Z = .10 * (noise(X / 3, Y / 3, 50, 5) - .5) + .025 * (noise(X * 1.4, Y * 1.4, 51, 4) - .5) + 330 * far ** 1.4 * noise(X / 900, Y / 900, 52, 7, ridge=True) - .13 * np.exp(-((X * .25 - (Y - 1.9)) / .35) ** 2) * 0; road = K.grid('road', X, Y, Z, dirt, loc=(0, H2, 0)); g('road', road)
    RK = [m for m in (prop(K, a) for a in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09', 'rock_07')) if m]
    def rock(k, p, s, i=0, rot=None): m = RK[i % len(RK)]; o = g(k, K.add('rock', m, loc=p, rot=rot or (rng.uniform(-.2, .2), rng.uniform(-.2, .2), rng.uniform(0, 6)))); q = s / max(m['size']); o.scale = (q, q, q); return o
    def cairn(k, x, y, s=1.):
        z = 0
        for i, w in enumerate((.46, .40, .33, .27, .2, .15)): m = RK[(i * 3 + int(x * 5)) % len(RK)]; h = m['size'][2] / max(m['size']) * w * s; o = g(k, K.add('c', m, loc=(x + rng.normal(0, .015), H2 + y + rng.normal(0, .015), z - .02), rot=(0, 0, rng.uniform(0, 6)))); q = w * s / max(m['size']); o.scale = (q, q, q); z += h * .78
    for i in range(900): r = 1.6 + 40 * rng.random() ** 1.8; a = rng.uniform(0, 6.3); rock('road', (r * math.cos(a), H2 + r * math.sin(a), -.02), rng.uniform(.03, .10) * (1 + r / 25), i)
    cairn('one', .55, .7, 1.05); cairn('three', -.95, .6, .9); cairn('three', .25, 1.3, 1.0); cairn('three', 1.55, 2.2, 1.1); linen = tile(K, 'linen', 'rough_linen', .3, '#d8c7a6', rough=.95); red = tile(K, 'red', 'rough_linen', .3, '#a5452f', rough=.95); blue = tile(K, 'blue', 'rough_linen', .3, '#3f6478', rough=.95); oc = tile(K, 'ochre', 'rough_linen', .3, '#c08a3e', rough=.95); leather = K.mat('leather', '#7a4b2b', .6, bump=(40, .4, .004)); wood = tile(K, 'wood', 'wood_table_worn', .9, '#8f6a48')
    fl = K.box('fl', (24, 8, .2), None, 0, loc=(0, H2, -.10)); fl.hide_render = True; hid = [fl]
    def sack(k, x, y, s, m, seed): 
        pr = [(0, 0), (.20, .01), (.27, .10), (.27, .26), (.2, .42), (.09, .5), (.085, .54), (.14, .61), (.11, .61), (0, .5)]; o = K.lathe('sack', pr, m, 96, loc=(x, H2 + y, -.02)); o.modifiers.clear(); me = o.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .07 * np.sin(a * 13) * np.clip((v[:, 2] - .15) / .3, 0, 1) + .35 * (noise(np.cos(a) * 1.5 + seed, np.sin(a) * 1.5 + v[:, 2] * 4 + 4, seed, 4) - .5))[:, None]; me.vertices.foreach_set('co', (v * s).reshape(-1)); me.update(); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 1; g(k, o, K.lathe('tie', [(.08, .49), (.1, .515), (.08, .54)], leather, 32, loc=(x, H2 + y, -.02))); G[k][-1].scale = (s,) * 3
    bk = prop(K, 'wicker_basket_01')
    def load(k, x, y, i):  # two bales under a cloth, a sack, a basket
        b1 = K.box('bale', (.62, .46, .4), linen, .07, loc=(x, H2 + y, .2), rot=(0, 0, .12 * (i % 3 - 1))); b2 = K.box('bale', (.5, .4, .3), leather, .08, loc=(x + .04, H2 + y + .02, .55), rot=(0, 0, .3)); g(k, b1, b2); c = drape(K, f'load{i}', (1.15, .95), (x, H2 + y, .95), [b1, b2, fl], (red, blue, oc)[i % 3], .2 * i, 90, 45, crumple=.03, seed=i); g(k, c); sack(k, x + .62, y - .12, .85, (linen, leather)[i % 2], i + 3)
        for z in (-.13, .13): g(k, K.box('rope', (.028, .56, .82), leather, .012, loc=(x + z, H2 + y, .36)))
        if bk and i % 2 == 0: o = g(k, K.add('bk', bk, loc=(x - .62, H2 + y - .15, 0), rot=(0, 0, .4))); o.scale = (1.25,) * 3
    for i in range(4): load('loads', -.6 + i * 2.3, .5 + .12 * (i % 2), i)
    for i in range(4): load('more', -1.6 + i * 2.2, 2.3 + .15 * (i % 2), i + 4)
    b = K.box('bundle', (.6, .4, .3), leather, .09, loc=(-.55, H2 + .35, .15)); g('one', b, drape(K, 'blanket', (1.05, .8), (-.55, H2 + .35, .5), [b, fl], red, .5, 90, 45, crumple=.05, seed=8), K.lathe('staff', [(0, 0), (.016, .01), (.013, .8), (.016, 1.62), (.02, 1.66), (0, 1.68)], wood, 20, loc=(.16, H2 + .42, 0), rot=(-.18, .22, 0)))
    st = K.lathe('star', [(0, -1), (1, 0), (0, 1)], K.mat('evening', '#fff1d2', 1, emit=300), 12, loc=(500, H2 + 5200, 1250)); st.scale = (17,) * 3; g('three', st)
    # the hill and the sheep: wool, a dark face, four legs; far enough to be only sheep
    u = lod(1100, 2600, 5.); X, Y = np.meshgrid(u, u); far = np.clip((np.hypot(X, Y) - 30) / 700, 0, 1); hill = lambda x, y: 1.6 * noise(x / 16 + 2, y / 16 + 2, 60, 4) + .05 * np.clip(y, -20, 60) + .05 * noise(x * 1.2, y * 1.2, 61, 3) + 240 * np.clip((np.hypot(x, y) - 30) / 700, 0, 1) ** 1.3 * noise(x / 420, y / 420, 62, 7, ridge=True); g('hill', K.grid('hill', X, Y, hill(X, Y), grass, loc=(0, C2, 0)))
    tuft = K.D.meshes.new('tuft'); r2 = np.random.default_rng(2); tv, tf = [], []
    for i in range(26): a, h, w = r2.uniform(0, 6.3), r2.uniform(.06, .17), .0035; bx, by = r2.normal(0, .035, 2); tx, ty = bx + math.cos(a) * h * .45, by + math.sin(a) * h * .45; j = len(tv); tv += [(bx - w * math.sin(a), by + w * math.cos(a), 0), (bx + w * math.sin(a), by - w * math.cos(a), 0), ((bx + tx) / 2 + w * .7 * math.sin(a), (by + ty) / 2 - w * .7 * math.cos(a), h * .65), (tx, ty, h), ((bx + tx) / 2 - w * .7 * math.sin(a), (by + ty) / 2 + w * .7 * math.cos(a), h * .65)]; tf.append((j, j + 1, j + 2, j + 3, j + 4))
    tuft.from_pydata(tv, [], tf); tuft.update(); gm = [K.mat('gr%d' % i, c, .8) for i, c in enumerate(('#8c8a4a', '#a59a5c', '#6f7a3e'))]; tm = []
    for m in gm: q = tuft.copy(); q.materials.append(m); tm.append(q)
    num = 15000; r = .1 + 60 * rng.random(num) ** 1.5; a = rng.uniform(0, 6.3, num); gx, gy = r * np.cos(a), r * np.sin(a) - 5; w = np.clip((gy + 5.6) / 5.4, 0, 1); keep = (noise(gx / 5, gy / 5, 64, 3) > .42) & (np.hypot(gx - (-5.9 - 1.6 * w), gy - (-5.6 + 5.4 * w)) > .75); gx, gy = gx[keep], gy[keep]; gz = hill(gx, gy)
    for i, (x, y, z) in enumerate(zip(gx, gy, gz)): o = g('hill', K.add('t', tm[i % 3], loc=(x, C2 + y, z - .01), rot=(0, 0, i))); o.scale = (rng.uniform(.7, 1.7),) * 3
    wm = K.mat('wool', '#e6dac2', .95, bump=(26, .9, .03), Sheen_Weight=.5); dk = K.mat('face', '#2f241d', .8); import bmesh; me = K.D.meshes.new('body'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=6, radius=1); b.to_mesh(me); b.free(); v = np.array([q.co[:] for q in me.vertices]); q = noise(v[:, 0] * 5 + v[:, 2] * 3 + 9, v[:, 1] * 5 - v[:, 2] * 2 + 9, 70, 3, ridge=True); v = v * (.93 + .16 * q)[:, None] * (.50, .255, .27); me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); me.update(); me.shade_smooth(); me.materials.append(wm)
    def sheep(x, y, a, s=1., graze=True, m=None):
        e = K.empty('sheep', (x, C2 + y, float(hill(np.array([x]), np.array([y]))[0]))); e.rotation_euler = (0, 0, a); e.scale = (s,) * 3; K.add('body', me, loc=(0, 0, .62), par=e); hz_, hx = (.30, .66) if graze else (.86, .60); hd = K.lathe('head', [(0, -.02), (.05, 0), (.072, .08), (.082, .17), (.07, .25), (0, .28)], dk, 24, loc=(hx + (.10 if graze else .16), 0, hz_ - (.10 if graze else .09)), rot=(0, -.45 if graze else -1.15, 0), par=e); hd.scale = (1, .82, 1); nk = K.add('neck', me, loc=(.47, 0, .60 if graze else .74), rot=(0, .75 if graze else -.7, 0), par=e); nk.scale = (.46, .52, .52)
        for d in (-1, 1): er = K.lathe('ear', [(0, 0), (.022, .03), (.018, .08), (0, .105)], dk, 12, loc=(hx + (.05 if graze else 0), d * .05, hz_ + (.12 if graze else .035)), rot=(d * -1.75, 0, 0), par=e); er.scale = (.6, 1, 1)
        for lx in (-.3, .27):
            for d in (-.12, .12): K.lathe('leg', [(0, 0), (.026, 0), (.022, .05), (.024, .3), (.045, .45), (0, .46)], dk, 14, loc=(lx, d, 0), par=e)
        g('sheep', e, *e.children)
    for i in range(17): x, y = -1 + (i % 6) * 1.75 + rng.normal(0, .45), 1.5 + (i // 6) * 2.9 + rng.normal(0, .6); sheep(x, y, rng.normal(.4, .7), rng.uniform(.9, 1.08), rng.random() < .75)
    sheep(-7.6, .8, -.5, .55, False)
    for o in hid: o.hide_render = True
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats, HL=hill, DN=lambda x, y: float(dunes(np.array([x]), np.array([y]))[0] - dunes(np.array([0.]), np.array([0.]))[0]))
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); org = H2 if 'road' in on else C2 if 'hill' in on else 0
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            v = k in on
            if k == 'dune': v = 'dune' in on and not ('out' in on or 'back' in on)
            if k == 'tracksland': v = 'out' in on or 'back' in on
            for o in obs: o.hide_render = not v
        S['H'].set(s['sky'], **s['k']); haze(S['K'], S['mats'], *s['hz'])
        for o in S['H'].stars: o.location = (0, org, 0)
    e = u * u * (3 - 2 * u) * .35 + u * .65; q = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]
    if 'dune' in on and not ('out' in on or 'back' in on): a = [max(S['DN'](s[k][0][0] + dx, s[k][0][1] + dy) for dx in (-20, 0, 20) for dy in range(-10, 90, 10)) for k in 'ab']; lift = mix(max(a), max(a), e); q[0][2] += lift; q[1][2] += lift
    if 'hill' in on: lift = float(S['HL'](np.array([q[0][0]]), np.array([q[0][1]]))[0]) if 'sheep' in on and s['a'][0][2] > 1.5 else 0.; q[0][2] += lift; q[1][2] += lift
    if 'sheep' in on and s['a'][0][2] < 1.5: [p.__setitem__(2, p[2] + float(S['HL'](np.array([p[0]]), np.array([p[1]]))[0])) for p in q]  # near the ground, both ends follow the hill
    for p in q: p[1] += org
    S['K'].look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
