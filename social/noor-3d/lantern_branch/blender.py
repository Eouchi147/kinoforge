"""Little Lantern: the man who moved a branch (Bukhari 652, Muslim 1914), in the felt world of ../lantern2, seen from the height of the road: everybody who passes is feet, a hem, wheels. A small snail lives through it all. The man has no name and no face here, only his felt boots, the hem of his robe and his mittens, and all of him goes up out of the picture. One unbroken shot, timed on the narrator (time.json)."""
import json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..')]
from kit3d import *
import more
from more import A, L2, LN, lz, key, gone, rod, egg, soft, stitches, eye
T = json.load(open(H + '/time.json')); st, w = T['st'], T['w']; DURATION = T['end']; SETTINGS = dict(L2.SETTINGS); DUSK = w[6][-1] + 1.0
mid = lambda x: .16 * np.sin(np.asarray(x) * .45); WIDE = 1.35
LN.path = lambda Y, X: np.exp(-((Y - mid(X)) / WIDE) ** 10)
BR = A([3.05, .05]); STAND = A([.95, .35]); SLANT = .65; GO = math.radians(70); FAR = 4.0; STEP = 1.45  # the branch, where he stops, the way he carries it
GRIP, UP, OFF, PUT = w[4][4] - .1, w[4][6] - .1, w[4][8] - .15, w[4][15] + .35  # he takes it, lifts it, walks off, has laid it down
SN = A([2.18, -.85]); THORN = A([3.42, -1.0])  # the snail's place before the branch; the thorn that stays behind
def man(t):
    """x, y, heading, steps walked, how much he strides, how far he bends"""
    if t < 5.2: s = 1.55 * t; return -10.9 + s, .3, 0, s, 1, 0
    a, b = st[3] - 1.4, w[3][2] + .25
    if t < b: s = 3.4 * (1 - ease(a, b, t)) if t > a else 3.4; return STAND[0] - s, STAND[1], 0, 3.5 - s, 1 - ease(b - .45, b, t), 0
    if t < OFF: return *STAND, GO * ease(UP + .3, OFF + .1, t), 0, 0, ease(st[4] + .2, GRIP, t) * (1 - ease(UP - .1, UP + 1.0, t))
    e = A([math.cos(GO), math.sin(GO)]); d = FAR * (.5 * ease(OFF, PUT, t) + .5 * min(1, max(0, (t - OFF) / (PUT - OFF)))); P = STAND + e * d
    if t < PUT + 1.5: return *P, GO, d, math.sin(math.pi * min(1, max(0, (t - OFF) / (PUT - OFF)))) ** .35, ease(PUT - .5, PUT + .1, t) * (1 - ease(PUT + .5, PUT + 1.3, t))
    s = 3.9 * max(0, t - PUT - 1.75); return P[0] + s, P[1] - .32 * s * (s < 9), -.3 * ease(PUT + 1.5, PUT + 1.9, t), d + s, ease(PUT + 1.7, PUT + 2.0, t), 0
def branch(t):
    """where the branch lies or hangs, its turn, its tilt"""
    x, y, a, s, _, bend = man(t); e = A([math.cos(a), math.sin(a)]); z = key(t, [(GRIP + .25, .10), (UP + .3, 1.0), (OFF, 1.75), (PUT - .5, 1.7), (PUT + .1, -.05)])
    if t < GRIP: return A([*BR, .10 + lz(*BR)]), SLANT, 0
    if t > PUT + .1: P = STAND + A([math.cos(GO), math.sin(GO)]) * (FAR + 1.9); return A([*P, -.05 + lz(*P)]), GO + SLANT, 0
    P = A([x, y]) + e * 1.9; k = ease(GRIP + .25, UP, t) * (1 - ease(PUT - .6, PUT, t)); return A([*P, z + lz(*P) + .06 * k * math.sin(t * 5.1)]), a + SLANT, .10 * k * math.sin(t * 3.7)
OUCH = w[1][-1]
def snail(t):
    """x, y, heading, how far out of its shell, its two eyes, how it leans"""
    peek = w[5][3] - .5; x = key(t, [(.6, SN[0] - .75), (OUCH - .15, SN[0]), (OUCH + .25, SN[0] - .22)]) + (.03 * math.sin(t * 5) if t < OUCH - .2 else 0); out_ = 1 - ease(OUCH + .5, OUCH + 1.0, t)
    e1 = e2 = 1 - out(OUCH - .04, OUCH + .10, t); lean = -.45 + .12 * math.sin(t * 1.9)
    if t < OUCH: e1 = 1 + .22 * ease(OUCH - .7, OUCH - .1, t)
    elif t < peek - .1: e1, e2 = e1 + .0, max(e2, .75 * (1 - ease(OUCH + .5, OUCH + .8, t)))
    else:
        out_ = key(t, [(peek, 0), (peek + .6, .55), (st[6] + .6, .55), (st[6] + 1.4, 1)]); e1 = ease(peek + .15, peek + .5, t); e2 = ease(peek + .65, peek + 1.0, t); lean = key(t, [(peek + 1.0, -.5), (peek + 1.4, .0), (peek + 1.8, .0), (peek + 2.3, -1.0), (st[6], -.9), (st[6] + .8, -.4)])
    a = 0; y = SN[1]; go = w[7][0] - .2; push0, push1 = w[7][17], w[7][19] + .35; away = w[7][20]
    if t > go:  # the game: it goes round behind the last thorn, puts its head to it, and slides it off the road
        x = key(t, [(go, SN[0] - .22), (push0 - .55, THORN[0] - 1.02), (push0 - .02, THORN[0] - .97), (push1, THORN[0] - .50)]); y = key(t, [(go, SN[1]), (push0 - .55, THORN[1] + .84), (push0 - .02, THORN[1] + .80), (push1, THORN[1] + .34)]); a = key(t, [(go, 0), (go + .7, .75), (push0 - 1.0, .75), (push0 - .25, -.70)])
        lean = key(t, [(push1 + .1, 0), (away + .1, .9), (away + .4, .9), (away + .9, -.4), (away + 1.3, -.4), (away + 1.8, .1)]) if t > push1 else -.50 - .95 * max(0, a) + .08 * math.sin(t * 3); hide = ease(away + 2.0, away + 2.4, t); out_ = 1 - .62 * hide; e2 = 1 - .5 * hide; e1 = 1 - .9 * (hide - ease(away + 2.8, away + 3.0, t) * .9)
    return x, y, a, out_, e1, e2, lean
def thorn(t):
    p0, p1 = w[7][17], w[7][19] + .35; q = ease(p0, p1, t); f = max(0, t - UP - .25)
    if t < UP + .25: return None
    z = max(.075, .95 - 5.5 * f * f); return A([THORN[0] + .50 * q, THORN[1] - .46 * q, z + lz(THORN[0], THORN[1])]), (min(1, f * 2.3) * 5.0 + q * 2.2)
# they come along the road later, one after the other: when each is at x = 2.6, how fast, which side of the road
KID = (w[6][13] - .55, 2.7, -.02); LAMB2 = (w[6][15] - .35, 2.3, .62); GRAN = (w[6][16] + .35, 1.75, .25); CART = (w[6][16] + 3.7, 1.75, .50)
KX, GX = -5.0, -8.2  # and where he thinks of them
def walkers(t):
    show = st[3] - .5 < t < st[4] + 1.2; later = t > st[6]
    f = lambda c: 2.6 + (t - c[0]) * c[1]
    return ((KX + .16 * math.sin(t * 2.2) * 0, .10, 0.) if show else (f(KID), KID[2], 1.) if later else None), ((GX, .15, 0.) if show else (f(GRAN), GRAN[2], 1.) if later else None)
def lambs(t):
    """the lamb: grazes by the road, runs after him, hops over the branch, and comes back later"""
    g = 3.0; hop = w[2][5] - .12
    if t < g: return -7.0, 1.95, -.5, 0, 0, 0, 1
    if t < 5.4: q = t - g; x = -7 + 1.9 * q * ease(0, .5, q); return x, mix(1.95, .7, ease(g, g + 1.4, t)), -.45 * (1 - ease(g + .8, g + 1.5, t)), 0, x, 1, 0
    if t < st[6]:
        x = 1.62 + 2.6 * (t - hop); y = .38; a = hop; q = min(1, max(0, (t - a) / .62)); x += .55 * ease(a, a + .62, t); return x, y, 0, 1.15 * math.sin(math.pi * q), x, 1, 0
    x = 2.6 + (t - LAMB2[0]) * LAMB2[1]; return x, LAMB2[2], 0, .28 * max(0, math.sin(t * 5)), x, 1, 0
def feet(s, side):
    """a foot of someone who has walked s: how far before or behind the hips, how high, how it tips"""
    u = s / STEP + (0 if side > 0 else 1); n = math.floor(u / 2); u -= 2 * n
    if u < 1: return STEP * (.5 - u), 0, 0
    q = u - 1; return STEP * (-.5 + ease(0, 1, q)), .42 * math.sin(math.pi * q) ** 1.2, -.55 * math.sin(math.pi * min(1, q * 1.6)) * (q < .62) + .42 * math.sin(math.pi * min(1, max(0, (q - .55) / .45)))
def build(bpy, ctx):
    S = more.world(bpy, ctx); K, F, tube, wool, merge, bez, felt, bead = (S[k] for k in ('K', 'F', 'tube', 'wool', 'merge', 'bez', 'felt', 'bead')); r = np.random.default_rng(21); LL = lambda x, y: LN.land(np.atleast_1d(x)[None].astype(float), np.atleast_1d(y)[None].astype(float))[0]
    keep = []
    for q_ in S['blade']:
        o = q_[0]; x, y = o.location[:2]
        if abs(y - mid(x)) < WIDE + .35 or y < 0 and -3.4 < x < 7 or .6 < x < 4.9 and 0 < y < 7.2: gone(o)
        else: keep.append(q_)
    S['blade'] = keep
    for o in list(K.D.objects):
        if o.name.split('.')[0] == 'peb' and o.location.y <= 0: gone(o)  # the words stand on this grass
        if o.name.split('.')[0] in ('fl', 'stem') and (abs(o.location.y - mid(o.location.x)) < WIDE + .35 or 1.2 < o.location.x < 5.7 and 1.9 < o.location.y < 7.2): gone(o)
    for o, z, g, q_ in S['peb']: s = 1 if o.location.y > 0 else -1; y = s * (WIDE + .25 + abs(q_) * .5) + mid(o.location.x); o.location.z += lz(o.location.x, y) - lz(o.location.x, o.location.y); o.location.y = y
    # the road: pale felt, sewn down along both edges, with two worn ruts
    X, V = np.meshgrid(np.linspace(-34, 34, 900), np.linspace(-1, 1, 40)); Y = mid(X) + V * WIDE * 1.02; rut = np.exp(-((np.abs(V) - .42) / .12) ** 2); K.grid('road', X, Y, LN.land(X, Y) + .055 * (1 - V ** 8) - .02 - .022 * rut, felt('roadm', '#dcc089', .97, 30))
    for s in (-1, 1): x = np.linspace(-20, 24, 500); y = mid(x) + s * WIDE * .93; stitches(S, np.stack([x, y, LL(x, y) + .045], 1), F['linen'], .40, .42, .026)
    n = 60000; px = r.uniform(9, 30, n); py = mid(px) + r.uniform(-1, 1, n) * WIDE; merge('g6', [S['fuzz'](np.stack([px, py, LL(px, py)], 1), np.tile((0., 0., 1.), (n, 1)), .06, .009, r, wild=1.6)], F['path']); px = r.uniform(-20, -11, 40000); py = mid(px) + r.uniform(-1, 1, 40000) * WIDE; merge('g6', [S['fuzz'](np.stack([px, py, LL(px, py)], 1), np.tile((0., 0., 1.), (40000, 1)), .06, .009, r, wild=1.6)], F['path'])
    # the branch: wire wound with brown yarn, thorns whittled from pale wood, two leaves left on it
    B = K.empty('branch'); S['br'] = B; bark = felt('bark', '#5e3420', .8, 30); P = A(bez((-.10, -1.45, .05), (.16, -.75, .02), (-.14, -.1, .10), (.12, .6, 0), (-.05, 1.45, .10))); W_ = np.linspace(.105, .055, 12); merge('stem1', [tube(P, W_, 12)], bark, par=B); cut = K.mat('cut', '#e2bd85', .7, bump=(40, .2, .004)); merge('cut', [egg(S, P[0], (.099, .03, .099)), egg(S, P[-1], (.05, .02, .05))], cut, par=B); at = lambda u: A([np.interp(u, np.linspace(0, 1, 12), P[:, k]) for k in range(3)])
    tw = [(.10, (-.30, -.22, .38)), (.22, (.42, -.06, .30)), (.47, (-.40, .10, .44)), (.56, (.40, .24, .36)), (.82, (-.36, .30, .30)), (.90, (.30, .26, .40))]; TW = []
    for u, d in tw: a = at(u); d = A(d); TW.append(A(bez(a, a + d * .5 + (0, 0, .06), a + d * 1.0, a + d * 1.5 + (0, 0, -.05)))); merge('twig', [tube(TW[-1], np.linspace(.055, .024, 12), 9)], bark, par=B)
    th = np.linspace(0, 1, 420); a = th * 2 * math.pi * 60; c = A([at(u) for u in th]); R = np.interp(th, np.linspace(0, 1, 12), W_) + .006; merge('yarn', [tube(np.stack([c[:, 0] + R * np.cos(a), c[:, 1], c[:, 2] + R * np.sin(a)], 1), .011, 5)], felt('yarnb', '#8a5433', .85), par=B)
    tm = K.mat('thorn', '#f0dcae', .38, bump=(30, .1, .004)); tip = K.mat('tip', '#a83a26', .4)
    def spike(p, d, L, rb=.045): d = A(d, float); d /= np.linalg.norm(d); p = A(p); return tube([p - d * .03, p + d * L * .35, p + d * L * .7], (rb, rb * .62, rb * .30), 9), tube([p + d * L * .66, p + d * L * .85, p + d * L], (rb * .34, rb * .17, .001), 9)
    SP = []
    for i in range(30):
        u = .05 + .91 * i / 29
        if min(abs(u - .33), abs(u - .68)) < .065: continue  # room for two careful mittens
        g = i * 2.4; SP.append(spike(at(u), (math.cos(g), r.uniform(-.35, .35), abs(math.sin(g)) * .9 + .15), r.uniform(.26, .38)))
    for Q in TW:
        for k in (3, 5, 7, 9): SP.append(spike(Q[k], r.normal(0, 1, 3) * (1, 1, .5) + (0, 0, .5), r.uniform(.17, .26), .034))
        SP.append(spike(Q[-1], Q[-1] - Q[-2], .20, .030))
    merge('thorns', [q[0] for q in SP], tm, par=B); merge('tips', [q[1] for q in SP], tip, par=B)
    u = np.linspace(-1, 1, 11)
    for k, c in ((2, 'olive'), (4, 'moss2')): W2 = .13 * np.sqrt(1 - u ** 2) ** 1.2 + .002; G = u[:, None] * .24 * np.ones(3), W2[:, None] * A([-1, 0, 1])[None]; o = K.grid('leafb', G[0], G[1], .4 * np.abs(G[1]) + .05 * G[0], F[c], par=B, loc=tuple(TW[k][-3] + (0, 0, .09))); o.rotation_euler = (.4, -.3, k)
    S['th'] = K.empty('th1'); q0, q1 = spike((-.25, 0, 0), (1, 0, 0), .56, .075); merge('th2', [q0], tm, par=S['th']); merge('th3', [q1], tip, par=S['th'])
    # the snail: a shell of coiled yarn, a body of pale felt, two eyes on stalks
    e = K.empty('snail'); body = K.empty('sb', par=e); sh = K.empty('shell', (-.20, 0, .44), e); a = np.linspace(0, 2 * math.pi * 2.6, 150); R = .37 * np.exp(-a * .115); C = np.stack([R * np.cos(a + 3.6), .05 * a / a[-1] * 0, R * np.sin(a + 3.6)], 1); W_ = .205 * np.exp(-a * .105); PR = [felt('shell1', '#e0734c', .85), felt('shell2', '#f3cf7c', .85)]
    C[:, 1] = -.24 * (a / a[-1]) ** .8; v, f = tube(C, W_, 20); v = v + (v - np.repeat(C, 20, 0)) * (0, .30, 0); merge('coil', [(v, f)], PR[0], par=sh); merge('coilc', [egg(S, C[-1], (.05, .09, .05)), egg(S, C[0], (.20, .25, .20))], PR[0], par=sh)
    stitches(S, C + (0, -1, 0) * W_[:, None] * 1.31, PR[1], .105, .38, .0125, lift=(0, -.012, 0), par=sh); i = r.integers(0, 150, 7000); q = LN.ball(r, 7000); merge('coilh', [S['fuzz'](C[i] + q * W_[i][:, None] * (1, 1.28, 1), q, .032, .0028, r, wild=1.5)], PR[0], par=sh); 
    sk = felt('snailb', '#f0cd8c', .9, 34); soft(S, 'foot', [rod(S, [(-.78, 0, .035), (-.50, 0, .07), (-.1, 0, .11), (.35, 0, .12), (.52, 0, .15)], (.03, .12, .19, .19, .17)), rod(S, [(.36, 0, .16), (.58, 0, .24), (.72, 0, .36)], (.17, .17, .16)), egg(S, (.78, 0, .42), (.205, .20, .18))], sk, (4200, .020, 1.2, .0024), .028, 12, par=body); hd = K.empty('sh', (.78, 0, .42), body); EY = []
    merge('smil', [tube([(.208 - .9 * y * y, y, -.055 + 3.0 * y * y) for y in np.linspace(-.10, .10, 11)], .0115, 6)], K.D.materials['tip'], par=hd)
    for s in (-1, 1): merge('cheek', wool((.150, s * .140, -.015), (.034, .034, .030), 130, .016, 5), F['coral'], par=hd)
    for s in (-1, 1): j = K.empty('stalk', (.02, s * .085, .13), hd); merge('stk', [tube(bez((0, 0, 0), (0, s * .01, .2), (.02, s * .07, .42)), .024, 8)], sk, par=j); b = K.empty('eb', (.03, s * .075, .47), j); merge('ebw', wool((0, 0, 0), (.092, .092, .092), 260, .014, 6), sk, par=b); K.lathe('white', [(0, .024), (.05, .018), (.074, 0), (.075, -.05)], F['linen'], 30, par=b, loc=(.062, 0, 0), rot=(0, math.radians(90), 0)); K.lathe('eye', [(0, .030), (.030, .022), (.045, 0), (.044, -.02)], bead, 28, loc=(.082, 0, 0), rot=(0, math.radians(90), 0), par=b); K.lathe('spk', [(0, .008), (.010, .004), (.014, 0)], K.D.materials['spark'], 14, loc=(.110, -.018, .018), rot=(0, math.radians(90), 0), par=b); EY.append((j, s))
    S['sn'] = (e, body, sh, hd, EY)
    # the man: boots of brown felt, a long robe that goes up out of the picture, mittens on his sleeves
    S['boot'] = []; bt = felt('boot', '#94552d', .9, 30); sole = K.mat('sole', '#4a2c1a', .75, bump=(40, .2, .01)); yarn = F['gold']
    for s in (-1, 1):
        j = K.empty('boot'); soft(S, 'bootb', [egg(S, (.60, s * .03, .30), (.50, .33, .25)), egg(S, (.34, 0, .40), (.50, .30, .30)), egg(S, (-.10, 0, .33), (.36, .30, .30)), rod(S, [(-.06, 0, .45), (-.08, 0, .7), (-.08, 0, .92)], (.33, .32, .33))], bt, (7000, .04, 1.5, .0035), .04, 14, par=j)
        a = np.linspace(0, 2 * math.pi, 100); q = lambda k: np.stack([.33 + .81 * np.cos(a) * k, s * .02 + (.33 + .045 * np.cos(a)) * np.sin(a) * k * (1 - .08 * np.sin(a * 2 + 1.5)), 0 * a], 1); L = q(1.0); K.flat('solef', [[(x, y) for x, y, _ in L[:-1]]], .10, .02, sole, par=j, loc=(0, 0, .065)); stitches(S, L * (1, 1, 0) * .985 + (0, 0, .155), yarn, .12, .4, .013, par=j)
        for z, c, n_ in ((.98, 'cream', 3),): merge('cuff', sum([wool((-.08 + .33 * math.cos(b), .33 * math.sin(b), z), (.12, .12, .13), 300, .06, 60 + i) for i, b in enumerate(np.linspace(0, 2 * math.pi, 15)[:-1])], []), F[c], par=j)
        stitches(S, [(-.02 + .55 * x, s * .02, z) for x, z in ((.55, .60), (.75, .65), (1.0, .60), (1.3, .53))], yarn, .13, .4, .013, lift=(0, 0, .02), par=j); S['boot'].append((j, s))
    rb = felt('robe', '#4f8a86', .95, 16); R0 = K.empty('robe'); a = np.linspace(0, 2 * math.pi, 220); z = np.linspace(0, 1, 60); AA, Z = np.meshgrid(a, z); fold = (1 - Z) ** .7 * (.11 * np.sin(AA * 7 + .6) + .05 * np.sin(AA * 13 + 2)); RR = (1.02 + .10 * (1 - Z) ** 3) * (1 + fold); hem = .05 * np.sin(AA * 7 + 1.6); K.grid('robeg', RR * np.cos(AA), RR * np.sin(AA) * .92, Z * 15 + hem * (1 - Z) ** 8, rb, par=R0); i = 0
    for dz, c, k in ((.20, 'gold', .035), (.44, 'linen', .026)): stitches(S, np.stack([RR[1] * np.cos(a) * 1.012, RR[1] * np.sin(a) * .92 * 1.012, dz + hem[0]], 1), F[c], .30, .35, k, lift=(0, 0, 0), par=R0)
    n = 52000; u, zz = r.uniform(0, 2 * math.pi, n), r.random(n) ** 1.6 * 5; f = (1 - zz / 15) ** .7 * (.11 * np.sin(u * 7 + .6) + .05 * np.sin(u * 13 + 2)); q = (1.02 + .10 * (1 - zz / 15) ** 3) * (1 + f); merge('robeh', [S['fuzz'](np.stack([q * np.cos(u), q * np.sin(u) * .92, zz + .03], 1), np.stack([np.cos(u), np.sin(u), 0 * u - .3], 1), .032, .0028, r, wild=1.3)], rb, par=R0); K.lathe('dark', [(0, .5), (.9, .5)], sole, 40, par=R0); S['robe'] = R0
    S['mit'] = []; mm = felt('mitten', '#d9694a', .92, 34)
    for s in (-1, 1):
        j = K.empty('mit'); soft(S, 'mitb', [rod(S, [(-.04, 0, .62), (-.05, 0, .40), (.05, 0, .24), (.17, 0, .10), (.17, 0, -.06), (.07, 0, -.15)], (.15, .19, .19, .165, .13, .105)), rod(S, [(-.10, -s * .06, .34), (-.19, -s * .09, .16), (-.15, -s * .08, -.02)], (.10, .095, .08))], mm, (3000, .035, 1.4, .0032), .028, 8, par=j)
        c = K.empty('sleeve', (-.04, 0, .60), j); c.rotation_mode = 'QUATERNION'; merge('sl', [tube([(0, 0, x) for x in (-.02, .1, .5, 2, 9)], (.24, .30, .33, .42, .6), 24)], rb, par=c); merge('slc', sum([wool((.24 * math.cos(b), .24 * math.sin(b), .02), (.085, .085, .10), 170, .05, 80 + i) for i, b in enumerate(np.linspace(0, 2 * math.pi, 13)[:-1])], []), F['cream'], par=c); S['mit'].append((j, c, s))
    # a child with no shoes: two bare felt feet, trousers rolled up; the big toe is on the inside
    skin = felt('skin', '#c08556', .9, 34); S['kid'] = []; kt = felt('kidt', '#e3a33a', .95, 20)
    for s in (-1, 1):
        j = K.empty('foot'); t_ = [(.60, -s * .115, .075, .092), (.625, -s * .015, .062, .066), (.605, s * .065, .058, .060), (.565, s * .135, .054, .055), (.51, s * .195, .050, .050)]; soft(S, 'footb', [egg(S, (.36, 0, .115), (.26, .185, .11)), egg(S, (.12, 0, .16), (.24, .135, .15)), egg(S, (-.02, 0, .13), (.16, .135, .13)), rod(S, [(.02, 0, .2), (.02, 0, .6), (.02, 0, 1.3)], (.125, .115, .15))], skin, (2200, .025, 1.3, .0026), .026, 6, par=j)
        merge('toes', sum([[egg(S, (x, y, z), (q * 1.2, q, q * .92))] for x, y, z, q in t_], []), skin, par=j); merge('nail', [egg(S, (x + q * .72, y, z + q * .55), (q * .36, q * .52, q * .22), (0, .7, 0)) for x, y, z, q in t_], F['cream'], par=j)
        merge('rol', [tube(np.stack([.02 + .235 * np.cos(a), .235 * np.sin(a), 1.04 + z + .012 * np.sin(a * 6)], 1), .085, 10) for z in (0, .15)] + [tube([(.02, 0, x) for x in (1.05, 1.6, 2.12)], (.24, .27, .27), 24)], kt, par=j); S['kid'].append((j, s))
    KS = K.empty('shirt'); a = np.linspace(0, 2 * math.pi, 200); z = np.linspace(0, 1, 40); AA, Z = np.meshgrid(a, z); RR = (.60 + .16 * (1 - np.minimum(1, Z * 6)) ** 1.5) * (1 + (1 - Z) ** .7 * .05 * np.sin(AA * 6)); K.grid('ksh', RR * np.cos(AA), RR * np.sin(AA) * .95, Z * 9, felt('kshirt', '#d9694a', .95, 18), par=KS); stitches(S, np.stack([RR[1] * np.cos(a) * 1.01, RR[1] * np.sin(a) * .96, 0 * a + .17], 1), F['linen'], .2, .4, .022, lift=(0, 0, 0), par=KS); n = 16000; u, zz = r.uniform(0, 2 * math.pi, n), r.random(n) ** 1.3 * 4; q = (.60 + .16 * (1 - np.minimum(1, zz / 1.5)) ** 1.5) * (1 + (1 - zz / 9) ** .7 * .05 * np.sin(u * 6)); merge('kshh', [S['fuzz'](np.stack([q * np.cos(u), q * np.sin(u) * .95, zz], 1), np.stack([np.cos(u), np.sin(u), 0 * u], 1), .035, .003, r, wild=1.4)], F['coral'], par=KS); S['shirt'] = KS; z = np.linspace(0, 1, 60); AA, Z = np.meshgrid(np.linspace(0, 2 * math.pi, 220), z); a = AA[0]
    # a grandmother: knitted slippers, a wide woollen skirt, a stick that feels the way
    S['slip'] = []; pl = felt('skirt', '#8d5470', .95, 14); kn = felt('knit', '#e8c9a0', .95, 14)
    for s in (-1, 1): j = K.empty('slip'); soft(S, 'slb', [egg(S, (.30, 0, .17), (.36, .21, .16)), egg(S, (-.02, 0, .18), (.24, .19, .17))], F['teal'], (3200, .04, 1.5, .0035), .032, 6, par=j); merge('pom', wool((.46, 0, .36), (.11, .11, .10), 900, .08, 33), F['gold'], par=j); S['slip'].append((j, s))
    G = K.empty('skirt'); fold = (1 - Z) ** .6 * .09 * np.sin(AA * 11); RR = (.62 + .36 * (1 - np.minimum(1, Z * 3)) ** 1.6) * (1 + fold); K.grid('skirtg', RR * np.cos(AA), RR * np.sin(AA), Z * 12 + .30, pl, par=G); merge('ruf', [tube(np.stack([RR[0] * np.cos(a) * 1.0, RR[0] * np.sin(a), .30 + .03 * np.sin(a * 22)], 1), .055, 8), tube(np.stack([RR[1] * np.cos(a) * 1.02, RR[1] * np.sin(a) * 1.02, .52 + .02 * np.sin(a * 22)], 1), .022, 6)], kn, par=G); n = 15000; u, zz = r.uniform(0, 2 * math.pi, n), r.random(n) ** 1.4 * 4.5; q = (.62 + .36 * (1 - np.minimum(1, zz / 4)) ** 1.6) * (1 + (1 - zz / 12) ** .6 * .09 * np.sin(u * 11)); merge('skh', [S['fuzz'](np.stack([q * np.cos(u), q * np.sin(u), zz + .30], 1), np.stack([np.cos(u), np.sin(u), 0 * u], 1), .05, .004, r, wild=1.5)], pl, par=G); S['skirt'] = G
    c = K.empty('stick'); K.lathe('stk', [(0, 0), (.055, 0), (.06, .10), (.05, .14), (.055, 1.5), (.06, 8), (0, 8)], S['wood'], 24, par=c); K.lathe('stf', [(0, -.01), (.075, 0), (.08, .13), (.055, .16)], S['bead'], 24, par=c); S['stick'] = c
    S['lamb'] = more.lamb(S); S['lambb'] = more.lamb(S, 'linen', 'grey', 3)
    # a donkey (the smallest of the horses with long ears) before a cart of wood
    e, lg, *_ , j = S['horse'][2]; back = lambda o: (setattr(o, 'hide_render', False), [back(c) for c in o.children]); back(e); e.scale = (.19,) * 3; nk = [q[0] for q in S['neck'] if q[1] == 2][0]
    for s in (-1, 1): soft(S, 'dear', [egg(S, (2.55, s * .75, 7.6), (.30, .40, 1.75), (s * -.28, -.25, 0))], F['grey'], (900, .16, 1.3, .014), .11, 4, par=nk)
    c = K.empty('cart'); wd, wd2 = S['wood'], K.mat('wood2', '#a8693a', .55, bump=(14, .2, .01)); S['wheel'] = []
    for s in (-1, 1):
        j = K.empty('wheel', (0, s * .80, .78), c); K.lathe('tyre', [(.62, -.07), (.77, -.07), (.79, -.04), (.79, .04), (.77, .07), (.62, .07), (.60, .04), (.60, -.04), (.62, -.07)], wd2, 96, par=j, rot=(math.radians(90), 0, 0)); K.lathe('hub', [(0, .15), (.10, .15), (.16, .09), (.16, -.09), (.10, -.15), (0, -.15)], wd2, 40, par=j, rot=(math.radians(90), 0, 0))
        for k in range(8): b = k * math.pi / 4; K.box('spoke', (.52, .055, .085), wd, .015, par=j, loc=(.37 * math.cos(b), 0, .37 * math.sin(b)), rot=(0, -b, 0))
        S['wheel'].append(j)
    K.lathe('axle', [(0, -.9), (.06, -.9), (.06, .9), (0, .9)], wd2, 20, par=c, loc=(0, 0, .78), rot=(math.radians(90), 0, 0)); K.box('bed', (2.1, 1.25, .10), wd, .02, par=c, loc=(0, 0, 1.02))
    for s in (-1, 1):
        for z in (1.18, 1.40): K.box('side', (2.1, .07, .18), (wd, wd2)[z > 1.3], .02, par=c, loc=(0, s * .62, z))
        for x in (-.95, 0, .95): K.box('post', (.09, .06, .56), wd2, .02, par=c, loc=(x, s * .67, 1.28))
        K.box('shaft', (2.6, .07, .09), wd2, .02, par=c, loc=(2.1, s * .50, 1.12), rot=(0, -.05, 0))
    for i in range(11): x, y = -.8 + .32 * (i % 6), -.3 + .55 * (i // 6); merge('fruit', wool((x, y, 1.42 + .10 * (i % 3)), (.23, .23, .21), 700, .05, 120 + i), F[('coral', 'gold', 'moss2', 'coral')[i % 4]], par=c)
    S['cart'] = c
    # a wooden post beside the road with the little lamp of the series
    P0 = A([4.2, 1.95]); z = lz(*P0); K.lathe('post', [(0, -.2), (.11, -.2), (.10, 2.9), (.14, 2.95), (.10, 3.08), (0, 3.1)], wd2, 32, loc=(*P0, z)); K.box('arm', (1.0, .10, .10), wd2, .02, loc=(P0[0] - .45, P0[1], z + 2.72)); K.box('brace', (.62, .07, .07), wd2, .015, loc=(P0[0] - .24, P0[1], z + 2.45), rot=(0, math.radians(45), 0)); e = S['lp'].parent; e.location = (P0[0] - .82, P0[1], z + 1.40); back(e); merge('lcord', [tube([(0, 0, 1.15), (0, 0, 1.30)], .014, 6)], F['gold'], par=e)
    S['red'] = S['bird'][1][0]; back(S['red']['e']); S['red']['e'].scale = (.62,) * 3
    for o in S['red']['e'].children:
        if o.name.split('.')[0] == 'bth': gone(o)
    return S
def camera(t):
    x, y, *_ = man(min(t, 5.2)); m = A([x, y, 0]); b = A([*BR, 0]); s = A([*SN, 0]); end = A([THORN[0] - .2, -.6, 0]); far = branch(DURATION)[0]
    K = [(0, (m + (1.75, -2.35, .42), m + (.45, 0, .95), 27, m + (.7, -.3, .5))), (2.3, (m + (1.7, -3.3, .75), m + (.6, .2, 1.15), 27, m + (.5, -.3, .5))), (w[1][0] - .3, (m + (2.0, -3.6, .9), m + (1.2, .2, 1.15), 27, m + (.8, -.3, .5))),
         (w[1][6], (b + (-.15, -3.35, .85), b + (-.35, 0, .72), 29, b + (-.6, -.5, .3))), (w[1][-1] - .25, (s + (.85, -2.05, .62), s + (.72, .2, .55), 32, s + (.8, 0, .4))), (w[1][-1] + .8, (s + (.80, -2.1, .62), s + (.70, .2, .55), 32, s + (.8, 0, .4))),
         (w[2][3], (b + (-.2, -3.9, 1.0), b + (-.1, .2, 1.15), 27, b + (0, .1, .8))), (w[2][-1] + .2, (b + (.3, -3.9, 1.0), b + (.6, .2, 1.05), 27, b + (.4, .1, .8))), (w[3][0] - .1, (A([1.4, -3.7, .9]), A([1.25, .3, 1.10]), 28, A([1.2, .2, .7]))), (w[3][3] + .35, (A([1.3, -3.6, .9]), A([1.2, .3, 1.10]), 28, A([1.2, .2, .7]))),
         (w[3][10] + .35, (A([KX + .35, -2.45, .62]), A([KX + .15, .2, .78]), 31, A([KX + .3, .1, .3]))), (w[3][15] + .40, (A([KX + .1, -2.45, .62]), A([KX, .2, .78]), 31, A([KX + .3, .1, .3]))), (w[3][18] + .3, (A([GX + .6, -3.0, .72]), A([GX + .28, .2, .98]), 30, A([GX + .5, .1, .4]))), (w[3][-1] + .50, (A([GX + .5, -2.9, .72]), A([GX + .25, .2, .98]), 30, A([GX + .5, .1, .4]))),
         (w[4][3] + .30, (A([1.75, -3.7, .95]), A([1.65, .2, 1.15]), 28, A([2.3, 0, .5]))), (UP, (A([2.7, -3.3, .85]), A([2.45, .2, 1.05]), 29, A([3.0, 0, .9]))), (w[4][8] - .9, (A([2.9, -2.9, .95]), A([2.65, .3, 1.35]), 31, A([2.9, .3, 1.4]))), (OFF + .45, (A([4.7, -1.5, 1.0]), A([1.75, 2.2, 1.35]), 30, A([1.8, 2.3, 1.6]))), (w[4][13] + .2, (A([5.4, 1.5, 1.0]), far + (.05, 0, .70), 32, far)), (PUT + .8, (A([5.4, 1.7, 1.0]), far + (.10, 0, .66), 32, far)),
         (w[5][1] + .2, (s + (.9, -2.35, .55), s + (.95, .5, .72), 28, s + (.2, 0, .5))), (st[6] - .6, (s + (.55, -2.15, .55), s + (.45, .5, .68), 29, s + (.2, 0, .5))),
         (w[6][1] - .05, (A([1.1, -1.0, 1.8]), far + (-.17, 0, .5), 52, far)), (w[6][10], (A([1.15, -.6, 1.7]), far + (-.17, 0, .5), 53, far)), (w[6][12], (A([2.7, -3.9, 1.35]), A([2.85, 2.0, .85]), 27, far + (-.3, 0, .4))), (w[6][14], (A([2.6, -3.9, 1.3]), A([2.75, 2.0, .80]), 27, A([3.4, .6, .6]))), (DUSK, (A([2.65, -3.9, 1.2]), A([2.75, 2.0, .85]), 27, A([3, .3, .6]))),
         (w[7][6], (end + (-.45, -2.6, .85), end + (-.30, .6, .92), 27, end + (-.6, 0, .4))), (w[7][17] - .3, (end + (-.1, -2.05, .78), end + (-.05, .6, .62), 28, end + (0, 0, .3))), (w[7][-1] + .3, (end + (.05, -2.15, .78), end + (.05, .6, .66), 28, end + (0, -.2, .3))), (DURATION, (end + (.1, -3.7, .95), end + (.30, .8, 1.55), 27, end + (0, -.2, .3)))]
    foot = lambda q: (s + (.1, -.38, 0), .605) if w[6][11] - .1 < q <= DUSK else (s + (.1, -.38, 0), .625) if w[4][3] < q < w[4][4] else (far + (0, -.7, 0), .60) if w[6][0] < q < w[6][10] + .1 else (A([THORN[0] + .52, THORN[1] - .56, 0]), .635) if w[7][17] - .4 < q < DURATION - .1 else None  # the snail, then the last thorn: the words begin under them
    K = [(q, more.seat(x, *foot(q), .11) if foot(q) else x) for q, x in K]; return more.glide(K, t, .11)
def frame(bpy, ctx, S, i, t):
    import mathutils; V = mathutils.Vector; K = S['K']; h = math.floor(t * 12 + 1e-6) / 12; z0 = lambda x, y: lz(x, y) + .03; more.evening(S, h, DUSK, 120)
    S['sunp'].location.z = 21 - 24 * ease(w[5][1] + .1, st[6] - .35, h)  # the sun has gone down behind the hills before the words speak of God and His Prophet
    # the man
    x, y, a, s, stride, bend = man(h); c, n = math.cos(a), math.sin(a)
    for j, k in S['boot']:
        d, up, tip = feet(s, k); d *= stride; j.location = (x + c * (d - .15) - n * k * .40, y + n * (d - .15) + c * k * .40, 0); j.location.z = z0(*j.location[:2]) + up * stride + .22 * abs(tip * stride); j.rotation_euler = (0, -tip * stride, a + k * .07)
    S['robe'].location = (x - c * .05, y - n * .05, z0(x, y) + .84 - .45 * bend + .05 * abs(math.sin(s / STEP * math.pi)) * stride); S['robe'].rotation_euler = ((.015 + .05 * ease(w[0][7] - .3, w[0][7], h) * (h < 6)) * math.sin(s / STEP * math.pi) * stride, .05 * stride * math.sin(s / STEP * math.pi * 2) + .02 * bend, a)
    S['robe'].scale = (1, 1, 1 - .66 * ease(PUT + 3.7, PUT + 4.6, h))  # he is out of the picture: so that his long shadow leaves with him
    P, ba, tilt = branch(h); S['br'].location = tuple(P); S['br'].rotation_euler = (tilt, 0, ba); hold = GRIP + .1 < h < PUT + .35; c, n = math.cos(ba), math.sin(ba)
    for j, sl, k in S['mit']:
        g = A([.02, k * .49 + (.02 if k > 0 else 0), .06]); G = P + A([c * g[0] - n * g[1], n * g[0] + c * g[1], g[2] + g[1] * tilt]); lift = 0 if hold else (6.5 * (1 - ease(st[4] + .1 + .1 * (k > 0), GRIP + .1, h)) if h < GRIP + .2 else 16 * ease(PUT + .4, PUT + 1.5, h)); G = G + A([-c * lift * .25, -n * lift * .25, lift]); j.location = tuple(G); j.rotation_euler = (0, 0, ba)
        ar = 5.3 - 1.0 * bend; T_ = V((x + math.cos(a) * (.3 + .5 * bend) - math.sin(a) * k * .95, y + math.sin(a) * (.3 + .5 * bend) + math.cos(a) * k * .95, ar + lift + .6)); d = T_ - V(tuple(G + (0, 0, .6))); q = d.to_track_quat('Z', 'Y'); sl.rotation_quaternion = mathutils.Euler((0, 0, ba)).to_quaternion().inverted() @ q
        if h > PUT + 1.5: j.location = (0, 0, -80)
    f = thorn(h); S['th'].location = tuple(f[0]) if f else (0, 0, -50); S['th'].rotation_euler = (0, .10, (.7 + f[1]) if f else 0)
    # the snail
    e, body, sh, hd, EY = S['sn']; x, y, a, o_, e1, e2, lean = snail(h); e.location = (x, y, z0(x, y)); e.rotation_euler = (0, 0, a); e.scale = (1.12,) * 3; o_ = max(.02, o_); st_ = .05 * math.sin(h * 5) * (h < OUCH); body.scale = ((.35 + .65 * o_) * (1 + st_), .55 + .45 * o_, .35 + .65 * o_); body.location = (-.20 * (1 - o_), 0, .03 * (1 - o_)); body.hide_render = False
    for c_ in body.children_recursive: c_.hide_render = o_ < .06
    sh.location = (-.20, 0, .44 - .10 * (1 - o_)); wob = sum(math.exp(-(h - q) * 3.5) * math.sin((h - q) * 16) * (h > q) for q in (OUCH + .9, w[2][5] + .5, w[3][2])) ; sh.rotation_euler = (.09 * wob, .03 * math.sin(h * 5) + .06 * wob, 0); hd.rotation_euler = (0, -.10 * (1 if h > OUCH else .3) * abs(lean), lean)
    for (j, k), q in zip(EY, (e1, e2)): j.scale = (1, 1, max(.12, q)); b = j.children[-1] if False else [c_ for c_ in j.children if c_.type == 'EMPTY'][0]; b.scale = (1, 1, 1 / max(.12, q)); j.rotation_euler = (-k * .20 + .06 * math.sin(h * 2.3 + k), .10 * math.sin(h * 1.9 + k * 2), .7 * lean)
    # those who come after
    kid, gran = walkers(h); put = lambda o, p, r=(0, 0, 0): (setattr(o, 'location', tuple(p)), setattr(o, 'rotation_euler', r))
    put(S['shirt'], (kid[0] - .02, kid[1], z0(*kid[:2]) + 1.95 + .06 * abs(math.sin(kid[0] * 4)) * kid[2]) if kid else (0, 0, -60), (.02 * math.sin(h * 2.6), 0, 0))
    for j, k in S['kid']:
        if not kid: put(j, (0, 0, -60)); continue
        x, y, go = kid; s = x * 1.0; u = s / .78 + (k > 0); u -= 2 * math.floor(u / 2); q = u - 1; d = .78 * (.5 - u) if u < 1 else .78 * (-.5 + ease(0, 1, q)); up = 0 if u < 1 else .30 * math.sin(math.pi * q); tip = .10 * max(0, math.sin(h * 4.4 + (0 if k > 0 else 1.9))) * (1 - go); ya = -.95 * (1 - go); fx, fy = d * go + (.10 * k) * (1 - go), k * mix(.31, .27, go); gx, gy = x + fx * math.cos(ya) - fy * math.sin(ya), y + fx * math.sin(ya) + fy * math.cos(ya); put(j, (gx, gy, z0(gx, gy) + up * go + .10 * abs(math.sin(s * 3)) * go + .03), (0, -.5 * math.sin(math.pi * q * 1.4) * go * (u > 1 and q < .7) + .16 * (1 - go) * max(0, math.sin(h * 3.1 + 1.6 * (k > 0))) ** 2 * 0, ya + k * (.10 + .12 * (1 - go))))
        for o in j.children: 
            if o.name.split('.')[0] in ('toes', 'nail'): o.rotation_euler = (0, -tip * 1.2, 0); o.location.z = tip * -.02
    if gran:
        x, y, go = gran; s = x; S['skirt'].hide_render = False; put(S['skirt'], (x, y, z0(x, y) + .02), (.03 * math.sin(s * 5), 0, 0))
        for j, k in S['slip']: u = s / .62 + (k > 0); u -= 2 * math.floor(u / 2); q = u - 1; d = .62 * (.5 - u) if u < 1 else .62 * (-.5 + ease(0, 1, q)); put(j, (x + .46 + d * go, y + k * .27, z0(x, y) + .02 + (.08 * math.sin(math.pi * q) * go if u > 1 else 0)), (0, 0, k * .06))
        b = h * 3.4 if not go else s * 4.0; tap = max(0, math.sin(b)); put(S['stick'], (x + 1.18 + .10 * math.sin(b * .5) * (1 - go) + .22 * go * math.sin(b), y - .42 + .16 * math.sin(b * .5) * (1 - go), z0(x, y) + .22 * tap), (.02, -.09, 0))
    else: [put(o, (0, 0, -60)) for o in (S['skirt'], S['stick'], *[j for j, _ in S['slip']])]
    x, y, a, up, s, go, graze = lambs(h); M = S['lamb']; M['e'].location = (x, y, z0(x, y) + up); M['e'].rotation_euler = (0, -.45 * (math.cos(math.pi * min(1, max(0, (h - w[2][5] + .12) / .62))) if 0 < up and h < st[6] else 0), a); more.trot(M, h, go, s if not (up > .05 and h < st[6]) else .3, .5); M['h'].rotation_euler = (0, (.95 + .10 * math.sin(h * 7)) * graze * (1 - ease(1.7, 2.3, h)) - .15 * (h > 2), .5 * ease(1.7, 2.3, h) * graze)
    M = S['lambb']; x, y = -.35, 4.7; M['e'].location = (x, y, z0(x, y)); M['e'].rotation_euler = (0, 0, -.5); more.trot(M, h, 0, 0); M['h'].rotation_euler = (0, .95 + .10 * math.sin(h * 7) - .9 * ease(w[6][12], w[6][13], h) * (h < DUSK), .3 * math.sin(h * .7)); M['e'].scale = (1.0,) * 3
    x = 2.6 + (h - CART[0]) * CART[1] if h > st[6] else -60; e, lg, *_, j = S['horse'][2]; go = 1; g_ = x * 1.9; put(S['cart'], (x, CART[2], z0(x, 0) + .02 * abs(math.sin(x * 5))), (0, .012 * math.sin(x * 4), 0)); [setattr(o, 'rotation_euler', (0, x / .79, 0)) for o in S['wheel']]; e.location = (x + 3.05, CART[2], z0(x + 3, 0) - .02 + .05 * abs(math.sin(g_))); e.rotation_euler = (0, 0, 0); [q for q, k in S['neck'] if k == 2][0].rotation_euler = (0, .75 + .07 * math.sin(g_ * 2), 0)
    for q, k in lg: f = g_ + (0, math.pi, math.pi * 1.5, math.pi * .5)[k]; q.rotation_euler = (0, -.24 * math.sin(f), 0); q.location.z = 11.6 + .9 * max(0, math.cos(f))
    # the red bird of the other story finds the branch, now that it lies far from every foot (after the line about the Prophet, not under it)
    B = S['red']; t0, t1 = w[6][10] - .3, w[6][13] + .2; L, la, _ = branch(DURATION); L = L + A([.02, -.35, .52]); q = ease(t0, t1, h); B['e'].location = tuple(mix(L + (6.5, 1.5, 3.6), L, q) + A([0, 0, .7 * math.sin(math.pi * q)])) if h > t0 else (0, 0, -60); B['e'].rotation_euler = (0, 0, mix(math.pi, 3.9, ease(.8, 1, q))); sit = ease(t1 - .15, t1 + .25, h)
    more.toys.flap(B, h, 13); [(setattr(o, 'rotation_euler', (mix(o.rotation_euler.x, k * -.55, sit), 0, k * 1.25 * sit)), setattr(o, 'scale', (mix(1, .8, sit), mix(1, .72, sit), 1))) for o, k in B['w']]; B['b'].location.z *= 1 - sit; B['h'].rotation_euler = (0, -.35 * sit * max(0, math.sin(h * 6)) * (h < DUSK), .5 * sit * math.sin(h * 1.3))
    for o, rot, p, g in S['blade']: o.rotation_euler = (rot[0] + g * .04 * math.sin(h * 1.7 + p), rot[1] + g * .04 * math.sin(h * 1.3 + p * 2), rot[2])
    loc, to, lens, foc = camera(t); K.look(S['cam'], tuple(loc), tuple(to), 0, focus=tuple(foc), lens=lens)
