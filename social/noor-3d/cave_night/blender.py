"""Makkah at night, about the year 610, with its house of stone built anew (The Cave): a lamp on a roof goes out and the dark town lies there; washing moves over the sleeping roofs; and later, window after window, a light comes on. Everybody in it is nameless, far away or from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('cave', 'night'); SETTINGS = {'samples': 34, 'look': 'AgX - Medium High Contrast', 'exposure': 1.0, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; S_ = stage.soft; mix = stage.mix
def build(bpy, ctx):
    ns = stage.load('nightset', 'alive_night/blender.py'); import town as T, wear, stonehouse as SH; st = ns.town(bpy, ctx); m = st['m']; bpy.data.objects.remove(m.stone); m.stone = SH.rebuilt(m.ground(0, 0) - .05); T.finish(); w = bpy.context.scene.world; mount.stars(bpy, w, k=.75, rot=mount.milky(52, 30, 35))
    R = [r for r in m.roofs if 40 < math.hypot(r[0], r[1]) < 74 and -2.75 < math.atan2(r[1], r[0]) < -1.55 and math.hypot(r[0] - st['fire'][0], r[1] - st['fire'][1]) > 9 and not any('on' not in a and math.hypot(a['o'].location.x - r[0], a['o'].location.y - r[1]) < 4 and a['o'].location.z > r[2] - .3 for a in m.C.actors)]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); free = lambda a, v, far: not bpy.context.scene.ray_cast(dg, tuple(a), tuple(v / np.linalg.norm(v)), distance=far)[0]
    def good(q):  # a roof with nothing over it or in the way
        d = np.array([-q[0], -q[1], 0.]) / math.hypot(q[0], q[1]); n = np.array([d[1], -d[0], 0]); b = np.array(q[:3]) + d * .3 - n * .25; c = b - d * 1.75 + n * .42 + [0, 0, 1.05]; return all(free(c, v, f) for v, f in ((np.array([0, 0, 1.]), 6.), (d, 22.), (d + [0, 0, .12], 60.), (b + [0, 0, .7] - c, 1.7), (n, 1.1), (-n, 1.1), (-d, .6), (d + n * .35, 16.), (d - n * .35, 16.)))
    R = sorted(R, key=lambda q: -(q[2] - m.ground(q[0], q[1]))); r = next((q for q in R if good(q)), R[0]); print('free roofs', sum(good(q) for q in R), 'of', len(R)); x, y, z = r[:3]; d = np.array([-x, -y, 0.]) / math.hypot(x, y); n = np.array([d[1], -d[0], 0]); st['p'] = np.array([x, y, z]); st['d'], st['n'] = d, n; print('roof', [round(float(v), 1) for v in r], flush=True)
    b = st['p'] + d * .3 + n * -.25; T.put([wear.sack((*b[:2], z + .30), (.56, .50, .66), 'stones', 3, sag=.1, e=.45), *T.jar((*(b + n * -.62)[:2], z), .62, 'clay', 2, 0), *T.basket((*(b + n * .66 + d * .1)[:2], z), .26, .26, 'spice-dates', 3)], 'block'); st['lamp'] = ns.Lamp(m.K, (*b[:2], z + .635), 26., 2, 1.4, math.atan2(n[1], n[0])); st['b'] = b; st['cam'] = m.K.cam(30, 0)
    t = T.mat('inside').node_tree; st['share'] = next(q for q in t.nodes if q.type == 'MATH' and q.operation == 'LESS_THAN').inputs[1]; e = T._t['doorlight'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; st['doors'] = e
    st['pts'] = sorted([o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'POINT' and o is not st['lamp'].l], key=lambda o: (o.location.x * 7.3 + o.location.y * 3.1) % 1.); st['pw'] = None; st['flames'] = [o for o in bpy.data.objects if o.name.startswith('flame') and o is not st['lamp'].f]; st['dl'] = sorted([o for o in bpy.data.objects if o.name.startswith('door') and o.type == 'MESH'], key=lambda o: hash(o.name) % 997); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; m = st['m']; p, d, s = st['p'], st['d'], st['n']; up = np.array([0, 0, 1.]); st['lamp'](t); F = st['lamp'].f; L = st['lamp'].l; F.hide_render = L.hide_render = n != 'hill'
    if n == 'hill':  # the lamp near us goes out; the eyes get used to the dark
        k = 1 - S_((tt - 1.35) / .55); F.scale.z = max(.02, k); F.hide_render = k < .03; L.data.energy *= k; bpy.context.scene.view_settings.exposure = .55 + .75 * S_((tt - 1.6) / 2.6); b = st['b']; loc = b - d * (1.75 - .25 * u) + s * (.42 + .10 * u) + up * (1.05 + .10 * u); to = b + d * 14 + up * (.10 + 1.3 * S_((tt - 1.5) / 3.6)); c = dict(lens=30, fs=2.8, sharp=1.75 + 40 * S_((tt - 1.5) / 1.6)); share = .16
    elif n == 'roofs': bpy.context.scene.view_settings.exposure = 1.15; loc = np.array(mix((-38, -61, 10.6), (-31.5, -55, 9.2), u)); to = np.array(mix((-6, -22, 2.8), (-2, -16, 2.6), u)); c = dict(lens=31); share = .20 - .14 * u
    else: bpy.context.scene.view_settings.exposure = 1.05; loc = np.array(mix((-30, -70, 21.), (-26, -63, 24.), S_(u))); to = np.array((2., -2., 1.)); c = dict(lens=33); share = .03 + .57 * S_(u * 1.05)
    lit(bpy, st, t + 1.5, loc, to, share, 1.15 * u if n == 'spread' else 1., **c)
def town_at(bpy, st, t, k, loc, to, share, on, ex, **c): st['lamp'](t); st['lamp'].f.hide_render = st['lamp'].l.hide_render = True; bpy.context.scene.view_settings.exposure = ex; lit(bpy, st, k, loc, to, share, on, **c)  # another view of the same night (cave_door)
def lit(bpy, st, t, loc, to, share, on, **c):  # the town from here, with this share of its windows and doors alight
    m, p = st['m'], st['p']; m.set(t, tuple(loc))
    if 'hid' not in st: st['hid'] = [setattr(a['o'], 'hide_render', True) for a in m.C.actors if math.hypot(a['o'].location.x - p[0], a['o'].location.y - p[1]) < 5.5]  # nobody stands on the roof with the lamp
    stage.aim(m.K, st['cam'], 0, tuple(loc), tuple(loc), tuple(to), **c); st['share'].default_value = share
    for L in (st['pts'], st['dl'], st['flames']):
        for j, o in enumerate(L): o.hide_render = j / len(L) > on
