from storyplaces import *
begin('makkah', ['The day he could', 'have taken revenge'], ('Read it in Sahih al-Bukhari, 4287', 'اقرأها في صحيح البخاري'))
G = lambda X, Z: X * 0.
hm = lambda X, Z: dem(X, Z, 'makkah', look=20, rough=3)
def valley(e, day, up=120, hz=560, sun=(-.7, .4, -.3), tone=(.06, 1.), east=0, z=-1700, f_=1500, **q): V = View(east, ground(hm, east, z) + up, z, 0, hz, f_); heaven(e, V, day, f.t, .5, seed=7, **q); land(e, V, hm, sun=sun, near=20, far=16000, haze=14000, tone=tone); return V
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    def A(e): room(e, .52, 1200, win=(840, 520, 120, 170), day=.7, seed=4); bowl(e, 420, 1340, 210, 1.); [e.fill(arc(420 + 40 * i - 60, 1192 + 6 * (i % 2), 26, 9, .5 * i, .5 * i + 6.283, 20), .4, edge=2) for i in range(4)]
    def B2(e): soil(e, .84, .0, 30, 4); put(e, prop('chain'), 500, 640, h=190, rot=28, mid=True); put(e, prop('chain'), 620, 900, h=190, rot=-17, mid=True); put(e, stick(), 300, 880, h=760, rot=38, mid=True)
    def C(e): V = View(0, 1.7, .4 * u, 0, 720, 1350); heaven(e, V, .10, f.t, .3, stars=1., seed=5, moon=(260, 260)); flat(e, V, tone=(.03, .42)); street(e, V, 5.0, 8, .42, 9); q = since('drove'); steps_(e, [V.xy(.3 * math.sin(z), z)[:2] for z in np.linspace(3, 24, 40)], .9, n=2 + q * 5, dk=.03); e.fill([(330, 1500), (330, 1500), (331, 1501)], .5) if 0 else None
    if on('drove', 1., -.7) > 0: turn(e, 'drove', B2, C, 1.1, -.7)
    else: turn(e, 'tortured', A, B2, 1.1, -.7)
@pic(push=(1, 1.02, 540, 800))
def _(e, u):
    q = lambda X, Z: .5 * fbm(X, Z, 40) + 110 * step(170, 420, Z) * ridges(X, Z, 170, 7, .5, 3); V = View(0, 5.2, 0, 0, 640, 1400); heaven(e, V, .9, f.t, .6, seed=8); land(e, V, q, sun=(-.8, .35, -.2), far=5000, haze=4000, tone=(.10, 1.)); stones(e, V, q, 40); r = np.random.default_rng(6); L = []
    for j in range(24):
        for i in range(-9, 10): L.append((15 + 5.2 * j + r.uniform(-1.2, 1.2) - .55 * u, i * (1.25 + .15 * j) + r.uniform(-.4, .4), (i * 5 + j * 3) % 11))
    for Z, X, k in sorted(L, reverse=True): stand(e, V, q, prop('camel', 1., False) if k == 3 else person(k % 9, .16 + .04 * k), X, Z, 2.7 if k == 3 else 1.75, up=.05 * abs(math.sin(f.t * 4 + X + Z)), lit=.9, sh=.25, edge=2)
    [dust(e, *V.xy(x, 110)[:2], 420, 120, .4, i) for i, x in enumerate((-34, 0, 34))]
@pic(push=(1, 1.05, 540, 700))
def _(e, u):
    V = valley(e, .05, up=150, hz=640, sun=(-.8, .25, .2), tone=(.02, .52), stars=1.); r = np.random.default_rng(12); k = on('fires', 3.5, -1.2)
    for i in range(330):
        z = -1700 + 420 + 5200 * r.uniform(0, 1) ** 1.6; x = r.uniform(-.42, .42) * (z + 1700); a = r.uniform(0, 1)
        if a > k: continue
        X, Y, s = V.xy(x, z, ground(hm, x, z));
        if getattr(e, 'd', None) is not None and 0 <= int(Y) - 4 < Hh and 0 <= int(X) < W and e.d[int(Y) - 4, int(X)] < (z + 1700) * .93: continue
        q = float(np.clip(5200 / (z + 2600), 1.0, 2.3)) * (1 + .15 * math.sin(f.t * 7 + i)); e.fill(arc(X, Y - 3 * q, 1.7 * q, 3.2 * q, 0, 6.283, 9), 1.05, edge=0); b = np.s_[max(0, int(Y - 16 * q)):int(Y + 12 * q), max(0, int(X - 16 * q)):int(X + 16 * q)]; g = np.exp(-((xx[b] - X) ** 2 + (yy[b] - Y) ** 2) / (2 * (4.4 * q) ** 2)); e.w[b] = np.maximum(e.w[b], g); e.t[b] = np.maximum(e.t[b], .9 * g)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def A(e): V = View(0, 1.7, .25 * u, 0, 740, 1350); heaven(e, V, .85, f.t, .4, seed=9); flat(e, V, tone=(.2, 1.)); street(e, V, 5.0, 7, 1., 9, open_=1 - on('closes', 1.6))
    def B2(e): soil(e, .88, .0, 30, 6); q = since('puts', -.4); [put(e, sword(), 230 + 160 * i, 830 + 90 * math.sin(i * 2.1) - 500 * (1 - e_((q - .32 * i) / .5)), h=760, rot=-46 + 23 * i, mid=True) for i in range(5) if q > .32 * i]
    def C(e): V = View(0, 1.7, 0, 0, 800, 1350); heaven(e, V, .85, f.t, .4, seed=9); flat(e, V, tone=(.2, 1.)); k = on('enters', 1.5); cube(e, V, -6.5, 12, 13, 9, 6.2, 0, 1., 14, open_=0); x, y, s = V.xy(0, 11.95); [e.fill([(x - 1.1 * s, y), (x + 1.1 * s, y), (x + 1.1 * s, y - 3.0 * s), (x - 1.1 * s, y - 3.0 * s)], .05, edge=5)]; [e.fill([(x + d * 1.1 * s, y + .0 * s), (x + d * (1.1 + 1.0 * k) * s, y + .30 * s * k), (x + d * (1.1 + 1.0 * k) * s, y - 2.85 * s), (x + d * 1.1 * s, y - 3.0 * s)] if k > .03 else [(x, y), (x + d * 1.1 * s, y), (x + d * 1.1 * s, y - 3 * s), (x, y - 3 * s)], .42, lambda X, Y: X, edge=4) for d in (-1, 1)]; k > .3 and steps_(e, [V.xy(.2 * math.sin(z * 2), z)[:2] for z in np.linspace(3.4, 11.5, 20)], .8, n=since('enters') * 5, dk=.2)
    if on('enters', 1., -.8) > 0: turn(e, 'enters', B2, C, 1.1, -.8)
    else: turn(e, 'puts', A, B2, 1., -.8)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V = View(0, 2.2, .5 * u, 0, 700, 1350); heaven(e, V, .95, f.t, .4, seed=10); flat(e, V, tone=(.22, 1.)); kaaba(e, V, 0, 62, .95); street(e, V, 6.6, 7, 1., 13); r = np.random.default_rng(2)
    for i in range(int(3 + u * 2.4)):
        z = 3.2 + .95 * i + .5 * u; x = .35 * (-1) ** i + .2 * math.sin(i); X, Y, s = V.xy(x, z)
        if 0 < s < 900 and z > V.z + 1.2: [e.fill(arc(X + d * .07 * s, Y, .085 * s, .062 * s, 0, 6.283, 18), .16, edge=1) for d in (-1, 1)]
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    V = View(-1 + .12 * u, 9, -6, 0, 470, 1350); heaven(e, V, .95, f.t, .4, seed=11); flat(e, V, tone=(.25, 1.), peb=0); r = np.random.default_rng(5); T0 = at('strikes', -.2); L = []
    for j, (R, n) in enumerate(((13, 26), (17, 32), (21.5, 38))):
        for i in range(n): a = 6.283 * i / n + .1 * j; L.append((44 + R * math.cos(a) * .9, R * math.sin(a), a, (i * 7 + j) % 3))
    for Z, X, a, k in sorted(L, reverse=True):
        if Z < 39.2 and not hasattr(e, 'kb'): kaaba(e, V, 0, 39.2, 1.); e.kb = 1
        o = ((a / 6.283 + .5) % 1) * 3.6; q = e_((f.t - T0 - o) / .55); stand(e, V, G, idol(k), X, Z, 2.7, rot=(84 * q ** 2) * (1 if X > 0 else -1), lit=.8, sh=.35, edge=2)
        0 < q < 1 and dust(e, *V.xy(X, Z)[:2], 90, 34, .5, k)
@pic(push=(1, 1.05, 540, 850))
def _(e, u): V = View(0, 1.8, 0, 0, 730, 1350); heaven(e, V, .9, f.t, .5, seed=11); flat(e, V, tone=(.25, 1.)); kaaba(e, V, 0, 34, .9); r = np.random.default_rng(4); [stand(e, V, G, chunk(i % 5), r.uniform(-13, 13), z, r.uniform(.4, .9), rot=r.uniform(-20, 20), lit=.95) for i, z in enumerate(np.linspace(32, 22, 26))]; crowd(e, V, G, 62, (-9, 9), (8, 20), 3, 1.75, (.14, .5))
@pic(push=(1, 1.08, 540, 640))
def _(e, u):
    def A(e): wellup(e, 230, 540, 600, .9, f.t)
    def B2(e): boards(e, .56, (260, 460, 760)); put(e, shirt(), 540, 780, h=1000, rot=4, mid=True)
    def C(e): V = View(0, 1.8, 0, 0, 760, 1350); heaven(e, V, .9, f.t, .5, seed=11); flat(e, V, tone=(.25, 1.)); kaaba(e, V, 0, 27, 1.)
    if on('now', 1., -.5) > 0: turn(e, 'now', B2, C, 1.1, -.5)
    else: turn(e, 'power', A, B2, 1.1, -.6)
@pic(push=(1, 1.05, 540, 850))
def _(e, u): k = on('forgave', 1.6, -.3); V = View(0, 1.7, .25 * u, 0, 740, 1350); heaven(e, V, .55 + .45 * k, f.t, .4, seed=9, sun=(540, 640)); flat(e, V, tone=(.2, 1.)); street(e, V, 5.0, 7, .7 + .3 * k, 9, open_=k); e.w = np.maximum(e.w, .45 * k * np.exp(-((xx - 540) / 420) ** 2 - ((yy - 900) / 620) ** 2))
@pic(push=(1.05, 1, 540, 850))
def _(e, u):
    soil(e, .84, .12, 26, 9); r = np.random.default_rng(7); [put(e, chunk(i % 5), x, y, h=r.uniform(120, 230), rot=r.uniform(-60, 60), mid=True) for i, (x, y) in enumerate(((180, 330), (420, 250), (820, 330), (930, 620), (160, 700), (250, 1080), (860, 1040), (650, 420)))]; k = on('broke', 2.6, .3); put(e, sword(), 440 - 20 * k, 760, h=520, rot=-34 - 8 * k, mid=True); put(e, prop('sprout'), 660, 900, h=20 + 240 * k, lit=1.1) if k > .02 else None
finish()
