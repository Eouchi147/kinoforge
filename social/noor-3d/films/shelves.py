"""Bookcases full of old leather books, each with its own height, thickness, colour and gold bands; one mesh for a whole wall. Used by the library and the scholars of The Night of Decree."""
import math
import numpy as np
LEATHER = [(.23, .075, .045), (.30, .13, .06), (.10, .13, .085), (.075, .095, .15), (.36, .22, .11), (.16, .055, .05), (.42, .31, .18), (.12, .085, .06), (.27, .16, .10), (.09, .12, .12)]
def boxes(K, name, B, mat, bevel=0):
    """B: rows of (x, y, z of the middle, size x, y, z); one mesh"""
    B = np.asarray(B, float); c = np.array([[a, b, d] for a in (-.5, .5) for b in (-.5, .5) for d in (-.5, .5)]); V = (B[:, None, :3] + c[None] * B[:, None, 3:6]).reshape(-1, 3); q = np.array([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); return K.mesh(name, V.tolist(), (q[None] + 8 * np.arange(len(B))[:, None, None]).reshape(-1, 4).tolist(), mat, False)
def leather(K):
    def f(n, l, p):
        a = n.new('ShaderNodeAttribute'); a.attribute_name = 'col'; z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 38; z.inputs['Detail'].default_value = 5; m = n.new('ShaderNodeMixRGB'); m.blend_type = 'MULTIPLY'; m.inputs[0].default_value = .75; l.new(a.outputs['Color'], m.inputs[1]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .30; r.color_ramp.elements[0].color = (.42, .42, .42, 1); r.color_ramp.elements[1].position = .62; r.color_ramp.elements[1].color = (1.25, 1.2, 1.15, 1); c = n.new('ShaderNodeTexCoord'); l.new(c.outputs['Object'], z.inputs['Vector']); l.new(z.outputs[0], r.inputs[0]); l.new(r.outputs[0], m.inputs[2]); l.new(m.outputs[0], p.inputs['Base Color'])
    return K.mat('leather', '#6a3a22', .46, bump=(260, .35, .0006), tex=f)
def books(K, rows, seed=1, arc=7, name='books', full=.965, lean=.05, k=1.):
    """rows: (x0, x1, y of the spines, z of the board, room above it); the spines look to -y. Returns the objects"""
    g = np.random.default_rng(seed); V, F, C, GV, GF, sm = [], [], [], [], [], []; a = np.linspace(0, math.pi, arc); n = arc + 2
    for x0, x1, y, z, hi in rows:
        x, run, col, base = x0 + .004, 0, None, 0
        while x < x1 - .02:
            if run <= 0: run = int(g.integers(1, 9)); col = np.array(LEATHER[g.integers(len(LEATHER))]) * g.uniform(.75, 1.25); base = hi * g.uniform(.62, .93); th = g.uniform(.018, .052) * k; nb = int(g.integers(2, 6)); lab = g.random() < .5
            run -= 1; t = th * g.uniform(.86, 1.14); h = min(hi - .012, base * g.uniform(.985, 1.015)); d = h * .62; dy = g.uniform(0, .008); tl = g.uniform(.10, .24) if g.random() < lean else 0.
            if x + t + tl * h > x1: break
            if g.random() > full: x += g.uniform(.01, .05) * k; continue
            P = [(t / 2 - t / 2 * math.cos(q), y + dy - .20 * t * math.sin(q)) for q in a] + [(t, y + dy + d), (0, y + dy + d)]; o = len(V); c = col * g.uniform(.86, 1.12); R = lambda px, py, pz: (x + px + pz * math.sin(tl), py, z + pz * math.cos(tl) + 0 * px)
            V += [R(px, py, 0.) for px, py in P] + [R(px, py, h) for px, py in P]; C += [(*c, 1.)] * (2 * n); F += [(o + i, o + (i + 1) % n, o + n + (i + 1) % n, o + n + i) for i in range(n)] + [tuple(o + n + i for i in range(n))]; sm += [i < arc - 1 for i in range(n)] + [False]
            for b in [(.12 + .76 * i / (nb - 1), .0016) for i in range(nb)] + ([(.60, .0009), (.66, .0009), (.70, .0009), (.63, .0022)] if lab else []):
                o = len(GV); w = [(t / 2 - (t / 2 + .0005) * math.cos(q), y + dy - (.20 * t + .0006) * math.sin(q)) for q in a[1 if b[1] > .001 else 2:-1 if b[1] > .001 else -2]]; m = len(w); GV += [R(px, py, h * b[0] - b[1] / 2) for px, py in w] + [R(px, py, h * b[0] + b[1] / 2) for px, py in w]; GF += [(o + i, o + i + 1, o + m + i + 1, o + m + i) for i in range(m - 1)]
            x += t + tl * h + .0006 + (g.random() < .1) * .002
    o = K.mesh(name, V, F, leather(K), False); at = o.data.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.array(C, np.float32).reshape(-1)); o.data.polygons.foreach_set('use_smooth', sm); q = K.mesh(name + 'g', GV, GF, K.mat('gilt', '#b58a3c', .34, .9), True); return [o, q]
def case(K, x, y, w, h, wood, seed=1, n=6, z0=.45, deep=.34, arc=7, bays=None, full=.965):
    """a wall of shelves: x = its left end, y = where the spines stand; it looks to -y. Turn it with the returned list and put()"""
    bays = bays or max(1, round(w / .95)); b = w / bays; st = (h - z0 - .12) / n; B = [(x + i * b, y + deep / 2 - .03, h / 2, .045, deep + .04, h) for i in range(bays + 1)] + [(x + w / 2, y + deep / 2 - .02, z0 + j * st - .012, w, deep, .026) for j in range(n + 1)] + [(x + w / 2, y + deep, h / 2, w, .02, h), (x + w / 2, y + deep / 2 - .05, h - .02, w + .12, deep + .14, .10), (x + w / 2, y + deep / 2 - .04, h + .05, w + .20, deep + .22, .05), (x + w / 2, y + deep / 2 - .05, z0 / 2 - .02, w, deep + .06, z0 - .02), (x + w / 2, y + deep / 2 - .07, z0 - .03, w + .06, deep + .12, .04)]
    B += [(x + (i + .5) * b, y - .058, z0 / 2, b - .16, .02, z0 - .16) for i in range(bays)]; return [boxes(K, 'case', B, wood)] + books(K, [(x + i * b + .025, x + (i + 1) * b - .025, y, z0 + j * st + .001, st - .03) for i in range(bays) for j in range(n)], seed, arc, full=full)
def turn(L, at, deg):
    """turn what stands round the origin and set it down at at"""
    for o in L: o.rotation_euler.z = math.radians(deg); o.location = at
    return L
