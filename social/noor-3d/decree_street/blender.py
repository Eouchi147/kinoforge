"""Streets of today in the last ten nights (The Night of Decree): the street full of families under the lanterns, one lit window upstairs, lanterns from wall to wall, and the same street late, in the rain, with some of the lanterns still on. The set is cave_street. Everybody is of today, nameless and seen from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_street', 'cave_street/blender.py'); SHOTS = stage.shots('decree', 'street'); SETTINGS = B.SETTINGS; build = B.build; bend, S_ = B.bend, stage.soft; ALIAS = {'full': 'night', 'window': 'window', 'lanterns': 'night', 'late': 'late'}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; first = st.get('mine') != n; st['mine'] = n
    if first: st['now'] = None
    B.frame(bpy, stage.alias(ctx, ALIAS), st, i, t); K, c = st['s'].K, st['cam']; aim = lambda a, b, to, to2=None, lens=35, fs=0, sharp=None, k=u: stage.aim(K, c, k, a, b, to, to2, lens, fs, sharp)
    if n == 'full': aim((1.1, -1.4, 1.25), (.8, .4, 1.35), (bend(20) * .7, 20, 2.1), None, 30, 2.8, 5.8)
    if n == 'window': w = st['win']; aim((w[0] + 4.2, w[1] - 3.4, w[2] - 1.3), (w[0] + 3.0, w[1] - 2.3, w[2] - .7), (w[0], w[1] - .15, w[2] + .1), (w[0], w[1] - .05, w[2] + .1), 44, 2.8, None, S_(u))
    if n == 'lanterns': aim((-.3, 1.8, 1.9), (.1, 5.6, 2.1), (bend(20) * .7, 18, 8.4), (bend(24) * .8, 26, 7.2), 26, 2.8, 6.)
    if n == 'late' and first: [setattr(k_, 'default_value', v * (.55 if j % 2 == 0 else 0.)) for j, (k_, v) in enumerate(st['em'])]; [setattr(o.data, 'energy', e * (.5 if j % 3 == 0 else 0.)) for j, (o, e) in enumerate(st['pt'])]  # several lanterns stay lit, never one alone
    if n == 'late': aim((-1.7, -1.6, .55), (-1.1, -.2, .72), (.7, 12, 2.6), None, 28, 2.8, 6.8, S_(u))
    c.data.clip_end = 3000
