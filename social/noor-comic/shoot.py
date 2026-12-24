"""shoot.py <films/film.py> <panel> <out folder> [frames, e.g. 0:40 or 0,12, or all] [scale] [--ink]: lights and films one panel of an ink comic. No finished picture comes out, only what the pen needs: light, distance, direction and which thing is where (EXR)."""
import importlib.util, math, os, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / 'noor-3d')]
import bpy
from kit3d import Kit, noise, ease, out, mix, lin
from solid import *
GROUND, STONE, COAT, DARK, TONGUE, LEATHER, WATER, FAR, WOOD = range(1, 10)
class Set:
    def __init__(s, w, h, samples=6):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.K = Kit(bpy); s.live = []; S = s.S = bpy.context.scene; S.render.engine = 'CYCLES'; S.render.resolution_x, S.render.resolution_y = w, h; S.render.resolution_percentage = 100; S.render.fps = 12; c = S.cycles
        c.samples = samples; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 2; c.diffuse_bounces = 1; c.pixel_filter_type = 'BLACKMAN_HARRIS'; S.render.use_persistent_data = True; S.render.film_transparent = True; S.view_settings.view_transform = 'Raw'
        v = bpy.context.view_layer; v.use_pass_z = v.use_pass_normal = v.use_pass_object_index = v.use_pass_diffuse_direct = v.use_pass_diffuse_color = v.use_pass_emit = True; f = S.render.image_settings; f.media_type = 'MULTI_LAYER_IMAGE'; f.color_depth = '16'; f.exr_codec = 'ZIP'; s.cam = s.K.cam(35); s.m = {}
    def mat(s, i, tone, bump=None):
        if (i, tone, bump) not in s.m: s.m[i, tone, bump] = s.K.mat(f'm{i}', (tone,) * 3 + (1,), 1., bump=bump, Specular_IOR_Level=0)
        return s.m[i, tone, bump]
    def put(s, name, v, f, i, tone, bump=None, smooth=True, **kw): o = s.K.mesh(name, v, f, s.mat(i, tone, bump), smooth, **kw); o.pass_index = i; return o
    def again(s, o, v, f):
        """gives an object a new shape for this frame"""
        m = o.data; q = s.K.D.meshes.new('n'); q.vertices.add(len(v)); q.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); n = len(f); q.loops.add(n * 3); q.loops.foreach_set('vertex_index', np.asarray(f, np.int32).ravel()); q.polygons.add(n); q.polygons.foreach_set('loop_start', np.arange(n) * 3); q.update(calc_edges=True); q.shade_smooth(); q.materials.append(m.materials[0]); o.data = q; s.K.D.meshes.remove(m)
    def dog(s, pose, at=(0, 0, 0), turn=0., size=1.):
        """pose: seconds -> settings of solid.dog"""
        E = s.K.empty('dog', at); E.rotation_euler = (0, 0, turn); E.scale = (size,) * 3; O = {}
        for n, i, c, b in (('coat', COAT, .42, (55, .25, .006)), ('dark', DARK, .01, None), ('glint', WOOD, .95, None), ('tongue', TONGUE, .55, None)): O[n] = s.put(n, [(0, 0, 0), (.001, 0, 0), (0, .001, 0)], [(0, 1, 2)], i, c, b, par=E)
        def go(t):
            for n, (v, f) in dog(**pose(t)).items(): s.again(O[n], v, f)
        s.live.append(go); return E
    def boot(s, level=None, at=(0, 0, 0), turn=0., tone=.34, par=None):
        E = s.K.empty('boot', at, par=par); E.rotation_euler = (0, 0, turn)
        for n, (v, f) in boot(level).items(): s.put('boot' + n, v, f, WATER if n == 'water' else LEATHER, dict(leather=tone, sole=.06, water=.8)[n], (90, .25, .002) if n == 'leather' else None, par=E)
        return E
    def sand(s, dents=(), size=26., n=1300, z=0., dunes=1., hole=None, seed=3, ripple=1., at=(0., 0.)):
        """the desert floor: fine near the middle, dunes far away; dents: footprints as (x, y, direction, left or right)"""
        u = np.sinh(np.linspace(-1, 1, n) * 4.6) / np.sinh(4.6) * size * 9; X, Y = np.meshgrid(u + at[0], u + at[1]); R = np.hypot(X, Y); s.ground = lambda x, y: s._z(np.asarray(x, float), np.asarray(y, float), dunes, seed, ripple) + z
        Z = s.ground(X, Y)
        for x, y, a, sd in dents: Z += print_(X, Y, x, y, a, sd)
        if hole: Z = np.where(R < hole, z - 9, Z)
        o = s.K.grid('sand', X, Y, Z, s.mat(GROUND, .92, (160, .35, .004))); o.pass_index = GROUND; return o
    @staticmethod
    def _z(X, Y, dunes, seed, ripple):
        R = np.hypot(X, Y); far = np.clip((R - 7) / 40, 0, 1) ** 1.2; a = noise(X / 34 + 3, Y / 20 + 5, seed, 3, ridge=True) * 9 * far * dunes; b = (noise(X / 2.6 + 9, Y / 2.1 + 9, seed + 1, 4) - .5) * .13; q = noise(X / 1.3 + 40, Y / 1.3 + 40, seed + 2, 3) * 9
        return a + b + .0065 * ripple * np.sin((X * .35 + Y) * 46 + q * 1.6) * np.clip(1.4 - R / 14, 0, 1) * np.clip(noise(X / 1.8 + 60, Y / 1.8 + 60, seed + 4, 2) * 3 - .9, 0, 1)
    def stone(s, size, seed, name='stone', tone=.62, **kw):
        k = 'st%d' % (seed % 14); m = s.K.D.meshes.get(k)
        if m is None:
            import bmesh; b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=9, use_grid_fill=True); r = np.random.default_rng(seed % 14 + 5); o = r.random(3) * 50
            for v in b.verts:
                p = np.array(v.co); q = np.sign(p) * np.abs(p); l = np.linalg.norm(q, ord=5) + 1e-9; c = q / l * .5; p = c + (noise(np.array([c[0] * 2.4 + o[0]]), np.array([c[1] * 2.4 + c[2] * 3.1 + o[1]]), 7, 4)[0] - .5) * .19 * c / .5; v.co = p
            m = s.K.D.meshes.new(k); b.to_mesh(m); b.free(); m.shade_smooth()
        o = s.K.add(name, m, s.mat(STONE, tone, (26, .5, .012)), **kw); o.scale = size; o.pass_index = STONE; return o
    def well(s, r=.62, up=4, down=26, course=.145, seed=2, steps=True):
        """dry stones laid in rings, some standing out of the wall far enough to hold a hand or a foot"""
        g = np.random.default_rng(seed); E = s.K.empty('well')
        for c in range(-down, up):
            n = 15 + (c % 2); o = g.random() * 6; w = 2 * np.pi * r / n
            for i in range(n):
                a = o + (i + g.uniform(-.12, .12)) * 2 * np.pi / n; d = g.uniform(.22, .30) + (.05 if c == up - 1 else 0); ins = g.uniform(-.012, .02) + (.075 if steps and c < up - 1 and (i * 7 + c * 5) % 23 == 0 else 0); R = r + d / 2 - ins
                s.stone((d, w * g.uniform(1.0, 1.12) * (1 + .12 * (c == up - 1)), course * g.uniform(.98, 1.1)), int(g.integers(1000)), loc=(R * math.cos(a), R * math.sin(a), (c + .5) * course), rot=(g.uniform(-.05, .05), g.uniform(-.05, .05), a), par=E)
        s.top = up * course; return E
    def pool(s, z, r=.7, tone=.9, rings=()):
        """still water, with rings running outwards from (x, y, second)"""
        n = 220; u = np.linspace(-r, r, n); X, Y = np.meshgrid(u, u); o = s.K.grid('pool', X, Y, X * 0 + z, s.mat(WATER, tone)); o.pass_index = WATER
        def go(t):
            Z = X * 0 + z + .0012 * np.sin(X * 22 + t * 2.4) * np.sin(Y * 19 - t * 2)
            for x, y, a in rings:
                if t > a: d = np.hypot(X - x, Y - y); q = (t - a) * .34; Z += .010 * np.sin((d - q) * 95) * np.exp(-((d - q) / .06) ** 2) * math.exp(-(t - a) * .8)
            o.data.vertices.foreach_set('co', np.stack([X, Y, Z], -1).reshape(-1).astype(np.float32)); o.data.update()
        s.live.append(go); return o
    def pebbles(s, n, x, y, seed=1, big=.045, keep=()):
        """small stones lying about; keep: places (x, y, r) to leave clear"""
        g = np.random.default_rng(seed)
        for i in range(n):
            p = np.array([g.uniform(*x), g.uniform(*y)]); d = .012 + big * g.random() ** 3
            if any(math.hypot(p[0] - a, p[1] - b) < r for a, b, r in keep): continue
            s.stone((d * g.uniform(1, 1.7), d * g.uniform(.8, 1.3), d * .8), int(g.integers(1000)), 'pebble', loc=(*p, float(s.ground(*p)) + d * .18), rot=(g.uniform(-.3, .3), g.uniform(-.3, .3), g.random() * 6))
    def drop(s, a, b, t0, fall=.38, r=.009):
        """one drop of water that swells at a, falls to b, and is gone"""
        n = 24; th, ph = np.meshgrid(np.linspace(0, np.pi, 13), np.linspace(0, 2 * np.pi, n, endpoint=False), indexing='ij'); v = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th) * (1 + .9 * (th < 1.2) * (1 - th / 1.2))], -1).reshape(-1, 3); f = [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(12) for j in range(n)]
        o = s.put('drop', v, f, WATER, .9); a, b = np.array(a, float), np.array(b, float)
        def go(t):
            k = (t - t0) / fall; g = ease(t0 - .7, t0, t) if t < t0 else 1.; o.location = a + (b - a) * min(max(k, 0), 1) ** 2; o.scale = (r * g if k < 1 and g > .02 else 0,) * 3
        s.live.append(go); return o
    def wet(s, x, y, r, seed=1, tone=.10):
        """a patch of wet earth lying on the sand"""
        g = np.random.default_rng(seed); n = 72; a = np.linspace(0, 2 * np.pi, n, endpoint=False); q = r * (1 + .16 * np.sin(a * 3 + g.random() * 6) + .10 * np.sin(a * 5 + g.random() * 6) + .05 * np.sin(a * 11 + g.random() * 6)); K = np.linspace(0, 1, 12)[1:]; v = [(x, y)] + [(x + k * q[i] * 1.35 * math.cos(a[i]), y + k * q[i] * math.sin(a[i])) for k in K for i in range(n)]; v = np.array(v); z = s.ground(v[:, 0], v[:, 1]) + .004 * np.r_[1, np.repeat(1 - K ** 6, n)] + .0015
        f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(10) for i in range(n)]; return s.put('mud', np.c_[v, z], f, GROUND, tone, (70, .6, .006))
    def sun(s, az, el, power=3.2, fill=0.):
        a, e = math.radians(az), math.radians(el); o = s.K.sun((-math.cos(a) * math.cos(e), -math.sin(a) * math.cos(e), -math.sin(e)), power, ang=.004)
        s.K.world('#ffffff', fill); s.light = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); return o
def print_(X, Y, x, y, a, side):
    """one bare step in the sand: heel, ball, toes, a soft rim"""
    c, s = math.cos(a), math.sin(a); U, V = (X - x) * c + (Y - y) * s, (-(X - x) * s + (Y - y) * c) * side; near = (np.abs(U) < .3) & (np.abs(V) < .2); Z = np.zeros_like(X); u, v = U[near], V[near]
    e = lambda cx, cy, rx, ry: np.clip(1 - ((u - cx) / rx) ** 2 - ((v - cy) / ry) ** 2, -1, 1); d = np.maximum.reduce([e(-.085, 0, .046, .036), e(.045, .004, .058, .048), e(-.02, .018, .085, .026)]); z = -.045 * np.clip(d * 1.8, 0, 1) + .014 * np.exp(-((d + .35) / .28) ** 2) * (d < 0); Z[near] = z; return Z
def steps(p0, p1, n, sway=.0, seed=1):
    g = np.random.default_rng(seed); a, b = np.array(p0, float), np.array(p1, float); d = math.atan2(*(b - a)[::-1]); q = np.array([-math.sin(d), math.cos(d)]); r = []
    for i in range(n): sd = 1 if i % 2 else -1; c = a + (b - a) * (i + g.uniform(-.1, .1)) / n + q * (.085 * sd + sway * math.sin(i * .5)); r.append((c[0], c[1], d + sd * .1 + g.uniform(-.08, .08), sd))
    return r
def load(p): m = importlib.util.module_from_spec(q := importlib.util.spec_from_file_location('film', p)); q.loader.exec_module(m); return m
if __name__ == '__main__':
    film, panel, dst = sys.argv[1:4]; k = float(sys.argv[5]) if len(sys.argv) > 5 else .75; import __main__; sys.modules['shoot'] = __main__; F = load(film); w, h, secs, make = F.SHOTS[panel]; s = Set(round(w * k), round(h * k), getattr(F, 'SAMPLES', 6)); see = make(s); os.makedirs(dst, exist_ok=True)
    r = sys.argv[4] if len(sys.argv) > 4 else ''; n = round(secs * 12); fr = range(n) if r in ('', 'all') else (range(*map(int, r.split(':'))) if ':' in r else [int(x) for x in r.split(',')])
    for i in fr:
        p, q = f'{dst}/{panel}-{i:04d}.exr', f'{dst}/{panel}-{i:04d}.png'
        if os.path.exists(p) or os.path.exists(q): continue
        for g in s.live: g(i / 12)
        see(i / 12); s.S.render.filepath = p; bpy.ops.render.render(write_still=True); print(p, flush=True)
        if '--ink' in sys.argv: import pen; pen.keep(p, q, w, i // 3 % 3, horizon=F.HZ.get(panel)); os.remove(p)
