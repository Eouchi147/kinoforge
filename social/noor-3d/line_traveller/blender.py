"""One Line, "Live like a traveller" (Sahih al-Bukhari 6416): one day of light crosses a small suitcase that stands on a plank. The plank bends, cracks, and gives way; the case falls, opens, and what was so heavy in it rolls out: a rock."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-traveller', lead=.6, wait={3: 2.3}, top=True, up=230, logo=270, src=1); DURATION = W.dur
SETTINGS = {'samples': 52, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .55}
SNAP = W.b(3) - .1; C1 = W.b(1) - .3; C2 = W.b(2) - .4; SX, SY_, SZ = .47, .165, .33; LEG = .333; PL, PT = 1.30, .024; G = np.random.default_rng(9)
def sag(t): return .012 + .010 * ease(0, C1, t) + .014 * (1 - math.exp(-max(0, t - C1) / .10)) + .010 * ease(C1, C2, t) + .018 * (1 - math.exp(-max(0, t - C2) / .10)) + .022 * ease(C2 + .5, SNAP, t)
def shell(K, name, w, d, h, m, inner, par, y0):
    """half a suitcase: a tray that is open at its front (towards -y when y0 is its back)"""
    for (s, l) in (((w, .006, h), (0, y0 + d, 0)), ((w, d, .006), (0, y0 + d / 2, h / 2)), ((w, d, .006), (0, y0 + d / 2, -h / 2)), ((.006, d, h), (w / 2, y0 + d / 2, 0)), ((.006, d, h), (-w / 2, y0 + d / 2, 0))): K.box(name, s, m, .0028, loc=l, par=par)
    for (s, l) in (((w - .012, .002, h - .012), (0, y0 + d - .0045 * (1 if d > 0 else -1), 0)), ((w - .012, abs(d) - .008, .002), (0, y0 + d / 2, h / 2 - .0045)), ((w - .012, abs(d) - .008, .002), (0, y0 + d / 2, -h / 2 + .0045)), ((.002, abs(d) - .008, h - .012), (w / 2 - .0045, y0 + d / 2, 0)), ((.002, abs(d) - .008, h - .012), (-w / 2 + .0045, y0 + d / 2, 0))): K.box(name + 'i', s, inner, 0, loc=l, par=par)
def grey(me):
    """the same stone without its red"""
    m = me.materials[0]; n, l = m.node_tree.nodes, m.node_tree.links; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED').inputs['Base Color']; h = n.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = .25; h.inputs['Value'].default_value = 1.25; l.new(b.links[0].from_socket, h.inputs['Color']); l.new(h.outputs[0], b)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); w = S['wd'] = K.world('#8fa3c2', .3); K.box('wall', (6, .1, 4), tile(K, 'wall', 'beige_wall_001', 1.9, '#a9bda6', rough=.95, bump=1.5, sat=.55), 0, loc=(0, .62, 1.6)); K.box('skirt', (6, .02, .11), tile(K, 'sk', 'painted' if False else 'wood_table_001', .9, '#7d8f84', rough=.6), .004, loc=(0, .56, .055)); K.box('floor', (6, 5, .04), tile(K, 'floor', 'old_wooden_floor_01', 1.5, '#b59a80', bump=1.1), 0, loc=(0, -1.6, -.02))
    window(K, (0, 0, .4), (-.62, -.60, .58), (.62, .95), (2, 3), 7., '#ffe2b8', .012, 2.7, .035); S['win'] = np.array((0, 0, .4)) + np.array(mathutils.Vector((-.62, -.60, .58)).normalized()) * 2.7
    wood = tile(K, 'pl', 'weathered_brown_planks', .8, '#c9ab88', bump=1.2); S['bl'] = []; st = tile(K, 'st', 'stone_floor', .5, '#b9ac9c', rough=.95, bump=1.4)
    for x in (-.47, .47):
        for k in range(3): K.box('blk', (.20 + .012 * math.sin(k * 5 + x), .24 + .01 * math.sin(k * 3), .1085), st, .007, loc=(x + .008 * math.sin(k * 7 + x * 3), .03, .054 + k * .1105), rot=(0, 0, .07 * math.sin(k * 4 + x * 9)))
    # the plank: two halves with a torn edge between them, together until it gives way
    nx, ny = 90, 26; S['P'] = []; tear = lambda y: .030 * np.sin(y * 60) + .018 * np.sin(y * 171 + 1) + .012 * np.sin(y * 390)
    for sd in (-1, 1):
        u, y = np.meshgrid(np.linspace(0, 1, nx), np.linspace(-.115, .115, ny)); x = sd * PL / 2 * (1 - u) + tear(y) * u; V = np.concatenate([np.stack([x, y, 0 * x + PT / 2 + .0015 * np.sin(y * 40 + x * 9)], -1).reshape(-1, 3), np.stack([x, y, 0 * x - PT / 2], -1).reshape(-1, 3)]); n = nx * ny; f = []
        for i in range(ny - 1):
            for j in range(nx - 1): a = i * nx + j; f += [(a, a + 1, a + nx + 1, a + nx), (n + a, n + a + nx, n + a + nx + 1, n + a + 1)]
        for j in range(nx - 1): f += [(j, n + j, n + j + 1, j + 1), ((ny - 1) * nx + j, (ny - 1) * nx + j + 1, n + (ny - 1) * nx + j + 1, n + (ny - 1) * nx + j)]
        for i in range(ny - 1): f += [(i * nx, (i + 1) * nx, n + (i + 1) * nx, n + i * nx), (i * nx + nx - 1, n + i * nx + nx - 1, n + (i + 1) * nx + nx - 1, (i + 1) * nx + nx - 1)]
        o = K.mesh('plank', V, f, wood, smooth=False); S['P'].append((o, V.copy(), sd))
    le, li = tile(K, 'leather', 'brown_leather', .5, '#a5673c', rough=.42, bump=.6, coat=.15) if os.path.isdir(os.path.join(H, '..', 'assets', 'brown_leather')) else K.mat('leather', '#7a4525', .45, bump=(90, .5, .0015), Coat_Weight=.15), tile(K, 'lining', 'rough_linen', .25, '#d9c39a', rough=.95); br, dk = K.mat('brass2', '#c09a4a', .3, 1.), K.mat('strap', '#46240f', .5, bump=(200, .4, .0008))
    c = S['case'] = K.empty('case'); shell(K, 'back', SX, .100, SZ, le, li, c, SY_ / 2 - .100); l = S['lid'] = K.empty('lid', (0, SY_ / 2 - .100, -SZ / 2), par=c); q = K.empty('lq', (0, 0, SZ / 2), par=l); shell(K, 'front', SX, -.065, SZ, le, li, q, 0)
    for x in (-.135, .135): K.box('strap', (.026, .003, SZ), dk, .001, loc=(x, -.0695, 0), par=q); K.box('buck', (.034, .004, .030), br, .003, loc=(x, -.0715, .085), par=q); K.box('strapb', (.026, .003, SZ), dk, .001, loc=(x, .104, 0), par=c); K.box('strapt', (.026, .10, .003), dk, .001, loc=(x, SY_ / 2 - .05, SZ / 2 + .004), par=c)
    for x in (-SX / 2, SX / 2):
        for z in (-SZ / 2, SZ / 2): K.box('corner', (.05, .034, .05), dk, .009, loc=(x * .925, -.052, z * .895), par=q); K.box('corner', (.05, .034, .05), dk, .009, loc=(x * .925, .070, z * .895), par=c)
    a = np.linspace(0, math.pi, 24); hv, hf = [], []
    for i, p in enumerate(a):
        for j in range(10): b = j * math.pi / 5; hv.append((.062 * math.cos(p) * (1 + .1 * math.cos(b)), .030 + .008 * math.sin(b), SZ / 2 + .004 + .034 * math.sin(p) ** .6 + .006 * math.cos(b)))
    for i in range(23): hf += [(i * 10 + j, i * 10 + (j + 1) % 10, i * 10 + 10 + (j + 1) % 10, i * 10 + 10 + j) for j in range(10)]
    K.mesh('handle', hv, hf, dk, par=c); K.box('tag', (.040, .0016, .064), K.mat('tag', '#e4d3ac', .8), .001, loc=(.055, -.076, .110), rot=(0, .22, 0), par=q); K.lathe('eyelet', [(.003, 0), (.005, .001), (.003, .002)], br, 20, loc=(.060, -.0775, .134), rot=(math.pi / 2, 0, 0), par=q)
    me = prop(K, 'stone_01'); sz = np.array(me['size']); print('rock', sz); S['rock'] = K.add('rock', me); S['rs'] = .238 / sz.max(); grey(me); me.transform(mathutils.Matrix.Translation((0, 0, -sz[2] / 2))); S['rd'] = sorted(sz * S['rs'])
    sh = K.mat('shirt', '#dfe6ea', .9, bump=(500, .3, .0006)); X, Y = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 60)); S['shirt'] = K.empty('shirt', par=c)
    for k in range(3): r2 = np.maximum(abs(X), abs(Y)); K.grid('fold', X * .13, Y * .10, .013 * (1 - r2 ** 6) + .004 * noise(X * 2 + 9 + k, Y * 2 + 9, k, 3) + .015 * k, sh if k != 1 else K.mat('shirt2', '#5a7f8c', .9, bump=(500, .3, .0006)), par=S['shirt'], rot=(0, 0, .05 * k))
    m = K.mat('chip', '#a98a66', .9); ch = K.lathe('chip', [(0, -1), (.5, -.3), (.35, .5), (0, 1)], m, 5); ch.hide_render = True; S['ch'] = [K.add('chip', ch.data) for _ in range(90)]; S['cv'] = [(G.uniform(-.06, .06), G.uniform(-.11, .11), G.normal(0, .5), G.uniform(-.9, .3), G.uniform(-.2, 1.1), G.uniform(.002, .010), (C1, C2, SNAP, SNAP, SNAP)[int(G.integers(5))] + G.uniform(0, .06), G.uniform(0, 6)) for _ in range(90)]
    S['motes'] = motes(K, ((-.7, -.5, .1), (.7, .4, 1.2)), 70, .0011); S['cam'] = K.cam(40, 4.); return S
CAM = [(0, (.10, -1.45, .60), (0, 0, .47), 47, 4.), (C2, (.02, -1.52, .62), (0, 0, .46), 47, 4.), (SNAP, (.0, -1.50, .60), (0, 0, .44), 47, 4.), (SNAP + .8, (.0, -1.66, .70), (0, -.08, .30), 46, 5.), (SNAP + 2.6, (.02, -1.64, .62), (0, -.16, .28), 46, 5.), (DURATION, (.03, -1.62, .60), (0, -.16, .28), 46, 5.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; s = sag(t); u = max(0, t - SNAP); g = 9.8 * .55
    for o, V, sd in S['P']:
        v = V.copy(); x = v[:, 0]
        if u <= 0: v[:, 2] += LEG - .004 + PT / 2 - s * np.where(abs(x) < .375, 1 - (x / .375) ** 2, -1.1 * (abs(x) - .375)); o.rotation_euler = (0, 0, 0); o.location = (0, 0, 0)
        else:  # each half turns over the edge of its stones and its torn end drops
            px = sd * .375; a = min(1., .5 * g * u * u / .36 + .9 * u * 1.) * math.asin((LEG - .03) / .425) if u < .6 else 1.; a = min(a, math.asin((LEG - .03) / .425)); b = max(0, u - .30); a -= .05 * abs(math.sin(16 * b)) * math.exp(-5 * b); X = (x - px); Z = v[:, 2]; c, q = math.cos(a), math.sin(a); v[:, 0] = px + X * c * 1. - sd * 0 + (-sd) * Z * -q; v[:, 2] = LEG + PT / 2 - q * (-sd * X) + Z * c; sl = .02 * min(1, u / .3); v[:, 0] += -sd * -sl
        setv(o.data, v)
    top = LEG + PT + SZ / 2 - .004 - s; T = math.sqrt(2 * (top - SZ / 2 - .035) / g); c = S['case']
    if u <= 0: c.location = (0, .02, top); c.rotation_euler = (0, .012 * math.sin(2.1) + .010 * ease(C1, C1 + .15, t) - .022 * ease(C2, C2 + .15, t), .03)
    else:
        b = max(0, u - T); z = top - .5 * g * min(u, T) ** 2 + .030 * abs(math.sin(11 * b)) * math.exp(-5 * b) * (b > 0); k = min(1, u / T); c.location = (0, .02 + .02 * k, z); c.rotation_euler = (.10 * k * k - .05 * math.sin(14 * b) * math.exp(-5 * b), -.012 + .06 * k - .01 * b * 0, .03 + .05 * k)
    b = max(0, u - T - .02); a = min(math.radians(97), .5 * 13 * b * b + .5 * b); bb = max(0, b - .44); a -= .10 * abs(math.sin(13 * bb)) * math.exp(-6 * bb) if a >= math.radians(96.9) else 0; S['lid'].rotation_euler = (a, 0, 0); base = LEG * 0 + .035 + SZ / 2
    d3, d2, d1 = S['rd']; rock = S['rock']; r = max(0, u - T - .20); w0 = np.array(c.location)
    path_ = .47 * (1 - math.exp(-r * 2.6)) * ease(0, .35, r); yr = w0[1] - .005 - path_; zi = w0[2] - SZ / 2 + .012 + d2 / 2; zf = d3 / 2 + .034 * (yr > -.40) + .006; k = ease(.02, .34, r); rock.location = (.03 + .04 * k, yr, mix(zi, max(zf, .062), k) + .022 * math.sin(min(1, path_ / .47) * 3 * math.pi) ** 2 * k * (1 - ease(.8, 1.3, r))); rock.scale = (S['rs'],) * 3; rock.rotation_euler = (math.pi / 2 + path_ / .47 * (1.5 * math.pi), .1, .25); rock.hide_render = bool(u < T)
    f = max(0, u - T - .16); S['shirt'].location = (-.10, .028 - .115 * ease(.0, .35, f), -SZ / 2 + .11 - .098 * ease(.05, .40, f)); S['shirt'].rotation_euler = (math.pi / 2 * (1 - .93 * ease(.02, .40, f)), 0, .25 * ease(0, .4, f)); [setattr(o, 'hide_render', bool(u < T)) for o in S['shirt'].children]
    for o, (dx, dy, vx, vy, vz, sc, t0, ro) in zip(S['ch'], S['cv']):
        v = t - t0; q = .35 if t0 < SNAP - .1 else 1.; z0 = LEG - .01 - s * 1; vz_ = vz * q; tl = (vz_ + math.sqrt(vz_ * vz_ + 2 * g * z0)) / g; w = min(max(v, 0), tl); o.hide_render = bool(v < 0); sc *= q ** .5; o.location = (dx + vx * q * w, dy + vy * q * w, max(.003, z0 + vz_ * w - .5 * g * w * w)); o.scale = (sc * .5, sc * .5, sc); o.rotation_euler = (ro + 9 * w, ro * 2, 6 * w)
    # the day: the window stands still, the sun goes past it
    k = min(1, t / (SNAP + .4)); tg = np.array((mix(-.50, .16, k), mix(.10, -.10, k), mix(.62, .20, k))); d = tg - S['win']; K.day.rotation_euler = mathutils.Vector(d).to_track_quat('-Z', 'Y').to_euler(); C = [np.array(lin(c)[:3]) for c in ('#ffb98a', '#fff0d2', '#ff9a4e')]; q = k * 2; K.day.data.color = tuple(C[0] * (1 - q) + C[1] * q if q < 1 else C[1] * (2 - q) + C[2] * (q - 1)); K.day.data.energy = 8. + 3. * math.sin(math.pi * k); n = S['wd'].node_tree.nodes['Background']; n.inputs[1].default_value = .95 + .45 * math.sin(math.pi * k)
    S['motes'](t); sk = .006 * math.exp(-max(0, u - T) / .12) * math.sin(60 * u) if u > T else 0; shoot(S, CAM, t, mix(.10, .12, ease(SNAP, SNAP + 1, t)) + sk * .5, focus=(0, mix(-.05, -.25, ease(SNAP + .3, SNAP + 1.2, t)), .4))
