"""Rooms of The Road, with nobody in them: the house of the uncle when its door closes, the quiet side of the house and the lamp that goes out, a door thrown open to the noon, an empty bed with its cover thrown back."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_home', 'cave_home/blender.py'); SHOTS = stage.shots('road', 'home'); SETTINGS = B.SETTINGS; S_ = stage.soft
B.SHOW.update({'uncle': ('uncle', 'gold', .85, 60, '', 0), 'side': ('rich cloak lampchest', 'night', 1.55, 6, 'lampchest', 0), 'lampout': ('rich lampchest cloak', 'dawn', 1.9, 58, 'lampchest', 0), 'friend': ('uncle shawl', 'day', .80, 8, '', 0), 'cover': ('bed', 'dawn', 1.75, 66, '', 0)}); B.SUN.update({'uncle': ((.97, -.04), .27), 'friend': ((.93, -.12), .62), 'cover': ((.97, -.06), .16), 'lampout': ((.98, -.02), .12)})
def build(bpy, ctx):
    st = B.build(bpy, ctx); r = st['r']; T, wear, I = r.T, r.wear, r.I; fl = r.floor; x, y = -.35, .72; z = fl(x, y)
    P = [wear.tube([(x + sx * .98, y + sy * .40, z - .02), (x + sx * .98, y + sy * .40, z + .40)], .040, 'pole', 9) for sx in (-1, 1) for sy in (-1, 1)] + [wear.tube([(x - 1.04, y + sy * .40, z + .30), (x + 1.04, y + sy * .40, z + .30)], .034, 'pole', 9, uv=(1, 6)) for sy in (-1, 1)] + [wear.tube([(x + sx * .98, y - .46, z + .32), (x + sx * .98, y + .46, z + .32)], .034, 'pole', 9, uv=(1, 3)) for sx in (-1, 1)]
    for i in range(34): a = x - .92 + 1.84 * i / 33; P.append(wear.tube([(a, y - .41, z + .31), (a + .02, y, z + .285), (a, y + .41, z + .31)], .010, 'rope', 5, uv=(1, 8)))
    U, V = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 30)); P.append(wear.grid(np.stack([x + U * .93, y + V * .37, z + .336 + .008 * T.nz(U * 3, V * 2, 3) - .010 * (1 - V * V)], -1), 'mat', False, (8, 3)))
    # the green cover, thrown back over the foot of the bed and down to the ground: flat folds, nothing under them
    U, V = np.meshgrid(np.linspace(0, 1, 130), np.linspace(-1, 1, 90)); s = U * 1.75; X = x + .20 + np.minimum(s, .80) + .06 * np.sin(V * 3); over = np.clip(s - .80, 0, 1.); fold = .020 * np.sin(V * 11 + U * 5) + .016 * np.sin(V * 23 + 3 * U) + .022 * T.nz(U * 5, V * 3, 8); Z = z + .362 + np.abs(fold) * (.5 + U) - np.clip(over, 0, .33) * 1.0; X = X + np.clip(over - .33, 0, 1) * .8 + .06 * np.clip(over, 0, .33); Z = np.maximum(Z, z + .012 + np.abs(fold) * 1.2); P.append(wear.grid(np.stack([X, y + V * (.60 - .10 * U) + .04 * np.sin(U * 7), Z], -1), 'greencloak', False, (3, 3)))
    g = r.cast.Net('greencloak', .95); a = g.ramp(g.noise(g.rest((1., 1., 1.)), 30, 5), [(.3, (.035, .095, .050)), (.7, (.060, .150, .080))]); g.l(a, g.p.inputs['Base Color']); g.l(g.bump(g.noise(g.rest(), 420, 2), .0010), g.p.inputs['Normal']); T._t['greencloak'] = g.m
    P += [wear.sack((x - .74, y + .02, z + .375), (.34, .50, .085), 'dye-linen', 4, sag=.10, e=.42)] + T.jar((x - 1.38, y + .35, z), .46, 'clay', 5, 0); r.group('bed', lambda: T.put(P, 'bed'))
    r.group('shawl', lambda: T.put(T.moved(I.folded((0, 0, 0), .42, .32, 3, 'dye-saffron', 0, 3, .030), (.62, .85, fl(.62, .85) + .01), 20) + T.basket((1.05, 1.25, fl(1., 1.2)), .22, .22, 'spice-dates', 3) + I.loaf((.60, .84, fl(.6, .84) + .105), .11, 4), 'shawl')); st['smoke'], o = T.smoke(None, (0, 0, 0), .34, .010, .30, (.30, .27, .26), 4); st['smo'] = [o]; r.sets['wisp'] = [o]; return st
_cam = B.cam
def cam(n, u, st):
    if n == 'uncle': return dict(a=(-2.1, -1.25, 1.25), b=(-1.8, -1.30, 1.18), to=(1.2, .95, .55), lens=28, fs=4., sharp=3.2)
    if n == 'side': return dict(a=(-.30, .30, 1.05), b=(-.62, .72, .98), to=(-1.40, 2.14, .62), lens=36, fs=2.6)
    if n == 'lampout': return dict(a=(-.72, 1.20, .74), b=(-.62, 1.00, .80), to=(-1.12, 2.12, .60), lens=44, fs=2.2)
    if n == 'friend': return dict(a=(-1.35, -.95, 1.12), b=(-.95, -.70, 1.16), to=(2.9, .72, .92), lens=27, fs=4., sharp=3.8)
    if n == 'cover': return dict(a=(-1.75, -.95, 1.28), b=(-1.35, -.98, 1.14), to=(-.10, .72, .30), lens=30, fs=3.2)
    return _cam(n, u, st)
B.cam = cam
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; r = st['r']; B.frame(bpy, ctx, st, i, t); loc = tuple(st['cam'].location); [setattr(o, 'hide_render', n != 'lampout') for o in st['smo']]
    if n == 'uncle': k = 1 - S_((tt - 1.2) / 2.9); r.open(3 + 57 * k); r.din.data.energy = st['e'] * (.06 + .94 * k)
    if n == 'friend': k = S_((tt - .35) / 1.1); r.open(6 + 88 * k); r.din.data.energy = st['e'] * (.05 + .95 * k)
    if n == 'lampout':
        l = st['L']['lampchest']; k = 1 - S_((tt - 1.1) / .55); l.l.data.energy *= k; l.f.scale.z = max(.02, k * l.f.scale.z); l.f.hide_render = k < .03; o = st['smo'][0]; o.location = tuple(l.f.matrix_world.translation); o.hide_render = True; st['smoke'](max(0., tt - 1.4) * 1.2 + 1, loc)
