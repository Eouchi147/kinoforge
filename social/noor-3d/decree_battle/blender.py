"""After the battle of Yamamah, a year after the city went silent (The Night of Decree, 'Many of the people who know the Qur'an by heart are killed'): a row of spears in the blowing dust, then shields and spears that lie in the sand in the last red light. Nobody is shown. The set is badr_valley."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('bd_valley', 'badr_valley/blender.py'); SHOTS = stage.shots('decree', 'battle'); SETTINGS = B.SETTINGS; build = B.build; ALIAS = {'after': 'spears', 'smoke': 'left'}
B.LIGHT.update({'spears': (dict(B.DUSTY, sun=(-.30, -.92), high=.18, power=3.4, warm=(1., .56, .32), sky=(.10, .12, .20), low=(.66, .42, .30), mid=(.34, .27, .28)), dict(B.A3, col=(.62, .42, .30), far=60.), .85), 'left': (dict(B.EVE, sun=(.80, .52), high=.07, power=3.6), dict(B.A4, far=260.), 1.05)})
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; B.frame(bpy, stage.alias(ctx, ALIAS), st, i, t); fx, fy = st['f']; G = st['cv'].ground; aim = lambda a, b, to, to2=None, **v: stage.aim(st['K'], st['cam'], u, a, b, to, to2, **v)
    if n == 'after': loc = aim((fx + 3.3, fy - 1.4, G(fx + 3.3, fy - 1.4) + .62), (fx + 2.7, fy - 1.7, G(fx + 2.7, fy - 1.7) + .70), (fx - .8, fy + 2.4, G(fx, fy) + 1.05), lens=30, fs=4., sharp=4.2)
    if n == 'smoke': loc = aim((fx + 2.2, fy - 3.2, G(fx + 2.2, fy - 3.2) + .52), (fx + 1.4, fy - 3.3, G(fx + 1.4, fy - 3.3) + .58), (fx - .3, fy + 2.4, G(fx, fy) + .42), lens=32, fs=4., sharp=3.9); [setattr(o, 'hide_render', False) for o in st['cloud'].o + st['gust'].o]
    st['cloud'](tt * .6 + 6, loc)
