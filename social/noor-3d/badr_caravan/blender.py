"""The great caravan comes home (The Wells of Badr, 'A thousand camels'): the caravan of the trailer, seen from above, its goods, its few guards. Nobody in it is pointed out."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('al_caravan', 'alive_caravan/blender.py'); SHOTS = stage.shots('badr', 'caravan'); SETTINGS = B.SETTINGS; build = B.build
def frame(bpy, ctx, st, i, t): B.frame(bpy, stage.alias(ctx, {'many': 'above'}), st, i, t)
