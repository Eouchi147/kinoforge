"""The market street of Makkah, about the year 600: houses of stone and clay, stalls under cloth, goods, people of the town (never a face), animals. Only the ordinary people of a market are shown."""
import math, os, sys
import numpy as np
import bpy
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]; sys.path.append(os.path.join(H, '..', 'films'))
import cast, town as T, wear
from town import put, moved, house, wall, box, basket, openbag, jar, table, heap, awning, hanging
from wear import sack
from kit3d import Kit, prop
from heavens import *
R = np.random.default_rng
def ground(x, y): return .045 * T.nz(np.asarray(x) * .5, np.asarray(y) * .5, 5) + .015 * T.nz(np.asarray(x) * 2.2, np.asarray(y) * 2.2, 6)
gz = lambda x, y: float(ground(x, y))
def hills(seed=3, near=110., far=900.):
    """the bare rock hills that stand round the valley"""
    a = np.linspace(0, 2 * math.pi, 420); r = np.geomspace(near, far, 90); A, Q = np.meshgrid(a, r); X, Y = Q * np.cos(A), Q * np.sin(A); from kit3d import noise
    u, v = X / 210. + 7, Y / 210. + 7; h = noise(u, v, seed, 7, .5, ridge=True) * 150 + noise(u * 2.7, v * 2.7, seed + 1, 6, .52, ridge=True) * 46; k = np.clip((Q - near) / 190., 0, 1); k = k * k * (3 - 2 * k); Z = h * k * (1 + .5 * k) - .3; o = Kit(bpy).grid('hills', X, Y, Z, T.mat('hill')); return o
class Market:
    def __init__(s, sun=(-.55, .80), high=.62, power=9., warm=(1., .80, .57), sky=(.30, .46, .74), skyp=1.25, air=None):
        s.K = Kit(bpy); s.W = T.Winds(); s.S = []; s.C = cast.Cast(); g = R(4); s.birds = None
        X = np.concatenate([-np.geomspace(3.2, 120, 26)[::-1], np.linspace(-3, 3, 76), np.geomspace(3.2, 120, 26)]); Y = np.concatenate([-np.geomspace(1, 60, 22)[::-1], np.linspace(0, 46, 480), np.geomspace(47, 160, 22)]); X, Y = np.meshgrid(X, Y); s.K.grid('street', X, Y, ground(X, Y), T.mat('street'))
        # two rows of houses, their fronts not in one line
        y = -7.; i = 0
        while y < 52:
            for sd in (-1, 1):
                w = g.uniform(5.0, 7.4); f = 3.95 + g.uniform(-.25, .55); h = [3.3, 5.9, 3.7, 6.3, 3.2, 5.6][(i * 5 + (sd > 0) * 2) % 6] + g.uniform(-.2, .3); x0, x1 = (f, f + 6) if sd > 0 else (-f - 6, -f); put(house(x0, y + .02 * sd, x1, y + 6.1, h, 20 + i * 2 + (sd > 0), 'w' if sd > 0 else 'e'), 'house'); i += 1
                if h < 4.4 and g.random() < .8: put(house(x0 + sd * 1.2 if sd > 0 else x0, y + 1, x1 if sd > 0 else x1 - 1.2, y + 4.6, h + 2.4, 60 + i, '', None), 'upper')
            y += 6.15
        for k in range(26):  # the town behind
            a = g.uniform(0, 2 * math.pi); d = g.uniform(24, 78); x, yy = d * math.cos(a), 24 + d * math.sin(a)
            if abs(x) < 13 and -10 < yy < 62: continue
            w, q, h = g.uniform(5, 9), g.uniform(5, 9), g.uniform(3, 6.5); put(house(x, yy, x + w, yy + q, h, 200 + k, '', None, True), 'far')
        put(house(-7.5, 56, 6.5, 62, 6.2, 91, 's'), 'end'); s.hill = hills()
        s.sky(sun, high, power, warm, sky, skyp); s.air = air or dict(col=(.90, .68, .46), far=150., most=.80, power=1.0); s.goods(g)
    def sky(s, sun, high, power, warm, sky, skyp):
        import mathutils
        L = bpy.data.lights.new('sun', 'SUN'); L.energy = power; L.color = warm; L.angle = .012; o = bpy.data.objects.new('sun', L); bpy.context.scene.collection.objects.link(o); d = mathutils.Vector((-sun[0], -sun[1], -high)); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); s.sun = o
        w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; tc = t.nodes.new('ShaderNodeTexCoord'); z = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB'); t.links.new(tc.outputs['Generated'], z.inputs[0]); t.links.new(z.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].color = (.86, .62, .40, 1); e[0].position = 0; e[1].position = .55; e[1].color = (*sky, 1); q = e.new(.16); q.color = (.72, .64, .56, 1); t.links.new(r.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = skyp
    def stall(s, side, y, kind, seed, col='dye-linen', col2=None):
        """one seller's place: poles, a cloth roof, a table or a mat, and his goods"""
        g = R(seed); x = side * 2.95; w = 2.7; p = []; top = 2.35 + g.uniform(-.1, .15); f = side * 1.62; b = side * 3.75
        for yy in (y - w / 2, y + w / 2): p.append(wear.tube([(f, yy, 0), (f + side * .02, yy, top + .12)], .036, 'pole', 9, uv=(1, 2)))
        p.append(wear.tube([(f, y - w / 2 - .1, top + .05), (f, y + w / 2 + .1, top + .05)], .026, 'pole', 8, uv=(1, 2))); s.W.add(awning((f - side * .35, y - w / 2 - .1, top - .12), (f - side * .35, y + w / 2 + .1, top - .12), (b, y + w / 2, top + .55), (b, y - w / 2, top + .55), .28, seed=seed), col, (3, 3)); Z = lambda x_, y_: gz(x_, y_)
        if kind == 'silk':
            p += table((x + side * .1, y, 0), w - .3, 1.0, .72, 90, seed); cols = ['silkroll', 'silkroll2', 'silkroll3', 'dye-silkgreen', 'dye-silkplum', 'dye-silkorange', 'dye-silkwhite']
            for i in range(17): r = g.uniform(.055, .085); p += wear.roll((x + side * (.42 - .16 * (i % 6)), y + g.uniform(-.12, .12), .74 + r + .145 * (i // 6)), g.uniform(1.0, 1.5), r, cols[g.integers(7)], 'rollend', (0, 1, 0), i)
            for i, c in enumerate(('silkred', 'silkgold', 'silkblue', 'silkwhite', 'silkgreen', 'silkorange')): s.W.add(hanging(f + side * (.05 if i % 2 else .22), y - w / 2 + .08 + i * .44, f + side * (.05 if i % 2 else .22), y - w / 2 + .46 + i * .44, top + .02, g.uniform(1.25, 1.7), 2.5, .035, seed + i, .8, 30, 34), 'dye-' + c, (1, 3))
        if kind == 'spice':
            n = ['turmeric', 'sumac', 'cinnamon', 'salt', 'henna', 'saffron', 'pepper', 'cumin', 'lentils', 'resin', 'almonds', 'dates']; k = 0
            for r_, (dx, z, rad) in enumerate(((-.55, 0, .27), (.02, .16, .27), (.60, .34, .27))):
                p.append(box((x + side * dx, y, z / 2 + .02), (.56, w - .1, max(.05, z)), 'palmwood'))
                for i in range(4): q = (x + side * dx + g.uniform(-.02, .02), y - .96 + i * .64 + g.uniform(-.03, .03), z + .05); p += (basket(q, rad, .26, 'spice-' + n[k % 12], k, top=.75) if (i + r_) % 3 else openbag(q, rad * .92, .32, 'spice-' + n[k % 12], k)); k += 1
        if kind == 'leather':
            for i in range(4): s.W.add(hanging(f + side * .06, y - 1.2 + i * .62, f + side * .06, y - .72 + i * .62, top + .03, g.uniform(.9, 1.25), 1.2, .03, seed + i, .35, 22, 26), ['hide', 'hide2', 'hide3', 'hide'][i], (1, 2))
            p += table((x + side * .15, y, 0), w - .4, .9, .62, 90, seed)
            for i in range(9): p.append(sack((x + side * g.uniform(-.2, .5), y + g.uniform(-1, 1), .70 + .05 * (i % 3)), (g.uniform(.24, .4), g.uniform(.3, .5), g.uniform(.10, .2)), ['hide', 'hide2', 'leather', 'hide3'][i % 4], i, sag=.1, n=16, m=24))
            for i in range(3): p.append(sack((f + side * .25, y - .9 + i * .8, 1.45), (.24, .30, .46), ['hide2', 'hide', 'leather'][i], 30 + i, sag=.6, n=20, m=26)); p.append(wear.tube([(f + side * .25, y - .9 + i * .8, 1.66), (f + side * .12, y - .9 + i * .8, top + .05)], .010, 'rope', 6))
        if kind == 'jars':
            for i in range(26): h = g.uniform(.35, .85); q = (x + side * (g.uniform(-.8, .75)), y + g.uniform(-1.25, 1.25)); p += jar((*q, Z(*q)), h, 'clay', i, g.integers(3)) if i < 17 else jar((x + side * g.uniform(.1, .7), y + g.uniform(-1.1, 1.1), .68), g.uniform(.2, .36), 'clay', i, g.integers(3))
            p += table((x + side * .4, y, 0), w - .4, .7, .64, 90, seed)
        if kind == 'dates':
            for i in range(10): q = (x + side * (-.6 + .55 * (i % 3)), y - 1.0 + .62 * (i // 3) + g.uniform(-.05, .05)); p += basket((*q, .02 + .13 * (i % 3)), g.uniform(.24, .3), .26, 'spice-' + ['dates', 'figs', 'almonds', 'raisins', 'dates'][i % 5], i, top=.6)
            for i in range(6):  # hanging bunches
                c = np.array([f + side * .2, y - 1.15 + i * .46, top - .28]); p.append(wear.tube([c + [0, 0, .32], c], .012, 'palmwood', 6)); p += [sack(c + [g.normal() * .055, g.normal() * .055, -g.uniform(0, .34)], (.035, .035, .055), 'spice-dates', 1, sag=0, n=8, m=10, e=.95) for _ in range(46)]
        if kind == 'brass':
            p += table((x + side * .1, y, 0), w - .4, 1.0, .66, 90, seed)
            for i in range(22): p += jar((x + side * g.uniform(-.35, .5), y + g.uniform(-1.05, 1.05), .69), g.uniform(.12, .34), 'brass', i, g.integers(3))
        if kind == 'rugs':
            for i in range(3): s.W.add(hanging(f + side * .05, y - 1.25 + i * .85, f + side * .05, y - .5 + i * .85, top + .02, 1.55, .6, .02, seed + i, .25, 24, 30), ['blanket', 'rug', 'rug2'][i], (1.5, 3))
            for i in range(9): p += wear.roll((x + side * (.5 - .27 * (i % 4)), y, .13 + .235 * (i // 4)), 1.9, .125, ['blanket', 'rug', 'rug2', 'hessian'][i % 4], 'rollend', (0, 1, 0), i)
        if kind == 'bread':
            q = (x + side * .3, y, 0); k = np.linspace(0, 1, 14); w_ = np.linspace(0, 2 * math.pi, 40, endpoint=False); Rr = .62 * np.cos(k * 1.25) ** .7; p.append(wear.grid(np.stack([Rr[:, None] * np.cos(w_), Rr[:, None] * np.sin(w_), np.repeat(k[:, None] * .95, 40, 1)], -1) + np.array(q), 'roof', True)); p += table((x - side * .35, y + 1.0, 0), .9, .7, .6, 90, seed)
            for i in range(18): p.append(sack((x - side * .35 + g.uniform(-.3, .3), y + 1.0 + g.uniform(-.35, .35), .64 + .025 * (i // 5)), (.24, .24, .035), 'bread', i, sag=0, n=9, m=22, e=.8))
        put(p, kind)
    def goods(s, g):
        plan = [(-1, 3.0, 'jars', 'dye-linen'), (1, 3.4, 'spice', 'dye-saffron'), (-1, 6.4, 'silk', 'dye-cream'), (1, 6.8, 'dates', 'dye-rust'), (-1, 9.8, 'leather', 'dye-sand'), (1, 10.2, 'rugs', 'dye-cream'), (-1, 13.3, 'spice', 'dye-madder'), (1, 13.8, 'silk', 'dye-linen'), (-1, 16.8, 'brass', 'dye-indigo'), (1, 17.3, 'jars', 'dye-saffron'), (-1, 20.4, 'dates', 'dye-linen'), (1, 21, 'bread', 'dye-sand'), (-1, 24, 'rugs', 'dye-rust'), (1, 24.6, 'leather', 'dye-cream'), (-1, 28, 'jars', 'dye-linen'), (1, 28.6, 'dates', 'dye-indigo'), (-1, 32, 'silk', 'dye-saffron'), (1, 32.6, 'spice', 'dye-linen'), (-1, 36, 'jars', 'dye-madder'), (1, 37, 'rugs', 'dye-cream')]
        s.stalls = {}
        for i, (sd, y, k, c) in enumerate(plan): old = {o.name for o in bpy.data.objects}; s.stall(sd, y, k, 300 + i, c); s.stalls[(sd, y)] = [o for o in bpy.data.objects if o.name not in old]
        for i, (y, c, z) in enumerate(((9.0, 'dye-linen', 4.3), (18.8, 'dye-madder', 4.4), (30.5, 'dye-cream', 4.4))): s.W.add(awning((-3.9, y - 1.2, z), (3.9, y - 1.0, z + .3), (3.9, y + 1.3, z + .2), (-3.9, y + 1.1, z - .2), .75, seed=400 + i, amp=1.6), c, (6, 2))
        p = []
        for i, (y, sd) in enumerate(((11.6, -1), (16.2, 1), (22., -1), (26.8, 1))):  # dyed cloth drying on lines, high over the street
            C = wear.rope((-3.9, y, 4.0), (3.9, y + .5, 4.2), .30, 24); p.append(wear.tube(C, .010, 'rope', 6))
            for j in range(3): k = 6 + j * 5 + (sd > 0) * 2; s.W.add(hanging(C[k][0] - .55, C[k][1], C[k][0] + .55, C[k][1], C[k][2] - .01, 1.15 + .4 * g.random(), 2.4, .04, 500 + i * 5 + j, 1., 26, 24), 'dye-' + ['madder', 'saffron', 'cream', 'indigo', 'rust', 'linen', 'olive'][(i * 3 + j) % 7], (1.4, 2))
        for i in range(60):  # things put down along the walls
            sd = g.choice([-1, 1]); y = g.uniform(-3, 44); x = sd * g.uniform(3.35, 3.8); k = g.integers(5); q = (x, y, gz(x, y) - .01)
            p += jar(q, g.uniform(.4, .8), 'clay', i, g.integers(3)) if k < 2 else [sack((x, y, .24), (.5, .62, .48), g.choice(['hessian', 'hessian2']), i, sag=.5)] if k == 2 else basket(q, .28, .32, None, i) if k == 3 else [wear.tube([(x, y, 0), (sd * 3.95, y + .2, 2.2)], .03, 'pole', 7, uv=(1, 2))]
        for i in range(500): x = g.uniform(-3.4, 3.4); y = g.uniform(-2, 42); r = g.uniform(.008, .03); p.append(sack((x, y, gz(x, y)), (r * 2, r * 2.3, r * 1.3), 'house2' if False else 'roof', i, sag=0, n=6, m=8, e=.9))
        put(p, 'things')
    def crowd(s, L): [s.C.add(*a[:3], at=(a[3], a[4], 0), face=a[5], ground=gz, **a[6]) for a in L]
    def set(s, t, cam=None):
        s.C.set(t); s.W.set(t); [f(t, cam) for f in s.S]
class City:
    """the whole town in its dry valley: flat roofs, lanes, smoke, the old house of stone in the middle"""
    def __init__(s, sun=(-.80, .30), high=.60, power=8.5, warm=(1., .78, .54), sky=(.30, .46, .74), skyp=1.1, near=(-30, -62, 46), stone=True):
        s.K = Kit(bpy); s.W = T.Winds(); s.S = []; s.C = cast.Cast(); g = R(9); s.ground = lambda x, y: float(.5 * T.nz(np.asarray(x) * .02, np.asarray(y) * .02, 8) + .10 * T.nz(np.asarray(x) * .2, np.asarray(y) * .2, 9)); f = lambda X, Y: .5 * T.nz(X * .02, Y * .02, 8) + .10 * T.nz(X * .2, Y * .2, 9)
        a = 260 * np.sinh(3.2 * np.linspace(-1, 1, 420)) / math.sinh(3.2); X, Y = np.meshgrid(a, a); s.K.grid('street', X, Y, f(X, Y), T.mat('street')); hills(3, 150., 1100.).scale.z = .50
        import stonehouse as SH; w, q = 5.9, 5.2  # the Kaaba as the Quraysh rebuilt it about 605 (films/stonehouse.py); stone='old': the low walls without a roof of the years before
        s.stone = (T.put(SH.blocks(4.6), 'stonehouse', (0, 0, s.ground(0, 0) - .06)) if stone == 'old' else SH.rebuilt(s.ground(0, 0) - .05)) if stone else None; P = []
        for ring in range(11):
            r = 24 + ring * 8.6; n = int(2 * math.pi * r / 10.2)
            for k in range(n):
                an = 2 * math.pi * k / n + ring * .37 + g.normal() * .02
                if ring < 8 and min(abs((an - v + math.pi) % (2 * math.pi) - math.pi) for v in (.6, 2.3, 3.9, 5.35)) * r < 3.4: continue  # the lanes that lead in
                if g.random() < .10: continue
                P.append((r * math.cos(an) * 1.08 + g.normal() * .6, r * math.sin(an) + g.normal() * .6, an, r))
        s.homes = P; roofs = []
        for i, (x, y, an, r) in enumerate(P):
            a, b = g.uniform(5.4, 8.6), g.uniform(5.2, 7.6); h = g.choice([3.0, 3.4, 3.8, 5.6, 6.3], p=[.25, .25, .2, .18, .12]); o = put(house(-a / 2, -b / 2, a / 2, b / 2, h, 500 + i, 's' if i % 2 else 'w', None, False if math.hypot(x - near[0], y - near[1]) < near[2] else True), 'home', (x, y, s.ground(x, y)), an + math.pi / 2 + g.normal() * .08); roofs.append((x, y, h + s.ground(x, y) - .42, an, a, b))
            if h < 4 and g.random() < .5: put(house(-a / 2 + .2, -b / 2 + .2, a * .05, b / 2 - .2, h + 2.3, 900 + i, '', None, True), 'upper', (x, y, s.ground(x, y)), o.rotation_euler.z)
            q_ = []
            for _ in range(g.integers(1, 5)): q_ += moved(jar((g.uniform(-a / 2 + .5, a / 2 - .5), g.choice([-1, 1]) * g.uniform(b / 2 - .85, b / 2 - .5), h - .42), g.uniform(.4, .8), 'clay', i, g.integers(3)), (0, 0, 0))
            if g.random() < .4: t_ = g.uniform(1.6, 2.6); q_ += [box((0, 0, h - .36), (t_, t_ * .6, .03), ['blanket', 'rug', 'rug2', 'hessian'][g.integers(4)])]
            if q_: put(q_, 'roofthings', (x, y, s.ground(x, y)), o.rotation_euler.z)
            if r < 90 and g.random() < .30: c_, s_ = math.cos(o.rotation_euler.z), math.sin(o.rotation_euler.z); p0 = np.array([x + c_ * -a * .4, y + s_ * -a * .4]); p1 = np.array([x + c_ * a * .4, y + s_ * a * .4]); z = h + s.ground(x, y) + 1.5; put([wear.tube([(*q9, z - 1.95), (*q9, z + dz)], .04, 'pole', 8, uv=(1, 2)) for q9, dz in ((p0, .06), (p1, .06), (p1 + [-s_ * 2.4, c_ * 2.4], .36), (p0 + [-s_ * 2.4, c_ * 2.4], .36))], 'posts'); s.W.add(awning((*p0, z), (*p1, z), (*(p1 + [-s_ * 2.4, c_ * 2.4]), z + .3), (*(p0 + [-s_ * 2.4, c_ * 2.4]), z + .3), .4, 14, 12, i, 1.5), 'dye-' + ['sand', 'rust', 'saffron', 'madder', 'indigo', 'cream', 'olive'][g.integers(7)], (3, 2))
        s.roofs = roofs; D = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'teal', 'olive', 'madder', 'indigo', 'saffron', 'brown']
        for i in range(150):  # people on the open ground round the house of stone and in the lanes
            r = g.uniform(9, 20) if i < 70 else g.uniform(22, 95); an = g.uniform(0, 6.28) if i < 70 else [.6, 2.3, 3.9, 5.35][i % 4] + g.normal() * 1.3 / r; x, y = r * math.cos(an) * 1.08, r * math.sin(an); wm = i % 4 == 3; go = g.random() < .7; k = g.integers(2)
            s.C.add('woman' if wm else ['man', 'elder'][k], ('f_walk_neutral' if wm else ['m_walk_neutral', 'm_walk_stroll_01'][k]) if go else ('f_idle_look_around_01' if wm else ['m_gestic_talk_neutral_01', 'm_idle_look_around_01'][k]), () if wm else ('turban',), at=(x, y, 0), face=g.uniform(0, 360) if i < 70 else math.degrees(an) + (90 if g.random() < .5 else -90), go=go, ground=s.ground, phase=int(g.integers(24)) // 4 * 4, smooth=0, cloak=(not wm and go and i % 5 == 0), robe=D[g.integers(12)], head=D[g.integers(12)], mantle=D[g.integers(12)], mantles=float(i % 2), robes=float(i % 3 == 0))
        for i in range(22): r = g.uniform(15, 80); an = [.6, 2.3, 3.9, 5.35][i % 4] + g.normal() * 1.2 / r; s.C.add('camel', ['walk', 'low', 'stand'][i % 3], (['sacks', 'rugs', 'jars', 'silk'][i % 4], 'halter'), at=(r * math.cos(an) * 1.08, r * math.sin(an), 0), face=math.degrees(an) + (90 if i % 2 else -90) + g.normal() * 10, go=i % 3 == 0, ground=s.ground, phase=int(g.integers(9)) * 4, smooth=0, fur=[(1, 1, 1), (.75, .6, .5), (1.25, 1.2, 1.1), (.55, .42, .36)][i % 4])
        for i, (x, y, z, an, a, b) in enumerate(roofs):
            dc = math.hypot(x + 24, y + 46)
            if dc < 34 and i % 2 == 0:  # washing and dyed cloth on lines over the near roofs
                k_ = an + math.pi / 2; c_, s_ = math.cos(k_), math.sin(k_); q0 = np.array([x - c_ * a * .40 - s_ * b * -.18, y - s_ * a * .40 + c_ * b * -.18]); q1 = q0 + np.array([c_, s_]) * a * .8; C_ = wear.rope((*q0, z + 1.95), (*q1, z + 1.95), .12, 24); put([wear.tube(C_, .012, 'rope', 6), wear.tube([(*q0, z), (*q0, z + 2.05)], .035, 'pole', 8, uv=(1, 2)), wear.tube([(*q1, z), (*q1, z + 2.05)], .035, 'pole', 8, uv=(1, 2))], 'line')
                for j in range(3 + i % 2): kk = 2 + j * 5; s.W.add(hanging(C_[kk][0], C_[kk][1], C_[kk + 4][0], C_[kk + 4][1], C_[kk][2] - .01, 1.1 + .3 * g.random(), 2.2, .05, 700 + i * 5 + j, 1.1, 22, 20), 'dye-' + ['madder', 'saffron', 'cream', 'indigo', 'rust', 'linen', 'olive', 'teal'][(i // 2 * 3 + j) % 8], (1.4, 2))
            if dc < 40 and i % 2: s.C.add(['woman', 'elder'][i // 2 % 2], ['f_hold_bag_idle_01', 'm_idle_look_around_01'][i // 2 % 2], () if i // 2 % 2 == 0 else ('turban',), at=(x + .8, y - .5, z), face=(i * 61) % 360, phase=i * 13 % 96, robe=D[(i * 3 + 2) % 12], head=D[i * 5 % 12])
            if i % 13 == 4 and dc > 24: f_, o = T.smoke(None, (x + 1, y, z), 13, .7, .55, (.88, .76, .64), i); s.S.append(f_)
            if i % 6 == 1 and math.hypot(x, y) < 95: wm = i % 2; s.C.add('woman' if wm else 'elder', 'f_idle_look_around_01' if wm else 'm_idle_look_around_01', () if wm else ('turban',), at=(x, y, z), face=i * 47 % 360, phase=i * 11 % 96, smooth=0, robe=D[i % 12], head=D[i * 5 % 12])
        Market.sky(s, sun, high, power, warm, sky, skyp); s.air = dict(col=(.84, .68, .52), far=900., most=.82, power=.9)
    set = Market.set
class Doves:
    """a flock that crosses the picture, wings beating"""
    def __init__(s, n, a, b, secs, spread=3., size=1., seed=0):
        g = R(seed); s.a, s.b, s.T = np.array(a, float), np.array(b, float), secs; s.o = []; m = bpy.data.materials.new('dove'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.42, .38, .36, 1)
        for i in range(n):
            u = np.linspace(-1, 1, 9); v = np.linspace(0, 1, 4); U, V = np.meshgrid(u, v); X = U * .32; Y = (V - .5) * .17 * (1 - .55 * np.abs(U)) + .05 * np.abs(U) ** 1.5; body = wear.sack((0, 0, 0), (.09, .30, .09), 'x', 1, sag=0, n=8, m=10, e=.95); P = np.stack([X, Y, 0 * X], -1); me = bpy.data.meshes.new('dove'); gv, gf, _, _ = wear.grid(P, 'x'); o0 = len(gv); me.from_pydata(np.concatenate([gv, body[0]]).tolist(), [], [tuple(f) for f in gf] + [tuple(k + o0 for k in f) for f in body[1]]); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('dove', me); bpy.context.scene.collection.objects.link(o); o.scale = (size,) * 3; s.o.append((o, me, gv, body[0], g.normal(size=3) * spread, g.uniform(0, 7), g.uniform(5.2, 6.6), g.uniform(-.1, .1)))
    def __call__(s, t, cam=None):
        d = s.b - s.a; f = math.atan2(d[1], d[0]) + math.pi / 2
        for o, me, gv, bv, off, ph, hz, dl in s.o:
            u = t / s.T + dl; p = s.a + d * u + off + np.array([.5 * math.sin(t * 1.3 + ph), .4 * math.sin(t + ph * 2), .35 * math.sin(t * 1.7 + ph)]); w = .75 * math.sin(2 * math.pi * hz * t + ph) + .15; v = gv.copy(); v[:, 2] = np.abs(v[:, 0]) * w; v[:, 0] *= math.cos(w * .8); me.vertices.foreach_set('co', np.concatenate([v, bv]).reshape(-1).astype(np.float32)); me.update(); o.location = p; o.rotation_euler = (.05, 0, f)
