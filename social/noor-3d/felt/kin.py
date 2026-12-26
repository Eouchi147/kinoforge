"""The puppets of Little Lantern. Everybody faces +x when the heading is 0; the camera stands at -y, so a puppet that looks at us has the heading -90 degrees (US). Nobody here stands for a real person: people of the stories are never puppets."""
from kit import *
US = -math.pi / 2; RX = (0, math.radians(90), 0)
def blink(t, k=0): return any(0 <= (t + 1.37 * k) % p < .13 for p in (3.7, 5.9))
def show(o, on): o.hide_render = not on; [show(c, on) for c in o.children]
class Puppet:
    """e: where it stands; b: body; h: head; ear, arm, leg, foot: lists of (joint, side); f: face; home: where the joints rest"""
    def __init__(p, S, **k): p.S = S; p.ear, p.arm, p.leg, p.foot, p.f, p.k = [], [], [], [], None, k.get('k', 0); p.__dict__.update(k); p.r0 = {}
    def rest(p): p.r0 = {id(o): tuple(o.location) for o in [p.b, p.h, *[j for q in (p.ear, p.arm, p.leg, p.foot) for j, _ in q]] if o}; return p
    def at(p, x, y, z=0., a=US): p.e.location = (x, y, z); p.e.rotation_euler = (0, 0, a); return p
    def look(p, yaw=0., pit=0., tilt=0.): p.h.rotation_euler = (tilt, -pit, yaw); return p
    def face(p, smile=.6, shut=0., t=0., mouth=None):
        """one thread mouth of seven, changed like the mouths of real stop motion; shut: eyes closed"""
        F = p.f; i = int(round(min(1, max(0, smile)) * 6)); [setattr(o, 'hide_render', q != i or mouth is not None) for q, o in enumerate(F['m'])]; cl = shut > .5 or blink(t, p.k); [setattr(c, 'hide_render', cl) for j in F['o'] for c in j.children]; [setattr(c, 'hide_render', not cl) for j in F['s'] for c in j.children]
        for o in F['ch']: o.scale = (.55 + .55 * smile,) * 3
        if 'open' in F: F['open'].hide_render = mouth is None; F['open'].scale = (1, .6 + .4 * (mouth or 0), .25 + .9 * (mouth or 0))
        return p
    def wave(p, l=0., r=0., lo=.12, ro=.12):
        """arms: l, r lifted forward, lo, ro away from the body (radians)"""
        for j, s in p.arm: a, o = (l, lo) if s > 0 else (r, ro); j.rotation_euler = (s * o, -a, 0)
        return p
    def ears(p, l=0., r=None):
        r = l if r is None else r
        for j, s in p.ear: j.rotation_euler = (-s * (.10 + .5 * max(0, l if s > 0 else r)), -.9 * min(0, l if s > 0 else r) * -1, 0)
        return p
    def step(p, t, go=1., f=8.2, up=.10):
        """little hops while it walks"""
        q = abs(math.sin(t * f)) * go; p.b.location.z = p.r0[id(p.b)][2] + up * q; p.b.rotation_euler = (.05 * math.sin(t * f) * go, .05 * go, 0)
        for j, s in p.foot: j.rotation_euler = (0, -.55 * max(0, math.sin(t * f + (0 if s > 0 else math.pi))) * go, 0); j.location.z = p.r0[id(j)][2] + up * .8 * max(0, math.sin(t * f + (0 if s > 0 else math.pi))) * go
        return p
    def stand(p):
        """back to rest: body, feet"""
        for o in (p.b, *[j for j, _ in p.foot]): o.location = p.r0[id(o)]; o.rotation_euler = (0, 0, 0)
        p.b.scale = (1, 1, 1); p.e.rotation_euler = (0, 0, p.e.rotation_euler[2]); return p
    def sit(p, k=1.):
        """down on the floor, the feet to the front"""
        x, y, z = p.r0[id(p.b)]; p.b.location = (x, y, z - .15 * k)
        for j, s in p.foot: x, y, z = p.r0[id(j)]; j.location = (x + .27 * k, y + s * .02 * k, z + .07 * k); j.rotation_euler = (0, -1.15 * k, s * .25 * k)
        return p
    def lie(p, k=1., flat=.80, a=None):
        """falls on its back, the face to the sky, the head away from where it looked"""
        a = p.e.rotation_euler[2] if a is None else a; p.e.rotation_euler = (0, -math.pi / 2 * k, a); p.e.location.z = .27 * k; p.b.scale = (1 - (1 - flat) * k, 1, 1); return p
    def walk(p, t, go=1., f=6., swing=.5, up=.05):
        """four legs"""
        for i, (j, s) in enumerate(p.leg): q = t * f + (0, math.pi, math.pi, 0)[i]; j.rotation_euler = (0, -swing * math.sin(q) * go, 0); j.location.z = p.r0[id(j)][2] + .06 * max(0, math.cos(q)) * go
        p.b.location.z = p.r0[id(p.b)][2] + up * abs(math.sin(t * f)) * go; return p
    def breathe(p, t, g=.012): k = g * math.sin(t * 3.2 + p.k); p.b.scale = (1 - k * .5, 1 - k * .5, 1 + k); return p
def face(S, par, M, wd, eyes, es, cheeks=True, th=.013, hole=False):
    """M: centre and radii of the muzzle; wd: half the width of the widest smile; eyes: x, y, z of the one at y > 0 and how far it looks to its side; es: its size"""
    K = S.K; c, q = A(M[0], float), A(M[1], float); f = dict(m=[], o=[], s=[], ch=[])
    for i in range(7):
        k = i / 6; W = wd * (.42 + .58 * k); y = np.linspace(-1, 1, 15); z = c[2] - q[2] * .30 + (y ** 2) * wd * (-.10 + .95 * k) - .10 * wd * k; X = c[0] + q[0] * np.sqrt(np.clip(1 - (y * W / q[1]) ** 2 - ((z - c[2]) / q[2]) ** 2, .02, 1)) + th * .55; P = [tube(np.stack([X, c[1] + y * W, z], 1), th, 7)]
        if k > .3: P += [tube([(X[j] + .002, c[1] + y[j] * W, z[j] - .07 * wd), (X[j] + .004, c[1] + y[j] * W + s * .02 * k, z[j] + wd * .10)], th * .8, 6) for j, s in ((0, -1), (14, 1))]
        f['m'].append(S.merge('mouth', P, S.thread, par=par))
    if hole: f['open'] = S.merge('mopen', [egg((0, 0, 0), (th * 1.2, wd * .42, wd * .42))], S.mat('gum', '#7c2418', .7), par=par, loc=(c[0] + q[0] * .93, c[1], c[2] - q[2] * .34)); f['open'].hide_render = True
    for s in (-1, 1):
        j = K.empty('fe', (eyes[0], s * eyes[1], eyes[2]), par); j.rotation_euler = (0, -.10, s * eyes[3]); K.lathe('bead', [(0, es * .55), (es * .6, es * .42), (es * .95, es * .05), (es * .9, -es * .4)], S.bead, 30, par=j, rot=RX); K.lathe('spk', [(0, .010), (es * .2, .005), (es * .26, 0)], S.spark, 16, par=j, loc=(es * .46, -es * .30, es * .34), rot=RX); f['o'].append(j)
        j = K.empty('fs', (eyes[0], s * eyes[1], eyes[2]), par); j.rotation_euler = (0, -.10, s * eyes[3]); S.merge('arc', [tube([(es * .35 - .05 * (y / es) ** 2 * es, y, es * .45 - y * y / es * .85) for y in np.linspace(-es * 1.15, es * 1.15, 11)], th * .95, 7)], S.bead, par=j); f['s'].append(j)
        if cheeks: f['ch'].append(S.wool('cheek', (0, 0, 0), (.54 * es, .9 * es, .76 * es), 300, .02, 'coral', 6, par=par, loc=(eyes[0] - .01, s * (eyes[1] + es * 1.15), eyes[2] - es * 2.1)))
    return f
def rabbit(S, fur='#c99a6a', inner='#eab49a', dress='#edb23c', who='girl', k=0):
    """A rabbit child, about 1.35 to the top of the head. who: girl, boy, papa, mama, gran (old lady), grandpa."""
    K = S.K; r = np.random.default_rng(14 + k); e = K.empty('bun'); b = K.empty('bb', par=e); a = np.linspace(0, 2 * math.pi, 120); z = np.linspace(0, 1, 30); AA, Z = np.meshgrid(a, z); man = who in ('boy', 'papa', 'grandpa'); fl, wv = (.11, .015) if man else (.21, .06); R = lambda zz, u: (.20 + fl * (1 - zz) ** 1.2 + (.06 * np.sin(math.pi * np.clip(zz, 0, 1)) if man else 0)) * (1 + wv * (1 - zz) * np.sin(u * 9)); q = R(Z, AA); K.grid('dress', q * np.cos(AA), q * np.sin(AA), .17 + .55 * Z, S.felt(dress), par=b); K.lathe('under', [(0, .205), (.20 + fl * .93, .205)], S.felt(dress), 40, par=b); S.stitches(np.stack([q[2] * np.cos(a) * 1.02, q[2] * np.sin(a) * 1.02, 0 * a + .235], 1), 'linen', .10, .4, .010, lift=(0, 0, 0), par=b); n = 6000; u, zz = r.uniform(0, 2 * math.pi, n), r.random(n); q = R(zz, u); S.merge('drf', [fuzz(np.stack([q * np.cos(u), q * np.sin(u), .17 + .55 * zz], 1), np.stack([np.cos(u), np.sin(u), 0 * u], 1), .026, .0026, r, wild=1.4)], dress, par=b)
    if man: [S.wool('btn', (0, 0, 0), (.018, .028, .028), 90, .008, 'linen', 3, par=b, loc=(float(R(np.array([.19 / .55 + .22 * i]), np.array([0.]))[0]) + .022, 0, .36 + .12 * i)) for i in range(3)]
    h = K.empty('bh', (0, 0, .72), b); S.soft('bhead', [egg((0, 0, .27), (.29, .31, .29)), egg((.10, .12, .16), (.18, .15, .13)), egg((.10, -.12, .16), (.18, .15, .13))], fur, (9000, .032, 1.3, .0028), .028, 6, par=h); S.soft('muz', [egg((.20, 0, .15), (.13, .155, .105))], 'linen', (1800, .022, 1.2, .0024), .024, 3, par=h); S.merge('nose', [egg((.335, 0, .205), (.020, .030, .019))], '#b8644c', par=h); S.soft('nape', [egg((0, 0, -.03), (.21, .22, .10))], fur, (900, .026, 1.3, .0026), .03, 3, par=h); p = Puppet(S, e=e, b=b, h=h, k=k)
    for s in (-1, 1):
        j = K.empty('bear', (-.03, s * .13, .50), h); g = K.empty('beq', par=j); g.scale = (.55, 1, 1); S.soft('bearm', [rod([(0, 0, 0), (-.02, s * .02, .22), (-.04, s * .03, .48), (-.03, s * .03, .66)], (.075, .105, .10, .05))], fur, (2600, .032, 1.3, .0028), .024, 4, par=g); q = np.linspace(.08, .62, 10); W = .062 * np.sin(math.pi * np.linspace(.12, .95, 10)) ** .6; y = np.linspace(-1, 1, 5); K.grid('bein', .080 - .03 * (y[None] ** 2) - .045 * q[:, None], s * .028 + W[:, None] * y[None], q[:, None] * np.ones(5), S.felt(inner), par=j); p.ear.append((j, s))
        j = K.empty('ba', (.02, s * .225, .645), b); S.soft('barm', [rod([(0, 0, -.06), (.01, s * .01, -.20), (.02, s * .01, -.36)], (.060, .056, .054)), egg((.02, s * .01, -.41), (.066, .060, .070))], fur, (1700, .026, 1.3, .0026), .024, 4, par=j); S.soft('sleeve', [rod([(0, 0, .02), (0, 0, -.10), (0, 0, -.17)], (.075, .088, .100))], dress, (800, .024, 1.3, .0026), .024, 3, par=j); p.arm.append((j, s))
        j = K.empty('bf', (0, s * .13, 0), e); S.soft('bfoot', [egg((.07, 0, .065), (.17, .085, .062)), rod([(0, 0, .06), (0, 0, .28)], .06)], fur, (1200, .024, 1.3, .0026), .024, 4, par=j); p.foot.append((j, s))
    p.f = face(S, h, ((.20, 0, .15), (.137, .162, .112)), .100, (.262, .135, .315, .42), .046, True, .0085, hole=True); S.soft('btail', [egg((-.36, 0, .34), (.10, .10, .10))], 'linen', (800, .05, 1.6, .0035), .025, 3, par=b)
    if who in ('mama', 'gran'):  # a scarf of felt round the face, the ears come out of it
        sc = {'mama': 'teal', 'gran': '#b57893'}[who]; q = np.linspace(-2.35, 2.35, 40); u = np.linspace(0, 1, 12); Q, U = np.meshgrid(q, u); Q = Q * (1 + .30 * np.clip(U * 1.6, 0, 1)); rr = np.sqrt(np.clip(1 - (U * .98) ** 2, 0, 1)) if 0 else 1 - .92 * U ** 2.2; S.cloth('scarf', .15 - .50 * U ** .8, .345 * rr * np.sin(Q), .255 + .345 * rr * np.cos(Q), sc, .02, (5000, .022), par=h); S.soft('scarfn', [egg((.02, 0, -.03), (.27, .30, .10)), egg((.17, .06, -.10), (.09, .11, .13))], sc, (1600, .022, 1.3, .0025), .025, 5, par=h); S.stitches(np.stack([0 * q + .165, .352 * np.sin(q), .255 + .352 * np.cos(q)], 1), 'linen', .08, .4, .009, lift=(.008, 0, 0), par=h)
    if who in ('gran', 'grandpa'): S.merge('glass', [tube(np.stack([.318 - .30 * np.abs(s * .135 + .080 * np.cos(a)) + .03, s * .135 + .080 * np.cos(a), .315 + .080 * np.sin(a)], 1), .010, 7) for s in (-1, 1)] + [tube([(.332, -.056, .325), (.343, 0, .335), (.332, .056, .325)], .009, 6)] + [tube([(.283, s * .214, .325), (.10, s * .325, .33)], .008, 5) for s in (-1, 1)], 'gold', par=h)
    if who in ('papa', 'grandpa'):
        c = {'papa': '#5b4026', 'grandpa': 'linen'}[who]; q = ball(r, 2600); q[:, 2] = -np.abs(q[:, 2]); S.merge('beard', [fuzz(A([.20, 0, .07]) + q * (.13, .16, .06), q * (.6, .6, 1) + (.2, 0, -.6), .20 if who == 'grandpa' else .13, .004, r, wild=.5)], c, par=h); S.merge('brow', [fuzz(A([.27, s * .14, .435]) + ball(r, 260) * (.02, .07, .015), ball(r, 260) * .5 + (.5, 0, .3), .06, .0035, r, wild=.8) for s in (-1, 1)], c, par=h)
    if who == 'grandpa': K.lathe('bald', [(0, .075), (.10, .062), (.155, .030), (.17, 0), (0, 0)], S.mat('bald', '#f0c9a0', .18, Coat_Weight=.6), 50, par=h, loc=(.03, 0, .505))
    return p.rest()
def beast(S, c, body=(.55, .34, .34), z=.80, leg=(.42, .20, .10), neck=((.45, 0, .12), (.62, 0, .40), .20), head=(.26, .24, .23), muz=((.24, 0, -.05), (.17, .15, .12)), mc='cream', ear='round', ec=None, hoof='dark', hair=(12000, .05, 1.4, .0042), tail='tuft', mane=None, extra=(), k=0, eye=(.17, .13, .08, .55), es=.045, smile=.10, paint=None, cheeks=True, nose='bead', belly=None):
    """Any animal on four legs: body radii, z of its middle, legs (x, y, thickness), neck from and to and how thick, head radii, muzzle."""
    K = S.K; e = K.empty('beast'); b = K.empty('bo', (0, 0, z), e); P = [egg((0, 0, 0), body), egg((-.45 * body[0], 0, .02), (body[0] * .62, body[1] * .98, body[2] * .96)), egg((.45 * body[0], 0, .03), (body[0] * .60, body[1] * .94, body[2] * .98)), *extra]; S.soft('body', P, c, hair, .04, 6, par=b, paint=paint); n0, n1, nr = A(neck[0], float), A(neck[1], float), neck[2]; nk = K.empty('neck', tuple(n0), b); m = (n1 - n0) * .5 + A([.10 * np.linalg.norm(n1 - n0), 0, -.10 * np.linalg.norm(n1 - n0)]); S.soft('neckf', [rod([(0, 0, 0), tuple(m), tuple(n1 - n0)], (nr * 1.15, nr, nr * .92))], c, (int(hair[0] * .35), *hair[1:]), .035, 5, par=nk, paint=paint); h = K.empty('bhd', tuple(n1 - n0), nk); S.soft('head', [egg((0, 0, 0), head)], c, (int(hair[0] * .4), hair[1] * .8, *hair[2:]), .028, 5, par=h); mm, mr = muz; S.soft('muzz', [egg(mm, mr)], mc, (1800, .025, 1.2, .0026), .024, 3, par=h); p = Puppet(S, e=e, b=b, h=h, neck=nk, k=k)
    if nose == 'bead': S.merge('nos', [egg((mm[0] + mr[0] * .86, 0, mm[2] + mr[2] * .50), (.030, .045, .032))], S.bead, par=h)
    elif nose == 'two': S.merge('nos', [egg((mm[0] + mr[0] * .88, s * mr[1] * .38, mm[2] + mr[2] * .35), (.014, .020, .024)) for s in (-1, 1)], 'dark', par=h)
    for s in (-1, 1):
        j = K.empty('ear', (-.05, s * head[1] * .72, head[2] * .62), h); cc = ec or c
        if ear == 'round': S.soft('eaf', [egg((0, s * .05, .07), (.045, .085, .085))], cc, (500, .03, 1.2, .003), .022, 4, par=j)
        elif ear == 'long': S.soft('eaf', [rod([(0, 0, 0), (-.02, s * .05, .20), (-.02, s * .07, .40)], (.055, .085, .035))], cc, (900, .03, 1.2, .003), .022, 4, par=j)
        elif ear == 'flop': S.soft('eaf', [rod([(0, 0, 0), (.0, s * .12, -.05), (.02, s * .16, -.24), (.03, s * .15, -.34)], (.05, .085, .10, .07))], cc, (900, .045, 1.4, .003), .022, 4, par=j)
        elif ear == 'small': S.soft('eaf', [egg((-.03, s * .06, .04), (.035, .075, .05), (s * .5, 0, 0))], cc, (300, .025, 1.2, .003), .020, 3, par=j)
        elif ear == 'big': S.soft('eaf', [egg((-.02, s * .20, -.03), (.035, .24, .27))], cc, (1500, .02, 1.2, .003), .028, 4, par=j); K.grid('eain', *(lambda X, Y: (.022 + 0 * X, s * .20 + .17 * X * np.cos(Y), -.03 + .20 * X * np.sin(Y)))(*np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, 2 * math.pi, 30))), S.felt('#e8a894'), par=j)
        p.ear.append((j, s))
    lx, ly, lr = leg
    for i, (x, y) in enumerate(((lx, -ly), (lx, ly), (-lx, -ly), (-lx, ly))): j = K.empty('leg', (x, y, z * .92), e); L = z * .92; S.soft('legf', [rod([(0, 0, 0), (0, 0, -L * .5), (.01, 0, -L + lr * .8)], (lr * 1.12, lr * .92, lr * .88))], c, (int(hair[0] * .10), hair[1] * .7, *hair[2:]), .026, 4, par=j); K.lathe('hoof', [(0, -L), (lr * 1.02, -L), (lr * 1.10, -L + .05), (lr * .92, -L + .14), (0, -L + .15)], S.felt(hoof), 28, par=j); p.leg.append((j, 1 if y > 0 else -1))
    j = K.empty('tail', (-body[0] * 1.0, 0, body[2] * .25), b); p.tail = j
    if tail == 'tuft': S.merge('tl', [tube([(0, 0, 0), (-.10, 0, -.12), (-.13, 0, -.34)], (.04, .032, .026), 7)], c, par=j); r = np.random.default_rng(4); q = ball(r, 500); S.merge('tuf', [fuzz(A([-.13, 0, -.36]) + q * (.04, .04, .05), q * .4 + (0, 0, -1), .14, .004, r, wild=.6)], mane or 'brown', par=j)
    elif tail == 'wag': S.soft('tl', [rod([(0, 0, 0), (-.14, 0, .10), (-.20, 0, .28)], (.055, .06, .035))], c, (900, .06, 1.4, .0035), .022, 3, par=j)
    elif tail == 'ball': S.soft('tl', [egg((-.04, 0, .06), (.12, .10, .11))], c, (700, .06, 1.5, .004), .025, 3, par=j)
    if mane:
        r = np.random.default_rng(7); q = r.uniform(0, 1, 2200); X = n0 - n0 + (n1 - n0) * q[:, None] + A([-nr * .9, 0, nr * .35]); X[:, 1] += r.normal(0, .02, 2200); S.merge('mane', [fuzz(X, np.stack([-.4 + 0 * q, .6 * r.choice([-1, 1], 2200), .7 + 0 * q], 1), .16, .005, r, wild=.6)], mane, par=nk)
    p.f = face(S, h, muz, smile, eye, es, cheeks, .011, hole=True); return p.rest()
def camel(S, k=0, c='#c9a06a', load=None, cloth=('coral', 'gold')):
    """about 2.4 high; its long neck turns; heavy eyelids"""
    p = beast(S, c, (.72, .36, .38), 1.10, (.50, .21, .095), ((.62, 0, .05), (1.12, 0, .78), .17), (.20, .17, .17), ((.20, 0, -.04), (.19, .13, .11)), '#e2c79a', 'small', None, '#8a6a44', (15000, .06, 1.5, .0045), 'tuft', None, [egg((-.05, 0, .42), (.36, .22, .30))], k, (.09, .135, .06, .85), .042, .09, nose='two'); K = S.K; p.lid = []
    for s in (-1, 1): j = K.empty('lid', (.082, s * .132, .068), p.h); j.rotation_euler = (0, 0, s * .85); S.merge('lidf', [egg((.004, 0, .020), (.040, .050, .030))], c, par=j); S.merge('lash', [tube([(.040, y, -.002), (.066, y * 1.3, -.016)], .0045, 4) for y in np.linspace(-.036, .036, 6)], S.bead, par=j); p.lid.append((j, s))
    r = np.random.default_rng(3); q = ball(r, 1600); S.merge('cap', [fuzz(A([-.08, 0, .13]) + q * (.12, .12, .06), q + (0, 0, .5), .10, .0045, r, wild=1.)], '#a87d48', par=p.h); q = ball(r, 2600); S.merge('hum', [fuzz(A([-.05, 0, .60]) + q * (.24, .16, .14), q + (0, 0, .4), .13, .005, r, wild=1.)], '#a87d48', par=p.b)
    if cloth:
        X, Y = np.meshgrid(np.linspace(-.42, .34, 40), np.linspace(-1.35, 1.35, 60)); hz = .40 * np.exp(-((X + .05) / .30) ** 2); S.cloth('sadd', X, (.40 + .03 * np.abs(Y)) * np.sin(Y), .02 + (.42 + hz * .85) * np.cos(Y), cloth[0], .03, (5000, .03), par=p.b); S.merge('fri', [tube([(x, s * .432, -.075), (x + .01, s * .445, -.13), (x, s * .44, -.19)], .014, 5) for s in (-1, 1) for x in np.linspace(-.41, .33, 20)], cloth[1], par=p.b); S.stitches([(x, -.445, .02) for x in np.linspace(-.40, .32, 20)], cloth[1], .09, .45, .013, lift=(0, -.012, 0), par=p.b)
    p.load = None
    if load:
        g = K.empty('load', par=p.b); p.load = g
        for s in (-1, 1): S.soft('sack', [egg((-.05, s * .58, .05), (.34, .20, .30)), egg((-.05, s * .55, .36), (.12, .10, .08))], ('#b98a56', '#a5794a')[s > 0], (3500, .025, 1.4, .0032), .035, 5, par=g); S.merge('rope', [tube([(-.05 + .30 * math.cos(q), s * .58 + .215 * math.sin(q), .08) for q in np.linspace(0, 6.283, 30)], .016, 6)], 'linen', par=g)
        for i, (x, c_, k_) in enumerate(((-.05, 'teal', .24), (.02, 'plum', .20), (-.08, 'gold', .16))[:load]): S.wool('roll', (0, 0, 0), (.20, .40 * (1 - .12 * i), k_ * .62), 1800, .028, c_, 20 + i, par=g, loc=(x, 0, .80 + .25 * i)); S.merge('rrope', [tube([(x + .21 * math.cos(q), y * (1 - .12 * i), .80 + .25 * i + k_ * .66 * math.sin(q)) for q in np.linspace(0, 6.283, 26)], .012, 5) for y in (-.18, .18)], 'linen', par=g)
    def nod(yaw=0., pit=0., head=0., hy=0., lid=.35, tilt=0.):
        """neck to its side and up, head on it"""
        p.neck.rotation_euler = (0, -pit, yaw); p.h.rotation_euler = (tilt, -head, hy)
        for j, s in p.lid: j.rotation_euler = (0, .85 * lid - .55, s * .85); j.location.z = .068 - .012 * lid
        return p
    p.nod = nod; return p
def dog(S, k=0, c='#c98f56'):
    p = beast(S, c, (.42, .23, .23), .46, (.28, .13, .068), ((.34, 0, .10), (.50, 0, .32), .14), (.22, .20, .19), ((.19, 0, -.05), (.15, .115, .09)), 'cream', 'flop', '#8a5a30', '#8a5a30', (9000, .045, 1.5, .0036), 'wag', None, (), k, (.150, .095, .075, .45), .036, .085); p.tongue = S.merge('tong', [egg((0, 0, -.055), (.018, .035, .07))], '#e58a8a', par=p.h, loc=(.27, 0, -.115)); return p
def donkey(S, k=0): return beast(S, '#a39a8c', (.52, .28, .29), .82, (.36, .16, .075), ((.44, 0, .10), (.72, 0, .46), .15), (.21, .16, .17), ((.22, 0, -.06), (.18, .125, .11)), 'cream', 'long', None, 'dark', (11000, .035, 1.3, .0036), 'tuft', '#5a4a3c', (), k, (.10, .125, .06, .75), .040, .09, nose='two')
def lion(S, k=0):
    p = beast(S, '#dba852', (.36, .20, .21), .42, (.24, .11, .062), ((.28, 0, .08), (.40, 0, .26), .13), (.20, .19, .18), ((.17, 0, -.05), (.12, .11, .08)), 'cream', 'round', None, '#b9853a', (7000, .03, 1.3, .0032), 'tuft', None, (), k, (.150, .080, .055, .35), .030, .075); r = np.random.default_rng(3)
    if k % 2 == 0: q = ball(r, 5200); q = q[q[:, 0] < .35]; S.merge('mane', [fuzz(q * (.12, .21, .20) + (-.04, 0, 0), q * (.5, 1, 1), .17, .007, r, wild=.7)], '#a4562c', par=p.h)
    return p
def elephant(S, k=0, c='#8fa3b3', soft=1.):
    """a toy to love: patched, one button eye bigger than the other"""
    p = beast(S, c, (.38, .27, .28), .42, (.23, .14, .095), ((.24, 0, .12), (.40, 0, .24), .19), (.22, .21, .21), ((.17, 0, -.03), (.08, .09, .08)), c, 'big', None, '#e8dcc0', (8000, .018, 1.2, .003), 'tuft', None, (), k, (.165, .10, .06, .45), .034, .06, nose=None); p.trunk = K_ = S.K.empty('trk', (.20, 0, -.03), p.h); S.soft('trunk', [rod([(0, 0, 0), (.13, 0, -.07), (.17, 0, -.22), (.23, 0, -.31), (.31, 0, -.30)], (.085, .072, .058, .050, .045))], c, (1500, .018, 1.2, .003), .02, 4, par=K_); S.merge('patch', [egg((.06, -.262, .10), (.11, .02, .10))], 'coral', par=p.b); S.stitches([(.06 + .115 * math.cos(q), -.285, .10 + .105 * math.sin(q)) for q in np.linspace(0, 6.283, 40)], 'linen', .05, .4, .007, lift=(0, -.006, 0), par=p.b); return p
def bird(S, c1='coral', c2='linen', k=0, crest=False, size=.32, legs=True):
    """A small felt bird: wings beat, the head turns. crest: the crown of a hoopoe"""
    K = S.K; e = K.empty('bird'); e.scale = (size / .8,) * 3; b = K.empty('bb', (0, 0, .52), e); S.soft('bbody', [egg((0, 0, 0), (.42, .30, .30)), egg((.16, 0, .06), (.28, .26, .26))], c1, (5200, .055, 1.5, .0048), .035, 5, par=b, paint=(lambda P: ((P[:, 2] < .02) & (P[:, 0] > -.20)).astype(int), (c1, c2))); t = np.linspace(0, 1, 10); j = K.empty('bt', (-.34, 0, .04), b); S.merge('btail', [tube([(-.62 * x, a * (.03 + .20 * x), .14 * x) for x in t], np.interp(t, (0, .5, 1), (.05, .085, .03)), 8) for a in (-1, 0, 1)], c1 if not crest else 'dark', par=j)
    h = K.empty('bh', (.24, 0, .30), b); S.soft('bhead', [egg((.04, 0, .08), (.23, .22, .22))], c1, (2600, .045, 1.5, .0042), .03, 4, par=h); L = .20 if not crest else .46; S.merge('beak', [tube(bez((.22, 0, .08), (.22 + L * .5, 0, .10), (.22 + L, 0, .02 if not crest else -.06)), np.linspace(.055 if not crest else .036, .006, 12), 10)], 'gold' if not crest else 'dark', par=h); p = Puppet(S, e=e, b=b, h=h, k=k, tail=j); p.wing = []; p.eyes, p.lids = [], []
    for s in (-1, 1):
        o = K.empty('beye', (.17, s * .165, .14), h); o.rotation_euler = (0, 0, s * .85); K.lathe('bd', [(0, .034), (.034, .026), (.052, .004), (.05, -.02)], S.bead, 24, par=o, rot=RX); K.lathe('sp', [(0, .008), (.010, .005), (.014, 0)], S.spark, 12, par=o, loc=(.028, -.014, .020), rot=RX); p.eyes.append(o); q = K.empty('blid', (.17, s * .165, .14), h); q.rotation_euler = (0, 0, s * .85); S.merge('arc', [tube([(.022, y, .016 - 9 * y * y) for y in np.linspace(-.05, .05, 9)], .010, 6)], S.bead, par=q); p.lids.append(q)
        w = K.empty('bw', (.10, s * .27, .10), b); u = np.linspace(0, 1, 14); v = np.linspace(-1, 1, 9); ch = .32 * np.sin(math.pi * np.clip(u * .86 + .14, 0, 1)) ** .6; X, Y, Z = ch[:, None] * v[None] - .28 * (u ** 1.6)[:, None], s * .82 * u[:, None] * np.ones(9), .10 * np.sin(u * 2.6)[:, None] - .10 * (v ** 2)[None] * ch[:, None]; S.cloth('wing', X, Y, Z, c1 if not crest else 'dark', .05, (1600, .035), -s, par=w)
        S.merge('wst', [tube([(X[i, 1], Y[i, 1], Z[i, 1] + .02), (X[i, 7], Y[i, 7], Z[i, 7] + .02)], .016 if not crest else .030, 5) for i in (3, 6, 9)], c2, par=w); p.wing.append((w, s))
        if legs: S.merge('blg', [tube([(.02, s * .10, -.20), (.03, s * .11, -.50)], .015, 5)] + [tube([(.03, s * .11, -.50), (.03 + .13 * math.cos(q), s * .11 + .13 * math.sin(q), -.515)], .013, 5) for q in (-.5, 0, .5, 3.1)], 'gold' if not crest else 'dark', par=b)
    if crest:
        p.crown = K.empty('crn', (-.02, 0, .24), h); q = np.linspace(-.95, .95, 9); S.merge('crw', [tube([(0, 0, 0), (.10 * math.sin(a), .02 * (-1) ** i, .16 * math.cos(a)), (.26 * math.sin(a) - .02, .03 * (-1) ** i, .36 * math.cos(a) + .04)], (.020, .038, .026), 7) for i, a in enumerate(q)], '#e08a4a', par=p.crown); S.merge('crt', [egg((.275 * math.sin(a) - .02, .03 * (-1) ** i, .375 * math.cos(a) + .045), (.034, .030, .040)) for i, a in enumerate(q)], 'dark', par=p.crown)
    def flap(t, beat=11., big=.75, base=.15, shut=0.):
        a = base + big * math.sin(t * beat); [setattr(w, 'rotation_euler', (s * a, 0, -s * .0)) for w, s in p.wing]; b.location.z = .52 - .08 * math.sin(t * beat) * min(1, big * 1.4)
    import mathutils; FO = [(mathutils.Matrix(((0, -k_, 0), (0, 0, k_), (-1, 0, 0))), k_) for k_ in (-1, 1)]; FO = {k_: (mathutils.Matrix.Rotation(-k_ * .16, 3, 'Z') @ mathutils.Matrix.Rotation(.10, 3, 'Y') @ m).to_euler() for m, k_ in FO}
    def fold(t=0.): [setattr(w, 'rotation_euler', FO[s]) for w, s in p.wing]; b.location.z = .52
    def eyes(shut=0., t=0.): cl = shut > .5 or blink(t, k); [show(o, not cl) for o in p.eyes]; [show(o, cl) for o in p.lids]
    p.flap, p.fold, p.eyes_ = flap, fold, eyes; p.r0 = {id(b): (0, 0, .52)}; fold(); eyes(); return p
def chick(S, k=0, c='gold', size=1., bill='#e08a3c', duck=False):
    K = S.K; e = K.empty('chick'); e.scale = (size,) * 3; b = K.empty('cb', (0, 0, .20), e); S.wool('cbody', (0, 0, 0), (.20, .18, .17), 1500, .075, c, 30 + k, par=b); h = K.empty('ch', (.10, 0, .19), b); S.wool('chead', (0, 0, .05), (.135, .13, .13), 900, .055, c, 40 + k, par=h); p = Puppet(S, e=e, b=b, h=h, k=k)
    if duck: S.merge('bill', [egg((.175, 0, .015), (.085, .062, .018)), egg((.165, 0, -.012), (.070, .054, .013))], bill, par=h)
    else: K.lathe('bk', [(0, .085), (.014, .07), (.038, 0), (0, 0)], S.felt(bill), 20, par=h, loc=(.115, 0, .03), rot=(0, math.radians(100), 0))
    p.eyes, p.lids = [], []
    for s in (-1, 1):
        j = K.empty('ce', (.098, s * .082, .082), h); j.rotation_euler = (0, 0, s * .7); K.lathe('bd', [(0, .016), (.014, .012), (.021, .002), (.02, -.01)], S.bead, 20, par=j, rot=RX); p.eyes.append(j); q = K.empty('cl', (.105, s * .086, .082), h); q.rotation_euler = (0, 0, s * .7); S.merge('arc', [tube([(.012, y, .008 - 16 * y * y) for y in np.linspace(-.022, .022, 7)], .005, 5)], S.bead, par=q); p.lids.append(q); S.merge('cw', [egg((-.02, s * .175, .0), (.11, .03, .075))], c, par=b); S.merge('cf', [tube([(.0, s * .07, -.14), (.01, s * .075, -.19)], .012, 5), egg((.04, s * .075, -.195), (.055, .038, .010))], bill, par=b)
    def eyes(shut=0., t=0.): cl = shut > .5 or blink(t, k); [show(o, not cl) for o in p.eyes]; [show(o, cl) for o in p.lids]
    p.eyes_ = eyes; p.r0 = {id(b): (0, 0, .20)}; eyes(); return p
def snail(S, k=0, c='coral', size=1.):
    K = S.K; e = K.empty('snail'); e.scale = (size,) * 3; b = K.empty('sb', par=e); S.soft('sbody', [rod([(-.42, 0, .035), (-.15, 0, .06), (.15, 0, .07), (.32, 0, .16), (.40, 0, .30)], (.03, .09, .095, .09, .085))], 'cream', (2600, .02, 1.2, .0028), .025, 5, par=b); a = np.linspace(0, 5.1 * math.pi, 150); R = .035 + .0155 * a; r_ = .020 + .0052 * a; P = np.stack([-.10 + (R * np.cos(a + .6)), .035 * np.cos(a * .0) * 0 + 0 * a, .34 + R * np.sin(a + .6)], 1); S.soft('shell', [rod(P[::3], r_[::3] * 1.12)], c, (7000, .026, 1.3, .003), .022, 2, par=b); S.stitches(P[12:] + A([0, -1, 0]) * (r_[12:, None] * 1.14), 'linen', .055, .45, .007, lift=(0, -.006, 0), par=b); h = K.empty('sh', (.38, 0, .30), b); S.soft('shead', [egg((.03, 0, .02), (.11, .10, .10))], 'cream', (700, .02, 1.2, .0028), .022, 4, par=h); p = Puppet(S, e=e, b=b, h=h, k=k); p.stalk = []
    for s in (-1, 1): j = K.empty('st', (.04, s * .055, .09), h); S.merge('stk', [tube([(0, 0, 0), (.02, s * .02, .10), (.03, s * .03, .19)], .016, 7)], 'cream', par=j); S.merge('wht', [egg((.03, s * .03, .215), (.048, .048, .048))], S.mat('wht', '#fbf6e8', .35, Coat_Weight=.4), par=j); K.lathe('pu', [(0, .012), (.018, .008), (.024, 0)], S.bead, 20, par=j, loc=(.072, s * .020, .222), rot=RX); p.stalk.append((j, s))
    S.merge('smile', [tube([(.132 - 2. * y * y, y, -.005 + 3.2 * y * y) for y in np.linspace(-.055, .055, 9)], .006, 5)], S.thread, par=h); p.r0 = {id(b): (0, 0, 0)}
    def crawl(t, go=1.): b.scale = (1 + .05 * math.sin(t * 4) * go, 1, 1 - .03 * math.sin(t * 4) * go); [setattr(j, 'rotation_euler', (.15 * math.sin(t * 2.3 + s), .18 * math.sin(t * 1.9 + s * 2), 0)) for j, s in p.stalk]
    p.crawl = crawl; return p
def fish(S, k=0, c='#ef8a3c', size=.30):
    K = S.K; e = K.empty('fish'); e.scale = (size / .3,) * 3; b = K.empty('fb', par=e); S.soft('fbody', [egg((0, 0, 0), (.17, .085, .12)), egg((.07, 0, 0), (.10, .080, .09))], c, (2600, .012, 1.1, .002), .014, 4, par=b); p = Puppet(S, e=e, b=b, h=b, k=k); p.fin = []; j = K.empty('ft', (-.15, 0, 0), b); u = np.linspace(0, 1, 9); v = np.linspace(-1, 1, 9); X = -.17 * u[:, None] * (1 - .35 * (1 - np.abs(v))[None]); Z = v[None] * (.025 + .13 * u)[:, None]; S.cloth('fta', X, 0 * X + .012 * np.sin(v * 9)[None] * u[:, None], Z, '#f4b25a', .010, None, par=j); p.fin.append(j)
    S.cloth('fdo', *(lambda U, V: (-.02 - .10 * U + .06 * V, 0 * U, .105 + .075 * V * np.sin(math.pi * np.clip(U + .1, 0, 1))))(*np.meshgrid(u, u)), '#f4b25a', .010, None, par=b)
    for s in (-1, 1): j = K.empty('fp', (.03, s * .078, -.03), b); S.cloth('fpe', *(lambda U, V: (-.10 * U, s * .05 * U, (V - .5) * .09 * U))(*np.meshgrid(u, u)), '#f4b25a', .008, None, par=j); p.fin.append(j); S.merge('fw', [egg((.105, s * .060, .035), (.030, .024, .032))], S.mat('wht', '#fbf6e8', .35, Coat_Weight=.4), par=b); K.lathe('fe', [(0, .010), (.013, .008), (.018, 0)], S.bead, 20, par=b, loc=(.122, s * .078, .038), rot=(math.radians(-68 * s), math.radians(22), 0))
    a = np.linspace(0, 6.283, 24); p.mouth = S.merge('fm', [tube(np.stack([0 * a, .016 * np.cos(a), .016 * np.sin(a)], 1), .006, 6)], S.thread, par=b, loc=(.170, 0, -.012)); p.r0 = {id(b): (0, 0, 0)}
    def swim(t, g=1.): p.fin[0].rotation_euler = (0, 0, .5 * math.sin(t * 7) * g); [setattr(j, 'rotation_euler', (.4 * math.sin(t * 5 + i) * g, 0, 0)) for i, j in enumerate(p.fin[1:])]; b.rotation_euler = (0, 0, .07 * math.sin(t * 7 + 1) * g)
    p.swim = swim; return p
def kitten(S, k=0, c=('#a9b3ba', '#6d7883', 'cream'), iris='#dc9c2c'):
    """sits, about 1.45 high with its ears; the head and the tail move; legs reach"""
    K = S.K; e = K.empty('kit'); b = K.empty('kb', par=e); g1 = c[0]; col = [S.felt(x) for x in c]; fb = lambda P: np.where((P[:, 0] > .17) & (np.abs(P[:, 1]) < .17) & (P[:, 2] > .3), 2, np.where((np.sin(P[:, 2] * 24 + 3 * np.abs(P[:, 1])) > .35) & (P[:, 0] < .16), 1, 0))
    S.soft('kbody', [egg((.04, 0, .58), (.27, .25, .36)), egg((-.17, 0, .32), (.35, .32, .31)), egg((-.08, .23, .22), (.26, .13, .21)), egg((-.08, -.23, .22), (.26, .13, .21)), egg((.22, .28, .065), (.17, .075, .065)), egg((.22, -.28, .065), (.17, .075, .065)), egg((.09, 0, .86), (.20, .20, .18))], g1, (17000, .055, 1., .0038), .032, 6, par=b, paint=(fb, col)); p = Puppet(S, e=e, b=b, k=k)
    for s in (-1, 1): j = K.empty('kl', (.21, s * .125, .60), b); S.soft('kleg', [rod([(0, 0, 0), (.03, 0, -.28), (.05, 0, -.50)], (.095, .075, .07)), egg((.09, 0, -.535), (.11, .078, .065))], g1, (3200, .04, 1., .0036), .026, 4, par=j, paint=(lambda P: np.where(P[:, 2] < -.42, 2, np.where(np.sin(P[:, 2] * 30) > .5, 1, 0)), col)); p.leg.append((j, s))
    h = K.empty('kh', (.12, 0, .98), b); p.h = h; fh = lambda P: np.where((P[:, 0] > .20) & (P[:, 2] < .16) & (np.abs(P[:, 1]) < .20), 2, np.where((np.sin(P[:, 1] * 38 + 1.57) > .35) & (P[:, 2] > .30) | (P[:, 0] < .10) & (np.sin(P[:, 2] * 32) > .45), 1, 0)); S.soft('khead', [egg((.04, 0, .18), (.30, .335, .275)), egg((.15, .16, .10), (.16, .15, .13)), egg((.15, -.16, .10), (.16, .15, .13)), egg((.27, .055, .075), (.10, .085, .070)), egg((.27, -.055, .075), (.10, .085, .070)), egg((.23, 0, .03), (.09, .08, .05))], g1, (9000, .036, 1., .0036), .028, 5, par=h, paint=(lambda P: np.where(np.min([np.linalg.norm(P - A((.292, s * .138, .205)), axis=1) for s in (-1, 1)], 0) < .112, 9, fh(P)), col)); am = S.mat('iris' + iris, iris, .35, Coat_Weight=.25); p.o, p.s = [], []
    for s in (-1, 1):
        j = K.empty('ke', (.03, s * .20, .37), h); G = np.linspace(0, 1, 12)[:, None], np.linspace(-1, 1, 11)[None]; W = .165 * (1 - G[0]) ** .8 + .004; Y = W * G[1]; X = -.09 * (G[1] ** 2) * (1 - G[0]) + .05; o = K.grid('kear', X, Y, .33 * G[0] * np.ones(11) - .05, col[0], par=j); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .045; m.offset = -1; K.grid('kin', X + .012, Y * .68, .33 * G[0] * np.ones(11) * .76 - .02, S.felt('coral'), par=j); n = 1300; q = np.random.default_rng(3); u, v = q.random(n) ** 1.4, q.uniform(-1, 1, n); W = .165 * (1 - u) ** .8; S.merge('kef', [fuzz(np.stack([-.09 * v * v * (1 - u) + .0, W * v, .33 * u - .05], 1), np.tile((-.8, 0, .6), (n, 1)), .045, .0036, q, wild=.9)], col[0], par=j); p.ear.append((j, s))
        j = K.empty('key', (.306, s * .140, .205), h); j.rotation_euler = (0, -.16, s * .34); K.lathe('iris', [(0, .040), (.045, .034), (.072, .014), (.080, -.02), (.070, -.05)], am, 36, par=j, rot=RX); K.lathe('pupil', [(0, .048), (.034, .042), (.056, .031), (.058, .02)], S.bead, 30, par=j, rot=RX); K.lathe('kspk', [(0, .008), (.012, .005), (.017, 0)], S.spark, 16, par=j, loc=(.046, -.022, .026), rot=RX); K.lathe('rim', [(.072, .012), (.084, .010), (.092, -.02)], S.bead, 36, par=j, rot=RX); p.o.append(j); j = K.empty('ksh', (.316, s * .138, .20), h); j.rotation_euler = (0, -.16, s * .34); S.merge('lid', [tube([(.028 - .9 * y * y, y, -.035 + 5.5 * y * y) for y in np.linspace(-.075, .075, 11)], .012, 7)], S.bead, par=j); p.s.append(j)
    S.merge('knose', [egg((.368, 0, .118), (.022, .036, .024))], 'coral', par=h); S.merge('kmouth', [tube(bez((.365, 0, .095), (.362, 0, .06), (.35, s * .035, .040), (.33, s * .07, .060)), .0075, 6) for s in (-1, 1)], S.bead, par=h); S.merge('kwh', [tube(bez((.32, s * .09, .075 + .02 * i), (.33, s * .24, .085 + .04 * i), (.27, s * .40, .06 + .055 * i)), .0032, 4) for s in (-1, 1) for i in (-1, 0, 1)], 'linen', par=h); p.tong = S.merge('ktong', [egg((0, 0, -.025), (.016, .030, .040))], '#e58a8a', par=h, loc=(.355, 0, .045)); p.tong.hide_render = True; p.mopen = S.merge('kmo', [egg((0, 0, 0), (.012, .034, .036))], S.mat('gum', '#7c2418', .7), par=h, loc=(.352, 0, .046)); p.mopen.hide_render = True
    p.tail = []; j = K.empty('kt', (-.44, 0, .15), b)
    for i in range(9): q = .078 - .003 * i; S.soft('ktl', [egg((-.07, 0, 0), (.115, q, q))], col[i % 2 if i < 8 else 1], (700, .05, 1., .0036), .03, 2, par=j); p.tail.append(j); j = K.empty('kt', (-.135, 0, 0), j)
    def pose(t, yaw=0., pit=0., tilt=0., shut=0., ear=0., lap=0., lean=0., paw=(0., 0.), curl=.10, swish=1., say=0.):
        """lap: the tongue goes; lean: the whole kitten bends forward; paw: lifts; curl: how the tail lies"""
        cl = shut > .5 or blink(t, k); [show(o, not cl) for o in p.o]; [show(o, cl) for o in p.s]; br = .012 * math.sin(t * 3.2); b.scale = (1, 1, 1 + br); b.rotation_euler = (0, .42 * lean, 0); h.rotation_euler = (tilt, -pit + .5 * lean, yaw); h.location = (.12 + .16 * lean, 0, .98 - .10 * lean)
        for j, s in p.leg: a = paw[0] if s > 0 else paw[1]; j.rotation_euler = (0, -a - .42 * lean, 0)
        for j, s in p.ear: j.rotation_euler = (-s * (.14 + .4 * max(0, -ear)), .10 * ear, s * -.20)
        for i, j in enumerate(p.tail): j.rotation_euler = (0, .10 * (i < 2) * -1, curl + .16 * math.sin(t * 1.9 - i * .5) * swish * (.3 + .1 * i))
        p.tong.hide_render = lap <= 0; p.tong.location = (.355 + .05 * lap * abs(math.sin(t * 13)), 0, .045 - .05 * lap * abs(math.sin(t * 13))); p.mopen.hide_render = say <= .05; p.mopen.scale = (1, 1, max(.2, say)); return p
    p.pose = pose; p.r0 = {id(b): (0, 0, 0), id(h): (.12, 0, .98)}; return p
def storm(S, k=0):
    """the little storm that wakes up inside somebody: a cloud of dark wool with cross eyebrows"""
    K = S.K; e = K.empty('storm'); b = K.empty('sb', par=e); r = np.random.default_rng(9); P = [egg((0, 0, 0), (.26, .34, .26))] + [egg(q * (.22, .30, .22), (.15, .15, .15)) for q in ball(r, 16)]; S.soft('scl', P, '#6b7688', (9000, .070, 1.7, .0055), .035, 3, par=b); h = K.empty('sf', (.29, 0, .02), b); p = Puppet(S, e=e, b=b, h=h, k=k); p.brow, p.zap, p.lids = [], [], []
    for s in (-1, 1): j = K.empty('se', (.055, s * .115, .06), h); K.lathe('wh', [(0, .012), (.055, .008), (.072, -.01)], S.mat('wht', '#fbf6e8', .35, Coat_Weight=.4), 30, par=j, rot=RX, loc=(-.012, 0, 0)); K.lathe('bd', [(0, .030), (.028, .023), (.044, .003), (.042, -.02)], S.bead, 24, par=j, rot=RX); K.lathe('sp', [(0, .008), (.009, .005), (.013, 0)], S.spark, 12, par=j, loc=(.026, -.012, .016), rot=RX); q = K.empty('slid', (.075, s * .115, .06), h); S.merge('arc', [tube([(.02, y, -.012 + 7 * y * y) for y in np.linspace(-.06, .06, 9)], .012, 6)], S.mat('wht', '#fbf6e8', .35, Coat_Weight=.4), par=q); p.lids.append(q); j = K.empty('sbr', (.085, s * .115, .135), h); S.merge('br', [rod([(0, -.07, 0), (0, .07, 0)], .022)], '#20262f', par=j); p.brow.append((j, s)); j = K.empty('zap', (.02, s * .33, -.18), b); K.flat('zp', [[(0, 0), (.055, -.09), (.018, -.09), (.05, -.20), (-.045, -.065), (-.008, -.065), (-.04, 0)]], .03, .008, S.mat('zapm', '#f6cf4a', .7, emit=1.4), par=j, rot=(math.radians(90), 0, math.radians(90))); p.zap.append((j, s))
    p.mo = [S.merge('smo', [tube([(.075, y, z) for y, z in q], .014, 7)], S.thread, par=h) for q in ([(-.09, -.09), (-.045, -.055), (0, -.09), (.045, -.055), (.09, -.09)], [(y, -.075 - 2.5 * (.05 - y * y * 8) * .0 - .03 * math.cos(y * 16) * -1) for y in np.linspace(-.09, .09, 11)], [(y, -.10 + 4.5 * y * y) for y in np.linspace(-.075, .075, 9)])]
    def pose(t, big=1., cross=1., mood=0, shut=0.):
        """big: size; cross: how angry; mood: 0 jagged, 1 flat, 2 a small smile"""
        q = np.random.default_rng(int(t * 12)); e.scale = tuple(big * (1 + .05 * cross * q.normal(0, .5, 3))); b.rotation_euler = (.06 * cross * math.sin(t * 9), 0, 0); [setattr(j, 'rotation_euler', (s * (.50 * cross - .10), 0, 0)) for j, s in p.brow]
        for j, s in p.zap: show(j, cross > .75 and (int(t * 12) // 2 + (s > 0)) % 3 != 0)
        for i, o in enumerate(p.mo): o.hide_render = i != mood
        for o in h.children:
            if o.name.startswith('se'): show(o, shut < .5)
        [show(o, shut >= .5) for o in p.lids]
        return p
    p.pose = pose; return p
def date(S, k=0, size=1., c='#8a4a20'):
    """a date with a face: small, brown and very, very sweet"""
    K = S.K; e = K.empty('date'); e.scale = (size,) * 3; b = K.empty('db', (0, 0, .30), e); m = S.mat('datem%d' % (k % 3), ('#8a4a20', '#7a3c18', '#9a5626')[k % 3], .28, Coat_Weight=.5, Subsurface_Weight=.15, Subsurface_Radius=(.1, .04, .02)); a = np.linspace(0, 2 * math.pi, 80); z = np.linspace(0, math.pi, 50); AA, Z = np.meshgrid(a, z); w = 1 - .055 * np.abs(np.sin(AA * 5 + 1.4 * np.sin(Z * 2 + k) + k)) ** 3 * np.sin(Z); K.grid('dat', .20 * w * np.sin(Z) ** .85 * np.cos(AA), .20 * w * np.sin(Z) ** .85 * np.sin(AA), .30 * np.cos(Z), m, par=b); K.lathe('dcap', [(0, .04), (.03, .035), (.055, 0), (.03, -.01)], S.felt('gold'), 24, par=b, loc=(0, 0, .285)); h = K.empty('df', par=b); p = Puppet(S, e=e, b=b, h=h, k=k); p.f = face(S, h, ((.05, 0, -.06), (.145, .16, .13)), .075, (.180, .070, .060, .30), .030, True, .009, hole=True); p.r0 = {id(b): (0, 0, .30)}; p.legs = []
    for s in (-1, 1): j = K.empty('dl', (0, s * .07, .06), e); S.merge('dlg', [tube([(0, 0, 0), (.0, 0, -.05)], .012, 5), egg((.03, 0, -.05), (.05, .030, .016))], 'brown', par=j); p.legs.append((j, s)); j = K.empty('da', (.02, s * .185, .02), b); S.merge('dar', [tube([(0, 0, 0), (.02, s * .07, -.05), (.03, s * .10, -.10)], .011, 5), egg((.03, s * .10, -.11), (.020, .020, .022))], 'brown', par=j); p.arm.append((j, s))
    return p
def mitten(S, sleeve='plum', c='#d9a884', k=0, right=True):
    """An arm of felt that comes into the picture from outside: a sleeve and a mitten; it points along +x, the thumb is up. Somebody big, whom we do not see."""
    K = S.K; e = K.empty('arm'); s = 1 if right else -1; S.soft('slv', [rod([(-1.9, 0, 0), (-1.1, 0, 0), (-.34, 0, 0)], (.20, .18, .175))], sleeve, (6000, .03, 1.3, .0032), .035, 4, par=e); a = np.linspace(0, 6.283, 40); S.merge('cuff', [tube(np.stack([0 * a - .33, .178 * np.cos(a), .178 * np.sin(a)], 1), .036, 8)], 'linen', par=e); h = K.empty('hnd', (-.30, 0, 0), e); S.soft('mit', [rod([(0, 0, 0), (.18, 0, 0)], (.10, .115)), egg((.33, 0, -.01), (.20, .13, .085)), rod([(.16, s * .07, .05), (.26, s * .11, .13), (.36, s * .10, .17)], (.055, .052, .048))], c, (3200, .02, 1.2, .0026), .026, 5, par=h); p = Puppet(S, e=e, b=e, h=h, k=k); p.r0 = {id(e): (0, 0, 0)}; return p
