"""After dark in the hills (The Road, \"A shepherd brings milk after dark\"): goats lie round a flat stone, on it a wooden bowl of fresh milk and a small lamp. The shepherd is not shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_hills', 'cave_hills/blender.py'); SHOTS = stage.shots('road', 'hills'); SETTINGS = B.SETTINGS; g = B.ground; X0, Y0 = 0., 7.
B.HERD.update({'milk': [('goat', 'stand', -1.25, 8.3, 155, False, 1., 5, (1, 1, 1)), ('goat2', 'stand', 1.15, 8.5, 210, False, 1., 17, (1, 1, 1)), ('goat', 'stand', .75, 7.65, 245, False, .55, 11, (1.1, 1., .9)), ('sheep', 'graze', -2.6, 10.2, 120, False, 1., 9, B.WOOL[0]), ('sheep', 'stand', 2.9, 10.8, 240, False, 1., 3, B.WOOL[2])] + B.herd(26, .5, 16., 6., 3.4, 0, 12, .0)})
B.LIGHT['milk'] = dict(B.BLUE, sun=(.40, .92), high=.04, power=.35, glow=.5, gain=.55); B.AIRS['milk'] = dict(col=(.20, .18, .24), far=420., most=.80); B.EXPO['milk'] = 1.25
B.cam_ = B.cam; B.cam = lambda n, u: dict(a=(X0 - .62, Y0 - 1.25, g(X0, Y0) + .72), b=(X0 - .42, Y0 - 1.12, g(X0, Y0) + .64), to=(X0 + .05, Y0 + .25, g(X0, Y0) + .28), lens=30, fs=2.8, sharp=(X0, Y0, g(X0, Y0) + .22)) if n == 'milk' else B.cam_(n, u)
def build(bpy, ctx):
    st = B.build(bpy, ctx); import cast, things as I, town as T, wear; from kit3d import prop; ns = stage.load('nightset', 'alive_night/blender.py'); K = st['K']; I.mats(); z = g(X0, Y0); mo = stage.load('mo', 'alive_mouth/blender.py'); mount = stage.load('mount_', 'films/mount.py')
    o = mount.slab(K, mo.rock(T, cast, 'flatstone', 1.1, (.70, .60, .52)), (X0, Y0, z + .02), (.52, .36, .13), (0, .02, .4), 9, 'flat', 160); bpy.context.view_layer.update(); d = stage.drop([(X0 + .06, Y0 - .02), (X0 - .24, Y0 - .06), (X0 + .28, Y0 + .10)], 4 + z)
    mk = cast.Net('milk', .22); mk.p.inputs['Base Color'].default_value = (.92, .88, .80, 1); mk.p.inputs['Subsurface Weight'].default_value = .3; T._t['milk'] = mk.m
    for o_ in st['gr'].O:  # no grass through the stone, nor right before us
        if math.hypot(o_.location.x - X0, o_.location.y - Y0 + .35) < .95: o_.location.z -= 5
    T.put(I.bowl((X0 + .06, Y0 - .02, d[0] - .004), .135, .078, 'turned', 3) + [I.turn((X0 + .06, Y0 - .02, d[0] + .050), [(.001, .0), (.08, .0), (.116, .001)], 'milk')] + I.loaf((X0 + .28, Y0 + .10, d[2]), .10, 4), 'milkbowl'); st['lamp'] = ns.Lamp(K, (X0 - .24, Y0 - .06, d[1] - .006), 7., 3, 1.05, 5.6); return st
def frame(bpy, ctx, st, i, t): B.frame(bpy, ctx, st, i, t); st['lamp'](t)
