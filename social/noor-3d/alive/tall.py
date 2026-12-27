"""A living scene in the tall format of the phones (9:16, 810x1440): the same place, people and moves, only the lens is longer or shorter for each picture, and the picture may slide up or down (in widths of the picture, minus = up): walk=1.05 or walk=(1.05, -.08).
In a scene folder: import tall; tall.of(globals(), 'alive_street', walk=1.0, lanterns=1.0). mac.py draws every scene whose name starts with tall_ at 810x1440."""
import importlib.util, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def of(G, scene, **lens):
    p = os.path.join(H, scene, 'blender.py'); s = importlib.util.spec_from_file_location(scene, p); B = importlib.util.module_from_spec(s); s.loader.exec_module(B)
    keep = {}
    def frame(bpy, ctx, S, i, t):
        cam = bpy.context.scene.camera
        if 'lens' in keep: cam.data.lens = keep['lens']  # as the scene itself had it
        r = B.frame(bpy, ctx, S, i, t); cam = bpy.context.scene.camera; keep['lens'] = cam.data.lens; k = lens.get(ctx['timeline'].at(t + 1e-6)['name'], 1.); k, cam.data.shift_y = k if isinstance(k, tuple) else (k, 0.); cam.data.lens *= k; return r
    G.update(SHOTS=B.SHOTS, SETTINGS=B.SETTINGS, build=B.build, frame=frame)
