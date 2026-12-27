"""The written cards of The Wells of Badr: the four houses of prayer that the verse names, what the day cost, the letters that prisoners taught to children for their freedom, and the first word. Ink on a skin by an oil lamp (films/skin.py, films/cards.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_card', 'cave_card/blender.py'); SHOTS = stage.shots('badr', 'card'); SETTINGS = B.SETTINGS
VIEW = {'places': ((.006, .008, .545), (-.004, .000, .50)), 'count': ((-.004, .006, .53), (.004, .000, .505)), 'letters': ((.012, .010, .53), (-.008, -.004, .50)), 'read': ((.000, .004, .52), (.000, .000, .49))}
def build(bpy, ctx): import skin; return skin.Skin(bpy, 'badr')
def frame(bpy, ctx, st, i, t): q = ctx['timeline'].at(t + 1e-6); st(q['name'], q['t'], q['u'], *VIEW[q['name']])
