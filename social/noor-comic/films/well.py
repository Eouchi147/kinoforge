"""A thirsty dog, one shoe. Sahih al-Bukhari 2363 (also 2466, 6009). Nobody is drawn: the reader is the one walking."""
import sys
if sys.argv[0].endswith("shoot.py"): from shoot import *
import math
W, H = 1000, 1840
def road(s):
    P = steps((-9, 1.6), (1.35, -.05), 30, .10); s.sand(P, at=(.3, 0), ripple=1.8, dunes=1.5); s.sun(100, 17); return lambda t: s.K.look(s.cam, (2.05 - .13 * t, -.62, .74 + .03 * t), (-1.6, .22, .22), lens=24)
def mouth(s):
    s.sand(steps((2.4, -2.9), (.80, -.95), 7), hole=.80, ripple=2.6); s.well(down=30); s.pool(-4.1); s.pebbles(90, (-2.4, 2.4), (-2.6, 3.2), 3, .07, [(0, 0, 1.05), (1.6, -1.9, .5)]); s.sun(-10, 38)
    return lambda t: s.K.look(s.cam, (.80 - .09 * t, -1.42 + .12 * t, 2.30 - .13 * t), (.02, .16, .20), lens=27)
def deep(s):
    s.sand(hole=.80, n=300); s.well(down=34); s.pool(-3.9, rings=[(.12, -.10, .35), (.10, -.08, .75), (.14, -.12, 1.15), (-.05, .05, 1.9)]); s.sun(60, 82)
    return lambda t: s.K.look(s.cam, (.10, -.30, -1.35 - .32 * out(0, 2.6, t)), (.02, .10, -3.9), lens=22, up=(0, 1, 0))
LICK = lambda t: dict(head=(.50, 0, .130 + .012 * math.sin(t * 7)), look=.95 + .05 * math.sin(t * 7), jaw=.18 + .08 * math.sin(t * 7), tongue=.6 + .4 * math.sin(t * 7), drop=.03, tip=.16, tail=-.9, wag=.1 * math.sin(t * 2), breath=math.sin(t * 9), feet=[(.27, .085, 0), (.19, -.075, 0), (-.27, .085, 0), (-.22, -.08, 0)])
def lick(s):
    s.sand(ripple=2.2, at=(.4, 0)); w = s.well(down=2); w.location = (1.0, 3.2, 0); s.wet(.62, .0, .17); s.pebbles(60, (-1.2, 1.9), (-1.0, 2.5), 5, .05, [(.1, 0, .45), (.6, 0, .4), (1., 3.2, 1)]); s.sun(205, 30); s.dog(LICK)
    return lambda t: s.K.look(s.cam, (.44 - .02 * t, -1.20 + .04 * t, .50), (.14, 0, .385), lens=27)
def pant(s):
    s.sand(ripple=2.); s.pebbles(40, (-1.5, 3), (.6, 4), 8, .08); s.sun(215, 40); s.dog(lambda t: dict(jaw=.40 + .05 * math.sin(t * 15), tongue=1 + .12 * math.sin(t * 15), tail=-.6, ears=.25 + .1 * math.sin(t * 3), breath=math.sin(t * 15), look=.06 * math.sin(t * 1.3), turn=-.3))
    return lambda t: s.K.look(s.cam, (.93 - .02 * t, -.44 + .012 * t, .655), (.475, 0, .705), lens=42)
def leave(s):
    s.sand(steps((-1.4, .1), (11, 2.2), 34, .12, 4), ripple=1.6, dunes=1.3, seed=8); s.sun(110, 17); return lambda t: s.K.look(s.cam, (-1.75 + .05 * t, -.22, .95), (2.2, .62, .10), lens=25)
def again(s):
    s.sand(hole=.80, n=300); s.well(down=34); s.pool(-3.4, rings=[(.1, 0, 1.0), (-.1, .05, 3.2), (.05, -.05, 5.0)]); s.sun(60, 74); return lambda t: s.K.look(s.cam, (.04, -.40, 1.55 - .07 * t), (.0, .03, -3.0), lens=31, up=(0, 1, 0))
def rim(s):
    s.sand(hole=.80, n=500, ripple=1.8); s.well(down=26, seed=5); s.pool(-3.7); s.pebbles(70, (-2.5, 2.5), (-2.2, 3.5), 4, .07, [(0, 0, 1.05)]); s.sun(228, 46); s.boot(.95, at=(.06, -.755, s.top + .045), turn=.3)
    for i, (x, t0) in enumerate(((.03, .7), (.12, 1.5), (.05, 2.5), (.10, 3.4))): s.drop((x, -.99, s.top - .035), (x, -1.005, .02), t0)
    return lambda t: s.K.look(s.cam, (.30 - .02 * t, -1.34 + .02 * t, 1.24 - .015 * t), (.09, -.62, .715), lens=36)
def drink(s):
    s.sand(ripple=2.2, at=(.4, 0), seed=6); w = s.well(down=2); w.location = (.92, 3.4, 0); s.pebbles(60, (-1.2, 1.9), (-1.0, 2.8), 6, .05, [(.1, 0, .45), (.6, 0, .35), (.92, 3.4, 1)]); s.sun(212, 34); s.boot(.85, at=(.525, 0, .004), turn=-.15)
    s.dog(lambda t: dict(head=(.44, 0, .372 + .010 * math.sin(t * 13)), look=1.15 + .04 * math.sin(t * 13), jaw=.2 + .1 * math.sin(t * 13), tongue=.3, drop=.02, tip=.05, tail=.75, wag=.75 * math.sin(t * 9), breath=math.sin(t * 5), ears=.4))
    return lambda t: s.K.look(s.cam, (.62 - .02 * t, -1.10 + .035 * t, .62), (.20, 0, .40), lens=27)
def rest(s):
    s.sand(ripple=2.2, at=(.4, 0), dunes=1.5, seed=9); w = s.well(down=2); w.location = (-1.15, 1.35, 0); s.pebbles(60, (-1.6, 2.4), (-.9, 3), 9, .05, [(0, 0, .6), (.7, -.3, .3), (-1.15, 1.35, 1)]); s.sun(222, 30); s.boot(None, at=(.60, -.30, .004), turn=-.5)
    s.dog(lambda t: dict(head=(.42, 0, .45), look=.05, turn=.35 + .1 * math.sin(t * .9), jaw=.12, tail=-.15, wag=.5 * math.sin(t * 5), breath=.6 * math.sin(t * 3), drop=.265, lie=1, feet=[(.42, .075, 0), (.44, -.075, 0), (-.02, .16, 0), (-.04, -.16, 0)]), at=(0, -.1, 0), turn=.2)
    return lambda t: s.K.look(s.cam, (.02 + .02 * t, -1.30 + .03 * t, .74), (.20, .2, .38), lens=27)
SHOTS = {'road': (W, H, 3.8, road), 'mouth': (W, H, 3.6, mouth), 'deep': (W, H, 4.2, deep), 'lick': (W, H, 4.4, lick), 'pant': (W, H, 3.8, pant), 'leave': (W, 660, 8, leave), 'again': (W, 780, 8, again), 'rim': (W, H, 6, rim), 'drink': (W, H, 4.2, drink), 'rest': (W, H, 5.4, rest)}
HZ = {'road': .37, 'mouth': .03, 'lick': .36, 'pant': .36, 'leave': .30, 'rim': .1, 'drink': .36, 'rest': .37}
SAMPLES = 4

# ---- the page
def _page():
    global CELLS, PATH, AT, TURN, BACK, HOME, SMALL, REST, STILL, END, TOTAL
    import page as P; from PIL import Image; import numpy as np, cv2
    R = lambda a, b, c, d: ((40, 40 + a), (1040, 40 + b), (1040, 1880 - c), (40, 1880 - d)); PAPER, INK, SEA, ease, out = P.PAPER, P.INK, P.SEA, P.ease, P.out
    PATH = [0, 1, 2, 5, 4, 3, 6, 7, 8]; AT = [0, 3.3, 6.1, 9.4, 13.0, 16.0, 23.6, 29.4, 32.8]; TURN = .74; BACK, HOME, SMALL, REST = 37.6, 1.7, .19, 640; GO = {c: a - TURN / 2 for c, a in zip(PATH, AT)}; GO[0] = 0; ASK, PICK = 19.3, 22.3
    STILL = {c: (AT + [BACK])[i + 1] + 1.2 for i, c in enumerate(PATH)}
    def one(c, name, shape, rows, ar, col, y=228, size=106, wait=.34, sea=0, dark=0):
        def f(F, C, t):
            k = max(t - GO[c], 0); C.panel(F.art(name, k), (40, 40), shape, sea); dark and C.dark(dark); n = rows.count('|') + 1; C.text(t, rows, GO[c] + wait + (TURN / 2 if c else 0), col, size, y=y); return C.text(t, ar, GO[c] + wait + .5 + (TURN / 2 if c else 0), col, 66, y=y + n * size * 1.10 - size * .22, name='Lalezar.ttf', ar=True)
        return f
    def choice(F, C, t):
        k = max(t - GO[3], 0); p = ease(PICK, PICK + .9, t); C.text(t, 'WHAT WOULD|YOU DO?', AT[5] + .25, INK, 128, y=238, lead=1.06); C.text(t, 'ماذا كنت ستفعل؟', AT[5] + .8, INK, 62, y=470, name='Lalezar.ttf', ar=True)
        C.panel(F.art('leave', k), (40, 520), ((40, 524), (1040, 520), (1040, 1090), (40, 1160)), faint=p); C.panel(F.art('again', k), (40, 1106), ((40, 1190), (1040, 1120), (1040, 1880), (40, 1874)), sea=p, bloom=(505, 400, 900 * p + 1))
        C.label(t, 'WALK ON', 'تكمل طريقك', (76, 556), AT[5] + 1.35); C.label(t, 'CLIMB DOWN AGAIN', 'تنزل مرة أخرى', (76, 1222), AT[5] + 2.1, p); return C.clock(t, ASK, (890, 1126))
    def rim(F, C, t):
        k = max(t - GO[6], 0); C.panel(F.art('rim', k), (40, 40), R(0, 6, 0, 8), 1); a = AT[6] + .3; C.text(t, 'ONE MAN|CLIMBED DOWN AGAIN.', a, INK, 104, y=250, off=a + 2.25); C.text(t, 'نزل رجل مرة أخرى', a + .5, INK, 66, y=460, name='Lalezar.ttf', ar=True, off=a + 2.25)
        b = a + 2.55; C.text(t, 'HE FILLED HIS SHOE,|AND CARRIED IT UP|IN HIS TEETH.', b, INK, 88, y=258, gap=.12); return C.text(t, 'ملأ خفه ماءً ثم أمسكه بفمه', b + .8, INK, 62, y=536, name='Lalezar.ttf', ar=True)
    CELLS = {0: one(0, 'road', R(0, 8, 0, 10), 'YOU ARE WALKING.|YOU ARE SO THIRSTY.', 'تمشي وقد اشتد بك العطش', PAPER, wait=.15), 1: one(1, 'mouth', R(8, 0, 12, 0), 'THEN YOU FIND|A WELL.', 'ثم تجد بئرًا', INK), 2: one(2, 'deep', R(0, 0, 0, 12), 'YOU CLIMB DOWN.|YOU DRINK.', 'تنزل فيها فتشرب', PAPER, dark=545),
        5: one(5, 'lick', R(12, 0, 8, 0), 'YOU COME OUT.|A DOG IS LICKING MUD.', 'تخرج فترى كلبًا يلعق الطين', PAPER, size=104), 4: one(4, 'pant', R(0, 12, 0, 8), 'IT IS AS THIRSTY|AS YOU WERE.', 'عطشان كما كنت عطشان', PAPER), 3: choice, 6: rim, 7: one(7, 'drink', R(8, 0, 6, 0), 'AND THE DOG DRANK.', 'فسقى الكلب', PAPER, y=270, sea=1),
        8: one(8, 'rest', R(0, 6, 0, 0), 'ALLAH THANKED HIM|AND FORGAVE HIM.', 'فشكر الله له، فغفر له', PAPER)}
    L = np.array(Image.open(P.H / 'logo.png').convert('RGBA').resize((380, 179), Image.LANCZOS), np.float32) / 255; g = ((L[..., 0] > .667) & (L[..., 2] < .47))[..., None]; L[..., :3] = L[..., :3] * g + PAPER / 255 * (1 - g)
    def END(F, C, t):
        a = BACK + HOME - .2; C.text(t, 'THERE IS A REWARD|FOR HELPING ANY LIVING THING.', a, PAPER, 70, y=1296, lead=1.18, gap=.07); C.text(t, 'في كل كبد رطبة أجر', a + .5, P.GOLD, 66, y=1472, name='Lalezar.ttf', ar=True); k = ease(a + .8, a + 1.4, t)
        if k > 0:
            m = P.word('Sahih al-Bukhari 2363', 'ComicNeue.ttf', 34); C.lay(m[0], PAPER, 540 - m[1] / 2 - m[2], 1532 - m[3], k); m = P.word('noorcodex.com', 'ComicNeue.ttf', 52); C.lay(m[0], P.GOLD, 540 - m[1] / 2 - m[2], 1796 - m[3], k); q = np.s_[1562:1562 + 179, 350:730]; A = L[..., 3:] * k; C.C[q] = C.C[q] * (1 - A) + L[..., :3] * 255 * A
        return C
    TOTAL = 43.0
if 'bpy' not in sys.modules: _page()
