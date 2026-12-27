"""A living scene in the tall format of the phones (9:16, 810x1440): the same place, people and moves, only the lens is longer or shorter for each picture.
In a scene folder: import tall; tall.of(globals(), 'alive_street', walk=1.0, lanterns=1.0). mac.py draws every scene whose name starts with tall_ at 810x1440."""
import importlib.util, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def of(G, scene, **lens):
    p = os.path.join(H, scene, 'blender.py'); s = importlib.util.spec_from_file_location(scene, p); B = importlib.util.module_from_spec(s); s.loader.exec_module(B)
    keep = {}
    def frame(bpy, ctx, S, i, t):
        cam = bpy.context.scene.camera
        if 'lens' in keep: cam.data.lens = keep['lens']  # as the scene itself had it
        r = B.frame(bpy, ctx, S, i, t); cam = bpy.context.scene.camera; keep['lens'] = cam.data.lens; cam.data.lens *= lens.get(ctx['timeline'].at(t + 1e-6)['name'], 1.); return r
    G.update(SHOTS=B.SHOTS, SETTINGS=B.SETTINGS, build=B.build, frame=frame)
