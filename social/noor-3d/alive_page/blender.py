"""Tonight: the Qur'an open on its stand under a reading lamp, tea, dates, a window on a street in Ramadan; then somebody turns the lamp off (the trailer, 'It is how these words reached you'; the end of the films).
Nobody is shown. The pages are real: surah 95 and 96 on the right, 97 and 98 on the left (pages.mjs)."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'line'), os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='page', dur=2.125), dict(name='desk', dur=10.75)]
OFF = 2.125 + 4.3  # the second the lamp goes out
SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': 1.0, 'max_bounces': 6, 'denoising_prefilter': 'FAST'}
def build(bpy, ctx):
    from things_c import Kit, prop, mathutils, tile, mask_nodes, ramp, lin, Steam; import town as T; from wear import sack
    sp = importlib.util.spec_from_file_location('best', os.path.join(H, '..', 'line_best', 'blender.py')); best = importlib.util.module_from_spec(sp); sp.loader.exec_module(best)
    K = Kit(bpy); S = dict(K=K, W=T.Winds()); g = np.random.default_rng(6); K.world('#1b2a4c', .10); D = K.D
    def pic(p):
        def f(n, l, b): i = n.new('ShaderNodeTexImage'); i.image = D.images.load(os.path.join(H, p)); l.new(i.outputs[0], b.inputs['Base Color'])
        return f
    for k in ('pr', 'pl'): K.mat(k, '#ffffff', .7, tex=pic(k + '.jpg'))
    K.mat('leaves', '#d9c69c', .9, bump=(900, .5, .0006)); wood = K.mat('stand', '#5a321a', .42, tex=lambda n, l, p: l.new(ramp(n, l, mask_nodes(n, l, 30, 7, .6, stretch=(1, .10, 1))[0], [(.3, '#33190c'), (.5, '#6b3a1c'), (.72, '#a0642f')]), p.inputs['Base Color']), bump=(90, .3, .0006), Coat_Weight=.25, Coat_Roughness=.3)
    # the book on its stand
    e = K.empty('book', (0, 0, .150)); P = [best.shelf(K, wood, 1, 'shr'), best.shelf(K, wood, -1, 'shl')] + [o for s in (1, -1) for o in best.pages(K, s)]; cov = K.mat('cover', '#1c4a3c', .5, bump=(200, .3, .0004))
    for s in (1, -1): o = K.box('cover', (.158, .226, .0026), cov, .0008); q = best.half(.0118 + .077, .0080); o.location = (s * q[0], 0, q[1]); o.rotation_euler = (0, -s * best.B, 0); P.append(o)
    bpy.context.view_layer.update()
    for o in P: M = o.matrix_world.copy(); o.parent = e; o.matrix_local = M
    e.rotation_euler = (0, 0, math.radians(4)); e.location = (0, 0, 0); bpy.context.view_layer.update(); e.location.z = .005 - min((o.matrix_world @ mathutils.Vector(v)).z for o in P for v in o.bound_box); bpy.context.view_layer.update(); pg = P[2]; n, m = 26, 14; V = lambda j, i: np.array(pg.matrix_world @ pg.data.vertices[j * n + i].co); C0 = V(7, 13); ax = V(7, 20) - V(7, 6); ay = V(10, 13) - V(4, 13); ax /= np.linalg.norm(ax); ay /= np.linalg.norm(ay); S['pg'] = (C0, ax, ay, np.cross(ax, ay))
    # the table, the wall, the window
    K.box('table', (2.6, 1.75, .045), tile(K, 'top', 'oak_veneer_01', .9, '#a87a52', rough=.45, bump=.5), .006, loc=(0, -.24, -.0225)); K.box('runner', (.62, 1.75, .004), K.mat('runner', '#2c4a3f', .95, bump=(420, .6, .002), Sheen_Weight=.35), .001, loc=(.02, -.24, .002)); wl = tile(K, 'wall', 'plastered_wall_04', 1.8, '#a58a6e', rough=.92, bump=1.1); y = .74; a, b, c, d = -.86, .66, .16, 1.75; fr = K.mat('frame', '#e6ddcc', .5)
    for x0, x1, z0, z1 in ((-4, a, -1.2, 3), (b, 4, -1.2, 3), (a, b, -1.2, c), (a, b, d, 3)): K.box('wall', (x1 - x0, .16, z1 - z0), wl, 0, loc=((x0 + x1) / 2, y + .08, (z0 + z1) / 2))
    for x in (a, b): K.box('fr', (.05, .09, d - c), fr, .004, loc=(x, y + .05, (c + d) / 2))
    for z in (c, d): K.box('fr', (b - a, .09, .05), fr, .004, loc=((a + b) / 2, y + .05, z))
    K.box('fr', (.035, .05, d - c), fr, .004, loc=((a + b) / 2 + .30, y + .06, (c + d) / 2)); K.box('sill', (b - a + .16, .20, .03), fr, .006, loc=((a + b) / 2, y - .02, c - .02))
    for i, x in enumerate((a + .02, b - .30)): S['W'].add(T.hanging(x, y - .055, x + .32, y - .055, d + .06, 1.62, 5, .034, 40 + i, .55, 46, 60), 'dye-silkwhite', (1, 4))
    # the street outside: houses with windows, strings of small lanterns between them, all out of focus
    ho = K.mat('ho', '#2a2f3d', .95); lit = [K.mat(f'lit{i}', c_, .5, emit=p) for i, (c_, p) in enumerate((('#ffb765', 1.3), ('#ff9d4a', .8), ('#ffd9a0', 1.0)))]; lam = [K.mat(f'lam{i}', c_, .5, emit=p) for i, (c_, p) in enumerate((('#ffb347', 6.5), ('#ff7a22', 6.), ('#4fbf98', 3.2), ('#ffcf86', 6.)))]
    for x0, w, h, yy in ((-9, 6, 6.5, 15), (-3.2, 4.6, 8.5, 17), (1.6, 5.2, 5.8, 15.5), (6.6, 6, 9, 17)):
        K.box('ho', (w, 3, h + 5), ho, 0, loc=(x0 + w / 2 - .5, yy + 1.5, h / 2 - 2.5))
        for i in range(int(w / 1.3)):
            for j in range(-2, int(h / 1.9)):
                if g.random() < .34: K.box('wi', (.50, .02, .74), lit[int(g.integers(3))], 0, loc=(x0 + i * 1.3 + .2, yy - .02, j * 1.9 + .8))
    S['str'] = []
    for k, (p, q, n) in enumerate((((-4, 6.5, 1.15), (4.2, 8, .75), 21), ((-5, 9, .25), (5.4, 7.6, .85), 23), ((-6, 11.5, 1.5), (6.5, 11, 1.9), 25))):
        p, q = np.array(p, float), np.array(q, float); u = np.linspace(0, 1, n); L = p + (q - p) * u[:, None]; L[:, 2] -= .55 * 4 * u * (1 - u)
        for i, v in enumerate(L): o = K.lathe('lan', [(0, -.11), (.06, -.085), (.085, 0), (.06, .085), (0, .11)], lam[(i * 3 + k) % 4], 14, loc=tuple(v)); S['str'].append((o, v, k * 2 + i * .4))
    K.point((-2, 6, 3), 160, '#ffb05c', .4)
    # the lamp, the tea, the dates, a plant
    def put(name, loc, rot=0., h=None, w=None): p = prop(K, name); s = h / p['size'][2] if h else w / max(p['size'][:2]); o = K.add(name, p, loc=loc, rot=(0, 0, rot)); o.scale = (s,) * 3; return o
    S['lamp'] = put('desk_lamp_arm_01', (-.52, .30, 0), -.55, h=.56); bpy.context.view_layer.update(); v = np.array([S['lamp'].matrix_world @ q.co for q in S['lamp'].data.vertices]); hd = v[(v[:, 2] > .36) & (v[:, 0] > v[v[:, 2] > .36][:, 0].max() - .14)]; hc = (hd.min(0) + hd.max(0)) / 2; hc[2] = hd[:, 2].min() + .025; ft = v[v[:, 2] < .05]; fc = (ft.min(0) + ft.max(0)) / 2; K.lathe('foot', [(0, 0), (.072, 0), (.075, .003), (.075, .014), (.070, .018), (.020, .021), (.0165, .024), (.0165, .040), (0, .041)], K.mat('foot', '#8f2f18', .3, Coat_Weight=.5), loc=(fc[0], fc[1], 0)); S['lamp'].location.z += .030; hc[2] += .030; print('lamp head', hc, flush=True); put('potted_plant_01', (.98, .44, 0), 1., h=.42); put('wooden_bowl_01', (.47, .10, 0), 0, w=.17)
    T.put([sack((.47 + .052 * math.cos(q * 2.4) * (q / 14) ** .5, .10 + .052 * math.sin(q * 2.4) * (q / 14) ** .5, .040 + .016 * (1 - q / 15) + .004 * (q % 2)), (.034, .017, .015), 'spice-dates', int(q), sag=0, n=12, m=14, e=.95) for q in range(15)], 'dates')
    gl = best.clear(K, 'glass', '#fff6e8', 1.45, 0., .95) if hasattr(best, 'clear') else None; tea = K.mat('tea', '#7a2d08', .05, Transmission_Weight=.75, IOR=1.33); at = (.33, -.10, 0)
    K.lathe('saucer', [(0, .004), (.030, .004), (.056, .011), (.058, .013), (.030, .0075), (0, .0075)], K.mat('sauc', '#efe7d6', .2, Coat_Weight=.6), loc=at); pr = [(0, .010), (.020, .010), (.0225, .016), (.019, .045), (.0215, .070), (.0265, .088), (.0252, .088), (.0202, .070), (.0177, .045), (.0205, .018), (0, .015)]; K.lathe('cup', pr, gl, loc=at); K.lathe('tea', [(0, .0155), (.0200, .0185), (.0174, .045), (.0200, .070), (.0203, .072), (0, .072)], tea, loc=at); S['steam'] = Steam(K, (at[0], at[1], .075), size=(.16, .22), deep=.05, r0=.012, grow=.10, top=.22, h0=.01)
    S['key'] = K.D.lights.new('key', 'SPOT'); k = S['key']; k.color = lin('#ffc58a')[:3]; k.spot_size = math.radians(98); k.spot_blend = .8; k.shadow_soft_size = .035; o = K.add('key', k); S['keyo'] = o; o.location = tuple(hc); o.rotation_euler = (mathutils.Vector((.02, -.02, .15)) - o.location).to_track_quat('-Z', 'Y').to_euler(); S['room'] = K.area((-1.1, -1.2, 1.3), (0, .2, .1), 1.2, 0, '#ffcf9a', 1.2); S['fill'] = K.point((hc[0], hc[1], hc[2] - .035), 1.2, '#ffc58a', .03); K.area((-.1, 2.2, 2.4), (0, 0, .1), 1.4, 26., '#7f9ede', 1.2); S['cam'] = K.cam(40, 2.8); return S
def frame(bpy, ctx, S, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K = S['K']; e = u * u * (3 - 2 * u); mix = lambda a, b: tuple(p + (r - p) * e for p, r in zip(a, b)); on = 1 if t < OFF else max(0, 1 - (t - OFF) / .10); S['key'].energy = (58 if n == 'desk' else 17) * on; S['fill'].data.energy = 3. * on; S['room'].data.energy = 9. * on; S['W'].set(t + 3)
    for o, v, p in S['str']: o.location = (v[0] + .05 * math.sin(t * 1.1 + p), v[1], v[2] + .02 * math.sin(t * 1.7 + p))
    c = S['cam'].data; c.dof.use_dof = True
    if n == 'page': C0, ax, ay, nr = S['pg']; at = lambda x, y, z: tuple(C0 + ax * x + ay * y + nr * z); loc, to, c.lens, c.dof.aperture_fstop = mix(at(.085, -.115, .125), at(.045, -.110, .120)), mix(at(.034, -.006, 0), at(-.008, -.004, 0)), 58, 4.5; c.dof.focus_distance = math.dist(loc, to)
    else: loc, to, c.lens, c.dof.aperture_fstop = mix((.10, -.94, .56), (.06, -1.10, .60)), mix((.04, .1, .185), (.04, .1, .205)), 27, 2.0; c.dof.focus_distance = math.dist(loc, (0, 0, .2))
    K.look(S['cam'], loc, to); S['steam'](t, S['cam'].location) if callable(S['steam']) else None
