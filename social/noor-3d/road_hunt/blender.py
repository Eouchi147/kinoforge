"""The hunt in The Road: riders of Makkah between the hills, seen low from the side, then the whole valley full of them. Nameless men, always several together, from behind or far; nobody they look for is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('al_hunt', 'alive_hunt/blender.py'); SHOTS = stage.shots('road', 'hunt'); SETTINGS = B.SETTINGS; build = B.build; ALIAS = {'count': 'riders', 'ridge': 'riders'}; B.LIGHT['riders'] = dict(sun=(.50, .86), high=.26, power=9.5, warm=(1., .70, .42))
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u = q['name'], q['u']; B.frame(bpy, stage.alias(ctx, ALIAS), st, i, t); g = lambda x, y: float(B.plain(x, y))
    if n == 'count': stage.aim(st['K'], st['cam'], u, (-5.2, 10.5, g(-5.2, 10.5) + 1.0), (-4.4, 12.2, g(-4.4, 12.2) + 1.05), (4.5, 23, g(4, 22) + 1.6), lens=36, fs=3.2, sharp=8.); st['cam'].data.clip_end = 6000
    else: stage.aim(st['K'], st['cam'], u, (6.5, -8.5, 9.6), (5.6, -7.2, 10.4), (-2., 32, 5.), lens=28, fs=5.6, sharp=22.); st['cam'].data.clip_end = 6000
