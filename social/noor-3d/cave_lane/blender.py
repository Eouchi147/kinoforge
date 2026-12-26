"""The market street of Makkah in the middle of the night (The Cave, 'He runs through the dark'): the picture hurries along the closed stalls, a lamp shakes, birds fly up. Nobody is in the street and no shadow of anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
A = stage.load('alive_lane_', 'alive_lane/blender.py'); SHOTS = stage.shots('cave', 'lane'); SETTINGS = dict(A.SETTINGS); S_ = stage.soft; mix = stage.mix
def build(bpy, ctx):
    st = A.build(bpy, ctx); m = st['m']; mk = stage.load('mk', 'alive_market/set.py'); mount.stars(bpy, bpy.context.scene.world, k=.7, rot=mount.milky(84, 30, 25))
    for a in m.C.actors:
        if a['o'].name.split('.')[0] in ('man', 'elder', 'woman'): a['o'].hide_render = True
    m.S.append(mk.Doves(7, (-1.4, 9.5, .9), (4.5, 17, 7.5), 2.6, 1.0, .9, 4)); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u, tt = q['u'], q['t']; m = st['m']; m.C.set(tt + .3); m.W.set(tt * 1.5 + 2)
    for l in [st['near']] + st['far']: l(tt * 1.6)
    y = 1.6 + 3.15 * tt + .10 * tt * tt; f = tt * 2 * math.pi * 2.55; x = .02 + .20 * math.sin(y / 5.); loc = (x + .030 * math.sin(f * .5), y, 1.24 + .040 * abs(math.sin(f * .5)) + .01 * math.sin(f * 1.3)); to = (.10 * math.sin(tt * 1.3), y + 9., 1.32 + .06 * math.sin(f * .5 + .8)); stage.aim(m.K, st['cam'], 0, loc, loc, to, lens=25, fs=3.2, sharp=5.); st['cam'].rotation_euler.z += .010 * math.sin(f * .5 + 1.); [g(tt, loc) for g in m.S]; bpy.context.scene.view_settings.exposure = 1.35
