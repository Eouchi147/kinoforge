"""Streets, houses, stalls and goods of a trading town of the old Hijaz, all as numpy parts (see wear.py) joined into a few objects; cloths move in the wind. Metres; the street runs along +y."""
import math, os
import numpy as np
import bpy
import cast
from cast import Net, photo, img, HERE
from wear import grid, tube, sack, roll, join, rope, cap
def nz(X, Y, seed=0, oct=4):
    g = np.random.default_rng(seed); s = np.zeros(np.broadcast(X, Y).shape); a = 1.; f = 1.
    for o in range(oct):
        for _ in range(3): d = g.normal(size=2) * f; s = s + a * np.sin(X * d[0] + Y * d[1] + g.uniform(0, 7)) / 3
        a *= .55; f *= 2.1
    return s
def pos(x, k): g = x.n('NewGeometry'); m = x.n('Mapping'); m.inputs['Scale'].default_value = (k,) * 3; x.l(g.outputs['Position'], m.inputs[0]); return m.outputs[0]
HAZE = {}
def haze(col=(.80, .62, .44), near=10., far=420., most=.86, power=1.):
    """air: far things melt into the light. One shared group, put behind every material once by finish()"""
    HAZE.update(col=col, near=near, far=far, most=most, power=power)
def finish():
    h = HAZE; g = bpy.data.node_groups.get('air')
    if not g:
        g = bpy.data.node_groups.new('air', 'ShaderNodeTree'); g.interface.new_socket('s', in_out='INPUT', socket_type='NodeSocketShader'); g.interface.new_socket('s', in_out='OUTPUT', socket_type='NodeSocketShader'); n = g.nodes; a = n.new('NodeGroupInput'); b = n.new('NodeGroupOutput'); d = n.new('ShaderNodeCameraData'); r = n.new('ShaderNodeMath'); r.operation = 'DIVIDE'; r.name = 'far'; e = n.new('ShaderNodeMath'); e.operation = 'EXPONENT'; m = n.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; m.inputs[1].default_value = -1; q = n.new('ShaderNodeMath'); q.operation = 'SUBTRACT'; q.inputs[0].default_value = 1; u = n.new('ShaderNodeMath'); u.operation = 'MULTIPLY'; u.name = 'most'; lp = n.new('ShaderNodeLightPath'); v = n.new('ShaderNodeMath'); v.operation = 'MULTIPLY'; em = n.new('ShaderNodeEmission'); em.name = 'col'; x = n.new('ShaderNodeMixShader'); l = g.links
        l.new(d.outputs['View Distance'], r.inputs[0]); l.new(r.outputs[0], m.inputs[0]); l.new(m.outputs[0], e.inputs[0]); l.new(e.outputs[0], q.inputs[1]); l.new(q.outputs[0], u.inputs[0]); l.new(u.outputs[0], v.inputs[0]); l.new(lp.outputs['Is Camera Ray'], v.inputs[1]); l.new(v.outputs[0], x.inputs[0]); l.new(a.outputs[0], x.inputs[1]); l.new(em.outputs[0], x.inputs[2]); l.new(x.outputs[0], b.inputs[0])
    g.nodes['far'].inputs[1].default_value = h['far']; g.nodes['most'].inputs[1].default_value = h['most']; g.nodes['col'].inputs[0].default_value = (*h['col'], 1); g.nodes['col'].inputs[1].default_value = h.get('power', 1.)
    for m in bpy.data.materials:
        if not m.node_tree or m.get('air') or m.get('noair'): continue
        o = m.node_tree.nodes.get('Material Output')
        if not o or not o.inputs[0].links: continue
        s = o.inputs[0].links[0].from_socket; k = m.node_tree.nodes.new('ShaderNodeGroup'); k.node_tree = g; m.node_tree.links.new(s, k.inputs[0]); m.node_tree.links.new(k.outputs[0], o.inputs[0]); m['air'] = 1
_t = {}
SPICE = dict(turmeric=(.52, .25, .02), sumac=(.24, .035, .03), cinnamon=(.23, .10, .04), pepper=(.045, .035, .03), cumin=(.27, .17, .07), saffron=(.42, .09, .015), salt=(.62, .57, .50), henna=(.17, .18, .05), resin=(.60, .43, .20), dates=(.10, .038, .018), figs=(.13, .06, .055), almonds=(.36, .20, .09), lentils=(.38, .15, .05), raisins=(.10, .03, .035))
def mat(n):
    if n in _t and _t[n].name in bpy.data.materials: return _t[n]
    x = Net(n, .9); B = x.p.inputs['Base Color']
    if n[:5] == 'house':
        tint = {'house': (.92, .74, .55), 'house2': (.80, .60, .42), 'house3': (1.0, .84, .66), 'house4': (.70, .54, .40)}[n]; a = x.mul(x.tex(f'{HERE}/../assets/plaster_stone_wall_01/diff.jpg', vec=pos(x, 1 / 3.1), box=True).outputs[0], tint); ha = x.tex(f'{HERE}/../assets/plaster_stone_wall_01/disp.jpg', True, pos(x, 1 / 3.1), True).outputs[0]
        b = x.mul(x.tex(f'{HERE}/../assets/rock_wall_10/diff.jpg', vec=pos(x, 1 / 2.4), box=True).outputs[0], tuple(min(1., v * 1.5) for v in tint)); hb = x.tex(f'{HERE}/../assets/rock_wall_10/disp.jpg', True, pos(x, 1 / 2.4), True).outputs[0]
        z = x.n('SeparateXYZ'); x.l(pos(x, 1.), z.inputs[0]); q = x.n('MapRange'); q.inputs['From Min'].default_value = 2.6; q.inputs['From Max'].default_value = -.2; q.inputs['To Max'].default_value = .62; x.l(z.outputs['Z'], q.inputs[0]); s = x.n('Math', operation='ADD'); x.l(q.outputs[0], s.inputs[0]); x.l(x.noise(pos(x, 1.), .55, 6), s.inputs[1]); k = x.ramp(s.outputs[0], [(.72, (0, 0, 0)), (.76, (1, 1, 1))])
        c = x.mul(a, b, k, 'MIX'); st = x.ramp(x.noise(pos(x, 1.), .35, 6), [(.3, (.72, .66, .60)), (.7, (1.12, 1.10, 1.06))]); c = x.mul(c, st); d = x.ramp(z.outputs['Z'], [(0, (.62, .52, .43)), (.5, (1, 1, 1))]); x.l(x.mul(c, d), B); h = x.n('Mix', data_type='FLOAT'); x.l(k, h.inputs[0]); x.l(ha, h.inputs[2]); x.l(hb, h.inputs[3]); x.l(x.bump(h.outputs[0], .05), x.p.inputs['Normal'])
    elif n == 'stones': x.l(x.mul(x.mul(x.tex(f'{HERE}/../assets/rock_wall_10/diff.jpg', vec=pos(x, 1 / 3.2), box=True).outputs[0], (1.5, 1.35, 1.2)), x.ramp(x.noise(pos(x, 1.), .5, 6), [(.3, (.75, .72, .70)), (.7, (1.1, 1.08, 1.05))])), B); x.l(x.bump(x.tex(f'{HERE}/../assets/rock_wall_10/disp.jpg', True, pos(x, 1 / 3.2), True).outputs[0], .14), x.p.inputs['Normal'])
    elif n == 'roof': x.l(x.mul(x.tex(f'{HERE}/../assets/brown_mud_dry/diff.jpg', vec=pos(x, .4), box=True).outputs[0], (1.25, 1.0, .78)), B)
    elif n == 'street':
        a = x.mul(x.tex(f'{HERE}/../assets/coast_sand_01/diff.jpg', vec=pos(x, 1 / 2.6)).outputs[0], (1.42, 1.08, .74)); b = x.mul(x.tex(f'{HERE}/../assets/brown_mud_dry/diff.jpg', vec=pos(x, 1 / 2.0)).outputs[0], (1.25, .92, .66)); k = x.ramp(x.noise(pos(x, 1.), .7, 7), [(.42, (0, 0, 0)), (.60, (1, 1, 1))]); c = x.mul(a, b, k, 'MIX'); c = x.mul(c, x.ramp(x.noise(pos(x, 1.), .16, 5), [(.3, (.78, .74, .70)), (.7, (1.08, 1.06, 1.03))])); x.l(c, B)
        h = x.n('Mix', data_type='FLOAT'); x.l(k, h.inputs[0]); x.l(x.tex(f'{HERE}/../assets/coast_sand_01/disp.jpg', True, pos(x, 1 / 2.6)).outputs[0], h.inputs[2]); x.l(x.tex(f'{HERE}/../assets/brown_mud_dry/disp.jpg', True, pos(x, 1 / 2.0)).outputs[0], h.inputs[3]); x.l(x.bump(h.outputs[0], .035), x.p.inputs['Normal'])
    elif n == 'palmwood': x.l(photo(x, 'weathered_brown_planks', 1.1, (.95, .72, .52), pos(x, .9), 1.) if False else x.mul(x.tex(f'{HERE}/../assets/weathered_brown_planks/diff.jpg', vec=pos(x, 1.3), box=True).outputs[0], (.80, .60, .42)), B); x.l(x.bump(x.tex(f'{HERE}/../assets/weathered_brown_planks/disp.jpg', True, pos(x, 1.3), True).outputs[0], .01), x.p.inputs['Normal'])
    elif n == 'pole': u = x.n('TexCoord'); mp = x.n('Mapping'); mp.inputs['Rotation'].default_value = (0, 0, math.pi / 2); mp.inputs['Scale'].default_value = (.35, .5, 1); x.l(u.outputs['UV'], mp.inputs[0]); q = x.tex(f'{HERE}/../assets/weathered_brown_planks/diff.jpg', vec=mp.outputs[0]).outputs[0]; x.l(x.mul(q, (.62, .46, .32)), B); x.l(x.bump(q, .012), x.p.inputs['Normal'])
    elif n == 'door': x.l(x.mul(x.tex(f'{HERE}/../assets/brown_planks_03/diff.jpg', vec=pos(x, 1.), box=True).outputs[0], (.62, .46, .34)), B); x.l(x.bump(x.tex(f'{HERE}/../assets/brown_planks_03/disp.jpg', True, pos(x, 1.), True).outputs[0], .012), x.p.inputs['Normal'])
    elif n == 'inside': B.default_value = (.012, .008, .005, 1)
    elif n == 'mat': u = x.n('TexCoord'); t = x.tex(f'{HERE}/../assets/hessian_230/diff.jpg', vec=u.outputs['UV']).outputs[0]; x.l(x.mul(t, (.95, .80, .56)), B); x.l(x.bump(t, .006), x.p.inputs['Normal'])
    elif n[:5] == 'spice':
        c = SPICE[n[6:]]; big = n[6:] in ('dates', 'figs', 'almonds', 'raisins', 'resin'); r = pos(x, 1.); v = x.n('TexVoronoi'); v.inputs['Scale'].default_value = {'dates': 34, 'figs': 26, 'almonds': 48, 'raisins': 70, 'resin': 60}.get(n[6:], 340); x.l(r, v.inputs['Vector']); w = x.ramp(v.outputs['Color'], [(.0, tuple(q * .62 for q in c)), (1, tuple(min(1, q * 1.35) for q in c))]); x.l(w, B); x.l(x.bump(v.outputs['Distance'], -.016 if big else -.003), x.p.inputs['Normal']); x.p.inputs['Roughness'].default_value = .38 if n[6:] in ('dates', 'raisins', 'figs') else .95
    elif n[:4] == 'dye-':  # a hanging cloth: dyed, light comes through it
        c = cast.DYES.get(n[4:]) or dict(silkred=(.33, .02, .035), silkblue=(.025, .075, .19), silkgold=(.56, .30, .035), silkgreen=(.03, .13, .07), silkwhite=(.70, .62, .50), silkplum=(.17, .03, .09), silkorange=(.50, .14, .02))[n[4:]]; silk = 'silk' in n; u = x.n('TexCoord'); t = x.tex(f'{HERE}/../assets/' + ('floral_jacquard/disp.jpg' if silk else 'rough_linen/diff.jpg'), True, u.outputs['UV']).outputs[0]; k = x.ramp(t, [(.3, tuple(v * .72 for v in c)), (.7, tuple(min(1, v * 1.25) for v in c))]); k = x.mul(k, x.ramp(x.noise(u.outputs['UV'], 1.3, 5), [(.3, (.82, .80, .78)), (.7, (1.08, 1.06, 1.04))])); x.l(k, B); x.p.inputs['Roughness'].default_value = .36 if silk else .9; x.p.inputs['Sheen Weight'].default_value = .5; x.l(x.bump(t, .002), x.p.inputs['Normal']); tr = x.n('BsdfTranslucent'); x.l(k, tr.inputs[0]); m = x.n('MixShader'); m.inputs[0].default_value = .42 if silk else .34; o = x.t.nodes['Material Output']; x.l(x.p.outputs[0], m.inputs[1]); x.l(tr.outputs[0], m.inputs[2]); x.l(m.outputs[0], o.inputs[0])
    elif n in ('hide', 'hide2', 'hide3'): x.l(photo(x, 'brown_leather', .8, {'hide': (1.0, .74, .50), 'hide2': (.62, .40, .28), 'hide3': (1.5, 1.25, .95)}[n], pos(x, 1.2)) if False else x.mul(x.tex(f'{HERE}/../assets/brown_leather/diff.jpg', vec=pos(x, 1.6), box=True).outputs[0], {'hide': (1.3, .9, .6), 'hide2': (.75, .5, .36), 'hide3': (2.2, 1.7, 1.25)}[n]), B); x.p.inputs['Roughness'].default_value = .55; x.l(x.bump(x.noise(pos(x, 1.), 14, 5), .012), x.p.inputs['Normal'])
    elif n == 'brass': B.default_value = (.60, .36, .12, 1); x.p.inputs['Metallic'].default_value = 1; x.l(x.ramp(x.noise(pos(x, 1.), 18, 6), [(.3, (.22, .22, .22)), (.7, (.52, .52, .52))]), x.p.inputs['Roughness'])
    elif n[:4] == 'mini': B.default_value = (*{'mini': (.62, .42, .26), 'miniroof': (.70, .52, .34), 'minidoor': (.12, .065, .035), 'ministone': (.20, .15, .115)}[n], 1); x.p.inputs['Roughness'].default_value = .95
    elif n == 'palmleaf': B.default_value = (.075, .12, .035, 1); x.p.inputs['Roughness'].default_value = .6
    elif n == 'coin': B.default_value = (.66, .42, .13, 1); x.p.inputs['Metallic'].default_value = 1; x.p.inputs['Roughness'].default_value = .36; x.l(x.bump(x.noise(pos(x, 1.), 420, 3), .0008), x.p.inputs['Normal'])
    elif n == 'silver': B.default_value = (.62, .58, .52, 1); x.p.inputs['Metallic'].default_value = 1; x.p.inputs['Roughness'].default_value = .34; x.l(x.bump(x.noise(pos(x, 1.), 420, 3), .0008), x.p.inputs['Normal'])
    elif n == 'bread': x.l(x.ramp(x.noise(pos(x, 1.), 16, 5), [(.35, (.46, .27, .11)), (.62, (.19, .08, .03))]), B); x.l(x.bump(x.noise(pos(x, 1.), 26, 3), .008), x.p.inputs['Normal'])
    elif n == 'hill':
        a = x.mul(x.tex(f'{HERE}/../assets/rock_boulder_dry/diff.jpg', vec=pos(x, 1 / 34.), box=True).outputs[0], (.80, .62, .50)); b = x.mul(x.tex(f'{HERE}/../assets/coast_sand_01/diff.jpg', vec=pos(x, 1 / 22.), box=True).outputs[0], (1.15, .88, .64)); nn = x.n('NewGeometry'); z = x.n('SeparateXYZ'); x.l(nn.outputs['Normal'], z.inputs[0]); k = x.ramp(z.outputs['Z'], [(.72, (0, 0, 0)), (.93, (1, 1, 1))]); x.l(x.mul(x.mul(a, b, k, 'MIX'), x.ramp(x.noise(pos(x, 1.), .02, 6), [(.3, (.70, .64, .60)), (.7, (1.1, 1.06, 1.0))])), B); x.l(x.bump(x.tex(f'{HERE}/../assets/rock_boulder_dry/disp.jpg', True, pos(x, 1 / 34.), True).outputs[0], .9), x.p.inputs['Normal'])
    else: _t.pop(n, None); bpy.data.materials.remove(x.m); return cast.material(n)
    _t[n] = x.m; return x.m
def put(parts, name='o', loc=(0, 0, 0), rot=0., smooth=True, coll=None):
    """parts -> one object"""
    v, F, U, M, names = join(parts); me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); fl = np.concatenate(F).astype(np.int32); fn = np.array([len(f) for f in F]); me.loops.add(len(fl)); me.loops.foreach_set('vertex_index', fl); me.polygons.add(len(fn)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(fn)[:-1]]).astype(np.int32)); 
    for n in names: me.materials.append(mat(n))
    me.polygons.foreach_set('material_index', M.astype(np.int32)); u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', U); a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', v.reshape(-1).astype(np.float32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.full(len(fn), smooth)); o = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(o); o.location = loc; o.rotation_euler.z = rot; return o
def moved(parts, at=(0, 0, 0), deg=0., k=1.): c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); return [(np.asarray(v) * k @ R.T + np.array(at, float), f, u, m) for v, f, u, m in parts]
def box(c, s, m, seed=0, worn=.0):
    """a plank or beam, its edges a little soft"""
    x, y, z = np.array(s) / 2; b = min(x, y, z) * .18; L = []
    prof = [(-x + b, -y), (x - b, -y), (x, -y + b), (x, y - b), (x - b, y), (-x + b, y), (-x, y - b), (-x, -y + b)]; q = np.array(prof); rows = [np.c_[q * (1 - b / max(x, y)), np.full(8, -z)], np.c_[q, np.full(8, -z + b)], np.c_[q, np.full(8, z - b)], np.c_[q * (1 - b / max(x, y)), np.full(8, z)]]; P = np.array(rows) + np.array(c); v, f, u, mm = grid(P, m, True, (1, 1)); f = f + [tuple(range(24, 32)), tuple(range(7, -1, -1))]; u = u + [(0, 0)] * 16; return v, f, u, m
def wall(p0, p1, z0, z1, m, holes=(), seed=0, deep=.38, bulge=.05, res=.16, crown=.10):
    """an earthen wall seen from its right side going p0 to p1: uneven, soft at the top, with real openings. holes: (from, to, sill, head) along the wall"""
    p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = np.array([d[1], -d[0]]); xs = {0., L}; zs = {z0, z1}
    for a, b, s, h in holes: xs |= {a, b}; zs |= {max(s, z0), h}
    fill = lambda S: np.array(sorted({round(v, 4) for a, b in zip(sorted(S)[:-1], sorted(S)[1:]) for v in np.linspace(a, b, max(2, int((b - a) / res) + 1))})); X, Z = fill(xs), fill(zs); XX, ZZ = np.meshgrid(X, Z); off = bulge * nz(XX * 1.1 + seed * 3, ZZ * 1.1, seed) + .012 * nz(XX * 7, ZZ * 7, seed + 1); top = np.clip((ZZ - (z1 - .35)) / .35, 0, 1); off = off - .10 * top ** 3; zz = ZZ + top * crown * nz(XX * .9, 0 * ZZ, seed + 2, 3)
    P = np.stack([p0[0] + d[0] * XX + n[0] * off, p0[1] + d[1] * XX + n[1] * off, zz], -1); h, w = XX.shape; i = np.arange(h * w).reshape(h, w); cx, cz = (X[1:] + X[:-1]) / 2, (Z[1:] + Z[:-1]) / 2; open_ = np.zeros((h - 1, w - 1), bool)
    for a, b, s, t in holes: open_ |= ((cx > a) & (cx < b))[None] & ((cz > s) & (cz < t))[:, None]
    F = [(i[r, c], i[r, c + 1], i[r + 1, c + 1], i[r + 1, c]) for r in range(h - 1) for c in range(w - 1) if not open_[r, c]]; out = [(P.reshape(-1, 3), F, [(0, 0), (1, 0), (1, 1), (0, 1)] * len(F), m)]
    # the thickness on top and in the openings
    T = np.stack([P[-1], P[-1] - np.array([*(n * deep * .5), -.03]), P[-1] - np.array([*(n * deep), .05])]); out.append(grid(T, m)); I = np.array([*n, 0]) * deep
    for a, b, s, t in holes:
        at = lambda x, z: np.array([p0[0] + d[0] * x, p0[1] + d[1] * x, z]) + np.array([*n, 0]) * (bulge * float(nz(np.array(x * 1.1 + seed * 3), np.array(z * 1.1), seed)) + .012 * float(nz(np.array(x * 7), np.array(z * 7), seed + 1)))
        ring = [at(a, max(s, z0)), at(a, t), at(b, t), at(b, max(s, z0))]; out.append(grid(np.array([[p - I * k for p in ring + ring[:1]] for k in (0, .5, 1)]), m)); c = np.array([p - I * .98 for p in ring]); out.append((c, [(0, 1, 2, 3)], [(0, 0)] * 4, 'inside'))
    return out
def door(p0, d, a, b, h, seed=0, ajar=0.):
    """a wooden door of planks set back in its opening, with frame, bars and a wooden bolt"""
    g = np.random.default_rng(seed); w = b - a; n = np.array([d[1], -d[0]]); parts = []; k = max(3, round(w / .2)); q = w / k
    for i in range(k): parts.append(box((a + q * (i + .5), 0, h / 2), (q - .012, .045, h - .02 - g.uniform(0, .03)), 'door'))
    for z in (.35, h * .55, h - .3): parts.append(box((a + w / 2, -.045, z), (w - .06, .04, .11), 'door'))
    parts += [box((a - .05, -.03, h / 2), (.11, .12, h + .1), 'door'), box((b + .05, -.03, h / 2), (.11, .12, h + .1), 'door'), box((a + w / 2, -.03, h + .06), (w + .5, .16, .14), 'palmwood'), box((a + w * .75, -.09, h * .47), (.30, .05, .06), 'palmwood')]
    out = []
    for v, f, u, m in parts: x = v[:, 0]; y = -v[:, 1] - .17; out.append((np.stack([p0[0] + d[0] * x + n[0] * y, p0[1] + d[1] * x + n[1] * y, v[:, 2]], 1), f, u, m))
    return out
def house(x0, y0, x1, y1, h, seed=0, front='', m=None, bare=False):
    """a house of stone and clay with a flat roof: walls all round, beams that stick out, small high windows. front: which sides get a door: s n w e"""
    g = np.random.default_rng(seed + 100); m = m or ['house', 'house2', 'house3', 'house4'][g.integers(4)]; out = []; C = dict(s=((x0, y0), (x1, y0)), e=((x1, y0), (x1, y1)), n=((x1, y1), (x0, y1)), w=((x0, y1), (x0, y0)))
    for k, (a, b) in C.items():
        L = math.hypot(b[0] - a[0], b[1] - a[1]); d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); H = []; dw = None
        if k in front: c = L * g.uniform(.3, .7); dw = (c - .52, c + .52, 1.95); H.append((dw[0], dw[1], -1, dw[2]))
        if not bare:
            for j in range(int(L / 1.7)):
                c = 1.0 + j * 1.7 + g.uniform(-.3, .3)
                for z in ([h - 1.25] if h < 4 else [h - 1.35, 2.35]):
                    if c < L - .7 and g.random() < .62 and not (dw and abs(c - (dw[0] + .52)) < 1.0 and z < 2.6): w = g.choice([.17, .22, .28]); H.append((c - w, c + w, z, z + g.choice([.42, .55])))
        out += wall(a, b, -.25, h, m, H, seed * 7 + ord(k), res=.16 if not bare else .5); n = np.array([d[1], -d[0]])
        if dw: out += door(a, d, dw[0], dw[1], dw[2], seed)
        for w0, w1, s, t in H[1 if dw else 0:]:  # two wooden bars and a lintel
            for u in ((w0 * 2 + w1) / 3, (w0 + w1 * 2) / 3): p = np.array(a) + np.array(d) * u - n * .10; out.append(tube([(*p, s), (*p, (s + t) / 2), (*p, t)], .016, 'palmwood', 6))
            p = np.array(a) + np.array(d) * (w0 + w1) / 2 - n * .02; ang = math.degrees(math.atan2(d[1], d[0])); out += moved([box((0, 0, 0), (w1 - w0 + .3, .14, .09), 'palmwood')], (*p, t + .03), ang)
        if k in 'swe' and g.random() < .85:
            for c in np.arange(.5, L - .3, .62): p = np.array(a) + np.array(d) * (c + g.uniform(-.06, .06)); e = p + n * g.uniform(.18, .42); out.append(tube([(*(p - n * .2), h - .52), (*e, h - .53 + g.uniform(-.02, .02))], g.uniform(.045, .062), 'palmwood', 9)); out.append(cap(np.array([*e, h - .53]), .05, 'palmwood', (*n, 0), 9))
    X, Y = np.meshgrid(np.linspace(x0 + .1, x1 - .1, 12), np.linspace(y0 + .1, y1 - .1, 12)); out.append(grid(np.stack([X, Y, h - .42 + .03 * nz(X, Y, seed)], -1), 'roof')); return out
def heap(c, r, h, m, seed=0):
    k = np.linspace(0, 1, 16); w = np.linspace(0, 2 * math.pi, 40, endpoint=False); R = k[:, None] * r * (1 + .05 * np.sin(w * 3 + seed) + .03 * np.sin(w * 7 + seed * 2)); X, Y = R * np.cos(w), R * np.sin(w); Z = h * (1 - k[:, None] ** 1.25) * (1 + .05 * np.sin(w * 2 + seed)) + .012 * nz(X * 22 / max(r, .1) * .3, Y * 22 / max(r, .1) * .3, seed) * (1 - k[:, None] * .5); return grid(np.stack([X, Y, Z], -1) + np.array(c), m, True, (4, 2))
def basket(c, r, h, fill=None, seed=0, m='basket', top=.55):
    w = np.linspace(0, 2 * math.pi, 40, endpoint=False); q = np.linspace(0, 1, 12); R = r * (.74 + .26 * q ** .7); P = lambda R: np.stack([R[:, None] * np.cos(w), R[:, None] * np.sin(w), np.repeat(q[:, None] * h, 40, 1)], -1) + np.array(c); out = [grid(P(R), m, True, (16 * r / .3, h / .3 * 5)), grid(P(R - .015)[::-1], m, True, (16, 5)), tube(P(R)[-1], .017 * r / .3 + .004, 'rope', 7, closed=True, uv=(1, 40))]
    if fill: out.append(heap(np.array(c) + [0, 0, h * .80], r * .96, r * top, fill, seed))
    return out
def openbag(c, r, h, fill, seed=0, m='hessian'):
    """a sack standing open with its rim rolled down"""
    w = np.linspace(0, 2 * math.pi, 44, endpoint=False); q = np.linspace(0, 1, 16); f = 1 + .05 * np.sin(w * 5 + seed) + .03 * np.sin(w * 9 + seed * 2); R = r * (1.0 + .16 * np.sin(q * 2.6)) ; P = np.stack([R[:, None] * f * np.cos(w), R[:, None] * f * np.sin(w), np.repeat(q[:, None] * h, 44, 1) + .012 * np.sin(w * 4 + seed) * q[:, None]], -1) + np.array(c); rim = P[-1]; return [grid(P, m, True, (4, 2)), tube(rim, .032, m, 9, closed=True, uv=(1, 12)), heap(np.array(c) + [0, 0, h * .93], r * 1.04, r * .62, fill, seed)]
def jar(c, h, m='clay', seed=0, kind=0):
    q = np.linspace(0, 1, 34); w = np.linspace(0, 2 * math.pi, 36, endpoint=False)
    K = [[(0, .12), (.03, .14), (.28, .27), (.55, .335), (.75, .27), (.86, .12), (.93, .10), (1, .15)], [(0, .16), (.05, .18), (.35, .36), (.6, .38), (.8, .24), (.88, .16), (1, .20)], [(0, .06), (.2, .16), (.5, .25), (.72, .22), (.84, .09), (.95, .08), (1, .11)]][kind]; R = np.interp(q, *zip(*K)) * h; k = np.ones(5) / 5; R = np.convolve(np.pad(R, 2, 'edge'), k, 'valid'); a, b = np.cos(w), np.sin(w); P = np.stack([R[:, None] * a, R[:, None] * b, np.repeat(q[:, None] * h, 36, 1)], -1); out = [grid(P + np.array(c), m, True, (3, 2)), grid((P[-8:] * [.9, .9, 1])[::-1] + np.array(c), 'inside' if False else m, True, (3, 1))]
    if kind != 1:
        for s in (-1, 1): z = np.array([.93, .97, .90, .78, .70]) * h; x = np.array([.10, .17, .235, .25, .24]) * h if kind == 0 else np.array([.08, .14, .19, .20, .19]) * h; out.append(tube(np.stack([s * x, 0 * x, z], 1) + np.array(c), .014 * h / .6, m, 8))
    return out
def table(c, w, d, h, deg=0, seed=0):
    g = np.random.default_rng(seed); p = []; k = round(d / .17)
    for i in range(k): p.append(box((0, -d / 2 + d / k * (i + .5), h), (w + g.uniform(-.06, .06), d / k - .012, .035), 'palmwood'))
    for x in (-w / 2 + .12, w / 2 - .12):
        for y in (-d / 2 + .1, d / 2 - .1): p.append(tube([(x, y, 0), (x + g.uniform(-.03, .03), y, h)], .035, 'palmwood', 8))
        p.append(box((x, 0, h - .10), (.06, d - .1, .06), 'palmwood'))
    return moved(p, c, deg)
class Winds:
    """cloths that move: add(function of time -> points of a grid)"""
    def __init__(s): s.L = []
    def add(s, fn, m, uv=(1, 1), thick=False):
        P = np.asarray(fn(0.)); o = put([grid(P, m, False, uv)], 'cloth'); 
        q = o.modifiers.new('s', 'SUBSURF'); q.render_levels = 1; q.levels = 0; q.use_limit_surface = False; q.quality = 1; s.L.append((o, fn)); return o
    def set(s, t):
        for o, fn in s.L:
            if not o.hide_render: o.data.vertices.foreach_set('co', np.asarray(fn(t)).reshape(-1).astype(np.float32)); o.data.update()
def awning(a, b, c, d, sag=.35, n=26, m=26, seed=0, amp=1.):
    """a cloth tied at four corners: a b along the front, d c along the back; it breathes in the wind"""
    a, b, c, d = (np.array(p, float) for p in (a, b, c, d)); U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m)); B = ((1 - U) * (1 - V))[..., None] * a + (U * (1 - V))[..., None] * b + (U * V)[..., None] * c + ((1 - U) * V)[..., None] * d; s = (4 * U * (1 - U) * .75 + 4 * V * (1 - V) * .75); e = np.minimum(1, 6 * np.minimum(np.minimum(U, 1 - U) + np.minimum(V, 1 - V), 1)); g = np.random.default_rng(seed); p = g.uniform(0, 7, 6)
    for k in range(1): B[..., 2] -= sag * s * .6
    ex, ey = (b - a), (d - a); E = 4 * V * (1 - V); G = 4 * U * (1 - U); B += (G * np.where(V < .5, 1, -1) * (1 - np.minimum(1, 4 * np.minimum(V, 1 - V))) * .06)[..., None] * ey + (E * np.where(U < .5, 1, -1) * (1 - np.minimum(1, 4 * np.minimum(U, 1 - U))) * .06)[..., None] * ex
    def f(t):
        P = B.copy(); w = t * 2.0; P[..., 2] += e * amp * (.055 * np.sin(5.2 * U + 2.2 * V - 1.9 * w + p[0]) + .035 * np.sin(3.1 * V * 2 - 2.6 * w + p[1] + 2 * U) + .016 * np.sin(17 * U - 4.1 * w + p[2]) + .05 * np.sin(1.3 * w + p[3]) * s); return P
    return f
def hanging(x0, y0, x1, y1, z, h, folds=5, depth=.06, seed=0, amp=1., n=60, m=40, slack=.05):
    """a cloth hung over a line, in folds, moving more the lower it is"""
    U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m)); d = np.array([x1 - x0, y1 - y0]); L = np.linalg.norm(d); d = d / L; nn = np.array([d[1], -d[0]]); g = np.random.default_rng(seed); p = g.uniform(0, 7, 6); hh = h * (1 + .03 * np.sin(U * 9 + p[4]))
    def f(t):
        w = t * 1.7; q = V ** 1.4; o = depth * (.5 + .5 * V) * np.sin(2 * math.pi * folds * U + p[0] + .7 * np.sin(3 * V + p[1])) + .4 * depth * np.sin(2 * math.pi * folds * 2.3 * U + p[2]); o = o + amp * q * h * (.075 * np.sin(1.1 * w + p[3] + 1.6 * U) + .045 * np.sin(2.7 * w - 4.5 * V + p[4] + 3 * U) + .02 * np.sin(5.1 * w - 9 * V + 7 * U)); s = .02 * amp * q * np.sin(1.9 * w + p[5]); u = U * L; return np.stack([x0 + d[0] * (u + s) + nn[0] * o, y0 + d[1] * (u + s) + nn[1] * o, z - slack * 4 * U * (1 - U) - V * hh + .12 * h * amp * q * np.abs(np.sin(.55 * w + p[3])) * .3], -1)
    return f
def smoke(K_none, at, h=6., r=.5, dens=.5, col=(.8, .72, .64), seed=0, n=6):
    """rising smoke: a few soft see-through cards that drift; returns a function of time"""
    out = []
    m = bpy.data.materials.new('smoke'); m.use_nodes = True; m['noair'] = 1; t = m.node_tree; N = lambda ty: t.nodes.new('ShaderNode' + ty); l = t.links.new; tc = N('TexCoord'); mp = N('Mapping'); mp.name = 'mv'; l(tc.outputs['UV'], mp.inputs[0]); mp.inputs['Scale'].default_value = (2.2, 3.4, 1); no = N('TexNoise'); no.noise_dimensions = '4D'; no.name = 'no'; no.inputs['Scale'].default_value = 1.; no.inputs['Detail'].default_value = 5; no.inputs['Distortion'].default_value = .8; l(mp.outputs[0], no.inputs['Vector']); r1 = N('MapRange'); r1.inputs['From Min'].default_value = .42; r1.inputs['From Max'].default_value = .78; l(no.outputs[0], r1.inputs[0]); sp = N('SeparateXYZ'); l(tc.outputs['UV'], sp.inputs[0])
    def math_(op, a, b): x = N('Math'); x.operation = op; [l(v, x.inputs[i]) if hasattr(v, 'node') else setattr(x.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]; return x.outputs[0]
    e = math_('MULTIPLY', math_('MULTIPLY', sp.outputs[0], math_('SUBTRACT', 1., sp.outputs[0])), 4.); v = math_('MULTIPLY', math_('POWER', math_('SUBTRACT', 1., sp.outputs[1]), 1.3), math_('MINIMUM', math_('MULTIPLY', sp.outputs[1], 9.), 1.)); a = math_('MULTIPLY', math_('MULTIPLY', math_('POWER', e, 1.6), v), math_('MULTIPLY', r1.outputs[0], dens)); tr = N('BsdfTransparent'); em = N('Emission'); em.inputs[0].default_value = (*col, 1); mx = N('MixShader'); l(a, mx.inputs[0]); l(tr.outputs[0], mx.inputs[1]); l(em.outputs[0], mx.inputs[2]); l(mx.outputs[0], t.nodes['Material Output'].inputs[0])
    k = np.linspace(0, 1, 12)[:, None]; u = np.linspace(-1, 1, 7)[None]; o = None; W = r * (.25 + 1.7 * k ** .8); P = np.stack(np.broadcast_arrays(W * u + .55 * h * .35 * k ** 1.5, 0 * u * k, k * h), -1); parts = [grid(P, 'smk', False, (1, 1))]; _t['smk'] = m; o = put(parts, 'smoke', at); o.visible_shadow = False; _t.pop('smk')
    def f(t, cam=None):
        mp.inputs['Location'].default_value = (seed * 3.1, -t * .55 / h * 3.4 * 1.4, 0); no.inputs['W'].default_value = seed + t * .12
        if cam is not None: o.rotation_euler.z = math.atan2(cam[1] - at[1], cam[0] - at[0]) + math.pi / 2
    return f, o
