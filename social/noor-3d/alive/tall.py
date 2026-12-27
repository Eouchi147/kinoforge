"""A living scene in the tall format of the phones (9:16, 810x1440): the same place, people and moves, only the lens is longer or shorter for each picture, and the picture may slide up or down (in widths of the picture, minus = up): walk=1.05 or walk=(1.05, -.08).
In a scene folder: import tall; tall.of(globals(), 'alive_street', walk=1.0, lanterns=1.0). only=True: only the pictures that are named. minute='cave': the pictures and lengths of films/cave-min.drawn.json (the one-minute pieces of the long films, films/minute.py). mac.py draws every scene whose name starts with tall_ at 810x1440."""
import importlib.util, json, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def of(G, scene, only=False, minute=None, fix=None, **lens):
    p = os.path.join(H, scene, 'blender.py'); s = importlib.util.spec_from_file_location(scene, p); B = importlib.util.module_from_spec(s); s.loader.exec_module(B); fix and fix(B)  # fix: a small change to the scene itself
    keep = {}; SH = [x for x in B.SHOTS if x['name'] in lens] if only else B.SHOTS
    if minute: SH = [dict(name=k, dur=round(v * 24) / 24) for k, v in json.load(open(os.path.join(H, 'films', minute + '-min.drawn.json')))[scene.split('_')[1]].items()]
    def frame(bpy, ctx, S, i, t):
        cam = bpy.context.scene.camera
        if 'lens' in keep: cam.data.lens = keep['lens']  # as the scene itself had it
        r = B.frame(bpy, ctx, S, i, t); cam = bpy.context.scene.camera; keep['lens'] = cam.data.lens; k = lens.get(ctx['timeline'].at(t + 1e-6)['name'], 1.); k, cam.data.shift_y = k if isinstance(k, tuple) else (k, 0.); cam.data.lens *= k; return r
    G.update(SHOTS=SH, SETTINGS=B.SETTINGS, build=B.build, frame=frame)
