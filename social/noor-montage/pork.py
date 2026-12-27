"""You Asked: why don't Muslims eat pork? The pan, the reasons people give, the older book, a very big lunch, a tired man on a long road (only his two raised hands), the mouth, the empty bowl and the verse, three meals.
pork.py out.mp4 [from] [to] | pork.py still out.jpg sec...   Times: time-pork.json (pork_time.py). Everything is cut from paper here."""
import json, math, numpy as np, cv2
import white as V
from fast import *
from fast import V_ink
from five import shirt
T = json.load(open(H / 'time-pork.json')); g = T['on']; F.T, F.G, F.P = T, g, []; Q0, Q1 = T['quiet'][0]; st0 = [0.15] + [c + .25 for c in T['cuts']]; XS[:] = [540 + 1500 * i for i in range(9)]
SKIN, SKIN2, MEAT, FAT = map(hx, ('#C98A5E', '#A96C44', '#B5432F', '#F0CDB4'))

def masked(m, col, lip=6):  # any set of shapes joined in one mask, cut as one piece
    o = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * lip + 1,) * 2)); f = fibre(*m.shape)[..., None]; i = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; return np.dstack([np.array(WHITE, np.float32) * f * (1 - i) + np.array(col, np.float32) * f * i, cv2.GaussianBlur(o, (0, 0), .8)]).astype(np.float32)
def pan():
    c = np.zeros((760, 1180, 4), np.float32); glue(c, piece([(0, 22), (520, 0), (548, 40), (520, 84), (0, 62)], hx('#6E3F25'), 6, .6), 860, 380); glue(c, disc(330, hx('#23241F'), 8), 370, 380); cv2.circle(c, (370, 380), 288, (*hx('#3A3B34'), 1), -1, cv2.LINE_AA); cv2.circle(c, (370, 380), 288, (*hx('#55564C'), 1), 5, cv2.LINE_AA); return c
def bacon(w=430, h=104):
    x = np.linspace(0, w, 60); y = lambda k: 16 * np.sin(x / 36 + k); P = list(zip(x, y(0))) + list(zip(x[::-1], h + y(.35)[::-1])); p = piece(P, MEAT, 6, .4)
    for a, t in ((.24, 17), (.55, 11), (.80, 15)): cv2.polylines(p, [np.int32([(26 + u, 26 + 16 + h * a + 16 * math.sin(u / 36 + .3 * a)) for u in np.linspace(6, w - 6, 60)])], False, (*FAT, 1), t, cv2.LINE_AA)
    return p
def egg(r=120): t = np.linspace(0, 2 * np.pi, 60, endpoint=False); k = 1 + .13 * np.sin(3 * t + 1) + .07 * np.sin(5 * t); p = piece(np.column_stack([r * k * np.cos(t), r * .9 * k * np.sin(t)]), hx('#FBF7EA'), 5, .4); return on(p, disc(int(r * .38), hx('#F0A92E'), 3), r * 1.1, r * 1.0)
def germ(r, col, seed):
    q = np.random.default_rng(seed); c = np.zeros((int(3.4 * r),) * 2 + (4,), np.float32); s = c.shape[0] / 2; n = 11
    for i in range(n): a = 2 * math.pi * i / n + q.uniform(-.1, .1); x, y = s + r * 1.34 * math.cos(a), s + r * 1.34 * math.sin(a); cv2.line(c, (int(s), int(s)), (int(x), int(y)), (*col, 1), max(5, int(r * .10)), cv2.LINE_AA); cv2.circle(c, (int(x), int(y)), int(r * .13), (*col, 1), -1, cv2.LINE_AA)
    glue(c, disc(int(r), col, 6), s, s); [cv2.circle(c, (int(s + r * u), int(s + r * v)), int(r * z), (*(np.array(col) * .72), 1), -1, cv2.LINE_AA) for u, v, z in ((-.35, -.25, .20), (.32, -.38, .12), (.22, .30, .24), (-.30, .42, .11))]; return c
def scroll(w=640, h=860):
    p = torn(w, h, hx('#EAD3A0'), .6, 5); q = np.random.default_rng(2)
    for i in range(17):
        y = 26 + 110 + i * 39; x = w - 30
        while x > 100: d = q.uniform(26, 84); cv2.line(p, (int(26 + x - d), int(y)), (int(26 + x), int(y)), (*hx('#8B6B3C'), 1), 9, cv2.LINE_AA); x -= d + 18
    c = np.zeros((h + 190, w + 200, 4), np.float32); glue(c, p, c.shape[1] / 2, c.shape[0] / 2)
    for y in (70, c.shape[0] - 70): glue(c, rnd(w + 40, 88, 40, hx('#D9BB7E'), 6), c.shape[1] / 2, y); [cv2.line(c, (100, int(y + k)), (w + 100, int(y + k)), (*hx('#BE9C5C'), 1), 4, cv2.LINE_AA) for k in (-16, 14)]
    return c
def sandwich():
    w = 560; c = np.zeros((720, 760, 4), np.float32); t = np.linspace(math.pi, 2 * math.pi, 40); X = np.linspace(0, w, 50); wav = lambda col, h, a, k, w=w: piece([(x * w / 560, a * math.sin(x / k)) for x in X] + [(x * w / 560, h + a * math.sin(x / k + 1)) for x in X[::-1]], col, 5, .5)
    glue(c, rnd(w - 20, 120, 50, hx('#D99B4E'), 7), 380, 560); glue(c, wav(hx('#7D3F26'), 88, 5, 40), 380, 478); glue(c, piece([(0, 0), (w + 20, 0), (w - 60, 26), (w - 110, 78), (w - 170, 24), (230, 20), (180, 66), (130, 18)], hx('#F0B83A'), 5, .4), 380, 430); glue(c, wav(hx('#C4452D'), 46, 3, 60), 380, 386); glue(c, wav(hx('#7FA146'), 44, 15, 17, w + 40), 380, 348)
    b = piece([(w / 2 * (1 + math.cos(a)), 235 + 235 * math.sin(a)) for a in t] + [(w - 14, 262), (14, 262)], hx('#E0A455'), 7); q = np.random.default_rng(4)
    for _ in range(26): a, r = q.uniform(math.pi * 1.12, math.pi * 1.88), q.uniform(.45, .88); cv2.ellipse(b, (int(33 + w / 2 * (1 + r * math.cos(a))), int(30 + 235 + 235 * r * math.sin(a))), (11, 6), q.uniform(-40, 40), 0, 360, (*hx('#FBEFD0'), 1), -1, cv2.LINE_AA)
    return glue(c, b, 380, 210)
def palm(left):  # one open hand held up, palm to the sky, in its sleeve
    m = np.zeros((760, 420), np.uint8); P = lambda *q: np.int32([(x * 16, y * 16) for x, y in q])
    for x0, y0, x1, y1, w in ((150, 330, 118, 120, 50), (202, 320, 190, 74, 52), (254, 326, 262, 92, 50), (300, 350, 326, 160, 44), (140, 440, 58, 310, 54)): cv2.line(m, (x0 * 16, y0 * 16), (x1 * 16, y1 * 16), 255, w, cv2.LINE_AA, 4)
    cv2.fillPoly(m, [P((126, 330), (322, 340), (316, 470), (280, 560), (272, 700), (160, 700), (156, 560), (122, 470))], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 7).astype(np.float32) / 255; m = np.clip((m - .5) * 8 + .5, 0, 1); p = masked(m, SKIN, 6)
    for a in (((150, 400), (210, 440), (300, 420)), ((160, 360), (230, 392), (306, 372)), ((176, 520), (166, 460), (196, 416))): cv2.polylines(p, [np.int32([(1 - u) ** 2 * np.array(a[0]) + 2 * u * (1 - u) * np.array(a[1]) + u * u * np.array(a[2]) for u in np.linspace(0, 1, 16)])], False, (*SKIN2, 1), 5, cv2.LINE_AA)
    glue(p, piece([(20, 0), (190, 0), (226, 210), (0, 210)], hx('#B9A98A'), 7, 1.8), 216, 690 - 24); return p if left else flip(p)
def loaf(): p = piece([(0, 90), (30, 24), (120, 0), (260, 0), (360, 26), (392, 90), (380, 160), (12, 160)], hx('#C98A42'), 7); [cv2.line(p, (26 + x, 40), (26 + x + 44, 130), (*hx('#EBC07E'), 1), 13, cv2.LINE_AA) for x in (70, 160, 250)]; return p
def ear(h=560, col=hx('#D9A233')):  # one stalk of wheat
    c = np.zeros((h + 60, 220, 4), np.float32); cv2.line(c, (110, h + 40), (110, 60), (*hx('#A8772A'), 1), 9, cv2.LINE_AA)
    for i in range(7):
        for sd in (-1, 1): y = 80 + i * 34; cv2.ellipse(c, (110 + sd * 26, y), (15, 30), sd * 28, 0, 360, (*WHITE, 1), -1, cv2.LINE_AA); cv2.ellipse(c, (110 + sd * 26, y), (11, 26), sd * 28, 0, 360, (*col, 1), -1, cv2.LINE_AA)
    cv2.ellipse(c, (110, 52), (11, 30), 0, 0, 360, (*col, 1), -1, cv2.LINE_AA); return c
def bowl(w=560, h=300, col=hx('#A8653A')):
    t = np.linspace(0, math.pi, 40); p = piece([(0, 0), (w, 0)] + [(w / 2 + w / 2 * math.cos(a), h * math.sin(a) ** .8) for a in t[1:-1]], col, 7); c = np.zeros((p.shape[0] + 80, p.shape[1], 4), np.float32); c[80:] = p; X = p.shape[1] // 2; cv2.ellipse(c, (X, 106), (w // 2 + 4, 50), 0, 0, 360, (*WHITE, 1), -1, cv2.LINE_AA); cv2.ellipse(c, (X, 106), (w // 2 - 4, 44), 0, 0, 360, (*(np.array(col) * .62), 1), -1, cv2.LINE_AA); [cv2.ellipse(c, (X, 106), (w // 2 - 4, h - 60 - 34 * k), 0, 18, 162, (*(np.array(col) * 1.22).clip(0, 1), 1), 6, cv2.LINE_AA) for k in (0, 1)]; return c
def cloud(): c = np.zeros((330, 640, 4), np.float32); [glue(c, disc(r, WHITE, 0), x, y) for x, y, r in ((130, 210, 84), (250, 140, 110), (390, 150, 104), (510, 214, 80), (320, 220, 96))]; return c

def build():
    L = []
    def add(k, img, x, y, *a, d=0., **q): c = XS[k]; s = S(img, c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(L), **q}); L.append(s); return s
    away = lambda s, t, side=1: fall(s, t, side)
    # 1. the pan
    add(0, torn(960, 1440, OLIVE, 1.4, 12), 540, 850, -2, d=-.10); add(0, pan(), 700, 960, -14, d=.0, lift=3); siz = lambda k: (lambda q: (1.6 * math.sin(q * 21 + k), 1.4 * math.sin(q * 17 + 2 * k), .5 * math.sin(q * 13 + k), 1))
    add(0, egg(), 455, 1190, 10, d=.02, lift=1, move=siz(3)); add(0, bacon(), 455, 890, -24, d=.02, lift=1.2, move=siz(1)); add(0, bacon(410, 96), 520, 1015, -18, d=.03, lift=1.2, move=siz(2))
    away(add(0, strip('Not even', 160), 380, 260, -4, d=.09, t=g['bacon'], lift=2), g['why'] - .1, -1); away(add(0, strip('bacon?', 220, GOLD, INK), 640, 480, 3, d=.12, t=g['bacon'] + .5, lift=2.6), g['why'] - .02, 1)
    add(0, strip("Why don't Muslims", 118), 500, 240, -3, d=.10, t=g['why'], lift=2); add(0, strip('eat pork?', 230, CLAY, WHITE), 570, 450, 2, d=.13, t=g['pork'] - .5, lift=2.8)
    # 2. the short answer, and the reasons people give
    add(1, torn(970, 1460, hx('#6E9C97'), 1.4, 12), 540, 860, 2, d=-.10); m = g['many'] - .15
    away(add(1, strip('Short answer', 124), 420, 330, -4, d=.08, t=g['short'], lift=2), m, -1); away(add(1, strip('God told us', 190, CLAY, WHITE), 540, 720, -3, d=.10, t=g['told'], lift=2.4), m + .05, 1); away(add(1, strip('not to.', 250, GOLD, INK), 600, 1010, 3, d=.13, t=g['told'] + .55, lift=2.8), m + .1, -1); b = g['but'] - .1
    wob = lambda k: (lambda q: (9 * math.sin(q * 1.6 + k), 9 * math.cos(q * 1.3 + k), 8 * math.sin(q * .9 + k), 1))
    away(add(1, strip('Many reasons?', 124), 430, 250, -3, d=.08, t=g['many'], lift=2), b, -1)
    for i, (x, y, r, c) in enumerate(((270, 560, 120, '#7FA146'), (520, 760, 84, '#C4452D'), (230, 870, 70, '#8C6FA0'))): away(add(1, germ(r, hx(c), i), x, y, 0, d=.04 + .02 * i, t=g['germs'] - .1 + .12 * i, lift=2, move=wob(i)), b + .05 * i, (-1) ** i)
    away(add(1, strip('Germs?', 130), 280, 1060, -4, d=.12, t=g['germs'], lift=2), b, -1); away(add(1, strip('Hot weather?', 118, GOLD, INK), 690, 1470, 3, d=.12, t=g['hot'], lift=2), b, 1)
    [away(add(1, torn(28, 90, GOLD, .5, 5), 790 + 200 * math.sin(a), 1130 - 200 * math.cos(a), math.degrees(a), d=.03, t=g['hot'], lift=1.2), b, 1) for a in np.arange(12) * math.pi / 6]; away(add(1, disc(130, hx('#F2A72E')), 790, 1130, d=.03, t=g['hot'] - .05, lift=2), b, 1)
    add(1, strip("But the Qur'an", 122), 390, 330, -3, d=.08, t=g['but'], lift=2); add(1, strip('uses one word', 122, GOLD, INK), 600, 500, 2, d=.10, t=g['but'] + .7, lift=2); add(1, strip('Not', 330, WHITE, INK, (60, 40), .9), 400, 890, -4, d=.12, t=g['clean'], lift=2.8); add(1, strip('clean.', 330, CLAY, WHITE, (60, 40), .9), 560, 1260, 3, d=.15, t=g['clean'] + .22, lift=3.2)
    # 3. the older book
    add(2, torn(970, 1460, CLAY, 1.4, 12), 540, 860, -2, d=-.10); add(2, scroll(), 540, 900, 2, d=-.01, lift=2.4); add(2, strip('Not only us', 130), 380, 250, -4, d=.10, t=g['only'], lift=2); add(2, strip('The same rule', 150, GOLD, INK), 540, 860, -3, d=.12, t=g['rule'], lift=2.6); add(2, strip('in the Torah', 140, OLIVE, WHITE), 590, 1080, 2, d=.14, t=g['torah'] - .2, lift=2.6); add(2, strip('Leviticus 11:7', 58, WHITE, INK, (22, 16), .4), 540, 1450, -1, d=.10, t=g['torah'] + .3, lift=1.4)
    # 4. a very big lunch
    add(3, torn(970, 1460, hx('#E3A93A'), 1.4, 12), 540, 860, 2, d=-.10); add(3, disc(400, hx('#F3D58E')), 540, 1090, d=-.07); add(3, torn(820, 84, hx('#8A5630'), .5, 7), 540, 1392, 0, d=.02, lift=2); add(3, sandwich(), 540, 1060, -1, 1.12, d=.03, lift=3, t=-9, move=lambda q: (0, 0, 1.2 * math.sin(q * 1.6), 1 + .05 * float(ease((q - g['lunch'] + .1) / .4)))); away(add(3, strip('The real question', 118), 480, 240, -3, d=.10, t=g['real'] - .7, lift=2), g['whyg'] - .05, -1)
    add(3, strip('Why would God', 130), 440, 230, -3, d=.10, t=g['whyg'], lift=2); add(3, strip('care about lunch?', 124, CLAY, WHITE), 560, 410, 2, d=.13, t=g['lunch'] - .55, lift=2.6)
    # 5. the man on the long road
    add(4, sky(1000, 900, hx('#E8B25A'), hx('#F6E2B4'), '#000000'), 540, 560, 1, d=-.10); add(4, torn(1080, 860, SAND, 1.2, 10), 540, 1180, -1, d=-.05); add(4, hill(520, 210, DUNE, 3), 230, 800, 0, d=-.05, lift=1); add(4, hill(470, 170, hx('#BE9459'), 8), 860, 815, 0, d=-.05, lift=1); add(4, piece([(460, 0), (520, 0), (980, 760), (0, 760)], hx('#D8B27A'), 6, 1.4), 540, 1230, 0, d=-.03, lift=.6)
    rr = np.random.default_rng(6); n = 7  # stones along the road, one after another
    for i in range(n): u = i / n; k = .30 + .95 * u ** 1.3; [add(4, piece([(q0 + rr.uniform(-9, 9), q1 + rr.uniform(-7, 7)) for q0, q1 in ((4, 60), (18, 18), (66, 0), (112, 22), (126, 64), (64, 80))], hx(('#A98458', '#8E6C48', '#BE9A6A')[(i + (sd > 0)) % 3]), 5, .7), 540 + sd * (62 + 500 * u ** 1.15), 885 + 650 * u ** 1.35, rr.uniform(-6, 6), k, d=-.03, t=g['road'] + .13 * (n - i), lift=.8, z=500 + i) for sd in (-1, 1)]
    h0, f0 = g['hands'], g['food'] - .25; away(add(4, strip('Sahih Muslim 1015', 44, OLIVE, LIN, (18, 12), .3), 820, 1566, 0, d=.08, t=g['prophet'] + .8, lift=.8), f0, -1); away(add(4, strip('A long journey', 130), 470, 300, -3, d=.09, t=g['road'], lift=2), h0 - .1, -1); away(add(4, strip('Dusty.', 120, hx('#C9A26A'), INK), 300, 560, -4, d=.11, t=g['dusty'], lift=2), h0 - .05, -1); away(add(4, strip('Tired.', 120, WHITE, INK), 760, 640, 4, d=.12, t=g['tired'], lift=2), h0, 1)
    up = lambda k: (lambda q: (0, 5 * math.sin(q * 1.7 + k), 1.2 * math.sin(q * 1.3 + k), 1)); [away(add(4, palm(l), x, 1080, r, 1.05, d=.06, t=h0, how='down', lift=3, move=up(l)), g['so'] - .1, 1 if x > 540 else -1) for l, x, r in ((True, 340, -5), (False, 740, 5))]
    away(add(4, strip('My Lord,', 160, WHITE, INK), 380, 300, -4, d=.12, t=g['lord'], lift=2.4), f0, -1); away(add(4, strip('my Lord!', 180, GOLD, INK), 660, 490, 3, d=.14, t=g['lord'] + .75, lift=2.6), f0 + .05, 1)
    away(add(4, loaf(), 300, 420, -5, .98, d=.14, t=g['food'], lift=2.4), g['so'] - .1, -1); away(add(4, strip('forbidden', 74, CLAY, WHITE, (24, 18), .5), 310, 440, -13, d=.16, t=g['food'] + .75, lift=1.4), g['so'] - .1, -1); away(add(4, shirt(430, 480), 780, 420, 5, .86, d=.15, t=g['clothes'], lift=2.4), g['so'] - .05, 1); away(add(4, strip('forbidden', 74, CLAY, WHITE, (24, 18), .5), 780, 440, 9, d=.17, t=g['clothes'] + .6, lift=1.4), g['so'] - .05, 1)
    add(4, strip('How can he', 160, WHITE, INK), 420, 330, -4, d=.12, t=g['so'], lift=2.4); add(4, strip('be answered?', 170, CLAY, WHITE), 580, 540, 2, d=.15, t=g['so'] + .8, lift=2.8)
    # 6. in, and out
    add(5, torn(970, 1460, hx('#2B3348'), 1.4, 12), 540, 860, -2, d=-.10); op = lambda q: float(np.clip(ease((q - st0[5] + .2) / .4) - .55 * ease((q - g['ins'] - .75) / .3) + .55 * ease((q - g['out'] - .1) / .3), 0, 1)); u = np.linspace(0, 1, 40)
    add(5, piece([(660 * k, 140 - 140 * math.sin(math.pi * k) ** .7) for k in u] + [(660 * k, 140 + 140 * math.sin(math.pi * k) ** .7) for k in u[::-1]], hx('#2A0F0E'), 0, .2), 540, 880, 0, d=.0, how='', t=-9, lift=1)
    ball = add(5, loaf(), 540, 880, 0, d=.02, t=g['ins'] - .15, how='', lift=2, move=lambda q: (-640 * (1 - float(ease((q - g['ins'] + .15) / .95))), -160 * math.sin(math.pi * float(ease((q - g['ins'] + .15) / .95))), 30 * math.sin(q * 5), .62 - .24 * float(ease((q - g['ins'] - .5) / .4)))); ball.until = g['ins'] + 1.0
    out = add(5, strip('my Lord', 120, GOLD, INK), 540, 880, 0, d=.03, t=g['out'] + .15, how='', lift=2.2, move=lambda q: (200 * float(ease((q - g['out'] - .15) / 1.1)), 0 + 330 * float(ease((q - g['out'] - .15) / 1.1)), -5 * float(ease((q - g['out'] - .15) / 1.1)), .25 + .85 * float(ease((q - g['out'] - .15) / .9))))
    lipu = [(0, 150), (150, 60), (270, 6), (370, 40), (470, 6), (590, 60), (740, 150), (560, 128), (370, 136), (180, 128)]; lipd = [(0, 0), (180, 26), (370, 20), (560, 26), (740, 0), (600, 130), (460, 186), (370, 196), (280, 186), (140, 130)]
    def smo(P): P = np.array(P, float); q = np.vstack([P[-2:], P, P[:2]]); return np.vstack([[.5 * ((2 * q[i]) + (q[i + 1] - q[i - 1]) * t + (2 * q[i - 1] - 5 * q[i] + 4 * q[i + 1] - q[i + 2]) * t * t + (-q[i - 1] + 3 * q[i] - 3 * q[i + 1] + q[i + 2]) * t ** 3) for t in np.linspace(0, 1, 9)[:-1]] for i in range(1, len(q) - 2)])
    add(5, piece(smo(lipu), hx('#B8412F'), 7, .5), 540, 812, 0, d=.05, how='', t=-9, lift=2.4, move=lambda q: (0, -86 * op(q), 0, 1)); add(5, piece(smo(lipd), hx('#C9523C'), 7, .5), 540, 950, 0, d=.05, how='', t=-9, lift=2.4, move=lambda q: (0, 96 * op(q), 0, 1)); out.z = 990; L.remove(out); L.append(out)
    add(5, strip('What goes in', 136), 420, 290, -4, d=.10, t=g['ins'], lift=2); add(5, strip('changes what comes out', 92, CLAY, WHITE), 560, 470, 2, d=.12, t=g['out'], lift=2.4)
    # 7. the surprise, and the end of the verse, recited alone
    add(6, sky(1010, 1560, hx('#1F2A44'), hx('#C98A5A'), '#000000'), 540, 870, 1, d=-.10); rr = np.random.default_rng(4); [add(6, disc(int(rr.integers(5, 10)), hx('#F6E3A8'), 1), rr.uniform(90, 990), rr.uniform(130, 420), d=-.08, lift=.3, t=-9 if i < 9 else Q0 + .3 * (i - 8), how='') for i in range(24)]
    add(6, hill(620, 260, hx('#8A5E3A'), 3), 250, 1330, 0, d=-.05, lift=1); add(6, hill(600, 220, hx('#7A5030'), 8), 850, 1350, 0, d=-.05, lift=1); add(6, torn(1060, 330, hx('#A97444'), 1., 9), 540, 1540, 0, d=-.03, lift=1)
    away(add(6, strip('The surprise', 150, GOLD, INK), 500, 260, -3, d=.08, t=g['surprise'] - .2, lift=2.4), g['can'] - .1, -1); away(add(6, bowl(), 540, 1330, 0, d=.02, t=g['starving'] - 1., how='down', lift=2.6), Q0 - .2, 1); away(add(6, strip('Starving,', 160), 370, 640, -4, d=.10, t=g['starving'], lift=2.2), g['can'] - .05, -1); away(add(6, strip('and nothing else?', 112), 620, 850, 2, d=.11, t=g['starving'] + .6, lift=2.2), g['can'], 1)
    away(add(6, strip('He can eat it.', 160), 500, 420, -3, d=.10, t=g['can'], lift=2.4), Q0 - .2, -1); away(add(6, strip('No sin.', 270, CLAY, WHITE), 560, 730, 3, d=.13, t=g['nosin'], lift=3), Q0 - .15, 1); away(add(6, strip('Same line. Same verse.', 84, GOLD, INK), 540, 1010, -2, d=.12, t=g['same'], lift=2), Q0 - .1, -1)
    add(6, torn(940, 1010, WHITE, .8, 10), 540, 1010, -.6, d=.0, t=Q0 - .3, how='down', lift=2.4)
    for i, (s, t) in enumerate((('فَمَنِ ٱضْطُرَّ غَيْرَ بَاغٍۢ وَلَا عَادٍۢ', 0), ('فَلَآ إِثْمَ عَلَيْهِۚ', 6.0), ('إِنَّ ٱللَّهَ غَفُورٌۭ رَّحِيمٌ', 10.4))): add(6, quran(s, 84), 540, 680 + 165 * i, -.6, d=.0, t=Q0 + .15 + t, how='', lift=0, z=900 + i)
    for i, s in enumerate(('But whoever is forced [by necessity],', 'neither desiring [it] nor transgressing', '[its limit], there is no sin upon him.', 'Indeed, Allah is Forgiving and Merciful.')): add(6, V_ink(s, 43), 540, 1206 + 58 * i, -.6, t=Q0 + .6, how='', lift=0, z=910 + i)
    add(6, V_ink("The end of Qur'an 2:173", 38, SAGE), 540, 1440, -.6, t=Q0 + .6, how='', lift=0, z=915)
    # 8. three meals, and who sends them
    add(7, torn(970, 1460, BLUE, 1.4, 12), 540, 860, 2, d=-.10); r_ = g['remind'] - .1; away(add(7, strip('Never meant', 150), 420, 640, -4, d=.09, t=g['never'], lift=2.2), r_, -1); away(add(7, strip('to break you.', 170, CLAY, WHITE), 580, 870, 3, d=.12, t=g['never'] + 1., lift=2.6), r_ + .05, 1)
    for i, (x, y, q, z) in enumerate(((300, 640, egg(100), 1.), (770, 800, sandwich(), .44), (330, 1010, bowl(300, 150), .8))): t = g['three'] - .5 + .33 * i; add(7, plate(190), x, y, 0, d=.02 + .02 * i, t=t, lift=2); add(7, q, x, y - (8, 6, 0)[i], 0, z, d=.03 + .02 * i, t=t + .06, lift=1.2)
    add(7, strip('To remind you', 124), 440, 250, -3, d=.10, t=g['remind'], lift=2); add(7, strip('3 times a day', 118, GOLD, INK), 620, 400, 2, d=.12, t=g['three'], lift=2.2)
    [add(7, ear(400), 120 + 105 * i, 1360 + 26 * (i % 2), -4 + i, .84, d=.08, t=g['feeds'] - .3 + .05 * i, how='down', lift=1.6, move=lambda q, i=i: (0, 0, 2.2 * math.sin(q * 1.4 + i), 1)) for i in range(9)]; add(7, strip('who feeds you.', 160, CLAY, WHITE), 540, 1500, -2, d=.16, t=g['feeds'], lift=3)
    # 9. the end
    add(8, torn(900, 1240, SAGE, 1.4, 12), 540, 830, -3, d=-.10); add(8, torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2); add(8, strip('What would', 128, GOLD, INK), 420, 470, -4, d=.08, t=g['end'], lift=2); add(8, strip('you ask?', 176, CLAY, WHITE), 580, 660, 3, d=.10, t=g['end'] + .35, lift=2.4)
    im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); add(8, im, 540, 1080, 0, t=g['end'] + .8, how='drop', lift=.02)
    return L
V.T = T; F.cam = V.cam
if __name__ == '__main__': F.L = build(); F.main()
