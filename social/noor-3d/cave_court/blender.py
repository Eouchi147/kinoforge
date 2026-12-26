"""The courtyard of a mosque tonight in Ramadan, for The Cave ('And millions of people are standing shoulder to shoulder in the dark, to hear the same words'; the verse 2:185, and when it is finished they bow). The set is alive_court: imam alone in front, men in straight rows, women in their own rows behind the men."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
A = stage.load('court', 'alive_court/blender.py'); SHOTS = stage.shots('cave', 'court'); SETTINGS = A.SETTINGS; S_ = stage.soft; build = A.build; BOW = 17.6
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; still = .62 + .16 * math.sin(t * .9)  # they stand and listen: only a breath of movement
    if n == 'rows': stage.aim(st['K'], st['cam'], S_(u), (-6.6, 1.75, 1.30), (-3.4, 1.55, 1.62), (-1.6, 10.5, 1.50), (1.2, 11.5, 1.9), 30, 2.8, 3.4, 8.)
    else: stage.aim(st['K'], st['cam'], S_(u), (3.4, -11.6, 7.6), (.6, -13.4, 10.2), (.2, 9., 3.6), (0, 9., 4.6), 25, 8, 17.)
    st['cam'].data.clip_end = 4000; st['C'].set(still if n == 'rows' or tt < BOW else .62 + .16 * math.sin((t - tt + BOW) * .9) + (tt - BOW)); st['L'](t)
