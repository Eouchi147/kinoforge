"""The Last Days, parts 3 to 6 (When trust is gone, When time runs faster, The last tree, The great deceiver): the places those films need and no other set has. Every place is a stage of its own, built the first time a shot asks for it. Nobody, no shadow of anybody; metres."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
import mathutils
from kit3d import *
from drape import drape
SETTINGS = {'samples': 64, 'look': 'AgX - Medium High Contrast', 'exposure': 0., 'max_bounces': 6, 'clamp_indirect': 4}; EACH = 10.
SHOTS, STEP, STAGES = {}, {}, {}
def V(n, stage, a, b, lens=(45, 47), stop=4., step=0, ex=0., **k):
    SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, k=k)
    if step: STEP[n] = step
def stage(f): STAGES[f.__name__] = f; return f
def load(name): q = importlib.util.spec_from_file_location('om_' + name, f'{D}/{name}/blender.py'); M = importlib.util.module_from_spec(q); q.loader.exec_module(M); return M
# ---- small things made once
def tube(K, name, pts, r, m, par=None, res=6, order=4):
    c = K.D.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; s = c.splines.new('NURBS' if len(pts) > order else 'POLY'); s.points.add(len(pts) - 1); [setattr(p, 'co', (*map(float, q), 1)) for p, q in zip(s.points, pts)]
    if s.type == 'NURBS': s.use_endpoint_u = True; s.order_u = order
    return K.add(name, c, m, par=par)
def ring(K, name, R, r, m, sy=1., n=72, **kw): return K.lathe(name, [(R + r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 17)], m, n, **kw)
def key(K, m, par, L=.105, r=.0042, bits=((.012, .020), (.030, .014))):
    """An iron key along -z from its bow; the bow is an oval ring, the bit has wards."""
    b = ring(K, 'om_bow', .0165, .0034, m, par=par, rot=(math.pi / 2, 0, 0), loc=(0, 0, -.004)); b.scale = (1, 1.25, 1.); K.lathe('om_col', [(0, -.006), (r * 1.7, -.004), (r * 1.7, .004), (0, .006)], m, 32, par=par, loc=(0, 0, -.028)); K.lathe('om_shaft', [(0, -L), (r * .9, -L), (r, -L + .002), (r, -.024), (0, -.022)], m, 32, par=par)
    for z, w in bits: K.box('om_bit', (w, .0046, .0125), m, .0008, loc=(w / 2 + r * .4, 0, -L + z), par=par)
    K.box('om_bit', (.017, .0040, .0030), m, .0005, loc=(.0085, 0, -L + .021), par=par)
def sandal(K, lea, soft, par, s=1, k=1.):
    q = np.linspace(0, 2 * math.pi, 90, endpoint=False); y = .130 * np.sin(q); w = .043 + .011 * np.clip(y / .13, -1, 1) - .006 * np.cos(y / .13 * 3.2); X = np.sign(np.cos(q)) * np.abs(np.cos(q)) ** .62 * w - s * .010 * np.cos(y * 14)
    K.flat('om_sole', [list(zip(X, y))], .010, .003, lea, loc=(0, 0, .009), par=par); K.flat('om_in', [list(zip(X * .92, y * .955))], .002, .001, soft, loc=(0, 0, .0185), par=par)
    def strap(f, wd): t, v = np.meshgrid(np.linspace(0, 1, 50), np.linspace(-1, 1, 8)); C = np.array([f(u) for u in t[0]]); o = K.grid('om_strap', C[:, 0] + 0 * t, C[:, 1] + wd * v, C[:, 2] - .004 * v * v, lea, par=par); o.modifiers.new('t', 'SOLIDIFY').thickness = .003
    strap(lambda u: (-.050 + .100 * u, .060 + .010 * math.sin(math.pi * u), .012 + .042 * math.sin(math.pi * u) ** .7), .013); strap(lambda u: (-.046 + .092 * u, -.012 + .016 * math.sin(math.pi * u), .012 + .058 * math.sin(math.pi * u) ** .7), .011)
    a = np.linspace(-.15, math.pi + .15, 40); tube(K, 'om_heel', [(.040 * math.cos(t), -.060 - .050 * math.sin(t), .030 + .024 * math.sin(t)) for t in a], .0042, lea, par=par)
def letters(text, w, h, size, font, rows, col=(44, 32, 24), paper=(240, 229, 204), pad=.09):
    """A printed page: right to left, set from edge to edge, the last row shorter. Real text only."""
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype(os.path.join(D, '..', 'noor-films', 'fonts', font), size); im = Image.new('RGB', (w, h), paper); d = ImageDraw.Draw(im); L, line = [], []; W = w * (1 - 2 * pad); ln = lambda s: d.textlength(s, font=F, direction='rtl', language='ar')
    for t in text.split():
        if line and sum(ln(q) for q in line + [t]) + ln(' ') * len(line) > W: L.append(line); line = [t]
        else: line.append(t)
    L.append(line); dy = h * (1 - 2.2 * pad) / rows; rest = [q for l in L[rows:] for q in l]
    for i, l in enumerate(L[:rows]):
        gap = (W - sum(ln(q) for q in l)) / max(1, len(l) - 1) if i < len(L) - 1 else ln(' '); x = w - w * pad
        for q in l: d.text((x, h * pad * 1.1 + dy * i), q, font=F, fill=col, direction='rtl', language='ar', anchor='ra'); x -= ln(q) + gap
    return np.array(im), ' '.join(rest)
def paperm(K, name, arr, size, fade=False, rough=.8):
    """Paper with a picture on it, laid on by the thing's own x and y; its node FADE makes it plain paper."""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size[0], 1 / size[1], 1); m.inputs['Location'].default_value = (.5, .5, 0); l.new(c.outputs['Object'], m.inputs[0]); t = n.new('ShaderNodeTexImage'); t.image = K.image(arr, name); t.extension = 'EXTEND'; l.new(m.outputs[0], t.inputs[0]); x = n.new('ShaderNodeMix'); x.name = 'FADE'; x.data_type = 'RGBA'; x.inputs[0].default_value = 0; x.inputs[7].default_value = lin('#f3e9d0'); l.new(t.outputs[0], x.inputs[6]); l.new(x.outputs[2], p.inputs['Base Color'])
    return K.mat(name, '#ffffff', rough, tex=f)
def openbook(K, par, mats, w=.135, h=.195):
    """An open book lying flat: two blocks of leaves that rise from the spine and fall to the edge. mats: left page, right page."""
    cv = K.mat('om_cover', '#3b2416', .55, bump=(40, .5, .002)); K.box('om_cov', (2 * w + .012, h + .012, .005), cv, .002, loc=(0, 0, .0025), par=par); edge = K.mat('om_edge', '#d9c9a4', .9, bump=(700, .5, .0008))
    for s, m in zip((-1, 1), mats):
        u, v = np.meshgrid(np.linspace(0, 1, 40), np.linspace(-.5, .5, 12)); z = .006 + .020 * np.sin(np.clip(u * 1.12 + .05, 0, 1) * math.pi) ** .55 * (1 - .55 * u); e = K.empty('om_pg', (s * w / 2, 0, 0), par=par); K.grid('om_page', (u * w * s) - s * w / 2, v * h, z, m, par=e)
        for y in (-h / 2, h / 2): K.grid('om_side', np.stack([u[0] * w * s - s * w / 2] * 2), np.full((2, 40), y), np.stack([z[0], z[0] * 0 + .005]), edge, par=e)
        K.grid('om_side', np.full((2, 12), s * w / 2), np.stack([v[:, 0] * h] * 2), np.stack([z[:, -1], z[:, -1] * 0 + .005]), edge, par=e)
def specs(K, par):
    """Round reading glasses, folded, lying on their arms."""
    br = K.mat('om_wire', '#c6a15c', .22, 1); gl = K.mat('om_lens', '#ffffff', .0, Transmission_Weight=1., IOR=1.1)
    for s in (-1, 1): ring(K, 'om_rim', .0215, .0011, br, par=par, loc=(s * .032, 0, .024), rot=(math.pi / 2, 0, 0)); K.lathe('om_ln', [(0, .0006), (.0208, .0004), (.0208, -.0004), (0, -.0006)], gl, 48, par=par, loc=(s * .032, 0, .024), rot=(math.pi / 2, 0, 0)).visible_shadow = False
    a = np.linspace(.15, math.pi - .15, 14); tube(K, 'om_br', [(.0105 * math.cos(t), 0, .026 + .006 * math.sin(t)) for t in a], .0011, br, par=par)
    for s in (-1, 1): K.box('om_hin', (.004, .006, .004), br, .0008, loc=(s * .0550, .002, .030), par=par); y = .008 + .005 * (s > 0); tube(K, 'om_arm', [(s * .0550, .004, .030), (s * .054, y, .029), (s * .020, y, .022), (-s * .030, y, .012), (-s * .050, y, .006), (-s * .058, y + .001, .0022), (-s * .060, y + .002, .0015)], .0010, br, par=par)
def shoot_(K, par, leaf, bark, seed=2, L=.34, n=7):
    """A young palm: a few arched leaves out of a fibrous foot, no taller than a hand is long."""
    r = np.random.default_rng(seed); K.lathe('om_foot', [(0, -.01), (.026, -.01), (.031, .012), (.027, .035), (.019, .060), (.012, .085), (0, .09)], bark, 40, par=par); v, f = [], []
    for i in range(n):
        a = i * 2.39996 + r.normal(0, .12); el = 1.42 - .15 * i + r.normal(0, .04); l = L * (1. - .055 * abs(i - 2)) * r.uniform(.92, 1.08); s = np.linspace(0, 1, 40); an = el - (.75 + .11 * i) * s ** 1.6; c = np.stack([np.cumsum(np.cos(an)) * l / 40, 0 * s, np.cumsum(np.sin(an)) * l / 40 + .045], -1); R_ = np.array([(math.cos(a), -math.sin(a), 0), (math.sin(a), math.cos(a), 0), (0, 0, 1)]); sd = np.array((0, 1., 0)); w = .0042 * (1 - .82 * s)
        b = len(v); v += [R_ @ q for q in np.concatenate([c - sd * w[:, None], c + sd * w[:, None], c - np.array((0, 0, 1)) * w[:, None] * .9])]; f += [(b + j, b + j + 1, b + 81 + j, b + 80 + j) for j in range(39)] + [(b + 80 + j, b + 81 + j, b + 41 + j, b + 40 + j) for j in range(39)] + [(b + j + 1, b + j, b + 40 + j, b + 41 + j) for j in range(39)]
        for j in range(11, 40, 1):
            t = c[min(39, j + 1)] - c[j - 1]; t /= np.linalg.norm(t); nr = np.cross(sd, t); nr = nr if nr[2] > 0 else -nr; ll = l * .40 * math.sin(math.pi * (.20 + .74 * (j - 11) / 29)) ** .75 * r.uniform(.9, 1.1)
            for q in (-1, 1): d = sd * q * .72 + t * .74 + nr * .24; d /= np.linalg.norm(d); p = c[j]; wd = t * .0046; b = len(v); m = p + d * ll * .5 + nr * .004; e = p + d * ll - np.array((0, 0, .16 * ll)); v += [R_ @ x for x in (p - wd, p + wd, m + wd * 1.25, e, m - wd * 1.25)]; f.append((b, b + 1, b + 2, b + 3, b + 4))
    K.mesh('om_lvs', v, f, leaf, smooth=False, par=par)
def fronds(K, m, seed=4):
    r = np.random.default_rng(seed); v, f = [], []
    for i in range(70): q = i / 69; y0 = q * 2.9; [(v.extend([(0, y0 - .02, 0), (0, y0 + .02, 0), (s * .40 * math.sin(math.pi * (.12 + .8 * q)), y0 + .30, .03 + r.normal(0, .02))]), f.append((len(v) - 3, len(v) - 2, len(v) - 1))) for s in (-1, 1)]
    me = K.D.meshes.new('om_fr'); me.from_pydata(v, [], f); me.materials.append(m); me.update(); return me
def shaft(K, name, col, power, soft=1.):
    """Light one sees in dusty air: a sheet that only adds. Its own x is across (-.5 to .5), its z is along (0 at the source, -1 at the end)."""
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; N = n.new; c = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0])
    def mt(op, a, b=None): x = N('ShaderNodeMath'); x.operation = op; [l.new(q, x.inputs[i]) if hasattr(q, 'links') else setattr(x.inputs[i], 'default_value', q) for i, q in enumerate((a, b)) if q is not None]; return x.outputs[0]
    ax = mt('SUBTRACT', 1., mt('MULTIPLY', mt('ABSOLUTE', s.outputs['X']), 2.)); ax = mt('POWER', mt('MAXIMUM', ax, 0.), 1.6 * soft); al = mt('ADD', .25, mt('MULTIPLY', mt('ADD', s.outputs['Z'], 1.), .75)); e = N('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = lin(col); p = N('ShaderNodeValue'); p.name = 'P'; p.outputs[0].default_value = power; l.new(mt('MULTIPLY', mt('MULTIPLY', ax, al), p.outputs[0]), e.inputs[1]); t = N('ShaderNodeBsdfTransparent'); a = N('ShaderNodeAddShader'); l.new(e.outputs[0], a.inputs[0]); l.new(t.outputs[0], a.inputs[1]); l.new(a.outputs[0], n['Material Output'].inputs['Surface']); return m
def beam(K, m, p, d, L, w, eye):
    """One shaft from p along d, L metres, w wide, its flat side turned to eye."""
    p, d = np.array(p, float), np.array(d, float); d /= np.linalg.norm(d); f = np.array(eye, float) - (p + d * L / 2); x = np.cross(d, f); x /= np.linalg.norm(x); X, Z = np.meshgrid(np.linspace(-.5, .5, 3), np.linspace(-1, 0, 5)); o = K.grid('om_beam', X, X * 0, Z, m); o.matrix_world = mathutils.Matrix.Translation(p) @ mathutils.Matrix((x, np.cross(-d, x), -d)).transposed().to_4x4() @ mathutils.Matrix.Diagonal((w, 1, L, 1)); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o
def dust(K, col, n, lo, hi, seed=1, r=.0016, power=2.):
    q = np.random.default_rng(seed); m = K.mat('om_dust', col, 1, emit=power); c = q.uniform(lo, hi, (n, 3)); s = r * q.uniform(.4, 1.3, n); o4 = np.array([(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]); f = np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]); o = K.mesh('om_dst', (c[:, None] + o4[None] * s[:, None, None]).reshape(-1, 3), (f[None] + 6 * np.arange(n)[:, None, None]).reshape(-1, 3), m); o.visible_shadow = o.visible_diffuse = False; return o
def flame_(K, loc, par=None, s=1.): f = K.lathe('om_flame', [(0, 0), (.0062 * s, .006 * s), (.0074 * s, .013 * s), (.0052 * s, .024 * s), (.002 * s, .036 * s), (0, .044 * s)], K.D.materials.get('om_fl') or K.mat('om_fl', '#ff9d3c', 1, emit=26), 24, loc=loc, par=par); f.visible_shadow = False; return f
def oil(K, loc, m, rot=0.):
    e = K.empty('om_oil', loc); e.rotation_euler = (0, 0, rot); K.lathe('om_lamp', [(0, 0), (.036, 0), (.040, .004), (.058, .016), (.060, .027), (.050, .036), (.026, .041), (.018, .040), (.016, .030), (0, .030)], m, 80, par=e); K.lathe('om_spout', [(.019, 0), (.016, .030), (.012, .050), (.009, .052), (.007, .044), (0, .044)], m, 32, loc=(.043, 0, .024), rot=(0, 1.2, 0), par=e); ring(K, 'om_ear', .014, .0045, m, loc=(-.066, 0, .026), rot=(math.pi / 2, 0, 0), par=e); f = flame_(K, (.092, 0, .044), e); p = K.point((.092, 0, .085), 5., '#ff9f4a', .012, par=e); return e, f, p
# ---- part 3: when trust is gone
@stage
def yard(b, K):
    """Inside the first mosque: a floor of sand, trunks of palms, a roof of palm leaves that lets the sun through."""
    W = K.world('#d9d2c4', .85); r = np.random.default_rng(8); sd = np.array((.16, -1., -.80)); sd = sd / np.linalg.norm(sd); K.sun(sd, 11., '#ffdcab', .012)
    x, y = np.meshgrid(np.linspace(-8, 8, 420), np.linspace(-7, 14, 520)); z = .05 * (noise(x * 1.1, y * 1.1, 3, 5) - .5) + .012 * (noise(x * 7, y * 7, 9, 3) - .5); fl = tile(K, 'om_sand', 'coast_sand_05', 1.8, '#d8b286', .95, 1.); K.grid('om_floor', x, y, z, fl)
    ad = tile(K, 'om_adobe', 'plastered_wall_04', 1.5, '#b58a62', bump=1.8, sat=.9); tr = K.mat('om_trunk', '#6d543d', .95, bump=(9, .8, .03)); dry = K.mat('om_dry', '#8a6d42', .9); T = 3.35
    for a, c in ((-3.65, 5.7), (3.75, 5.5)): K.box('om_w', (c, .5, T + .3), ad, .06, loc=(a - (.0 if a < 0 else 0), 6.2, T / 2))
    K.box('om_w', (1.9, .5, 1.05), ad, .05, loc=(.1, 6.2, 2.25 + .55)); K.box('om_lint', (2.0, .56, .16), tile(K, 'om_beamw', 'wood_table_worn', .9, '#6d4a31', bump=1.4), .02, loc=(.1, 6.18, 2.24))
    for s in (-1, 1): K.box('om_w', (.5, 14, T + .3), ad, .06, loc=(s * 6.6, 0, T / 2))
    log = [(0, 0)] + [(.17 * (1 + .13 * ((i % 4) / 4)), i * .07) for i in range(50)] + [(0, 49 * .07)]
    for i, x0 in enumerate((-4.4, -1.75, 1.85, 4.5)):
        for j, y0 in enumerate((-2.6, .1, 2.7, 5.0)): K.lathe('om_pil', log, tr, 22, loc=(x0 + r.normal(0, .05), y0 + r.normal(0, .05), -.05), rot=(r.normal(0, .012), r.normal(0, .012), i + j))
        o = K.lathe('om_bm', log, tr, 16, loc=(x0, -6, T + .02), rot=(-math.pi / 2, 0, 0)); o.scale = (.7, .7, 3.6)
    fr = fronds(K, dry)
    for i in range(640):
        x0, y0, a = r.uniform(-7, 7), r.uniform(-7, 6.2), int(r.integers(4)); y0 = min(y0, 3.1) if a == 0 else y0; K.add('om_fr', fr, loc=(x0, y0, T + .18 + r.uniform(0, .22)), rot=(r.normal(0, .05), r.normal(0, .06), a * math.pi / 2 + r.normal(0, .10)))
    K.area((.1, 5.7, 1.2), (.1, 0, 1.6), 1.5, 90, '#ffd9ae'); K.area((-3, -4.5, 2.9), (0, 3, .8), 3., 34, '#c9b79a')  # what the bright sand and the leaves throw back
    K.box('om_far', (16, .4, 1.5), ad, .06, loc=(0, 13.5, .7)); lea, soft = K.mat('om_lea', '#5b3520', .6, bump=(60, .5, .002)), K.mat('om_soft', '#9a6a42', .75, bump=(90, .4, .001)); T_ = {'pairs': []}
    for i, (x0, y0, a) in enumerate(((.98, 3.75, .15), (1.26, 3.62, -.1), (-.80, 3.70, .05), (-1.12, 3.86, .3), (1.02, 3.30, -.2), (-.92, 3.28, -.15), (.10, 3.35, .06))):
        p = K.empty('om_pair', (x0, y0, .012)); p.rotation_euler = (0, 0, a + math.pi * (i < 6)); T_['pairs'].append(p)
        for s in (-1, 1): e = K.empty('om_s', (s * .062, r.normal(0, .012), 0), par=p); e.rotation_euler = (0, 0, -s * .07 + r.normal(0, .05)); sandal(K, lea, soft, e, s)
    m = shaft(K, 'om_shaft1', '#ffd9a0', .055); eye = (0, -5, 1.4)
    for i in range(24): x0, y0 = r.uniform(-3.4, 3.4), r.uniform(.6, 5.6); beam(K, m, (x0, y0, T + .1), sd, 4.7, r.uniform(.07, .30), eye)
    m2 = shaft(K, 'om_shaft2', '#ffe2b4', .10, .7); beam(K, m2, (.1, 6.0, 1.9), sd, 2.8, 1.5, eye); dust(K, '#ffdca8', 420, (-2.6, -1.5, .1), (2.6, 5, 2.9), 5, .0016, 1.2); return T_
@stage
def seat(b, K):
    """A judge's hall, empty: one high window, and the chair in its light with the keys of the city on the seat."""
    K.world('#26384f', .10); st = tile(K, 'om_hall', 'worn_plaster_wall', 2.6, '#8c7a66', .95, 1.3, sat=.7); fl = tile(K, 'om_hf', 'stone_floor', 4.4, '#8a7a68', None, 1.); wd = tile(K, 'om_oak', 'dark_wood', .7, '#9a6440', .42, .8, .25); lea = tile(K, 'om_cush', 'brown_leather', .5, '#8a2f22', .45, 1.); br = K.mat('om_brass', '#b98a45', .32, 1, bump=(90, .2, .0006)); iron = K.mat('om_iron', '#4a4540', .42, .9, bump=(160, .5, .0008))
    K.box('om_f', (12, 12, .1), fl, 0, loc=(0, 0, -.05)); K.box('om_b', (12, .3, 8), st, 0, loc=(0, 2.4, 4)); K.box('om_st', (2.6, 2.2, .16), tile(K, 'om_step', 'marble_01', 2.4, '#94836f', None, 1.), .02, loc=(0, 1.1, .08)); e = K.empty('om_chair', (0, 1.15, .16)); T = {'chair': e}; Q = lambda s, l, m=wd, bv=.008, **k: K.box('om_c', s, m, bv, loc=l, par=e, **k)
    for sx in (-1, 1):
        for y in (-.27, .27): h = .66 if y < 0 else 1.62; K.lathe('om_leg', [(0, 0), (.036, 0), (.040, .02), (.026, .05), (.034, .10), (.040, .16), (.028, .20), (.032, .30), (.038, .40), (.038, .52), (.030, .56), (.034, h - .06), (.028, h - .02), (0, h)], wd, 48, loc=(sx * .33, y, 0), par=e)
        K.lathe('om_fin', [(0, 0), (.022, .004), (.016, .018), (.036, .042), (.042, .066), (.030, .092), (.012, .106), (0, .118)], br, 48, loc=(sx * .33, .27, 1.61), par=e)
        u = np.linspace(0, 1, 26); a = K.grid('om_arm', np.stack([sx * .33 + c * .040 + 0 * u for c in (-1, -.8, .8, 1, 1, .8, -.8, -1, -1)]), np.stack([.27 - .66 * u for _ in range(9)]), np.stack([.665 + .035 * np.sin(u * math.pi * 1.05) - .055 * np.clip(u - .84, 0, 1) ** 1.2 * 6 * (u > .84) + d for d in (.018, .026, .026, .018, -.018, -.026, -.026, -.018, .018)]), wd, par=e); Q((.045, .50, .05), (sx * .33, 0, .14))
    Q((.70, .58, .06), (0, 0, .43)); Q((.60, .045, .30), (0, -.27, .30)) if False else None; Q((.62, .04, .07), (0, -.27, .36)); Q((.62, .04, .05), (0, -.27, .15)); cu = Q((.62, .52, .085), (0, -.01, .49), lea, .036); Q((.62, .045, .09), (0, .27, .72)); Q((.62, .05, .13), (0, .27, 1.48)); Q((.54, .035, .66), (0, .285, 1.09)); pd = Q((.46, .05, .56), (0, .262, 1.09), lea, .022)
    ar = np.linspace(0, math.pi, 40); K.flat('om_crest', [[(.31 * math.cos(t), .17 * math.sin(t) ** .8 + .03 * math.exp(-((t - math.pi / 2) / .16) ** 2)) for t in ar]], .05, .006, wd, loc=(0, .27, 1.54), rot=(math.pi / 2, 0, 0), par=e)
    for x in np.linspace(-.23, .23, 12): [K.lathe('om_nail', [(0, .004), (.004, .003), (.006, 0)], br, 12, loc=(x, .236, z), rot=(math.pi / 2, 0, 0), par=e) for z in (.815, 1.365)]
    for z in np.linspace(.86, 1.32, 11): [K.lathe('om_nail', [(0, .004), (.004, .003), (.006, 0)], br, 12, loc=(x, .236, z), rot=(math.pi / 2, 0, 0), par=e) for x in (-.23, .23)]
    kr = K.empty('om_kr', (.03, -.16, .5385), par=e); ring(K, 'om_ring', .062, .0038, iron, par=kr, loc=(0, 0, .004)); r = np.random.default_rng(3)
    for i, (a, L) in enumerate(((-2.7, .125), (-2.05, .105), (-1.45, .135), (-.75, .098), (.05, .12))): q = K.empty('om_k', (.066 * math.cos(a), .066 * math.sin(a), .006 + .0012 * i), par=kr); q.rotation_euler = (math.pi / 2 + .03, .15 * i, a + math.pi / 2 + r.normal(0, .12)); q.scale = (1.25,) * 3; key(K, iron, q, L)
    d = np.array((.62, .78, -.98)); src = np.array((-2.9, -2.6, 4.6)); L = K.b.data.lights.new('om_win', 'SPOT'); L.energy = 5200; L.color = lin('#ffd9a6')[:3]; L.spot_size = math.radians(27); L.spot_blend = .35; L.shadow_soft_size = .10; o = K.add('om_win', L, loc=src); o.rotation_euler = (mathutils.Vector((0, 1.05, .75)) - mathutils.Vector(src)).to_track_quat('-Z', 'Y').to_euler(); T['win'] = o
    K.area((3.4, -3.5, 2.6), (0, 1.2, .8), 2.4, 46, '#6f8fc4'); m = shaft(K, 'om_shaft3', '#ffd6a0', .050, .8); eye = (0, -5, 1.2); dv = np.array((0, 1.05, .75)) - src; beam(K, m, src + dv * .22, dv, 4.6, 1.5, eye); dust(K, '#ffdca8', 160, (-1.6, -1.0, .5), (.7, .9, 2.8), 5, .0022, 1.2); return T
@stage
def peg(b, K):
    """A wall of clay, an iron nail, a ring of old keys."""
    K.world('#26384f', .10); K.box('om_b', (5, .2, 6), tile(K, 'om_pw', 'clay_plaster', 1.5, '#a48662', .95, 1.6, sat=.8), 0, loc=(0, .1, 2.2)); iron = K.mat('om_piron', '#5a4c42', .38, .9, bump=(150, .6, .0009)); e = K.empty('om_nail', (0, 0, 1.52)); T = {'sw': []}
    K.lathe('om_nl', [(0, -.03), (.0045, -.03), (.0050, .040), (.0105, .041), (.0115, .045), (.009, .049), (0, .050)], iron, 24, par=e, rot=(math.pi / 2 - .12, 0, 0)); kr = K.empty('om_kr', (0, -.026, .0045), par=e); ring(K, 'om_ring', .060, .0036, iron, par=kr, loc=(0, 0, -.060), rot=(math.pi / 2, 0, 0)); T['sw'].append((kr, .05))
    for i, (a, L, s, B) in enumerate(((-.52, .118, 1.15, ((.012, .020), (.030, .014))), (-.26, .150, 1.3, ((.012, .024), (.026, .024))), (.0, .105, 1.05, ((.014, .018), (.028, .018))), (.25, .165, 1.35, ((.012, .026), (.030, .016), (.044, .022))), (.50, .112, 1.1, ((.012, .016), (.026, .022))))): q = K.empty('om_k', (.0620 * math.sin(a), -.002 - .005 * (i % 2), -.060 - .0620 * math.cos(a)), par=kr); q.scale = (s,) * 3; q.rotation_euler = (.06, -a * .30, (.5, -.3, .15, -.45, .35)[i]); key(K, iron, q, L, bits=B); T['sw'].append((q, .09 + .03 * (i % 3)))
    T['rot'] = [tuple(q.rotation_euler) for q, _ in T['sw']]; L = K.area((-1.5, -1.0, 2.75), (.05, 0, 1.36), .16, 85, '#ffc98a'); K.area((1.6, -1.6, 1.0), (0, 0, 1.4), 1.2, 3.2, '#6f8fc4'); return T
@stage
def lock(b, K):
    """The door of a house of today, from the dark landing: the key turns, and the light inside comes out."""
    K.world('#1b2c4a', .16); wl = tile(K, 'om_lw', 'beige_wall_001', 1.8, '#8d8a84', .9, 1.); fl = tile(K, 'om_lf', 'marble_01', 1.4, '#8a8378', .3, .4); wd = tile(K, 'om_dr', 'oak_veneer_01', 1.3, '#7a4326', .42, .6, .2); fr = K.mat('om_frm', '#e6ddcd', .5, bump=(60, .2, .001)); br = K.mat('om_brs', '#c79a52', .25, 1, bump=(120, .15, .0004)); iron = K.mat('om_kiron', '#8d8478', .3, 1); warm = K.mat('om_in', '#e8c79a', .9)
    K.box('om_f', (6, 5, .1), fl, 0, loc=(0, -2.4, -.05)); [K.box('om_w', (2.4, .22, 3.4), wl, 0, loc=(s * 1.68, .1, 1.7)) for s in (-1, 1)]; K.box('om_w', (.962, .22, 1.24), wl, 0, loc=(0, .1, 2.80))
    for s in (-1, 1): K.box('om_j', (.09, .30, 2.18), fr, .010, loc=(s * .49, .08, 1.08))
    K.box('om_j', (1.07, .30, .09), fr, .010, loc=(0, .08, 2.165)); K.box('om_sill', (.90, .24, .018), K.mat('om_sill', '#6a6156', .4), .004, loc=(0, .1, .009))
    h = K.empty('om_hinge', (-.445, .02, 0)); T = {'hinge': h}; Q = lambda s, l, m=wd, bv=.006, **k: K.box('om_d', s, m, bv, loc=l, par=h, **k); Q((.885, .042, 2.095), (.4445, 0, 1.066))
    for z, hh in ((.43, .62), (1.55, .86)):
        for x in (.235, .655): Q((.33, .014, hh), (x, -.024, z), wd, .010); Q((.25, .018, hh - .09), (x, -.031, z), wd, .014)
    P = (.815, -.021, 1.02); K.box('om_pl', (.046, .007, .22), br, .0030, loc=P, par=h); K.lathe('om_ro', [(0, 0), (.014, 0), (.014, .010), (.009, .013), (.009, .044), (0, .044)], br, 40, loc=(P[0], P[1] - .003, 1.075), rot=(math.pi / 2, 0, 0), par=h); tube(K, 'om_hd', [(P[0], -.062, 1.075), (P[0] - .01, -.066, 1.075), (P[0] - .05, -.066, 1.077), (P[0] - .10, -.064, 1.074), (P[0] - .125, -.060, 1.070)], .0082, br, par=h); K.lathe('om_cy', [(0, 0), (.0115, 0), (.0115, .007), (.0095, .009), (0, .009)], br, 40, loc=(P[0], P[1] - .002, .965), rot=(math.pi / 2, 0, 0), par=h)
    k = K.empty('om_turn', (P[0], P[1] - .011, .965), par=h); T['turn'] = k; K.box('om_ks', (.0085, .030, .0022), iron, .0006, loc=(0, -.012, 0), par=k, rot=(0, math.pi / 2, 0)); q = K.flat('om_kb', [[(.0125 * math.cos(a) * (1 + .12 * math.cos(3 * a)), .0125 * math.sin(a) * (1 + .12 * math.cos(3 * a))) for a in np.linspace(0, 6.283, 60, endpoint=False)], [(.004 * math.cos(a) , .0075 + .003 * math.sin(a)) for a in np.linspace(0, 6.283, 24, endpoint=False)]], .0022, .0004, iron, loc=(0, -.038, 0), rot=(0, math.pi / 2, math.pi / 2), par=k); q.rotation_euler = (0, math.pi / 2, 0); q.rotation_euler = mathutils.Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_euler()
    q.matrix_local = mathutils.Matrix.Translation((0, -.038, 0)) @ mathutils.Matrix(((0, 0, 1), (0, -1, 0), (1, 0, 0))).to_4x4(); hr = K.empty('om_hang', (0, -.0455, 0), par=h); hr.location = (P[0], P[1] - .0565, .965); T['ring'] = hr; ring(K, 'om_r', .0125, .0009, iron, par=hr, loc=(0, 0, -.0125), rot=(math.pi / 2, 0, 0)); e2 = K.empty('om_k2', (.002, 0, -.024), par=hr); e2.scale = (.42,) * 3; key(K, iron, e2, .115); e3 = K.empty('om_k3', (-.003, -.002, -.024), par=hr); e3.scale = (.36,) * 3; e3.rotation_euler = (0, .35, .4); key(K, br, e3, .10)
    # the room behind: a warm wall, a rug, a lamp just out of sight
    K.box('om_rf', (4, 5, .1), tile(K, 'om_rf', 'herringbone_parquet', 1.6, '#a87a4e', .35, .6), 0, loc=(0, 2.72, -.05)); K.box('om_rb', (4, .1, 3), warm, 0, loc=(0, 4.2, 1.5)); [K.box('om_rs', (.1, 4.2, 3), warm, 0, loc=(s * 1.7, 2.2, 1.5)) for s in (-1, 1)]; K.box('om_rc', (4, 4.4, .1), warm, 0, loc=(0, 2.3, 2.9)); T['lamp'] = K.area((.9, 2.5, 2.2), (-.1, .6, .6), .5, 210, '#ffb765'); T['in'] = K.point((-.6, 2.9, 1.9), 70, '#ffb765', .16)
    lea, soft = K.mat('om_lea2', '#5b3520', .6, bump=(60, .5, .002)), K.mat('om_soft2', '#9a6a42', .75)
    for i, (x, y, a, sc) in enumerate(((-.12, 1.05, .1, 1.), (.17, 1.12, -.12, .62))):
        p = K.empty('om_pp', (x, y, .004)); p.scale = (sc,) * 3; p.rotation_euler = (0, 0, a); [sandal(K, lea, soft, K.empty('om_pq', (s * .062, 0, 0), par=p), s) for s in (-1, 1)]
    T['land'] = K.area((1.8, -3.2, 2.6), (0, 0, 1.0), 1.4, 46, '#7f9fe0'); K.area((-1.7, -1.3, 2.3), (.3, 0, .9), .22, 13, '#ffb064'); return T  # a window on the stairs, a lamp on the wall
@stage
def hours(b, K):
    """A wall and a table late in the day: a clock, and an hour glass whose sand is running."""
    K.world('#33445c', .12); wl = tile(K, 'om_hw', 'worn_plaster_wall', 2.2, '#a08a6e', .95, 1.1, sat=.7); wd = tile(K, 'om_ht', 'wood_table_worn', 1., '#7a5236', None, 1.); wk = tile(K, 'om_hd', 'dark_wood', .5, '#8a5638', .35, .6, .4); br = K.mat('om_hb', '#b98a45', .28, 1, bump=(90, .2, .0006)); K.box('om_b', (6, .2, 6), wl, 0, loc=(0, 1.0, 2)); K.box('om_t', (3, 1.0, .06), wd, .012, loc=(0, .35, .97)); T = {}
    e = K.empty('om_clock', (0, .895, 1.95)); K.lathe('om_ci', [(.235, 0), (.262, .004), (.272, .020), (.262, .040), (.244, .046), (.232, .040), (.228, .012), (.235, 0)], wk, 128, par=e, rot=(math.pi / 2, 0, 0)); K.lathe('om_cf', [(0, .010), (.232, .010)], K.mat('om_face', '#ece2cc', .6, bump=(30, .1, .0008)), 96, par=e, rot=(math.pi / 2, 0, 0)); ink = K.mat('om_ink', '#1d1712', .5)
    for i in range(60): a = i * math.pi / 30; q = i % 5 == 0; K.box('om_tk', (.0075 if q else .0026, .002, .030 if q else .012), ink, 0, loc=(math.sin(a) * (.200 if q else .209), -.0115, math.cos(a) * (.200 if q else .209)), rot=(0, a, 0), par=e)
    for n, w, L, y in (('hh', .013, .120, -.0165), ('mm', .0085, .180, -.0205)): h = K.empty('om_h', (0, y, 0), par=e); T[n] = h; v = [(-w * .55, 0, -L * .18), (w * .55, 0, -L * .18), (w * .5, 0, L * .82), (0, 0, L), (-w * .5, 0, L * .82)]; o = K.mesh('om_hnd', v, [(0, 1, 2, 3, 4)], ink, smooth=False, par=h); o.modifiers.new('t', 'SOLIDIFY').thickness = .0022
    K.lathe('om_hub', [(0, .026), (.009, .025), (.011, .012)], br, 40, par=e, rot=(math.pi / 2, 0, 0))
    g = K.empty('om_glass', (0, .28, 1.0)); clear = K.mat('om_clear', '#ffffff', .01, Transmission_Weight=1., IOR=1.14); sand = K.mat('om_sandy', '#e0ab5c', .95, bump=(900, .4, .0006)); z = np.linspace(-1, 1, 80); R = .0045 + .056 * np.sqrt(np.clip(1 - (np.abs(z) * 2 - 1) ** 2, 0, 1)) ** .8; R = np.convolve(np.pad(R, 4, 'edge'), np.ones(9) / 9, 'valid'); K.lathe('om_bulb', [(float(a), .150 + .118 * float(q)) for a, q in zip(R, z)], clear, 96, par=g).visible_shadow = False
    for zz in (.016, .284): K.lathe('om_cap', [(0, -.014), (.074, -.014), (.080, -.008), (.082, 0), (.080, .008), (.074, .014), (0, .014)], wk, 96, loc=(0, 0, zz), par=g)
    for i in range(3): a = i * 2 * math.pi / 3 + .52; K.lathe('om_post', [(.0055, 0), (.0085, .02), (.0060, .05), (.0085, .128), (.0060, .206), (.0085, .236), (.0055, .256)], br, 32, loc=(.071 * math.cos(a), .071 * math.sin(a), .022), par=g)
    T['up'] = K.lathe('om_su', [(0, 0), (.0040, .004), (.022, .024), (.040, .044), (.0500, .060), (.0520, .070), (.030, .066), (0, .058)], sand, 72, loc=(0, 0, .153), par=g); T['dn'] = K.lathe('om_sd', [(0, 0), (.036, 0), (.0505, .010), (.0530, .020), (.040, .034), (.018, .052), (0, .064)], sand, 72, loc=(0, 0, .034), par=g); K.lathe('om_st', [(.0014, 0), (.0011, .11)], sand, 12, loc=(0, 0, .040), par=g)
    src = np.array((-2.5, -2.3, 3.2)); L = K.b.data.lights.new('om_win', 'SPOT'); L.energy = 1800; L.color = lin('#ffc27c')[:3]; L.spot_size = math.radians(40); L.spot_blend = .3; L.shadow_soft_size = .06; o = K.add('om_win', L, loc=src); o.rotation_euler = (mathutils.Vector((0, .7, 1.45)) - mathutils.Vector(src)).to_track_quat('-Z', 'Y').to_euler(); T['sun'] = o; K.area((2.2, -1.8, 2.2), (0, .6, 1.4), 1.6, 16, '#6f8fc4')
    for w_, h_, p in ((.028, 1.4, (0, 0, 0)), (1.4, .028, (0, 0, .06))): K.box('om_bar', (w_, .02, h_), wk, 0, loc=src + (np.array((0, .7, 1.45)) - src) * .22 + np.array(p)).visible_camera = False  # the bars of the window
    return T
@stage
def leafs(b, K):
    """A calendar one tears off: the days leave the wall faster and faster."""
    from PIL import Image, ImageDraw, ImageFont
    K.world('#33445c', .14); K.box('om_b', (5, .2, 6), tile(K, 'om_cw', 'plastered_wall_04', 1.9, '#a58f74', .95, 1.2, sat=.7), 0, loc=(0, .1, 2.)); F = ImageFont.truetype(os.path.join(D, '..', 'noor-films', 'fonts', 'Newsreader-latin.woff2'), 430); F.set_variation_by_axes([72, 600]) if 0 else None; T = {'lv': []}; W, Hh = .150, .190
    K.box('om_bk', (.176, .012, .262), tile(K, 'om_cb', 'dark_wood', .5, '#8a5638', .5, .6), .004, loc=(0, -.006, 1.512)); br = K.mat('om_cbr', '#b98a45', .3, 1); K.box('om_clip', (.158, .012, .020), br, .003, loc=(0, -.026, 1.610)); K.lathe('om_nl', [(0, 0), (.004, 0), (.004, .020), (.009, .021), (.008, .026), (0, .027)], br, 24, loc=(0, 0, 1.655), rot=(math.pi / 2, 0, 0)); K.box('om_block', (W, .012, Hh), K.mat('om_blk', '#d9ccb0', .9, bump=(900, .5, .0006)), .001, loc=(0, -.0185, 1.505))
    for i in range(16):
        im = Image.new('RGB', (600, 760), (243, 236, 220)); d = ImageDraw.Draw(im); d.text((300, 400), str(16 + i), font=F, fill=(34, 27, 23) if (16 + i) % 7 != 5 else (150, 38, 28), anchor='mm'); d.line((60, 90, 540, 90), fill=(150, 38, 28), width=5); d.line((60, 690, 540, 690), fill=(90, 78, 66), width=3)
        e = K.empty('om_lv', (0, -.0252 - .0007 * (15 - i), 1.600)); p = K.empty('om_lp', (0, 0, -Hh / 2), par=e); X, Y = np.meshgrid(np.linspace(-W / 2, W / 2, 12), np.linspace(-Hh / 2, Hh / 2, 24)); m = paperm(K, 'om_day%d' % i, np.array(im), (W, Hh)); o = K.grid('om_leaf', X, Y, X * 0, m, rot=(math.pi / 2, 0, 0), par=p); o.shape_key_add(name='a'); k = o.shape_key_add(name='curl'); c = np.stack([X, Y, .030 * np.sin((Y / Hh + .5) * 2.2) * (1 - (Y / Hh + .5)) * 2.2 + .012 * np.sin(X / W * 3)], -1); k.data.foreach_set('co', c.reshape(-1).astype(np.float32)); T['lv'].append((e, p, k))
    src = np.array((-1.7, -1.6, 2.9)); L = K.area(src, (0, 0, 1.45), .10, 95, '#ffc98a'); K.area((1.6, -1.8, 1.0), (0, 0, 1.5), 1.2, 5, '#6f8fc4'); return T
@stage
def dial(b, K):
    """A stick in the sand and a ring of stones: the shadow goes round, day after day, faster and faster."""
    W = K.world('#8fa9c9', 1.); x, y = np.meshgrid(np.linspace(-14, 14, 640), np.linspace(-9, 17, 640)); z = .030 * (noise(x * 1.2, y * 1.2, 3, 5) - .5) + .007 * np.sin(y * 34 + 9 * noise(x * .8, y * .8, 6, 3)) * noise(x * .5, y * .5, 8, 2); K.grid('om_sd', x, y, z, tile(K, 'om_dsand', 'coast_sand_05', 1.8, '#d8b286', .95, 1.)); r = np.random.default_rng(3); RK = [q for q in (prop(K, n) for n in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if q]
    for i in range(12): a = i * math.pi / 6; q = RK[i % 3]; s = (.40 if i % 3 == 0 else .26) * r.uniform(.9, 1.1) / max(q['size']); o = K.add('om_rk', q, loc=(1.12 * math.sin(a), 1.12 * math.cos(a), -.02), rot=(r.normal(0, .2), r.normal(0, .2), r.uniform(0, 6))); o.scale = (s,) * 3
    wd = K.mat('om_stk', '#6a4a30', .85, bump=(26, .8, .006)); o = tube(K, 'om_stick', [(0, 0, -.1), (.008, .004, .2), (-.006, .006, .45), (.010, -.004, .68), (.004, .002, .92)], .032, wd); return dict(sun=K.sun((0, 0, -1), 5, '#ffdcb0', .012), W=W)
@stage
def quake(b, K):
    """A lantern on a chain in a clay room: the ground moves, and every shadow with it."""
    K.world('#16243a', .10); wl = tile(K, 'om_qw', 'clay_plaster', 1.7, '#b08a62', .95, 1.6, sat=.8); K.box('om_b', (7, .2, 6), wl, 0, loc=(0, 1.0, 2.0)); br = K.mat('om_lbr', '#8f6a34', .34, 1, bump=(80, .3, .001)); gl = K.mat('om_lgl', '#ffe9c8', .05, Transmission_Weight=1., IOR=1.05); sh = tile(K, 'om_qs', 'weathered_brown_planks', .9, '#8a6a4a', None, 1.); K.box('om_shelf', (2.2, .30, .05), sh, .010, loc=(0, .76, .82)); T = {}; pv = K.empty('om_piv', (0, .36, 2.75)); T['pv'] = pv; lt = K.empty('om_lt', (0, 0, -1.02), par=pv)
    for i in range(20): q = ring(K, 'om_lk', .0135, .0030, br, 1., 32, par=pv, loc=(0, 0, -.022 - .0405 * i), rot=(math.pi / 2, 0, (i % 2) * math.pi / 2)); q.scale = (1, 1.75, 1)
    K.lathe('om_top', [(0, .150), (.010, .148), (.013, .132), (.030, .120), (.052, .100), (.084, .078), (.088, .070), (.080, .068), (0, .066)], br, 96, par=lt); ring(K, 'om_hr', .018, .003, br, par=lt, loc=(0, 0, .166), rot=(math.pi / 2, 0, 0)); K.lathe('om_bot', [(0, -.135), (.060, -.135), (.086, -.125), (.088, -.112), (.074, -.104), (0, -.102)], br, 96, par=lt); g = K.lathe('om_gls', [(.062, -.103), (.068, -.02), (.062, .068)], gl, 80, par=lt); g.visible_shadow = False
    for i in range(6): a = i * math.pi / 3 + .3; tube(K, 'om_pt', [(.078 * math.cos(a), .078 * math.sin(a), q) for q in (-.112, .074)], .0042, br, par=lt)
    for q in (-.04, .02): ring(K, 'om_hp', .078, .0022, br, par=lt, loc=(0, 0, q))
    K.lathe('om_cd', [(0, -.102), (.020, -.102), (.020, -.045), (.016, -.040), (0, -.042)], K.mat('om_wax', '#efe0c0', .6, Subsurface_Weight=.3), 48, par=lt); T['f'] = flame_(K, (0, 0, -.036), lt, 1.15); T['p'] = K.point((0, 0, .004), 26, '#ffa552', .010, par=lt); T['jars'] = []
    pot = [K.mat('om_jr%d' % i, c, .75, bump=(24, .5, .004)) for i, c in enumerate(('#a4643f', '#8a5236', '#b98a5c'))]
    for i, (x0, s, m) in enumerate(((-.58, 1.0, 0), (-.30, .72, 1), (.42, 1.15, 2), (.74, .8, 0))): e = K.empty('om_jar', (x0, .74, .845)); K.lathe('om_j', [(0, 0), (.055, 0), (.085, .04), (.105, .10), (.090, .165), (.048, .200), (.044, .220), (.058, .236), (.052, .238), (.038, .222), (0, .205)], pot[m], 72, par=e); e.scale = (s,) * 3; T['jars'].append(e)
    T['fall'] = []; r = np.random.default_rng(6); gm = K.mat('om_grit', '#c49a6c', .95)
    for i in range(70): o = K.mesh('om_g', [(q * r.uniform(.6, 1.4)) * .0055 * r.uniform(.4, 1.3) for q in np.array([(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)], gm, smooth=False); T['fall'].append((o, r.normal(.2, .22) if i % 3 else r.uniform(-.8, .8), r.uniform(.2, .85), r.uniform(0, 1), r.uniform(.5, 1)))
    return T
@stage
def desk(b, K):
    """A table by an evening window: an open book whose letters go, and, on a closed one, somebody's glasses."""
    import json; J = json.load(open(os.path.join(D, '..', 'noor-films', 'scripts', 'days-4.json'))); tx = ' '.join(l[1] for q in (2, 5, 6, 0, 7) for l in J['beats'][q]).replace('ﷺ', '').replace('.', '').replace(':', ''); A, rest = letters(tx, 900, 1300, 64, 'NotoNaskhArabic-arabic.woff2', 9); B, _ = letters(rest, 900, 1300, 64, 'NotoNaskhArabic-arabic.woff2', 9)
    K.world('#2a3c58', .16); wd = tile(K, 'om_dk', 'wood_table_worn', 1.1, '#7a5236', None, 1.); K.box('om_t', (3, 2, .06), wd, .01, loc=(0, .3, -.03)); K.box('om_b', (6, .2, 5), tile(K, 'om_dw', 'worn_plaster_wall', 2.2, '#7f6c56', .95, 1., sat=.7), 0, loc=(0, 1.6, 1.)); T = {'open': K.empty('om_open'), 'shut': K.empty('om_shut')}
    PM = [paperm(K, 'om_pl', B, (.135, .195)), paperm(K, 'om_pr', A, (.135, .195))]; T['fade'] = [m.node_tree.nodes['FADE'].inputs[0] for m in PM]; e = K.empty('om_bk', (0, .10, .001), par=T['open']); e.scale = (1.5,) * 3; e.rotation_euler = (0, 0, .10); openbook(K, e, PM)
    c = K.empty('om_cl', (0, .12, 0), par=T['shut']); c.rotation_euler = (0, 0, .32); le = tile(K, 'om_dl', 'brown_leather', .4, '#5a3a26', .5, 1.); K.box('om_pgs', (.150, .212, .036), K.mat('om_pgsm', '#d9c9a4', .9, bump=(700, .6, .001)), .002, loc=(0, 0, .023), par=c); [K.box('om_cv', (.160, .224, .005), le, .002, loc=(0, 0, z), par=c) for z in (.0025, .0435)]; K.box('om_sp', (.008, .224, .046), le, .003, loc=(-.079, 0, .023), par=c); [K.box('om_rb', (.010, .224, .003), le, .0014, loc=(-.082, 0, .012 + q * .011), par=c) for q in range(0)]
    g = K.empty('om_sg', (.006, -.030, .0465), par=c); g.scale = (1.18,) * 3; g.rotation_euler = (0, 0, -.55); specs(K, g); clay = K.mat('om_dclay', '#b5653f', .8, bump=(60, .3, .002)); T['oil'] = oil(K, (-.25, .30, 0), clay, .25)
    src = np.array((2.1, -.5, 1.5)); T['win'] = K.area(src, (0, .1, 0), .22, 26, '#ffb673'); K.area((-1.4, -1.2, 1.4), (0, .1, 0), 1.2, 5, '#6f8fc4'); return T
@stage
def loud(b, K):
    """A microphone under one hard light, and nobody."""
    K.world('#101a2a', .06); ch = K.mat('om_chr', '#c9ccd2', .16, 1); bk = K.mat('om_blk2', '#141417', .45, .2, bump=(300, .2, .0006)); T = {}; e = K.empty('om_mic', (0, 0, 1.45)); e.rotation_euler = (.62, 0, .55)
    def net(n, l, p):
        c = n.new('ShaderNodeTexCoord'); W = [n.new('ShaderNodeTexWave') for _ in range(2)]
        for q, d in zip(W, ('X', 'Y')): q.bands_direction = d; q.inputs['Scale'].default_value = 38; m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (2, 1, 1); l.new(c.outputs['UV'], m.inputs[0]); l.new(c.outputs['Object'], q.inputs['Vector']); q.inputs['Scale'].default_value = 130
        m = n.new('ShaderNodeMath'); m.operation = 'MAXIMUM'; l.new(W[0].outputs['Fac'], m.inputs[0]); l.new(W[1].outputs['Fac'], m.inputs[1]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#0a0a0c'); r.color_ramp.elements[1].color = lin('#d4d6da'); r.color_ramp.elements[0].position = .55; r.color_ramp.elements[1].position = .8; l.new(m.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); q = n.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .9; q.inputs['Distance'].default_value = .0014; l.new(m.outputs[0], q.inputs['Height']); l.new(q.outputs[0], p.inputs['Normal'])
    t = np.linspace(0, math.pi * .80, 40); K.lathe('om_head', [(.0265 * math.sin(a), .012 + .0285 * math.cos(a)) for a in t], K.mat('om_net', '#c0c2c8', .28, 1, tex=net), 96, par=e); K.lathe('om_band', [(.0262, .006), (.0282, .008), (.0282, .015), (.0262, .017)], ch, 96, par=e); K.lathe('om_body', [(.0165, -.010), (.0215, -.016), (.0225, -.030), (.0180, -.075), (.0140, -.165), (.0125, -.190), (0, -.192)], bk, 80, par=e); K.lathe('om_clip', [(.0165, -.120), (.0205, -.122), (.0215, -.155), (.0185, -.158)], bk, 60, par=e)
    d = e.rotation_euler.to_matrix() @ mathutils.Vector((0, 0, -1)); c = np.array((0, 0, 1.45)) + np.array(d) * .140; tube(K, 'om_armm', [c, c + (0, .012, -.030), c + (0, .015, -.10)], .008, bk); c = c + (0, .015, -.09); K.lathe('om_pole', [(.0085, -1.3), (.0085, 0), (.013, .002), (.013, .03), (0, .032)], ch, 40, loc=c); K.lathe('om_grip', [(.0125, -.42), (.0150, -.41), (.0150, -.36), (.0125, -.35)], bk, 40, loc=c)
    tube(K, 'om_wire', [np.array((0, 0, 1.45)) + np.array(d) * .19, np.array((0, 0, 1.45)) + np.array(d) * .23, c + (.03, .06, -.10), c + (.05, .03, -.34), c + (.015, .02, -.62), c + (.02, .0, -1.1)], .0032, bk); src = np.array((-1.1, 1.3, 3.2)); L = b.data.lights.new('om_sp', 'SPOT'); L.energy = 1100; L.color = lin('#fff1dc')[:3]; L.spot_size = math.radians(24); L.spot_blend = .4; L.shadow_soft_size = .03; o = K.add('om_sp', L, loc=src); o.rotation_euler = (mathutils.Vector((0, 0, 1.4)) - mathutils.Vector(src)).to_track_quat('-Z', 'Y').to_euler()
    K.area((.8, -1.0, 1.75), (0, 0, 1.42), .25, 26, '#ffd2a0'); K.area((-.9, -.5, 1.3), (0, 0, 1.42), .4, 9, '#8fb0ea'); m = shaft(K, 'om_shaft4', '#fff0d8', .035, 1.); dv = np.array((0, 0, 1.4)) - src; beam(K, m, src, dv, 4.2, .95, (0, -3, 1.4)); K.box('om_b', (8, .2, 6), K.mat('om_curt', '#3a1512', .95, bump=(3, .6, .05)), 0, loc=(0, 3.4, 2)); dust(K, '#ffe8c4', 120, (-.8, -.4, 1.1), (.5, 1.2, 2.6), 5, .0016, 1.2); return T
@stage
def old(b, K):
    """The corner of the oldest one in the family: a rocking chair, a blanket, tea, the last sun of the day."""
    K.world('#3a4a62', .16); wl = tile(K, 'om_ow', 'beige_wall_001', 2.2, '#b59a78', .95, 1.); fl = tile(K, 'om_of', 'old_wooden_floor_01', 2.0, '#a0714a', None, 1.); K.box('om_f', (8, 8, .1), fl, 0, loc=(0, 0, -.05)); K.box('om_b', (8, .2, 5), wl, 0, loc=(0, 1.3, 2.5)); K.box('om_sk', (8, .03, .12), K.mat('om_wh', '#e0d4bf', .5), .006, loc=(0, 1.19, .06)); T = {}
    ch = prop(K, 'Rockingchair_01'); o = K.add('om_rock', ch, loc=(.10, .35, 0), rot=(0, 0, -.42)); T['rock'] = o; tb = prop(K, 'round_wooden_table_01'); q = .42 / max(tb['size'][:2]); t = K.add('om_tb', tb, loc=(-.62, .55, 0)); t.scale = (q, q, .52 / tb['size'][2]); gl = K.mat('om_tg', '#ffffff', .02, Transmission_Weight=1., IOR=1.45); tea = K.mat('om_tea', '#a8481a', .03, Transmission_Weight=1., IOR=1.33); K.lathe('om_gls', [(0, 0), (.020, 0), (.024, .010), (.021, .040), (.028, .085), (.0265, .085), (.0195, .040), (.0215, .008), (0, .006)], gl, 64, loc=(-.68, .50, .521)); K.lathe('om_teaw', [(0, .007), (.0212, .008), (.0193, .040), (.0245, .070), (0, .070)], tea, 64, loc=(-.68, .50, .521)); K.lathe('om_sau', [(0, 0), (.030, 0), (.050, .007), (.049, .009), (.029, .003), (0, .003)], K.mat('om_por', '#efe6d6', .25, Coat_Weight=.6), 80, loc=(-.68, .50, .517)); g = K.empty('om_sg', (-.55, .60, .522)); g.scale = (1.3,) * 3; g.rotation_euler = (0, 0, .5); specs(K, g)
    src = np.array((-3.4, -2.9, 3.0)); L = b.data.lights.new('om_win', 'SPOT'); L.energy = 3000; L.color = lin('#ffb868')[:3]; L.spot_size = math.radians(38); L.spot_blend = .15; L.shadow_soft_size = .05; o = K.add('om_win', L, loc=src); to = np.array((.05, .8, .85)); o.rotation_euler = (mathutils.Vector(to) - mathutils.Vector(src)).to_track_quat('-Z', 'Y').to_euler(); dv = to - src; R_ = np.cross(dv, (0, 0, 1)); R_ /= np.linalg.norm(R_); U_ = np.cross(R_, dv); U_ /= np.linalg.norm(U_); fr = K.mat('om_ofr', '#000000', 1); M = mathutils.Matrix((R_, dv / np.linalg.norm(dv), U_)).transposed().to_euler()
    for w_, h_, x, z in ((.05, 2.4, 0, 0), (2.4, .05, 0, .12), (.8, 2.4, -.83, 0), (.8, 2.4, .83, 0), (2.4, .8, 0, .98), (2.4, .8, 0, -.98)): bx = K.box('om_bar', (w_, .02, h_), fr, 0, loc=src + dv * .36 + R_ * x + U_ * z); bx.rotation_euler = M; bx.visible_camera = False  # the window whose panes one sees on the wall
    T['win'] = L; K.area((2.6, -2.2, 2.2), (0, .8, .8), 1.8, 22, '#6f8fc4'); return T
@stage
def end(b, K):
    """The last hour: a plain that cracks, a sky that tears along the horizon, and one young palm. The only light is the tear."""
    T = {}; Wd = b.data.worlds.new('om_endw'); b.context.scene.world = Wd; Wd.use_nodes = True; n, l = Wd.node_tree.nodes, Wd.node_tree.links; bg = n['Background']; N = n.new
    w, h = 2048, 1024; V_, U = np.meshgrid((np.arange(h) + .5) / h, (np.arange(w) + .5) / w, indexing='ij'); az = -(U - .5) * 2 * math.pi - math.pi / 2; az = (az + math.pi) % (2 * math.pi) - math.pi; el = (.5 - V_) * math.pi; X = np.cos(el) * np.cos(az) * 3 + 9; Y = np.cos(el) * np.sin(az) * 3 + 9; Z = np.sin(el) * 3
    k1 = noise(X + 1.7 * Z, Y - 2.6 * Z, 11, 7, .55); k2 = noise(X * 2.1 + 3 * Z, Y * 2.1 + 2 * Z + 3 * k1, 12, 7, .55); cl = np.clip(.55 * k1 + .45 * k2, 0, 1); near = np.exp(-(az / 1.0) ** 2) * np.exp(-np.clip(el, 0, 2) / .30); top = np.clip(el / .7, 0, 1)
    base = np.stack([(.050 + .10 * cl) * (1 - .55 * top) + .62 * near * cl ** 1.6 * 1.5, (.048 + .085 * cl) * (1 - .5 * top) + .20 * near * cl ** 2. * 1.5, (.062 + .11 * cl) * (1 - .45 * top) + .06 * near * cl ** 2], -1)
    line = .150 + .055 * (noise(az * 2.2 + 20, az * 0 + 3, 5, 6, .6) - .5) * 4 + .02 * az; wd = .0125 * np.exp(-(az / .75) ** 2) * (.35 + 1.5 * noise(az * 7 + 30, az * 0 + 8, 6, 5, .6)); core = np.exp(-np.abs((el - line) / np.maximum(wd, 1e-5)) ** 1.6) * (np.abs(az) < 1.5)
    for a0, s, ln in ((-.30, .55, .34), (.08, -.35, .22), (.42, .8, .26), (.66, -.4, .15)): e0 = np.clip((el - .150) / ln, 0, 1.4); c = a0 + s * (el - .15) * .35 + .05 * (noise(el * 14 + 7, el * 0 + a0 * 9 + 20, 9, 5, .6) - .5) * 3; core = np.maximum(core, np.exp(-np.abs((az - c) / (.0050 * np.clip(1 - e0, 0, 1) + 1e-5)) ** 1.5) * (el > line) * (1 - np.clip(e0, 0, 1)) * .55)
    import cv2; glow = cv2.GaussianBlur(core.astype(np.float32), (0, 0), 16) * 3.2 + cv2.GaussianBlur(core.astype(np.float32), (0, 0), 55) * 4.; glow = np.clip(glow * (.55 + .9 * cl), 0, 1); srgb = lambda q: (np.clip(np.where(q < .0031308, q * 12.92, 1.055 * np.maximum(q, 1e-9) ** (1 / 2.4) - .055), 0, 1) * 255).astype(np.uint8)
    a = [N('ShaderNodeTexEnvironment') for _ in range(3)]
    for q, i in zip(a, (srgb(base * .55), srgb(np.repeat(core[..., None], 3, 2)), srgb(np.repeat(glow[..., None], 3, 2)))): q.image = K.image(i, 'om_sky')
    def mul(q, c, s): x = N('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = tuple(float(v) * s for v in lin(c)[:3]); l.new(q.outputs[0], x.inputs[0]); return x
    A, B, C = mul(a[0], '#ffffff', 1.), mul(a[1], '#ffe3b0', 16.), mul(a[2], '#ff7a35', 2.2); s1, s2 = N('ShaderNodeVectorMath'), N('ShaderNodeVectorMath'); l.new(A.outputs[0], s1.inputs[0]); l.new(B.outputs[0], s1.inputs[1]); l.new(s1.outputs[0], s2.inputs[0]); l.new(C.outputs[0], s2.inputs[1]); T['pw'] = [(q, tuple(q.inputs[1].default_value)) for q in (B, C)]
    # a quiet morning for the same field: the sky heals
    tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sp.inputs[0]); rp = N('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].color = lin('#ffd2a0'); e[1].color = lin('#3a5f8e'); e[1].position = .75; e.new(.12).color = lin('#e0b9a0'); e.new(.32).color = lin('#7f9dbd'); l.new(sp.outputs['Z'], rp.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(s2.outputs[0], mx.inputs[6]); l.new(rp.outputs[0], mx.inputs[7]); T['calm'] = mx.inputs[0]; T['calm'].default_value = 0; l.new(mx.outputs[2], bg.inputs[0])
    def ht(x, y):
        r_ = np.hypot(x, y + .2); c = np.abs(x - .9 - .55 * np.sin(y * .7) - .9 * (noise(y * .9 + 4, y * 0 + 5, 7, 5) - .5)); d = np.abs(x + 1.3 + .22 * y - 1.1 * (noise(y * .7 + 14, y * 0 + 2, 17, 5) - .5)); fis = -.55 * np.exp(-(c / (.045 + .012 * np.clip(y, 0, 12))) ** 2) - .35 * np.exp(-(d / (.03 + .010 * np.clip(y, 0, 12))) ** 2); z = .16 * (noise(x * .5, y * .5, 3, 6) - .5) * np.clip(r_ / 2.5, .25, 1) + fis; mt = 95 * noise(x / 190 + 3, y / 190 + 1, 23, 7, ridge=True) ** 1.4 * np.clip((np.hypot(x, y) - 160) / 420, 0, 1); return z + mt
    T['ht'] = ht; q = np.concatenate([-np.geomspace(1400, 5, 110), np.linspace(-4.95, 4.95, 420), np.geomspace(5, 1400, 110)]); q2 = np.concatenate([np.linspace(-4, 9, 460), np.geomspace(9.05, 1500, 170)]); x, y = np.meshgrid(q, q2); K.grid('om_plain', x, y, ht(x, y), tile(K, 'om_mud', 'mud_cracked_dry_03', 1.35, '#a98a70', .95, 1.6))
    # the hole, the heap beside it, the young palm lying and standing, the spade
    soil = tile(K, 'om_soil', 'farm_soil', .8, '#b08562', .95, 1.6); wet = tile(K, 'om_wet', 'farm_soil', .8, '#4a3222', .38, 1.6); r = np.random.default_rng(5); g0 = float(ht(np.array([0.]), np.array([0.]))[0]); T['g0'] = g0
    def mound(name, R_, hh, x0, y0, m, hole=0., seed=1): a, t = np.meshgrid(np.linspace(0, 2 * math.pi, 90), np.linspace(0, 1, 40)); rr = R_ * t * (1 + .10 * np.sin(3 * a + seed) + .06 * np.sin(5 * a + 2 * seed)); xx, yy = rr * np.cos(a), rr * np.sin(a); zz = hh * np.exp(-(t / .55) ** 2 * 1.2) - hole * np.exp(-(t / .42) ** 4) + .030 * (noise(xx * 14 + 5, yy * 14 + 5, seed, 5) - .5) - .02 * t ** 4 + .004; return K.grid(name, xx, yy, zz, m, loc=(x0, y0, g0))
    T['dry'] = [mound('om_dug', .34, .055, 0, 0, soil, .26, 2), mound('om_heap', .26, .13, .40, .14, soil, 0, 3)]; T['set'] = [mound('om_set', .33, .065, 0, 0, soil, .0, 4)]; T['wet'] = [mound('om_wets', .30, .062, 0, 0, wet, .0, 4)]; [setattr(o.location, 'z', o.location.z + .004) for o in T['wet']]
    leaf = K.mat('om_leaf', '#5d8f34', .42, Subsurface_Weight=.35, Subsurface_Radius=(.012, .02, .004), Subsurface_Scale=.4, Transmission_Weight=.12); bark = K.mat('om_fib', '#7a5a3a', .95, bump=(140, .9, .003)); bur = tile(K, 'om_bur', 'rough_linen', .16, '#9a7a50', rough=.98, bump=1.6); hemp = K.mat('om_hemp', '#c2a06a', .95, bump=(300, .8, .002))
    T['up'] = K.empty('om_up', (0, 0, g0 + .055)); shoot_(K, T['up'], leaf, bark); T['ly'] = K.empty('om_ly', (-.28, -.16, g0 + .070)); i = K.empty('om_in', (0, 0, 0), par=T['ly']); shoot_(K, i, leaf, bark); a, t = np.meshgrid(np.linspace(0, 2 * math.pi, 80), np.linspace(0, math.pi, 50)); q = .066 * (1 + .07 * np.sin(5 * a + 3 * t) * np.sin(t) + .10 * (noise(a * 1.9, t * 3, 7, 4) - .5) * np.sin(t)); K.grid('om_ball', q * np.sin(t) * np.cos(a), q * np.sin(t) * np.sin(a), -.058 + 1.02 * q * np.cos(t), bur, par=i); [ring(K, 'om_tw', .0275 - .003 * j, .0024, hemp, par=i, loc=(0, 0, .006 + .006 * j), rot=(.10 * j, .08, 0)) for j in range(3)]
    for rz in (0, 1.57): o = ring(K, 'om_tw2', .0675, .0022, hemp, par=i, loc=(0, 0, -.058), rot=(math.pi / 2, 0, rz)); o.scale = (1, 1, 1)
    T['ly'].rotation_euler = (0, 1.05, 2.55); T['sp'] = K.add('om_spd', prop(K, 'rusted_spade_01'), loc=(.62, .02, g0 - .13), rot=(.16, -.20, .5)); T['sl'] = K.add('om_spl', T['sp'].data, loc=(.24, -.34, g0 + .035), rot=(math.pi / 2 - .06, .05, 1.15)); print('spade', list(T['sp'].data['size']))
    RK = [q for q in (prop(K, z) for z in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if q]; T['st'] = []
    for j in range(230): rr = .55 + 13 * r.random() ** 1.7; a = r.uniform(.15, math.pi - .15) if j > 40 else r.uniform(0, 6.3); x0, y0 = rr * math.cos(a), rr * math.sin(a); s = r.uniform(.018, .075) * (1 + rr * .22); z0 = float(ht(np.array([x0]), np.array([y0]))[0]); o = K.add('om_st', RK[j % 3], loc=(x0, y0, z0 - s * .12), rot=tuple(r.uniform(0, 6, 3))); o.scale = (s / max(RK[j % 3]['size']),) * 3; T['st'].append((o, z0 - s * .12, r.uniform(0, 6), .018 + .5 * s * r.random()))
    T['key'] = K.area((.8, 6.5, 1.9), (0, 0, .15), 3.2, 420, '#ffa968', .5); T['fill'] = K.area((-1.3, -1.9, .9), (0, 0, .15), 1.2, 5, '#a8b0cc'); T['sun'] = K.sun((.5, -.75, -.42), 0, '#ffd2a0', .01); T['emb'] = dust(K, '#ff9a4a', 260, (-3, -.8, 0), (3, 6, 3.2), 9, .0050, 5.); return T
@stage
def under(b, K):
    """Under the field: the roots go down, further than the leaves go up."""
    K.world('#c9b9a4', .8); W = b.data.worlds; n = b.context.scene.world.node_tree.nodes; l = b.context.scene.world.node_tree.links; tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sp.inputs[0]); rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].color = lin('#ffcf9c'); e[1].color = lin('#2f5486'); e[1].position = .6; e.new(.12).color = lin('#d3ad9c'); e.new(.30).color = lin('#6f90b4'); l.new(sp.outputs['Z'], rp.inputs[0]); l.new(rp.outputs[0], n['Background'].inputs[0])
    x, z = np.meshgrid(np.linspace(-2.2, 2.2, 700), np.linspace(-2.6, 0, 420)); q = noise(x * 2.2 + 5, z * 2.2 + 9, 3, 7); q2 = noise(x * 9 + 5, z * 9 + 30, 4, 5); y = .10 * (q - .5) * 2 + .035 * (q2 - .5) + .05 * np.exp(z / .05); K.grid('om_cut', x, y, z + .012 * (noise(x * 6, x * 0, 8, 4) - .5) * np.exp(z / .1), tile(K, 'om_cuts', 'farm_soil', 1.1, '#a87a56', .95, 2.)); X, Y = np.meshgrid(np.linspace(-9, 9, 300), np.concatenate([np.linspace(.03, 1, 60), np.geomspace(1.02, 60, 80)])); K.grid('om_top', X, Y, .010 + .05 * (noise(X * 1.6, Y * 1.6, 6, 5) - .5) * np.clip(Y / .3, 0, 1), tile(K, 'om_tops', 'farm_soil', 1.6, '#c69a72', .95, 1.2)); r = np.random.default_rng(12); RK = [q for q in (prop(K, z) for z in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if q]
    for i in range(60): s = r.uniform(.03, .13) * (1 + (i < 6)); o = K.add('om_ps', RK[i % 3], loc=(r.uniform(-1, 1), r.uniform(.0, .06), -r.uniform(.12, 2.3)), rot=tuple(r.uniform(0, 6, 3))); o.scale = (s / max(RK[i % 3]['size']),) * 3
    leaf = K.mat('om_leaf2', '#5d8f34', .42, Subsurface_Weight=.35, Subsurface_Radius=(.012, .02, .004), Subsurface_Scale=.4, Transmission_Weight=.12); bark = K.mat('om_fib2', '#7a5a3a', .95, bump=(140, .9, .003)); e = K.empty('om_up2', (0, -.03, .012)); e.scale = (1.15,) * 3; shoot_(K, e, leaf, bark); rm = K.mat('om_root', '#d8b98c', .75, bump=(80, .6, .003), Subsurface_Weight=.15); T = {'r': []}
    for i in range(17):
        L_ = r.uniform(.7, 1.75) if i else 2.1; a = 0 if i == 0 else r.uniform(-1.15, 1.15); p = np.array((r.normal(0, .012), -.035, .0)); d = np.array((math.sin(a), 0, -math.cos(a))); P = [p.copy()]; m = 26
        for j in range(m): d = d + np.array((r.normal(0, .22), 0, -.09)); d /= np.linalg.norm(d); p = p + d * L_ / m; P.append(np.array((p[0], float(np.interp(p[0], x[0], y[np.argmin(np.abs(z[:, 0] - p[2]))])) - .004 if p[2] < -.02 else -.035, p[2])))
        c = tube(K, 'om_rt', P, .0088 if i == 0 else r.uniform(.0035, .0062), rm); c.data.splines[0].use_endpoint_u = True; [setattr(q, 'radius', max(.12, 1 - .9 * j / m)) for j, q in enumerate(c.data.splines[0].points)]; T['r'].append((c.data, r.uniform(0, .18), r.uniform(.6, .95) if i else 1.))
        for g in range(9):
            j = int(r.integers(4, m - 2)); s0 = P[j]; sd = r.choice([-1, 1]); q3 = [s0]; dd = np.array((sd * .9, 0, -.5)); ll = r.uniform(.08, .26)
            for _ in range(8): dd = dd + np.array((r.normal(0, .3), 0, -.08)); dd /= np.linalg.norm(dd); w = q3[-1] + dd * ll / 8; q3.append(np.array((w[0], float(np.interp(w[0], x[0], y[np.argmin(np.abs(z[:, 0] - w[2]))])) - .003, w[2])))
            c = tube(K, 'om_rt', q3, .0019, rm, res=3); [setattr(q, 'radius', max(.15, 1 - .9 * j_ / 8)) for j_, q in enumerate(c.data.splines[0].points)]; t0 = T['r'][-(g + 1)]; T['r'].append((c.data, t0[1] + (t0[2] - t0[1]) * j / m, min(1., t0[1] + (t0[2] - t0[1]) * j / m + .22)))
    K.sun((.55, .62, -.55), 4.2, '#ffd9ac', .012); K.area((-1.2, -2.4, .9), (0, 0, -.7), 1.2, 60, '#ffcf9a'); return T
@stage
def pool(b, K):
    """A garden and a fire on the shore of still water, and in the water each is the other: what stands above is seen by the eye alone, what is mirrored is another thing."""
    import lands; from heavens import Heavens
    RP = load('r_palms'); He = Heavens(K, 1500.); He.set('night', toward=(.2, 1), moon=1.1, moonto=(-.35, .75, -.55), milky=(4.5, 3.679, 3.561)); He.fd.inputs['To Max'].default_value = .10; r = np.random.default_rng(4); T = {'He': He}
    x, y = np.meshgrid(np.concatenate([-np.geomspace(500, 30, 40), np.linspace(-29, 29, 460), np.geomspace(30, 500, 40)]), np.concatenate([np.linspace(-14, 34, 460), np.geomspace(34.5, 900, 70)])); sh = lambda x, y: -.55 + .62 * np.clip((y - 6.2 - .9 * np.sin(x * .35) - 1.4 * (noise(x * .3 + 9, y * 0 + 3, 4, 4) - .5)) / 1.6, 0, 1) ** .7 + .22 * (noise(x * .6, y * .6, 5, 5) - .5) + 46 * np.clip((np.hypot(x, y) - 70) / 420, 0, 1) * noise(x / 60 + 2, y / 60, 9, 6, ridge=True); K.grid('om_shore', x, y, sh(x, y), tile(K, 'om_ps', 'sandy_gravel', 2.2, '#a88a68', .95, 1.2))
    w = K.box('om_water', (900, 60, .02), K.mat('om_wt', '#04070c', .015, bump=(2.2, .05, .02), Specular_IOR_Level=1., IOR=1.6), 0, loc=(0, -22.0, -.10)); hz = (60, 700, '#16283f', .8); tr, lf, dr = K.mat('om_tr', '#7d6248', .95, bump=(9, .8, .03)), K.mat('om_lf', '#5f8a3a', .5, Subsurface_Weight=.1), K.mat('om_dr', '#a98a55', .9); K.mat('date', '#b5712c', .4); PM = [RP.palm(K, 'om_palm%d' % i, h, i + 3, tr, lf, dr) for i, h in enumerate((4.6, 5.8, 3.4))]; b.data.materials['date'].name = 'om_dt'; T['g'], T['f'] = [], []
    FL = [lands.flame(K, 'om_fire%d' % i, power=2.1) for i in range(3)]; T['fm'] = [m for _, m in FL]; sb = prop(K, 'shrub_03'); wb = prop(K, 'wild_rooibos_bush')
    for x0, y0, i, s in ((-1.9, 10.4, 0, 1.), (-3.6, 12.4, 1, 1.), (-.7, 12.9, 2, 1.1), (-5.0, 10.6, 2, 1.2), (-2.6, 14.6, 1, 1.1), (-6.4, 13.8, 0, 1.2), (-.2, 16., 1, .95)): o = K.add('om_p', PM[i], loc=(x0, y0, -.1), rot=(r.normal(0, .05), r.normal(0, .05), r.uniform(0, 6))); o.scale = (s,) * 3; T['g'].append(o)
    for i in range(46):
        q = (sb, wb)[i % 2]
        if q: x0, y0 = r.uniform(-7.5, .3), r.uniform(8.1, 13.5); o = K.add('om_sh', q, loc=(x0, y0, float(sh(np.array([x0]), np.array([y0]))[0]) - .03), rot=(0, 0, r.uniform(0, 6))); s = r.uniform(.35, .95) / max(q['size']); o.scale = (s,) * 3; T['g'].append(o)
    T['g'] += [K.area((-3.6, 7.2, 4.6), (-2.8, 11.5, 1.8), 2.5, 520, '#bcd6ff'), K.area((-5.5, 15.5, 5.), (-2.6, 11., 1.5), 2., 420, '#ffdf9e')]
    def fire(x0, y0, h, i): o = K.add('om_fl%d' % i, FL[i % 3][0], loc=(x0, y0, float(sh(np.array([x0]), np.array([y0]))[0]) - .05), rot=(0, 0, r.uniform(0, 3))); o.scale = (h * .62, h * .62, h); o.visible_shadow = False; T['f'].append(o)
    for i in range(34): u = r.random(); x0 = 3.1 + 5.4 * (u - .5); fire(x0, 9.0 + 2.2 * r.random(), 1.1 + 3.0 * math.exp(-((x0 - 3.1) / 1.7) ** 2) * r.uniform(.6, 1.05), i)
    log = K.mat('om_log', '#1a120d', .9, bump=(20, .8, .02)); [K.lathe('om_lg', [(0, 0), (.10, 0), (.085, 1.6), (0, 1.6)], log, 14, loc=(3.1 + r.uniform(-2.2, 2.2), 9.6 + r.uniform(-.4, 1.0), -.02), rot=(r.uniform(1.2, 1.7), 0, r.uniform(0, 6))) for i in range(16)]; T['fl'] = K.point((3.1, 8.7, 1.5), 1100, '#ff8a3a', .7); T['cool'] = K.area((3.4, 5.5, 6.), (3.1, 11.5, 2.), 3., 1100, '#a9cdff'); b.context.scene.cycles.transparent_max_bounces = 96; [setattr(o, 'visible_glossy', False) for o in b.data.objects if o.type == 'LIGHT']
    # the mirror's own garden and fire: sideways copies, seen only in the water
    T['mg'], T['mf'] = [], []
    for o in T['g']:
        if o.type == 'MESH': c = o.copy(); K.C.objects.link(c); c.location.x += 5.9; T['mg'].append(c)
    for o in T['f']: c = o.copy(); K.C.objects.link(c); c.location.x -= 5.9; c.scale = [q * 1.15 for q in o.scale]; T['mf'].append(c)
    for o in T['g'] + T['f']: o.visible_glossy = False
    for o in T['mg'] + T['mf']: o.visible_camera = o.visible_diffuse = o.visible_shadow = o.visible_transmission = False
    return T
@stage
def mirage(b, K):
    """A lake in the heat that is not there."""
    K.world('#c9b69a', 1.); n = b.context.scene.world.node_tree.nodes; l = b.context.scene.world.node_tree.links; tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sp.inputs[0]); rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].color = lin('#d9b88c'); e[1].color = lin('#2e5a86'); e[1].position = .8; e.new(.06).color = lin('#cdb797'); e.new(.24).color = lin('#7f9db2'); l.new(sp.outputs['Z'], rp.inputs[0]); l.new(rp.outputs[0], n['Background'].inputs[0]); q = np.concatenate([-np.geomspace(2200, 9, 120), np.linspace(-8.9, 8.9, 360), np.geomspace(9, 2200, 120)]); y_ = np.concatenate([np.linspace(-9, 14, 420), np.geomspace(14.1, 3000, 190)]); X, Y = np.meshgrid(q, y_); hz = (90, 1500, '#d3b48c', .92)
    Z = .10 * (noise(X * .7, Y * .7, 4, 6) - .5) + 150 * noise(X / 260 + 2, Y / 260 + 5, 7, 7, ridge=True) ** 1.5 * np.clip((np.hypot(X, Y) - 620) / 900, 0, 1); import lands; K.grid('om_mg', X, Y, Z, lands.ground(K, 'om_mgm', [('mud_cracked_dry_03', 2.4), ('sandy_gravel', 9.)], '#d8b083', haze=hz, bump=.9)); m = K.D.materials.new('om_lake'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; N.remove(p); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .03; g.inputs['Color'].default_value = (.92, .95, 1, 1); t = N.new('ShaderNodeBsdfTransparent'); x = N.new('ShaderNodeMixShader'); v = N.new('ShaderNodeValue'); v.name = 'ON'; c = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.030, .16, 1); L.new(c.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], no.inputs['Vector']); no.inputs['Detail'].default_value = 5; s = N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'], s.inputs[0])
    def mt(op, a, bb): z = N.new('ShaderNodeMath'); z.operation = op; [L.new(h, z.inputs[i]) if hasattr(h, 'links') else setattr(z.inputs[i], 'default_value', h) for i, h in enumerate((a, bb))]; return z.outputs[0]
    d = mt('SQRT', mt('ADD', mt('POWER', mt('DIVIDE', s.outputs['X'], 70.), 2.), mt('POWER', mt('DIVIDE', s.outputs['Y'], 58.), 2.)), 0); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = 1.; r.inputs['From Max'].default_value = .86; L.new(mt('ADD', d, mt('MULTIPLY', mt('SUBTRACT', no.outputs['Fac'], .5), .9)), r.inputs[0]); L.new(mt('MULTIPLY', r.outputs[0], v.outputs[0]), x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(g.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs['Surface']); o = K.grid('om_lake', *np.meshgrid(np.linspace(-110, 110, 3), np.linspace(-90, 90, 3)), np.zeros((3, 3)), m, loc=(4, 92, .20)); o.visible_shadow = False
    RP = load('r_palms'); tr, lf, dr = K.mat('om_tr3', '#6d543d', .95), K.mat('om_lf3', '#4f6a34', .6), K.mat('om_dr3', '#8a6d42', .9); K.mat('date', '#b5712c', .4); PM = [RP.palm(K, 'om_pm%d' % i, h, i + 9, tr, lf, dr) for i, h in enumerate((8., 9.5, 6.5))]; b.data.materials['date'].name = 'om_dt3'; T = {'on': v.outputs[0], 'pm': []}
    for x0, y0, i in ((-14, 141, 0), (-9, 145, 1), (-19, 146, 2), (17, 143, 1), (22, 147, 0), (-5, 150, 2), (12, 149, 2)): T['pm'].append(K.add('om_pp', PM[i], loc=(x0, y0, 0), rot=(0, 0, x0)))
    K.sun((-.55, .35, -.62), 5.2, '#ffe2b8', .01); return T
@stage
def jar(b, K):
    """A clay jar with its side broken out, and the pieces beside it."""
    K.world('#26384f', .12); K.box('om_b', (7, .2, 6), tile(K, 'om_jw', 'worn_plaster_wall', 2.4, '#8a755e', .95, 1.1, sat=.7), 0, loc=(0, 1.3, 2)); K.box('om_f', (7, 5, .1), tile(K, 'om_jf', 'stone_floor', 3.2, '#8f7a62', .85, 1.), 0, loc=(0, -.6, -.05)); r = np.random.default_rng(5); clay = K.mat('om_jclay', '#a8623c', .78, bump=(26, .5, .004))
    q = np.array([(0, .004), (.075, 0), (.105, .02), (.150, .09), (.172, .17), (.160, .25), (.120, .32), (.078, .365), (.066, .395), (.074, .425), (.092, .440)]); t = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); u = np.linspace(0, t[-1], 150); R, Z = np.interp(u, t, q[:, 0]), np.interp(u, t, q[:, 1]); k = np.ones(9) / 9; R[4:-4], Z[4:-4] = np.convolve(R, k, 'valid'), np.convolve(Z, k, 'valid'); A = np.linspace(0, 2 * math.pi, 260, endpoint=False); a, i = np.meshgrid(A, np.arange(150), indexing='ij'); P = np.stack([R[i] * np.cos(a), R[i] * np.sin(a), Z[i]], -1)
    c = np.array((-1.35, .245)); d = np.hypot(((a - c[0] % (2 * math.pi) + math.pi) % (2 * math.pi) - math.pi) * .165, Z[i] - c[1]); w = np.arctan2(Z[i] - c[1], ((a - c[0] % (2 * math.pi) + math.pi) % (2 * math.pi) - math.pi)); edge = .098 + .020 * np.abs(((w * 7 / 6.283 + .2) % 1) * 2 - 1) + .012 * np.abs(((w * 13 / 6.283) % 1) * 2 - 1); gone = d < edge; sect = np.floor((w + math.pi) / 6.284 * 5).astype(int)
    def piece(name, on):
        m = on[:, :-1] & on[:, 1:] & np.roll(on, -1, 0)[:, :-1] & np.roll(on, -1, 0)[:, 1:]; I = np.arange(260 * 150).reshape(260, 150); J = np.roll(I, -1, 0); F = np.stack([I[:, :-1], J[:, :-1], J[:, 1:], I[:, 1:]], -1)[m]; ids, inv = np.unique(F, return_inverse=True); V_ = P.reshape(-1, 3)[ids]; o = None if len(F) < 20 else K.mesh(name, V_ - (V_.mean(0) if name != 'om_whole' else 0), inv.reshape(-1, 4), clay); 
        if o: s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .009; s.offset = -1
        return o, V_
    e, _ = piece('om_whole', ~gone); e.rotation_euler = (0, 0, .35); T = {}
    for j, (x, y, z, rx, ry, rz) in enumerate(((-.05, -.36, .020, 1.52, .10, .4), (.17, -.30, .022, 1.65, -.12, 1.5), (.27, -.13, .020, 1.50, .1, 2.6), (-.24, -.28, .020, 1.60, .06, -.7), (.06, -.50, .018, 1.58, .0, 2.0))): o, _ = piece('om_shard', gone & (sect == j)); o and (setattr(o, 'location', (x, y, z)), setattr(o, 'rotation_euler', (rx, ry, rz)))
    K.area((-1.5, -1.1, 1.7), (0, -.1, .2), .16, 48, '#ffc68c'); K.area((1.8, -1.6, 1.0), (0, 0, .2), 1.2, 5, '#6f8fc4'); return T
@stage
def forty(b, K):
    """A clay wall, and forty strokes in it."""
    K.world('#26384f', .12); wl = tile(K, 'om_fw', 'clay_plaster', 2.4, '#b08c66', .95, .45, sat=.8); r = np.random.default_rng(2); x, z = np.meshgrid(np.linspace(-1.5, 1.5, 1300), np.linspace(0, 2.6, 1100)); y = .012 * (noise(x * 3, z * 3, 5, 5) - .5); n = 0
    for row in range(4):
        for i in range(10): x0 = -.315 + .070 * i + r.normal(0, .004); z0 = 1.37 - .155 * row + r.normal(0, .005); t = r.normal(0, .06); c = x0 + t * (z - z0); h = .050 * r.uniform(.88, 1.1); m = np.clip((h - np.abs(z - z0)) / .008, 0, 1) * np.exp(-((x - c) / .0066) ** 2); y = y + .024 * m - .004 * np.exp(-((x - c - .010) / .004) ** 2) * np.clip((h - np.abs(z - z0)) / .008, 0, 1)
    K.grid('om_wall', x, y, z, wl); T = {}; T['L'] = K.area((-1.5, -.42, 2.25), (.05, 0, 1.10), .07, 60, '#ffc283'); K.area((1.4, -1.8, 1.4), (0, 0, 1.2), 1.4, 3., '#6f8fc4'); return T
@stage
def town(b, K):
    """The city of palms by night (r_palms): the lit windows go out, one after the other."""
    M = load('r_palms'); T = {'S': M.build(b, dict(W=1, H=1)), 'M': M}; [q.inputs['Emission Strength'].__setattr__('default_value', 5.) for q in [b.data.materials['lampm'].node_tree.nodes['Principled BSDF']]]; M.SHOTS.append(M.V('city lit', 'night', ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 1, 0)), (30, 30), (50, 700, '#1c3450', .9), moon=2.6, moonto=(.6, .5, -.55), milky=(5.229, 5.985, 3.294))); return T
@stage
def bed(b, K):
    """The clay room (r_rooms): a bed, moonlight from the door, and a lamp that sinks and goes out."""
    M = load('r_rooms'); S = M.build(b, dict(W=1, H=1)); M.SHOTS.append(M.V('bedgreen lampa!', dict(M.LOW, sky=M.LOW['sky'] * 2.2), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 1, 0)), (30, 30))); return dict(S=S, M=M)
def mv_yard(T, K, k, u):
    for i, p in enumerate(T['pairs']): K.show(p, i < 6 if k.get('all', 1) and not k.get('one') else i == 6)
def mv_lock(T, K, k, u):
    a = ease(.22, .60, u) if k.get('turn') else 1; o = ease(.02, .90, u) if k.get('open') else 0; T['turn'].rotation_euler = (0, a * math.pi / 2, 0); T['ring'].rotation_euler = (0, .10 * math.sin(20 * u) * math.exp(-3 * u) + .08 * a, 0); T['hinge'].rotation_euler = (0, 0, 1.25 * o)
def mv_hours(T, K, k, u):
    f = .06 + .86 * u; T['up'].scale = (1 - .62 * f ** 1.6, 1 - .62 * f ** 1.6, 1 - .93 * f); T['dn'].scale = (.70 + .30 * f, .70 + .30 * f, .10 + .90 * f); m = 60 * 10.15 + (k['run'] * 60 * u ** 2.2 if 'run' in k else u * .08); T['hh'].rotation_euler = (0, m / 720 * 2 * math.pi, 0); T['mm'].rotation_euler = (0, m / 60 * 2 * math.pi, 0); T['sun'].data.energy = 1800 * (1 + (.0 if 'run' not in k else -.55 * (.5 - .5 * math.cos(2 * math.pi * k['run'] * u ** 2.2 / 4))))
def mv_leafs(T, K, k, u):
    t0 = 0.
    for i, (e, p, key_) in enumerate(T['lv']):
        t0 = .05 + .93 * (1 - (1 - i / 16.) ** 1.0) ** .62 if i else .05; x = max(0., (u - t0) * 4.6 / .9); a = min(1., x / .28); key_.value = min(1., x / .15) if x > 0 else .0; f = max(0., x - .20); s = 1 if i % 2 else -1; e.location = (s * (.10 + .05 * (i % 3)) * f + .02 * math.sin(6 * x + i) * a, -.0252 - .0007 * (15 - i) - .10 * a - .34 * f, 1.600 + .05 * a - .10 * f - 1.15 * f * f); e.rotation_euler = (-1.0 * a - 1.9 * f, s * .9 * f, s * (.12 * a + 1.3 * f)); K.show(e, x < 1.05 and i < 15 or i == 15)
def mv_dial(T, K, k, u):
    d = k['days'] * u ** 1.75 + .16; h = d % 1.; el = math.sin(math.pi * h / .74) if h < .74 else 0; a = -math.pi / 2 + math.pi * min(1, h / .74); day = min(1., el * 3.2); s = T['sun']; s.data.energy = 6. * day; w = min(1., el * 1.5); s.data.color = tuple(np.array(lin('#ff9f52')[:3]) * (1 - w) + np.array(lin('#ffe9cc')[:3]) * w); s.rotation_euler = mathutils.Vector((-math.sin(a), .50, -max(.14, el * .62))).to_track_quat('-Z', 'Y').to_euler(); n = T['W'].node_tree.nodes['Background']; n.inputs[1].default_value = mix(.55, .75, day); n.inputs[0].default_value = tuple(np.array(lin('#29467e')) * (1 - day) + np.array(lin('#a9bcd6')) * day)
def mv_quake(T, K, k, u):
    t = u * 1.35; g = min(1., t * 3) * (1 - .35 * u); T['pv'].rotation_euler = (.05 * g * math.sin(t * 9.1), .23 * g * math.sin(t * 6.2 + .4), 0); T['p'].data.energy = 26 * (1 + .10 * math.sin(41 * t) + .07 * math.sin(67 * t))
    for i, e in enumerate(T['jars']): e.rotation_euler = (.018 * g * math.sin(60 * t + i), .028 * g * math.sin(52 * t + 2 * i), 0)
    for o, x, y, p, v in T['fall']: q = (t * v * 1.1 + p) % 1.; o.location = (x, y, 2.9 - 2.4 * q * q); o.hide_render = t < .15 * p
def mv_desk(T, K, k, u):
    K.show(T['open'], not k.get('shut')); K.show(T['shut'], bool(k.get('shut'))); [setattr(q, 'default_value', ease(.42, .95, u)) for q in T['fade']]; e, f, p = T['oil']; v = 1 - ease(.62, .86, u) if k.get('shut') else 1.; K.show(e, bool(k.get('shut'))); f.hide_render = v < .04 or not k.get('shut'); f.scale = (max(.02, v) ** .5,) * 2 + (max(.02, v),); p.data.energy = 5.5 * v if k.get('shut') else 0; T['win'].data.energy = 15 if k.get('shut') else 30
def mv_old(T, K, k, u): T['rock'].rotation_euler = (0, 0, -.42); T['win'].energy = 3000 * mix(1, .55, u)
def mv_end(T, K, k, u):
    c = k.get('calm', 0); T['calm'].default_value = c; st = k.get('st', 'lie'); K.show(T['up'], st in ('set', 'wet')); K.show(T['ly'], st == 'lie'); [K.show(o, st in ('lie', 'hole')) for o in T['dry']]; [K.show(o, st in ('set', 'wet')) for o in T['set']]; [K.show(o, st == 'wet') for o in T['wet']]; K.show(T['sp'], st in ('lie', 'hole') and not k.get('drop')); K.show(T['sl'], bool(k.get('drop'))); K.show(T['emb'], not c); q = k.get('quake', 0.) * (1 - c)
    for o, z, p, a in T['st']: s = math.sin(u * 46 + p); o.location.z = z + q * a * max(0., s) ** 1.5; o.hide_render = bool(k.get('clean')) and abs(o.location.x) < .5 and abs(o.location.y) < .6
    fl = 1 + (.16 * math.sin(u * 31) + .12 * math.sin(u * 53 + 1)) * (q > 0); T['key'].data.energy = 420 * fl * (1 - c); T['fill'].data.energy = mix(24, 2, c); T['sun'].data.energy = 4.5 * c; [setattr(n.inputs[1], 'default_value', tuple(x * fl for x in v)) for n, v in T['pw']]; T['emb'].location = (.35 * u, -.5 * u, .30 * u); T['up'].rotation_euler = (.03 * math.sin(u * 9), .04 * math.sin(u * 7 + 1), .4)
    if st == 'wet': g = ease(.05, .8, u); [setattr(o, 'scale', (.35 + .65 * g,) * 2 + (1.,)) for o in T['wet']]
def mv_under(T, K, k, u):
    for c, a, z in T['r']: c.bevel_factor_end = max(.0001, ease(a * .8, z * .95, .12 + .88 * u))
def mv_pool(T, K, k, u):
    for i, m in enumerate(T['fm']): m.node_tree.nodes['T'].inputs['Location'].default_value = (i * 3.1, .2 * i, -4.6 * u * k.get('secs', 3.) / 3.)
    T['fl'].data.energy = 1500 * (1 + .10 * math.sin(u * 47) + .08 * math.sin(u * 83 + 1))
def mv_mirage(T, K, k, u): T['on'].default_value = 1 - ease(.42, .92, u); [setattr(o, 'hide_render', True) for o in T['pm']]
def mv_peg(T, K, k, u):
    for i, ((q, a), r) in enumerate(zip(T['sw'], T['rot'])): q.rotation_euler = (r[0], r[1] + a * math.exp(-2.2 * u) * math.cos(u * (17 + 2.3 * i) + i), r[2])
def mv_seat(T, K, k, u): T['win'].data.energy = 5200 * mix(*k.get('sun', (1, 1)), u)
def mv_town(T, K, k, u):
    M, S = T['M'], T['S']; M.shot(S, len(M.SHOTS) - 1, u); S['H'].fd.inputs['To Max'].default_value = .09; L = S['G']['lit']; r = np.random.default_rng(5); P = [o.matrix_world.translation for o in L]; seen = T.setdefault('ord', {}); c = np.array(k['keep']); n = min(range(len(L)), key=lambda i: np.linalg.norm(np.array(P[i]) - c)); w = r.random(len(L))
    for i, o in enumerate(L): on = i == n or (u < .06 + .72 * w[i] if k['way'] < 0 else u > .10 + .70 * w[i]); o.hide_render = not on
def mv_bed(T, K, k, u): T['M'].shot(T['S'], len(T['M'].SHOTS) - 1, u)
V(0, 'yard', ((-.55, -4.6, 1.25), (.05, 2.6, 1.55)), ((-.20, -3.9, 1.30), (.05, 2.6, 1.55)), (36, 37), 5.6)                       # 0 inside the first mosque: palm trunks, sand, the sun through the roof
V(1, 'yard', ((.10, -.3, 1.15), (.10, 4.4, .36)), ((.10, .3, 1.05), (.10, 4.4, .28)), (40, 42), 4.)                               # 1 the way in, light on the sand, shoes beside it
V(2, 'yard', ((.75, 1.0, .95), (1.12, 3.0, .02)), ((.45, 1.1, .90), (1.08, 3.0, .0)), (50, 52), 2.8, focus=(1.1, 3.5, .03))                                 # 2 a row of shoes, everybody listens
V(3, 'yard', ((.42, 1.2, .95), (.10, 2.88, .0)), ((.28, 1.45, .88), (.10, 2.92, .0)), (50, 53), 2.8, one=1, focus=(.1, 3.35, .03))                          # 3 one pair of shoes, alone in the light
V(4, 'peg', ((.16, -.92, 1.62), (.0, 0, 1.52)), ((.08, -.80, 1.60), (.0, 0, 1.50)), (52, 54), 4., step=3)                             # 4 a ring of old keys on a nail
V(5, 'seat', ((1.5, -5.6, 1.5), (0, 1.1, 1.75)), ((1.2, -5.0, 1.5), (0, 1.1, 1.70)), (52, 54), 5.6)                                 # 5 the hall is quiet: a chair in the light of one window
V(6, 'seat', ((-1.5, -2.5, .42), (0, 1.1, 1.52)), ((-1.2, -2.25, .40), (0, 1.1, 1.50)), (45, 48), 4., sun=(1., .55), focus=(0, .9, .9))                # 6 the chair from below, nobody in it
V(7, 'town', ((-10, -44, 15), (4.2, 0, 9)), ((-8.6, -41, 14.2), (4.6, 0, 8.6)), (40, 43), 0, step=1, ex=.45, keep=(5.3, -15.9, 2.3), way=-1)       # 7 the windows go out until one is left
V(8, 'lock', ((.12, -.62, 1.10), (.335, 0, 1.135)), ((.16, -.50, 1.06), (.345, 0, 1.115)), (56, 58), 2.8, step=1, turn=1, focus=(.37, -.03, .98))              # 8 the key turns in the lock
V(9, 'lock', ((.40, -3.3, 1.30), (.0, .2, 1.86)), ((.25, -2.8, 1.28), (.0, .3, 1.80)), (42, 43), 4., step=1, open=1, focus=(0, .1, 1.1))            # 9 the door opens, the light comes out
V(10, 'town', ((-8.6, -41, 14.2), (4.6, 0, 8.6)), ((-10, -46, 16), (4, 0, 9)), (43, 40), 0, step=1, ex=.45, keep=(5.3, -15.9, 2.3), way=1)     # 10 one window after the other is lit again
V(11, 'bed', ((-.85, -.72, .98), (.22, .92, .04)), ((-.66, -.52, .92), (.24, .92, .03)), (37, 39), 0, step=2, ex=1.)                       # 11 a bed by night, the lamp beside it goes out
V(12, 'hours', ((-.12, -.82, 1.62), (0, .28, 1.265)), ((.10, -.68, 1.56), (0, .28, 1.25)), (54, 57), 2.8, step=2, ex=.3, focus=(0, .28, 1.15))                        # 12 the hour glass, its sand running out
V(13, 'hours', ((-.25, -1.3, 1.80), (0, .9, 2.12)), ((.05, -.95, 1.88), (0, .9, 2.10)), (52, 54), 4., step=1, run=9)                    # 13 the clock on the wall: its hands begin to run
V(14, 'leafs', ((-.18, -.88, 1.52), (0, 0, 1.60)), ((.06, -.74, 1.52), (0, 0, 1.59)), (45, 47), 4., step=1, focus=(0, -.02, 1.5))                       # 14 a calendar: the days are torn off, faster and faster
V(15, 'dial', ((.45, -1.95, 2.9), (0, .72, 0)), ((-.35, -1.8, 2.95), (0, .72, 0)), (39, 40), 0, step=1, days=5., ex=.45)              # 15 a stick, a ring of stones, and the shadow runs round
V(16, 'quake', ((-.35, -2.0, 1.62), (0, .5, 1.80)), ((.05, -1.8, 1.60), (0, .5, 1.80)), (40, 41), 4., step=1)                       # 16 the ground moves: a lantern swings on its chain
V(17, 'desk', ((-.16, -.44, .60), (0, .21, .02)), ((.05, -.36, .58), (0, .21, .02)), (44, 47), 5.6, step=2, ex=.5, focus=(0, .1, .02))                       # 17 an open book: its letters go
V(18, 'desk', ((.24, -.36, .30), (-.03, .14, .075)), ((.12, -.36, .27), (-.03, .14, .075)), (50, 54), 3.2, step=2, shut=1, ex=.4)              # 18 glasses on a closed book, the lamp goes out
V(19, 'loud', ((.17, -.46, 1.44), (.0, 0, 1.485)), ((.05, -.42, 1.43), (.0, 0, 1.478)), (54, 58), 5.6, focus=(0, -.03, 1.46))                                   # 19 a microphone under one hard light
V(20, 'old', ((-.95, -2.9, 1.25), (-.10, .5, 1.52)), ((-.70, -2.5, 1.2), (-.14, .5, 1.44)), (42, 43), 4., focus=(-.05, .4, .7))                            # 20 the chair of the oldest one, the last sun
V(21, 'end', ((-.25, -2.3, .50), (.05, 6, 1.75)), ((-.10, -1.9, .44), (.05, 6, 1.75)), (34, 35), 5.6, step=1, quake=1., st='lie')            # 21 the sky tears along the horizon, the stones jump
V(22, 'end', ((.9, -3.4, 1.6), (.4, 8, 2.6)), ((.6, -3.2, 1.9), (.4, 8, 3.2)), (30, 30), 0, step=1, quake=1., st='none')                  # 22 the plain is open to the horizon
V(23, 'end', ((-.62, -.98, .27), (-.18, -.02, .36)), ((-.44, -1.02, .25), (-.18, -.02, .37)), (44, 47), 2.8, step=2, quake=.5, st='lie', focus=(-.26, -.12, .1))     # 23 the young palm on the ground, its roots in cloth
V(24, 'end', ((.10, -1.35, .40), (.10, .02, .46)), ((.16, -1.18, .38), (.12, .02, .45)), (40, 42), 4., step=2, quake=.4, st='hole', drop=1, focus=(.1, -.1, .05))          # 24 the hole, the heap, the spade beside them
V(25, 'end', ((-.30, -1.05, .20), (.0, 0, .30)), ((-.16, -.95, .18), (.0, 0, .30)), (42, 45), 2.8, step=2, quake=.4, st='set', clean=1)      # 25 it stands
V(26, 'end', ((.42, -.95, .30), (.0, 0, .34)), ((.30, -.88, .28), (.0, 0, .34)), (42, 45), 2.8, step=2, st='wet', clean=1, quake=.2, focus=(0, 0, .15))         # 26 the earth around it is wet
V(27, 'end', ((-.28, -1.15, .26), (.0, 0, .32)), ((-.12, -1.05, .24), (.0, 0, .32)), (42, 44), 2.8, step=2, st='wet', clean=1, calm=1.)      # 27 the same field on a quiet morning
V(28, 'end', ((.55, -1.25, .36), (.12, -.10, .48)), ((.40, -1.15, .34), (.14, -.10, .47)), (38, 40), 3.2, step=2, st='lie', drop=1, quake=.3, focus=(.24, -.34, .05))  # 28 the spade, let fall
V(29, 'under', ((.0, -2.6, .30), (0, 0, .28)), ((.0, -2.75, .08), (0, 0, .10)), (46, 46), 0, step=2)                                   # 29 the roots go down
V(30, 'hours', ((.22, -1.05, 1.86), (0, .9, 2.10)), ((.10, -.85, 1.86), (0, .9, 2.10)), (54, 58), 4., step=3)                             # 30 the same clock at its own pace
V(31, 'end', ((-1.4, -3.0, 1.1), (-.5, 8, 2.5)), ((-1.1, -2.7, 1.0), (-.4, 8, 2.4)), (32, 33), 0, step=1, quake=1., st='none')                # 31 the plain, from lower down
V(32, 'end', ((.30, -.92, .20), (-.16, .02, .36)), ((.18, -.90, .19), (-.16, .02, .36)), (44, 48), 2.8, step=2, quake=.5, st='lie', focus=(-.26, -.12, .1))          # 32 the young palm, from the other side
V(33, 'end', ((.34, -.78, .20), (.0, 0, .33)), ((.22, -.72, .19), (.0, 0, .33)), (42, 46), 2.8, step=2, quake=.4, st='set', clean=1, focus=(0, 0, .15))       # 33 it stands, closer
V(34, 'end', ((-.20, -.74, .22), (.0, 0, .33)), ((-.08, -.66, .21), (.0, 0, .33)), (44, 47), 2.8, step=2, st='wet', clean=1, quake=.2, focus=(0, 0, .12))      # 34 the wet earth, closer
V(35, 'pool', ((.1, -6.2, 1.7), (.05, 9, 4.6)), ((.1, -5.0, 1.6), (.05, 9, 4.6)), (35, 36), 0, step=1)                                  # 35 a garden and a fire by still water; in the water they have changed places
V(36, 'pool', ((5.0, -3.0, 1.4), (4.1, 9, 3.4)), ((4.7, -2.3, 1.3), (4.0, 9, 3.4)), (45, 46), 0, step=1)                                  # 36 the fire, and cool trees where its light should be
V(37, 'pool', ((-3.2, -6.2, 1.5), (-2.85, 9, 5.0)), ((-3.0, -5.4, 1.4), (-2.85, 9, 5.0)), (41, 42), 0, step=1)                              # 37 the garden, and fire under it
V(38, 'pool', ((.1, -5.2, 1.7), (.05, 9, -4.2)), ((.1, -4.4, 1.6), (.05, 9, -4.2)), (36, 37), 0, step=1, flip=1)                       # 38 the picture turned over: the water stands, the shore hangs
V(39, 'mirage', ((-.5, -8, 7.5), (.5, 90, 14)), ((.3, 8, 6.4), (.5, 90, 14)), (40, 43), 0, step=2)                                      # 39 a lake in the heat, and nearer there is none
V(40, 'jar', ((-.35, -1.75, .85), (.02, -.05, .52)), ((-.12, -1.55, .80), (.02, -.05, .50)), (46, 48), 5.6, focus=(0, -.2, .2))                                     # 40 a broken jar: what is broken, he can't mend
V(41, 'forty', ((-.30, -1.45, 1.42), (0, 0, 1.36)), ((.05, -1.25, 1.36), (0, 0, 1.34)), (46, 48), 4.)                                     # 41 forty strokes in a wall
V(42, 'seat', ((1.0, -3.6, 2.7), (0, 1.1, 1.35)), ((.7, -3.2, 2.5), (0, 1.1, 1.30)), (50, 52), 4., step=2, sun=(1., .12))                  # 42 the great chair, and the light leaves it
V(43, 'pool', ((-1.6, -5.2, 2.1), (.05, 9, 4.7)), ((-.8, -4.4, 1.9), (.05, 9, 4.7)), (35, 36), 0, step=1)                                # 43 the garden and the fire again, nearer
V(44, 'jar', ((.78, -.47, .66), (-.10, -.40, .0)), ((.62, -.45, .56), (-.08, -.40, .0)), (44, 47), 5.6, focus=(.05, -.40, .02))                                     # 44 only the pieces, on the floor
DURATION = EACH * 45
class Stage(Kit):
    """A kit that puts everything into the collection of its place, and can hide a thing with all that hangs on it."""
    def show(k, o, on):
        for q in (o, *o.children_recursive): q.hide_render = not on
def place(S, name):
    b = S['b']; sc = b.context.scene
    if name not in S['P']:
        import time; t0 = time.time(); old, om = set(b.data.objects), set(b.data.materials); K = Stage(b); sc.world = None; T = STAGES[name](b, K); co = b.data.collections.new('om_' + name); sc.collection.children.link(co)
        for o in [o for o in b.data.objects if o not in old]: [c.objects.unlink(o) for c in list(o.users_collection)]; co.objects.link(o)
        for m in b.data.materials:
            if m not in om and not m.name.startswith('om_'): m.name = f'om_{name}_{m.name}'
        T.update(K=K, world=sc.world, cam=sc.camera if sc.camera and sc.camera not in old else None, col=co); S['P'][name] = T; b.context.view_layer.update(); print('place', name, round(time.time() - t0, 1), 's', flush=True)
        if T['cam'] is None: T['cam'] = K.cam(45, 4); sc.collection.objects.unlink(T['cam']); co.objects.link(T['cam'])
    T = S['P'][name]
    if S.get('on') != name: S['on'] = name; [setattr(q['col'], 'hide_render', q is not T) for q in S['P'].values()]; sc.world = T['world']; sc.camera = T['cam']
    return T
def build(bpy, ctx): return dict(b=bpy, P={})
def shot(S, n, u):
    s = SHOTS[n]; T = place(S, s['stage']); K = T['K']; S['b'].context.scene.view_settings.exposure = SETTINGS['exposure'] + s['ex']; f = globals().get('mv_' + s['stage']); f and f(T, K, s['k'], u); e = u * u * (3 - 2 * u) * .4 + u * .6; q = [np.array([mix(x, y, e) for x, y in zip(*p)]) for p in zip(s['a'], s['b'])]; c = T['cam'].data; K.look(T['cam'], tuple(q[0]), tuple(q[1]), roll=math.pi if s['k'].get('flip') else 0, lens=mix(*s['lens'], e)); c.dof.use_dof = s['stop'] > 0; fo = s['k'].get('focus'); c.dof.aperture_fstop = s['stop'] or 8; c.dof.focus_distance = float(np.linalg.norm((np.array(fo) if fo else q[1]) - q[0]))
STEP = {4: 3, 7: 1, 8: 1, 9: 1, 10: 1, 11: 2, 12: 2, 13: 1, 14: 1, 15: 1, 16: 1, 17: 2, 18: 2, 21: 1, 22: 1, 23: 2, 24: 2, 25: 2, 26: 2, 27: 2, 28: 2, 29: 2, 30: 3, 31: 1, 32: 2, 33: 2, 34: 2, 35: 1, 36: 1, 37: 1, 38: 1, 39: 2, 42: 2, 43: 1}  # the same numbers as above, for film.py, which reads them without opening the scene
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
