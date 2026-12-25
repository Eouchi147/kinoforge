"""how-join: the two sentences, and the first steps after them. Every page is a door that swings open into the next room. Second ink: indigo.
The surprise: the two Arabic sentences are set on two white boards; when both are spoken, the boards turn out to be the two leaves of a door, and it opens."""
from more import *
inks(second='#45438A', paper='#F6EFE0', mat='#D99A3C', matline='#7A4A16'); MOVE = door; TURN = 1.0; S = Script('how-join', 15, hold={3: .7, 5: .5, 6: .5, 9: 2.0, 10: .5, 11: .4, 12: .4, 14: 1.2}); BODY = Body; Z = FLOOR; FILL[PANTS], DOT[PANTS] = hexa('#5C5A80'), hexa('#2C2B50')
MUD, MUDD, SKY, OUT = hexa('#DDBE8A'), hexa('#A97F45'), hexa('#CFE0DE'), hexa('#EFDDB2')
def leaf(p):
    """the page is the leaf of a door: a frame, two hinges on the left, a ring on the right"""
    q = rrect(22, 26, W - 22, HT - 26, 10); p.line(np.vstack([q, q[:1]]), 7, SAGE); [poly(p, rrect(-20, y - 62, 44, y + 62, 10), SAGE, 0) for y in (560, 1560)]; p.disc((1038, 1000), 27, SAGE); p.disc((1038, 1000), 20, PAPER); return p.disc((1038, 1000), 13, SAGE)
VA = lambda g: View(24 - 8 * g, 20 + 5 * g, 1180 - 735 * g, np.array([0, 0, .62]) * (1 - g) + np.array([.52, .35, .60]) * g, (540, 1260))
def rope(t0):
    """one rope: four turns round the post and two ends; t0 0 = tied, 1 = on the floor"""
    n = 340; u = np.linspace(0, 1, n); a = u * 4 * 2 * np.pi - np.pi / 2; R0, z0 = .150 + .004 * np.sin(a * 3), .60 + .20 * u + .012 * np.sin(a * 2); k = np.clip((t0 * 1.9 - u * .75) / .62, 0, 1); f = k * k; o = float(ease(np.clip(t0 * 1.6, 0, 1))); out = np.interp(k, [0, .25, 1], [0, .35, 1]); rg = np.sin(u * 9.3 + 1.1) * .055 + np.sin(u * 21) * .02
    R1 = .235 + rg + .05 * u; R = R0 * (1 - out) + R1 * out; z = z0 * (1 - f) + (.022 + .020 * (u * 4)) * f; c = np.stack([np.cos(a) * R + .03 * out * np.sin(u * 5), np.sin(a) * R - .03 * out, z], 1)
    def end(p0, s, d): m = 26; w = np.linspace(0, 1, m)[1:, None]; hang = p0 + np.concatenate([s * .035 * np.sin(w * 2.4), -.03 - .035 * w, -.30 * w - .02 * s * w], 1); fl = p0 * [1, 1, 0] + np.concatenate([s * .34 * w, -.10 * w - .06 * np.sin(w * 5) * s, 0 * w + .022], 1); q = float(ease(np.clip(t0 * 1.5 - .3, 0, 1))); return hang * (1 - q) + fl * q if d else hang
    return np.vstack([end(c[0], -1, 1)[::-1], c, end(c[-1], 1, 1)])
def knot(t0):
    a = np.linspace(0, 2 * np.pi, 90); q = np.stack([np.sin(a) + 2 * np.sin(2 * a), -np.sin(3 * a) * .9, np.cos(a) - 2 * np.cos(2 * a)], 1); g = float(np.clip(t0 * 2.6, 0, 1)); return q * (.0165 + .020 * g) + np.array([0, -.178 - .05 * g, .70 - .60 * float(ease(np.clip((t0 - .28) / .40, 0, 1))) ** 1.6])
def pillar(p, t, P):
    """a palm trunk that holds up the roof, a rope with nobody in it; then a line of footprints out to the palms, and back"""
    leaf(p); a1, a2, a3 = S.u(1), S.u(2), S.u(3); S.words(p, t, 236, size=118 if t < a1 - .1 else 104, src='palm trees'); g = soft(t, .7, a1 + 1.2); un = cl(t, a2 - 2.2, a2 - .5); v = VA(g); q = lambda e: v(np.asarray(e, float))[:, :2]; box = (66, 690, 1014, 1812)
    x0, x1, zt, wy = .56, 1.34, 1.26, 1.45
    def draw(p):
        poly(p, q([(-2.4, wy, 0), (3.2, wy, 0), (3.2, -2.6, 0), (-2.4, -2.6, 0)]), SANDC, 0); wall = q([(-2.4, wy, 0), (3.2, wy, 0), (3.2, wy, 3.0), (-2.4, wy, 3.0)]); shaded(p, wall, MUD, MUDD, light=(1, .4), depth=900, most=.30, pitch=11, line=6)
        rg = np.random.default_rng(3)
        for i in range(26): zz = .10 + .17 * (i % 13); xx_ = -1.6 + rg.uniform(0, 4.4); (xx_ + .3 < x0 or xx_ > x1 + .1 or zz > zt + .1) and p.line(q([(xx_, wy, zz), (xx_ + .22, wy, zz)]), 2.6, MUDD)
        o = q([(x0, wy, 0), (x1, wy, 0), (x1, wy, zt), (x0, wy, zt)])
        def outside(p):
            h = q([(x0, wy, .30)])[0, 1]; tint(p, (o[:, 0].min(), o[:, 1].min(), o[:, 0].max(), h), SKY); poly(p, [(o[:, 0].min() - 9, h), (o[:, 0].max() + 9, h - 12), (o[:, 0].max() + 9, o[:, 1].max() + 9), (o[:, 0].min() - 9, o[:, 1].max() + 9)], OUT, 4); k = v.k / 480; c = q([(.95, wy, .30)])[0]
            palmtree(p, c[0] + 112 * k, c[1] + 18 * k, 330 * k, .62 * k, -.10, 6 * np.sin(t * 1.3), seed=4); poly(p, ring(c + [6 * k, 56 * k], 82 * k, 0, 360, 48, 21 * k), hexa('#8FBFCB'), 5); [p.line(ring(c + [6 * k, 56 * k], r * k, 200, 330, 20, r * .24 * k), 3, WHITE) for r in (36, 60)]; palmtree(p, c[0] - 112 * k, c[1] + 44 * k, 390 * k, .72 * k, .10, 7 * np.sin(t * 1.3 + 1), seed=2)
        if g > .02: clip(p, o, outside); reveal = q([(x0, wy, 0), (x0, wy + .22, 0), (x0, wy + .22, zt), (x0, wy, zt)])
        p.line(np.vstack([o, o[:1]]), 9); lp = q([(x0 + .02, wy, 0), (x1 - .02, wy, 0), (x1 + .42, -.55, 0), (x0 + .30, -.75, 0)]); g > .1 and poly(p, lp, hexa('#FBF0CB'), 0, .75)
        out_ = track(bez((.16, -.42), (.85, -.72), (.84, 1.40), n=60), .235, .062); n = len(out_); k1 = cl(t, a2 + .3, a2 + 2.3) * (n + .5); back = track(bez((1.12, 1.40), (1.34, -.70), (.66, -1.02), n=60), .235, .062, -1); k2 = cl(t, a3 + .1, a3 + 1.6) * (len(back) + .5); prints(p, v, out_, MUDD, [soft(k1, i, i + .8) for i in range(n)], .185, 0.); prints(p, v, back, SAGE, [soft(k2, i, i + .8) for i in range(len(back))], .185, 0.)
        sh = q([(-.13, .02, 0), (.12, .10, 0), (-1.5, -1.05, 0), (-1.75, -.90, 0)]); poly(p, sh, MUDD, 0, .35)
        post(p, v, 0, 0, .125, 0, 2.6, THING, THING2, rings=8.5); draw_tube(p, v, rope(un), .0195, MAT, MAT2, turns=21, strands=2, n=14, bias=.55); draw_tube(p, v, knot(un), .0180, MAT, MAT2, turns=26, strands=2, n=12, bias=.55) if un < .66 else None
        with coloured(THING, hexa('#B98A57'), hexa('#6E4622')), coloured(THING2, hexa('#9A6B3C'), hexa('#4E3016')), coloured(MAT, hexa('#EBD9AE'), hexa('#A98B52')), coloured(MAT2, hexa('#B8985C'), hexa('#7A5E2E')): p.press(6.2 - g, 3.4 - .8 * g, k=v.k)
    boxed(p, box, draw)
TAGS = (((8, 2, 4), 'no god'), ((8, 4, 6), 'but God'), ((9, 2, 3), 'Muhammad'), ((9, 3, 5), 'Messenger|of God'))
def meaning(p, t, P):
    """an exploded view of a sentence: the parts come apart, and each says what it means"""
    leaf(p); a = S.u(5); S.words(p, t, 236, n=1, src='built on five', bottom=600); f = lambda z: ImageFont.truetype(str(H / AMIRI), z * 2); cx = 716
    for g, (y0, o, e_) in enumerate(((650, .35, a), (1190, a - .35, S.u(6) - 1.15))):
        c_ = float(np.clip((e_ - .5 - o) / 1.65, .3, 1)); k = soft(t, o + .55 * c_, o + 1.35 * c_); q0 = soft(t, o - .3, o + .1)
        if q0 <= 0: continue
        two = TAGS[2 * g:2 * g + 2]; txt = [' '.join(S.L[i].ar.split()[b:c]) for (i, b, c), _ in two]; w = [f(118).getlength(x, direction='rtl', language='ar') / 2 + 76 for x in txt]; ym = y0 + 250; kx = 1 - soft(k, .55, 1); tot = sum(w) + 6
        ax = [(cx, y0 + 6), (cx, y0 + 500)]; k > 0 and p.line(ax, 5, SAGE, k, dash=(16, 13), alpha=q0)
        for j in (0, 1):
            x0 = cx + (tot / 2 - w[0] / 2 if j == 0 else -tot / 2 + w[1] / 2) * .62 * kx; y = ym + (-130 if j == 0 else 130) * k; b = (x0 - w[j] / 2 * (1 - .38 * (1 - k)), y - 100, x0 + w[j] / 2 * (1 - .38 * (1 - k)), y + 100); z = int(118 * (1 - .38 * (1 - k))); under(p, x0 + 6, y + 14, w[j] * .9, 170, .22 * k * q0, 14); poly(p, rrect(b[0], b[1], b[2], b[3], 18), WHITE, 0, q0); poly(p, rrect(b[0], b[1], b[2], b[3], 18), WHITE, 6, q0); lo = f(z).getbbox(txt[j], direction='rtl', language='ar', anchor='ma'); p.text(txt[j], (x0, y - (lo[1] + lo[3]) / 4), z, INK, ar=True, anchor='ma', fnt=AMIRI, alpha=q0)
            m = soft(t, o + 1.25 * c_, o + 1.65 * c_)
            if m > 0: e = two[j][1].split('|'); p.line([(b[0] - 14, y), (b[0] - 14 - (b[0] - 14 - 436) * m, y)], 5, RED); p.disc((b[0] - 14, y), 9, RED); [p.text(x, (420, y + (i - (len(e) - 1) / 2) * 58), 60 if len(e) == 1 else 54, SAGE, 900, anchor='rm', alpha=m) for i, x in enumerate(e)]
def frame_door(p, v, y, a=0., lock=False):
    """a door frame on the ground with its leaf open; a = how far the leaf stands open"""
    w, h = .46, 1.98; [p.box(v, (s * (w + .05), y, Z + h / 2), (.10, .12, h), THING) for s in (-1, 1)]; p.box(v, (0, y, Z + h + .05), (2 * w + .32, .15, .11), THING); p.box(v, (0, y, Z - .012), (2 * w + .5, .34, .024), THING); c, s = np.cos(a), np.sin(a); V = np.array([(-w + r * 2 * w * c * 1. + d * s, y + r * 2 * w * s - .02 - d * c, Z + z) for r in (0, 1) for z in (.02, h) for d in (-.02, .02)]); Q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; T = np.array([t for a_, b, c_, d in Q for t in ((a_, b, c_), (a_, c_, d))], np.int32); [p.mesh(v, V, T[2 * i:2 * i + 2], THING2, shade=np.full(8, (.55, .55, .5, .8, .62, .86)[i])) for i in range(6)]
    hx = np.array([-w + .86 * 2 * w * c, y + .86 * 2 * w * s - .02, Z + 1.0]); n = np.array([s, -c, 0]); draw_tube(p, v, [hx + n * e + np.array([-c, -s, 0]) * f_ for e, f_ in ((.02, 0), (.07, .0), (.075, .01), (.075, .06), (.075, .11))], .014, MAT)
def lean_back(P):
    S_ = standing(P); S_['pitch'], S_['spine'], S_['neck'], S_['nod'] = -13., 0., 8., 2.; S_['root'] = np.array([0, .155, -.045]); S_['feet'] = {'L': (np.array([.10, -.20, P.j('foot.L')[2] + .012]), (.05, -1, .1), -9., 4., -9.), 'R': (np.array([-.10, -.02, P.j('foot.L')[2]]), (-.05, -1, .1), 0., -4.)}; put(P, S_)
    S_['hands'] = {q: (P.joint(f'upperarm01.{q}') + np.array([side(q) * .16, -.20, -.36]), (side(q), .8, -.2), palm(P, q, (side(q) * .30, -.75, .35), (0, -.6, -.9)), 1) for q in 'LR'}; S_['fingers'] = {q: (6., 8.) for q in 'LR'}; return S_
def pushing(P, y=.86):
    S_ = standing(P); S_['pitch'], S_['spine'], S_['neck'], S_['nod'] = 30., 4., -10., -8.; S_['root'] = np.array([0, y, -.085]); an = P.j('foot.L')[2]; b = ankle(P, y + .42, 32., -.11); S_['feet'] = {'L': (np.array([.11, y - .16, an]), (.05, -1, .1), 0., 4.), 'R': (b, (-.05, -1, .1), 32., -4.)}; put(P, S_)
    S_['hands'] = {q: (np.array([side(q) * .115, .385, .400]), (side(q) * .8, .3, -1), palm(P, q, (side(q) * .10, -.35, 1), (0, -1, -.25)), 1) for q in 'LR'}; S_['fingers'] = {q: (4., 5.) for q in 'LR'}; return S_
def marks_of(P):
    if not hasattr(P, 'marks'): P.marks = Marks(P)
    return P.marks
def choice(p, t, P):
    """pushed by somebody: no. On his own feet: yes"""
    leaf(p); d = S.L[7].t0 - S.L[6].t0; S.words(p, t, 236, n=2, src='no force'); v = View(58, 10, 440, (0, -.35, Z), (456, 1610)); h = d * .46; g = soft(t, h, h + .5); w = cl(t, h + .15, d + .3); clip(p, rrect(26, 30, W - 26, HT - 30, 10), lambda p: poly(p, on(v, [(-1.1, -2.6), (1.0, -2.6), (1.0, 2.6), (-1.1, 2.6)]), hexa('#EFE3C6'), 0))
    A = lean_back(P); nudge = .014 * np.sin(t * 9) * (1 - g); fr = lambda: (frame_door(p, v, -.66, 1.25),)
    with coloured(THING, hexa('#D8AE72'), hexa('#8A5A2A')), coloured(THING2, hexa('#8E8CC0'), hexa('#45438A')):
        B = walk(P, .25 + w * 1.55, .27); y = -1.24 * float(np.clip(w, 0, 1)); X = blend(A, B, soft(t, h, h + .45)) if g < 1 else B; X = shift(X, (0, y + nudge, 0))
        def both(q, two):  # one who pushes, his palms flat on the other's back: drawn into one picture, so that a body hides what is behind it
            frame_door(q, v, -.66, 1.25); f = []; put(P, X); P.only(q, v, *P.meshes); f.append(marks_of(P).see(P, q, v))
            if two:
                put(P, shift(pushing(P), (0, .012 * np.sin(t * 9) + .30 * g, 0))); ms = P.meshes[1], P.meshes[2]; ms[0].part, ms[1].part = WET, LINE2; FILL[WET], DOT[WET], FILL[LINE2], DOT[LINE2] = hexa('#C9C4B4'), hexa('#6E6A5A'), hexa('#8D897A'), hexa('#4E4B40'); P.only(q, v, *P.meshes); f.append(marks_of(P).see(P, q, v)); ms[0].part, ms[1].part = SHIRT, PANTS
            q.press(5.2, 3.3, k=v.k); [i() for i in f]
        c = p.C.copy(); both(p, g < 1)
        if 0 < g < 1: one = p.C; p.C = c; both(p, False); p.C = p.C * g + one * (1 - g)
    t < h + .3 and p.cross((900, 780), 74, cl(t, .7, 1.1)); t > h + .9 and p.tick((850, 850), 78, cl(t, h + .9, h + 1.3))
def boards(p, t, P):
    """each sentence on its own board; every word turns to full ink when it is said; then the boards open"""
    leaf(p); p.flush(); bare = p.C[:640].copy(); keep = S.now; S.now = range(7, 8); a, b = S.u(8), S.u(9); gone = soft(t, a - .5, a - .15); S.words(p, t, 236, n=3, src='Thumama', bottom=600); S.now = keep
    if gone > 0: p.flush(); p.C[:640] += (bare - p.C[:640]) * gone; p.text(S.of('Thumama'), (84, 158), 34, SAGE, 700, alpha=gone)  # the words to say get the place above the boards
    end = S.L[9].t1 - S.base; z = soft(t, end + .1, end + 1.7); f = lambda s: ImageFont.truetype(str(H / AMIRI), s * 2); X0, X1, Y0, Y1 = 128, 904, 690, 1590; xm = (X0 + X1) / 2
    for i, o in ((8, a), (9, b)):
        e = soft(t, o - .1, o + .3) * (1 - (soft(t, b - .5, b - .2) if i == 8 else 0))
        if e > 0: z_, L_ = fit(SOUND[S.L[i].ar], 864, 88, 2, low=60); p.text('|'.join(L_), (84, 250), z_, INK, 800, alpha=e); y_ = 250 + len(L_) * z_ * 1.05 + 30; z_, L_ = fit(S.L[i].en, 864, 60, 2, low=46); p.text('|'.join(L_), (84, y_), z_, SAGE, 800, alpha=e)
    if z > 0:
        def garden(p):
            h = 1130; tint(p, (X0, Y0, X1, h), hexa('#FBE9BE')); poly(p, [(X0 - 5, h), (X1 + 5, h), (X1 + 5, Y1 + 5), (X0 - 5, Y1 + 5)], OUT, 5); poly(p, [(xm - 26, h), (xm + 26, h), (xm + 210, Y1), (xm - 210, Y1)], WHITE, 5); poly(p, ring((xm, h), 120, 180, 360, 40), GOLD, 5); poly(p, [(X0, h), (X1, h), (X1, h + 6), (X0, h + 6)], INK, 0); palmtree(p, X0 + 118, h + 120, 380, 1.0, .10, seed=2); palmtree(p, X1 - 96, h + 170, 430, 1.05, -.12, seed=6); poly(p, ring((X0 + 175, h + 215), 118, 0, 360, 60, 30), hexa('#8FBFCB'), 5); [p.line(ring((X0 + 175, h + 215), r, 200, 330, 20, r * .25), 3.4, WHITE) for r in (54, 86)]
        clip(p, [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], garden)
    w1, w2 = take_words(S, 8), take_words(S, 9)
    for g, (i, x0, x1, sg, W_) in enumerate(((8, xm, X1, 1, w1), (9, X0, xm, -1, w2))):
        wd = S.L[i].ar.split(); rows = ((0, 2), (2, 4), (4, 6)) if i == 8 else ((0, 2), (2, 3), (3, 5)); q = Panel(); q.C[:] = WHITE * GRAIN; poly(q, [(x0, Y0), (x1, Y0), (x1, Y1), (x0, Y1)], None, 7); u = rrect(x0 + 24, Y0 + 26, x1 - 24, Y1 - 26, 12); q.line(np.vstack([u, u[:1]]), 4, SAGE); hx = xm + sg * 44; q.line(ring((hx, 1518), 22, 0, 360, 40), 8, SAGE)
        for r, (c, d) in enumerate(rows):
            y = Y0 + 190 + r * 230; sz = 92; full = ' '.join(wd[c:d]); tot = f(sz).getlength(full, direction='rtl', language='ar') / 2; bb = f(sz).getbbox(full, direction='rtl', language='ar', anchor='ra'); x = (x0 + x1) / 2 + tot / 2
            for n in range(c, d): on_ = soft(t, W_[n] - .05, W_[n] + .25); q.text(wd[n], (x, y - (bb[1] + bb[3]) / 4), sz, INK, ar=True, anchor='ra', fnt=AMIRI, alpha=.26 + .74 * on_); x -= f(sz).getlength(wd[n] + ' ', direction='rtl', language='ar') / 2
            m = soft(t, W_[c], W_[d]); m > 0 and q.line([((x0 + x1) / 2 + 120, y + 100), ((x0 + x1) / 2 - 120, y + 100)], 6, GOLD, m)
        cut = q.C[Y0 - 4:Y1 + 5, int(x0) - (4 if sg < 0 else 0):int(x1) + (5 if sg > 0 else 0)]; F = 2000.; th = np.radians(82 * z); wd_ = x1 - x0; X, Zz_ = wd_ * np.cos(th), wd_ * np.sin(th); hinge = X1 if sg > 0 else X0; ex = hinge - sg * X; fz = F / (F + Zz_); ex = (ex - xm) * fz + xm; h0, h1 = [(yy - 1140) * fz + 1140 for yy in (Y0 - 4, Y1 + 4)]
        quad = [(ex, h0), (hinge, Y0 - 4), (hinge, Y1 + 4), (ex, h1)] if sg > 0 else [(hinge, Y0 - 4), (ex, h0), (ex, h1), (hinge, Y1 + 4)]; p.C = warp2(cut, quad, p.C, 1 - .16 * np.sin(th)).astype(f32)
    p.line([(X0 - 10, Y1 + 8), (X0 - 10, Y0 - 12), (X1 + 10, Y0 - 12), (X1 + 10, Y1 + 8)], 20, INK); p.line([(X0 - 10, Y1 + 8), (X0 - 10, Y0 - 12), (X1 + 10, Y0 - 12), (X1 + 10, Y1 + 8)], 9, hexa('#D8AE72')); p.line([(60, Y1 + 12), (1000, Y1 + 12)], 7)
def stampthing(p, x, y, s=1.):
    """a rubber stamp with a wooden handle, standing on its pad"""
    under(p, x + 10, y + 6, 250 * s, 30 * s, .25, 12); shaded(p, np.vstack([ring((x, y - 262 * s), 62 * s, 180, 360, 30, 56 * s), bez((x + 62 * s, y - 262 * s), (x + 56 * s, y - 200 * s), (x + 30 * s, y - 176 * s), n=12), bez((x + 30 * s, y - 176 * s), (x + 26 * s, y - 130 * s), (x + 60 * s, y - 104 * s), n=12), bez((x - 60 * s, y - 104 * s), (x - 26 * s, y - 130 * s), (x - 30 * s, y - 176 * s), n=12), bez((x - 30 * s, y - 176 * s), (x - 56 * s, y - 200 * s), (x - 62 * s, y - 262 * s), n=12)]), hexa('#C9824A'), hexa('#6E3F17'), light=(-1, -.3), depth=90 * s); shaded(p, rrect(x - 118 * s, y - 106 * s, x + 118 * s, y - 34 * s, 10), hexa('#C9824A'), hexa('#6E3F17'), light=(-1, -.4), depth=150 * s); poly(p, rrect(x - 108 * s, y - 36 * s, x + 108 * s, y, 4), SAGE, 5)
def certificate(p, x, y, s=1.):
    under(p, x + 10, y + 16, 430 * s, 300 * s, .22, 16); poly(p, [(x - 230 * s, y - 160 * s), (x + 230 * s, y - 160 * s), (x + 230 * s, y + 160 * s), (x - 230 * s, y + 160 * s)], WHITE, 6); u = rrect(x - 206 * s, y - 136 * s, x + 206 * s, y + 136 * s, 6); p.line(np.vstack([u, u[:1]]), 5, GOLD); u = rrect(x - 192 * s, y - 122 * s, x + 192 * s, y + 122 * s, 4); p.line(np.vstack([u, u[:1]]), 2.4, SAGE); [p.line([(x - w * s, y - 62 * s + i * 46 * s), (x + w * s, y - 62 * s + i * 46 * s)], h * s, SAGE, alpha=.8) for i, (w, h) in enumerate(((96, 17), (140, 7), (140, 7)))]; c = np.array([x + 122 * s, y + 96 * s]); [poly(p, c + np.array([(-12, 20), (12, 20), (26, 104), (4, 86), (-14, 106)]) * [g * s, s], RED, 4.5) for g in (1, -1)]; a = np.linspace(0, 2 * np.pi, 49); poly(p, c + np.stack([np.cos(a), np.sin(a)], 1) * (46 + 6 * np.cos(a * 16))[:, None] * s, GOLD, 5); p.line(ring(c, 30 * s), 3.4)
def nametag(p, x, y, s=1.):
    """a badge on a ribbon, with no name on it"""
    p.line([(x - 120 * s, y - 250 * s), (x - 8 * s, y - 92 * s), (x + 8 * s, y - 92 * s), (x + 120 * s, y - 250 * s)], 26 * s, INK); p.line([(x - 120 * s, y - 250 * s), (x - 8 * s, y - 92 * s), (x + 8 * s, y - 92 * s), (x + 120 * s, y - 250 * s)], 16 * s, SAGE); under(p, x + 8, y + 40, 300 * s, 190 * s, .22, 14); poly(p, rrect(x - 160 * s, y - 60 * s, x + 160 * s, y + 140 * s, 22), WHITE, 6); poly(p, np.vstack([rrect(x - 160 * s, y - 60 * s, x + 160 * s, y + 2 * s, 21)]), SAGE, 6); poly(p, rrect(x - 26 * s, y - 100 * s, x + 26 * s, y - 40 * s, 8), hexa('#D9D2BC'), 5); p.line([(x - 110 * s, y + 92 * s), (x + 110 * s, y + 92 * s)], 5, SAGE, dash=(18, 12))
def plain(p, t, P):
    """three things nobody needs, and then an open door"""
    leaf(p); S.words(p, t, 236, src=None); d = S.L[11].t0 - S.L[10].t0; T = [.02, .20, .36, .66]; items = ((stampthing, (250, 1010), 1.0, (250, 850)), (certificate, (700, 1130), 1.0, (700, 1130)), (nametag, (290, 1420), .92, (290, 1440)))
    for i, (fn, at, s, c) in enumerate(items):
        o = d * T[i + 0]; k = grow(cl(t, .1 + i * .18, .5 + i * .18)) if t < .5 + i * .18 else 1.; C = p.C.copy(); k > .05 and fn(p, at[0], at[1] + (1 - k) * 40, s); a = cl(t, .1 + i * .18, .35 + i * .18); p.C = C * (1 - a) + p.C * a; x = cl(t, o + .55, o + .95)
        if x > 0: q = soft(x, 0, 1) * .55; r = {0: (110, 690, 392, 1036), 1: (452, 950, 956, 1330), 2: (112, 1180, 460, 1568)}[i]; m = p.C[r[1]:r[3], r[0]:r[2]]; p.C[r[1]:r[3], r[0]:r[2]] = m * (1 - q) + SHEET[r[1]:r[3], r[0]:r[2]] * q; p.cross(c, 118, x)
    k = soft(t, d * T[3], d * T[3] + .8)
    if k > 0:  # you are in: a small open door and two footprints on its step
        x0, x1, y0, y1 = 610, 880, 1370, 1730; poly(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], hexa('#FBE9BE'), 0, k); e = x0 + (x1 - x0) * (1 - .72 * k); poly(p, [(x0, y0), (e, y0 + 44 * k), (e, y1 - 44 * k), (x0, y1)], hexa('#8E8CC0'), 6, k); p.disc((e - 26, (y0 + y1) / 2), 9, INK, alpha=k); p.line([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], 14, INK, alpha=k); p.tick((790, 1560), 58, cl(t, d * T[3] + .7, d * T[3] + 1.05))
def wash_all(p, t, P):
    """a plain cut-out of a person: the water comes down over all of it, from the head to the toes"""
    leaf(p); S.words(p, t, 236, n=4, src='palm trees'); v = View(0, 3, 545, (0, 0, .10), (516, 1262))
    if not hasattr(P, 'outline'):
        A = standing(P); A['hands'] = {q: (np.array([side(q) * .375, 0., .02]), (side(q), .6, 0), palm(P, q, (side(q) * .28, -.05, -1), (0, -1, -.1)), 1) for q in 'LR'}; A['fingers'] = {q: (4., 6.) for q in 'LR'}; put(P, A); q = Panel(); q.C[:] = 0; P.sleeves(1); person(P, q, v, marks=False, outer=1, inner=0); P.sleeves(0); m = (q.C.sum(-1) > 0).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); n = 9; c = np.stack([np.convolve(np.r_[c[-n:, i], c[:, i], c[:n, i]], np.ones(2 * n + 1) / (2 * n + 1), 'same')[n:-n] for i in (0, 1)], 1); P.outline = c
    c = P.outline; y0, y1 = c[:, 1].min(), c[:, 1].max(); d = S.L[12].t0 - S.L[11].t0; k = soft(t, .55, d - .7); y = y0 - 6 + (y1 - y0 + 12) * k; under(p, 516, y1 + 6, 330, 24, .3, 14); poly(p, c + [7, 9], hexa('#D7C9A8'), 0); poly(p, c, WHITE, 0)
    def water(q): wv = np.linspace(200, 840, 60); poly(q, np.vstack([np.stack([wv, y + 9 * np.sin(wv * .035 + t * 7)], 1), [(840, y0 - 60), (200, y0 - 60)]]), BLUE, 0); [q.line([(x, y0 - 40 + (t * 640 + i * 211) % max(y - y0 + 40, 1) - 0), (x, y0 - 40 + (t * 640 + i * 211) % max(y - y0 + 40, 1) + 48)], 6, WHITE) for i, x in enumerate(range(330, 720, 34)) if y > y0 + 40]; q.line(np.stack([wv, y + 9 * np.sin(wv * .035 + t * 7)], 1), 5)
    clip(p, c, water); p.line(np.vstack([c, c[:1]]), 7); sx, sy = 516, 690; p.line([(sx, sy - 6), (sx, sy + 12), (W - 26, sy + 12)], 30, INK); p.line([(sx, sy - 6), (sx, sy + 12), (W - 26, sy + 12)], 20, WHITE); shaded(p, np.vstack([[(sx - 28, sy + 4)], [(sx + 28, sy + 4)], bez((sx + 28, sy + 4), (sx + 40, sy + 34), (sx + 128, sy + 44), n=12), [(sx + 128, sy + 62), (sx - 128, sy + 62)], bez((sx - 128, sy + 44), (sx - 40, sy + 34), (sx - 28, sy + 4), n=12)]), SAGE, hexa('#22214F'), depth=80)
    if t > .3:
        for i in range(17): x = sx - 116 + i * 14.5; u = (t * 1.7 + i * .377) % 1; dx = (x - sx) * (1 + .55 * u); yy = sy + 74 + u * (y0 - sy - 74 + 90); (yy < y0 + 30 or abs(dx) > 70) and p.line([(sx + dx, yy), (sx + dx * 1.02, yy + 26)], 6, BLUE)
    k >= .98 and p.tick((880, 900), 78, cl(t, d - .75, d - .4))
def stairs(p, t, P):
    """five steps; the second is the prayer, and the light is on it"""
    leaf(p); S.words(p, t, 236, n=5, src='one after the other'); d = S.L[13].t0 - S.L[12].t0; v = View(122, 15, 385, (0, -1.10, Z + .60), (550, 1350)); k = soft(t, .7, d - 1.0); hs, dp, n = .185, .46, 5; w = .92; clip(p, rrect(26, 30, W - 26, HT - 30, 10), lambda p: poly(p, on(v, [(-1.1, 2.2), (1.0, 2.2), (1.0, -5), (-1.1, -5)]), hexa('#EFE3C6'), 0))
    for i in range(n - 1, -1, -1):  # the far, high ones first
        y = -.05 - i * dp; lit = i == 1; on1 = soft(t, .5, 1.1); c = mix(hexa('#DDD6C2'), hexa('#FBE3A6'), on1) if lit else (GOLD if i == 0 else hexa('#DDD6C2')); 
        with coloured(THING, c, c * .72): p.box(v, (0, y - dp / 2, Z + hs * (i + 1) / 2), (w, dp, hs * (i + 1)), THING); p.press(5, 3.2, k=v.k)
        if lit: q = [(-.36, y - .07), (.36, y - .07), (.36, y - dp + .07), (-.36, y - dp + .07)]; poly(p, on(v, q, Z + 2 * hs), FILL[MAT], 5, on1); q = [(-.29, y - .12), (.29, y - .12), (.29, y - dp + .12), (-.29, y - dp + .12)]; poly(p, on(v, q, Z + 2 * hs), WHITE, 3, on1)
        e = v(np.array([[w / 2, y - dp / 2, Z + hs * (i + 1) - .095]]))[0]; p.text(str(i + 1), (e[0], e[1]), 50, INK, 900, anchor='mm')
    # one figure, from the first step to the second
    u = k; an = P.j('foot.L')[2]; h1, h2 = hs, 2 * hs; ya, yb = -.05 - dp * .42, -.05 - dp * 1.5; A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; f1, f2 = float(ease(np.clip(u / .5, 0, 1))), float(ease(np.clip((u - .5) / .5, 0, 1))); B = {'R': f1, 'L': f2}; body = float(ease(np.clip((u - .22) / .58, 0, 1))); F = {}
    for q in 'LR': g = B[q]; yy = ya + (yb - ya) * g; zz = h1 + (h2 - h1) * float(ease(np.clip(g * 1.6, 0, 1))) + .07 * np.sin(np.pi * g); F[q] = (np.array([side(q) * .095, yy, an + zz]), (side(q) * .1, -1, .15), 18 * np.sin(np.pi * g) * (1 - g), side(q) * 4., 18 * np.sin(np.pi * g) * (1 - g))
    yr = ya + (yb - ya) * body; zr = h1 + (h2 - h1) * body - .035 * np.sin(np.pi * body); A = shift(A, (0, yr, zr)); A['feet'] = F; A['pitch'] = 7 * np.sin(np.pi * body); P.ground = None; put(P, A); person(P, p, v, outer=4.8, inner=3.0, marks=False); P.ground = FLOOR + .003; u >= 1 and p.tick((880, 830), 74, cl(t, d - .95, d - .6))
def notebook(p, t, P):
    """an old book, every page full of counted and crossed out marks; a clean leaf turns over it"""
    leaf(p); a = S.u(14); S.words(p, t, 236, size=120 if t < a - .1 else 104, src=None if t < a - .1 else 'wipes out'); x0, x1, y0, y1 = 150, 900, 700, 1720; g = soft(t, a + .5, a + 2.1); under(p, 530, 1230, 770, 1030, .35, 26)
    def old(p):
        poly(p, rrect(x0 - 26, y0 - 20, x1 + 20, y1 + 22, 18), hexa('#5A3A22'), 7); [p.line([(x1 + 2 + i * 4, y0 + 6), (x1 + 2 + i * 4, y1 - 4)], 2, hexa('#D9C79C')) for i in range(4)]; shaded(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], hexa('#EBDCB4'), hexa('#C0A568'), light=(-1, -.4), depth=900, most=.36, line=5); rg = np.random.default_rng(12); yy = y0 + 74
        r = 0
        while yy < y1 - 40:
            x = x0 + 66
            while x < x1 - 120:
                n = int(rg.integers(3, 6)); [p.line([(x + i * 19 + rg.uniform(-3, 3), yy - 30 + rg.uniform(-5, 5)), (x + i * 19 + rg.uniform(-5, 5), yy + 30 + rg.uniform(-5, 5))], 5, hexa('#3B3550')) for i in range(min(n, 4))]; n > 4 and p.line([(x - 12, yy + 20), (x + 72, yy - 20)], 5, hexa('#3B3550')); rg.uniform() < .42 and p.line([(x - 16, yy - 26 + rg.uniform(0, 40)), (x + 84, yy - 20 + rg.uniform(0, 40))], 9, RED, alpha=.8); x += 112 + rg.uniform(0, 22)
            yy += 96; r += 1
        for c in ((330, 1310, 40), (716, 930, 52), (640, 1560, 30)): b = np.linspace(0, 2 * np.pi, 40); poly(p, np.stack([c[0] + np.cos(b) * c[2] * (1 + .22 * np.sin(b * 3 + c[2])), c[1] + np.sin(b) * c[2] * (1 + .18 * np.cos(b * 4))], 1), hexa('#3B3550'), 0, .88)
    keep = p.C.copy(); old(p)
    if g > 0:
        q = Panel(); q.C[:] = WHITE * GRAIN; [q.line([(x0 + 4 + i * 6, y0), (x0 + 4 + i * 6, y1)], 2, hexa('#E5DCC4')) for i in range(3)]; q.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 6); q.text('Today', (x1 - 44, y0 + 40), 60, SAGE, 900, anchor='ra'); page = q.C[y0 - 3:y1 + 4, x0 - 3:x1 + 4]; F = 2600.; th = np.radians(180 * (1 - g)); w = x1 - x0; Xe = x0 + w * np.cos(th); Zz_ = -w * np.sin(th) * .30; f = F / (F + Zz_); cy = (y0 + y1) / 2; ex = (Xe - 540) * f + 540; h0, h1 = cy + (y0 - 3 - cy) * f, cy + (y1 + 4 - cy) * f; sh = np.clip(1 - np.abs(np.arange(W) - ex) / 260, 0, 1) * .35 * np.sin(np.pi * g); m = np.zeros((HT, W), f32); m[y0:y1, x0:x1] = 1; p.C = p.C * (1 - (m * sh[None])[..., None])
        front = np.cos(th) > 0; im = page if front else page[:, ::-1] * .96; quad = [(x0 - 3, y0 - 3), (ex, h0), (ex, h1), (x0 - 3, y1 + 4)] if front else [(ex, h0), (x0 - 3, y0 - 3), (x0 - 3, y1 + 4), (ex, h1)]; p.C = warp2(im if front else np.broadcast_to(WHITE * .95, page.shape).astype(f32) * GRAIN[:page.shape[0], :page.shape[1]], quad, p.C, 1 - .22 * np.sin(th)).astype(f32); g < .995 and p.line([quad[0], quad[1], quad[2], quad[3], quad[0]], 5)
STEPS = S.steps([(0, pillar), (4, meaning), (6, choice), (7, boards), (10, plain), (11, wash_all), (12, stairs), (13, notebook)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): leaf(p); return K.COVER(p)
