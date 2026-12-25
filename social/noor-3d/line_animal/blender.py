"""One Line, "In every living thing" (Sahih al-Bukhari 2363): evening sun on a white courtyard wall. On it, the shadow of a shoe full of water, and the shadow of a thirsty dog that comes and drinks from it until it has had enough and goes. Then we find the shoe itself on its stone: empty."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-animal', lead=.8, src=2, top=True, ink=1, up=275, logo=290, srcy=212); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .35}
G = np.random.default_rng(31); SUN = np.array((-.60, -.78, .20)); SUN = SUN / np.linalg.norm(SUN); Y0 = -.72; DX = -Y0 / .78 * .60; DZ = -Y0 / .78 * .20  # the shadow of a thing at Y0 falls this far to the right and down
BX, BH = -DX + .03, .44; P_ = .40; STOP = W.a(2) + .5; LAPS = list(np.arange(1.55, W.b(0) + .3, P_)) + list(np.arange(W.a(1) + 1.15, STOP - .1, P_)); GO = STOP + .75
def curve(P, n=14):
    """a smooth closed line through the points"""
    P = np.array(P, float); k = np.linspace(0, 1, n, endpoint=False)[:, None]; O = []
    for i in range(len(P)): a, b, c, d = (P[(i + j) % len(P)] for j in (-1, 0, 1, 2)); O.append(.5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k ** 2 + (3 * b - a - 3 * c + d) * k ** 3))
    return np.concatenate(O)
def fur(P, amp, seed):
    """hair at the edge: short teeth, all lying one way"""
    g = np.random.default_rng(seed); d = np.roll(P, -1, 0) - np.roll(P, 1, 0); n = np.stack([d[:, 1], -d[:, 0]], -1); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; ar = np.sum(P[:, 0] * np.roll(P[:, 1], -1) - P[:, 1] * np.roll(P[:, 0], -1)); n = n if ar > 0 else -n; return P + n * (g.random(len(P)) ** 2)[:, None] * amp
HEAD = [(-.040, -.058), (-.036, .000), (-.012, .034), (.024, .051), (.056, .053), (.080, .044), (.096, .029), (.112, .022), (.150, .021), (.186, .021), (.204, .018), (.213, .007), (.209, -.006), (.196, -.014), (.160, -.020), (.120, -.026), (.090, -.038), (.060, -.055), (.020, -.074), (-.028, -.082)]
EAR = [(.000, .026), (-.010, .060), (-.016, .088), (-.010, .101), (.004, .096), (.027, .071), (.043, .046), (.040, .034), (.020, .024)]; FOLD = [(.000, .026), (-.004, .058), (.002, .080), (.018, .089), (.040, .080), (.058, .060), (.057, .052), (.045, .054), (.036, .055), (.042, .036), (.020, .024)]
JAW = [(-.014, .004), (.030, .006), (.080, .004), (.106, .001), (.111, -.007), (.098, -.015), (.055, -.020), (.012, -.026), (-.014, -.020)]
FOOT = np.array([(0, .178), (.012, .187), (.028, .184), (.042, .166), (.052, .138), (.063, .106), (.076, .078), (.090, .061), (.110, .051), (.135, .050), (.165, .055)])
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#7fb0ea', .62); pl = tile(K, 'wall', 'beige_wall_001', 1.6, '#fffaf0', rough=.95, bump=1.1, sat=.5); K.box('wall', (9, .3, 5), pl, 0, loc=(0, .15, 2.)); K.box('ground', (9, 6, .1), tile(K, 'ground', 'mud_cracked_dry_03', 1.1, '#e6cba6', rough=.95, bump=1.3), 0, loc=(0, -2.9, -.05)); K.sun(tuple(-SUN), 5.4, '#ffc98a', .0095)
    # the stone the shoe stands on
    g = np.linspace(-1, 1, 90); F = []; V = []
    for ax in range(3):
        for sg in (-1, 1):
            u, v = np.meshgrid(g, g); p = np.zeros((90, 90, 3)); p[..., ax] = sg; p[..., (ax + 1) % 3] = u * sg; p[..., (ax + 2) % 3] = v; q = p / np.maximum(1, (np.abs(p) ** 9).sum(-1) ** (1 / 9))[..., None]; b = len(V) * 8100; V.append(q.reshape(-1, 3)); F += [(b + i * 90 + j, b + i * 90 + j + 1, b + i * 90 + 91 + j, b + i * 90 + 90 + j) for i in range(89) for j in range(89)]
    V = np.concatenate(V); n = noise(V[:, 0] * 2.2 + V[:, 2] * 1.7 + 9, V[:, 1] * 2.2 - V[:, 2] * 1.3 + 9, 5, 5) - .5; fine = noise(V[:, 0] * 11 + V[:, 2] * 7 + 40, V[:, 1] * 11 - V[:, 2] * 9 + 40, 8, 4) - .5; V = V * (1 + (.10 * n + .02 * fine) * np.where(V[:, 2] > .97, .12, 1))[:, None] * (.225, .155, BH / 2) + (0, 0, BH / 2 - .004); top = V[:, 2] > BH - .03; V[top, 2] = np.minimum(V[top, 2], BH); st = tile(K, 'stone', 'rock_boulder_dry', .5, '#d9c6a8', rough=.92, bump=1.4, sat=.7); K.mesh('stone', V, F, st, loc=(BX, Y0, 0), rot=(0, 0, .06))
    # the shoe: the old soft leather kind that goes up to the ankle
    e = S['shoe'] = K.empty('shoe', (BX, Y0, BH)); e.rotation_euler = (0, 0, -math.atan2(.60, .78)); N, M = 180, 110; a = np.linspace(0, 2 * math.pi, N, endpoint=False)[None]; HS = .165
    def skin(z, a, off=0.):
        k = np.clip(z / .092, 0, 1); toe = sum(np.interp(z + d * .0035, FOOT[:, 0], FOOT[:, 1]) for d in (-2, -1, 0, 1, 2)) / 5; heel = .052 - .006 * np.clip((.03 - z) / .03, 0, 1) ** 2 + .004 * np.sin(math.pi * np.clip(z / HS, 0, 1)); up = np.clip((z - .10) / .065, 0, 1); heel = heel + .006 * up; c, s = np.cos(a), np.sin(a); x = np.where(c > 0, toe * np.abs(c) ** .82, -heel * np.abs(c) ** .9); f = np.clip(x / .186, 0, 1); w = (.041 + .006 * np.sin(math.pi * np.clip(f * 1.25, 0, 1)) - .017 * f ** 3) * (1 - .12 * np.clip((.02 - z) / .02, 0, 1) ** 2) * (1 + .10 * up); y = np.sign(s) * np.abs(s) ** .86 * w
        r = .0022 * np.sin(70 * z + 6 * np.cos(a) + 1) * np.exp(-((z - .085) / .03) ** 2) + .0016 * np.sin(5 * a + 30 * z) + .0010 * np.sin(11 * a - 55 * z); d = np.hypot(x, y) + 1e-9; return x * (1 + (r + off) / d), y * (1 + (r + off) / d)
    rim = HS - .010 * np.exp(-((a - 0) / .5) ** 2) - .010 * np.exp(-((a - 2 * math.pi) / .5) ** 2) + .003 * np.sin(3 * a + 1); u = np.linspace(0, 1, M)[:, None]; zo = .004 + u * (rim - .004); xo, yo = skin(zo, a); u2 = np.linspace(1, .02, M)[:, None]; zi = .008 + u2 * (rim - .008); xi, yi = skin(zi, a, -.0034); lx, ly = skin(rim, a, -.0017); X, Y, Z = np.concatenate([xo, lx, xi]), np.concatenate([yo, ly, yi]), np.concatenate([zo, rim + .0016, zi]); R = len(X)
    le = tile(K, 'leather', 'brown_leather', .14, '#a8713f', rough=.62, bump=1.5, sat=.85); K.mesh('shoe', np.stack([X, Y, Z], -1).reshape(-1, 3), [(i * N + j, i * N + (j + 1) % N, i * N + N + (j + 1) % N, i * N + N + j) for i in range(R - 1) for j in range(N)] + [tuple((R - 1) * N + j for j in range(N))], le, par=e)
    xs, ys = skin(np.full((1, N), .012), a, .0045); q = np.concatenate([np.stack([xs * f, ys * f, np.full((1, N), z)], -1) for f, z in ((.9, 0), (1, .0008), (1.005, .004), (1, .0072), (.95, .008))]); K.mesh('sole', q.reshape(-1, 3), [(i * N + j, i * N + (j + 1) % N, i * N + N + (j + 1) % N, i * N + N + j) for i in range(4) for j in range(N)] + [tuple(range(N))], K.mat('sole', '#4a2c18', .8, bump=(90, .5, .001)), par=e)
    th = K.mat('thread', '#e8d6ae', .7); V, F = [], []
    def seam(P, nrm):
        """one stitch: a short thread lying on the leather"""
        b = len(V); P = np.array(P); t_ = P[-1] - P[0]; t_ = t_ / np.linalg.norm(t_); s_ = np.cross(t_, nrm); L = [(-1, 0), (-.5, .8), (.5, .8), (1, 0)]
        for i, p in enumerate(P): k = math.sin(math.pi * (i + .3) / (len(P) - .4)); V.extend([tuple(p + s_ * u_ * .0008 + np.array(nrm) * h_ * .0009 * k) for u_, h_ in L])
        F.extend([(b + i * 4 + j, b + i * 4 + j + 1, b + i * 4 + 5 + j, b + i * 4 + 4 + j) for i in range(len(P) - 1) for j in range(3)])
    at = lambda z, w: np.array([float(np.ravel(c)[0]) for c in skin(np.array([[z]]), np.array([[w]]), .0002)] + [z]); rz = lambda w: float(np.interp(w % (2 * math.pi), a[0], rim[0]))
    for i in range(52): w0 = 2 * math.pi * i / 52; seam([at(rz(w) - .009, w) for w in np.linspace(w0, w0 + .075, 4)], (math.cos(w0), math.sin(w0), 0))
    for i in range(70): w0 = 2 * math.pi * i / 70; seam([at(.0145, w) for w in np.linspace(w0, w0 + .05, 4)], (math.cos(w0), math.sin(w0), .2))
    for i in range(15): z0 = .018 + i * .0092; seam([at(z, math.pi * .5 + .0) for z in np.linspace(z0, z0 + .0055, 4)], (0, 1, 0)); seam([at(z, math.pi * 1.5) for z in np.linspace(z0, z0 + .0055, 4)], (0, -1, 0))
    K.mesh('stitch', V, F, th, par=e); wt = clear(K, 'water', '#eef8f4', 1.333); x, y = skin(np.full((1, N), .10), a, -.0034); S['w0'] = (x, y); S['w'] = K.mesh('water', np.concatenate([np.stack([x * r, y * r, 0 * x], -1) for r in np.linspace(0, 1, 12)]).reshape(-1, 3), [(i * N + j, i * N + (j + 1) % N, i * N + N + (j + 1) % N, i * N + N + j) for i in range(11) for j in range(N)], wt, par=e)
    # the dog itself stays outside the picture: flat forms in the sun, one behind the other
    fl = K.mat('dog', '#5a4433', 1.); D = S['dog'] = K.empty('dog', (0, 0, 0)); S['o'] = []
    def flat(name, P, par, y=0.):
        o = K.mesh(name, [(p[0], y, p[1]) for p in P], [tuple(range(len(P)))], fl, par=par); S['o'].append(o); return o
    S['hd'] = K.empty('hd', par=D); flat('head', fur(curve(HEAD), .0032, 1), S['hd']); S['e1'] = K.empty('e1', (-.006, .001, .004), par=S['hd']); S['e2'] = K.empty('e2', (.020, .002, .004), par=S['hd']); flat('ear', fur(curve(EAR), .0030, 2), S['e1']); flat('ear', fur(curve(FOLD), .0026, 3), S['e2']); S['jw'] = K.empty('jw', (.088, .001, -.024), par=S['hd']); flat('jaw', fur(curve(JAW), .0020, 4), S['jw'])
    S['nk'] = flat('neck', np.random.rand(240, 2), D, .003); S['tg'] = flat('tongue', np.random.rand(40, 2), D, -.002)
    flat('chest', fur(curve([(-.665, -.02), (-.62, .045), (-.50, .078), (-.30, .070), (-.12, .080), (-.03, .075), (.030, .040), (.056, -.020), (.050, -.090), (.010, -.150), (-.08, -.170), (-.25, -.160), (-.45, -.115), (-.56, -.12), (-.65, -.10)], 40), .0075, 5), D, .004)
    S['legs'] = []
    for x, k in ((-.045, 1), (.012, .92)): S['legs'].append(flat('leg', fur(curve([(x - .035, -.08), (x - .024, -.20), (x - .016, -.30), (x - .018, -.42), (x - .014, -.475), (x + .040, -.478), (x + .042, -.462), (x + .016, -.440), (x + .014, -.30), (x + .026, -.20), (x + .040, -.08)], 16) * (1, 1.2), .0035, 6), D, .005 + .002 * k))
    for x, k in ((0., 1), (.055, .9)): o = flat('hind', fur(curve([(x - .09, .03), (x - .085, -.08), (x - .035, -.19), (x - .065, -.26), (x - .058, -.29), (x - .030, -.40), (x - .028, -.468), (x + .034, -.478), (x + .034, -.462), (x + .002, -.440), (x - .004, -.36), (x - .018, -.27), (x + .030, -.18), (x + .055, -.06), (x + .03, .02)], 14) * (1, 1.2), .004, 8), D, .009 + .002 * k); o.location.x = -.56; S['legs'].append(o)
    flat('tail', fur(curve([(-.64, .03), (-.70, .06), (-.755, .13), (-.765, .20), (-.745, .245), (-.735, .20), (-.720, .14), (-.68, .09), (-.62, .055)], 14), .010, 9), D, .012)
    b = K.lathe('drop', [(0, -.0032), (.0024, -.0020), (.0030, 0), (.0021, .0026), (0, .0060)], wt, 20); b.hide_render = True; f2 = K.lathe('dropsh', [(0, -.0040), (.0030, -.0020), (.0036, 0), (.0021, .0030), (0, .0070)], fl, 12); f2.hide_render = True; S['dr'] = [K.add('drop', f2.data) for _ in range(10)]; S['o'] += S['dr']
    for o in S['o']: o.visible_camera = o.visible_glossy = o.visible_diffuse = o.visible_transmission = False
    S['motes'] = motes(K, ((-.7, -.9, .2), (.4, -.1, 1.)), 40, .0007, '#fff2d8'); S['cam'] = K.cam(50, 5.); return S
def lap(t):
    x = 0.
    for k in LAPS: u = (t - k) / P_; x = max(x, math.sin(math.pi * u) if 0 < u < 1 else 0)
    return x
RIM = np.array((BX - .004, BH + .165)); LICK = (STOP + .10, STOP + .48); G2 = W.a(3) - .2
CAM = [(0, (.10, -2.05, .62), (.00, 0, .545), 57, 5.), (GO + .2, (.09, -1.98, .62), (-.01, 0, .55), 57, 5.), (G2, (-.12, -1.76, .97), (BX + .045, Y0, BH + .135), 55, 5.), (DURATION, (-.17, -1.64, 1.02), (BX + .040, Y0, BH + .125), 55, 5.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; dn = max(ease(LAPS[0] - .8, LAPS[0] - .05, t) * (1 - ease(W.b(0) + .55, W.b(0) + 1.05, t)), ease(W.a(1) + .5, W.a(1) + 1.1, t) * (1 - ease(STOP, STOP + .5, t))); lp = lap(t); cm = ease(-.9, .9, t); go = ease(GO, GO + 1.3, t); bob = .006 * math.cos(2 * math.pi * t / P_) * dn; wk = math.sin(7 * t) * (1 - ease(.5, .9, t)) * .010 if t < GO else .008 * math.sin(9 * t)
    sh = np.array((RIM[0] - .315 - .30 * (1 - cm), .575 + wk + .004 * math.sin(3 * t))); D = S['dog']; ck = math.cos(math.pi * ease(GO, GO + .75, t)); sx = math.copysign(max(.30, abs(ck)), ck); mv = 1.25 * max(0, t - GO - .1) ** 1.35; D.scale = (sx, 1, 1); D.location = (sh[0] - .22 * (1 - sx) - mv, Y0, sh[1]); st_ = max(1 - ease(.45, .85, t), ease(GO, GO + .3, t))
    nose = np.array(mix(np.array((-.050 - .02 * (1 - cm), .085)), np.array((.012, .022)), dn)) + RIM + (0, bob) + (0, .004 * math.sin(2.1 * t)); nose = nose - (.30 * (1 - cm), -.03 * go); pit = mix(-.12 - .05 * math.sin(1.7 * t), -.56, dn) + .05 * lp * dn + .30 * go; hj = nose - np.array((.212 * math.cos(pit), .212 * math.sin(pit))); h = hj - sh; S['hd'].location = (h[0], 0, h[1]); S['hd'].rotation_euler = (0, -pit, 0)
    # the neck, from the shoulders to the back of the head
    A, B = np.array((-.050, -.030)), h + np.array((math.cos(pit) * .006 - math.sin(pit) * -.012, math.sin(pit) * .006 + math.cos(pit) * -.012)); u = np.linspace(0, 1, 120); m = (A + B) / 2 + np.array((-.03, .030)); Q = (1 - u)[:, None] ** 2 * A + 2 * (u * (1 - u))[:, None] * m + u[:, None] ** 2 * B; T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; n = np.stack([-T[:, 1], T[:, 0]], -1); w = np.interp(u, [0, .3, .7, 1], [.120, .096, .074, .064])[:, None]; g = np.random.default_rng(7).random((2, 120)) ** 2 * .006; setv(S['nk'].data, np.concatenate([np.stack([(Q + n * (w + g[0][:, None]))[:, 0], np.full(120, .003), (Q + n * (w + g[0][:, None]))[:, 1]], -1), np.stack([(Q - n * (w + g[1][:, None]))[:, 0], np.full(120, .003), (Q - n * (w + g[1][:, None]))[:, 1]], -1)[::-1]]))
    
    for o, ph in zip(S['legs'], (0, 3.1, 2.2, 5.3)): o.rotation_euler = (0, .30 * st_ * math.sin(8.5 * t + ph), 0)
    lk = sum(math.sin(math.pi * min(1, max(0, (t - k) / .36))) for k in LICK); pant = .5 + .5 * math.sin(2 * math.pi * 3.1 * t); idle = (1 - dn) * (1 - min(1, lk)); op = .10 + .10 * lp + .16 * idle * ease(-1, .1, t) + .05 * pant * idle; S['jw'].rotation_euler = (0, op, 0); S['e1'].rotation_euler = (0, -.30 * dn + .10 * math.sin(3 * t) * (1 - dn) + .4 * math.exp(-((t - W.a(1)) / .12) ** 2), 0); S['e2'].rotation_euler = (0, -.38 * dn - .08 + .35 * math.exp(-((t - W.a(1) - .1) / .12) ** 2), 0)
    # the tongue: down into the water and back, curled; between, it hangs
    L = .010 + .062 * lp * dn + (.040 + .006 * pant) * idle + .030 * lk; u = np.linspace(0, 1, 20); cu = (2.0 * lp) * dn + .9 * idle - 2.2 * lk; an = pit - .25 - cu * u ** 1.3 - (.35 * dn); st = h + .150 * np.array((math.cos(pit), math.sin(pit))) + .016 * np.array((math.sin(pit), -math.cos(pit))) + (.020 * math.cos(pit - .3) * lk, 0); ds = (L + .02) / 19; x, z = st[0] + np.cumsum(np.cos(an) * ds), st[1] + np.cumsum(np.sin(an) * ds); w = .0075 * np.sqrt(np.clip(1 - np.clip((u - .72) / .28, 0, 1) ** 2, 0.02, 1)); nx, nz = -np.sin(an) * w, np.cos(an) * w; setv(S['tg'].data, np.concatenate([np.stack([x + nx, 0 * x - .002, z + nz], -1), np.stack([x - nx, 0 * x - .002, z - nz], -1)[::-1]]))
    # drops: from the muzzle, and from the seam of the shoe while there is water in it
    T_ = [(l + P_ * .8, 0) for l in LAPS[2::2]] + [(W.b(0) + .8, 0), (W.b(0) + 1.15, 0), (STOP + .55, 0), (STOP + .8, 0)] + [(k, 1) for k in np.arange(-.2, STOP + 3, .55)]; act = [(t - a, k) for a, k in T_ if 0 <= t - a < .42]
    for q, o in enumerate(S['dr']):
        o.hide_render = q >= len(act)
        if q < len(act): v, k = act[q]; p0 = (nose[0] - .012, nose[1] - .030) if k == 0 else (BX + .135, BH + .040); o.location = (p0[0] + (0 if k == 0 else .05 * v), Y0 - .001, p0[1] - 4.9 * v * v); o.hide_render = bool(o.location[2] < .3)
    lv = .148 - .118 * ease(LAPS[0], STOP, t); x, y = S['w0']; an_ = np.linspace(0, 2 * math.pi, x.shape[1], endpoint=False); rr = np.linspace(0, 1, 12)[:, None]; k = 1. if lv > .1 else 1.; X, Y = x * rr * k, y * rr * k; Z = np.full(X.shape, lv) + .0012 * np.sin(40 * X + 5 * t) * dn; setv(S['w'].data, np.stack([X, Y, Z], -1)); S['w'].hide_render = False
    for o in S['o']: o.hide_render = bool(o.hide_render) if o in S['dr'] else bool(t > GO + 2.2)
    S['motes'](t); shoot(S, CAM, t, keys(t, (GO + .2, -.02), (G2, -.02)), sway=.5)
