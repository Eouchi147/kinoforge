"""Makkah at night in The Road: the windows that light up one after the other, the sleeping roofs, and the last look back from the hill. Everybody in it is nameless, far away or from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_night', 'cave_night/blender.py'); SHOTS = stage.shots('road', 'night'); SETTINGS = B.SETTINGS; build = B.build; mix, S_ = stage.mix, stage.soft; ALIAS = {'doors': 'spread', 'sleep': 'roofs', 'back': 'roofs'}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u = q['name'], q['u']; B.frame(bpy, stage.alias(ctx, ALIAS), st, i, t); m = st['m']
    if n == 'doors': st['share'].default_value = .12 + .75 * u
    if n == 'sleep': stage.aim(m.K, st['cam'], u, (-29, -58, 9.4), (-34, -52, 10.2), (-3, -14, 2.4), lens=33)
    if n == 'back': stage.aim(m.K, st['cam'], S_(u), (-46, -74, 21.), (-55, -86, 27.), (-2, -10, 2.0), (-2, -4, 7.0), lens=34); st['share'].default_value = .16
