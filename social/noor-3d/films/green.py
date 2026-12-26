"""Green things for the long films: grape vines with real leaves and grapes, round trees and bushes for orchards seen from a distance."""
import math
import numpy as np
import town as T, wear
def mats():
    import cast
    for n, a, b, tr in (('vineleaf', (.085, .165, .030), (.235, .300, .070), .42), ('treeleaf', (.050, .100, .024), (.150, .200, .060), .30), ('oliveleaf', (.100, .125, .070), (.235, .250, .165), .25)):
        x = cast.Net(n, .52); g = x.n('NewGeometry'); c = x.ramp(g.outputs['Random Per Island'], [(0, a), (.82, b), (1., (b[0] * 1.45, b[1] * 1.12, b[2]))]); u = x.n('TexCoord'); w = x.n('TexWave'); w.inputs['Scale'].default_value = 2.2; w.inputs['Distortion'].default_value = .6; x.l(u.outputs['UV'], w.inputs[0]); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(w.outputs[1], .0012), x.p.inputs['Normal']); t = x.n('BsdfTranslucent'); x.l(x.mul(c, (1.25, 1.2, .7)), t.inputs[0]); m = x.n('MixShader'); m.inputs[0].default_value = tr; x.l(x.p.outputs[0], m.inputs[1]); x.l(t.outputs[0], m.inputs[2]); x.l(m.outputs[0], x.t.nodes['Material Output'].inputs[0]); T._t[n] = x.m
    x = cast.Net('grape', .28); g = x.n('NewGeometry'); x.l(x.ramp(g.outputs['Random Per Island'], [(0, (.060, .012, .050)), (.55, (.115, .020, .060)), (1, (.200, .060, .060))]), x.p.inputs['Base Color']); x.p.inputs['Subsurface Weight'].default_value = .35; x.p.inputs['Subsurface Radius'].default_value = (.012, .004, .003); x.p.inputs['Subsurface Scale'].default_value = 1.; x.p.inputs['Specular IOR Level'].default_value = .5; T._t['grape'] = x.m
    x = cast.Net('vinewood', .9); x.l(x.ramp(x.noise(x.rest((1., 1., 1.)), 30, 5), [(.3, (.10, .066, .042)), (.7, (.24, .17, .115))]), x.p.inputs['Base Color']); x.l(x.bump(x.noise(x.rest(), 60, 4), .004), x.p.inputs['Normal']); T._t['vinewood'] = x.m
def leaf(at, d, up, s, m='vineleaf', cup=.16, lobes=5):
    """one leaf: at its stem, pointing along d, its face toward up"""
    d = np.asarray(d, float); d /= np.linalg.norm(d); r = np.cross(d, up); r /= np.linalg.norm(r) + 1e-9; n = np.cross(r, d); a = np.linspace(-math.pi, math.pi, 27)[:-1]; R = (.50 + .12 * np.cos(a * lobes) + .10 * np.cos(a)) * (1 - .55 * np.exp(-((np.abs(a) - math.pi) / .35) ** 2)); V = [np.asarray(at, float)]; U = [(.0, .0)]
    for k in (.55, 1.):
        for q, h in zip(a, R): x, y = k * h * math.cos(q) + .38, k * h * math.sin(q); V.append(np.asarray(at) + s * (x * d + y * r + n * (-cup * (abs(y) ** 1.3 + .7 * x * x) + .02 * math.sin(q * lobes) * k))); U.append((x, y))
    N = 26; F = [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)] + [(1 + i, 1 + N + i, 1 + N + (i + 1) % N, 1 + (i + 1) % N) for i in range(N)]; return (np.array(V), F, [U[i] for f in F for i in f], m)
def sprig(seed, L=1.1, n=20, hang=.35, size=(.085, .15)):
    """a young vine branch lying on something: a stem, leaves on both sides that turn to the light, a tendril"""
    g = np.random.default_rng(seed); k = np.linspace(0, 1, 14); C = np.stack([L * k, .16 * np.sin(k * 4 + seed), .06 * np.sin(k * 5 + seed * 2) - hang * k ** 3], -1); P = [wear.tube(C, .009 * (1.15 - k), 'vinewood', 6)]
    for i in range(n):
        q = (i + .5) / n; c = np.array([np.interp(q, k, C[:, j]) for j in range(3)]); s = 1 if i % 2 else -1; d = np.array([.5 + .5 * g.normal(), s * (.8 + .3 * g.random()), .25 * g.normal() - .15]); e = c + d / np.linalg.norm(d) * g.uniform(.03, .09) + [0, 0, .03]; P += [wear.tube([c, e], .0028, 'vinewood', 4), leaf(e, d, (.25 * g.normal(), .25 * g.normal(), 1), g.uniform(*size), cup=g.uniform(.08, .26))]
    a = np.linspace(0, 11, 40); P.append(wear.tube(np.stack([L * .7 + .02 * a, -.05 - .012 * np.cos(a) * a * .2, -.05 - .012 * a - .012 * np.sin(a) * a * .2], -1), .0016, 'vinewood', 4)); return P
def grapes(at, L=.20, seed=0, r=.0105, lay=False, n=70):
    """a bunch that hangs, or one that lies in a dish"""
    g = np.random.default_rng(seed); O = []; x, y, z = at; a = np.linspace(0, 2 * math.pi, 13)[:-1]; b = np.linspace(.02, math.pi - .02, 8); S = np.array([np.stack([np.sin(v) * np.cos(a), np.sin(v) * np.sin(a), np.full(12, np.cos(v) * 1.14)], -1) for v in b]); C = []
    for i in range(9000):
        if len(C) >= n: break
        q = g.random(); w = L * .30 * (1 - q) ** .55 * (.45 + .55 * min(1, q * 7)); t = g.uniform(0, 6.28); w *= 1 if g.random() < .8 else .5; c = np.array([w * math.cos(t), w * math.sin(t), -L * q]) + g.normal(size=3) * .002
        if lay: c = np.array([c[2] + L / 2, c[0], max(r * .9, c[1] * .55 + r * 1.6)])
        if all(np.sum((c - p) ** 2) > (1.5 * r) ** 2 for p in C): C.append(c)
    for c in C: O.append(wear.grid(S * r * g.uniform(.86, 1.10) + c + [x, y, z], 'grape', True))
    st = [(x, y, z + .05), (x, y, z), (x, y, z - L * .8)] if not lay else [(x + L / 2 + .035, y + .01, z + .022), (x + L / 2, y, z + r * 1.6), (x - L * .3, y, z + r * 1.4)]; O.append(wear.tube(st, .0022, 'vinewood', 5)); return O
def tree(seed, m='treeleaf', n=900, trunk=True, card=.16):
    """a round tree one metre high (scale it): a trunk, and a crown of leaves in clumps"""
    g = np.random.default_rng(seed); P = [wear.tube([(0, 0, -.05), (.02 * g.normal(), .02 * g.normal(), .22), (.05 * g.normal(), .05 * g.normal(), .52)], [.040, .032, .018], 'vinewood', 7)] if trunk else []; K = [(g.normal() * .17, g.normal() * .17, g.uniform(.42, .80) if trunk else g.uniform(.12, .5), g.uniform(.15, .25)) for _ in range(9)]; V = []; F = []; U = []
    for i in range(n):
        x, y, z, r = K[i % 9]; d = g.normal(size=3); d /= np.linalg.norm(d); d[2] = abs(d[2]) if g.random() < .7 else d[2]; c = np.array([x, y, z]) + d * r * g.uniform(.72, 1.); u = np.cross(d, g.normal(size=3)); u /= np.linalg.norm(u); v = np.cross(d, u); s = card * g.uniform(.3, .6); d = d * s * .3; k = len(V); V += [c - u * s, c - v * s * .5 + d, c + u * s, c + v * s * .5 + d]; F.append((k, k + 1, k + 2, k + 3)); U += [(0, .5), (.5, 0), (1, .5), (.5, 1)]
    return P + [(np.array(V), F, U, m)]
def many(K, metas, spots, name='green'):
    """copies of a few meshes: spots = (x, y, z, turn, scale)"""
    O = []
    for i, (x, y, z, a, s) in enumerate(spots): o = K.add(name, metas[i % len(metas)], loc=(x, y, z), rot=(0, 0, a)); o.scale = (s, s, s * (1 + .15 * math.sin(i * 1.7))); O.append(o)
    return O
def mesh(parts, name): o = T.put(parts, name); o.hide_render = True; return o.data
