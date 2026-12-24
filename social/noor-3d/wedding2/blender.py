"""Faith or Culture, the wedding film: the endless table, the chairs, the gold, the lamps that go out, then plain wood, daylight and one ring of iron. The world stands still, the camera moves. Metres. Nobody is shown."""
import importlib.util, math, os, sys
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, D)
from kit3d import *
q_ = importlib.util.spec_from_file_location('scene_wedding', D + '/wedding/blender.py'); WE = importlib.util.module_from_spec(q_); q_.loader.exec_module(WE)
SETTINGS = dict(WE.SETTINGS, samples=48); EACH = 10.; STEP = {0: 8, 1: 6, 3: 8, 6: 8}; END, RY = WE.END, float(WE.RING[1])
def V(a, b, lens, on=1., day=0., ring=True, f=(3.2, 3.2), out=False): return dict(a=a, b=b, lens=lens, on=on, day=day, ring=ring, f=f, out=out)
SHOTS = [
 V(((0, -1.35, 1.24), (0, 1.4, .92)), ((.03, 4.4, 1.22), (0, 7.0, .92)), (27, 28)),                          # the table that never ends
 V(((0, 7.2, 1.24), (0, 10.0, .95)), ((0, 9.4, 1.18), (0, 14.0, .88)), (28, 30), day=1., out=True),            # the lamps go out one after the other; daylight at the far end
 V(((2.25, 1.0, 1.22), (.95, 3.4, .78)), ((2.2, 3.0, 1.16), (.95, 5.6, .78)), (32, 34)),                       # how many guests: the chairs
 V(((-.02, 12.58, .93), (.115, 13.02, .835)), ((.03, 12.72, .915), (.12, 13.06, .84)), (62, 70), f=(5.6, 5.6)),   # how much gold
 V(((.0, 14.5, 1.42), (0, 8.0, .82)), ((.0, 13.6, 1.62), (0, 6.0, .72)), (30, 28)),                            # what will people say: every empty seat looks at you
 V(((.62, 14.95, 1.52), (0, RY, .77)), ((.34, 15.12, 1.34), (0, RY, .77)), (40, 46), on=0, day=1., f=(4, 4)),    # plain wood, daylight
 V(((0, RY - .27, .925), (0, RY + .006, .776)), ((.015, RY - .19, .865), (0, RY + .004, .776)), (64, 74), on=0, day=1., f=(5., 5.)),
 V(((-.10, RY - .42, 1.02), (0, RY + .03, .775)), ((-.24, RY - .86, 1.42), (0, RY + .05, .77)), (52, 40), on=0, day=.8, ring=False, f=(4, 4))]
DURATION = EACH * len(SHOTS)
def build(bpy, ctx): S = WE.build(bpy, ctx); S['ring'] = [o for o in bpy.data.objects if o.name.split('.')[0] == 'ring']; return S
def shot(S, n, u):
    s = SHOTS[n]; K = S['K']; e = u * u * (3 - 2 * u) * .35 + u * .65; at, to = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]; K.look(S['cam'], at, to, lens=mix(*s['lens'], e), up=(0, 0, 1)); d = S['cam'].data.dof; d.focus_distance = float(np.linalg.norm(to - at)); d.aperture_fstop = mix(*s['f'], e)
    for l, cy, p in S['L']: k = 1 - ease(.12 + .035 * cy, .30 + .035 * cy, u) if s['out'] else s['on']; l.data.energy = p * max(.002, k); l.hide_render = k < .01
    for o, py, a in S['F']: k = 1 - ease(.10 + .035 * py, .16 + .035 * py, u) if s['out'] else s['on']; o.scale = (max(.001, k),) * 3
    k = s['day'] * (ease(.25, .85, u) if s['out'] else 1); S['win'].data.energy = 330 * k; S['sky'].data.energy = 60 * k
    for o in S['ring']: o.hide_render = not s['ring']
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
