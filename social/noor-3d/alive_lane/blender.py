"""The market street of Makkah at night, about the year 600: the stalls are closed, a lamp still burns on a stone, animals sleep, three neighbours go home (the trailer, 'With one word'; The Cave).
Never one man alone with a light: somebody would take him for the Prophet."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive_market'), os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='lamp', dur=1.875), dict(name='close', dur=.625)]
SETTINGS = {'samples': 36, 'look': 'AgX - Medium High Contrast', 'exposure': 1.35, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
def load(name, path): s = importlib.util.spec_from_file_location(name, os.path.join(H, '..', path)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def build(bpy, ctx):
    import set as M, town as T, wear; nt = load('nt', 'alive_night/blender.py'); m = M.Market(sun=(.55, .50), high=.75, power=.85, warm=(.46, .62, 1.), sky=(.006, .012, .034), skyp=1.); nt.night(bpy, bpy.context.scene.world); nt.lit(T, .22, 2.2); C = m.C; gz = M.gz
    for (sd, y), L in list(m.stalls.items()):  # closed for the night: most of the goods are gone, the cloth roofs stay
        for o in L:
            if not o.name.startswith('cloth') and not o.name.startswith(('jars', 'rugs')): o.hide_render = (int(y * 10) + sd) % 3 != 0
    # near us a block of stone with a lamp that somebody left burning, a jar and a cup beside it
    B = (.74, 4.35); z = gz(*B); T.put([wear.sack((0, 0, .36), (.72, .62, .80), 'stones', 3, sag=.1, e=.45), *T.jar((.20, .12, .74), .30, 'clay', 2, 0), *T.basket((-.62, .30, 0), .24, .24, 'spice-dates', 3)], 'block', (*B, z)); near = nt.Lamp(m.K, (B[0] - .15, B[1] - .08, z + .775), 30., 2, 1.5, 2.6)
    for i, (who, mv, x, y, f) in enumerate((('elder', 'm_walk_stroll_01', -.55, 16.5, 178), ('man', 'm_walk_slow_01', .15, 16.9, 182), ('elder', 'm_walk_neutral_02', .85, 16.4, 181))): C.add(who, mv, ('turban',), at=(x, y, 0), face=f, go=True, ground=gz, robe=['brown', 'wool', 'olive'][i], head=['wool', 'linen', 'madder'][i], phase=i * 9)
    C.add('donkey', 'stand', (), at=(-2.2, 11.2, 0), face=100, ground=gz, phase=10); C.add('goat', 'stand', (), at=(2.25, 9.4, 0), face=250, ground=gz); C.add('goat2', 'graze', (), at=(1.7, 11.1, 0), face=200, ground=gz, phase=30); C.add('hen', 'rest', (), at=(-1.2, 7.4, 0), face=60, ground=gz)
    far = [nt.Lamp(m.K, (3.55 * s, y, 1.9), 22., i, 1.4) for i, (s, y) in enumerate(((-1, 9.4), (1, 14.5), (-1, 20.), (1, 27.), (-1, 35.)))]
    T.haze(col=(.016, .024, .046), far=120., most=.80, power=1.); T.finish(); return dict(m=m, B=(B[0], B[1], z), near=near, far=far, cam=m.K.cam(35, 2.8))
def frame(bpy, ctx, st, i, t):
    m = st['m']; m.C.set(t + .3); m.W.set(t + 2); u = t / 1.875
    for l in [st['near']] + st['far']: l(t)
    if t >= 1.875 - 1e-4:
        q = (t - 1.875) / .625; x, y, z = st['B']; to = (x - .02, y - .06, z + .84); loc = (x - .52 + .05 * q, y - .98 + .05 * q, z + .92); m.K.look(st['cam'], loc, to); c = st['cam'].data; c.lens = 46; c.dof.aperture_fstop = 2.; c.dof.focus_distance = math.dist(loc, to); return
    loc = (.05 + .30 * u, 2.1 + .55 * u, 1.12 - .02 * u); m.K.look(st['cam'], loc, (.0 + .1 * u, 12., 1.42)); c = st['cam'].data; c.lens = 32; c.dof.aperture_fstop = 2.4; c.dof.focus_distance = 2.3 + 6 * max(0, min(1, (u - .25) / .5)) ** 2 * (3 - 2 * max(0, min(1, (u - .25) / .5)))
