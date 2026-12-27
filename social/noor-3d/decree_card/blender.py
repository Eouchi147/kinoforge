"""The written cards of The Night of Decree: read through once every year and twice in the last one, the ten nights of which the odd ones stay, one night or ten, and the line to say when it is found. Ink on a skin by an oil lamp (films/skin.py, films/cards.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_card', 'cave_card/blender.py'); SHOTS = stage.shots('decree', 'card'); SETTINGS = B.SETTINGS
VIEW = {'twice': ((-.006, .006, .535), (.004, -.004, .505)), 'nights': ((.006, .004, .54), (-.002, -.002, .505)), 'ten': ((-.004, .006, .52), (.002, .002, .485)), 'dua': ((.004, .004, .545), (.000, .000, .500))}
def build(bpy, ctx): import skin; return skin.Skin(bpy, 'decree')
def frame(bpy, ctx, st, i, t): q = ctx['timeline'].at(t + 1e-6); st(q['name'], q['t'], q['u'], *VIEW[q['name']])
