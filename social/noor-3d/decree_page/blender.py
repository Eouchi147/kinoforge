"""Two open pages (The Night of Decree): the short surah about this night by lamplight, and the page that begins with a frown by daylight. Real pages in the common print (597 and 598, 585 and 586; decree_now/pages.mjs, alive_page/pages.mjs). Nobody is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
H = os.path.dirname(os.path.abspath(__file__)); SHOTS = stage.shots('decree', 'page'); SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .7, 'max_bounces': 8, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
AT = {'open': (0, 0), 'frown': (40, 0)}
def build(bpy, ctx):
    import flat; F = flat.Flat(bpy, AT, {'open': ('#1d2a4c', .22, .75), 'frown': ('#bcc8d0', .45, .10)}, 9); K, T, I = F.K, F.T, F.I; S = dict(F=F, K=K, pg={})
    def open_(x, y):
        F.shell(x, y, 4.2, 3.6, 2.6, F.plaster('#8a7a62'), (-.60, .80, .80, 2.05), flat.NIGHT, high=.9); F.table(x, y - .85, 1.3, .8, .72, F.dark); F.mushaf((x, y - .92, .72), .02, os.path.join(H, '..', 'alive_page', 'pr.jpg'), os.path.join(H, '..', 'alive_page', 'pl.jpg')); S['pg']['open'] = F.o['pages']; F.put('vintage_oil_lamp', (x + .44, y - .66, .72), .3, h=.36); K.point((x + .42, y - .70, .97), 9., '#ffb765', .03); K.point((x + .30, y - 1.20, 1.35), 3.2, '#ffd2a0', .10); K.area((x + .1, y + .4, 1.5), (x, y - 1., .7), 1.3, 10, '#86a6e6', 1.2); T.put(I.dates((x - .38, y - .72, .725), 6, .05, 3, .02), 'dates')
    def frown(x, y):
        F.shell(x, y, 4.2, 3.6, 2.6, F.plaster('#c9c2a8'), (-.70, .90, .80, 2.10), flat.DAY, high=1.2); F.table(x, y - .85, 1.5, .9, .72); F.mushaf((x, y - .92, .72), -.03, os.path.join(H, '..', 'decree_now', 'p80.jpg'), os.path.join(H, '..', 'decree_now', 'p81.jpg'), '#5a2a1c'); S['pg']['frown'] = F.o['pages']; F.cup((x + .40, y - .70, .72), '#c9a45c', rot=20); K.sun((.35, -1., -.62), 2.4, '#ffe0b8', .010); K.area((x, y + .4, 1.6), (x, y - 1., .7), 1.6, 70, '#dfe8f2', 1.3); K.area((x - .8, y - 2.6, 2.0), (x, y - .9, .8), 1.4, 26, '#fff0dc')
    F.group('open', open_); F.group('frown', frown); S['cam'] = K.cam(50, 4.); return S
def frame(bpy, ctx, S, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; F = S['F']; F.show(n, n); F.W.set(t + 2); e = S_(u); r, l = S['pg'][n]
    if n == 'open': F.read(S['cam'], e, l, (.02, -.070, .200), (.0, -.050, .150), (.0, .020, 0), (.0, .045, 0), 52, 5.)
    else: F.read(S['cam'], e, r, (-.030, -.060, .215), (.004, -.050, .140), (.0, .030, 0), (.016, .040, 0), 52, 5.)
