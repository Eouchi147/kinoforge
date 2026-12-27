"""The market street of Makkah in the middle of the night (The Cave, 'He runs through the dark'): a gust of wind runs along the closed stalls, the cloths beat, a lamp shakes, birds fly up. The camera stays at one side: it never moves like somebody who runs. Nobody is in the street and no shadow of anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
A = stage.load('alive_lane_', 'alive_lane/blender.py'); SHOTS = stage.shots('cave', 'lane'); SETTINGS = dict(A.SETTINGS); S_ = stage.soft; mix = stage.mix
def build(bpy, ctx):
    st = A.build(bpy, ctx); m = st['m']; mk = stage.load('mk', 'alive_market/set.py'); mount.stars(bpy, bpy.context.scene.world, k=.7, rot=mount.milky(84, 30, 25))
    for a in m.C.actors:
        if a['o'].name.split('.')[0] in ('man', 'elder', 'woman'): a['o'].hide_render = True
    m.S.append(mk.Doves(7, (-1.4, 9.5, .9), (4.5, 17, 7.5), 2.6, 1.0, .9, 4)); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u, tt = q['u'], q['t']; m = st['m']; m.C.set(tt + .3); m.W.set(tt * 2.6 + 2)
    for l in [st['near']] + st['far']: l(tt * 1.6)
    e = S_(u); loc = (-1.05 + .55 * e, 4.2 + .5 * e, 1.75 + .35 * e); stage.aim(m.K, st['cam'], 0, loc, loc, (.55, 13.5, 1.45), lens=25, fs=3.2, sharp=5.); [g(tt, loc) for g in m.S]; bpy.context.scene.view_settings.exposure = 1.35
