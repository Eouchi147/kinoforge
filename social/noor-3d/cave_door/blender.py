"""Makkah asleep (The Cave, 'It starts very small'): the dark town from the edge of a roof, a handful of doors and windows with light among hundreds that are dark. No single light stands alone and none stands for anybody."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
N = stage.load('cave_night_', 'cave_night/blender.py'); SHOTS = stage.shots('cave', 'door'); SETTINGS = dict(N.SETTINGS); build = N.build; mix = stage.mix
def frame(bpy, ctx, st, i, t):
    u = ctx['timeline'].at(t + 1e-6)['u']; N.town_at(bpy, st, t, t + 9., mix((-42, -57.5, 13.8), (-38.5, -54.5, 12.4), u), (-4, -8, 1.2), .10, .65, 1.4, lens=36)
