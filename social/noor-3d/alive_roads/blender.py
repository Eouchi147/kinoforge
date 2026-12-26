"""Two moments on the old map of alive_map (the trailer, The Road, The Wells of Badr): the road north from Makkah to Madinah in 622, and Badr in 624, where the line from Madinah and the line from Makkah meet.
The words, years and numbers are laid over it by the cut; anchors/<frame>.json says where the towns stand in each picture."""
import importlib.util, json, math, os, sys
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H_, '..'), os.path.join(H_, '..', 'alive')]
SHOTS = [dict(name='north', dur=2.0), dict(name='badr', dur=1.75)]
SETTINGS = {'samples': 24, 'look': 'AgX - Medium High Contrast', 'exposure': .08, 'max_bounces': 3, 'denoising_prefilter': 'FAST'}
sp = importlib.util.spec_from_file_location('map0', os.path.join(H_, '..', 'alive_map', 'blender.py')); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); P, S_ = M.P, M.S_
# the way north: first south to the mountain of the cave, then along the coast, then up to Madinah (known only roughly, as on every map of it)
NORTH = [(39.83, 21.42), (39.80, 21.30), (39.55, 21.52), (39.30, 21.92), (39.12, 22.36), (39.02, 22.78), (39.16, 23.24), (39.40, 23.72), (39.52, 24.12), (39.61, 24.47)]
SOUTHWEST = [(39.61, 24.47), (39.40, 24.32), (39.12, 24.02), (38.80, 23.78)]  # from Madinah to Badr
ARMY = [(39.83, 21.42), (39.48, 21.86), (39.18, 22.35), (38.98, 22.88), (38.88, 23.35), (38.80, 23.74)]  # from Makkah to Badr
BADR = P(38.79, 23.77)
def curve(L): M.ROAD = L; s, w = M.road(); return s, w, lambda q: np.array([np.interp(q, s, w[:, 0]), np.interp(q, s, w[:, 1])])
LINES = [curve(L) for L in (NORTH, SOUTHWEST, ARMY)]; M.RS, M.RW = LINES[0][0], np.concatenate([l[1] for l in LINES])  # the ground is calm under all three
def build(bpy, ctx):
    r0 = M.RW; st = M.build(bpy, ctx); [setattr(a['o'], 'hide_render', True) for a in st['C'].actors]; import cast, town as T
    bl = cast.Net('ink2', .95); bl.p.inputs['Base Color'].default_value = (.018, .040, .075, 1); T._t['ink_'] = st['red']; T._t['ink2_'] = bl.m; T._t['dots_'] = st['dk']; st['o'] = []; return st
def cam(n, u):
    e = S_(u); mix = lambda a, b: tuple(p + (q - p) * e for p, q in zip(a, b))
    if n == 'north': return *mix((1.15, -4.35, 4.3, 56.), (.80, -3.00, 7.7, 66.)), 0.
    return *mix((.72, -2.95, 6.9, 64.), (.55, -2.60, 4.7, 58.)), 0.
def frame(bpy, ctx, st, i, t):
    import mathutils, town as T; q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; gz = st['gz']; x, y, D, el, turn = cam(n, u); el = math.radians(el); z = float(gz(x, y)); loc = (x, y - D * math.cos(el), z + D * math.sin(el)); c = st['cam']; st['K'].look(c, loc, (x, y, z)); c.data.lens = 35; c.data.clip_start = .005; c.data.dof.focus_distance = D; c.data.dof.aperture_fstop = .16
    for o in st['o']: bpy.data.objects.remove(o)
    st['o'] = []; w = .0050 * D
    def tube(l, a, b, m, wd): v = np.linspace(a, b, max(4, int((b - a) / .02))); p = np.array([l(k) for k in v]); return st['wear'].tube(np.column_stack([p, gz(p[:, 0], p[:, 1]) + .003]), wd, m, 8, squash=1.)
    def draw(j, k, m, dots=False):
        s, _, l = LINES[j]; b = (.52, .34, .52)[j]; e = b + (s[-1] - b) * min(1, max(0, k))  # a line begins at the edge of its town
        if e > b + .03: st['o'].append(T.put([tube(l, b, e, m, w)], 'line'))
        if dots: d = [tube(l, a, a + .07, 'dots_', w * .6) for a in np.arange(0, s[-1] - .1, .15) if a > e + .06]; d and st['o'].append(T.put(d, 'dots'))
        return l(e)
    tips = {}
    if n == 'north': tips['tip'] = draw(0, S_((tt - .10) / 1.55) * 1.0, 'ink_', True)
    else: tips['a'] = draw(1, S_((tt + .25) / 1.15), 'ink2_'); tips['b'] = draw(2, S_((tt + .25) / 1.25) * .985, 'ink_')
    st['near'].outputs[0].default_value = 0; st['fb'].inputs['Strength'].default_value = 1; L = st['sun']; L.rotation_euler = (-mathutils.Vector((-.82, .42, .50))).to_track_quat('-Z', 'Y').to_euler(); L.data.energy = 6.8
    from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update(); A = {}
    for k, p in dict(makkah=M.MAKKAH, madinah=M.MADINAH, badr=BADR, **tips).items(): v = wv(bpy.context.scene, c, mathutils.Vector((p[0], p[1], float(gz(*p)) + (.0 if k in ('tip', 'badr') else .12)))); A[k] = [v.x, 1 - v.y, v.z]
    if 'out' in ctx: os.makedirs(ctx['out'] + '/anchors', exist_ok=True); json.dump(A, open(f"{ctx['out']}/anchors/{i:05d}.json", 'w'))
