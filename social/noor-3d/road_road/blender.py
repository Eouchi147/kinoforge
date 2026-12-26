"""The road itself, the last pictures of The Road: loaded camels far ahead on a morning track full of old footprints, the sun over the next rise, and the open way under the last verse. Nobody is shown and nothing stands for anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_road', 'cave_road/blender.py'); SHOTS = stage.shots('road', 'road'); SETTINGS = B.SETTINGS; S_ = stage.soft; mix = stage.mix
def build(bpy, ctx): st = B.build(bpy, ctx); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('cairns')]; return st
SUN = {'walk': (dict(sun=(.62, .62), high=.10, power=6.5, warm=(1., .56, .32), sky=(.10, .20, .42), low=(1., .62, .40), mid=(.56, .50, .56)), dict(col=(.92, .62, .46), far=760., most=.80), .75),
       'sunrise': (dict(sun=(-.62, .78), high=.13, power=7.5, warm=(1., .60, .34)), dict(col=(1., .68, .44), far=900., most=.76), .45), 'open': (dict(sun=(-.66, .74), high=.20, power=8., warm=(1., .70, .44)), dict(col=(1., .74, .52), far=1100., most=.72), .30)}
def view(st, n, u):
    M = st['M']; g = M.ground; w = lambda y: float(M.way(y)); p = lambda x, y, h: (x, y, float(g(x, y)) + h)
    if n == 'walk': return dict(a=p(w(100) - 6.6, 100., 1.5), b=p(w(102.) - 6.0, 102., 1.75), to=p(w(136) + 3.4, 136., 2.6), lens=38, fs=4., sharp=6., sharp2=36.)
    if n == 'sunrise': return dict(a=p(w(112) - 3.1, 112., 1.0), b=p(w(113) - 2.8, 113., 1.15), to=p(w(142) + 1.8, 142., 2.6), lens=42, fs=4., sharp=(w(116) + 2.6, 116., .5))
    return dict(a=p(w(118) - 8.0, 118., 1.7), b=p(w(134) - 7.0, 134., 8.2), to=p(w(170) + 3., 170., 3.4), to2=p(w(205) + 4, 205., 8.), lens=30, fs=0)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']
    if st.get('mine') != n: st['mine'] = n; st['now'] = None; B.LIGHT['way'], B.AIR['way'], st['ex'] = SUN[n]
    B.cam = lambda st_, n_: view(st, n, u); off = dict(walk=20., sunrise=4., open=17.)[n]; B.frame(bpy, stage.alias(ctx, {k: 'way' for k in SUN}), st, i, t); st['C'].set(tt + off); bpy.context.scene.view_settings.exposure = st['ex']
    if n == 'open': stage.aim(st['K'], st['cam'], S_(u) * .6 + u * .4, **view(st, n, u))
