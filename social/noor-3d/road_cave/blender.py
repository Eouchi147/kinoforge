"""Three nights in front of the cave (The Road): the stars turn over its opening. Nobody is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_cave', 'cave_cave/blender.py'); SHOTS = stage.shots('road', 'cave'); SETTINGS = B.SETTINGS; build = B.build
def frame(bpy, ctx, st, i, t): B.frame(bpy, stage.alias(ctx, {'three': 'sky'}), st, i, t)
