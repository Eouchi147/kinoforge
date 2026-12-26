"""The mountain in the south by night (The Road): the way up between the rocks under the stars. Nobody is on it."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_mount', 'cave_mountain/blender.py'); mount = B.mount; SHOTS = stage.shots('road', 'mountain'); SETTINGS = B.SETTINGS; build = B.build
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; B.frame(bpy, stage.alias(ctx, {'night2': 'down'}), st, i, t); s = lambda x, y: float(mount.steep(x, y)); [setattr(r[0], 'hide_render', True) for r in st['roll']]; [setattr(o, 'hide_render', True) for o in st['D']['slope'].o]
    stage.aim(st['K'], st['cam'], u, (.5, 2.6, s(.5, 2.6) + .75), (.2, 5.4, s(.2, 5.4) + .95), (.2, 16, s(.2, 16) + 1.6), (-.2, 19, s(-.2, 19) + 2.4), lens=25, fs=3.2, sharp=5.)
