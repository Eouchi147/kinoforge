"""Rooms of The Road, with nobody in them: the house of the uncle when its door closes, the warm room of a wife and the same room when the evening light leaves it, a door that opens to the noon, a door kicked open in the morning. No lamp, no bed and no cover stands for anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_home', 'cave_home/blender.py'); SHOTS = stage.shots('road', 'home'); SETTINGS = B.SETTINGS; S_ = stage.soft
B.SHOW.update({'uncle': ('uncle', 'gold', .85, 60, '', 0), 'side': ('rich food hearth', 'gold', .75, 62, '', 1), 'lampout': ('rich', 'gold', .95, 62, '', 0), 'friend': ('uncle shawl', 'day', .80, 8, '', 0), 'cover': ('poor', 'day', .85, 8, '', 0)}); B.SUN.update({'uncle': ((.97, -.04), .27), 'friend': ((.93, -.12), .62), 'cover': ((.97, -.10), .34), 'side': ((.97, -.12), .28), 'lampout': ((.97, -.05), .20)})
def build(bpy, ctx):
    st = B.build(bpy, ctx); r = st['r']; T, wear, I = r.T, r.wear, r.I; fl = r.floor
    r.group('shawl', lambda: T.put(T.moved(I.folded((0, 0, 0), .42, .32, 3, 'dye-saffron', 0, 3, .030), (.62, .85, fl(.62, .85) + .01), 20) + T.basket((1.05, 1.25, fl(1., 1.2)), .22, .22, 'spice-dates', 3) + I.loaf((.60, .84, fl(.6, .84) + .105), .11, 4), 'shawl')); return st
_cam = B.cam
def cam(n, u, st):
    if n == 'uncle': return dict(a=(-2.1, -1.25, 1.25), b=(-1.8, -1.30, 1.18), to=(1.2, .95, .55), lens=28, fs=4., sharp=3.2)
    if n == 'side': return dict(a=(1.75, -1.55, 1.30), b=(1.35, -1.45, 1.22), to=(-.75, 1.55, .48), lens=28, fs=4., sharp=2.9)
    if n == 'lampout': return dict(a=(1.35, -1.45, 1.22), b=(1.10, -1.40, 1.18), to=(-.75, 1.55, .48), lens=28, fs=4., sharp=2.9)
    if n == 'friend': return dict(a=(-1.35, -.95, 1.12), b=(-.95, -.70, 1.16), to=(2.9, .72, .92), lens=27, fs=4., sharp=3.8)
    if n == 'cover': return dict(a=(-2.05, .05, .92), b=(-1.90, .10, .90), to=(2.9, .78, .95), lens=27, fs=4., sharp=4.6)
    return _cam(n, u, st)
B.cam = cam
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; r = st['r']; B.frame(bpy, ctx, st, i, t)
    if n == 'uncle': k = 1 - S_((tt - 1.2) / 2.9); r.open(3 + 57 * k); r.din.data.energy = st['e'] * (.06 + .94 * k)
    if n == 'friend': k = S_((tt - .35) / 1.1); r.open(6 + 88 * k); r.din.data.energy = st['e'] * (.05 + .95 * k)
    if n == 'lampout': k = 1 - S_(u * 1.12 - .08); r.din.data.energy = st['e'] * (.05 + .95 * k)  # the evening light leaves the room
    if n == 'cover':  # they kick the door open: it flies back, hits the wall and trembles
        k = S_((tt - .30) / .20); r.open(6 + 96 * k - 13 * math.sin(max(0., tt - .5) * 11) * math.exp(-max(0., tt - .5) * 3.6)); r.din.data.energy = st['e'] * (.05 + .95 * k)
