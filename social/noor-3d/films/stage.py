"""What every set of a long film needs: its pictures with their lengths (from <film>.shots.json), and a way to bring another set in under a name of its own."""
import importlib.util, json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); N3 = os.path.dirname(H); sys.path[:0] = [p for p in (os.path.join(N3, 'alive'), N3) if p not in sys.path]
def shots(film, scene, kind='shots'):
    p = f'{H}/{film}.views.json'; W = json.load(open(p)) if os.path.exists(p) else {}; return [dict(name=k, dur=round(v * 24) / 24, **({'view': W[f'{scene}:{k}']} if f'{scene}:{k}' in W else {})) for k, v in json.load(open(f'{H}/{film}.{kind}.json'))[scene].items()]  # kind 'drawn': the lengths a scene was begun with, for the rest of its pieces
def load(name, path):
    if name in sys.modules: return sys.modules[name]
    s = importlib.util.spec_from_file_location(name, os.path.join(N3, path)); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m
class Alias:
    """another film in the same set: its pictures answer to the names which the set knows"""
    def __init__(s, tl, names): s.tl, s.names = tl, names
    def at(s, t): q = dict(s.tl.at(t)); q['name'] = s.names.get(q['name'], q['name']); return q
def alias(ctx, names): return {**ctx, 'timeline': Alias(ctx['timeline'], names)}
def soft(u): u = min(1., max(0., u)); return u * u * (3 - 2 * u)
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))
VIEWS = {}  # (film, scene) -> its second cameras: films/<film>.views.json {"scene:picture~b": {"a": [..], "b": [..], "to": [..], "to2": [..], "lens": 50, "fs": 2.8, "sharp": metres}}; the places are measured from the point the first camera looks at in the end
def view(a, b, to, to2):
    T = getattr(sys.modules.get('__main__'), 'timeline', None); s, t = getattr(T, 'now', None) or ({}, 0.); v = s.get('view')
    if not v: return None
    o = to2 or to; P = lambda p: tuple(x + y for x, y in zip(o, p)); z = P(v.get('to', (0, 0, 0))); return soft(t / s['dur']) if v.get('soft') else min(1., t / s['dur']), P(v['a']), P(v.get('b', v['a'])), z, P(v['to2']) if 'to2' in v else None, v.get('lens', 50), v.get('fs', 2.8), v.get('sharp'), None
def aim(K, cam, u, a, b, to, to2=None, lens=35, fs=0, sharp=None, sharp2=None):
    """camera from a to b while it looks from to to to2; sharp: distance or a point"""
    v = view(a, b, to, to2)
    if v: u, a, b, to, to2, lens, fs, sharp, sharp2 = v
    loc = mix(a, b, u); at = mix(to, to2 or to, u); K.look(cam, loc, at); c = cam.data; c.lens = lens; s = sharp if sharp is not None else math.dist(loc, at); s = math.dist(loc, s) if isinstance(s, tuple) else s
    if sharp2 is not None: s2 = math.dist(loc, sharp2) if isinstance(sharp2, tuple) else sharp2; s = s + (s2 - s) * soft((u - .3) / .4)
    c.dof.use_dof = bool(fs)
    if fs: c.dof.aperture_fstop = fs; c.dof.focus_distance = max(.05, s)
    return loc
def hills(near=70., far=1100., high=1., seed=3, tint=(.62, .52, .45), coll=None):
    """the bare dark rock hills round Makkah, fine enough to stand near them: ribs and gullies, no needles"""
    import numpy as np, bpy, cast, town as T; from kit3d import Kit, noise; from scipy.ndimage import gaussian_filter as gf
    a = np.linspace(0, 2 * math.pi, 1500); r = np.geomspace(near, far, 330); A, Q = np.meshgrid(a, r); X, Y = Q * np.cos(A), Q * np.sin(A); u, v = X / 230. + seed * 2.3, Y / 230. + seed * 2.3; w = noise(u * 1.4, v * 1.4, seed + 9, 3) * .35
    b = noise(u + w, v + w, seed, 4, .46, ridge=True); b = gf(b, (2.2, 5), mode=('nearest', 'wrap')); h = (b * 150) ** 1.06 + (noise(u * 3.3 + w * 3, v * 3.3, seed + 1, 6, .50, ridge=True) - .4) * 34 * (.25 + b) + (noise(u * 17, v * 17, seed + 2, 5, .55, ridge=True) - .4) * 5.5; k = np.clip((Q - near) / 170., 0, 1); k = k * k * (3 - 2 * k)
    x = cast.Net('rockhill%d' % seed, .95); AS = f'{N3}/assets/'; p = T.pos; c1 = x.mul(x.tex(AS + 'rock_face_03/diff.jpg', vec=p(x, 1 / 46.), box=True).outputs[0], tint); c2 = x.mul(x.tex(AS + 'aerial_rocks_02/diff.jpg', vec=p(x, 1 / 26.), box=True).outputs[0], (tint[0] * 1.2, tint[1] * 1.22, tint[2] * 1.75)); n = x.n('NewGeometry'); z = x.n('SeparateXYZ'); x.l(n.outputs['Normal'], z.inputs[0])
    c = x.mul(c1, c2, x.ramp(z.outputs['Z'], [(.55, (0, 0, 0)), (.88, (1, 1, 1))]), 'MIX'); c = x.mul(c, x.ramp(x.noise(p(x, 1.), .012, 7), [(.32, (.70, .66, .62)), (.68, (1.18, 1.12, 1.05))])); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(x.tex(AS + 'aerial_rocks_02/disp.jpg', True, p(x, 1 / 26.), True).outputs[0], .5, 1., x.bump(x.tex(AS + 'rock_face_03/disp.jpg', True, p(x, 1 / 46.), True).outputs[0], 2.2)), x.p.inputs['Normal'])
    return Kit(bpy).grid('hills', X, Y, np.maximum(h, 0) * k * high * (1 + .5 * k) - .3, x.m)
def drop(objs_xy, high=60.):
    """the height of whatever lies under each (x, y), measured on the finished scene"""
    import bpy; d = bpy.context.evaluated_depsgraph_get(); out = []
    for x, y in objs_xy: ok, p, *_ = bpy.context.scene.ray_cast(d, (x, y, high), (0, 0, -1)); out.append(p.z if ok else 0.)
    return out
