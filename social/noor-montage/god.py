"""You Asked: is Allah a different God? Words are the only actors: a nervous note of cut-out letters, a dictionary page, an Arabic Bible's first line, a word that takes no ending, an empty family tree, four strips that come down and are recited, a torn sheet whose halves fit.
god.py out.mp4 [from] [to] | god.py still out.jpg sec...   Times: time-god.json (god_time.py). The word Allah is never torn, dropped, covered or put on the ground."""
from ask1 import *
A = Film('god', ('#E6DECB', '#E9DFC6', '#DCE3DE', '#EADFC2', '#C9D0DA', '#DDE2D2', '#EEDDBF', '#ECE3D0'), 'ledger'); g, add, Q0 = A.g, A.add, A.Q[0]
COB, RED, STRAW, AZ = map(hx, ('#24407F', '#C23B28', '#E9BE4A', '#8FB3C9')); FELL, FRA, YOU, ANT, LAL, AMB = 'noor-story/IMFeENrm28P.ttf', 'noor-thread/Fraunces.ttf', 'noor-films/fonts/YoungSerif-latin.woff2', 'noor-comic/Anton.ttf', 'noor-films/fonts/Lalezar-latin.woff2', 'noor-story/Amiri-Bold.ttf'
q = np.random.default_rng(12)

def newspaper(w=960, h=1440):  # columns of print, too small to be letters
    p = torn(w, h, hx('#D8D0BC'), 1.4, 12); r = np.random.default_rng(3)
    for c in range(4):
        x = 40 + c * (w - 60) / 4; y = 50
        while y < h - 50:
            if r.random() < .06: y += 40
            cv2.line(p, (int(26 + x), int(26 + y)), (int(26 + x + (w - 60) / 4 - 34 - (r.uniform(0, 90) if r.random() < .2 else 0)), int(26 + y)), (*hx('#ABA38E'), 1), 7, cv2.LINE_AA); y += 21
    return p
def name(w, h, col=WHITE, size=300, latin=120, tc=INK, sub=True):  # the word itself, written well, on its own clean card
    p = torn(w, h, col, .7, 9); write(p, 'الله', fnt(AMB, size), w / 2, h * (.37 if sub else .47), tc, True); sub and write(p, 'Allah', fnt(YOU, latin), w / 2, h * .81, RED); return p
def back(w, h):  # the card's other side, face down
    p = torn(w, h, COB, .7, 9); m = np.zeros(p.shape[:2], np.float32); [cv2.line(m, (26 + x, 40), (int(26 + x + h * .6), 12 + h), 1., 5, cv2.LINE_AA) for x in range(-int(h * .6), w, 38)]; m[:, :44] = 0; m[:, 8 + w:] = 0; p[..., :3] += m[..., None] * .10; return glue(p, strip('?', 190, WHITE, RED, (44, 20), .6), p.shape[1] / 2, p.shape[0] / 2)
def lexicon(w=900, h=1220):
    p = torn(w, h, hx('#F6EEDA'), .5, 9); write(p, 'God', fnt(YOU, 170), 60, 118, INK, anchor='l'); write(p, 'in other languages', fnt('noor-story/IMFeENit28P.ttf', 54), w - 60, 142, SAGE, anchor='r'); rule(p, (50, 226), (w - 50, 226), INK, 6); rule(p, (50, 238), (w - 50, 238), INK, 2)
    for i, (a, b) in enumerate((('Dieu', 'French'), ('Dios', 'Spanish'), ('Gott', 'German'), ('Elah', 'Aramaic'), ('Alaha', 'Syriac'), ('Allah', 'Arabic'))):
        y = 318 + i * 156; write(p, a, fnt(YOU, 96), 70, y, RED if a == 'Allah' else INK, anchor='l'); write(p, b, fnt(FELL, 60), w - 70, y + 6, SAGE, anchor='r'); i < 5 and rule(p, (60, y + 78), (w - 60, y + 78), hx('#CFC4A6'), 3); a == 'Allah' and write(p, 'الله', fnt(AMB, 104), w * .53, y - 4, RED, True)
    return p
LINE = 'في البدء خلق الله السماوات والأرض'
def oldbook(w=920, h=1010):  # the first page of an Arabic Bible, bound on the right
    c = np.zeros((h + 90, w + 90, 4), np.float32); glue(c, rnd(w + 10, h + 14, 26, hx('#7A3B2B'), 7), (w + 90) / 2, (h + 90) / 2 + 8); [glue(c, torn(w - 30 - 5 * i, h - 26, np.array(hx('#E3D3AC')) * (1 - .02 * i), .3, 3), (w + 90) / 2 - 4 * (3 - i), (h + 90) / 2 - 3 * i) for i in range(4)]; p = torn(w - 50, h - 40, hx('#F7EDD3'), .3, 4); W_ = w - 50; f = fnt(AMB, 64); write(p, LINE, f, W_ - 44, 330, INK, True, 'r'); write(p, 'التكوين', fnt(AMB, 92), W_ / 2, 130, RED, True); rule(p, (150, 214), (W_ - 150, 214), hx('#B98A4E'), 4); r = np.random.default_rng(5)
    for i in range(4): rule(p, (60 + (r.uniform(0, 200) if i == 3 else r.uniform(0, 16)), 620 + 54 * i), (W_ - 60, 620 + 54 * i), hx('#C9B78C'), 10)
    p[..., :3] *= np.concatenate([np.ones(p.shape[1] - 90), np.linspace(1, .78, 90)])[None, :, None]; write(p, 'In the beginning God created', fnt(FELL, 56), W_ / 2, 450, OLIVE); write(p, 'the heavens and the earth.', fnt(FELL, 56), W_ / 2, 512, OLIVE); return glue(c, p, (w + 90) / 2 - 14, (h + 90) / 2 - 10)
def rip(p):  # one sheet torn down the middle, two soft-edged halves
    h, w = p.shape[:2]; r = np.random.default_rng(6); y = np.arange(h); x = w / 2 + 15 * np.sin(y / 74 + 1) + 9 * np.sin(y / 27) + cv2.GaussianBlur(np.cumsum(r.normal(0, 1.6, h)).astype(np.float32)[:, None], (1, 9), 2)[:, 0] * .5; x -= x.mean() - w / 2; X = np.arange(w)[None]; o = []
    for sd in (-1, 1): q_ = p.copy(); e = (X - x[:, None]) * sd; q_[..., 3] *= np.clip(e + 5 * (sd > 0) + r.normal(0, .8, (h, 1)), 0, 1); b = np.clip(1 - np.abs(e - 7) / 9, 0, 1)[..., None]; q_[..., :3] = q_[..., :3] * (1 - .5 * b) + .5 * b * np.array(hx('#D9D0B8'), np.float32); o.append(q_)
    return o
def bubble2(lines, sz, col, tc, side, w, h): c = say_bubble(w, h, col, side); [glue(c, np.dstack([np.zeros((*m.shape, 3), np.float32) + np.array(tc, np.float32), m]).astype(np.float32), c.shape[1] / 2, h / 2 + 26 + (i - (len(lines) - 1) / 2) * sz * 1.08) for i, m in enumerate(ink_text(s, FT(sz)) for s in lines)]; return c
def label(w=190, h=150):  # an empty name card on its string
    c = np.zeros((h + 130, w + 60, 4), np.float32); x = (w + 60) // 2; cv2.line(c, (x, 0), (x, 96), (*hx('#EFE4C8'), 1), 5, cv2.LINE_AA); glue(c, torn(w, h, WHITE, .4, 6), x, 90 + h / 2); cv2.circle(c, (x, 104), 9, (*INK, 1), -1, cv2.LINE_AA); y = 90 + h / 2 + 12; m = ink_text('?', FT(96)); return glue(c, np.dstack([np.zeros((*m.shape, 3), np.float32) + np.array(RED, np.float32), m]).astype(np.float32), x, y)
def burst(r=320, n=18): return piece([((r if i % 2 else r * .84) * math.cos(math.pi * i / n), (r if i % 2 else r * .84) * math.sin(math.pi * i / n)) for i in range(2 * n)], RED, 9, .5)

def build():
    away = lambda s, t, side=1: fall(s, t, side); say = g['tell'] - .12
    # 1. a nervous note, and one word face down
    add(0, newspaper(), 540, 850, -2, d=-.10); shake = lambda k: (lambda q_: (lambda a: (a * 9 * math.sin(q_ * 61 + k), a * 8 * math.sin(q_ * 53 + 2 * k), a * 5 * math.sin(q_ * 47 + 3 * k), 1))(float(ease((q_ - g['nervous'] + .1) / .2) * ease((g['this'] - q_ + .1) / .25)) + .10))
    add(0, strip('Do Muslims pray to a', 104), 500, 218, -3, d=.08, lift=2); F9 = (YOU, ANT, FRA, LAL, YOU, FRA, ANT, FELL, YOU); C9 = ((WHITE, INK), (RED, WHITE), (STRAW, INK), (INK, WHITE), (AZ, INK), (WHITE, RED), (COB, WHITE), (hx('#F0C9B0'), INK), (OLIVE, WHITE)); x = 74.
    for i, ch in enumerate('different'): w = (112, 74, 92, 92, 108, 88, 108, 112, 84)[i]; h = 178 + 16 * ((i * 5) % 3); add(0, chip(ch, w, h, fnt(F9[i], 170), *C9[i]), x + w / 2, 434 + (-1) ** i * 9, (-5, 4, -3, 6, -4, 3, -6, 4, -3)[i], d=.10 + .01 * (i % 3), lift=2.2, move=shake(i)); x += w + 9
    for i, (ch, w, f, c, tc) in enumerate((('G', 262, YOU, COB, WHITE), ('o', 216, ANT, STRAW, INK), ('d', 226, FRA, WHITE, INK), ('?', 196, YOU, RED, WHITE))): add(0, chip(ch, w, 316, fnt(f, 330), c, tc), (180, 422, 648, 866)[i], 736 + (12, -10, 8, -6)[i], (-4, 3, -3, 6)[i], d=.13 + .01 * i, lift=2.8, move=shake(20 + i))
    A.turn(0, back(700, 500), name(700, 500, WHITE, 250, 150), 530, 1240, 2, g['this'], .5, d=.10, t=g['one'] - .35, how='down', lift=3.2)
    # 2. a dictionary page; an Arabic Bible
    c0 = g['christ'] - .55; add(1, torn(980, 1470, COB, 1.4, 12), 540, 860, 2, d=-.10); slip(add(1, strip('Short answer', 116, STRAW, INK), 340, 190, -4, d=.08, t=g['short'], lift=2.2), c0, -1300); slip(add(1, lexicon(), 540, 900, -1, d=.0, t=-9, lift=2.6), c0, -1300, 0, .6, -4); slip(A.ink(1, loop(512, 1392, 440, 80), g['arabic'] - .1, .55, RED, 14, d=.0), c0, -1300, 0, .6); slip(A.ink(1, [(145, 505), (240, 513), (345, 506), (440, 512)], g['god'] - .1, .3, RED, 15, d=.0), c0, -1300, 0, .6)
    add(1, oldbook(), 540, 980, 1, d=.0, t=c0 + .1, how='down', lift=3.2); add(1, strip('Arab Christians', 128), 420, 200, -3, d=.09, t=g['christ'] - .1, lift=2.2); add(1, strip('say it too.', 140, STRAW, INK), 640, 370, 3, d=.12, t=g['christ'] + .5, lift=2.6)
    f = fnt(AMB, 64); wd = lambda s: f.getlength(s, direction='rtl', language='ar'); X1 = 540 + 435 - 44 - 14; X0 = X1 - wd(LINE); L0 = X1 - wd('في البدء خلق ') - wd('الله') / 2; Y = 980 - 505 + 330 + 10; Yr = lambda x: Y + (x - 540) * math.tan(math.radians(1)); A.ink(1, [(X1, Yr(X1) + 66), (X1 - 260, Yr(X1 - 260) + 72), (X0 + 240, Yr(X0 + 240) + 64), (X0, Yr(X0) + 70)], g['first'], .5, STRAW, 13, d=.0); A.ink(1, loop(L0, Yr(L0) - 2, 66, 58), g['bible'] - .1, .4, RED, 9, d=.0); add(1, strip('Genesis 1:1, an Arabic Bible', 60, INK, WHITE, (26, 18), .4), 530, 1400, -2, d=.06, t=g['bible'] + .1, lift=1.4)
    # 3. the word that takes no ending
    add(2, torn(980, 1470, hx('#5F8C86'), 1.4, 12), 540, 860, -2, d=-.10); o_ = g['only'] - .15; e_ = g['english'] - .25; c_ = g['cannot'] + .25; big = add(2, name(620, 520, WHITE, 270, 110), 645, 1090, 1.5, d=.04, lift=3); slip(big, o_, -105, -300, .6, -1.5, 1.32)
    slip(add(2, strip('But it is', 116), 330, 270, -4, d=.08, t=A.st[2] + .05, lift=2), e_, -1200, 0, .5); slip(add(2, strip('a special word.', 146, STRAW, INK), 560, 480, 2, d=.11, t=g['special'], lift=2.6), e_ + .05, 1300, 0, .5); slip(add(2, strip('In English:', 100), 290, 230, -3, d=.08, t=g['english'], lift=2), o_ - .1, -1200)
    for i, (ch, f_, c, tc) in enumerate((('g', YOU, STRAW, INK), ('o', ANT, WHITE, INK), ('d', FRA, COB, WHITE))): slip(add(2, chip(ch, 158, 250, fnt(f_, 250), c, tc, dy=0), 150 + 168 * i, 520 + 8 * (-1) ** i, (-3, 2, -2)[i], d=.08, t=g['gods'] - .55 + .1 * i, lift=2.4), o_ - .1, -1300)
    def hop(x0, y0, x1, y1, sc): return lambda q_: (lambda u: ((x1 - x0) * u, (y1 - y0) * u - 90 * math.sin(math.pi * u), 26 * math.sin(math.pi * u), 1 + (sc - 1) * u))(float(ease((q_ - c_) / .55)))
    away(add(2, chip('s', 146, 228, fnt(YOU, 240), RED, WHITE), 660, 526, 4, d=.09, t=g['gods'] + .1, how='right', lift=2.6, move=hop(660, 526, 222, 960, .80)), g['noplural'] + .05, -1); ds = add(2, chip('dess', 420, 250, fnt(LAL, 250), AZ, INK), 800, 520, -2, d=.10, t=g['goddess'] + .15, how='right', lift=2.8, move=hop(800, 520, 222, 1190, .46)); away(ds, g['nofemale'], -1)
    away(add(2, strip('No plural.', 130), 540, 1480, -2, d=.12, t=g['noplural'], lift=2.4), g['nomale'] - .1, 1); away(add(2, strip('No male, no female.', 112), 540, 1480, 2, d=.12, t=g['nomale'], lift=2.4), o_, -1); add(2, strip('Only One.', 200, STRAW, INK, (54, 34)), 540, 1360, -2, d=.12, t=g['only'], lift=3)
    # 4. who is His family?
    w_ = g['wanted'] - .15; add(3, sky(1000, 1100, hx('#A9CBD2'), hx('#F1E3BC'), '#000000'), 540, 640, 1, d=-.10); add(3, torn(1100, 560, SAND, 1.2, 10), 540, 1350, -1, d=-.05); add(3, hill(700, 170, hx('#B7B06A'), 3), 260, 1060, 0, d=-.06); add(3, hill(620, 140, hx('#9FA45C'), 8), 860, 1075, 0, d=-.06)
    add(3, tree(980, 1130, 4), 540, 860, 0, d=-.02, t=w_, how='down', lift=2.4)
    for i, (x, y, r) in enumerate(((190, 590, 4), (430, 760, -3), (705, 640, 2), (880, 770, -4), (490, 470, 1))): sw = lambda q_, i=i: (0, 0, 3.4 * math.sin(q_ * 2 + i), 1); add(3, label(), x, y, r, d=.02, t=g['wanted'] + .30 + .13 * i, lift=2, move=sw)
    away(add(3, strip('So who is He?', 158), 520, 330, -3, d=.10, t=g['who'], lift=2.6), say - .1, -1)
    def hut(w, h, wall, door, win):  # a clay house cut from paper
        c = np.zeros((h + 60, w + 40, 4), np.float32); glue(c, piece([(0, 6), (w, 0), (w - 4, h), (5, h + 3)], hx(wall), 6, .8), w // 2 + 20, h // 2 + 30); glue(c, piece([(0, 0), (w + 26, 3), (w + 24, 26), (2, 24)], hx('#8A5B3C'), 3, .6), w // 2 + 20, 34)
        glue(c, piece([(0, 14), (30, 0), (60, 14), (62, 104), (0, 104)], hx('#5C3A26'), 4, .4), int(door * w) + 20, h - 24); [glue(c, piece([(0, 0), (34, 1), (34, 44), (1, 43)], hx('#4A3328'), 3, .3), int(q * w) + 20, 112) for q in win]; return c
    for i, (x, y, w0, h0_, c, d_, wn) in enumerate(((120, 1330, 230, 230, '#C98F5E', .66, (.28,)), (350, 1350, 210, 190, '#DDB07E', .30, (.70,)), (730, 1345, 220, 200, '#D2A070', .68, (.30,)), (960, 1325, 230, 250, '#BE8352', .34, (.22, .72)))): add(3, hut(w0, h0_, c, d_, wn), x, y, (-1.5, 1, -1, 1.5)[i], d=-.01, t=g['people'] + .16 * i, how='down', lift=1.4)
    away(add(3, bubble2(('Tell us about', 'your Lord.'), 104, WHITE, INK, -1, 640, 320), 380, 500, -3, d=.10, t=say, lift=2.6), w_, -1); away(add(3, bubble2(('Who is', 'His family?'), 112, STRAW, INK, 1, 600, 330), 690, 960, 3, d=.12, t=g['family'] - .4, lift=2.8), w_ + .05, 1); add(3, strip('Musnad Ahmad 21219', 42, INK, WHITE, (18, 12), .3), 540, 1490, 0, d=.02, t=g['prophet'], lift=.8, until=g['tree'] - .22)
    add(3, strip('They wanted', 104), 330, 190, -3, d=.12, t=g['wanted'], lift=2.2); add(3, strip('a family tree.', 128, RED, WHITE), 640, 1230, 2, d=.13, t=g['tree'] - .3, lift=2.6)
    # 5. four lines come down, are recited, and are said again simply
    add(4, sky(1010, 1560, hx('#1E3566'), hx('#5E7FA8'), '#000000'), 540, 870, 1, d=-.10); ys = [320 + 322 * i for i in range(4)]; tilt = (-.8, .6, -.5, .7)
    for i, y in enumerate(ys): add(4, torn(930, 286, WHITE, .9, 10), 540, y, tilt[i], d=.0, t=g['down'] + .12 + .30 * (3 - i), how='up', lift=2.6)
    away(add(4, strip('4 short lines', 136, STRAW, INK), 540, 1000, -3, d=.12, t=g['four'], lift=2.8), Q0 - .55, -1); en = ('Say, "He is Allah, [who is] One,', 'Allah, the Eternal Refuge.', 'He neither begets nor is born,', 'Nor is there to Him any equivalent."')
    for i, (s_, t) in enumerate((('قُلْ هُوَ ٱللَّهُ أَحَدٌ', .45), ('ٱللَّهُ ٱلصَّمَدُ', 3.95), ('لَمْ يَلِدْ وَلَمْ يُولَدْ', 7.10), ('وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ', 10.62))): add(4, quran(s_, 100), 540, ys[i] - 48, tilt[i], t=Q0 + t, how='', lift=0); add(4, V_ink(en[i], 46), 540, ys[i] + 84, tilt[i], t=Q0 + t, how='', lift=0, until=(g['heone'] - .4, g['needs'], g['child'] - .3, g['like'])[i] + .12)
    add(4, V_ink("Qur'an 112:1-4", 44, LIN), 540, 1492, 0, t=Q0 + .45, how='', lift=0)
    say5 = lambda s_, i, t, x=540, col=RED, tc=WHITE, **k: add(4, strip(s_, 72, col, tc, (30, 14), .5), x, ys[i] + 97, tilt[i] * 1.6, d=.02, t=t, lift=1.8, **k); say5('He is One.', 0, g['heone'] - .4); say5('Everyone needs Him.', 1, g['needs'], until=g['noone'] + .1); say5('He needs no one.', 1, g['noone'], col=COB); say5('No child.', 2, g['child'] - .3, 330); say5('No parent.', 2, g['parent'] - .3, 730, COB); say5('Nothing is like Him.', 3, g['like'])
    # 6. one sheet, torn; the edges fit
    add(5, torn(980, 1470, hx('#C9563A'), 1.4, 12), 540, 860, 2, d=-.10); j_ = g['our'] - .35; ha, hb = rip(torn(900, 600, WHITE, .8, 10))
    away(add(5, strip('The surprise', 156, STRAW, INK), 520, 330, -4, d=.10, t=g['surprise'], lift=2.6), g['quran'] - .15, -1); add(5, strip("The Qur'an tells Muslims", 88), 500, 230, -3, d=.09, t=g['quran'], lift=2.2); add(5, strip('to say to Jews and Christians', 74, INK, WHITE), 560, 372, 2, d=.11, t=g['jews'] - .35, lift=2.2); m_ = g['isone'] - .12
    def meet(sd, x=540, y=860):  # ink on a half turns about the middle of the sheet, with it
        def mv(q_): u = 1 - float(ease((q_ - m_) / .4)); a = math.radians(sd * 3.2 * u); X, Y = x - 540, y - 860; return sd * 46 * u + X * math.cos(a) - Y * math.sin(a) - X, sd * 16 * u + X * math.sin(a) + Y * math.cos(a) - Y, sd * 3.2 * u, 1
        return mv
    [add(5, h_, 540, 860, 0, d=.04, lift=3, move=meet(sd)) for h_, sd in ((ha, -1), (hb, 1))]; pt = lambda w_, z, c: (lambda m: np.dstack([np.zeros((*m.shape, 3), np.float32) + np.array(c, np.float32), m]).astype(np.float32))(np.pad(ink_text(w_, fnt(YOU, z)), 6))
    for w_, z, x, y, c, t, sd in (('our', 140, 302, 760, INK, g['our'], -1), ('God', 166, 306, 945, INK, g['our'] + .2, -1), ('your', 140, 778, 772, COB, g['your'], 1), ('God', 166, 774, 945, COB, g['your'] + .26, 1)): add(5, pt(w_, z, c), x, y, 0, d=.04, t=t, how='', lift=0, move=meet(sd, x, y))
    [add(5, tape(150, 54), 540 + dx, y, r, d=.05, t=m_ + .38 + .12 * i, lift=.4) for i, (dx, y, r) in enumerate(((-6, 630, 4), (4, 852, -5), (-4, 1085, 3)))]; add(5, strip('is one.', 210, STRAW, INK, (56, 32), .8), 540, 1325, -3, d=.12, t=g['isone'] + .1, lift=3.2); add(5, strip("From Qur'an 29:46", 48, INK, WHITE, (20, 13), .3), 540, 1515, 0, d=.04, t=g['your'], lift=.8)
    # 7. not new
    add(6, torn(980, 1470, hx('#3E6F74'), 1.4, 12), 540, 860, -2, d=-.10); b_ = burst(400); glue(b_, np.dstack([np.zeros((*(m := ink_text('NEW', FT(310))).shape, 3), np.float32) + np.array(WHITE, np.float32), m]).astype(np.float32), b_.shape[1] / 2, b_.shape[0] / 2); away(add(6, b_, 540, 830, -12, d=.06, lift=3), g['notnew'] + .62, 1); n_ = g['abraham'] - .55
    add(6, strip('Not a new God.', 124), 440, 215, -3, d=.10, t=g['notnew'], lift=2.4, until=n_ + .12); add(6, strip('The God of', 150), 390, 225, -3, d=.10, t=n_, lift=2.4)
    for i, (s_, t, c, tc, h_) in enumerate((('Abraham', g['abraham'], '#6E4A2E', LIN, 230), ('Moses', g['moses'], '#A87642', LIN, 230), ('Jesus', g['jesus'], '#DDBB7E', INK, 230), ('and you.', g['you'] - .2, '#E9BE4A', INK, 300))): p = torn(980, h_, hx(c), 1.2, 11); write(p, s_, fnt(YOU, 150 if i < 3 else 168), 520 if i < 3 else 535, h_ / 2 - 6, tc); add(6, p, 540, (475, 722, 969, 1262)[i], (-1.2, .9, -.8, 1.2)[i], d=.02 + .02 * i, t=t - .1, how='left' if i % 2 else 'right', lift=2 + .4 * i)
    A.ink(6, [(112, 372), (104, 600), (116, 850), (104, 1080), (110, 1330)], g['abraham'], g['you'] - g['abraham'] + .2, RED, 13, d=.09)
    A.end(hx('#24407F'), STRAW, RED); return A.L
if __name__ == '__main__': F.L = build(); F.main()
