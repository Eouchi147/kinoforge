"""The people and animals of the living scenes, ready to walk: C = Cast(K); a = C.add('camel', 'walk', parts=('silk', 'halter'), at=..., go=...); C.set(t) moves everybody.
   Those who walk in step share one mesh, so a caravan of hundreds costs little. Everybody faces -y at rest; face = degrees turned to the left from there."""
import math, os
import numpy as np
import bpy
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = HERE + '/tex/'; FPS = 24
DYES = dict(linen=(.56, .47, .34), wool=(.42, .33, .22), cream=(.66, .57, .43), brown=(.16, .09, .05), dark=(.055, .04, .034), madder=(.20, .055, .038), indigo=(.05, .066, .105), saffron=(.40, .245, .085), olive=(.16, .15, .07), rust=(.26, .12, .058), sand=(.48, .36, .23), grey=(.22, .19, .165), plum=(.15, .05, .07), teal=(.06, .095, .088))
def img(f, data=False):
    i = bpy.data.images.load(f, check_existing=True)
    if data: i.colorspace_settings.name = 'Non-Color'
    return i
class Net:
    """a material, written shortly"""
    def __init__(s, name, rough=.8):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.p = s.t.nodes['Principled BSDF']; s.p.inputs['Roughness'].default_value = rough; s.p.inputs['Specular IOR Level'].default_value = .25
    def n(s, ty, **k):
        x = s.t.nodes.new('ShaderNode' + ty)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def l(s, a, b): s.t.links.new(a, b); return b.node
    def tex(s, f, data=False, vec=None, box=False):
        x = s.n('TexImage'); x.image = img(f, data)
        if box: x.projection = 'BOX'; x.projection_blend = .25
        if vec: s.l(vec, x.inputs[0])
        return x
    def mul(s, a, b, fac=1., mode='MULTIPLY'):
        x = s.n('Mix', data_type='RGBA', blend_type=mode); x.inputs[0].default_value = fac if not hasattr(fac, 'node') else 0
        if hasattr(fac, 'node'): s.l(fac, x.inputs[0])
        for q, i in ((a, 6), (b, 7)):
            if hasattr(q, 'node'): s.l(q, x.inputs[i])
            else: x.inputs[i].default_value = (*q[:3], 1)
        return x.outputs[2]
    def own(s, name): x = s.n('Attribute', attribute_type='OBJECT', attribute_name=name); return x
    def rest(s, scale=1.):
        x = s.n('Attribute', attribute_name='rest'); m = s.n('Mapping'); m.inputs['Scale'].default_value = (scale,) * 3 if not isinstance(scale, tuple) else scale; s.l(x.outputs['Vector'], m.inputs[0]); return m.outputs[0]
    def bump(s, h, d, k=1., nor=None):
        b = s.n('Bump'); b.inputs['Distance'].default_value = d; b.inputs['Strength'].default_value = k; s.l(h, b.inputs['Height'])
        if nor: s.l(nor, b.inputs['Normal'])
        return b.outputs[0]
    def noise(s, vec, scale, detail=5): x = s.n('TexNoise'); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = detail; s.l(vec, x.inputs['Vector']); return x.outputs[0]
    def ramp(s, v, stops):
        x = s.n('ValToRGB'); e = x.color_ramp.elements
        for i, (p, c) in enumerate(stops):
            q = e[i] if i < 2 else e.new(p); q.position = p; q.color = (*c, 1) if len(c) == 3 else c
        s.l(v, x.inputs[0]); return x.outputs[0]
    def dusty(s, col, most=.38, high=.50):
        """dust from the road on the hem and the feet"""
        z = s.n('SeparateXYZ'); s.l(s.rest(), z.inputs[0]); r = s.n('MapRange'); r.inputs['From Min'].default_value = high; r.inputs['From Max'].default_value = .02; r.inputs['To Max'].default_value = most; s.l(z.outputs['Z'], r.inputs[0]); q = s.n('Math', operation='MULTIPLY'); s.l(r.outputs[0], q.inputs[0]); s.l(s.noise(s.rest(), 7), q.inputs[1]); w = s.n('Math', operation='MULTIPLY'); s.l(q.outputs[0], w.inputs[0]); w.inputs[1].default_value = 1.7; return s.mul(col, (.44, .31, .19), w.outputs[0], 'MIX')
def fabric(x, dye, base=None, stripes=True, weave=900.):
    """cloth dyed in the colour the wearer owns, woven, with stripes when the colour's fourth number says so"""
    a = x.own(dye); c = a.outputs['Color']; r = x.rest()
    if stripes:
        sx = x.n('SeparateXYZ'); x.l(r, sx.inputs[0]); an = x.n('Math', operation='ARCTAN2'); x.l(sx.outputs[0], an.inputs[0]); x.l(sx.outputs[1], an.inputs[1]); cv = x.n('CombineXYZ'); x.l(an.outputs[0], cv.inputs[0]); w = x.n('TexWave', bands_direction='X'); w.inputs['Scale'].default_value = 1.3; w.inputs['Distortion'].default_value = 0; x.l(cv.outputs[0], w.inputs[0]); st = x.ramp(w.outputs[0], [(0, (0, 0, 0)), (.62, (0, 0, 0)), (.66, (1, 1, 1)), (.80, (1, 1, 1)), (.84, (.35, .35, .35)), (1, (.35, .35, .35))]); f = x.n('Math', operation='MULTIPLY'); x.l(st, f.inputs[0]); o = x.own(dye + 's'); x.l(o.outputs['Fac'], f.inputs[1]); dk = x.mul(c, (.22, .16, .13)); c = x.mul(c, dk, f.outputs[0], 'MIX')
    n = x.ramp(x.noise(r, 5.5), [(.25, (.78, .76, .72)), (.75, (1.1, 1.08, 1.04))]); c = x.mul(c, n)
    if base: c = x.mul(c, base); g = x.n('Gamma'); c = x.mul(c, (1.75, 1.75, 1.75))
    x.p.inputs['Sheen Weight'].default_value = .25; x.p.inputs['Sheen Roughness'].default_value = .5; return c
def weave(x, nor=None, k=.35, scale=(420., 420., 420.)):
    w = x.n('TexWave', bands_direction='DIAGONAL'); w.inputs['Scale'].default_value = 1.; w.inputs['Distortion'].default_value = 1.; x.l(x.rest(scale), w.inputs[0]); return x.bump(w.outputs[0], .0006, k, nor)
def photo(x, name, size, tint=(1, 1, 1), vec=None, bump=1.):
    A = f'{HERE}/../assets/{name}/'; v = vec or x.rest(1 / size); box = vec is None; c = x.mul(x.tex(A + 'diff.jpg', vec=v, box=box).outputs[0], tint)
    if os.path.exists(A + 'disp.jpg'): x.l(x.bump(x.tex(A + 'disp.jpg', True, v, box).outputs[0], size * .012 * bump), x.p.inputs['Normal'])
    return c
_m = {}
def material(n):
    if n in _m and _m[n].name in bpy.data.materials: return _m[n]
    x = Net(n)
    def nm(f, k=1.): q = x.n('NormalMap'); q.inputs[0].default_value = k; x.l(x.tex(TEX + f, True).outputs[0], q.inputs[1]); return q.outputs[0]
    if n[:4] == 'now-':
        c = x.tex(TEX + n + '.jpg').outputs[0]
        if 'head' not in n: c = x.mul(c, x.own('coat').outputs['Color'])
        if 'body' in n:  # in the mosque nobody wears shoes: 'socks' colours the feet
            z = x.n('SeparateXYZ'); x.l(x.rest(), z.inputs[0]); k = x.n('MapRange'); k.inputs['From Min'].default_value = .125; k.inputs['From Max'].default_value = .115; x.l(z.outputs['Z'], k.inputs[0]); o = x.own('socks'); q = x.n('Math', operation='MULTIPLY'); x.l(k.outputs[0], q.inputs[0]); x.l(o.outputs['Alpha'], q.inputs[1]); c = x.mul(c, o.outputs['Color'], q.outputs[0], 'MIX')
        x.l(c, x.p.inputs['Base Color']); x.l(nm(n + '-n.jpg', 1.1), x.p.inputs['Normal'])
    elif n in ('m250_body', 'm204_body', 'f201_body'):
        f = {'m250_body': 'man', 'm204_body': 'elder', 'f201_body': 'woman'}[n]; t = x.tex(TEX + f + '.jpg').outputs[0]; k = x.tex(TEX + f + '-mask.jpg', True).outputs[0]; c = x.dusty(x.mul(x.mul(t, (.62, .5, .42)), fabric(x, 'robe', t), k, 'MIX')); x.l(c, x.p.inputs['Base Color']); x.l(weave(x, nm(f + '-n.jpg', 1.2)), x.p.inputs['Normal'])
    elif n == 'm250_keffiyeh': x.l(fabric(x, 'head', x.tex(TEX + 'kerchief.jpg').outputs[0], False), x.p.inputs['Base Color']); x.l(weave(x, nm('kerchief-n.jpg', 1.2)), x.p.inputs['Normal'])
    elif n in ('m250_head', 'm204_head', 'f201_head'): x.l(x.mul(x.tex(TEX + {'m250_head': 'face-man', 'm204_head': 'face-elder', 'f201_head': 'face-woman'}[n] + '.jpg').outputs[0], (.62, .5, .42)), x.p.inputs['Base Color']); x.p.inputs['Roughness'].default_value = .55
    elif n == 'f201_opacity': x.p.inputs['Alpha'].default_value = 0
    elif n in ('turban', 'band', 'veil', 'cloak'):
        d = {'turban': 'head', 'band': 'band', 'veil': 'head', 'cloak': 'mantle'}[n]; c = fabric(x, d, None, n == 'cloak'); r = x.rest(); nz = x.noise(x.rest((55., 55., 190.)) if n != 'cloak' else r, 1. if n != 'cloak' else 26., 4)
        if n == 'cloak': c = x.dusty(c, .5, .75)
        x.l(c, x.p.inputs['Base Color']); x.l(weave(x, x.bump(nz, .007 if n != 'cloak' else .004), .15), x.p.inputs['Normal'])
        if n == 'cloak': x.p.inputs['Transmission Weight'].default_value = 0
    elif n in ('camel', 'goat', 'goat2', 'sheep', 'donkey', 'horse', 'horse2', 'hen'):
        t = x.tex(TEX + n + '.jpg').outputs[0]; c = x.mul(t, x.own('fur').outputs['Color']); c = x.mul(c, (.92, .96, .72)) if n == 'donkey' else c; x.l(c, x.p.inputs['Base Color']); x.p.inputs['Roughness'].default_value = .85; x.p.inputs['Sheen Weight'].default_value = .35; x.p.inputs['Sheen Tint'].default_value = (1, .8, .6, 1)
        q = TEX + n + '-n.jpg'; h = nm(n + '-n.jpg', 1.3) if os.path.exists(q) else x.bump(x.tex(TEX + n + '-b.jpg', True).outputs[0], .006); f = x.noise(x.rest((260., 70., 70.)), 1., 3); x.l(x.bump(f, .004, .7, h), x.p.inputs['Normal'])
    elif n in ('mane', 'mane2'):  # strands of hair: each its own tone, paler towards the tips
        u = x.n('TexCoord'); z = x.n('SeparateXYZ'); x.l(u.outputs['UV'], z.inputs[0]); q = x.n('TexWhiteNoise', noise_dimensions='1D'); m = x.n('Math', operation='SNAP'); m.inputs[1].default_value = .01; x.l(z.outputs[0], m.inputs[0]); x.l(m.outputs[0], q.inputs[1] if 'W' not in q.inputs else q.inputs['W']); A, B, C = ((.010, .008, .009), (.026, .020, .019), (.050, .036, .030)) if n == 'mane' else ((.27, .165, .075), (.46, .31, .165), (.62, .46, .28))
        c = x.mul(x.mul(x.ramp(q.outputs[0], [(.1, A), (.6, B), (.95, C)]), x.ramp(z.outputs[1], [(0., (.62, .60, .58)), (.45, (1., 1., 1.)), (1., (1.12, 1.10, 1.06))])), x.own('fur').outputs['Color']); x.l(c, x.p.inputs['Base Color']); x.p.inputs['Roughness'].default_value = .46; x.p.inputs['Specular IOR Level'].default_value = .45; x.p.inputs['Sheen Weight'].default_value = .25
    elif n == 'sparrow': t = x.tex(TEX + 'sparrow.png'); x.l(t.outputs[0], x.p.inputs['Base Color']); x.l(t.outputs[1], x.p.inputs['Alpha'])
    elif n in ('blanket', 'rug', 'rug2'): f = {'blanket': 'rug-red', 'rug': 'rug-brown', 'rug2': 'rug-blue'}[n]; u = x.n('TexCoord'); t = x.tex(TEX + f + '.jpg', vec=u.outputs['UV']).outputs[0]; x.l(x.dusty(t, 0.), x.p.inputs['Base Color']); x.l(x.bump(t, .004), x.p.inputs['Normal']); x.p.inputs['Sheen Weight'].default_value = .3
    elif n[:4] == 'silk':
        c = {'silkroll': (.30, .018, .035), 'silkroll2': (.02, .07, .16), 'silkroll3': (.52, .27, .035)}[n]; t = x.tex(f'{HERE}/../assets/floral_jacquard/disp.jpg', True, x.rest(4.), True).outputs[0]; r = x.ramp(t, [(.35, tuple(v * .75 for v in c)), (.65, tuple(min(1, v * 1.5) for v in c))]); x.l(r, x.p.inputs['Base Color']); x.p.inputs['Roughness'].default_value = .33; x.p.inputs['Sheen Weight'].default_value = .6; x.p.inputs['Specular IOR Level'].default_value = .6; x.l(x.bump(x.noise(x.rest((8., 60., 60.)), 1.), .006), x.p.inputs['Normal'])
    elif n == 'rollend': w = x.n('TexWave', wave_type='RINGS', rings_direction='SPHERICAL'); u = x.n('TexCoord'); m = x.n('Mapping'); m.inputs['Location'].default_value = (-.5, -.5, 0); x.l(u.outputs['UV'], m.inputs[0]); x.l(m.outputs[0], w.inputs[0]); w.inputs['Scale'].default_value = 9; x.l(x.ramp(w.outputs[0], [(.3, (.12, .06, .04)), (.7, (.50, .36, .22))]), x.p.inputs['Base Color'])
    elif n in ('hessian', 'hessian2'): x.l(photo(x, 'hessian_230', .45, (.95, .80, .60) if n == 'hessian' else (.72, .58, .42), bump=2.), x.p.inputs['Base Color'])
    elif n == 'leather': x.l(photo(x, 'brown_leather', .5, (.8, .7, .6)), x.p.inputs['Base Color']); x.p.inputs['Roughness'].default_value = .5
    elif n == 'iron': x.p.inputs['Base Color'].default_value = (.32, .31, .30, 1); x.p.inputs['Metallic'].default_value = 1; x.p.inputs['Roughness'].default_value = .42
    elif n == 'wood': x.l(photo(x, 'brown_planks_03', .8, (.7, .6, .5)), x.p.inputs['Base Color'])
    elif n == 'clay': x.l(photo(x, 'clay_plaster', .7, (.75, .42, .26), bump=.4), x.p.inputs['Base Color'])
    elif n == 'basket':
        u = x.n('TexCoord'); w = x.n('TexBrick'); w.inputs['Scale'].default_value = 1.; w.inputs['Mortar Size'].default_value = .035; w.inputs['Brick Width'].default_value = .09; w.inputs['Row Height'].default_value = .12; w.inputs['Color1'].default_value = (.36, .22, .10, 1); w.inputs['Color2'].default_value = (.24, .14, .06, 1); w.inputs['Mortar'].default_value = (.05, .028, .012, 1); x.l(u.outputs['UV'], w.inputs[0]); x.l(w.outputs[0], x.p.inputs['Base Color']); x.l(x.bump(w.outputs[0], .008), x.p.inputs['Normal'])
    elif n == 'rope': u = x.n('TexCoord'); w = x.n('TexWave', bands_direction='DIAGONAL'); w.inputs['Scale'].default_value = .8; x.l(u.outputs['UV'], w.inputs[0]); x.l(x.ramp(w.outputs[0], [(.2, (.20, .13, .075)), (.8, (.33, .235, .14))]), x.p.inputs['Base Color']); x.l(x.bump(w.outputs[0], .003), x.p.inputs['Normal'])
    elif n in ('tassel', 'tassel2'): c = (.30, .03, .025) if n == 'tassel' else (.52, .30, .06); x.p.inputs['Base Color'].default_value = (*c, 1); x.l(x.bump(x.noise(x.rest((400., 400., 20.)), 1., 2), .006), x.p.inputs['Normal'])
    elif n in ('fruit', 'fruit2'): x.l(x.ramp(x.noise(x.rest(), 30), [(.3, (.35, .035, .02) if n == 'fruit' else (.42, .24, .03)), (.7, (.50, .11, .04) if n == 'fruit' else (.30, .27, .05))]), x.p.inputs['Base Color']); x.p.inputs['Roughness'].default_value = .4
    _m[n] = x.m; return x.m
class Cast:
    def __init__(s, coll=None): s.f = {}; s.sets = {}; s.actors = []; s.col = coll or bpy.context.scene.collection
    def file(s, n):
        if n not in s.f: s.f[n] = {k: v for k, v in np.load(f'{HERE}/cast/{n}.npz', allow_pickle=False).items()}
        return s.f[n]
    def body(s, who, move, parts, cloak, ph):
        """the mesh shared by all who wear the same and move in step"""
        key = (who, move, tuple(parts), cloak, ph)
        if key in s.sets: return s.sets[key]
        d = s.file(who); names = list(d['parts']); on = np.isin(d['pi'], [0] + [names.index(p) for p in parts]); st = np.concatenate([[0], np.cumsum(d['fn'])]); lk = np.repeat(on, d['fn']); fl = d['fl'][lk]; used, inv = np.unique(fl, return_inverse=True); fn = d['fn'][on].astype(int); mi = d['mi'][on].astype(int); uv = d['uv'][lk]; mats = [str(m) for m in d['mats']]; nb = len(used); rest = d['v'][used]
        q = dict(v=rest, wi=d['wi'][used], ww=d['ww'][used], T=d['T_' + move], info=d['i_' + move], ph=ph, C=None)
        if cloak: C = d['C_' + move].astype(np.float32); cf = d['cf'] + nb; fl = np.concatenate([inv, cf.reshape(-1)]); fn = np.concatenate([fn, np.full(len(cf), 4)]); mi = np.concatenate([mi, np.full(len(cf), len(mats))]); mats.append('cloak'); uv = np.concatenate([uv, d['cu']]); q['C'] = C; inv = fl; rest = np.concatenate([rest, C[0]]); own_ = np.concatenate([q['v'], d['cr']])
        own_ = rest if not cloak else own_; me = bpy.data.meshes.new(f'{who}-{move}'); me.vertices.add(len(rest)); me.loops.add(len(inv)); me.loops.foreach_set('vertex_index', inv.astype(np.int32)); me.polygons.add(len(fn)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(fn)[:-1]]).astype(np.int32)); keep = sorted(set(mi)); 
        for m in keep: me.materials.append(material(mats[m]))
        me.polygons.foreach_set('material_index', np.array([keep.index(m) for m in mi], np.int32)); u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', uv.reshape(-1).astype(np.float32)); a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', own_.reshape(-1).astype(np.float32)); me.vertices.foreach_set('co', rest.reshape(-1).astype(np.float32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.ones(len(fn), bool)); q['me'] = me; s.sets[key] = q; return q
    def pose(s, q, t):
        n = len(q['T']); x = (t * FPS + q['ph']) % n; i = int(x); k = x - i; j = (i + 1) % n if q['info'][2] else min(i + 1, n - 1); T = q['T'][i] * (1 - k) + q['T'][j] * k; v = np.zeros_like(q['v'])
        for m in range(4): M = T[q['wi'][:, m]]; v += q['ww'][:, m, None] * (np.einsum('nij,nj->ni', M[:, :, :3], q['v']) + M[:, :, 3])
        if q['C'] is not None: v = np.concatenate([v, q['C'][i] * (1 - k) + q['C'][j] * k])
        return v
    def add(s, who, move='walk', parts=(), at=(0, 0, 0), face=0., size=1., phase=0, go=False, path=None, ground=None, cloak=False, smooth=1, speed=1., **own):
        """go: walks straight on in the direction faced; path: t -> (x, y, degrees) instead; ground: (x, y) -> height"""
        q = s.body(who, move, parts, cloak, int(phase)); o = bpy.data.objects.new(who, q['me']); s.col.objects.link(o)
        if smooth: m = o.modifiers.new('s', 'SUBSURF'); m.levels = 0; m.render_levels = smooth; m.use_limit_surface = False; m.quality = 1
        base = dict(robe=DYES['linen'], robes=0., head=DYES['cream'], band=DYES['brown'], mantle=DYES['wool'], mantles=0., fur=(1, 1, 1), coat=(1, 1, 1))
        for k, v in {**base, **own}.items(): o[k] = [float(c) for c in (DYES[v] if isinstance(v, str) else v)] if not isinstance(v, (int, float)) else float(v)
        o.scale = (size,) * 3; a = dict(o=o, q=q, at=np.array(at, float), face=math.radians(face), v=float(q['info'][0] / q['info'][1]) * size * speed if go else 0., path=path, ground=ground, size=size); s.actors.append(a); return a
    def where(s, a, t):
        if a['path']: x, y, d = a['path'](t); f = math.radians(d); z = a['at'][2]
        else: f = a['face']; x = a['at'][0] + math.sin(f) * a['v'] * t; y = a['at'][1] - math.cos(f) * a['v'] * t; z = a['at'][2]
        return x, y, (a['ground'](x, y) if a['ground'] else z), f
    def set(s, t):
        for q in s.sets.values(): q['me'].vertices.foreach_set('co', s.pose(q, t).reshape(-1).astype(np.float32)); q['me'].update()
        for a in s.actors: x, y, z, f = s.where(a, t); a['o'].location = (x, y, z); a['o'].rotation_euler.z = f
