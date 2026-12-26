"""The way north on the old map (The Cave, 'She hires this young man to take her goods to the north'): a line runs from Makkah to Busra in Syria. The names are laid over it by the cut (anchors)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('roads', 'alive_roads/blender.py'); M, P, S_ = R.M, R.P, stage.soft; SHOTS = stage.shots('cave', 'map'); SETTINGS = R.SETTINGS; WAY = [(39.83, 21.42), (39.35, 22.1), (38.95, 22.9), (38.78, 23.78), (38.5, 24.8), (38.35, 25.6), (37.95, 26.5), (37.3, 27.4), (36.57, 28.4), (36.1, 29.2), (35.75, 30.2), (35.95, 31.2), (36.48, 32.52)]
R.LINES[:] = [R.curve(WAY)] * 3; M.RS, M.RW = R.LINES[0][0], R.LINES[0][1]; build = R.build
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); k = S_((q['t'] - .15) / 2.7); e = S_(q['u']); R.cam = lambda n, u: (.72 - 1.75 * e + 1.1 * math.sin(math.pi * e), -4.2 + 9.6 * e, 6.2 + 5.2 * math.sin(math.pi * e) + 1.0 * e, 58 + 8 * math.sin(math.pi * e), 0.)
    R.S_ = lambda x: k; A = R.frame(bpy, dict(ctx, timeline=type('n', (), dict(at=lambda s, t: dict(q, name='north')))()), st, i, t)
