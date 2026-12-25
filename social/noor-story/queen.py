from storyplaces import *
begin('queen', ['The palace with', 'a floor of glass'], ("Read it in the Qur'an, 27:22 to 44", 'اقرأها في سورة النمل'), verse={1: dict(part='027030x', a=.4, b=17.8, ar='0-2 3-7 8-10 11-12', en=['Indeed, it is from Solomon, and indeed, it reads:', '“In the name of Allah, the Entirely Merciful,', 'the Especially Merciful, Be not haughty with me', 'but come to me in submission [as Muslims].”'], ref="Qur'an 27:30-31")})
def court(e, u, k=0., day=.85, up=2.4, hz=600, w=2.55, z0=.2, z1=20.5, door=1., fish=True):  # a hall whose floor, from wall to wall between the pillars, is water; k: how clearly one sees that glass lies over it
    view = lambda g: (heaven(g, None, .95, f.t, .4, seed=121), g.fill([(-9, 900), (W + 9, 880), (W + 9, Hh), (-9, Hh)], .95, edge=0)); V = greathall(e, day=day, door=door, t=f.t, up=up, hz=hz, view=view); Z = V.f * V.y / np.maximum(1., yy - V.hz); X = (xx - W / 2) * Z / V.f; m = (np.abs(X) < w) & (Z < z1) & (yy > V.hz + 5)
    a = np.sin(3.1 * Z + 1.6 * np.sin(1.7 * X + 1.1 * u) + 2.1 * u); b = np.sin(2.3 * X + 1.3 * np.sin(1.4 * Z - .9 * u) - 1.3 * u); c = np.abs(a + b) / 2; t = .44 + .10 * a + .10 * b + .55 * np.clip(1 - 5 * c, 0, 1) * np.exp(-Z / 9) + .34 * np.exp(-(X / (.9 + .1 * a)) ** 2) * np.exp(-((Z - z1) / 11) ** 2)
    e.t[m] = np.clip(t * day * 1.1, .05, 1.03)[m]; e.v[m] = (yy + 7 * np.sin(2.2 * X + 1.2 * u + a) * np.clip(6 / Z, .2, 2) + 3 * b)[m]; e.o[m] = 0; e.w[m] = 0
    for s in (-1, 1): quad(e, V, [(s * w, z0 + 1.6, .0), (s * (w + .26), z0 + 1.6, 0), (s * (w + .26), z1, 0), (s * w, z1, 0)], .95 * day, lambda X, Y: Y, 4)
    quad(e, V, [(-w, z1, 0), (w, z1, 0), (w, z1 + .3, 0), (-w, z1 + .3, 0)], .95 * day, None, 3)
    if fish:
        for i, (x, z, s) in enumerate(((-1.2, 4.6, .62), (.7, 6.0, .5), (1.7, 4.2, .55), (-.4, 8.5, .5))): x = x + .5 * math.sin(u * .5 + i * 2); X_, Y_, k_ = V.xy(x, z); lay(e, fishy(1), X_, Y_, 170 * k_ / 260 * s * 1.3, rot=(12, -30, 170, 20)[i] + 8 * math.sin(u * .9 + i), sq=.42, lit=.62)
    if k > .01:
        for z in np.arange(3.2, z1, 1.55): A, B = V.xy(-w, z, .02), V.xy(w, z, .02); e.line([A[:2], B[:2]], max(2, int(.03 * A[2])), int(235 * k))
        for x in (-w / 3, w / 3): A, B = V.xy(x, 2.1, .02), V.xy(x, z1, .02); e.line([A[:2], B[:2]], 4, int(235 * k))
        j = np.floor(X / (w / 1.5) + 50) * 7 + np.floor(Z / 1.55) * 3; q = np.exp(-(((X * 1.4 + (Z - 3.2) * .8 + j * .37 - .25 * u) % 3.3 - 1.6) / .16) ** 2) * m * np.exp(-Z / 13); e.t = np.clip(e.t + k * .75 * q, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .5 * k * q).astype(np.float32)
    return V
def below(e, u, sun=0., brk=0., panes=1., calm=0.):  # straight down through the glass: the water runs, the light of the sun lies on it in pieces
    g = 1 - .6 * calm; a = np.sin(yy / 46 + 1.5 * np.sin(xx / 120 + 1.1 * u) + 1.7 * u); b = np.sin(xx / 95 + 1.4 * np.sin(yy / 80 - .8 * u) + 1.2 * u); e.t = (.46 + .24 * calm + (.11 * a + .10 * b) * g + .42 * g * np.clip(1 - 5 * np.abs(a + b) / 2, 0, 1)).astype(np.float32); e.v = (yy + 13 * g * np.sin(xx / 88 + 1.2 * u + a) + 4 * NZ).astype(np.float32)
    if sun:
        d = brk * 150 * np.sin(yy / (30 - 12 * brk) + 2.6 * u + 1.2 * np.sin(yy / 13.)) + 9 * np.sin(yy / 24 + 3 * u); r = np.sqrt((xx - 540 - d) ** 2 + (yy - 760) ** 2); hole = brk * (np.sin(yy / 19. + 4 * u) > .55 - .8 * brk); m = np.clip((215 - r) / 7, 0, 1) * (1 - hole) * sun; e.t = np.clip(e.t * (1 - m) + 1.03 * m, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .85 * m).astype(np.float32)
    for y in (-60, 330, 720, 1110, 1500, 1890): panes and e.line([(-9, y), (W + 9, y)], 9, int(215 * panes)); panes and e.fill([(-9, y + 7), (W + 9, y + 7), (W + 9, y + 13), (-9, y + 13)], 1.02, edge=0)
    for x in (150, 540 + 390, 540): panes and e.line([(x, -9), (x, Hh + 9)], 9, int(215 * panes))
    q = np.exp(-(((xx * 1.0 + yy * .8 + 160 * np.floor(xx / 390 - .38) - 14 * u) % 780 - 390) / 22) ** 2) * panes; e.t = np.clip(e.t + .5 * q, 0, 1.03).astype(np.float32)
def letter_(e, x, y, h, rot=0., lit=1., shade_=True): put(e, paper_(), x, y, h=h, rot=rot, mid=True, lit=lit, sh=.7 if shade_ else 0)
def desk(e, u, k=1., day=.62, spears=0.):  # a long table in the council room, the open letter on it, empty chairs behind
    room(e, .30, 1120, lamp=(540, 900, 620, 1.05), t=f.t, seed=122, bricks=False, floor=.4)
    if spears > .01:
        m = np.zeros((Hh, W), np.uint8)
        for i in range(8): x = 70 + 135 * i + 7 * math.sin(f.t * .8 + i); h = 250 + 60 * ((i * 5) % 3); cv2.line(m, (int(x), 1120), (int(x + 16), int(h + 90)), 255, 15); cv2.fillPoly(m, [np.int32([(x + 16, h - 60), (x + 44, h + 40), (x + 18, h + 104), (x - 10, h + 40)])], 255)
        m = cv2.GaussianBlur(m, (0, 0), 6).astype(np.float32) / 255 * (yy < 1120) * spears; e.t = (e.t * (1 - .78 * m)).astype(np.float32)
    [put(e, prop('chair'), x, 1130, h=430, lit=.62, flip=x > 540) for x in (150, 400, 680, 930)]; e.fill([(-9, 1080), (W + 9, 1080), (W + 9, 1290), (-9, 1290)], .50, lambda X, Y: Y + 4 * np.sin(X / 90) + 3 * np.sin(X / 23), edge=6); e.fill([(-9, 1290), (W + 9, 1290), (W + 9, 1340), (-9, 1340)], .22, edge=5)
    a, b = 1118, 1268; T = lambda p, q: (540 + (p - .5) * (430 + 150 * q), a + (b - a) * q); mid = .5; top = mid - .5 * k; e.fill([(x + 10, y + 10) for x, y in (T(0, top), T(1, top), T(1, 1), T(0, 1))], .1, soft=8); e.fill([T(0, mid), T(1, mid), T(1, 1), T(0, 1)], .97, lambda X, Y: Y + X * .1, edge=5)
    if k < 1: s = math.cos(math.pi * k); P = [T(0, mid), T(1, mid), (T(1, mid)[0] + 14 * (1 - abs(s)), T(1, mid)[1] + (T(1, 1)[1] - T(1, mid)[1]) * s - 120 * (1 - abs(s))), (T(0, mid)[0] - 14 * (1 - abs(s)), T(0, mid)[1] + (T(0, 1)[1] - T(0, mid)[1]) * s - 120 * (1 - abs(s)))]; k > .5 and e.fill(P, .92, lambda X, Y: Y + X * .1, edge=5)
    else: e.fill([T(0, 0), T(1, 0), T(1, mid), T(0, mid)], .98, lambda X, Y: Y + X * .1, edge=5)
    n = [.14, .28, .42, .60, .74]; [e.line([T(.12, q), T(.88 if q < .7 else .55, q)], 4, 190) for q in n if (q > mid or k > .97)]
    if k <= .5: s = math.cos(math.pi * k); P = [T(0, mid), T(1, mid), (T(1, 1)[0], T(1, mid)[1] + (T(1, 1)[1] - T(1, mid)[1]) * s - 120 * (1 - s)), (T(0, 1)[0], T(0, mid)[1] + (T(0, 1)[1] - T(0, mid)[1]) * s - 120 * (1 - s))]; e.fill(P, .93, lambda X, Y: Y - X * .1, edge=5); k < .06 and (e.fill(arc(540, 1252, 40, 22, 0, 6.283, 30), .24, edge=5), e.fill(arc(540, 1249, 27, 14, 0, 6.283, 30), .4, edge=3))
def highwin(e, V, s=1): quad(e, V, [(s * 5.95, 10., 4.3), (s * 5.95, 12.2, 4.3), (s * 5.95, 12.2, 6.3), (s * 5.95, 10., 6.3)], 1.03, lambda X, Y: Y, 6)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    V = greathall(e, day=.86, t=f.t, throne=True, up=2.3, hz=600); highwin(e, V); q = since('fell'); P = np.array(curve([(1010, 330), (840, 420), (640, 380), (420, 330), (150, 250), (-200, 120)], 80, False)); p = P[int(79 * min(1., u / 4.6))]; g = min(1., max(0., q / 1.5))
    t0 = f.t - u; x0, y0 = P[int(79 * min(1., max(0., (at('fell') - t0) / 4.6)))]
    if g < 1: x, y = (p[0] - 70, p[1] + 50) if q <= 0 else (x0 - 70 + 90 * math.sin(3.6 * g) + .9 * g * (610 - x0), y0 + 50 + (1225 - y0 - 50) * g ** 1.5); put(e, rolled(), x, y, h=54 + 34 * g, rot=(0 if q <= 0 else 540 * g), mid=True, lit=1.1, sh=0)
    else: k = min(1., (q - 1.5) / .8); put(e, rolled(), 510 - 60 * (1 - (1 - k) ** 2), 1240, h=88, rot=180 + 8 * (1 - k), mid=True, lit=1.1)
    p[0] > -190 and put(e, hoopoe(int(f.t * 7) % 2), p[0], p[1], h=210, mid=True, lit=1., sh=0)
@pic(push=(1, 1.04, 540, 850))
def _(e, u): desk(e, u, e_((u - .5) / 1.6))
@pic(push=(1.04, 1.08, 540, 850))
def _(e, u): desk(e, u, 1., spears=on('proud', 1.2, -.6))
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    P = chart(e, 45.3, 17.7, 122); a = P(45.33, 15.42); L = [(-250, -150), (-90, -240), (120, -210), (270, -70), (230, 130), (20, -420), (-190, 120)]; b = on('sends', 1.6, -1.2); spot(e, *a); label('Sheba', a[0], a[1] + 84, 64, min(1., u / .7), side='c', ar='سبأ')
    for i, (x, y) in enumerate(L): k = np.clip(b * 8 - i, 0, 1); k < 1 and put(e, guard(), a[0] + x, a[1] + y - 60 * k, h=112 * (1 - k) + .01, lit=1.)
    g = np.clip(b * 3 - 1.6, 0, 1); w = e_(since('waits', -.8) / 2.6) if since('waits', -.8) > 0 else 0.; C = np.array([(a[0], a[1] - 30), (a[0] - 50, a[1] - 260), (a[0] - 170, a[1] - 480), (a[0] - 240, -80)]); C = np.array(curve([tuple(q) for q in C], 60, False)); g > .02 and [e.line(C[i:i + 2], 7, 220) for i in range(0, 58, 3)]; q = C[int(59 * w * .8)]; g > .02 and put(e, giftbox(), q[0], q[1] + 44, h=120 * g, lit=1.05)
@pic(push=(1.03, 1, 540, 800))
def _(e, u):
    P = chart(e, 40.6, 23.4, 47); a, b = P(45.33, 15.42), P(35.23, 31.78); C = np.array(curve([b, P(36.6, 28.6), P(39.0, 24.6), P(42.6, 19.6), P(44.2, 17.0), a], 120, False)); [e.line(C[i:i + 3], 6, 210) for i in range(0, 117, 5)]; [spot(e, *q) for q in (a, b)]; label('Sheba', a[0] + 34, a[1] + 14, 54, ar='سبأ'); label('Jerusalem', b[0] + 34, b[1] - 6, 54, ar='القدس'); k = e_((u - .2) / 3.4); q = C[int(119 * k)]; put(e, giftbox(), q[0], q[1] + 34, h=96, lit=1.05); route(e, [tuple(p) for p in C[::-7]], on('goes', 2.4, -.9), 11)
def chair_(e, V, z, k, new, day=.95):  # the great seat, a cloth that slides off it, one row of its stones another colour than before
    X, Y, s = V.xy(0, z); h = 4.0 * s; [quad(e, V, [(-2.4 + .4 * i, z - 1.1 + .4 * i, .22 * i), (2.4 - .4 * i, z - 1.1 + .4 * i, .22 * i), (2.4 - .4 * i, z - 1.1 + .4 * i, .22 * i + .22), (-2.4 + .4 * i, z - 1.1 + .4 * i, .22 * i + .22)], .62, lambda X, Y: Y, 4) or quad(e, V, [(-2.4 + .4 * i, z - 1.1 + .4 * i, .22 * i + .22), (2.4 - .4 * i, z - 1.1 + .4 * i, .22 * i + .22), (2.4 - .4 * i, z + 1.4, .22 * i + .22), (-2.4 + .4 * i, z + 1.4, .22 * i + .22)], .95, lambda X, Y: Y, 3) for i in range(2)]; Y -= .44 * s; put(e, prop('throne'), X, Y, h=h, lit=1.05)
    for j, y in enumerate((.90, .66, .42)):
        for i in range(-2, 3): c = (X + i * .085 * h, Y - y * h); n = new if j == 1 else 0.; e.fill(arc(*c, .024 * h, .024 * h, 0, 6.283, 22), .98 - .9 * n, edge=4); g = np.exp(-((xx - c[0]) ** 2 + (yy - c[1]) ** 2) / (2 * (.022 * h) ** 2)); e.w = np.maximum(e.w, .9 * (1 - n) * g).astype(np.float32)
    if k < 1:
        d = k * 1.02 * h; w = .40 * h + .22 * h * k; T = Y - 1.04 * h + d; n = np.linspace(-1, 1, 25); bot = [(X + q * w * (1.18 + .3 * k), Y + 12 + 10 * math.sin(q * 11)) for q in n[::-1]]; top = [(X + q * w * .72, T + (abs(q) ** 3) * .20 * h * (1 - k) + 9 * math.sin(q * 7 + 5 * k)) for q in n]; e.fill(top + bot, lambda A, B: .74 + .20 * np.sin((A - X) / (.045 * h) + 1.2 * np.sin((B - T) / (.3 * h))), lambda A, B: (A - X) * 1.1 + B * .3 + 10 * np.sin(B / 60), edge=6)
@pic(push=(1, 1.10, 540, 800))
def _(e, u):
    V = greathall(e, day=.80, t=f.t, up=1.9, hz=700, door=0.); k = min(1., max(0., since('throne', -.5) / 1.5)); chair_(e, V, 8.2, k * k, on('changed', 1.2, -.4)); dust(e, 540, 1240, 900, 90, .4 * math.sin(math.pi * min(1., max(0., since('throne', .7) / 2.6))), 4)
@pic(push=(1, 1.09, 540, 900))
def _(e, u): court(e, u, on('glass', 1.1, -.2))
@pic(push=(1, 1.05, 540, 760))
def _(e, u): below(e, u, 1., .75 * on('sure~2', 2.4, -.6))
@pic(push=(1.12, 1, 540, 760))
def _(e, u): below(e, u * .5, 0., 0., 1., 1.); letter_(e, 540, 730, 760, rot=-7)
@pic(push=(1, 1.04, 540, 760))
def _(e, u):
    e.t = (.95 + .03 * NZ - .20 * np.clip((np.hypot(xx - 480, yy - 700) - 620) / 700, 0, 1)).astype(np.float32); e.v = (yy + 7 * np.sin(xx / 130) + 3 * NZ).astype(np.float32); [e.line([(110, y), (970, y + 4)], 4, 90) for y in (300, 420, 540, 1010, 1130, 1250)]; label('with', 540, 800, 330, on('with', .7, -.3), side='c', it=False)
    k = since('stood', -.6) / 3.; p = hoopoe(int(f.t * 6) % 2)
    if 0 < k < 1: m = np.zeros((Hh, W), np.uint8); [cv2.fillPoly(m, [np.int32(q)], 255) for P_, _, wd in p.at(1300 - 1750 * k, 560 + 120 * math.sin(3 * k), 1.5, 6, False) if not wd for q in P_]; m = cv2.GaussianBlur(m, (0, 0), 9).astype(np.float32) / 255; e.t = (e.t * (1 - .55 * m)).astype(np.float32)
finish()
