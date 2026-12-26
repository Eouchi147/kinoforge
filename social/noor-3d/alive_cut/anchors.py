"""where the riders on the ridge stand in the picture, for the marks over them: python3 anchors.py out.json"""
import importlib.util, json, os, sys; H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../alive_caravan'; sys.path.insert(0, D)
import bpy, mathutils; from bpy_extras.object_utils import world_to_camera_view as wv
sp = importlib.util.spec_from_file_location('kf', D + '/blender.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.resolution_x, S.render.resolution_y = 1440, 810
import set as M
q = M.Caravan(n=2, men=False); q.guards(m.GUARDS); st = dict(q=q, M=M); c = q.K.cam(35, 4.); R = [a for a in q.C.actors if 'on' in a][-len(m.GUARDS):]; out = {}
for i in range(96):
    t = i / 24; loc, to, lens, _, _ = m.cam(st, 'guards', t, 4.); q.K.look(c, loc, to); c.data.lens = lens; q.C.set(t); bpy.context.view_layer.update(); L = []
    for a in R: b = a['on']['o'].location; p = wv(S, c, mathutils.Vector((b[0], b[1], b[2] + a['up'] + 1.9))); L.append([round(p.x, 5), round(1 - p.y, 5), round(p.z, 2)])
    out[i] = L
json.dump(out, open(sys.argv[1], 'w')); print(out[84])
