"""My Mother Is a Burglar. The family is invented; the saying of the Prophet is Sahih al-Bukhari 1423. Lines are numbered as in burglar.txt (from 1)."""
BOOK = 'mother'
LINES = {'bg-01': 3, 'bg-02': 4, 'bg-03': 4, 'bg-04': 5, 'bg-05': 3, 'bg-06': 6, 'bg-07': 4, 'bg-08': 3, 'bg-09': 1, 'bg-10': 3, 'bg-11': 4, 'bg-12': 5, 'bg-13': 5, 'bg-14': 2, 'bg-15': 1, 'bg-16': 3, 'bg-17': 3, 'bg-18': 3}
V1, V2 = 'fb1', 'fb1b'
TAKES = {'bg-01': V1, 'bg-02': V1, 'bg-03': V1, 'bg-04': V2, 'bg-05': V1, 'bg-06': V2, 'bg-07': V1, 'bg-08': V2, 'bg-09': V1, 'bg-10': V2, 'bg-11': V1, 'bg-12': V1, 'bg-13': V2, 'bg-14': V1, 'bg-15': V1, 'bg-16': V1, 'bg-17': V1, 'bg-18': V1}
HEAD, TAIL, GAP = .25, 4.6, .3
PAUSE = {1: .35, 3: .45, 5: .35, 6: .35, 7: .55, 9: .5, 10: .6, 11: 1.0, 13: .1, 14: .1, 15: .45, 16: 1.0, 17: .35, 18: .5, 19: .55, 23: .75, 24: 1.15, 25: .7, 27: .5, 28: .45, 29: .75, 30: 1.0, 32: .9, 33: .5, 36: 1.0, 37: .5, 38: .4, 39: .4, 40: .8, 41: .85, 42: .6, 43: .5, 44: .45, 45: .8, 48: .4, 49: .35, 50: .9, 51: .45, 52: .9, 53: .7, 54: .12, 55: .12, 56: .8, 57: .1, 58: .1, 59: .9, 60: .4, 61: .45}
# ---- pictures
from crayon import *
OFF = {'hall': 284, 'town': 284, 'pot': 284, 'rooms': 284, 'stairs': 284, 'street': 284, 'blue': 284, 'doors': 270, 'tree': 284, 'arrest': 276, 'wall': 284, 'counter': 296, 'table': 296, 'rainstep': 296, 'rainstreet': 296, 'mosque': 296, 'town24': 284}
INKS = {0: 'night', 3: 'grey', 4: 'day', 5: 'day', 6: 'day', 7: 'day', 8: 'day', 9: 'day', 10: 'grey', 11: 'grey', 36: 'day', 37: 'grey', 38: 'day', 39: 'day', 40: 'day', 51: 'day', 52: 'day', 53: 'day', 54: 'day', 55: 'day', 56: 'day', 57: 'day', 58: 'day', 59: 'day'}
TOP = {54: dict(top=470, size=100, wide=800), 55: dict(top=470, size=100, wide=800), 56: dict(top=470, size=92, wide=800), 50: dict(size=82, top=205), 23: dict(size=80), 32: dict(size=76), 35: dict(size=80, top=196), 37: dict(size=78, top=184), 41: dict(size=82, wide=700), 44: dict(size=78), 51: dict(size=86, wide=480, cx=800), 61: dict(size=100), 62: dict(size=120)}
CHALK = (128, 172, 212); GOLD = (72, 200, 250); CREAM = (214, 240, 255); SI = math.sin; PI = math.pi
def home(F, n, pl):
    c = F.A.J[n]; return c['x'] + c['w'] / 2, c['y'] + c['h'] + OFF[pl]
def tip(t, per=.42, h=11, tilt=2.2, sack=3.5):
    """walking on tiptoe: (rise, lean, joints)"""
    q = t / per * PI; u = SI(q); return -abs(u) * h, tilt * u, dict(legL=(0, 0, -max(0, u) * h * .9), legR=(0, 0, -max(0, -u) * h * .9), sack=sack * SI(q - .8), head=-1.6 * u, shoes=7 * SI(q - 1.1), scarf=5 * SI(q - .6))
def blink(t, *at): return any(0 <= t - a < .13 for a in at)
def contour(F, n):
    k = '_c' + n
    if k not in F.A.S:
        a = F.A.fig(n)[0][:, :, 3]; a = (cv2.GaussianBlur(a, (0, 0), 2.5) > .5).astype(np.uint8); c = max(cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[::6, 0]; F.A.S[k] = (c, a.shape)
    return F.A.S[k]
def outline(F, n, x, y, k, p, col=CHALK, th=7):
    """the chalk line that stays where a thing was"""
    if p <= 0: return
    c, (h, w) = contour(F, n); q = [(x + (a - w / 2) * k, y + (b - h) * k) for a, b in c] ; q.append(q[0]); m = max(2, int(len(q) * cl(p))); F.stroke(q[:m], col, th)
def gone(F, n, x, y, k, t, r=0.):
    """a thing that is there until t = 0, then pops away and leaves its chalk line"""
    outline(F, n, x, y, k, t / .35)
    if t < 0: F.put(n, x, y, k, r)
    elif t < .2: u = t / .2; F.put(n, x, y - 30 * u, k * (1 - inn(u)), r + 20 * u, sx=1 + .2 * u, sy=1 - .2 * u)
    h = F.A.fig(n)[0].shape[0] * k; F.marks(x, y - h * .5, t / .4, h * .35, h * .75, GOLD, 9)
def town(F, cx=1250, k=1.5, cy=700, **o): F.bg('town', cx, cy, k, **o)
def s1(F):
    t = F.s; town(F, lerp(1210, 1260, F.p), 1.5 + .05 * F.p); stop = F.t - F.w(1, 'burglar'); w = cl((F.t - stop - .1) / .25); y, r, p = tip(t + .2, .36, 27, 4.4, 8); z = 1 - ease(w); p = {a: tuple(v * z for v in b) if isinstance(b, tuple) else b * z for a, b in p.items()}; p['head'] = p['head'] - 5 * ease(w); p['hand'] = (4 * ease(w) * SI(t * 9) * .4, 0, -6 * ease(w))
    F.put('momhush', keys(F.t, (0, 1090), (stop + .25, 1262)), 1164 + y * z, .83, r * z, pose=p, blink=blink(F.t, stop + .55), shade=.45)
def s2(F):
    t = F.s; F.bg('pot', 905, 800, 1.95 + .06 * F.p); x, y = home(F, 'boypot', 'pot'); u = back(t / .35); F.put('boypot', x + 46 * (1 - u) * -1 + 3, y, 1, -6 * (1 - u) + 1.5 * noise(t * 2), pose=dict(head=(3.5 * SI(t * 2.4), 0, 0)), blink=blink(t, .5, 1.15)); F.put('pot', *home(F, 'pot', 'pot'))
def s3(F):
    on = F.w(3, 'proof') > -.05; w = F.w(3, 'proof') + .05; F.bg('rooms', 1590, 800, 1.5 + .05 * F.p); lit = 0 if not on else (1 if w > .22 else [1, .35, .9][int(w / .08) % 3]); swing = 3 * SI(F.s * 2)
    for n, po in (('babytable', dict(head=3 * SI(F.s * 2.2), arm=5 * SI(F.s * 3))), ('boyscowl', dict(head=-3 - 2 * SI(F.s * 1.7)))): x, y = home(F, n, 'rooms'); F.put(n, x, y, pose=po, blink=blink(F.s, .9))
    F.im *= (.16 + .84 * lit) * np.float32([1 + .25 * (1 - lit), 1, 1 - .15 * (1 - lit)]); lit and F.glow(1555, 470, 330, .25 + .1 * SI(F.s * 9))
def things(F, cam):
    F.bg('rooms', *cam); gone(F, 'red', 438, 778 + 284, 1.3, F.w(5, 'blanket') - .32); x, y = home(F, 'coat', 'rooms'); gone(F, 'coatblue', x, y, 1, F.w(6, 'coat') - .3); gone(F, 'bag', 500, 522 + 284, 1.0, F.w(7, 'rice') - .3)
def s4(F): things(F, (lerp(440, 480, F.p), 800, 1.5 + .04 * F.p))
def s5(F): things(F, (455, 824, 2.45 + .1 * F.p))
def s6(F): things(F, (275, 640, 2.35 + .1 * F.p))
def s7(F): things(F, (520, 640, 2.35 + .1 * F.p))
SPOT = [(150 + 195 * (i % 5), 800 + 240 * (i // 5)) for i in range(20)]  # twenty places on the paper
def s8(F):
    F.bg('paper', 750, 1000, 1.0); a = F.f.at(8) + .3; b = F.f.at(8, 'end') + .05
    for i in range(20):
        x, y = SPOT[i]; t = F.t - lerp(a, b, i / 19); 
        if t > 0: u = bounce(t / .42); yy = y + 62 + (1 - u) * (1900 - y) * (1 if t < .17 else .18); q = cl(1 - abs(t - .2) / .1); F.put('ring', x, yy, 1.5, 9 * SI(i * 3.3), sx=1 + .12 * q, sy=1 - .15 * q, screen=True, shade=.25 if t > .2 else 0)
def s9(F):
    F.bg('paper', 750, 1000, 1.0); a = F.f.at(9, 'there') - .35; order = [3, 16, 9, 0, 12, 19, 6, 14, 1, 10]
    for i in range(20):
        x, y = SPOT[i]; r = 9 * SI(i * 3.3)
        if i in order:
            t = F.t - (a + order.index(i) * .075); X, Y = x / 1.0 + 750 - 540, (y + 62) + 1000 - 960; outline(F, 'ring', X, Y, 1.5, t / .25, th=6)
            if t > .16: continue
            u = cl(t / .16); F.put('ring', x, y + 62 - 40 * u, 1.5 * (1 - inn(u)), r + 40 * u, screen=True, shade=.25 * (1 - u))
        else: w = 1 + .05 * max(0, SI((F.t - a) * 14 + i)) * pulse(F.w(9, 'ten'), .3) ; F.put('ring', x, y + 62, 1.5 * w, r, screen=True, shade=.25)
def table(F, lean=0., hb=0., eye=()):
    x, y = home(F, 'babytable', 'rooms'); F.put('babytable', x, y, pose=dict(head=hb, arm=4 * SI(F.s * 2.6)), blink=blink(F.s, *eye)); x, y = home(F, 'boyscowl', 'rooms'); F.put('boyscowl', x - 34 * lean, y, 1, -7 * lean, pose=dict(head=-6 * lean - 2 * SI(F.s * 5) * lean))
def s10(F): F.bg('rooms', 1640, 890, 2.3 + .08 * F.p); table(F, back(F.w(10, 'questioned') / .35 + .2), 2 * SI(F.s * 2)); F.glow(1555, 470, 300, .18 + .08 * SI(F.s * 8))
def s11(F):
    e = F.f.at(11, 'end') - F.t + F.s; F.bg('rooms', 1510, 790, 3.5 + .25 * F.p); table(F, .6, 4 * ease((F.s - e) / .3) * (1 if F.s < e + .7 else .4), (e + .2, e + .62)); F.glow(1555, 470, 300, .12)
def s12(F): F.bg('stairs', lerp(300, 312, F.p), lerp(497, 505, ease(F.p)), lerp(1.95, 2.1, ease(F.p)))
def stair(F, x=0, y=0, t=0, still=0.):
    X, Y = home(F, 'momstairs', 'stairs'); u, r, p = tip(t, .5, 12, 1.8, 4); p['shoes'] = 11 * SI(t * 5.2); F.put('momstairs', X + x, Y + y + u, 1, r, pose=p, blink=blink(t % 2.6, 1.4), shade=.3)
def s13(F): F.bg('stairs', 1715, 760, 1.66 + .05 * F.p); stair(F, lerp(62, -30, F.p), lerp(-44, 22, F.p), F.s)
def s14(F): F.bg('stairs', 1500, 1004, 3.6 + .12 * F.p); stair(F, lerp(-6, -22, F.p), lerp(6, 14, F.p), F.s)
def s15(F):
    F.bg('stairs', 1745, 695, 2.0 + .06 * F.p); stair(F, -24, 16, F.s * .5); w = F.w(15, 'me') + .12; outline(F, 'boycreep', 1828, 905 + 16, 1.28, w / .5, CREAM, 9)
def s16(F):
    k = F.w(16, 'followed') - .05; F.bg('hall', lerp(640, 800, ease(k / .6)), 800, 1.62, shake=9 * pulse(k - .62, .12)); x, y = home(F, 'boyfall', 'hall'); q = cl(k / .62)
    if k < 0: u, r, p = tip(F.s, .3, 12, 4); F.put('boycreep', 372 + 30 * F.s, 742 + u, .98, r, pose=dict(legL=p['legL'], legR=p['legR'], armL=8 * SI(F.s * 9), armR=-8 * SI(F.s * 9)))
    elif q < 1: F.put('boyfall', lerp(430, x, q), lerp(770, y, q * q) - 60 * SI(q * PI * 2) ** 2, .95, -430 + 430 * q, anchor=(.5, .5)) if q < .93 else F.put('boyfall', x, y, 1, 0, sx=1.1, sy=.86)
    else: d = k - .62; F.put('boyfall', x, y, 1, 0, sx=1 + .09 * pulse(d, .12), sy=1 - .13 * pulse(d, .12), shade=.3); F.marks(x, y - 90, d / .45, 190, 330, CREAM, 9, 190, 350, 9); [F.stroke([(950 + 46 * math.cos(a + d * 5), 690 + 284 - 130 + 13 * SI(a + d * 5)), (950 + 46 * math.cos(a + d * 5) + 9, 690 + 284 - 130 + 13 * SI(a + d * 5) - 9)], GOLD, 9) for a in (0, 2.1, 4.2)] if d > .25 else 0
def street(F, cam): F.bg('street', *cam); F.glow(762, 455 + 284, 300, .16 + .05 * noise(F.t * 6))
def s17(F):
    street(F, (1500, 860, 1.72 + .05 * F.p)); a = F.w(17, 'looked') + .25; u, r, p = tip(F.s, .4, 9); z = 1 - ease(a / .2 + .5); jump = pulse(a, .16); x, y = home(F, 'momcreep', 'street'); F.put('momcreep', lerp(1235, 1310, ease(F.s / .8)), y + u * z - 26 * jump, 1, r * z - 5 * ease(a / .2), pose=dict(head=6 * ease(a / .2), sack=p['sack'] * z), blink=blink(a, .5), shade=.45); b = ease((a + .55) / .5); hop = abs(SI(F.s * 9)) * 14
    F.put('dogrun', lerp(1960, 1712, b), 1262 - hop, 1.25, -14 - 4 * SI(F.s * 9), flip=-1, pose=dict(head=6 * SI(F.s * 12)), shade=.4); a > 0 and [F.marks(1560, 1075, ((a + d) % .5) / .5, 18, 52, CREAM, 3, 150, 250, 7) for d in (0,)]
def s18(F):
    g = F.w(18, 'bone') - .38; q = cl(g / .45); street(F, (1510, 860, 1.8 + .05 * F.p)); x, y = home(F, 'momcreep', 'street'); F.put('momcreep', 1318, y, 1, 3 * SI(cl(g / .25 + .3) * PI), pose=dict(head=3 * SI(F.s * 3)), shade=.45)
    if q < 1:
        F.put('dogrun', 1712, 1262 - 6 * abs(SI(F.s * 8)), 1.25, -14, flip=-1, pose=dict(head=(-16 * q if g > 0 else 0)), shade=.4)
        if g > 0: F.put('bonefree', lerp(1395, 1640, q), lerp(1010, 1075, q) - 190 * SI(q * PI), 1.25, 640 * q, anchor=(.5, .5))
    else: d = g - .45; F.put('dog', 1712, 1262, 1.3, flip=-1, sx=1 + .1 * pulse(d, .1), sy=1 - .12 * pulse(d, .1), pose=dict(tail=(22 * SI(d * 20), 0, 0), head=3 * SI(d * 5)), shade=.45); F.marks(1650, 1080, d / .35, 70, 120, GOLD, 8)
def s19(F): street(F, (1690, 1130, 3.3 + .2 * F.p)); F.put('dog', 1712, 1262, 1.3, flip=-1, pose=dict(tail=(20 * SI(F.s * 17), 0, 0), head=-7 * ease(F.w(19, 'bribe') / .2 + .5)), blink=blink(F.s, .35, 1.0), shade=.45)
def s20(F):
    F.bg('blue', lerp(520, 430, ease(F.p)), 820, 1.55 + .05 * F.p); st = F.w(20, 'blue'); z = 1 - ease(st / .3 + .6); u, r, p = tip(F.s, .36, 13); F.put('momgo1', lerp(800, 500, ease(F.s / max(.2, F.f.at(20, 'blue') - F.t + F.s + .1))), 1180 + u * z, 1.42, -r * z, flip=-1, pose={a: (b if isinstance(b, tuple) else b * z) for a, b in p.items()} if z > .02 else dict(head=-3), shade=.45)
def s21(F):
    F.bg('blue', 500, 820, 2.05 + .05 * F.p); R = F.w(22, 'right') + .18; L = F.w(21, 'left') + .2; f = -1 if R < .06 else 1
    if L < 0: f = 1
    q = min(abs(L), abs(R - .06)); s = cl(q / .07); F.put('momgo1', 500, 1180 - 8 * (1 - s), 1.42, 0, flip=f, sx=max(.08, s), pose=dict(head=5 * SI(F.s * 2), sack=5 * pulse(min(x for x in (L, R) if x > 0) if max(L, R) > 0 else 9, .25) * SI(F.s * 20)), blink=blink(F.s, 1.1), shade=.45)
def s23(F):
    d = F.w(23, 'down') + .06; hit = d > .09; F.bg('blue', 480, 850, 1.72 + .05 * F.p, shake=13 * pulse(d - .09, .1) if hit else 0); x, y = home(F, 'mombend', 'blue'); up = ease((F.w(23, 'put') + .1) / .4); dn = inn(d / .09); lift = (34 + 120 * up) * (1 - dn); F.put('mombend', x + 14, y, 1, 4 * (1 - dn) * up, pose=dict(arm=(24 * (1 - dn) * (.25 + .75 * up), 0, 0), head=(-5 + 9 * dn, 0, 0), sack=4 * SI(F.s * 3)), shade=.45)
    F.put('bag', 322, 842 + 284 - lift, .98, -4 * (1 - dn), sx=1 + .2 * pulse(d - .09, .1) * hit, sy=1 - .24 * pulse(d - .09, .1) * hit, shade=.35 if hit else 0); hit and F.marks(322, 1118, (d - .09) / .45, 95, 190, CREAM, 9, 180, 360, 9)
KNOCK = (.16, .52)
def s24(F):
    e = F.t - F.f.at(24, 'end'); k = [e - a for a in KNOCK]; h = sum(pulse(a, .07) for a in k); F.bg('blue', 330, 815, 1.95 + .05 * F.p, shake=7 * h); lean = max([cl(1 - abs(a) / .12) for a in k]); F.put('momgo1', 445 - 26 * lean, 1180, 1.24, -3 - 7 * lean, flip=-1, pose=dict(head=2), shade=.45); F.put('bag', 250, 842 + 284, .9, shade=.3)
    for a in k: F.marks(262, 860, a / .4, 26, 110, GOLD, 8, th=9)
def s25(F):
    t = F.s; q = F.w(25, 'ran') + .2; x = lerp(560, 2150, inn(cl((q + .15) / 1.5)) * .55 + cl((q + .15) / 1.5) * .45) if q > -.15 else 560; F.bg('blue', min(x + 80, 1640), 820, 1.5); u = abs(SI(t * 9.5)); F.put('momrun', x, 1185 - 46 * u, 1.05, 4 * SI(t * 9.5), pose=dict(arm=18 * SI(t * 19), scarf=(6 * SI(t * 14), 0, 8 * SI(t * 14)), legL=(16 * SI(t * 19), 0, 0), legR=(-14 * SI(t * 19), 0, 0), head=3 * SI(t * 9)), sx=1 + .05 * u, sy=1 - .04 * u, shade=.4 * (1 - .5 * u))
def door(F, x0, x1, n, w, flip=1, dy=0):
    q = ease(w / .5); u, r, p = tip(F.s, .3, 14); F.put(n, lerp(x0, x1, q), 880 + 270 + 46 + u, 1.12, r, flip=flip, pose=p, shade=.4)
def s26(F):
    w = F.w(26, 'ten') + .1; F.bg('doors', lerp(330, 380, F.p), 830, 1.9)
    for i in range(5): F.put('ring', 84 + 46 * i, 905 + 270 + 5 * (i % 2), .44, 11 * SI(i * 3), shade=.3)   # five on the plate of the painting and five before it: ten
    door(F, 172, 560 + 260 * ease((w - .5) / .6), 'momgo1', w); F.marks(170, 1090, (w - .25) / .5, 90, 150, GOLD, 9)

def s27(F): w = F.w(27, 'big') + .05; F.bg('doors', lerp(890, 940, F.p), 830, 1.9); door(F, 800, 1180 + 260 * ease((w - .5) / .6), 'momgo3', w, -1); F.marks(803, 1090, (w - .25) / .5, 110, 170, GOLD, 9)
def s28(F): F.bg('tree', 320, 860, 1.9 + .1 * F.p); x, y = home(F, 'boytree', 'tree'); F.put('boytree', x, y, pose=dict(head=(5 * SI(F.s * 4.2), 0, 2 * SI(F.s * 4.2))), blink=blink(F.s, .5, 1.5, 1.68), shade=.3)
def s29(F): F.bg('tree', 1430, 850, 1.72 + .12 * ease(F.p)); x, y = home(F, 'woman', 'tree'); F.glow(1440, 850, 300, .14 + .03 * noise(F.t * 4)); F.put('woman', x, y, 1, 1.4 * SI(F.s * 2.2), pose=dict(head=(5 * SI(F.s * 2.2), 0, 0)), sy=1 + .008 * SI(F.s * 4), shade=.35)
def torch(F, a):
    """the light of the torch, the painting's own, added"""
    if a <= 0: return
    if '_beam' not in F.A.S: F.A.S['_beam'] = F.A.rig['beam'](F.A)
    b = F.A.S['_beam']; k = F.c[2]; M = np.float32([[k, 0, W / 2 - F.c[0] * k], [0, k, H / 2 + (276 - F.c[1]) * k]]); F.im += cv2.warpAffine(b, M, (W, H)) * a
def s30(F):
    e = F.t - F.f.at(30, 'end'); bl = ease((F.w(30, 'blew') + .1) / .2); pf = cl(e / .1) * (1 - cl((e - .75) / .15)); F.bg('arrest', 430, 850, 1.85 + .08 * F.p, shake=5 * pf); torch(F, .9 * bl); x, y = home(F, 'boywhistle', 'arrest'); F.put('boywhistle', x, y, 1, -1.5 * pf, sx=1 + .05 * pf, sy=1 - .02 * bl + .05 * pf * (.6 + .4 * SI(F.t * 50)), pose=dict(head=(-7 * pf + 3 * bl, 0, 0), armL=(-10 * pf, 0, 0)), shade=.35)
    for d in (0, .25, .5): F.marks(418, 598 + 276, (e - d) / .3, 24, 105, CREAM, 6, -60, 60, 8)
def s31(F): w = F.w(31, 'arrest') + .05; F.bg('arrest', 400, 830, 2.35 + .2 * ease(w / .2 + .3), shake=8 * pulse(w, .15)); torch(F, .95 + .05 * SI(F.s * 30)); x, y = home(F, 'boywhistle', 'arrest'); F.put('boywhistle', x, y, 1, 3 * ease(w / .15 + .5), pose=dict(armL=(-14 * ease(w / .15 + .5), 0, -6), armR=(4 * SI(F.s * 14), 0, 0), head=(4 * ease(w / .15 + .5), 0, 0)), shade=.35)
def s32(F):
    c = F.w(32, 'wrong') + .04
    if c > 0:   # close on her feet: each shoe on the wrong side, the toes look at each other
        k = bounce(c / .3); z = 4.9 + .25 * F.p; F.bg('arrest', 1470, 1100, z, shake=9 * pulse(c, .08)); wg = 5 * SI(c * 13) * (c > .25); F.shadow(1470, 1150, 105, 14, .55); F.marks(1470, 1140, c / .4, 105, 165, CREAM, 9, 185, 355, 9)
        for sg in (-1, 1): F.put('flat', 1470 + sg * 47, 1102 - 40 * (1 - k), .72, -sg * -(34 + wg), flip=-sg, sy=.86, anchor=(.45, .08))
        F.put('momrice', 1470, 1118 - 40 * (1 - k), .72, 1.2 * SI(c * 9), sx=1.12); return
    t = F.w(32, 'jumped') + .12; dn = F.w(32, 'came') + .1; T1 = .42; hit = dn - .42; F.bg('arrest', lerp(1540, 1560, F.p), 820, 1.47, shake=12 * pulse(hit, .11) if hit > 0 else 0); torch(F, .55); x, y = home(F, 'momjump', 'arrest'); gy = 950 + 276
    if t < 0: yy, sy = gy, .8
    elif hit < 0: yy = lerp(gy, y + 48, out(t / T1)) + (8 * SI(t * 5) if t > T1 else 0) ; yy = lerp(yy, gy, inn(dn / .42)) if dn > 0 else yy; sy = 1 + .1 * pulse(t, .15)
    else: yy, sy = gy, 1 - .2 * pulse(hit, .13) * math.cos(hit * 22)
    fl = SI(F.s * 17) * (1 if 0 < t and hit < 0 else .25); F.put('momjump', x - 8, yy, .98, 3 * SI(F.s * 4) * (hit < 0), sy=sy, sx=2 - sy if sy < 1 else 1, pose=dict(armL=(12 * fl, 0, 0), armR=(-12 * fl, 0, 0), scarf=(14 * fl, 0, 0), legL=(10 * fl, 0, 0), legR=(-10 * fl, 0, 0)), shade=.45 * (1 if t < 0 or hit > 0 else .5))
    if t > 0:
        for n, vx, k, sp in (('sackfly', -250, 1, 200), ('shoe1', 112, 1.2, 420), ('shoe2', 210, 1.2, -380)):
            fall = hit + (.2 if n == 'shoe1' else .05 if n == 'shoe2' else .28); up = out(t / .5); Y = lerp(1100, {'sackfly': 640, 'shoe1': 652}.get(n, 600), up); X = x + vx * up
            if fall > 0: q = inn(fall / .28); Y = lerp(Y, gy - 10, q); F.marks(X, gy, (fall - .28) / .35, 30, 80, CREAM, 6, 190, 350, 7)
            F.put(n, X, Y, k, sp * min(t, 1.6 if fall < 0 else 1.6) , anchor=(.5, .5))
    if hit > 0: F.marks(x, gy, hit / .5, 180, 330, CREAM, 11, 185, 355, 10)
def wall(F, cam, mum=0., boy=0.): F.bg('wall', *cam); F.put('sacksit', *home(F, 'sacksit', 'wall'), shade=.3); x, y = home(F, 'pair', 'wall'); F.put('pair', x, y, pose=dict(mum=mum, boy=boy, legL=(9 * SI(F.t * 2.6), 0, 0), legR=(-9 * SI(F.t * 2.6 + .8), 0, 0)))
def s33(F): wall(F, (1480, 830, 1.5 + .05 * F.p), 0, -8 * ease(F.w(33, 'why') / .3 + .4))
def s34(F): a = ease(F.w(34, 'she', 0) / .4 + .2); wall(F, (1275, 812, 2.2 + .1 * F.p), 7 * a + 1.5 * SI(F.s * 3) * a, -8 - 3 * SI(F.s * 1.6))
def label(F):
    """the two words on the sack, set in type"""
    if '_ty' not in F.A.S:
        L = Image.new('L', (420, 300)); d = ImageDraw.Draw(L); f = font(FONT, 92, 900); d.text((210, 88), 'THANK', 255, font=f, anchor='mm'); d.text((210, 192), 'YOU', 255, font=f, anchor='mm'); l = np.asarray(L, np.float32) / 255; l = np.clip(l * (1 + .28 * F.A.grain[:300, :420]), 0, 1) * (l > .05); a = F.A.fig('sackfull')[0].copy(); h, w = a.shape[:2]; q = cv2.resize(l, (230, 164), interpolation=cv2.INTER_AREA); y, x = 168, 82; r = a[y:y + 164, x:x + 230]; z = q[..., None] * .96; r[:, :, :3] = r[:, :, :3] * (1 - z) + np.float32([196, 232, 255]) * z; F.A.S['thanks'] = (a, [], None, F.A.fig('sackfull')[3]); F.A.S['_ty'] = 1
def s35(F):
    label(F); town(F, lerp(1180, 1290, F.p), 1.5, 664); q = F.s / .62 * PI; u = abs(SI(q)); x = lerp(1130, 1330, F.p); sq = .05 * (1 - u); F.put('woman', x + 64, 1140 - 9 * u, 1.05, 17 + 2 * SI(q), sy=1 - sq, sx=1 + sq, pose=dict(head=-9 - 2 * SI(q)), shade=.5); F.put('thanks', x - 46, 945 - 9 * u + 78 * sq, 1.12, 8 + 2.5 * SI(q - .6), sy=1 - sq * .7, sx=1 + sq * .5)
def s36(F):
    label(F); hit = F.w(36, 'heavier') - .02; F.bg('paper', 750, 1000, 1.0, shake=11 * pulse(hit, .12) if hit > 0 else 0); an = lerp(-9, 10, back(hit / .16, 2.4)) if hit > 0 else -9; c, s = math.cos(math.radians(an)), SI(math.radians(an)); P = lambda d: (540 + d * c, 1430 + d * s)
    F.stroke([(490, 1600), (540, 1446), (592, 1600), (490, 1600)], (60, 96, 150), 26, 1, True); F.shadow(540, 1606, 420, 20, .25, True); F.stroke([P(-400), P(400)], (52, 104, 186), 34, 1, True); F.stroke([P(-396), P(396)], (80, 140, 220), 12, .7, True)
    fl = cl(hit / 1.1) if hit > 0 else 0; x, y = P(-290); F.put('bag', x - 40 * fl, y - 14 - (900 * 4 * fl * (1 - fl) * .36 if hit > 0 else 0), 1.55, an - 150 * fl if fl < 1 else an, screen=True, anchor=(.5, .98)) if fl < 1 else F.put('bag', x, y - 14, 1.55, an, screen=True)
    x, y = P(270); z = cl(-hit / .3); F.put('thanks', x + 640 * z, (y - 10) - 620 * SI(z * PI * .62) , 1.15, an * (1 - z) + 6 * z, screen=True, sy=1 - .2 * pulse(hit, .1) if hit > 0 else 1.05, sx=1 + .15 * pulse(hit, .1) if hit > 0 else 1) if hit > -.3 else None; hit > 0 and F.marks(x, 1560, hit / .45, 150, 260, (60, 110, 200), 9, 190, 350, 10, True)
def s37(F):
    F.bg('counter', lerp(470, 490, F.p), 648, 1.5 + .04 * F.p); x, y = home(F, 'dadcounter', 'counter'); b = SI(F.s * 1.9); sg = ease(F.w(37, 'no') / .35); F.put('dadcounter', x, y + 3, 1, 0, sy=1 + .008 * b - .018 * sg, sx=1 + .008 * sg, blink=blink(F.s, .7) or F.w(37, 'work') > .35); F.im *= np.float32([1.0, .96, .9])
def sink(F, n, x, y, k, t, d=.9, low=.2, flat=None):
    q = ease(t / d)
    if flat and q > .84: F.put(flat, x, y + 4, k * 1.75, sy=lerp(1.25, .95, (q - .84) / .16), shade=.3); return
    F.put(n, x, y, k, 0 if n == 'bag' else -12 * (1 - q), sy=lerp(1, low, q) * (1 + .03 * SI(t * 20) * (0 < t < d)), sx=1 + .22 * q, shade=.35)
def s38(F): F.bg('table', 1530, 850, 1.62 + .05 * F.p); sink(F, 'bag', 1365, 1128, 1.25, F.w(38, 'finished') + .05); sink(F, 'sackfull', 1665, 1160, .98, -1)
def s39(F): F.bg('table', 1560, 850, 1.67 + .05 * F.p); sink(F, 'bag', 1365, 1128, 1.25, 9); sink(F, 'sackfull', 1665, 1160, .98, F.w(39, 'finished') + .05, 1.1, .3, 'sacksit')
def s40(F):
    F.bg('counter', 1800, 860, 2.3 + .1 * F.p); x, y = home(F, 'hangbag', 'counter'); w = F.w(40, 'empty') + .35; F.put('hangbag', 1964, 438 + 296, 1.1, 5 * SI(F.s * 2.6) * (1 - .4 * F.p), anchor=(.62, 0.))
    if 0 < w < .55: q = w / .55; F.stroke([(x + 4, y + 30 + 200 * q * q), (x + 7, y + 38 + 200 * q * q)], (225, 244, 255), 8)
def s41(F):
    e = F.t - F.f.at(41, 'end'); k = [e - a for a in KNOCK]; h = sum(pulse(a, .08) for a in k); F.bg('hall', 1500, 850, 1.62 + .05 * F.p, shake=8 * h, dim=.82); x, y = home(F, 'babysit', 'hall'); hop = max([SI(cl(a / .24) * PI) for a in k]); F.put('babysit', x, y - 42 * hop, 1, 0, sy=1 + .06 * hop - .06 * h, sx=1 + .04 * h, pose=dict(head=(2 * SI(F.s * 2), 0, 0)), blink=blink(F.s, .6), shade=.35)
    for a in k: F.marks(1850, 790, a / .4, 40, 150, GOLD, 9, th=9)
def s42(F): F.bg('hall', 1555, 1000, 3.0 + .15 * F.p, dim=.85); x, y = home(F, 'babysit', 'hall'); F.put('babysit', x, y, pose=dict(head=(6 * ease(F.s / .3), 0, 0)), blink=blink(F.s, .28, .55), shade=.35)
def s43(F): F.bg('rainstep', lerp(430, 520, F.p), 800, 1.5); F.rain(.55)
def s44(F): w = F.w(44, 'rice') + .12; F.bg('rainstep', 1395, 655, 1.47 + .05 * F.p); x, y = home(F, 'bagrice', 'rainstep'); u = bounce(w / .4); F.put('bag', x + 18, y + 6 - 260 * (1 - u) * (w < .18), 1.05, 0, sy=1 - .16 * pulse(w - .16, .1) * (w > .16), shade=.35) if w > 0 else None; F.marks(x + 18, y - 70, (w - .16) / .5, 110, 180, GOLD, 9); F.rain(.3)
def s45(F):
    w = F.w(45, 'coat') + .1; t = F.w(45, 'exactly') + .1; F.bg('rainstep', 520, 850, 1.5 + .05 * F.p); gy = 1185
    if t < 0: u = bounce(w / .4); w > 0 and F.put('redcoat', 520, gy - 420 * (1 - u) * (w < .18), 1.75, sy=1 - .2 * pulse(w - .16, .1) * (w > .16), shade=.4); F.marks(520, gy - 60, (w - .16) / .5, 260, 360, GOLD, 9, 180, 360)
    else: f = -1 if .55 < t < 1.05 else 1; q = min(abs(t - .55), abs(t - 1.05)); F.put('boyshoe', 520, gy, 1.35 * back(t / .25), 5, flip=f, sx=max(.1, cl(q / .07)), pose=dict(arm=(-8 * SI(t * 6), 0, 0)), shade=.4)
    F.rain(.4)
def s46(F):
    town(F, 372, 2.15 + .25 * ease(F.p), 840); d = F.d; dk = inn((F.s - (d - .55)) / .22); up = back((F.s - .25) / .4); look = 5 * SI(F.s * 2.5); x, y = home(F, 'hatman', 'town'); F.put('hatman', x + look, y - 24 + 120 * (1 - up) + 154 * dk, 1, 2 * SI(F.s * 2.5)); F.over('town', 0, None, 500, None, poly=[(0, 843), (494, 899), (494, 1292), (0, 1292)])
def s47(F): t = F.s / F.d; F.bg('rainstreet', lerp(1400, 1440, t), 830, 1.55); u = abs(SI(F.s * 10)); k = lerp(1.75, .95, ease(t)); y = lerp(1225, 1120, ease(t)); F.put('boyback', lerp(1370, 1470, t), y - 26 * u * k, k, 5 * SI(F.s * 10), pose=dict(legL=(0, 0, -24 * max(0, SI(F.s * 10))), legR=(0, 0, -24 * max(0, -SI(F.s * 10)))), shade=.4); F.marks(lerp(1370, 1470, t), y, (F.s * 3.2) % 1, 30 * k, 90 * k, (230, 200, 150), 6, 200, 340, 6); F.rain(.35)
def s48(F): w = F.w(48, 'somebody') + .1; F.bg('rainstreet', 1688, 840, 1.55 + .05 * F.p); x, y = home(F, 'coattail', 'rainstreet'); u = abs(SI(F.s * 8)); F.put('boyback', 1440, 1200 - 8 * abs(SI(F.s * 5)), 1.15, 3, shade=.4); F.put('coattail', x - 46 + 215 * ease(w / 1.3), y - 22 * u, 1, 4 * SI(F.s * 8)); F.rain(.35)
def s49(F): town(F, lerp(1130, 1150, F.p), 1.47); q = F.s / .7 * PI; F.put('praying', lerp(1080, 1170, F.p), 1135 - 7 * abs(SI(q)), 1.12, 8 * SI(q), mul=(.66, .44, .4), shade=.5)
def s50(F):
    K = [F.w(50, 'crack', i) + .02 for i in range(3)]; h = sum(pulse(a, .09) for a in K); town(F, 1150, 1.75, 745, shake=8 * h); q = F.s / .7 * PI; sg = [1, -1, 1]; j = max([i for i in range(3) if K[i] >= 0], default=-1); F.put('praying', 1142 + 14 * F.s, 1140, 1.22, (9 * sg[j] * (1 - .5 * cl(K[j])) if j >= 0 else 5 * SI(q)), sy=1 - .05 * h, mul=(.66, .44, .4), shade=.5)
    for i, a in enumerate(K): F.marks(1160 + (-52, 52, -14)[i], 1030 + 12 * i, a / .42, 44, 150, GOLD, 9, th=11)
def s51(F): F.bg('mosque', 367, 660, 1.47 + .07 * ease(F.p))
def s52(F):
    F.bg('mosque', 1330, 880, 1.72 + .1 * F.p); x, y = home(F, 'boyshoe', 'mosque'); d = F.w(52, 'secret') + .2; F.put('boyshoe', x, y, 1, 0, pose=dict(head=(-3 + 3 * SI(F.s * 2), 0, 0), arm=(2 * (1 - ease(d / .2)), 0, -5 * (1 - ease(d / .2)))), shade=.3); F.put('bigshoes', *home(F, 'bigshoes', 'mosque'))
def s53(F):
    F.bg('paper', 750, 1000, 1.0); w = F.w(53, 'but') + .05; u = back(F.s / .35); q = cl(w / .22); sx = 1 - inn(q); w < .22 and F.put('family', 540, 1560, .92 * (.8 + .2 * u), -2.5 + 1.2 * SI(F.s * 1.5) + 8 * q, sx=max(.02, sx), screen=True, shade=.25); frame(F)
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
def frame(F):
    a = F.f.at(53, 'true') + .2; d = (F.f.at(56) - a) / 3
    for i, (P, col) in enumerate(zip(RIM, ((190, 128, 48), (50, 150, 226), (84, 160, 88)))): n = int(len(P) * cl((F.t - a - i * d) / (d * 1.02))); n > 2 and F.stroke(P[:n], col, (15, 11, 9)[i], .9, True)
def words(F): F.bg('paper', lerp(740, 760, F.p), 1000, 1.0 + .02 * F.p); frame(F)
def seven(F):
    words(F); a = F.f.at(56, 'seven') - .05
    for i in range(7): p = ease((F.t - a - i * .17) / .3); p > 0 and F.stroke([(186 + 118 * i, 1480), (186 + 118 * i + 10 * p, 1480 - 260 * p)], CR[i], 58, .95, True, 1.0)
def hand(F, n, x, y, k, **o): F.put(n, x, y, k, screen=True, **o)
def s57(F): F.bg('paper', 750, 1000, 1.0); frame(F); d = F.w(57, 'secretly') + .1; q = inn(d / .8); hand(F, 'handR', 500, 2010 + 1500 * q + 6 * SI(F.s * 2), 1.72, r=1.5 * SI(F.s * 1.6), pose=dict(thumb=-5 * SI(F.s * 2), fingers=1.2 * SI(F.s * 2))); F.put('bag', 470, 1585 + 1500 * q + 6 * SI(F.s * 2), 2.1, 1.5 * SI(F.s * 1.6), screen=True, shade=.3)
def s58(F): F.bg('paper', 750, 1000, 1.0); frame(F); u = back(F.s / .35); hand(F, 'handL', 560, 2010 + 300 * (1 - u), 1.72, r=-3 + 5 * SI(F.s * 3.1), pose=dict(thumb=9 * SI(F.s * 6.2), fingers=2.5 * SI(F.s * 3.1 + 1)))
def s59(F): F.bg('paper', 750, 1000, 1.0); frame(F); w = F.w(59, 'right') + .1; u = back(w / .45); hand(F, 'handL', 282, 1990, 1.04, r=-2 + 1.5 * SI(F.s * 2), pose=dict(thumb=5 * SI(F.s * 3))); hand(F, 'handR', 800, 1990 + 900 * (1 - u), 1.04, r=2 + 1.5 * SI(F.s * 2 + 2), pose=dict(thumb=-5 * SI(F.s * 3))) if w > 0 else None
def s60(F): F.bg('town', 1250, 700, 1.5 + .05 * F.p); w = F.w(60, 'burglar'); F.put('momhush', 1160, 1640, 1.33, 1.2 * SI(F.s * 2), pose=dict(head=(-4 + 3 * SI(F.s * 2.2), 0, 0), hand=(3 * SI(F.s * 4), 0, -4), sack=3 * SI(F.s * 2.1)), blink=blink(w, .12, .5))
def s61(F): F.bg('blue', 560, 830, 1.55); q = ease(F.s / F.d); u, r, p = tip(F.s, .26, 15); x = lerp(880, 520, q); F.put('momgo1', x, 1185 + u, 1.42, -r - 3, pose=p, shade=.45); w = F.w(61, 'backwards') + .1; z = cl(w / .42); w > 0 and F.put('bag', lerp(x - 130, 300, z), lerp(1010, 842 + 284, z) - 230 * SI(z * PI), .98, -360 * z, anchor=(.5, .5) if z < 1 else (.5, 1.), shade=.3 if z == 1 else 0); F.marks(300, 1118, (w - .42) / .4, 90, 170, GOLD, 8, 185, 355)
def s62(F):
    t = F.s; q = F.w(62, 'run') + .1; F.bg('town24', lerp(900, 1480, ease(t / 2.2)), 830, 1.5); x = lerp(700, 2600, inn(cl(t / 2.6)) * .6 + .4 * cl(t / 2.6)); u = abs(SI(t * 10)); F.put('runpair', x, 1170 - 30 * u, .98, 2.5 * SI(t * 10), pose=dict(cloth=(9 * SI(t * 13), 0, 9 * SI(t * 11)), m1=(20 * SI(t * 20), 0, 0), m2=(-16 * SI(t * 20), 0, 0), b1=(24 * SI(t * 20 + 1), 0, 0), b2=(-20 * SI(t * 20 + 1), 0, 0), mum=2.5 * SI(t * 10), boy=-3 * SI(t * 10)), shade=.35); a = ease((F.t - (F.f.end - 2.7)) / .6)
    if a > 0:
        if '_logo' not in F.A.S:
            g = cv2.imread(f'{HERE}/../noor-tales/logo.png', -1).astype(np.float32); al = g[:, :, 3:] / 255; gold = (g[:, :, 2] > 170) & (g[:, :, 0] < 120); c = np.where(gold[..., None], g[:, :, :3], np.float32([229, 242, 248])); g = np.dstack([c * al, al]); F.A.S['_logo'] = cv2.resize(g, (600, int(600 * g.shape[0] / g.shape[1])), interpolation=cv2.INTER_AREA); L = Image.new('L', (700, 100)); ImageDraw.Draw(L).text((350, 50), 'noorcodex.com', 255, font=font(FONT, 58, 700), anchor='mm'); l = np.asarray(L, np.float32)[..., None] / 255; F.A.S['_site'] = np.dstack([np.float32([142, 217, 255]) * l, l])
        Words.over(F, F.A.S['_logo'], 540, 560, .94 + .06 * a, a); Words.over(F, F.A.S['_site'], 540, 760, 1, a)
SHOTS = [(1, s1), (2, s2), (3, s3), (4, s4), (5, s5), (6, s6), (7, s7), (8, s8), (9, s9), (10, s10), (11, s11), (12, s12), (13, s13), (14, s14), (15, s15), (16, s16), (17, s17), (18, s18), (19, s19), (20, s20), (21, s21), (23, s23), (24, s24), (25, s25), (26, s26), (27, s27), (28, s28), (29, s29), (30, s30), (31, s31), (32, s32), (33, s33), (34, s34), (35, s35), (36, s36), (37, s37), (38, s38), (39, s39), (40, s40), (41, s41), (42, s42), (43, s43), (44, s44), (45, s45), (46, s46), (47, s47), (48, s48), (49, s49), (50, s50), (51, s51), (52, s52), (53, s53), (54, words), (56, seven), (57, s57), (58, s58), (59, s59), (60, s60), (61, s61), (62, s62)]
