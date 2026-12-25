"""You Asked: why do Muslim women cover their hair? Scarves on a line, the line that speaks to the men first, a gaze that is turned away, a torn accusation, a church, a bus in winter.
hair.py out.mp4 [from] [to] | hair.py still out.jpg sec...   Times: time-hair.json (hair_time.py). No person is drawn: the young man's gaze is a paper arrow, Mary's place is an empty frame."""
import json, math, numpy as np, cv2
import white as V
from fast import *
from fast import V_ink
T = json.load(open(H / 'time-hair.json')); g = T['on']; F.T, F.G, F.P = T, g, []; Q0, Q1 = T['quiet'][0]; XS[:] = [540 + 1500 * i for i in range(10)]
TEAL, ROSE, SKYC, NIGHTB = map(hx, ('#5E8E8B', '#C98B84', '#A9CBD2', '#2B3348')); BASE = np.array(hx('#F6F2E7'), np.float32)

def scarf(w, h, col, pat=0, c2=GOLD):  # a length of cloth with its folds, its colour and its pattern
    p = sheet(w, h); inner = (p[..., 3] > .9)[..., None]; p[..., :3] = np.where(inner, p[..., :3] / BASE * np.array(col, np.float32), p[..., :3]); o = np.array(c2, np.float32); m = np.zeros(p.shape[:2], np.uint8)
    if pat == 1: [cv2.line(m, (30, y), (p.shape[1] - 30, y + 8), 255, 16, cv2.LINE_AA) for y in range(90, h, 92)]
    if pat == 2: [cv2.circle(m, (x + (30 if (y // 66) % 2 else 0), y), 11, 255, -1, cv2.LINE_AA) for y in range(76, h, 66) for x in range(66, w, 66)]
    if pat == 3:
        for y in range(90, h, 120):
            for x in range(80, w, 104): X = x + (52 if (y // 120) % 2 else 0); [cv2.ellipse(m, (int(X + 17 * math.cos(a)), int(y + 17 * math.sin(a))), (15, 8), math.degrees(a), 0, 360, 255, -1, cv2.LINE_AA) for a in np.arange(6) * math.pi / 3]
    if pat == 4: cv2.rectangle(m, (62, 62), (p.shape[1] - 62, p.shape[0] - 62), 255, 9, cv2.LINE_AA); cv2.rectangle(m, (84, 84), (p.shape[1] - 84, p.shape[0] - 84), 255, 3, cv2.LINE_AA)
    a = (m.astype(np.float32) / 255)[..., None] * inner * .85; sh = p[..., :3].mean(2, keepdims=True) / (np.array(col, np.float32).mean() + 1e-6); p[..., :3] = p[..., :3] * (1 - a) + o * sh.clip(.6, 1.1) * a; return p
def peg(): p = torn(26, 96, hx('#B98A4E'), .2, 4); cv2.line(p, (26 + 13, 40), (26 + 13, 100), (*hx('#7D572B'), 1), 4, cv2.LINE_AA); return p
def fold(col=TEAL):  # a scarf folded into a neat square
    c = np.zeros((470, 640, 4), np.float32)
    for i, k in enumerate((.72, .84, .94, 1.04)): glue(c, rnd(520 - 6 * i, 150, 44, np.clip(np.array(col) * k, 0, 1), 5, .5), 320 + 5 * math.sin(i * 2), 350 - 52 * i)
    glue(c, piece([(0, 0), (250, 0), (250, 26), (150, 118), (0, 60)], np.array(col) * .88, 4, .5), 420, 196); return c
def rug():
    p = torn(860, 520, hx('#9C3D2E'), .5, 7); box(p, 26, 26, 834, 494, hx('#E7C98A')); box(p, 46, 46, 814, 474, hx('#7F2F25')); box(p, 92, 92, 768, 428, hx('#B4553F')); box(p, 104, 104, 756, 416, hx('#9C3D2E'))
    for x in range(75, 830, 47): [cv2.fillPoly(p, [np.int32([(26 + x, 26 + y - 15), (26 + x + 15, 26 + y), (26 + x, 26 + y + 15), (26 + x - 15, 26 + y)])], (*hx('#E7C98A'), 1), cv2.LINE_AA) for y in (69, 451)]
    for y in range(8, 520, 17): [cv2.line(p, (a, 26 + y), (b, 26 + y + 3), (*hx('#EFE2C2'), 1), 6, cv2.LINE_AA) for a, b in ((4, 34), (878, 908))]
    return p
def eye(o=1., px=0., py=0., col=hx('#6B4526'), w=360, h=190, skin=hx('#C98A5E')):  # an eye cut from paper: how open, where it looks
    u = np.linspace(0, 1, 40); up = lambda k: [(w * a, h / 2 - h * .52 * k * math.sin(math.pi * a) ** .8) for a in u]; dn = [(w * a, h / 2 + h * .40 * math.sin(math.pi * a) ** .9) for a in u]; p = piece(up(1.16) + dn[::-1], skin, 8, .4); oy = 26 + h * .52 * 1.16 - h / 2; k = 1.96 * o - .78 * 1.  # the lid comes down
    top = [(26 + x, min(oy + y, oy + z) if 0 else oy + (h / 2 - h * .52 * (k) * math.sin(math.pi * a) ** .8)) for (x, y), (_, z), a in zip(up(1), dn, u)]; Pm = np.array(top + [(26 + x, oy + y) for x, y in dn[::-1]]); m = poly(Pm, p.shape[1], p.shape[0])[..., None] if o > .03 else np.zeros((*p.shape[:2], 1), np.float32)
    e = np.ones((*p.shape[:2], 3), np.float32) * np.array(hx('#FBF8F0'), np.float32); c = (int(26 + w / 2 + px * w * .24), int(oy + h / 2 + h * .02 + py * h * .22)); cv2.circle(e, c, int(h * .36), tuple(float(v) for v in col), -1, cv2.LINE_AA); cv2.circle(e, c, int(h * .17), tuple(float(v) for v in hx('#17130F')), -1, cv2.LINE_AA); cv2.circle(e, (c[0] - int(h * .10), c[1] - int(h * .12)), int(h * .06), (1., 1., 1.), -1, cv2.LINE_AA); p[..., :3] = p[..., :3] * (1 - m) + e * m
    cv2.polylines(p, [np.int32(np.array(top) * 16)], False, (*INK, 1), 11, cv2.LINE_AA, 4); return p
def brow(col=hx('#3A2718')): t = np.linspace(0, 1, 30); return piece([(330 * a, 60 - 60 * math.sin(math.pi * a) ** .8) for a in t] + [(330 * a, 74 - 34 * math.sin(math.pi * a)) for a in t[::-1]], col, 4, .8)
def book():  # an open book, its lines only suggested
    c = np.zeros((560, 960, 4), np.float32); glue(c, rnd(900, 500, 20, hx('#3F6B54'), 6), 480, 285); q = np.random.default_rng(3)
    for sd in (-1, 1):
        t = np.linspace(0, 1, 24); P = [(420 * a, 18 * math.sin(math.pi * a * .9 + .2)) for a in t] + [(420 * a, 448 + 18 * math.sin(math.pi * a * .9 + .2)) for a in t[::-1]]; p = piece(P, hx('#F8EFD8'), 4, .3); [cv2.line(p, (70 + int(q.uniform(0, 40)), 90 + 40 * i), (404 - int(q.uniform(0, 60)), 92 + 40 * i), (*hx('#C9B88E'), 1), 9, cv2.LINE_AA) for i in range(9)]; cv2.rectangle(p, (48, 58), (426, 442), (*hx('#B98A2E'), 1), 3, cv2.LINE_AA); glue(c, p if sd < 0 else flip(p), 480 + sd * 214, 272)
    return c
def arrow(w=720, h=230): return piece([(0, h * .30), (w * .70, h * .30), (w * .70, 0), (w, h / 2), (w * .70, h), (w * .70, h * .70), (0, h * .70), (60, h / 2)], CLAY, 8)
def tent(col): p = piece([(0, 190), (120, 0), (240, 190)], col, 6); cv2.fillPoly(p, [np.int32([(26 + 96, 26 + 190), (26 + 120, 26 + 70), (26 + 146, 26 + 190)])], (*(np.array(col) * .55), 1), cv2.LINE_AA); return p
def halves(p):  # one strip torn in two
    h, w = p.shape[:2]; q = np.random.default_rng(6); x = w * .52 + np.cumsum(q.normal(0, 7, h)); x += -(x.mean() - w * .52); X = np.arange(w)[None]; a, b = p.copy(), p.copy(); a[..., 3] *= X < x[:, None]; b[..., 3] *= X >= x[:, None]; edge = np.abs(X - x[:, None]) < 9; a[..., :3][edge] = 1; b[..., :3][edge] = 1; return a, b
def window(w, h, seed):  # a tall church window of coloured glass
    t = np.linspace(0, 1, 20); r = w; top = [(w * a / 2, w * .86 * (1 - math.sin(math.acos(1 - a * .5 - .5 + 0) if 0 else math.pi / 2 * a))) for a in t]; P = [(0, h), (0, w * .86)] + top[1:] + [(w - x, y) for x, y in top[::-1][1:]] + [(w, h)]; p = piece(P, hx('#3B3A36'), 6, .3); m = poly((np.array(P, float) - (w / 2, h / 2)) * (.90, .95) + (w / 2 + 26, h / 2 + 26), p.shape[1], p.shape[0])[..., None]; q = np.random.default_rng(seed); G = np.zeros((*p.shape[:2], 3), np.float32) + np.array(hx('#3B3A36'), np.float32); C_ = [hx(c) for c in ('#C4552D', '#EDAD33', '#4C86A8', '#5B8F62', '#8C6FA0', '#E2C27A', '#3E6E93')]; s = 58
    for j in range(-1, h // s + 2):
        for i in range(-1, w // s + 2): x, y = 26 + i * s + (s // 2 if j % 2 else 0), 26 + j * s; cv2.fillPoly(G, [np.int32([(x + s / 2, y - s * .42), (x + s - 5, y + s * .5), (x + s / 2, y + s * 1.42), (x + 5, y + s * .5)])], tuple(float(v) for v in C_[q.integers(7)]), cv2.LINE_AA)
    p[..., :3] = p[..., :3] * (1 - m) + G * m; return p
def frame_(w=520, h=640): p = torn(w, h, hx('#C99A3A'), .3, 7); box(p, 22, 22, w - 22, h - 22, hx('#8E6420')); box(p, 34, 34, w - 34, h - 34, hx('#E0B65A')); box(p, 62, 62, w - 62, h - 62, hx('#4A3A2A')); box(p, 70, 70, w - 70, h - 70, hx('#EADFC4')); return p
def triangle(col=hx('#3E6E93')):  # a headscarf folded once, corner to corner, hanging from two pins
    t = np.linspace(0, 1, 30); p = piece([(360 * a, 16 * math.sin(math.pi * a)) for a in t] + [(360 - 170 * a, 20 + 330 * a - 14 * math.sin(math.pi * a)) for a in t[1:]] + [(190 - 190 * a, 350 - 350 * a - 14 * math.sin(math.pi * a)) for a in t[1:-1]], col, 5, .4)
    for a in (.25, .5, .75): cv2.line(p, (int(26 + 360 * a), 50), (26 + 185, 26 + 300), (*(np.array(col) * .8), 1), 6, cv2.LINE_AA)
    cv2.polylines(p, [np.int32([(26 + 34, 26 + 36), (26 + 326, 26 + 36), (26 + 181, 26 + 300)])], True, (*GOLD, 1), 4, cv2.LINE_AA); return p
def flake(r): return disc(r, WHITE, 0)
def bus():  # inside a bus, looking at its big window
    c = np.zeros((1500, 1100, 4), np.float32); w = np.ones((1500, 1100), np.float32); f = fibre(1500, 1100)[..., None]; hole = np.zeros((1500, 1100), np.uint8); cv2.rectangle(hole, (150, 300), (950, 830), 255, -1); hole = cv2.GaussianBlur(cv2.dilate(hole, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))), (0, 0), .8).astype(np.float32) / 255; c[..., :3] = np.array(hx('#D8A53A'), np.float32) * f; c[900:, :, :3] = np.array(hx('#8E3B2C'), np.float32) * f[900:]; rim = cv2.dilate(hole, np.ones((37, 37), np.uint8))[..., None]; c[..., :3] = c[..., :3] * (1 - rim) + np.array(hx('#3B3A36'), np.float32) * f * rim; c[..., 3] = 1 - hole
    c[884:908, :, :3] = np.array(WHITE, np.float32); c[150:172, :, :3] = np.array(hx('#9AA0A0'), np.float32)
    return c
def strap(): c = np.zeros((330, 150, 4), np.float32); cv2.line(c, (75, 0), (75, 170), (*hx('#3B3A36'), 1), 16, cv2.LINE_AA); cv2.ellipse(c, (75, 235), (52, 62), 0, 0, 360, (*WHITE, 1), 26, cv2.LINE_AA); cv2.ellipse(c, (75, 235), (52, 62), 0, 0, 360, (*hx('#C4552D'), 1), 18, cv2.LINE_AA); return c
def blessing():  # the words after the Prophet's name, in the letters that have them
    m = np.pad(ink_text('ﷺ', ImageFont.truetype(str(H.parent / 'noor-story/Amiri-Bold.ttf'), 150), True), 6); return glue(torn(m.shape[1] + 40, m.shape[0] + 24, WHITE, .4, 6), np.dstack([np.zeros((*m.shape, 3), np.float32) + np.array(INK, np.float32), m]).astype(np.float32), (m.shape[1] + 92) / 2, (m.shape[0] + 76) / 2)
def seat(col): p = rnd(380, 420, 70, col, 7); q = rnd(300, 330, 50, np.array(col) * 1.12, 0); return on(p, q, 190, 215)

def build():
    L = []
    def add(k, img, x, y, *a, d=0., **q): c = XS[k]; s = S(img, c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(L), **q}); L.append(s); return s
    away = lambda s, t, side=1: fall(s, t, side)
    def swing(h, k, amp=3.): return lambda q: (lambda r: (-h / 2 * math.sin(math.radians(r)), 0, r, 1))(amp * math.sin(q * 1.5 + k) + amp * .4 * math.sin(q * 2.9 + 2 * k))
    def look(k, x, y, seq, d=0., rot=0, **q):  # the same eye, frame after frame, like stop motion
        im = {}
        for i, (t, st) in enumerate(seq): im.setdefault(st, eye(*st)); s = add(k, im[st], x, y, rot, d=d, t=t, how='' if i else 'drop', lift=2, **q); s.until = seq[i + 1][0] - 1e-4 if i + 1 < len(seq) else 1e9; s.z = 700 + int(x)
    # 1. scarves drying in the wind
    add(0, sky(1000, 1560, hx('#8FC0CB'), hx('#E8E3C8'), '#000000'), 540, 870, 1, d=-.10); add(0, cloud(), 250, 330, 0, .8, d=-.08, move=lambda q: (12 * q, 0, 0, 1)); add(0, cloud(), 860, 470, 0, .55, d=-.08, move=lambda q: (9 * q, 0, 0, 1)); add(0, hill(620, 200, hx('#7FA07A'), 3), 220, 1530, 0, d=-.05); add(0, hill(640, 170, hx('#93B07F'), 8), 860, 1550, 0, d=-.05)
    add(0, piece([(0, 0), (560, 26), (1120, 0), (1120, 9), (560, 35), (0, 9)], hx('#EFE6CF'), 2, .1), 540, 800, 0, d=.0, lift=1.4)
    for i, (x, w, h, c, p) in enumerate(((150, 230, 480, ROSE, 3), (400, 210, 560, GOLD, 1), (650, 240, 500, TEAL, 2), (910, 230, 540, hx('#6C6F9C'), 4))): add(0, scarf(w, h, c, p, WHITE if i in (0, 2) else OLIVE if i == 1 else GOLD), x, 812 + h / 2, 0, d=.02, lift=2.4, move=swing(h, i * 1.1)); [add(0, peg(), x + o * w * .38, 812, 2 * o, d=.03, lift=1) for o in (-1, 1)]
    add(0, strip('Why do Muslim women', 104), 500, 270, -3, d=.10, t=g['why'], lift=2); add(0, strip('cover their hair?', 142, CLAY, WHITE), 560, 450, 2, d=.13, t=g['hair'] - .75, lift=2.6); add(0, strip('Forced to?', 150, GOLD, INK), 540, 640, -3, d=.15, t=g['make'], lift=2.8)
    # 2. the short answer: a prayer you can wear
    add(1, torn(970, 1460, hx('#D9C08A'), 1.4, 12), 540, 860, 2, d=-.10); p = g['prayer'] - .1
    away(add(1, strip('Short answer', 124), 420, 330, -4, d=.08, t=g['short'], lift=2), p, -1); away(add(1, strip('God asked', 210, CLAY, WHITE), 520, 740, -3, d=.10, t=g['god'], lift=2.4), p + .05, 1); away(add(1, strip('them to.', 210, GOLD, INK), 600, 1010, 3, d=.13, t=g['god'] + .5, lift=2.8), p + .1, -1)
    add(1, rug(), 540, 1090, -3, d=.0, t=p, how='down', lift=2); add(1, fold(), 540, 1010, 2, d=.05, t=p + .45, lift=3); add(1, strip('A prayer', 190), 400, 330, -4, d=.10, t=g['prayer'] + .2, lift=2.2); add(1, strip('you can wear.', 150, OLIVE, WHITE), 600, 540, 2, d=.13, t=g['wear'], lift=2.6)
    # 3. who was told first
    add(2, torn(970, 1460, NIGHTB, 1.4, 12), 540, 860, -2, d=-.10); m = g['men'] - .1; away(add(2, strip('But first', 170, GOLD, INK), 420, 300, -4, d=.09, t=g['first'], lift=2.2), m, -1)
    c1 = torn(420, 560, WHITE, .6, 9); glue(c1, strip('1', 330, WHITE, CLAY, (10, 6), .1), 236, 300); c2 = torn(420, 560, hx('#EADFC4'), .6, 9); glue(c2, strip('2', 330, hx('#EADFC4'), hx('#8E8A78'), (10, 6), .1), 236, 300); add(2, c1, 310, 900, -4, d=.03, t=g['first'] + .5, lift=2.4); add(2, c2, 780, 960, 3, d=.02, t=g['first'] + .8, lift=2); add(2, strip('women', 110, SAGE, WHITE), 790, 1370, 3, d=.08, t=g['first'] + 1.9, lift=2.2); add(2, strip('?', 130, GOLD, INK), 310, 1250, -5, d=.08, t=g['first'] + 2.5, until=m + .12, lift=2.2)
    add(2, strip('The men.', 164, CLAY, WHITE), 330, 1200, -4, d=.14, t=m + .1, lift=3.2)
    # 4. the line that speaks to the men, then its recitation alone
    add(3, torn(970, 1460, hx('#8FA88A'), 1.4, 12), 540, 860, 2, d=-.10); add(3, book(), 540, 1200, -1, d=.0, lift=3); lo = g['lower'] - .1; sq = [(st_, (1., 0., 0.)) for st_ in (g['tell'] - 1.0,)] + [(lo + .08 * i, (o, 0., y)) for i, (o, y) in enumerate(((.86, .15), (.72, .35), (.58, .55), (.47, .75), (.40, .9)))]
    look(3, 320, 640, sq, .06, -2); look(3, 760, 640, sq, .06, 2); add(3, brow(), 320, 490, -4, d=.07, t=g['tell'] - .95, lift=1.4); add(3, flip(brow()), 760, 490, 4, d=.07, t=g['tell'] - .9, lift=1.4)
    a1 = add(3, strip('Tell the believing men', 104), 500, 210, -3, d=.10, t=g['tell'], lift=2); a2 = add(3, strip('to lower their eyes.', 104, GOLD, INK), 580, 350, 2, d=.12, t=g['lower'], lift=2.2); add(3, strip('24:30  men', 110, CLAY, WHITE), 330, 1090, -4, d=.12, t=g['line'], lift=2.4); add(3, strip('24:31  women', 110, OLIVE, WHITE), 700, 1300, 3, d=.13, t=g['next'], lift=2.4)
    away(a1, Q0 - .3, -1); away(a2, Q0 - .25, 1)
    add(3, torn(940, 1060, WHITE, .8, 10), 540, 900, -.6, d=.0, t=Q0 - .3, how='down', lift=2.4, z=800)
    for i, (s, t) in enumerate((('قُل لِّلْمُؤْمِنِينَ', 0), ('يَغُضُّوا۟ مِنْ أَبْصَٰرِهِمْ', 1.9), ('وَيَحْفَظُوا۟ فُرُوجَهُمْ', 4.2), ('ذَٰلِكَ أَزْكَىٰ لَهُمْ', 7.5))): add(3, quran(s, 88), 540, 500 + 148 * i, -.6, d=.0, t=Q0 + .1 + t, how='', lift=0, z=900 + i)
    for i, s in enumerate(('Tell the believing men to reduce [some] of', 'their vision and guard their private parts.', 'That is purer for them.')): add(3, V_ink(s, 43), 540, 1110 + 62 * i, -.6, t=Q0 + .6, how='', lift=0, z=910 + i)
    add(3, V_ink("From Qur'an 24:30", 38, SAGE), 540, 1320, -.6, t=Q0 + .6, how='', lift=0, z=915)
    # 5. the young man's gaze, an arrow, turned the other way
    add(4, sky(1000, 1000, hx('#F0C67A'), hx('#F8E9C4'), '#000000'), 540, 600, 1, d=-.10); add(4, disc(110, hx('#F7D27A')), 830, 330, d=-.08); add(4, torn(1080, 800, SAND, 1.2, 10), 540, 1250, -1, d=-.05); add(4, hill(520, 210, DUNE, 3), 230, 850, 0, d=-.05); add(4, hill(470, 170, hx('#BE9459'), 8), 860, 865, 0, d=-.05)
    [add(4, tent(hx(c)), x, y, 0, z, d=-.03, lift=1.2) for x, y, z, c in ((120, 900, .7, '#EFE6CF'), (300, 930, .9, '#F6EFDC'), (520, 915, .75, '#E7D9B8'), (960, 925, .85, '#F6EFDC'))]; tn = g['turned']
    turn = lambda q: (0, 0, (14 * math.sin(q * 2.1) * 0 + 1.6 * math.sin(q * 5)) * (q < tn) + 180 * float(np.clip(spring((q - tn) / 1.2), 0, 1.2)), 1)
    add(4, arrow(), 520, 1160, -4, 1., d=.06, t=g['stare'] - 1.4, how='left', lift=3, move=turn); away(add(4, strip('his eyes', 96, WHITE, INK), 440, 1168, -4, d=.09, t=g['stare'] - .9, lift=1.2), tn - .1, -1); add(4, strip('her', 150, TEAL, WHITE), 930, 1130, 4, d=.08, t=g['stare'] - .4, lift=2.4)
    away(add(4, strip('He could not stop', 112), 450, 250, -3, d=.10, t=g['stare'] - 1.5, lift=2), g['riding'] - .1, -1); away(add(4, strip('staring.', 170, CLAY, WHITE), 580, 430, 3, d=.13, t=g['stare'], lift=2.6), g['riding'] - .05, 1); away(add(4, strip('Riding behind', 112), 440, 250, -3, d=.10, t=g['riding'], lift=2), g['told'] - .1, -1); away(add(4, strip('the Prophet', 126, GOLD, INK), 420, 450, 2, d=.13, t=g['riding'] + .8, lift=2.6), g['told'] - .05, 1); away(add(4, blessing(), 880, 450, 3, d=.13, t=g['riding'] + 1., lift=2.4), g['told'] - .02, 1)
    away(add(4, strip('"Go home", to her?', 118), 520, 270, -3, d=.10, t=g['told'], lift=2.2), tn - .3, -1); away(add(4, strip('No.', 300, CLAY, WHITE, (60, 34), .9), 560, 560, 4, d=.15, t=g['no'], lift=3), tn - .25, 1); add(4, strip('He turned', 150), 420, 270, -4, d=.10, t=tn + .1, lift=2.2); add(4, strip("the young man's face.", 104, GOLD, INK), 580, 440, 2, d=.13, t=g['away'] - .4, lift=2.6); add(4, strip('Sahih al-Bukhari 6228', 44, OLIVE, LIN, (18, 12), .3), 780, 1500, 0, d=.08, t=g['riding'] + .8, lift=.8)
    # 6. the accusation, torn
    add(5, torn(970, 1460, ROSE, 1.4, 12), 540, 860, -2, d=-.10); bl = strip('Her fault?', 220, WHITE, INK); ha, hb = halves(bl); tb = g['blame'] + .55; add(5, bl, 540, 700, -3, d=.08, t=T['cuts'][4] - .1, lift=2.6, until=tb - .001); [fall(add(5, h, 540, 700, -3, d=.08, t=tb, how='', lift=2.8), tb + .12, s) for h, s in ((ha, -1), (hb, 1))]
    add(5, strip('His eyes.', 210, GOLD, INK), 480, 640, -4, d=.12, t=g['his'] - .2, lift=2.6); add(5, strip('His job.', 230, CLAY, WHITE), 600, 940, 3, d=.15, t=g['his'] + .35, lift=3)
    # 7. the church
    add(6, torn(1060, 1560, hx('#8E8B80'), 1., 10), 540, 870, 0, d=-.10); [add(6, torn(300, 118, np.array(hx('#8E8B80')) * k, .5, 5), 60 + 330 * i + (j % 2) * 160, 130 + 134 * j, 0, d=-.09, lift=.5) for j in range(11) for i, k in enumerate((1.05, .97, 1.08, 1.0))]
    [add(6, window(230, 760, i), x, 760, 0, d=-.04, lift=1.6) for i, x in ((1, 130), (2, 950))]; add(6, frame_(), 540, 880, 0, d=.02, t=g['church'] - .3, how='down', lift=3); away(add(6, strip('Mary, in paintings', 66, hx('#EADFC4'), INK, (22, 14), .3), 540, 1260, 0, d=.04, t=g['mary'] - .2, lift=1), 1e9); hd = g['head'] - .1
    away(add(6, strip('?', 330, hx('#EADFC4'), CLAY, (10, 6), .1), 540, 880, 0, .9, d=.04, t=g['mary'], lift=.6), hd + .75, 1); add(6, triangle(), 540, 880, 0, .95, d=.05, t=hd + .8, lift=2); away(add(6, strip('The surprise', 150, GOLD, INK), 500, 260, -3, d=.10, t=g['surprise'] - .2, lift=2.4), hd, -1); add(6, strip('What is on her head?', 106), 540, 250, -2, d=.12, t=hd, lift=2.4); add(6, strip('A scarf.', 170, CLAY, WHITE), 560, 450, 3, d=.15, t=hd + 1.0, lift=2.8)
    # 8. a bus in winter
    add(7, torn(1060, 760, hx('#A9B9C6'), .6, 8), 540, 760, 0, d=-.09)
    for i in range(9): h = int(260 + 120 * math.sin(i * 2.3)); add(7, glue(torn(200, h, hx(('#7E8FA0', '#8C7F86', '#6F8392')[i % 3]), .4, 5), torn(150, 26, WHITE, .8, 4), 126, 22), 260 + 330 * i, 980 - h / 2, 0, d=-.07, lift=1, move=lambda q: (-190 * max(0, q - T['cuts'][6]), 0, 0, 1))
    rr = np.random.default_rng(5)
    for i in range(46): x0, y0, v, r = rr.uniform(0, 1300), rr.uniform(0, 640), rr.uniform(150, 260), int(rr.integers(6, 15)); add(7, flake(r), 0, 0, 0, d=-.05, lift=.4, move=lambda q, x0=x0, y0=y0, v=v: (-120 + (x0 - 330 * q) % 1300, 400 + (y0 + v * q) % 660, 0, 1))
    add(7, bus(), 540, 870, 0, 1., d=.0, lift=3); [add(7, strap(), x, 210, 0, d=.04, lift=2, move=swing(330, x, 5.)) for x in (190, 540, 890)]; [add(7, seat(hx('#3F6B8A')), x, 1330, 0, d=.05, lift=2.6) for x in (250, 830)]
    b = g['bus'] - .4; away(add(7, strip('Always easy?', 150), 450, 560, -4, d=.12, t=g['easy'], lift=2.4), b, -1); away(add(7, strip('No.', 230, CLAY, WHITE), 640, 780, 4, d=.15, t=g['no2'], lift=2.8), b + .05, 1); pe = g['people'] - .15
    for i, (x, y, z, c) in enumerate(((250, 450, .62, '#5B7F8E'), (800, 520, .66, '#6B4526'), (330, 760, .70, '#4E6B3A'), (790, 820, .60, '#3A2718'), (540, 620, .56, '#6B4526'))):
        for sd in (-1, 1): sk = hx(('#E3B08A', '#C98A5E', '#F0C9A8', '#8E5B3A', '#DDA57C')[i]); add(7, eye(1., .5 * (540 - x) / 400, .7, hx(c), skin=sk), x + sd * 122 * z / .62, y, 0, z * .6, d=.08, t=pe + .14 * i, lift=1.6)
    add(7, strip('Everybody stares.', 128, GOLD, INK), 540, 1120, -2, d=.15, t=pe + .3, lift=2.8)
    # 9. not hiding
    add(8, sky(1000, 1560, hx('#EDAD33'), hx('#F8E3B0'), '#000000'), 540, 870, -1, d=-.10); add(8, disc(120, hx('#FBF1D0')), 930, 470, d=-.08); add(8, hill(900, 240, hx('#9A6A3A'), 3), 300, 1500, 0, d=-.05); add(8, hill(800, 200, hx('#B07E46'), 8), 860, 1530, 0, d=-.04); add(8, piece([(0, 0), (560, 26), (1120, 0), (1120, 9), (560, 35), (0, 9)], hx('#6E4A2A'), 2, .1), 540, 640, 0, d=.0, lift=1.4)
    big = scarf(560, 700, TEAL, 4, GOLD); add(8, big, 540, 652 + 350, 0, d=.02, lift=3.4, move=swing(700, 0, 4.)); [add(8, peg(), 540 + o * 215, 652, 2 * o, d=.03, lift=1) for o in (-1, 1)]; add(8, strip('Not hiding.', 170), 480, 260, -4, d=.10, t=g['hiding'], lift=2.4); add(8, strip('Telling you', 120, GOLD, INK), 420, 450, -2, d=.12, t=g['telling'], lift=2.4); add(8, strip('who she belongs to.', 118, CLAY, WHITE), 560, 1400, 2, d=.15, t=g['who'], lift=2.8)
    # 10. the end
    add(9, torn(900, 1240, SAGE, 1.4, 12), 540, 830, -3, d=-.10); add(9, torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2); add(9, strip('What would', 128, GOLD, INK), 420, 470, -4, d=.08, t=g['end'], lift=2); add(9, strip('you ask?', 176, CLAY, WHITE), 580, 660, 3, d=.10, t=g['end'] + .35, lift=2.4)
    im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); add(9, im, 540, 1080, 0, t=g['end'] + .8, how='drop', lift=.02)
    return L
from pork import cloud
V.T = T; F.T, F.G, F.P = T, g, []; XS[:] = [540 + 1500 * i for i in range(10)]; F.cam = V.cam
if __name__ == '__main__': F.L = build(); F.main()
