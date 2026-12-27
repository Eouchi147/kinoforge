"""The hot sand of Makkah once more (The Wells of Badr, 'They were beaten, and they did not hit back'): the closed ring of men, from behind. Whoever is in the middle is not shown and nothing stands for him."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('r_sand', 'road_sand/blender.py'); SHOTS = stage.shots('badr', 'sand'); SETTINGS = B.SETTINGS; build = B.build
def cam(n, st): x, y = B.RING; return dict(a=(-5.4, y - 4.6, 2.15), b=(-3.4, y - 5.4, 1.75), to=(x + .3, y + .2, 1.25), lens=34, fs=3.5, sharp=(x - 1.6, y - 2.2, 1.4))
B.cam = cam
def frame(bpy, ctx, st, i, t): B.frame(bpy, stage.alias(ctx, {'stone': 'men'}), st, i, t)
