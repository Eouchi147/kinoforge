"""The Road, in Makkah: the town of The Cave (makkah/blender.py) with the flat stone at noon, the street of doors, the roofs asleep, and the town seen from the hill on the last night. No person, no shadow of one; metres."""
import importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
q = importlib.util.spec_from_file_location('makkahscene', os.path.join(HERE, '..', 'makkah', 'blender.py')); MK = importlib.util.module_from_spec(q); q.loader.exec_module(MK); V = MK.V
SETTINGS = MK.SETTINGS; EACH = 10.; P = (11.5, -19.5)  # where the flat stone lies
HOT, DAY, NIGHT, MW = (30, 420, '#e6dcc4', .93), (60, 700, '#cbbb9f', .85), (80, 900, '#1d3654', .88), (5.229, 5.985, 3.294); at = lambda x, y, z: (P[0] + x, P[1] + y, z); NOON = dict(toward=(.35, -.55), sun=7.5, height=1.7, sunc='#fff6e4', soft=.008)
SHOTS = [
 V('slab', 'day', (at(-3.4, -4.6, 1.9), at(0, 0, .2)), (at(-1.9, -2.7, 1.45), at(0, 0, .15)), (32, 38), HOT, **NOON),
 V('slab', 'day', (at(-1.9, -1.2, .42), at(.1, 0, .2)), (at(-1.2, -1.7, .36), at(.15, 0, .2)), (36, 40), HOT, **NOON),
 V('slab', 'day', (at(-1.0, -1.5, .8), at(-.35, -.4, .12)), (at(-.8, -1.0, .42), at(-.3, -.42, .06)), (44, 52), HOT, **NOON),
 V('slab', 'day', (at(-1.6, -3.0, .7), at(.2, 1, .3)), (at(-1.5, -3.2, .75), at(3, 14, 13)), (30, 26), HOT, **NOON),
 V('slab', 'gold', (at(-2.6, -3.2, 1.5), at(.1, .1, .15)), (at(-1.8, -2.3, 1.1), at(.1, .1, .15)), (34, 38), toward=(-1, -.3), sun=5, height=.26),
 V('town', 'day', ((-58, -60, 15), (0, -4, 2)), ((-44, -68, 14), (2, -6, 2)), (32, 34), DAY, toward=(-.5, -.8), sun=6, height=1.1, sunc='#fff0d6'),
 V('town', 'day', ((74, -30, 13), (0, 0, 2)), ((66, -40, 11), (0, -2, 2)), (34, 38), DAY, toward=(.8, -.5), sun=5.5, height=.5, sunc='#ffe6c4'),  # the morning after the night
 V('carpet', 'day', ((-4.4, -10.8, 1.7), (.6, -6.0, .9)), ((-3.0, -10.0, 1.4), (.7, -6.2, .7)), (32, 36), DAY, toward=(.75, .5), sun=6, height=.8, sunc='#fff0d6', power=2.),
 V('', 'day', ((-13, -13.5, 1.7), (0, -4.5, 2)), ((-10.5, -14.5, 1.65), (1, -4.5, 1.8)), (30, 32), HOT, **NOON),  # the empty square
 V('town lamps', 'night', ((-50, -58, 19), (4, 6, 2)), ((-38, -66, 17), (6, 0, 2)), (30, 32), NIGHT, moon=3.6, moonto=(.7, .45, -.5), milky=MW),
 V('town', 'dawn', ((34, -56, 10), (-2, 6, 4)), ((26, -52, 8.5), (-3, 4, 4)), (32, 35), (80, 900, '#b9a49a', .85), toward=(.9, .4), sun=1.4, height=.12),
 V('town street', 'day', ((3.2, -66, 1.75), (1.2, -40, 1.6)), ((3.0, -56, 1.7), (1.2, -34, 1.6)), (30, 32), DAY, toward=(.8, -.5), sun=6, height=.9, sunc='#fff0d6', power=1.6),
 V('town street', 'day', ((4.7, -52.6, 1.55), (.1, -51.0, 1.25)), ((3.2, -52.0, 1.45), (.1, -51.0, 1.2)), (36, 42), HOT, toward=(.95, -.35), sun=7.5, height=1.25, sunc='#fff6e4', soft=.008, power=1.6),
 V('town street lamps', 'night', ((3.4, -65, 1.7), (2.6, -40, 2.4)), ((3.1, -62, 1.7), (2.6, -40, 2.7)), (28, 29), NIGHT, moon=2.4, moonto=(.6, .55, -.7), milky=MW),
 V('town lamps', 'night', ((66, -116, 24), (0, 0, 0)), ((62, -108, 22.5), (0, 0, 1)), (32, 36), NIGHT, moon=3.4, moonto=(-.75, .4, -.45), milky=MW),
 V('town lamps', 'night', ((66, -112, 23), (0, 0, 2)), ((92, -150, 42), (0, 0, 14)), (34, 28), NIGHT, moon=3.2, moonto=(-.75, .4, -.45), milky=MW)]
MK.SHOTS = SHOTS; DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    S = MK.build(bpy, ctx); K, G = S['K'], S['G']; g = lambda k, *o: G.setdefault(k, []).extend(x for x in o if x); rng = np.random.default_rng(31); M = K.D.materials
    # the flat stone: broad, heavy, worn on top
    U, W = np.meshgrid(np.linspace(0, 2 * math.pi, 361), np.linspace(-math.pi / 2, math.pi / 2, 181)); p4 = lambda a, k: np.sign(a) * np.abs(a) ** k; cx, cy, cz = p4(np.cos(U), .55) * p4(np.cos(W), .42), p4(np.sin(U), .55) * p4(np.cos(W), .42), p4(np.sin(W), .5)
    d = 1 + .20 * (noise(U * 0 + cx * 1.3 + 5, cy * 1.3 + cz, 41, 6) - .5) + .05 * (noise(cx * 6 + 9, cy * 6 + cz * 5, 42, 5) - .5); s = K.grid('slab', cx * d * .92, cy * d * .58, cz * (1 + .25 * (noise(cx * 2 + 3, cy * 2 + 8, 43, 6) - .5)) * .17 + .13, M['stone'], loc=(*P, 0), rot=(.03, -.02, .25)); g('slab', s)
    wood, door = M['wood'], M['door']; rope = K.mat('rope', '#8f6b3f', .98, bump=(220, .9, .004), Specular_IOR_Level=.1)
    def tube(name, pts, r, m): c = K.D.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; sp = c.splines.new('POLY'); sp.points.add(len(pts) - 1); [setattr(sp.points[i], 'co', (*p, 1)) for i, p in enumerate(pts)]; c.materials.append(m); o = K.D.objects.new(name, c); K.C.objects.link(o); return o
    for k, (x0, y0, a0) in enumerate(((-1.25, -.35, .3), (1.05, -.62, 2.2))):  # two ropes left on the sand
        t = np.linspace(0, 1, 160); an = a0 + 7.5 * t + .5 * np.sin(9 * t); r = .10 + .22 * t; g('slab', tube('rope', [(P[0] + x0 + r_ * math.cos(a), P[1] + y0 + r_ * math.sin(a) * .8, .022 + .012 * abs(math.sin(7 * q))) for r_, a, q in zip(r, an, t)], .008, rope))
    # the street: two rows of walls, a wooden door in each, barred from outside
    clays = [M['clay'], M['clay2'], M['clay3']]; steel = M['steel']; y = -72.
    while y < -36:
        w = rng.uniform(4.2, 6.2)
        for sx in (-1, 1):
            h = rng.choice([2.9, 3.3, 3.7, 5.4], p=[.3, .3, .25, .15]); x = 3 + sx * 3.15; m = clays[int(rng.integers(3))]; g('street', K.box('sw', (.5, w - .04, h), m, .07, loc=(x, y + w / 2, h / 2 - .1)), K.box('sp', (.6, w - .04, .2), m, .06, loc=(x, y + w / 2, h - .1)))
            dy = y + w / 2 + rng.uniform(-.6, .6); fx = x - sx * .25; dy = -51.0 if sx < 0 and y < -51 < y + w and abs(dy + 51) < 2 else dy
            g('street', K.box('fr', (.10, 1.24, 2.16), M['dark'], .01, loc=(fx + sx * .03, dy, 1.03)), K.box('jl', (.16, .12, 2.2), door, .02, loc=(fx - sx * .02, dy - .60, 1.05)), K.box('jr', (.16, .12, 2.2), door, .02, loc=(fx - sx * .02, dy + .60, 1.05)), K.box('jt', (.18, 1.5, .16), door, .02, loc=(fx - sx * .02, dy, 2.2)))
            for i in range(5): g('street', K.box('pl', (.05, .212, 2.0), wood, .008, loc=(fx - sx * (.005 + .006 * (i % 2)), dy - .432 + .216 * i, 1.03)))
            for z in (.45, 1.6): g('street', K.box('br', (.04, 1.04, .13), door, .01, loc=(fx - sx * .045, dy, z)), *[K.lathe('nl', [(0, 0), (.016, 0), (.012, .010), (0, .014)], steel, 12, loc=(fx - sx * .066, dy - .42 + .21 * i, z), rot=(0, -sx * math.pi / 2, 0)) for i in range(5)])
            g('street', K.box('bar', (.07, 1.32, .10), wood, .015, loc=(fx - sx * .10, dy, 1.12)))
            if rng.random() < .75: wy = dy + (1.25 if dy < y + w / 2 else -1.25); g('street', K.box('wn', (.06, .44, .56), M['dark'], 0, loc=(fx - sx * .0, wy, 2.05)), *[K.box('wb', (.03, .025, .56), door, .004, loc=(fx - sx * .035, wy - .15 + .1 * i, 2.05)) for i in range(4)])
        y += w
    return S
shot = MK.shot
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
