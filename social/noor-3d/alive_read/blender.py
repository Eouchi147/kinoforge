"""The first word in the trailer, written on a skin by an oil lamp as it is recited (films/skin.py, films/cards.py). It stands at second 3.17 of the trailer."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
SHOTS = [dict(name='read', dur=46 / 24)]; SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .75, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
def build(bpy, ctx): import skin; return skin.Skin(bpy, 'trailer')
def frame(bpy, ctx, st, i, t): q = ctx['timeline'].at(t + 1e-6); st(q['name'], q['t'], q['u'], (-.004, .012, .50), (-.004, .012, .44))
