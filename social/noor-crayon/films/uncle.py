"""My Uncle Is a Castle. The family is invented; the saying of the Prophet is Sahih al-Bukhari 1933 and Sahih Muslim 1155. Lines are numbered as in uncle.txt (from 1)."""
BOOK = 'uncle'
LINES = {'un-01': 2, 'un-02': 5, 'un-03': 4, 'un-04': 1, 'un-05': 2, 'un-06': 3, 'un-07': 3, 'un-08': 2, 'un-09': 3, 'un-10': 5, 'un-11': 2, 'un-12': 2, 'un-13': 2, 'un-14': 3, 'un-15': 3, 'un-16': 1, 'un-17': 2, 'un-18': 3, 'un-19': 1, 'un-20': 5, 'un-21': 3, 'un-22': 4, 'un-23': 3, 'un-24': 3}
TAKES = {k: ('fb1b' if k[3:] in ('02', '03', '04', '09', '12', '18', '23', '24') else 'fb1') for k in LINES}
HEAD, TAIL, GAP = .25, 4.4, .3
PAUSE = {1: .35, 2: .7, 3: .75, 4: .15, 5: .35, 6: .35, 7: .75, 8: .4, 9: .35, 10: .35, 11: .7, 12: .6, 13: .12, 14: .6, 15: .45, 16: .45, 17: .7, 18: .3, 19: .35, 20: .6, 21: .5, 22: .8, 23: .2, 24: .45, 25: .75, 26: .5, 27: .35, 28: .55, 29: .15, 30: .9, 31: .3, 32: .75, 33: .5, 34: .9, 35: .5, 36: .95, 37: .4, 38: .2, 39: .85, 40: .2, 41: .45, 42: .5, 43: .95, 44: .65, 45: .95, 46: .55, 47: .65, 48: .85, 49: .8, 50: .12, 51: .12, 52: .12, 53: .35, 54: 1.0, 55: .5, 56: .55, 57: 1.0, 58: .2, 59: .45, 60: .45, 61: .75, 62: .65, 63: .7, 64: .9, 65: .5, 66: .55}
# ---- pictures
from crayon import *
INKS = {0: 'day', 4: 'night', 25: 'night', 59: 'night', 60: 'night', 61: 'night', 62: 'night', 63: 'night', 64: 'night'}
TOP = {24: dict(size=104), 43: dict(size=170, top=215), 50: dict(top=560, size=94, wide=800), 51: dict(top=560, size=94, wide=800), 52: dict(top=560, size=94, wide=800), 53: dict(top=560, size=100, wide=800), 54: dict(top=560, size=100, wide=800), 64: dict(size=110), 65: dict(size=92), 66: dict(top=560, size=94, wide=800)}
OFF = 544; GOLD = (40, 120, 235); CREAM = (214, 240, 255); DARK = (40, 60, 96); SI = math.sin; PI = math.pi
def home(F, n): c = F.A.J[n]; return c['x'] + c['w'] / 2, c['y'] + c['h'] + OFF
def blink(t, *at): return any(0 <= t - a < .13 for a in at)
def talk(F, n, a=5): L = F.f.L[n - 1]; return a * SI(F.t * 21) if L['a'] < F.t < L['b'] else 0
def at_home(F, n, dx=0, dy=0, k=1., r=0., **o): x, y = home(F, n); F.put(o.pop('fig', n), x + dx, y + dy, k, r, **o)
def face(F, x, y, z, n='face', eyes=None, r=0., **o):
    """his big face, feet of the picture at (x, y) of the screen ; eyes = (right, down): where he looks"""
    F.put('facelook' if eyes is not None and n == 'face' else n, x, y, z, r, screen=True, **o)
    if eyes is not None and n == 'face':
        for ex in (424, 605): F.put('eye', x + (ex - 523.5) * z + eyes[0], y - (1009 - 402) * z + eyes[1], z, screen=True, anchor=(.5, .5))
def mouth(x, y, z): return x + (517 - 523.5) * z, y - (1009 - 604) * z
def arm(F, x, y, z, r, **o):
    """his sleeve with the pinching hand ; (x, y) = where the fingers are"""
    c, s = math.cos(math.radians(r)), SI(math.radians(r)); F.put('sleeve', x, y, z, r, screen=True, anchor=(.07, .62), **o)
def steam(F, x, y, k=1., a=.5, screen=False, col=(236, 246, 255)):
    for j in range(2):
        P = []; 
        for i in range(16): u = i / 15; P.append((x + k * (26 * j - 13 + 17 * SI(u * 5 + F.t * 2.6 + j * 2) * (.3 + u)), y - k * 150 * u))
        for i in range(0, 15, 1): u = i / 15; F.stroke(P[i:i + 2], col, max(2, int(9 * k * (1 - .5 * u))), a * SI(PI * (u * .9 + .08)), screen, .5)
def towers(F, u, z=1., gap=540, y=1960, sq=0.):
    for sg, lag in ((-1, 0), (1, .14)): v = back(cl(u * 1.25 - lag), 1.3); F.put('tower', 540 + sg * gap * .76, y + (1 - v) * 1350, z, screen=True, sy=1 - sq, sx=1 + sq * .6)
def wall(F, cx=640, k=1.4, cy=720, **o): F.bg('wall', cx, cy, k, **o)
def crumbs(F, x, y, t, n=14, v=520, seed=1, col=((60, 140, 214), (70, 170, 236), (40, 100, 170)), size=13, up=.9):
    """crumbs that fly and fall"""
    if t < 0 or t > 1.6: return
    r = np.random.default_rng(seed)
    for i in range(n): a = r.uniform(-PI * up, 0) ; s = v * r.uniform(.45, 1.1); X = x + s * math.cos(a) * t; Y = y + s * SI(a) * t + 1150 * t * t; q = size * r.uniform(.6, 1.3); F.stroke([(X, Y), (X + q * .5, Y + q * .3)], col[i % len(col)], q, 1, True)
def s1(F):
    bite1, bite2, gulp = F.w(1, 'ate') - .1, F.w(1, 'candle') - .05, F.w(1, 'candle') - .42; wall(F, 640, 1.42 + .06 * F.p, shake=7 * (pulse(bite1, .08) * (bite1 > 0) + pulse(bite2, .08) * (bite2 > 0))); x, y, z = 540, 1975, 1.04; mx, my = mouth(x, y, z); n = 2 if bite2 > 0 else 1 if bite1 > 0 else 0
    up = (-.16 < bite1 < 0) or (-.2 < bite2 < 0) or (-.16 < gulp < .0); top = {0: 125, 1: 176, 2: 262}[n]; near = ease((F.t + .35) / .95); gone = inn(gulp / .16) if gulp > -.0 else 0
    chew = .035 * SI(F.t * 26) if (0 < bite1 and not up and gulp < 0) else 0; face(F, x, y, z, 'faceopen' if up else 'face', None if up else (-4 + 8 * (1 - near), 15 if F.t < .7 else 6), pose=dict(mous=(0, 3 * SI(F.t * 30) * (chew != 0), -5 * abs(SI(F.t * 15)) * (chew != 0)), brows=(0, 0, -16 * (n > 0))), sy=1 + chew * .3)
    k = 1.25; d = (1 - near) * 260; cx, cy = mx + 6 + d * .5, my + 34 + d; 
    if gone < 1: b = cy + (364 - top) * k - 330 * gone; F.put(f'candle{n}', cx, b, k, 5 * (1 - near), screen=True, sy=1 - .6 * gone); steam(F, cx - 4, b - 250 * k, .9, .5 * (n == 0), True) if n == 0 else 0; arm(F, cx + 20, b - 40, 2.1, 52)
    else: arm(F, cx + 20 + 300 * ease((gulp - .2) / .3), cy + 150 + 700 * ease((gulp - .2) / .3), 2.1, 52)
    for q, sd in ((bite1, 1), (bite2, 2)): crumbs(F, mx, my + 20, q, 16, 620, sd, ((120, 206, 246), (150, 224, 250), (90, 170, 226)))
def s2(F):
    wall(F, 660, 1.48 + .04 * F.p); s = F.w(2, 'small') + .12; h = back(s / .3); z = 1.04; puff = F.w(2, 'said'); face(F, 520 - 30 * ease(s / .4), 1975, z, 'face', None, -2 * ease(s / .4), pose=dict(mous=(talk(F, 2, 2.5), 0, 0), brows=(0, 0, -14 * ease(s / .2))), blink=blink(F.s, .5, 1.5)); steam(F, *mouth(600, 1950, z), 1.2, .55 * cl(1 - F.p * .8), True)
    arm(F, 870 + 40 * (1 - h), 1420 + 620 * (1 - h), 2.1, 64 + 2 * SI(F.s * 7)); F.marks(810, 1370, (s - .25) / .5, 60, 120, GOLD, 5, 190, 330, 8, True)
FOOD = (('turkey', 'food', 1452, 1340, .92), ('cake', 'near', 1650, 1385, .9), ('bread', 'uncle', 1835, 1350, .8))
def s3(F):
    g = F.w(3, 'gone') - .02; F.bg('cloth', 1625, 1010, 1.32 + .07 * F.p, shake=6 * pulse(g - .2, .1) * (g > .2)); hx, hy = home(F, 'unclefork'); eat = g > .16; c = SI(F.t * 17) if eat else 0
    if eat: F.put('uncleeat', hx + 4, hy + 26, .92, 1.2 * c, pose=dict(cheek=(0, -5 * c, 0), hands=(0, 0, 3 * c), head=(1.5 * c, 0, 0)), blink=blink(g, .6)); 
    else: F.put('uncletable', hx, hy, 1, 0, pose=dict(head=(-3 + 5 * ease((F.w(3, 'near') + .1) / .3) , 0, 0), fork=(6 * SI(F.s * 6) * (g > -.5), 0, 0)), blink=blink(F.s, .8))
    F.put('vase', 1292, 1300, .9, 5 * SI(g * 20) * pulse(g - .16, .25) * eat, shade=.2)
    for i, (n, w, x, y, k) in enumerate(FOOD):
        t = F.w(3, w) + .1; u = bounce(t / .38)
        if t <= 0: continue
        if g > 0: q = inn((g - i * .035) / .15); q < 1 and F.put(n, lerp(x, hx + 12, q), lerp(y, hy - 250, q), k * (1 - .85 * q), 90 * q); continue
        F.put(n, x, y - 420 * (1 - u) * (t < .16), k, sx=1 + .07 * pulse(t - .16, .09) * (t > .16), sy=1 - .1 * pulse(t - .16, .09) * (t > .16), shade=.25)
    if g > .15:
        for i in range(9): X, Y = 1440 + 48 * i + 14 * SI(i * 5), 1330 + 26 * SI(i * 2.3); F.stroke([(X, Y), (X + 5, Y + 2)], (50, 120, 190), 8)
        F.marks(hx, hy - 230, (g - .15) / .4, 190, 290, GOLD, 9, 190, 350)
def s4(F):
    F.bg('dawn', 528, lerp(850, 905, ease(F.p)), 1.28 + .12 * ease(F.p)); p = ease((F.w(4, 'morning') + .15) / 1.1); n = int(40 * p)
    if n > 1: P = [(200 + 540 * i / 39, 281 + OFF + 1.6 * SI(i * .9)) for i in range(n)]; F.stroke(P, (214, 228, 240), 30, .2 * p, grain=.4); F.stroke(P, (236, 246, 255), 10, .95)
def s5(F):
    wall(F, 620, 1.45); t = F.w(5, 'wipes') + .1; s = SI(t * 9.5) if t > 0 else 0; z = 1.06; x, y = 540, 1985; u = ease((F.s + .05) / .25); mx, my = mouth(x, y, z); face(F, x, y, z, 'face', None, 1.2 * s, pose=dict(mous=(5 * s, 13 * s, 0)), blink=F.s > .15 and F.p < .85); X = mx + 20 + 150 * s; Y = my - 40 + 800 * (1 - u) * (F.p < .5) + 14 * abs(s); F.put('napkin', X, Y, 1.12, 9 * s, screen=True, anchor=(.5, .5), sx=1 - .1 * abs(s)); arm(F, X + 70, Y + 66, 2.1, 58 + 5 * s)
def s6(F):
    w = F.w(6, 'shuts') - .02; sh = w > .0; d = w - .0; wall(F, 620, 1.45 + .1 * ease(d / .15), shake=16 * pulse(d, .11) if sh else 0); q = pulse(d, .12) * sh * math.cos(d * 26); face(F, 540, 1985, 1.06, 'face' if sh else 'faceopen', None, sy=1 - .05 * q, sx=1 + .03 * q, pose=dict(brows=(0, 0, 10 * sh)), blink=sh and .5 < d < .63); mx, my = mouth(540, 1985, 1.06)
    if sh: [F.marks(mx + sg * 205, my - 20, d / .42, 24, 130, GOLD, 4, a0, a0 + 80, 10, True) for sg, a0 in ((-1, 140), (1, -40))]
def castle(F, u, z=.78, eyes=None, sq=0., n='face', **o): wall(F, 620, 1.3, **{k: o.pop(k) for k in ('shake',) if k in o}); towers(F, u); F.put('ledge', 540, 2050, 1.6, screen=True) if 0 else None; face(F, 540, 1965, z, n, eyes, **o)
def s7(F): w = F.w(7, 'castle') - .12; q = pulse(w - .28, .1) * (w > .28); castle(F, cl(w / .42), lerp(1.02, .8, ease((F.w(7, 'gate') + .1) / .4)), shake=12 * q, pose=dict(brows=(0, 0, 8)), blink=blink(w, .7)); [F.marks(540 + sg * 410, 1900, (w - .28) / .5, 170, 250, CREAM, 5, 200, 340, 9, True) for sg in (-1, 1)]
def s8(F):
    w = F.w(8, 'nothing') - .05; q = pulse(w - .1, .1) * (w > .1); castle(F, 1, .8 + .02 * F.p, None if w < .1 else (0, 4), shake=10 * q, pose=dict(brows=(0, 0, 10 if w > .1 else 0)), blink=blink(F.s, .6)); mx, my = mouth(540, 1965, .8)
    if w > 0: y = my - 30 - 500 * (1 - inn(w / .1)) * (w < .1); P = [(mx - 190, y + 10), (mx + 190, y - 8)]; F.stroke(P, (26, 58, 104), 78, 1, True, .3); F.stroke(P, (52, 116, 186), 66, 1, True, 1.1); [F.stroke([(mx + sg * 168, y + 6 - sg * 8), (mx + sg * 168 + 2, y + 6 - sg * 8)], (60, 60, 66), 20, 1, True) for sg in (-1, 1)]; F.marks(mx, my - 30, (w - .1) / .4, 220, 300, GOLD, 8, 0, 360, 9, True)
def thrown(F, n, t, x0, y0, x1, k, sp, z=.8):
    """a thing flies at the shut mouth and springs away"""
    mx, my = mouth(540, 1965, z); T = .26
    if t < 0: return
    if t < T: q = t / T; X, Y, r = lerp(x0, mx, q), lerp(y0, my - 30, q) - 120 * SI(q * PI), sp * (q - 1)
    else: u = t - T; X, Y, r = mx + x1 * u, my - 30 - 900 * u + 1900 * u * u, sp * 1.6 * u
    F.put(n, X, Y, k, r, screen=True, anchor=(.5, .5)); F.marks(mx, my - 30, (t - T) / .35, 90, 200, GOLD, 8, 0, 360, 10, True)
def s9(F):
    a, b, c = F.w(9, 'bread') + .1, F.w(10, 'water') + .1, F.w(11, 'candle') + .08; h = sum(pulse(t - .26, .08) for t in (a, b, c) if t > .26); ey = (-14, 6) if a < 0 or b < -.25 and a < .26 else (14, 4) if b < .26 and b > -.3 else (0, 16) if -.45 < c < .3 else (9, -8) if c > .3 else (0, 0); castle(F, 1, .8, ey, shake=10 * h, sx=1 + .02 * h, sy=1 - .03 * h, pose=dict(mous=(5 * h, 0, 0))); thrown(F, 'bread', a, -260, 1000, -900, 1.5, 200); thrown(F, 'glass', b, 1300, 1050, 900, 2.0, -260); thrown(F, 'candle0', c, 640, 2200, 520, 1.3, 240)
    if b > .26:
        r = np.random.default_rng(4); u = b - .26; mx, my = mouth(540, 1965, .8)
        for i in range(12): X = mx + 60 + r.uniform(-260, 560) * u; Y = my - 60 - r.uniform(300, 900) * u + 1900 * u * u; F.stroke([(X, Y), (X + 3, Y + 16)], (230, 200, 150), 12, .9, True) if u < .9 else 0
def s12(F):
    F.bg('wall', lerp(900, 960, F.p), 1000, 1.28); x = lerp(560, 930, ease(F.p) * .7 + .3 * F.p); u = abs(SI(F.s * 10)); w = F.w(12, 'attack'); at = pulse(w, .3) * (w > 0); F.put('babycandle', 585, 1478, 1, 2 * SI(F.s * 3), pose=dict(head=(5 * SI(F.s * 2.2), 0, 0)), shade=.3); F.put('unclecov', 1235, 1562, 1, 0, pose=dict(head=(-3 - 3 * ease(w / .3), 0, 0), mous=(3 * SI(F.s * 15) * (w > .1), 0, 0)), blink=blink(F.s, .7, 1.6), sx=1 + .006 * SI(F.s * 3)); F.put('boyrun', x, 1466 - 24 * u, 1, 3 * SI(F.s * 10) + 5 * at, pose=dict(stick=(4 * SI(F.s * 10 + 1) + 6 * at, 0, 0), legL=(12 * SI(F.s * 20), 0, 0), legR=(-12 * SI(F.s * 20), 0, 0), head=(3 * SI(F.s * 10 + 2), 0, 0)), shade=.3); F.marks(x - 190, 1440, (F.s * 3) % 1, 30, 90, (60, 130, 200), 4, 150, 210, 6)
def stick(F, dx=0., dy=0., r=0.): at_home(F, 'stick', dx, dy, r=r); x, y = home(F, 'samosa'); steam(F, x + dx + 20, y - 205 + dy, .9, .55)
def prof(F, sniff=0., mous=0., dx=0): at_home(F, 'profile', dx, 6, fig='profhead', pose=dict(head=(-2.5 * sniff, -3 * sniff, 0), mous=(mous, 0, 0)))
def s13(F): u = ease((F.s - .1) / 1.1); F.bg('front', lerp(445, 640, ease(F.p)), 985, 1.3); at_home(F, 'boychair', 0, 0, pose=dict(head=(3 * SI(F.s * 2.5), 0, 0)), blink=blink(F.s, .9), shade=.25); stick(F, -170 * (1 - u), 22 * (1 - u), 1.2 * SI(F.s * 5))
def s14(F): w = F.w(14, 'samosa') + .2; p = ease(F.s / .9); F.bg('front', lerp(700, 1450, p), lerp(985, 690, p), 1.3 + .1 * ease(F.p)); at_home(F, 'boychair', shade=.25); prof(F, SI(cl((w - .3) / .5) * PI) + .4 * ease(w / .4)); stick(F, 30 * ease(w / .5) + 5 * SI(F.s * 6), 4 * SI(F.s * 5))
def s15(F): F.bg('front', 1560, 650, 1.5 + .04 * F.p); prof(F, .5, talk(F, 15, 3.5)); stick(F, 40 + 5 * SI(F.s * 5), 4 * SI(F.s * 6))
def s16(F): w = F.w(16, 'know'); F.bg('front', 430, 1060, 1.95 + .08 * F.p); at_home(F, 'boychair', pose=dict(head=(7 * SI(cl((w + .1) / .4) * PI), 0, 4 * SI(cl((w + .1) / .4) * PI))), blink=blink(F.s, .25, 1.1), shade=.25); stick(F, 40, 4 * SI(F.s * 6))
def s17(F): F.bg('front', 1560, 650, 1.52 + .04 * F.p); prof(F, .5, talk(F, 17, 4)); q = ease((F.w(17, 'uncle', 0) + .0) / .4); stick(F, 40 - 110 * q + 5 * SI(F.s * 5), 4 * SI(F.s * 6))
def sit(F, x=700, **o): F.put('unclesit', x, 1531, 1, shade=.3, **o)
def s18(F): w = F.w(18, 'above') + .35; u = back(w / .6, 1.2); F.bg('three', 540, 985, 1.5 + .05 * F.p); sit(F, pose=dict(head=(-2 * ease(w / .5), 0, 0), mous=(3 * SI(F.t * 16) * (w > .6), 0, 0)), blink=blink(w, .75)); y = lerp(480, 1062, u); x = 758 + 16 * SI(F.s * 4) * (1 - .5 * F.p); F.stroke([(756, 200), (x, y - 92)], (46, 74, 110), 4); F.put('samstring', x, y, 1.0, 5 * SI(F.s * 4))
def s19(F): w = F.w(19, 'below') + .3; u = back(w / .38, 1.5); F.bg('three', 745, 1000, 1.5 + .05 * F.p); sit(F, pose=dict(head=(2 * ease(w / .4), 0, 0), mous=(3 * SI(F.t * 16) * (w > .4), 0, 0)), blink=blink(w, .5)); F.put('boyup', 842, 1540 + 520 * (1 - u), 1, 2 * SI(F.s * 3) * (w > .4), pose=dict(arm=(5 * SI(F.s * 7), 0, 0), head=(4 * SI(F.s * 4), 0, 0)))
def shouter(F, sh=0., r=0.): at_home(F, 'boyshout', 0, 4, r=r, sy=1 + .03 * sh, sx=1 + .02 * sh, pose=dict(head=(-4 + 3 * sh, 0, -4 * abs(sh))))
def s20(F): F.bg('three', 1560, 1010, 1.33 + .04 * F.p); at_home(F, 'babysit', pose=dict(head=(6 * SI(F.s * 3), 0, 0)), shade=.3); at_home(F, 'unclesit', blink=blink(F.s, .5), shade=.3); shouter(F, SI(F.t * 24))
def s20b(F): w = F.s; u = back(w / .22, 2.6); wall(F, 560, 1.6, shake=12 * pulse(w - .1, .1)); F.shadow(540, 1610, 360, 40, .35, True); F.put('potato', 540, 1620, 1.12 * (.35 + .65 * u), 4 * SI(w * 9) * pulse(w, .5), screen=True, sx=1 + .08 * pulse(w - .2, .1) * (w > .2), sy=1 - .1 * pulse(w - .2, .1) * (w > .2)); F.marks(540, 1290, (w - .05) / .5, 500, 640, GOLD, 12, 0, 360, 11, True)
def s21(F): wall(F, 620, 1.5 + .04 * F.p); face(F, 540, 2000, 1.08 + .05 * F.p, 'face', None, blink=blink(F.s, .62))
def s22(F): w = F.w(22, 'moved') + .05; q = cl(w / .1) * (1 - cl((w - .75) / .2)); wall(F, 620, 1.9); z = 1.52; face(F, 540, 2150, z, 'face', None, pose=dict(mous=(6 * SI(w * 19) * q, 0, -5 * abs(SI(w * 19)) * q))); [F.marks(540 + sg * 330, 1440, (w - d) / .35, 20, 90, GOLD, 3, a0, a0 + 60, 9, True) for d in (.05, .4) for sg, a0 in ((-1, 150), (1, -30))]
def s23(F): b = ease((F.w(23, 'loudly') + .1) / .5); F.bg('three', 1660, 1090, 1.95 + .12 * F.p); at_home(F, 'unclesit', blink=blink(F.s, 1.0), shade=.3); at_home(F, 'babysit', pose=dict(head=(-6 * b, 0, 0)), shade=.3); shouter(F, -.6 * b)
def s24(F): L = F.f.L[23]; on = L['a'] < F.t < L['b']; F.bg('three', 1655, 1055, 2.5 + .12 * F.p, shake=9 * on); at_home(F, 'unclesit', shade=.3); at_home(F, 'babysit', shade=.3); shouter(F, 1.2 * SI(F.t * 27) * on); x, y = home(F, 'boyshout'); [F.marks(x - 30, y - 265, ((F.t - L['a']) * 3.2 + d) % 1, 75, 190, GOLD, 4, 150, 215, 11) for d in (0, .5)] if on else 0
def s25(F):
    w = F.w(25, 'hid') - .05; F.bg('dark', 480, 900, 1.6 + .1 * F.p); a = F.im.copy(); F.bg('peek', 480, 900, 1.6 + .1 * F.p); q = ease((w - .12) / .5) * (1 - .0); X = F.xy(446, 0)[0]; d = np.abs(F.A.gx - X); m = np.clip((q * 330 - d) / 30, 0, 1)[..., None] * (w > .12); F.im = a * (1 - m) + F.im * m
    for b in (F.w(25, 'cupboard') + .15, F.w(25, 'cupboard') + .36):
        if 0 <= b < .12: F.stroke([(460, 362 + OFF), (492, 356 + OFF), (522, 370 + OFF)], (70, 120, 190), 44); F.stroke([(450, 378 + OFF), (486, 386 + OFF), (522, 376 + OFF)], (26, 36, 56), 6)
def foreground(F, ex, ey, dx=0., r=0., bl=False, lean=0., mous=0.): wall(F, 620, 1.45 + .05 * F.p); face(F, 540 + dx, 1830 + lean, .92, 'face', (ex, ey), r, pose=dict(mous=(mous, 0, 0), brows=(0, 0, -6))); F.put('ledge', 540, 1985, 1.62, screen=True); F.shadow(545, 1716, 190, 22, .45, True); F.put('samosa', 545, 1726, 1.75, screen=True); steam(F, 545, 1375, 1.25, .6, True)
def s26(F): w = F.w(26, 'samosa') - .1; q = ease(w / .35); foreground(F, 0, 15 * q, lean=22 * q, mous=3 * SI(F.t * 17) * (w > .5))
def s27(F): q = ease((F.w(27, 'left') + .25) / .14); foreground(F, -19 * q, 15 * (1 - q), -34 * q, -4 * q, lean=22)
def s28(F): q = ease((F.w(28, 'right') + .28) / .16); foreground(F, lerp(-19, 19, q), 0, lerp(-34, 34, q), lerp(-4, 4, q), lean=22)
def s29(F): w = F.w(29, 'bowl') - .02; d = inn(w / .16); h = w - .16; F.bg('bowl', 1560, 1085, 1.52 + .05 * F.p, shake=5 * pulse(h, .08) * (h > 0)); F.put('samosa', 1516, 1342, .46) if h < 0 else 0; h < 0 and steam(F, 1516, 1250, .5, .5); x, y = home(F, 'unclebowl'); F.put('unclebowl', x, y + lerp(-64 - 10 * ease(F.s / .6), 46, d), 1, pose=dict(head=(2, 0, 0)), sy=1 - .03 * pulse(h, .1) * (h > 0), blink=blink(h, .3)); F.marks(1516, 1330, h / .4, 80, 140, GOLD, 7, 190, 350, 8)
def s30(F): F.bg('bowl', 1555, 1015, 2.0 + .08 * F.p); x, y = home(F, 'unclebowl'); p = SI(F.s * 7) * (.2 < F.s < 1.3); F.put('unclebowl', x, y + 46 - 3 * abs(p), 1, pose=dict(head=(4 * ease((F.w(30, 'me') + .3) / .3), 0, 0), mous=(3 * ease((F.w(30, 'me') + .2) / .3), 0, 0)), blink=blink(F.s, .7, 1.5)); steam(F, 1575, 1300, .55, .3 + .1 * p)
def floor2(F, ub=(), bb=(), uh=0., bh=0., um=0., bx=0., br=0., kick=0.):
    x, y = home(F, 'feet'); F.put('feet', x, y, pose=dict(f1=(8 * SI(F.t * 3) + kick * 24 * SI(F.t * 19), 0, 0), f2=(7 * SI(F.t * 2.6 + 1) - kick * 24 * SI(F.t * 19), 0, 0))); at_home(F, 'unclefloor', shade=.35, pose=dict(head=(uh, 0, 0), mous=(um, 0, 0)), blink=blink(F.s, *ub), sy=1 + .004 * SI(F.t * 2.4)); at_home(F, 'boyfloor', bx, 0, r=br, shade=.35, pose=dict(head=(bh, 0, 0)), blink=blink(F.s, *bb))
def s31(F): F.bg('seat', 1700, 1040, 1.62 + .05 * F.p); floor2(F, (.9,), (.5, 1.7), 0, -5 * ease(F.s / .4))
def s32(F): F.bg('seat', 1490, 1000, 1.26 + .03 * F.p); floor2(F, (.7,), (.3,), 4 * ease(F.s / .4), -7)
def s33(F): F.bg('seat', 1370, 915, 1.5 + .08 * F.p); floor2(F, (.5, 2.2), (1.2,), 2, -5, talk(F, 33, 4))
def s34(F): F.bg('seat', 1490, 1000, 1.26 + .09 * ease(F.p)); floor2(F, (.9,), (1.6,), 0, -5, talk(F, 34, 3))
def s35(F): w = F.w(35, 'cupboard'); F.bg('seat', 700, 1120, 1.75 + .1 * F.p); floor2(F, kick=1. if 0 < w < .7 else 0)
def s36(F): q = ease((F.w(36, 'cupboard') + .2) / .3); F.bg('seat', lerp(1490, 1240, q), 1000, 1.26); floor2(F, (1.9,), (.8, 2.2), -7 * q, -9 * q, talk(F, 36, 4), kick=1. if 1.9 < F.s < 2.5 else 0)
def s37(F): q = ease((F.s - .4) / 1.1); F.bg('seat', lerp(1490, 1440, ease(F.p)), 990, 1.27 + .07 * F.p); floor2(F, (.6, 2.2), (1.7,), 3 * q, -3 - 6 * q, 0, -92 * q, -8 * q)
def kite(F, by=0., tilt=0., **o): at_home(F, 'unclekite', fig='kiteman', shade=.35, pose=dict(head=(tilt, 0, 0)), sy=1 + .004 * SI(F.t * 2.5), **o)
def boy2(F, **o): F.put('boyfar', 1062, 1462, 1, shade=.35, **o)
def s38(F): w = F.w(38, 'plate') + .1; u = bounce(w / .36); F.bg('wall', 1165, 1010, 1.24 + .03 * F.p); kite(F, tilt=2 * SI(F.s * 2)); boy2(F, blink=blink(F.s, 1.0), pose=dict(head=(3 * ease(w / .3), 0, 0))); w > 0 and F.put('plate', 812, 1492 - 380 * (1 - u) * (w < .15), .95, shade=.3, sy=1 - .08 * pulse(w - .15, .1) * (w > .15))
def s39(F): F.bg('wall', 1440, 905, 1.48 + .06 * F.p); kite(F, tilt=-3 + 3 * SI(F.s * 3.4), blink=blink(F.s, .6)); boy2(F)
def s40(F):
    g = ease((F.w(40, 'hands') + .1) / .3); q = cl((F.w(40, 'hands')) / (F.f.at(40, 'end') - F.f.at(40, 'hands') + .1)); st = (math.floor(q * 5) + ease(cl((q * 5 % 1) * 1.7))) / 5; F.bg('wall', lerp(960, 900, ease(F.p)), 1180, 1.8); F.put('plate', 812, 1492, .95, shade=.3); x = lerp(1240, 812, st); hop = 12 * SI((q * 5 % 1) * PI) * (q < 1); F.put('longarm', x + 250, 1462 - hop, 1, -2 + 3 * SI(q * 31), shade=.25) if g > 0 else 0; boy2(F, pose=dict(head=(-4 * ease((q - .5) / .3), 0, 0)), blink=blink(F.s, 1.1, 2.3))
def s41(F): w = F.w(41, 'itself') - .05; up = ease(w / .5); F.bg('wall', 850, 1370, 2.6 + .15 * F.p); x, y = 812, 1492; q = ease((F.s + .1) / .55); u = 46 * up; F.put('plate', x, y, .95, shade=.3); F.put('longarm', lerp(880, 790, q) + 248, lerp(1462, 1428, q), 1, 2 * SI(F.s * 6) * (1 - q)); boy2(F)
def s42(F):
    w = F.w(42, 'opened') - .06; op = w > 0; d = pulse(w, .14) * op; wall(F, 620, 1.35, shake=8 * d); towers(F, 1); face(F, 540, 1965, .86, 'faceopen' if op else 'face', (16, 10), sy=1 + .05 * d); mx, my = mouth(540, 1965, .86); q = ease((w - .12) / .5); X, Y = lerp(1000, mx + 96, q), lerp(1780, my + 170, q); p = back(F.s / .3); X += 500 * (1 - p); F.put('samosa', X - 40, Y, 1.3, -18, screen=True); arm(F, X + 62, Y - 40, 2.0, 34)
    if op: [F.marks(mx + sg * 190, my + 6, w / .42, 24, 120, GOLD, 4, a0, a0 + 80, 10, True) for sg, a0 in ((-1, 140), (1, -40))]
def chew(F, n, t, on=1., sh=0., x=520, k=1.02, **o): c = SI(t * 15) * on; F.put(n, x, 1960, k, .8 * c, screen=True, pose=dict(mous=(5 * c, 0, -6 * abs(c)), cheekL=(0, -13 * c, 0), cheekR=(0, 13 * c, 0), chin=(0, 0, 12 * abs(c)), hand=(2 * SI(t * 5) * on, 0, 0)), **o)
def s43(F): t = F.s; wall(F, 620, 1.5 + .2 * pulse(t, .1), shake=26 * pulse(t, .16)); F.im *= np.float32([.62, .78, 1.0]); chew(F, 'bighead', t + .1, 1, x=520, k=1.02 + .16 * pulse(t, .09)); [crumbs(F, 440, 1420, t - d, 22, 900, 5 + i, size=20, up=1.) for i, d in enumerate((0., .2, .45))]; F.marks(440, 1330, t / .4, 430, 700, (60, 210, 255), 14, 0, 360, 15, True)
def s44(F): w = F.w(44, 'won') + .1; u = back(w / .3); wall(F, 620, 1.5); F.put('boyup', 520, 1905 - 40 * abs(SI(F.s * 8)), 2.35, 3 * SI(F.s * 8), screen=True, pose=dict(arm=(6 * SI(F.s * 16), 0, 0)), sy=.95 + .05 * u); F.marks(345, 900, w / .5, 130, 260, GOLD, 10, 0, 360, 11, True)
def s45(F): w = F.w(45, 'worst') + .05; q = ease(w / .25); wall(F, 560, 1.45 + .08 * q, shake=6 * pulse(w, .2) * (w > 0)); F.im *= np.float32([1 - .25 * q, 1 - .14 * q, 1]); F.put('boyhands', 540 + 5 * SI(F.t * 33) * q, 1890, 3.0 + .25 * q, 1.5 * SI(F.s * 3), screen=True, pose=dict(head=(3 * SI(F.s * 5), 0, 0)))
def s46(F): w = F.w(46, 'gate') + .08; j = pulse(w, .15) * (w > 0); F.bg('kitchen', 1690, 1200, 1.95 + .12 * ease(w / .2)); at_home(F, 'boypoint', -50 - 10 * j, 0, r=-3 * j, shade=.3, pose=dict(arm=(5 * SI(w * 22) * j, -10 * j, 0), head=(-4, 0, 0)), blink=blink(F.s, .45, 1.2)); x, y = home(F, 'boypoint'); F.marks(x - 190, y - 222, w / .4, 20, 80, GOLD, 5, 130, 230, 8)
def s47(F): w = F.w(47, 'stopped') + .1; go = w < 0; wall(F, 620, 1.5); F.im *= np.float32([.72, .84, 1.0]); chew(F, 'bighead' if go else 'bigstop', F.s, 1. if go else 0., sx=1 + .02 * pulse(w, .1) * (not go), sy=1 - .03 * pulse(w, .1) * (not go)); not go and crumbs(F, 440, 1420, w - .5, 2, 60, 9, size=18)
def s48(F): w = F.w(48, 'forgot'); F.bg('kitchen', 1500, 1180, 2.1 + .12 * F.p); at_home(F, 'uncledroop', shade=.35, pose=dict(head=(4 * ease(w / .4) + 2 * SI(F.s * 2.4), 0, 5 * ease(w / .4)), mL=(9 * SI(F.s * 3.3), 0, 0), mR=(9 * SI(F.s * 3.3 + .5), 0, 0)))
def front(F): F.over('board', 0, 750 + OFF, 2048, 1552)
def s49(F): F.bg('board', 870, 1065, 1.72 + .08 * F.p); at_home(F, 'granny', pose=dict(head=(3 * SI(F.s * 2.6) + 3 * pulse(F.w(49, 'finish'), .3) * (F.w(49, 'finish') > 0), 0, 0)), blink=blink(F.s, .9, 2.1))
CR = [(40, 60, 214), (36, 132, 240), (60, 204, 250), (84, 160, 88), (190, 128, 48), (140, 64, 128), (70, 96, 150)]
def rim():
    """the line a child draws around a page: three crayons, one after the other"""
    R = []
    for ins, am, seed in ((46, 0, 1), (72, 8, 2), (97, 0, 3)):
        x0, y0, x1, y1 = ins, ins + 70, 1080 - ins, 1920 - ins - 70; c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]; P = []; r = np.random.default_rng(seed); ph = 0
        for a, b in zip(c, c[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L / 9); nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
            for i in range(n): w = am * SI(ph) + 1.6 * SI(ph * .13 + seed) + r.normal(0, .35); ph += .33; P.append((a[0] + (b[0] - a[0]) * i / n + nx * w, a[1] + (b[1] - a[1]) * i / n + ny * w))
        R.append(P + [P[0]])
    return R
RIM = rim()
def frame(F, a, d):
    for i, (P, col) in enumerate(zip(RIM, ((84, 160, 88), (50, 150, 226), (190, 128, 48)))): n = int(len(P) * cl((F.t - a - i * d) / (d * 1.02))); n > 2 and F.stroke(P[:n], col, (15, 11, 9)[i], .9, True)
def words(F): F.bg('paper', lerp(740, 760, F.p), 1000, 1.0 + .03 * F.p); a = F.f.at(50) + .1; frame(F, a, (F.f.at(53) - a) / 3)
def words2(F): F.bg('paper', lerp(740, 760, F.p), 1000, 1.0 + .03 * F.p); frame(F, F.t - F.s - 9, 1)
def s55(F): F.bg('board', 1390, 1010, 1.42 + .05 * F.p); at_home(F, 'uncletab', pose=dict(head=(-3, 0, 0)), blink=blink(F.s, .8)); at_home(F, 'boytab', pose=dict(head=(-5 * ease(F.s / .5), 0, 0)), blink=blink(F.s, .4)); at_home(F, 'bitten')
def s56(F): w = F.w(56, 'my') + .05; j = pulse(w, .15) * (w > 0); F.bg('board', 1400, 1040, 1.46 + .14 * ease(w / .2), shake=5 * j); q = ease(w / .25); at_home(F, 'uncletab', pose=dict(head=(-4 - 3 * q, 0, 0)), blink=blink(F.s, 1.1)); at_home(F, 'boytab', -14 * q, -18 * j, pose=dict(head=(-6 * q + 3 * SI(F.t * 18) * (0 < w < .9), 0, 0))); at_home(F, 'bitten', 10 * SI(w * 25) * j, 0); F.marks(1400, 1120, w / .4, 140, 210, GOLD, 6, 190, 330, 9)
def s57(F): F.bg('board', 880, 1060, 1.9 + .1 * F.p); at_home(F, 'granny', pose=dict(head=(-5 + 4 * SI(F.s * 2.4), 0, 0)), blink=blink(F.s, .5))
def s57b(F): q = ease((F.s - .45) / .9); F.bg('board', 1400, 1040, 1.6); at_home(F, 'boytab', 0, 190 * q, pose=dict(head=(5 * SI(F.s * 3), 0, 0)), blink=blink(F.s, .12, .36, 1.1)); front(F); at_home(F, 'uncletab', pose=dict(head=(-6, 0, 0)), blink=blink(F.s, .6)); at_home(F, 'bitten', 0, 0)
def s58(F): q = ease(F.p); F.bg('sunset', lerp(500, 690, q), lerp(1000, 1130, q), lerp(1.25, 1.55, q)); F.glow(812, 486 + OFF, 260, .16 + .03 * SI(F.t * 3), (60, 120, 255))
def s59(F): w = F.w(59, 'date') + .2; u = back(w / .35); F.bg('blue', 1560, 1130, 1.62 + .05 * F.p); F.put('boydate', 1545, 1546, 1.06, 2 * SI(F.s * 3), pose=dict(arm=(14 * (1 - u) + 3 * SI(F.s * 6), 0, 0)), shade=.35); F.marks(1625, 1010, (w - .1) / .5, 40, 90, (70, 200, 250), 8)
def s60(F): w = F.w(60, 'attacked') + .05; q = cl(w / .45); F.bg('blue', 1560, lerp(1130, 1040, ease(w / .3)), 1.68); y = 170 * SI(q * PI * .75) if w > 0 else -10 * ease(F.s / .2); F.put('boydate', 1545, 1546 - max(0, y), 1.06, 5 * q, sy=1 + .07 * q if w > 0 else .93, pose=dict(arm=(-7 * q, 0, -10 * q)), shade=.3); w > 0 and F.marks(1545, 1540, w / .4, 70, 150, CREAM, 7, 190, 350, 9)
def s61(F): w = F.w(61, 'opened') + .05; q = back(w / .3, 1.3); L = SI(F.t * 15) * (w > .1); F.bg('blue', 1615, 1020, 1.34 + .04 * F.p); x, y = home(F, 'unclelaugh'); F.put('unclelaugh', x + 420 * (1 - back((F.s + .1) / .45, 1.1)), y, 1, 1.0 * L, shade=.35, pose=dict(head=(4 * L - 3, 0, 4 * L))); at_home(F, 'boydate', 0, 0, r=2 * SI(F.s * 5), shade=.35, pose=dict(arm=(4 * SI(F.s * 7), 0, 0))); F.marks(1535, 438 + OFF, w / .45, 90, 170, (70, 200, 250), 9, 120, 300, 9)
FEAST = (('turkey', 1230, 1420, .8), ('soup', 1560, 1440, .62), ('cake', 1330, 1470, .8), ('bread', 1680, 1400, .6), ('oranges', 1480, 1490, .7), ('dates', 1190, 1490, .75), ('plate', 1640, 1480, .8))
NIGHT = (.55, .68, .86)
def man(F, dx=0., r=0., head=0., fork=0., **o): at_home(F, 'unclenight', dx, 0, r=r, pose=dict(head=(head, 0, 0), fork=(fork, 0, 0)), **o)
def s62(F):
    a, b = F.f.at(62, 'ate') + .05, F.f.at(62, 'only') + .2; F.bg('night', lerp(1500, 1530, F.p), 1040, 1.27 + .03 * F.p); F.glow(1418, 705 + OFF, 330, .1 + .03 * noise(F.t * 6)); c = SI(F.t * 19) * (a < F.t < b + .2); man(F, 0, 0, 3 * c, 9 * c); hx, hy = 1655, 625 + OFF
    for i, (n, x, y, k) in enumerate(FEAST):
        t = F.t - lerp(a, b, i / (len(FEAST) - 1)); q = inn(t / .22)
        if q < 1: F.put(n, lerp(x, hx, q), lerp(y, hy, q) - 120 * SI(q * PI), k * (1 - .8 * q), 160 * q, mul=NIGHT, shade=.3 if q == 0 else 0)
        elif t < .7: X, Y = F.xy(hx, hy); crumbs(F, X, Y, t - .2, 5, 260, 20 + i, size=9)
def s63(F): q = ease((F.w(63, 'looked') + .1) / .5); F.bg('night', lerp(1570, 1520, q), 1215, 1.75 + .15 * ease(F.p)); F.glow(1418, 705 + OFF, 300, .14 + .04 * noise(F.t * 6)); man(F, -34 * q, -3 * q, -5 * q, 5 * SI(F.s * 5) * (F.p > .5))
def s64(F): w = F.s; F.bg('night', 560, 1130, 1.27 + .2 * ease(w / .12), shake=11 * pulse(w, .25)); at_home(F, 'family', 0, 4, sy=1 + .05 * back(w / .14), sx=1 + .02 * back(w / .14)); [F.marks(x, 330 + OFF, (w - .03) / .5, 95, 190, (70, 200, 250), 5, 200, 340, 9) for x in (270, 480, 680, 880)]
def s64b(F): w = F.s; F.bg('night', 1380, 1130, 1.33, shake=7 * pulse(w, .2)); F.glow(1418, 705 + OFF, 300, .12 + .04 * noise(F.t * 6)); man(F, 26 * ease(w / .2), 3 * ease(w / .2), 4, -6 * ease(w / .2)); at_home(F, 'boynight', 30 * back(w / .2) - 30, 0, pose=dict(arm=(5 * SI(w * 20), 0, 0), head=(3 * SI(w * 12), 0, 0)))
def s65(F): F.bg('paper', 750, 1000, 1.0); w = F.w(65, 'made') + .05; q = cl((w - .1) / .5); u = back(F.s / .35); F.put('family34', 540, 1480 + 120 * (1 - u), .9, 1 * SI(F.s * 2), screen=True, sx=max(.02, 1 - inn(q)), shade=.25) if q < 1 else 0; frame(F, F.t - F.s - 9, 1)
def s67(F):
    F.bg('end', 1000, 1375, .81 + .012 * F.p); at_home(F, 'boysweater', pose=dict(head=(2.5 * SI(F.s * 1.7), 0, 0)), blink=blink(F.s % 2.3, .9), shade=.2); at_home(F, 'babydate', r=2 * SI(F.s * 3), pose=dict(arm=(7 * SI(F.s * 6.5), 0, 0), head=(4 * SI(F.s * 3), 0, 0)), blink=blink(F.s % 1.9, 1.2), shade=.2); a = ease((F.t - (F.f.end - 3.2)) / .6)
    if a > 0:
        if '_logo' not in F.A.S:
            g = cv2.imread(f'{HERE}/../noor-tales/logo.png', -1).astype(np.float32); al = g[:, :, 3:] / 255; gold = (g[:, :, 2] > 170) & (g[:, :, 0] < 120); c = np.where(gold[..., None], np.float32([20, 130, 205]), np.float32([20, 57, 53])); g = np.dstack([c * al, al]); F.A.S['_logo'] = cv2.resize(g, (600, int(600 * g.shape[0] / g.shape[1])), interpolation=cv2.INTER_AREA); L = Image.new('L', (700, 100)); ImageDraw.Draw(L).text((350, 50), 'noorcodex.com', 255, font=font(FONT, 58, 700), anchor='mm'); l = np.asarray(L, np.float32)[..., None] / 255; F.A.S['_site'] = np.dstack([np.float32([20, 57, 53]) * l, l])
        Words.over(F, F.A.S['_logo'], 540, 470, .94 + .06 * a, a); Words.over(F, F.A.S['_site'], 540, 670, 1, a)
SHOTS = [(1, s1), (2, s2), (3, s3), (4, s4), (5, s5), (6, s6), (7, s7), (8, s8), (9, s9), (12, s12), (13, s13), (14, s14), (15, s15), (16, s16), (17, s17), (18, s18), (19, s19), (20, s20), ((20, 'potato'), s20b), (21, s21), (22, s22), (23, s23), (24, s24), (25, s25), (26, s26), (27, s27), (28, s28), (29, s29), (30, s30), (31, s31), (32, s32), (33, s33), (34, s34), (35, s35), (36, s36), (37, s37), (38, s38), (39, s39), (40, s40), (41, s41), (42, s42), (43, s43), (44, s44), (45, s45), (46, s46), (47, s47), (48, s48), (49, s49), (50, words), (55, s55), (56, s56), (57, s57), ((57, 'you'), s57b), (58, s58), (59, s59), (60, s60), (61, s61), (62, s62), (63, s63), (64, s64), ((64, 'everybody'), s64b), (65, s65), (66, words2), (67, s67)]
