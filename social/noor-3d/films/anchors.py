"""Where the places of a map scene stand in each of its pictures, without drawing them: python3 anchors.py <film>_map <out.json>. The points are the scene's POINTS {name: (east, north)}, plus what its set gives."""
import importlib.util, json, os, sys, tempfile; H = os.path.dirname(os.path.abspath(__file__)); N3 = os.path.dirname(H); sys.path[:0] = [H, N3, N3 + '/alive', N3 + '/' + sys.argv[1]]
import bpy, mathutils; from bpy_extras.object_utils import world_to_camera_view as wv
sp = importlib.util.spec_from_file_location('kf', f'{N3}/{sys.argv[1]}/blender.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.resolution_x, S.render.resolution_y = 1440, 810
class TL:
    def __init__(s, L):
        s.s = []; t = 0
        for i, x in enumerate(L): s.s.append(dict(x, i=i, start=t)); t += x['dur']
        s.total = t
    def at(s, t): q = next((x for x in s.s if t < x['start'] + x['dur']), s.s[-1]); l = t - q['start']; return dict(i=q['i'], shot=q, t=l, u=max(0, min(1, l / q['dur'])), name=q['name'])
tl = TL(m.SHOTS); ctx = dict(W=1440, H=810, fps=24, duration=tl.total, timeline=tl); st = m.build(bpy, ctx); out = {}
for i in range(round(tl.total * 24)):
    m.frame(bpy, ctx, st, i, i / 24); bpy.context.view_layer.update(); c = S.camera; A = {}
    for k, (lon, lat) in m.POINTS.items(): x, y = m.P(lon, lat); v = wv(S, c, mathutils.Vector((x, y, float(st['gz'](x, y)) + .05))); A[k] = [round(v.x, 5), round(1 - v.y, 5), round(v.z, 2)]
    out[i] = A
json.dump(out, open(sys.argv[2], 'w')); print(len(out), out[0], out[len(out) - 1])
