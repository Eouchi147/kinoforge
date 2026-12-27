"""Dawn above Makkah (The Road, first words): a camel and a donkey stand loaded on the path above the town, ready to leave. Nobody is shown beside them."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_city', 'cave_city/blender.py'); SHOTS = stage.shots('road', 'city'); SETTINGS = B.SETTINGS; mix = stage.mix; AT = (-50., -34.)
def build(bpy, ctx):
    st = B.build(bpy, ctx); import cast, wear; m, T = st['m'], st['T']; g = lambda x, y: float(m.ground(x, y)); x, y = AT; C = cast.Cast(); st['A'] = C
    C.add('camel', 'stand', ('halter', 'jars'), at=(x + .8, y + .2, 0), face=236, ground=g, smooth=1); C.add('camel', 'low', ('halter', 'rugs'), at=(x + 4.4, y + 3.6, 0), face=60, ground=g, smooth=1, phase=9); C.add('donkey', 'stand', ('panniers',), at=(x - .9, y + 2.6, 0), face=228, ground=g, phase=6, smooth=1); C.add('goat', 'stand', (), at=(x + .2, y - 2.4, 0), face=205, ground=g, phase=3, smooth=1)
    P = T.jar((x - 1.9, y - .3, g(x - 1.9, y - .3)), .50, 'clay', 4, 0) + wear.roll((x - 2.6, y + .1, g(x - 2.6, y + .1) + .13), 1.1, .13, 'rug', 'rollend', (1, .35, 0), 3) + [wear.sack((x - 1.5, y + .35, g(x - 1.5, y + .35) + .17), (.52, .36, .36), 'hessian', 5, sag=.45)] + T.basket((x - 2.35, y - .55, g(x - 2.35, y - .55)), .20, .20, 'spice-dates', 4); T.put(P, 'load'); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; m = st['m']; x, y = AT; g = m.ground
    if st['now'] != 'gate': st['now'] = 'gate'; st['sky'] = st['cv'].heaven(old=st['sky'], **{**B.LIGHT['dawn'], 'sun': (.42, .90), 'high': .17, 'power': 10.}); st['T'].haze(**B.AIR['dawn'], power=.92); st['T'].finish(); bpy.context.scene.view_settings.exposure = 1.15
    a = (x - 7.0, y - .6); b = (x - 6.0, y - 1.2); loc = mix((*a, float(g(*a)) + 1.35), (*b, float(g(*b)) + 1.55), u); m.set(t + 1.5, loc); st['A'].set(t + 1); stage.aim(m.K, st['cam'], 0, loc, loc, (x + 9, y + 5.5, float(g(x, y)) + 1.5), lens=30, fs=4., sharp=(x, y, float(g(x, y)) + 1.))
