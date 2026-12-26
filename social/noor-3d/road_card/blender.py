"""The written cards of The Road: the paper against one family, fifty that become five, the visitors who are more every year, the first words in the new town, what the years are counted from. Ink on a skin by an oil lamp (films/skin.py, films/cards.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_card', 'cave_card/blender.py'); SHOTS = stage.shots('road', 'card'); SETTINGS = B.SETTINGS
VIEW = {'paper': ((.006, .006, .545), (-.004, .000, .505)), 'five': ((-.004, .010, .535), (.004, -.006, .50)), 'pledge': ((-.010, .004, .535), (.006, -.002, .505)), 'peace': ((.006, .008, .535), (.000, -.002, .50)), 'years': ((-.004, .010, .52), (.000, -.010, .475))}
def build(bpy, ctx): import skin; return skin.Skin(bpy, 'road')
def frame(bpy, ctx, st, i, t): q = ctx['timeline'].at(t + 1e-6); st(q['name'], q['t'], q['u'], *VIEW[q['name']])
