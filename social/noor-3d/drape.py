"""Real cloth: a sheet falls on what lies under it and keeps its folds."""
import math, os, time
import numpy as np
KEEP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloth')  # a fallen cloth is kept, so it falls only once
def drape(K, name, size, loc, under, mat, rot=0., n=90, steps=45, stiff=6., thick=.004, crumple=.0, seed=1):
    """size (w, h) metres; loc: the middle, above the things in `under` (objects). Returns the finished cloth, standing still."""
    kept = f'{KEEP}/{name}.npz'; b = K.b
    if os.path.exists(kept):
        d = np.load(kept); V = d['v'].astype(np.float32); o = K.grid(name, V[..., 0], V[..., 1], V[..., 2], mat); return finish(o, thick)
    t0 = time.time(); w, h = size; nx, ny = n, max(8, int(n * h / w)); r = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(-h / 2, h / 2, ny)); c, s = math.cos(rot), math.sin(rot); Z = X * 0
    if crumple:  # gathered before it falls, so it lands in folds
        f = r.uniform(5, 9, 5) / w * 2; p = r.uniform(0, 6.3, 5)
        for q, a in zip(f, p): Z = Z + crumple * np.sin(X * q * 3 + a + Y * r.uniform(-2, 2)) / 3
        X = X * (1 - min(.45, crumple * 3))
    o = K.grid(name, X * c - Y * s + loc[0], X * s + Y * c + loc[1], Z + loc[2], mat)
    for u in under:
        if not any(m.type == 'COLLISION' for m in u.modifiers): u.modifiers.new('hit', 'COLLISION'); u.collision.thickness_outer = .004; u.collision.cloth_friction = 12
    m = o.modifiers.new('cloth', 'CLOTH'); q = m.settings; q.quality = 6; q.mass = .25; q.tension_stiffness = q.compression_stiffness = 12; q.bending_stiffness = stiff * .05; q.air_damping = 1.5; m.collision_settings.use_self_collision = True; m.collision_settings.self_distance_min = .003; m.collision_settings.distance_min = .003; m.point_cache.frame_start = 1; m.point_cache.frame_end = steps
    sc = b.context.scene
    for i in range(1, steps + 1): sc.frame_set(i)
    me = o.evaluated_get(b.context.evaluated_depsgraph_get()).data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); o.modifiers.clear(); o.data.vertices.foreach_set('co', v); o.data.update(); os.makedirs(KEEP, exist_ok=True); np.savez_compressed(kept, v=v.reshape(*X.shape, 3).astype(np.float32)); print('cloth', name, round(time.time() - t0, 1), 's', flush=True); return finish(o, thick)
def finish(o, thick):
    o.location.z += .008; t = o.modifiers.new('t', 'SOLIDIFY'); t.thickness = thick; t = o.modifiers.new('s', 'SUBSURF'); t.levels = t.render_levels = 1; return o
