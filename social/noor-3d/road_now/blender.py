"""A quiet room of today where a prayer mat lies ready and the sun comes over the roofs (The Road, \"So every time you pray\"). Nobody is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_now', 'cave_now/blender.py'); SHOTS = stage.shots('road', 'now'); SETTINGS = B.SETTINGS; build = B.build; _cam = B.cam; x, y = B.AT['quiet']
B.cam = lambda n, u, S: dict(a=(x - .95, y - 2.35, .52), b=(x - .60, y - 2.45, .66), to=(x + .05, y - .75, .08), lens=28, fs=3.2, sharp=(x - .1, y - 1.2, .02))
def frame(bpy, ctx, st, i, t): B.frame(bpy, stage.alias(ctx, {'pray': 'quiet'}), st, i, t)
