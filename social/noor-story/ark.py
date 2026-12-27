from storykit import *
from storyprops import *
begin('ark', ['The son who', 'chose the mountain'], ("Read it in the Qur'an, chapter 11", 'اقرأها في سورة هود'), verse={1: dict(part='aaqib-011042', a=0.00, b=27.32, t=[0.0, 6.06, 8.94, 11.73, 20.95], ar='0-5 6-8 9-11 12-14 15-18', en=['And it sailed with them through waves like', 'mountains, and Noah called to his son who was', 'apart [from them], “O my son, come aboard with', 'us and be not with the disbelievers.”'], ref="Qur'an 11:42")})
def flood(e, t, x=0., hz=640, up=9., h=9., day=.22, ship=None, rock=None, L=90):
    V = View(x, up, 0, 0, hz); blank(heaven(e, V, day, t, .8, seed=2, drift=26)); H_ = lambda X, Z: swell(X, Z, t, h, L, .4, sharp=.9)
    if rock: X0, Z0, m = rock; s = E(1.); land(s, V, lambda X, Z: (m + 5) * np.exp(-((X - X0) / 19) ** 2 - ((Z - Z0) / 14) ** 2) * (.45 + .95 * ridges(X, Z, 18, 6, .62, 4)) - 5, sun=(-.8, .4, -.2), far=400, haze=1500, tone=(.02, .72)); over(e, s)
    sea(e, V, t, 0, h, L, far=2600, haze=1500, foam=.4, tone=(.02, .78))
    if ship: X, Z, m = ship; sl = (ground(H_, X + 8, Z) - ground(H_, X - 8, Z)) / 16; stand(e, V, H_, ark(), X, Z, m, up=-m * .22, rot=math.degrees(math.atan(sl)) * .55, lit=1.15)
def judi(e, t, w, up, day, look=90, dist=6000, f_=2600, clouds=.6, hz=700, ship=0., tall=2.):  # the real mountain (37.4 N, 42.3 E); w: how high the water stands, in metres
    q = math.radians(look); h = lambda X, Z: dem(X, Z, 'judi', look=look, east=9451 - dist * math.sin(q), north=838 - dist * math.cos(q), rough=10); V = View(0, up, 0, 0, hz, f_); heaven(e, V, day, t, clouds, seed=5); land(e, V, h, sun=(-.8, .33, -.25), far=17000, haze=26000, tone=(.03, 1.)); sea(e, V, t, w, tall, 70, far=17000, tone=(.03, .62), foam=.4)
    if ship: stand(e, V, h, ark(), 0, dist, ship, sh=.3)
    return V, h
@pic(push=(1, 1, 540, 800))
def _(e, u): flood(e, f.t + 3.6, ship=(-10 + 1.4 * u, 112, 20))
@pic(push=(1, 1, 540, 800))
def _(e, u): flood(e, f.t, x=8, hz=830, rock=(8, 105, 13), ship=(-22 - 1.0 * u, 150 + 4 * u, 18))
@pic(push=(1, 1.04, 540, 900))
def _(e, u): flood(e, f.t, up=6, h=6, ship=(0, 66 + 1.0 * u, 18))
@pic(push=(1, 1, 540, 800))
def _(e, u): judi(e, f.t, 1000 + 330 * on('water', 6) + 420 * on('nothing', 5), 1780, .6)
@pic(push=(1, 1, 540, 800))
def _(e, u): k = on('wave', 2.4); flood(e, f.t, x=8, h=9 + 6 * k, up=9 + 3 * k, rock=(8, 105, 19 - 30 * k), day=.22 - .08 * k)
@pic(push=(1, 1, 540, 800), words='light')
def _(e, u):  # the street of nine hundred and fifty years: day, night, day
    q = u * (1.0 + .06 * u); day = .5 + .5 * math.cos(q); V = View(.2, 1.7, .55 * u, 0, 760); heaven(e, V, day, f.t, .4, seed=3, stars=max(0., 1 - 1.7 * day)); land(e, V, lambda X, Z: .03 * fbm(X, Z, 3), sun=(-math.sin(q) * .8, .5, -.3), far=600, haze=500, tone=(.08 + .1 * day, .20 + .72 * day), line=0); street(e, V, 4.4, 9, .20 + .82 * day, 5)
@pic(push=(1, 1, 540, 800))
def _(e, u): k = on('swallow', 7); judi(e, f.t, 2060 - 760 * k, 2080, .45 + .45 * k, look=90, dist=3300, f_=2600, clouds=.7 - .3 * k, hz=640, ship=95); label('Judi', 700, 560, 62, on('rest', .8), ar='الجودي')
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    def A(e): V = View(0, 14, 0, 0, 720); room(e, .42, 1500, (540, 730, 290, 510), .8, bricks=False, beam=False, view=lambda g: (blank(heaven(g, V, .85, f.t, .5, seed=1)), sea(g, V, f.t, 0, .7, 22, far=5000, tone=(.12, .74))))
    def B(e): boards(e, .60, (200, 500, 700)); k = .5 + .5 * math.sin(f.t * 40) * (since('maybe') % 3 < 1.2); put(e, prop('phone', txt=((230, 'Call', 60),)), 560 + 4 * k, 760, h=760, rot=-8 + .5 * k, mid=True); put(e, art(240, 240, ('e 120 120 108 108', .30), ('e 120 120 96 96', .92)), 566 + 4 * k, 820, h=230, mid=True, sh=0); label('Call', 566 + 4 * k, 818, 84, on('maybe', 1.2, .5), it=False, side='m'); e.w = np.maximum(e.w, .5 * np.exp(-((xx - 560) ** 2 + (yy - 760) ** 2) / 2 / 330 ** 2))
    turn(e, 'maybe', A, B)
finish()
