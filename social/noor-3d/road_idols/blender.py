"""The house of stone among the standing stones, smoke in the evening (The Road, the speech before the king: \"We bowed to stones\"). The set of The Cave; the people are nameless and far off."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_idols', 'cave_idols/blender.py'); SHOTS = stage.shots('road', 'idols'); SETTINGS = B.SETTINGS; build = B.build; _cam = B.cam
def cam(n, u, st): q = st['B']; return dict(a=(q[0] - .75, q[1] - 1.7, q[2] + .46), b=(q[0] - .55, q[1] - 2.0, q[2] + .66), to=(q[0] + .05, q[1], q[2] + .50), to2=(q[0] + .3, q[1] + 2, q[2] + 3.4), lens=32, fs=3.2, sharp=1.8)
B.cam = cam
def frame(bpy, ctx, st, i, t): B.frame(bpy, stage.alias(ctx, {'smoke2': 'smoke'}), st, i, t)
