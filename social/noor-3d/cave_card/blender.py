"""The written cards of The Cave: his name, the three he lost, 'Read' three times, Khadijah, the first who believed. Ink on a skin by an oil lamp (films/skin.py, films/cards.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
SHOTS = stage.shots('cave', 'card'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .75, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
VIEW = {'name': ((-.016, -.004, .56), (-.006, -.004, .50)), 'age': ((-.02, .004, .54), (-.012, .002, .50)), 'read1': ((.104, .006, .31), (.108, .005, .28)), 'read2': ((.020, .006, .31), (.006, .005, .27)), 'read3': ((-.090, .006, .33), (-.104, .004, .29)), 'read4': ((-.006, -.002, .47), (-.010, -.006, .51)), 'khadijah': ((.004, -.004, .56), (-.008, -.004, .50)), 'seven': ((.004, .008, .53), (.010, .002, .475))}
def build(bpy, ctx): import skin; return skin.Skin(bpy, 'cave')
def frame(bpy, ctx, st, i, t): q = ctx['timeline'].at(t + 1e-6); st(q['name'], q['t'], q['u'], *VIEW[q['name']])
