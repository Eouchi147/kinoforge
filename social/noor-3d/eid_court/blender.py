"""A mosque courtyard on a night of the month that has just ended (the Eid film, 'and something else was full'). The set is alive_court: one imam alone in front, men in straight rows behind him, women in rows of their own behind the men."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('court', 'alive_court/blender.py'); SHOTS = stage.shots('eid', 'court'); SETTINGS = B.SETTINGS; build = B.build
def frame(bpy, ctx, st, i, t):
    u = ctx['timeline'].at(t + 1e-6)['u']; B.frame(bpy, ctx, st, i, t); stage.aim(st['K'], st['cam'], u, (6.4, -9.6, 3.0), (5.2, -9.2, 3.5), (-1.2, 9., 2.1), lens=25, fs=5.6, sharp=9.); st['cam'].data.clip_end = 4000
