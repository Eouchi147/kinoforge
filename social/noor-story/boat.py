from storyplaces import *
begin('boat', ['He broke the', "poor men's boat"], ("Read it in the Qur'an, 18:71 to 79", 'اقرأها في سورة الكهف'))
def outside(y0=790): 
    def g(e): sky(e, y0, .96, f.t); water(e, y0, .72, f.t, 560, .4)
    return g
def seaview(e, x=0., up=3., hz=700, day=.9, h=1.0, L=30, clouds=.45, seed=3, sun=None, glint=None, wind=.4, foam=.0, tone=(.10, .92)):
    V = View(x, up, 0, 0, hz); blank(heaven(e, V, day, f.t, clouds, seed=seed, sun=sun)); sea(e, V, f.t, 0, h, L, far=5000, haze=3000, tone=tone, glint=glint, foam=foam); return V, (lambda X, Z: swell(X, Z, f.t, h, L, wind))
def coast(e, V, side=-1, m=26., k=2, at_=90., tone=(.10, .98)): s = E(1.); land(s, V, lambda X, Z: (m + 4) * np.clip(1 - np.exp(-np.clip((X * side - 8 - .05 * (Z - at_)) / 26, 0, 9)), 0, 1) * np.exp(-((Z - at_) / 34) ** 2) * (.6 + .7 * ridges(X, Z, 34, 6, .5, k)) - 3, sun=(-.7, .45, -.3), far=600, haze=2500, tone=tone); over(e, s)
@pic(push=(1, 1.06, 540, 800))
def _(e, u): boathull(e, on('plank', 1.6, -.6), f.t, view=outside(), y=690); put(e, adze(), 790, 1330, h=230, rot=-14 + 10 * on('tool', .7), lit=1.)
@pic(push=(1.05, 1, 540, 900))
def _(e, u):
    boards(e, .50); m = nz(xx, yy, 190, 4); e.t = np.where(m > .55, e.t * .62, e.t).astype(np.float32); put(e, adze(), 720, 420, h=270, rot=-20, mid=True); put(e, art(860, 150, ('M0 20L846 0L860 140L10 150Z', .72), ('M40 60L820 40', .3, 3), ('M30 104L800 90', .3, 3), ('c 40 76 9', .06), ('c 816 70 9', .06)), 470, 760, h=150, rot=-13, mid=True)
    N = [(520 + 46 * i + 10 * math.sin(j * 1.2 + i), 960 + 40 * j + 12 * math.sin(i * 1.3 + j * .7)) for j in range(8) for i in range(13)]; [e.line([N[j * 13 + i], N[j * 13 + i + 1]], 3) for j in range(8) for i in range(12)]; [e.line([N[j * 13 + i], N[j * 13 + i + 13]], 3) for j in range(7) for i in range(13)]; [e.fill(arc(520 + 92 * i, 960 + 10 * math.sin(i), 20, 14, 0, 6.283, 20), .8) for i in range(6)]
    put(e, prop('jar'), 230, 1180, h=330, rot=0, lit=1.); label('Moses', 250, 250, 60, on('Moses', .7), side='c', ar='موسى عليه السلام')
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    V = View(-2 + .15 * u, 17, -8, 0, 560, 1350); blank(heaven(e, V, .95, f.t, .4, seed=9)); q = lambda X, Z: 3.4 * np.exp(-((X - 7 * np.sin(Z / 34)) / (8 + 3 * np.sin(Z / 17))) ** 4) * (1 - step(118, 150, Z)) * (1 + .16 * fbm(X, Z, 9, 6)) - 1.2; s = E(1.); land(s, V, q, far=500, haze=3000, tone=(.12, 1.)); sea(e, V, f.t, 0, .5, 22, far=5000, haze=4000, tone=(.14, .92)); a = 7 * math.sin(150 / 34)
    X = (xx - V.xy(a, 160)[0]) / np.maximum(20, (yy - 555) * 1.0); dk = 1 / (1 + np.exp(-(X + .4 * np.sin(yy / 40)) * 3)); e.t = np.where(yy > 562, e.t * (1 - .5 * dk), e.t).astype(np.float32); over(e, s); P = [(7 * math.sin(Z / 34) + .7 * math.sin(Z / 3), Z) for Z in np.linspace(12, 96, 40)]; T = [V.xy(x, z, ground(q, x, z))[:2] for x, z in P]; steps_(e, T, .62, n=u * 2.2, dk=.12)
    x, y, k = V.xy(7 * math.sin(104 / 34) + 1, 104, ground(q, 7 * math.sin(104 / 34) + 1, 104)); put(e, prop('rock', 160, s=1) if 0 else prop('rock'), x, y + 6, h=74, lit=1.); label('al-Khidr', 700, 420, 58, on('man', .8), ar='الخضر')
@pic(push=(1, 1, 540, 800))
def _(e, u):
    k = on('says', 5., -.2); up = 2.6 + 300 * k ** 2.4
    if k < .30:
        V, H_ = seaview(e, up=2.6 + 3 * k, hz=720, h=.8, clouds=.3); d = 900 * k * 2.2; e.fill([(-9, 1080 + d), (W + 9, 1010 + d), (W + 9, 1090 + d), (-9, 1170 + d)], .74, lambda X, Y: Y + X * .065 + 3 * np.sin(X / 90), edge=5); e.fill([(-9, 1170 + d), (W + 9, 1090 + d), (W + 9, Hh + 9 + d), (-9, Hh + 9 + d)], lambda X, Y: .42 - .16 * ((Y - 1100 - d) / 800), lambda X, Y: Y + X * .07, edge=5); [e.line([(-9, 1330 + 170 * i + d), (W + 9, 1240 + 175 * i + d)], 4) for i in range(4)]
        a = on('lands', .9, -.6); b = on('sip', .6, -.3) - on('sip', .6, .5); put(e, bird_(), 560 + 500 * (1 - a), 1046 + d - 560 * (1 - a), h=210, rot=26 * b + 18 * (1 - a), flip=False, lit=1.)
    else:
        V = View(0, up, 0, 0, 720 - 1500 * k * .8, 1500); V.f = 1500; blank(heaven(e, V, .9, f.t, .3, seed=3)); sea(e, V, f.t, 0, .8, 30, far=60000, haze=60000, tone=(.30, .92)); x, y, s = V.xy(0, 260 + 420 * k); put(e, boatside(False), x, y, h=max(12, 11 * s), sh=0, edge=1)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    q = lambda X, Z: 1.4 * (1 - step(9, 20, Z)) + .04 * fbm(X, Z, 3) * (1 - step(14, 18, Z)) - .6; V = View(0, 1.9, 0, 0, 700); blank(heaven(e, V, .55, f.t, .5, seed=12, sun=(330, 560))); land(e, V, q, sun=(-.5, .62, .3), far=400, haze=900, tone=(.10, 1.05), grain=.03); sea(e, V, f.t, 0, .35, 20, far=5000, haze=3000, tone=(.12, .9), glint=(330, .6) if 0 else None); stand(e, V, lambda X, Z: X * 0., boatside(True), 7, 74, 13, up=-1.5, lit=.8)
    for a in (-1, 1): steps_(e, [V.xy(a * (.25 + .16 * z ** 1.35), 2.4 + z, .8)[:2] for z in np.linspace(0, 6.5, 14)], .95, dk=.10)
@pic(push=(1, 1, 540, 800))
def _(e, u):
    k = on('ahead', 5, -.3); V, H_ = seaview(e, x=-34 + 66 * k, up=12, hz=600, h=.7, clouds=.5, seed=5); s = E(1.); land(s, V, lambda X, Z: 34 * np.exp(-(np.abs((X - 2) / 15) ** 3)) * np.exp(-((Z - 112) / 26) ** 2) * (.6 + .7 * ridges(X, Z, 30, 6, .5, 4)) - 3, sun=(-.7, .45, -.3), far=900, haze=2500, tone=(.10, .98)); s2 = E(1.); land(s2, V, lambda X, Z: 26 * step(170, 260, Z) * step(-10, 30, X) * (.5 + .6 * ridges(X, Z, 60, 6, .5, 1)) - 3, sun=(-.7, .45, -.3), far=900, haze=1200, tone=(.30, .98)); over(e, s2)
    for i in range(6, -1, -1): X = 28 + 13 * (i % 4) + 4 * (i // 4); Z = 104 + 20 * (i // 4); stand(e, V, H_, boatside(False), X, Z, 13, up=-2, rot=1.5 * math.sin(f.t * 1.2 + i), lit=1.1)
    over(e, s); P = [V.xy(22 + 14 * j / 6, 99, 1.4 - 2.0 * math.sin(math.pi * ((j / 6) % 1)))[:2] for j in range(25)]; e.line(P, 5); stand(e, V, H_, boatside(True), -44 + 5 * u * .4, 70, 11, up=-1.6, rot=2 * math.sin(f.t * 1.1), lit=.95)
@pic(push=(1, 1, 540, 800))
def _(e, u):
    k = on('saved', 1.8, -.4); V, H_ = seaview(e, up=4.5, hz=700, h=.6, seed=5, clouds=.5); coast(e, V, 1, 34, 4, 84); coast(e, V, -1, 26, 7, 96); X = -9 + 2.1 * u; r = math.sin(math.pi * min(1, on('hole', 1.4) + 0)) if 0 else on('hole', 1.4, -.6) * (1 - k); P = [V.xy(-11 + 22 * j / 24, 44, -.6 + 3.0 * r - 1.3 * math.sin(math.pi * j / 24) * r)[:2] for j in range(25)]; stand(e, V, H_, boatside(True), X, 50, 11, up=-1.7, rot=2 * math.sin(f.t * 1.1), lit=1.)
    if r > .05: [e.fill(arc(P[j][0], P[j][1], 13, 8, .4 * (-1) ** j, .4 * (-1) ** j + 6.283, 14), .10, edge=1) for j in range(25)]; e.line(P, 6)
@pic(push=(1, 1, 540, 800))
def _(e, u): V, H_ = seaview(e, up=3.2, hz=760, day=.6, h=.8, sun=(700, 600), clouds=.6, seed=14, tone=(.05, .98)); g = np.exp(-((xx - 700) / (50 + (yy - 760).clip(0) * .5)) ** 2) * (yy > 760); e.t = e.t + .5 * g * np.clip(.35 + 1.3 * nz(xx * .5, yy * (3.2 - 1.8 * ((yy - 760) / 1160).clip(0, 1)) - f.t * 26, 60, 3), 0, 1); e.w = np.maximum(e.w, .6 * g); stand(e, V, H_, boatside(True), -3 + .5 * u, 46 + 2.6 * u, 11, up=-1.7, rot=2.4 * math.sin(f.t * .9), lit=.75)
@pic(push=(1, 1.08, 600, 900))
def _(e, u): room(e, .52, 1240, lamp=(840, 900, 360, 1.05), t=f.t, seed=5, bricks=False); e.fill([(-9, 1200), (W + 9, 1200), (W + 9, 1290), (-9, 1290)], .52, edge=4); put(e, prop('case'), 400, 1200, h=410, lit=.75); put(e, prop('page_', 460, 300, 4, '#F3E7CB'), 390, 800, h=140, rot=-7, lit=1.05); put(e, prop('bedlamp'), 880, 1200, h=520, lit=1.)
finish()
