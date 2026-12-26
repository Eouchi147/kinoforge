"""Today's street, for The Cave: a lit window upstairs ('If someone you love came home, and told you this, what would you say?'), the same street late, in the rain, one lamp and one window still awake ('Have you ever thought that, late at night?'), and full of families in Ramadan ('On a night like this one').
The set is alive_street. Everybody is of today, nameless and seen from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
A = stage.load('street', 'alive_street/blender.py'); SHOTS = stage.shots('cave', 'street'); SETTINGS = A.SETTINGS; S_, bend, HALF = stage.soft, A.bend, A.HALF
def build(bpy, ctx):
    import mathutils; st = A.build(bpy, ctx); s = st['s']; K, T, M, wear = s.K, s.T, s.M, s.wear; g = np.random.default_rng(4); W = st['W'] = T.Winds(); st['mat'] = [m for m in M['lit'] + M['glass']]; em = lambda m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; st['em'] = [(em(m), em(m).default_value) for m in M['lit'] + M['glass']]
    st['pt'] = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type != 'SUN']
    # the window: a real room behind the first floor of the second house on the left
    H = [o for o in bpy.data.objects if o.name.split('.')[0] == 'house']; b = min((o for o in H if o.location.x < bend(o.location.y)), key=lambda o: abs(o.location.y - 9.)); st['b'] = b; bpy.context.view_layer.update(); inv = b.matrix_world.inverted(); z0 = 4.25; best = None
    for o in b.children:
        if o.name.startswith('p') and o.type == 'MESH' and abs(o.dimensions.x - 1.0) < .02 and abs(o.dimensions.z - 1.7) < .02 and abs(o.location.z - z0 - .8) < .05 and (best is None or abs(o.location.x) < abs(best.location.x)): best = o
    x = best.location.x; best.hide_render = True; add = lambda size, at, mat, bev=.004: K.box('r', size, mat, bev, loc=at, par=b); wl = K.mat('roomwall', '#c9a27a', .9); wd = M['crate']
    add((2.6, .06, 2.7), (x, 3.0, z0 + .75), wl); add((.06, 2.8, 2.7), (x - 1.25, 1.65, z0 + .75), wl); add((.06, 2.8, 2.7), (x + 1.25, 1.65, z0 + .75), wl); add((2.6, 2.8, .06), (x, 1.65, z0 + 2.05), K.mat('ceil', '#e2cba8', .9)); add((2.6, 2.8, .06), (x, 1.65, z0 - .7), wd)
    for r in range(3):  # books on the back wall
        add((1.5, .24, .03), (x + .3, 2.85, z0 + .55 + r * .40), wd); q = x - .42
        while q < x + 1.0: w = g.uniform(.03, .06); h = g.uniform(.20, .30); add((w, .17, h), (q + w / 2, 2.84, z0 + .565 + r * .40 + h / 2), K.mat(f'bk{int(g.integers(6))}', ['#7a2f22', '#274a42', '#b98a3a', '#33405f', '#d8c9a8', '#5b3a26'][int(g.integers(6))], .8), .002); q += w + .004
    sh = K.lathe('shade', [(.05, .16), (.17, 0.), (.165, 0.), (.045, .155)], K.mat('shade', '#ffcf8f', .8, emit=2.6), 40); sh.parent = b; sh.location = (x - .25, 1.35, z0 + 1.28); co = K.lathe('cordl', [(.004, .16), (.004, .62)], M['iron'], 6); co.parent = b; co.location = (x - .25, 1.35, z0 + 1.28); st['lamp'] = K.point((x - .25, 1.35, z0 + 1.24), 75, '#ffc27c', .09, par=b)
    B = np.array(b.matrix_world)
    for a_, k in ((-.50, 0), (.16, 1)):  # white curtains, moving a little
        f = T.hanging(x + a_, .46, x + a_ + .34, .46, z0 + 1.66, 1.75, 5, .035, 40 + k, .55, 40, 50); W.add((lambda f: lambda t: (lambda P: P @ B[:3, :3].T + B[:3, 3])(np.asarray(f(t))))(f), 'dye-silkwhite', (1, 4))
    p = s.prop(K, 'potted_plant_01')
    if p: c = K.add('plant', p, par=b, loc=(x + .28, .02, z0 + .02)); c.scale = (.34 / max(p['size']),) * 3
    # the late street: the shops shut, rain in the light of the one lamp that stays on
    st['shut'] = []; metal = K.mat('roller', '#7d8c8f', .5)
    for h in H:
        side = 1 if h.location.x > bend(h.location.y) else -1; fr = [o for o in h.children if o.name.startswith('front')][0]; w = fr.dimensions.x
        if any(o.name.startswith('goods') for o in h.children): x0, x1 = -w / 2 + .55, w / 2 - 1.55; o = K.box('roller', (x1 - x0, .05, 2.75), metal, .004, loc=((x0 + x1) / 2, .02, 1.375), par=h); st['shut'] += [o] + [K.box('rib', (x1 - x0, .02, .035), metal, .008, loc=((x0 + x1) / 2, -.012, .08 + .11 * j), par=h) for j in range(24)]
        for o in h.children:  # what stands in front of the shop is taken in at night
            if o.name.startswith(('goods', 'p')) and o.type == 'MESH' and o.location.y < -.05 and o.location.z < 3.4 and any(z.name.startswith('goods') for z in h.children) and not o.name.startswith('plant') and (o.name.startswith('goods') or o.location.z < 1.2 and o.dimensions.z < .9): st.setdefault('day', []).append(o)
    dr = K.mat('rain', '#cfe0ff', .1, emit=.10); n = 520; st['rp'] = np.stack([g.uniform(-3.6, 3.6, n), g.uniform(2.6, 24, n), g.uniform(0, 7, n)], 1); d0 = T.put([wear.tube([(0, 0, 0), (.012, 0, .15), (.024, 0, .30)], .0016, 'rope', 4)], 'drop'); d0.data.materials.clear(); d0.data.materials.append(dr); d0.hide_render = True; st['rain'] = [K.add('drop', d0.data) for _ in range(n)]
    ring = K.lathe('ring0', [(.92, .001), (.96, .010), (1., .001)], M['dark'], 28); ring.hide_render = True; m2 = 130; st['rg'] = np.stack([g.uniform(-3.4, 3.4, m2), g.uniform(1., 14, m2), g.uniform(0, .6, m2)], 1); st['rings'] = [K.add('ring', ring.data) for _ in range(m2)]
    st['one'] = K.point((0, 0, 0), 90, '#ffb45e', .08); s.lantern(.55, 5.6, 2.95, 0, 1.7, 0, .5); st['big'] = s.L[-1][0]; T.put([wear.tube([(bend(5.6) - HALF, 5.6, 4.55), (.55, 5.6, 4.31 - .3), (bend(5.6) + HALF, 5.6, 4.60)], .008, 'rope', 5)], 'cord'); s.L.pop()
    gl = K.mat('lampon', '#ffb347', .25, emit=5.)
    for o in st['big'].children:
        if o.data.materials and o.data.materials[0].name.startswith('fan'): o.data = o.data.copy(); o.data.materials[0] = gl
    bpy.context.view_layer.update(); w = st['win'] = tuple(b.matrix_world @ mathutils.Vector((x, 0, z0 + .84))); st['veil'] = [c for e, _ in s.L if w[1] - 4.6 < e.location.y < w[1] + 1.2 and e.location.x < w[0] + 5.5 for c in e.children] + [o for o in bpy.data.objects if o.name.startswith('cord') and o.type == 'MESH' and len(o.data.vertices) and w[1] - 4.6 < sum((o.matrix_world @ v.co).y for v in o.data.vertices) / len(o.data.vertices) < w[1] + 1.2]; st['now'] = None; T.finish(); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; s = st['s']; c = st['cam']; late = n == 'late'
    if st['now'] != n:
        st['now'] = n; [setattr(k, 'default_value', v * (0. if late else 1.)) for k, v in st['em']]; [setattr(o.data, 'energy', e * (0. if late else 1.)) for o, e in st['pt']]
        [setattr(o, 'hide_render', not late) for o in st['rain'] + st['rings'] + st['shut'] + list(st['big'].children)]; [setattr(o, 'hide_render', late) for o in st.get('day', [])]; [setattr(a['o'], 'hide_render', n != 'night') for a in s.C.actors]; [setattr(o, 'hide_render', n == 'window') for o in st['veil']]; st['one'].data.energy = 150 if late else 0
        bpy.context.scene.view_settings.exposure = {'late': 1.25, 'window': .9}.get(n, .85)
    if n == 'window':
        w = st['win']; stage.aim(s.K, c, S_(u), (w[0] + 4.3, w[1] - 2.5, w[2] - 1.7), (w[0] + 3.3, w[1] - 1.7, w[2] - 1.1), (w[0], w[1] + .25, w[2] + .1), (w[0], w[1] + .1, w[2] + .1), 46, 2.8)
    elif n == 'late': stage.aim(s.K, c, S_(u), (2.0, -.6, 1.15), (1.6, .5, 1.25), (-.9, 12, 3.2), None, 27, 2.8, 6.4)
    else: stage.aim(s.K, c, u, (-.9, 1.2, 2.3), (-.5, 3.6, 2.7), (bend(24) * .8, 24, 3.4), None, 32, 2.8, 6.)
    c.data.clip_end = 3000; s.C.set(t + 1.); st['W'].set(t + 2)
    for e, k in s.L: e.rotation_euler.x = .05 * math.sin(t * 1.5 + k); e.rotation_euler.y = .045 * math.sin(t * 1.2 + k * 2)
    if late:
        e = st['big']; e.rotation_euler.x = .10 * math.sin(tt * 1.9); e.rotation_euler.y = .09 * math.sin(tt * 1.5 + 1); bpy.context.view_layer.update(); k = e.children[0].matrix_world.translation; st['one'].location = (k.x, k.y, k.z - .52)
        for o, (x, y, z) in zip(st['rain'], st['rp']): o.location = (x + bend(y) - .08 * ((z - 8.2 * tt) % 7), y, (z - 8.2 * tt) % 7)
        for o, (x, y, p) in zip(st['rings'], st['rg']): v = ((tt + p) / .6) % 1; o.location = (x + bend(y), y, .004); o.scale = (.015 + .11 * v, .015 + .11 * v, max(.02, .5 * (1 - v)))
