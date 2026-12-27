"""Let them sing (the Eid film): one hand drum in a clay room, its skin still in the sun, a curtain that moves in the wind of the open door. Nobody is shown, and nothing here stands for the two girls: one drum, a bowl of dates, a jar."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('eid', 'room'); SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': 1.1, 'max_bounces': 8, 'denoising_prefilter': 'FAST'}
D = (.62, .95)
def build(bpy, ctx):
    import room; from kit3d import tile; r = room.Room(bpy, 5); K, T, I, wear = r.K, r.T, r.I, r.wear; st = dict(r=r, K=K, now=None); x, y = D; z = r.floor(x, y)
    T.put(T.moved(I.folded((0, 0, 0), .62, .42, 3, 'dye-madder', 0, 4, .035), (x - .02, y + .16, z), 6), 'fold'); X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 130), np.linspace(-.85, .85, 80)); T.put([wear.grid(np.stack([x - .25 + X, y + .05 + Y, z + .014 + .008 * T.nz(X * 2, Y * 2, 5)], -1), 'mat', False, (10, 6))], 'reedmat')
    # the drum leans on the folded blanket: a hoop of bent wood, goatskin, small nails
    e = K.empty('dm', (x + .02, y - .06, z + .232)); e.rotation_euler = (math.pi / 2 - .42, 0, .55); wood = tile(K, 'hoop', 'dark_wood', .5, '#b98a5c', .55); skin = tile(K, 'skin', 'clay_plaster', .55, '#dcbf94', .7, .25); br = K.mat('nail', '#b98a3a', .35, 1.)
    K.lathe('fr', [(.215, -.045), (.222, -.045), (.226, .032), (.218, .036), (.213, .030)], wood, 140, par=e); K.lathe('sk', [(0, .0355), (.19, .0355), (.220, .035), (.2275, .028), (.2275, .006), (.226, .006)], skin, 140, par=e); [K.lathe('pg', [(0, 0), (.0035, 0), (.0028, .003), (0, .0036)], br, 16, loc=(.2275 * math.cos(a), .2275 * math.sin(a), .015), rot=(0, math.pi / 2, a), par=e) for a in np.linspace(0, 6.283, 30, endpoint=False)]
    T.put(T.basket((x - .66, y + .05, z + .02), .16, .12, 'spice-dates', 5), 'dates'); T.put(T.jar((x - 1.30, y + .70, z), .62, 'clay', 4, 1) + T.jar((x - .92, y + .98, z), .40, 'clay', 7, 0), 'jars'); r.W.add(T.hanging(x + .55, 2.36, x + 1.55, 2.36, 2.05, 1.98, 5, .06, 31, .5, 50, 60), 'dye-saffron', (2, 3)); T.put([wear.tube([(x + .45, 2.38, 2.06), (x + 1.65, 2.38, 2.06)], .014, 'pole', 8)], 'rod')
    st['motes'] = room.motes(r, 120); st['cam'] = K.cam(35, 2.8); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); r, u = st['r'], q['u']; x, y = D
    if st['now'] is None: st['now'] = 1; r.light('day', (.93, -.10), .60, 5.5, 1.5); r.open(96)
    loc = stage.aim(st['K'], st['cam'], u, (x + .10, y - 1.55, .80), (x - .02, y - 1.25, .66), (x - .12, y + .06, .33), lens=33, fs=2.8, sharp=(x, y - .1, .28)); st['motes'](t); r.set(t + 1, loc)
