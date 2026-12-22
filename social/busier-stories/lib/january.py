"""Plans for the seven January stories (22 Dec 2026): snow removal, barber, sandwich shop, photographer, detailer, tailor,
florist. English only. Each has its own place, palette and joke; the places are set 16 of the engine (january.js).
Usage: python3 lib/january.py  (writes stories/<id>/plan.json, render.json and video/index.html)"""
from remakes import save, fix, FEAT


def cam(a, b=None, **k):
    return {'from': list(a), 'to': list(b or a), **k}


def ev(at, do, **k):
    return dict(at=at, do=do, **k)


def who(name, x, y, pose='stand', **k):
    return dict(who=name, x=x, y=y, pose=pose, **k)


def feat(screen, **k):
    return {**FEAT, 'screen': screen, **k}


def lab(text, size=54, **k):
    return dict(text=text, size=size, **k)


DIS = lambda d=0.4: dict(type='dissolve', dur=d)
PAN = lambda d=0.6, dir=1, w='post': dict(type='pan', dir=dir, dur=d, wiper=w)


def lockup(**s):
    return dict(at='busier.ca', place='backdrop', in_=DIS(0.45), set=s, cam=cam([0, 0, 1], [30, -20, 1.06], shake=1), card=dict(type='lockup'))


def snow():
    acc, SR = '#e07f3e', 'Snow removal'
    cast = dict(joanne=dict(seed=12, hair='bob', skin=1, hairCol=6, top='#c8507a', bottom='#7a4a6a', shoe='#efe9de'),
                owner=dict(seed=23, hair='short', skin=4, hairCol=0, top='#e07f3e', bottom='#2a3150', hat='#2f7f8a'))
    home = dict(id='h', kind='house', x=190, w=640, facade='#8fa8b8', door='#d9483b', lit=1, smoke=True)
    yard = lambda **k: {**dict(tod=0.1, snow=True, lamps=[-160, 1240], moonX=250, seed=41, shops=[home], car=dict(x=560, y=1640, body='#d9483b', stripe='#c03a30', sign=False), drive=dict(car=560)), **k}
    hall = dict(variant='hall', tod='night', runner='#c8507a', carpet='#cfd6dc')
    j = lambda pose, **k: [who('joanne', 540, 1300, pose, **k)]
    ai = dict(screen='ai', hand='joanne', name=SR, accent=acc, icon='phone', answered=True)
    lines = [dict(ev='l1', who='ai', text='Address?'), dict(ev='l2', who='me', icon='pin', w=250), dict(ev='l3', who='ai', text='How soon?'),
             dict(ev='l4', who='me', text='my flight is at nine')]
    shop = lambda **k: dict(tod='night', snow=True, lamps=[-120, 1180], moonX=860, seed=41,
                            shops=[{**dict(id='s', x=170, w=680, sign=SR, trade='snow', awning=acc, facade='#4f6a7a', doorSign='Closed', lit=0, upstairs=[0, 0]), **k}])
    on = lambda: shop(lit=1, answered=True, doorSign='')
    beats = [
        [dict(place='street', set=yard(), people=[who('joanne', 684, 1258, 'stand', scale=0.8, z=1.0, react='driveway')], cam=cam([20, -40, 1.0], [40, 10, 1.1], ease='sine')),
         dict(at='There', place='street', set=yard(), people=[who('joanne', 684, 1258, 'startled', scale=0.8, z=1.0)], cam=cam([60, 60, 1.22], [40, 330, 1.3]), events=[ev('no', 'kick')])],
        [dict(place='room', in_=DIS(0.3), set=hall, people=j('phone'), cam=cam([20, -40, 1.45], [30, -50, 1.5]),
              insert=dict(screen='lock', hand='joanne', wall1='#1f3a5a', wall2='#d98a5a', notes=[dict(ev='n1', icon='up', title='flight', sub='at nine', color=acc), dict(ev='n2', icon='user', title='daughter', sub='about to have a baby', color='#c8507a')]),
              events=[ev('flight', 'n1'), ev('daughter', 'n2')]),
         dict(at='Somewhere', place='street', in_=PAN(0.6), set=yard(), cam=cam([-60, 420, 1.35], [40, 430, 1.5]))],
        [dict(place='room', in_=DIS(0.3), set=hall, people=j('call'), cam=cam([20, -50, 1.5], [40, -60, 1.56]), insert=dict(screen='call', hand='joanne', name=SR, color=acc))],
        [dict(place='room', set=hall, people=j('call'), cam=cam([40, -60, 1.56], [50, -60, 1.6]), insert={**ai, 'answered': False, 'lines': lines, 'enter': 'cut', 'fresh': True},
              events=[ev('beat', 'answer', lead=-6), ev('address', 'l1'), ev('address^end', 'l2', after=6), ev('soon', 'l3', lead=8)])],
        [dict(place='room', set=hall, people=j('call'), cam=cam([50, -60, 1.6], [60, -60, 1.64]), insert=dict(ai, lines=lines[2:]), events=[ev('beat', 'l3', lead=60), ev('flight', 'l4'), ev('puts', 'transfer')]),
         dict(at='He', place='street', in_=PAN(0.5), set=dict(tod=0.14, snow=True, lamps=[180, 1100], moonX=250, seed=8, drive=dict(dur=4.2, x0=-700, x1=1500), shops=[dict(id='q', kind='house', x=300, w=560, facade='#7a8a6a', door='#3f8a96', lit=0)]),
              cam=cam([0, 180, 1.0], [60, 200, 1.06]), events=[ev('He', 'plow'), ev('truck', 'accept')],
              insert=dict(screen='urgent', hand='owner', word='flight at nine', tag='urgent', icon='phone', x=600, y=640, scale=0.7))],
        [dict(place='street', in_=DIS(0.35), set={**yard(tod=0.3, drive=dict(car=560, dur=2.0)), 'snow': True}, todKeys=[dict(at='beat', tod=0.62, dur=3)], people=[who('joanne', 684, 1258, 'stand', scale=0.8, z=1.0, poses=[dict(at='car', pose='cheer')])],
              cam=cam([20, 180, 1.0], [30, 240, 1.12]), events=[ev('there', 'plow', lead=6), ev('And', 'dig')])],
        [dict(place='backdrop', in_=DIS(0.5), set=dict(tod='dawn', plane=True, planeAt=31.6, planeV=190, planeY=1080, horizon=1560, seed=41, sunX=300, sunY=1240), cam=cam([0, 0, 1], [20, -10, 1.05], shake=1), card=dict(type='lesson', key=['plane']))],
        [dict(place='street', in_=DIS(0.4), set=shop(ringing=True), cam=cam([0, 40, 1.0], [30, 80, 1.14])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(ringing=True), cam=cam([-20, 80, 1.3], [-10, 70, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 's:lit'), ev('Busier', 's:answer')]),
         dict(at='AI', place='street', set=on(), cam=cam([0, 430, 1.6], [10, 440, 1.64]), insert=feat('ai', name=SR, accent=acc, icon='phone', answered=True), label=lab('an AI receptionist')),
         dict(at='answers#2', place='street', set=on(), cam=cam([10, 440, 1.64], [20, 440, 1.68]), insert=feat('ai', name=SR, accent=acc, icon='phone', answered=True), label=lab("answers every call in your business's name", 50)),
         dict(at='day', place='street', set=on(), todKeys=[dict(at='day', tod='day', dur=0.45), dict(at='night', tod='night', dur=0.6)], cam=cam([20, 440, 1.68], [30, 430, 1.64]), insert=feat('ai', name=SR, accent=acc, icon='phone', answered=True), label=lab('day and night')),
         dict(at='puts', place='street', set=on(), cam=cam([30, 430, 1.64], [30, 440, 1.7]), insert=feat('urgent', word='urgent', tag='urgent', icon='phone'), label=lab('puts urgent calls through to you', 48), events=[ev('through', 'accept')]),
         dict(at='sends', place='street', set=on(), cam=cam([30, 440, 1.7], [40, 440, 1.74]), insert=feat('email', accent=acc, subject='a summary', badge='every call', icon='phone', **{'from': 'AI receptionist'}), label=lab('sends you a summary of every call', 48), events=[ev('summary', 'arrive', lead=6)]),
         lockup(tod='dawn', horizon=1480, moonX=780, seed=41, tint='#d98a5a', plane=True, planeAt=50, planeY=560)]]
    save('ah-snow-no-driveway', dict(accent=acc, handheld=3, cast=cast, clock=[dict(from0=True, text='5:12', icon='moon'), dict(at='b1:Her', hide=True), dict(at='b5:6:30', text='6:30', icon='sun'), dict(at='b6:The', hide=True)],
         lesson=dict(breakBefore=['Some']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='FFC08A', captions=True, chunks=3))


def barber():
    acc, BS = '#2f8a80', 'Barber shop'
    th = dict(seed=34, skin=2, hairCol=2, top='#e2ad4b', bottom='#2a3150', tool='scissors')
    cast = dict(theo=dict(th, hair='patchy'), hat=dict(th, hair='buzz', hat='#c8453a'), barber=dict(seed=45, hair='buzz', skin=5, hairCol=0, top='#f3ead6', bottom='#22314f', apron='#2f8a80'))
    bath = dict(variant='bathroom', tod=0.12, stall=False, mirrorX=520, clips=True, clipsX=480, towel='#c8453a')
    t = lambda pose, n='theo', **k: [who(n, 500, 1330, pose, **k)]
    shop = lambda **k: dict(tod='night', lamps=[-140, 1210], moonX=880, seed=52, shops=[{**dict(id='b', x=170, w=680, sign=BS, trade='barber', pole=True, awning='#c8453a', awning2='#f3ead6', facade='#3f6a70', doorSign='Closed', lit=0, upstairs=[1, 0]), **k}])
    on = lambda: shop(lit=1, doorSign='', upstairs=[1, 1])
    web = dict(title=BS, trade='barber', cta='Book', accent=acc, heroBg='#a9cfc6')
    bk = dict(title=BS, day='Monday', pick='five', icon='scissors', accent=acc, dayIndex=1)
    H = dict(hand='theo')
    chair = lambda n='theo', **k: dict(place='barbershop', set=dict(tod=0.9, accent='#c8453a', chairX=480, **k))
    beats = [
        [dict(place='room', set=bath, people=t('cut'), cam=cam([-20, -60, 1.3], [-10, -90, 1.42], ease='sine')),
         dict(at='interview', place='room', set=bath, people=t('phone'), cam=cam([20, -80, 1.45], [30, -90, 1.5]), insert=dict(screen='lock', wall1='#1f4a50', wall2='#e2ad4b', notes=[dict(ev='n1', icon='cal', title='job interview', sub='on Tuesday', color=acc)], **H), events=[ev('interview', 'n1', lead=-3)])],
        [dict(place='room', set=bath, people=t('phone'), cam=cam([30, -90, 1.5], [40, -90, 1.54]), insert=dict(screen='video', **H)),
         dict(at='easy', place='room', set=bath, people=t('stand', mouth='o'), cam=cam([-30, -170, 1.9], [-20, -190, 2.1]), events=[ev('easy', 'kick', lead=-4)])],
        [dict(place='room', in_=DIS(0.25), set=dict(bath, clips=False), people=t('stand', 'hat', poses=[dict(at='perfect', pose='cheer')]), cam=cam([-10, -60, 1.35], [-10, -80, 1.45])),
         dict(at='cannot', place='room', set=dict(bath, clips=False), people=t('stand', 'hat', mouth='none'), cam=cam([-20, -160, 1.8], [-20, -180, 1.95]), events=[ev('interview', 'kick')])],
        [dict(place='street', in_=PAN(0.6), set=shop(), cam=cam([-30, 0, 1.1], [-10, 20, 1.2])),
         dict(at='But', place='room', in_=DIS(0.3), set=bath, people=t('phone'), cam=cam([40, -90, 1.5], [50, -90, 1.55]), insert=dict(screen='website', **web, **H)),
         dict(at='real', place='room', set=bath, people=t('phone'), cam=cam([50, -90, 1.55], [55, -90, 1.58]), insert=dict(screen='booking', openEv='openT', **bk, **H), events=[ev('open', 'openT')])],
        [dict(place='room', set=bath, people=t('phone'), cam=cam([55, -90, 1.58], [60, -90, 1.62]), insert=dict(screen='booking', **bk, **H), events=[ev('five', 'pick'), ev('takes', 'tap'), ev('Booked', 'booked')])],
        [dict(chair(), in_=PAN(0.6, w='wall'), people=[who('theo', 480, 1410, 'rest', z=1.0), who('barber', 190, 1490, 'working', z=1.06, move=[dict(at='Then', to=[800, 1490], dur=0.9)], poses=[dict(at='right', pose='working')])], cam=cam([-90, 0, 1.12], [-70, -10, 1.18], moves=[dict(at='Then', to=[90, -10, 1.18], dur=0.9)])),
         dict(chair(), at='asks', people=[who('theo', 480, 1410, 'rest', z=1.0), who('barber', 800, 1490, 'stand', z=1.06, mouth='none')], cam=cam([60, -40, 1.4], [70, -50, 1.5]))],
        [dict(place='barbershop', in_=DIS(0.5), set=dict(tod=0.3, accent='#c8453a', chairX=480, cape=False), cam=cam([0, 0, 1], [10, -20, 1.06]), dim=0.55, card=dict(type='lesson', key=['book']))],
        [dict(place='street', in_=DIS(0.4), set=shop(), cam=cam([0, 40, 1.0], [30, 70, 1.12])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(), cam=cam([-20, 60, 1.3], [-10, 60, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 'b:lit')]),
         dict(at='website', place='street', set=on(), cam=cam([0, 460, 1.6], [10, 460, 1.64]), insert=feat('website', **web), label=lab('a website with online booking', 50)),
         dict(at='real', place='street', set=on(), cam=cam([10, 460, 1.64], [20, 460, 1.68]), insert=feat('booking', finger=False, openEv='openT', **bk), label=lab('your real open times'), events=[ev('open', 'openT'), ev('times', 'pick')]),
         dict(at='day', place='street', set=on(), todKeys=[dict(at='day', tod='day', dur=0.45), dict(at='night', tod='night', dur=0.6)], cam=cam([20, 460, 1.68], [30, 450, 1.64]), insert=feat('booking', finger=False, picked=True, **bk), label=lab('day and night'), events=[ev('night', 'booked')]),
         dict(at='every', place='street', set=on(), cam=cam([30, 450, 1.64], [30, 460, 1.7]), insert=feat('lock', wall1='#1f4a50', wall2='#e2ad4b', notes=[dict(ev='n1', icon='check', title='Booked', sub='Monday at five', color='#23a26b')]), label=lab('sent straight to your phone', 48), events=[ev('straight', 'n1')]),
         dict(at='calendar', place='street', set=on(), cam=cam([30, 460, 1.7], [40, 460, 1.74]), insert=feat('calendar', day='Monday', entry='Theo', sub='at five', accent=acc), label=lab('and your calendar'), events=[ev('calendar', 'add')]),
         lockup(tod='night', horizon=1480, moonX=760, moonY=380, seed=52, tint='#2f8a80')]]
    save('ah-barber-own-haircut', dict(accent=acc, handheld=2, cast=cast, clock=[dict(from0=True, text='10:43', icon='moon'), dict(at='b1:He', hide=True)],
         lesson=dict(breakBefore=['Be']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='9FE6D6', captions=True, chunks=3))


def sandwich():
    acc, SS = '#d98a1f', 'Sandwich shop'
    cast = dict(owen=dict(seed=56, hair='short', skin=1, hairCol=3, top='#5b8f4e', bottom='#4a5262'), shop=dict(seed=67, hair='scarf', skin=3, scarf='#7262d4', top='#efe7d8', bottom='#3d2e29', apron='#d98a1f'),
                boss=dict(seed=78, hair='bun', skin=5, hairCol=0, top='#3d64b5', bottom='#22314f'), c1=dict(seed=81, hair='short', skin=1, hairCol=3, top='#cf5f8d'), c2=dict(seed=92, hair='curly', skin=4, hairCol=0, top='#e2ad4b'))
    liv = dict(variant='living', tod='night', sofa='#3f6f5a', cushion='#d98a1f', rug='#3a4a3a', toolbox=False)
    o = lambda pose='sit': [who('owen', 520, 1360, pose)]
    H = dict(hand='owen')
    mn = dict(screen='menu', title=SS, accent=acc, pickIndex=0)
    shop = lambda **k: dict(tod='night', lamps=[-140, 1210], moonX=240, seed=63, shops=[{**dict(id='s', x=170, w=680, sign=SS, trade='sandwich', awning=acc, facade='#7a5a4a', doorSign='Closed', lit=0, upstairs=[0, 1]), **k}])
    on = lambda: shop(lit=1, doorSign='', upstairs=[1, 1])
    ct = lambda **k: dict(variant=None, tod=0.45, accent=acc, accent2='#7262d4', outside=0, wall='#e9c9a0', **k)
    team = lambda: [who('c1', 200, 1420, z=0.95), who('boss', 400, 1420, z=0.95), who('c2', 850, 1420, z=0.95, flip=-1)]
    beats = [
        [dict(place='room', set=liv, people=o(), cam=cam([0, -30, 1.3], [10, -50, 1.42], ease='sine')),
         dict(at='Lunch', place='room', set=liv, people=o(), cam=cam([10, -50, 1.42], [10, -50, 1.46]), insert=dict(screen='calendar', day='tomorrow', entry='Lunch meeting', sub='twelve people', accent='#3d64b5', **H),
              events=[ev('Lunch', 'add')], stamp=dict(at='Bringing', text='Bringing lunch: Owen', x=490, y=1290, size=50, color='#d9483b', icon=False)),
         dict(at='Owen#2', place='room', set=liv, people=[who('owen', 520, 1360, 'sit', mouth='o')], cam=cam([10, -120, 1.8], [10, -140, 1.95]), events=[ev('Owen#2', 'kick')])],
        [dict(place='fridge', in_=DIS(0.25), set={}, people=[who('owen', 230, 1620, 'back', z=1.12, scale=1.1)], cam=cam([0, 40, 1.0], [10, 20, 1.06])),
         dict(at='has', place='fridge', set={}, cam=cam([60, -180, 1.5], [70, -230, 2.3], ease='out'))],
        [dict(place='street', in_=PAN(0.6), set=shop(), cam=cam([-20, 0, 1.1], [0, 20, 1.2])),
         dict(at='But', place='room', in_=DIS(0.3), set=liv, people=o(), cam=cam([10, -50, 1.5], [20, -60, 1.55]), insert=dict(mn, **H))],
        [dict(place='room', set=liv, people=o(), cam=cam([20, -60, 1.55], [30, -60, 1.6]), insert=dict(mn, **H), events=[ev('twelve', 'add')], stamp=dict(at='sandwiches', text='twelve sandwiches', x=500, y=1290, size=50, color=acc)),
         dict(at='pickup', place='room', set=liv, people=o(), cam=cam([30, -60, 1.6], [40, -60, 1.64]), insert=dict(screen='booking', title=SS, sub='Pickup', pick='Tomorrow', slots=4, taken=[3], pickIndex=1, dayIndex=1, icon='bag', accent=acc, finger=True, **H), events=[ev('day', 'pick'), ev('Tomorrow', 'tap')],
              stamp=dict(at='pay', text='pay at pickup', x=500, y=1290, size=50, color=acc))],
        [dict(place='counter', in_=dict(type='tilt', dir=1, dur=0.6, wiperColor='#7a5a4a'), set=ct(pace=0.5), people=[who('shop', 420, 1290, 'phone', z=0.95)], cam=cam([-40, -60, 1.3], [-30, -60, 1.36]),
              insert=dict(screen='order', hand='shop', title='Owen', items=2, accent=acc, x=620, scale=0.8), events=[ev('order', 'arrive'), ev('confirm', 'confirm')]),
         dict(at='slices', place='counter', set=ct(pace=2.2), people=[who('shop', 420, 1290, 'working', z=0.95)], cam=cam([20, 60, 1.25], [40, 60, 1.35]))],
        [dict(place='table', in_=PAN(0.6, w='wall'), set=dict(kind='office', tod='day', food=12), people=team() + [who('owen', 640, 1420, 'cheer', z=0.95)], cam=cam([0, 10, 1.0], [10, 20, 1.08])),
         dict(at='boss', place='table', set=dict(kind='office', tod='day', food=12), people=[who('boss', 400, 1420, 'point', z=0.95), who('owen', 640, 1420, 'stand', z=0.95, flip=-1), who('c1', 200, 1420, z=0.95), who('c2', 850, 1420, z=0.95, flip=-1)], cam=cam([-20, -20, 1.3], [0, -30, 1.38]), stamp=dict(at='every', text='every month', x=520, y=620, color=acc))],
        [dict(place='backdrop', in_=DIS(0.5), set=dict(tod=0.42, horizon=1480, seed=63, sunX=760, sunY=1200), cam=cam([0, 0, 1], [20, -10, 1.05], shake=1), card=dict(type='lesson', key=['Be']))],
        [dict(place='street', in_=DIS(0.4), set=shop(), cam=cam([0, 40, 1.0], [30, 70, 1.12])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(), cam=cam([-20, 60, 1.3], [-10, 60, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 's:lit')]),
         dict(at='menu', place='street', set=on(), cam=cam([0, 460, 1.6], [10, 460, 1.64]), insert=feat('menu', title=SS, accent=acc), label=lab('your menu on your own website', 48), events=[ev('website', 'add')]),
         dict(at='orders', place='street', set=on(), cam=cam([10, 460, 1.64], [20, 460, 1.68]), insert=feat('booking', title=SS, sub='Pickup', pick='Tomorrow', slots=4, taken=[3], pickIndex=1, dayIndex=1, icon='bag', accent=acc, finger=False), label=lab('orders ahead for pickup'), events=[ev('ahead', 'pick')]),
         dict(at='every', place='street', set=on(), cam=cam([20, 460, 1.68], [30, 460, 1.74]), insert=feat('order', title='Owen', accent=acc), label=lab('sent to your phone for you to confirm', 48), events=[ev('order', 'arrive'), ev('confirm', 'confirm')]),
         lockup(tod=0.3, horizon=1480, moonX=300, moonY=380, seed=63, tint='#d98a1f')]]
    save('ah-sandwich-for-twelve', dict(accent=acc, handheld=3, cast=cast, clock=[dict(from0=True, text='9:26', icon='moon'), dict(at='b0:Lunch', hide=True)],
         lesson=dict(breakBefore=['Be']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='FFD27A', captions=True, chunks=3))


def photo():
    acc, PH = '#8a63d2', 'Photographer'
    cast = dict(elena=dict(seed=101, hair='long', skin=2, hairCol=1, top='#3f8a96', bottom='#2a3150'), gran=dict(seed=102, hair='bun', skin=2, hairCol=6, top='#cf5f8d', bottom='#6a4a3a', height=0.88),
                frank=dict(seed=103, hair='buzz', skin=2, hairCol=6, top='#e07f3e', bottom='#4a5262', build=1.12), p1=dict(seed=104, hair='short', skin=3, hairCol=1, top='#2f9270'), p2=dict(seed=105, hair='curly', skin=1, hairCol=2, top='#e2ad4b'),
                p3=dict(seed=106, hair='ponytail', skin=2, hairCol=3, top='#7262d4'), p4=dict(seed=107, hair='bob', skin=4, hairCol=0, top='#d9624a'), p5=dict(seed=108, hair='waves', skin=1, hairCol=4, top='#3d64b5'), p6=dict(seed=109, hair='short', skin=4, hairCol=0, top='#5b8f4e'),
                shooter=dict(seed=110, hair='bun', skin=5, hairCol=0, top='#22314f', bottom='#4a5262'))
    desk = dict(variant='study', boardKind='family', tod='night', wall=['#2a2448', '#b59ac0', '#e6dcec'])
    e = lambda pose='phone': [who('elena', 500, 1300, pose, z=0.95)]
    H = dict(hand='elena')
    fam = lambda *m: dict(screen='chat', title='family', sub='Nine people', icon='user', accent=acc, msgs=list(m), **H)
    web = dict(title=PH, trade='photo', cta='Book', accent=acc, heroBg='#cbb8ee')
    bk = dict(title=PH, day='Sunday', pick='two', icon='cal', accent=acc, dayIndex=4)
    group = [who('p1', 300, 1430, z=0.985, scale=0.86), who('p2', 440, 1430, z=0.985, scale=0.86), who('p5', 580, 1430, z=0.985, scale=0.86), who('p6', 715, 1430, z=0.985, scale=0.86),
             who('p3', 230, 1530, z=1.0, scale=0.84), who('elena', 385, 1530, z=1.0, scale=0.84), who('gran', 520, 1530, z=1.01, scale=0.88), who('p4', 655, 1530, z=1.0, scale=0.84, flip=-1)]
    shop = lambda **k: dict(tod='night', lamps=[-140, 1210], moonX=860, seed=71, shops=[{**dict(id='p', x=170, w=680, sign=PH, trade='photo', awning=acc, facade='#5a5078', doorSign='Closed', lit=0, upstairs=[1, 0]), **k}])
    on = lambda: shop(lit=1, doorSign='', upstairs=[1, 1])
    beats = [
        [dict(place='room', set=desk, people=e(), cam=cam([-20, -40, 1.35], [-10, -60, 1.45], ease='sine')),
         dict(at='eightieth', place='room', set=desk, people=e(), cam=cam([10, -60, 1.5], [20, -70, 1.55]), insert=dict(screen='lock', wall1='#2a2448', wall2='#cf8fb0', notes=[dict(ev='n1', icon='star', title='eightieth birthday', color='#cf5f8d'), dict(ev='n2', icon='user', title='The whole family', sub='Nine people', color=acc)], **H), events=[ev('eightieth', 'n1'), ev('whole', 'n2')])],
        [dict(place='room', set=desk, people=e(), cam=cam([20, -70, 1.55], [30, -70, 1.6]), insert=fam(dict(ev='m1', who='them', text='promised'), dict(ev='m2', who='them', text='promised'), dict(ev='m3', who='them', text='promised')),
              events=[ev('Everyone', 'm1'), ev('promised', 'm2'), ev('come', 'm3')]),
         dict(at='Everyone#2', place='shoot', in_=DIS(0.35), set=dict(sweep='#b9aed8', wall='#2f3450', solo=True), people=[who('elena', 540, 1520, 'stand', mouth='none')], cam=cam([0, 0, 1.0], [0, 30, 1.14]), events=[ev('too', 'flash')])],
        [dict(place='room', in_=DIS(0.3), set=desk, people=e(), cam=cam([20, -70, 1.5], [30, -70, 1.54]), insert=dict(screen='website', **web, **H)),
         dict(at='picks', place='room', set=desk, people=e(), cam=cam([30, -70, 1.54], [40, -70, 1.6]), insert=dict(screen='booking', **bk, **H), events=[ev('two', 'pick'), ev('two', 'tap', after=10), ev('there', 'booked')], stamp=dict(at='pays', text='a deposit', x=500, y=1290, color=acc))],
        [dict(place='room', set=desk, people=e('typing'), cam=cam([40, -70, 1.6], [50, -70, 1.66]), insert=fam(dict(ev='m1', who='me', text='it is booked'), dict(ev='m2', who='me', text='and it is paid'), dict(ev='m3', who='me', text='Be there.')), events=[ev('booked', 'm1'), ev('paid', 'm2'), ev('Be', 'm3')])],
        [dict(place='shoot', in_=PAN(0.6, w='wall'), set=dict(sweep='#e6b9a0'), people=group + [who('frank', 1330, 1530, z=1.0, scale=0.88, move=[dict(at='Even', to=[800, 1530], dur=1.0, lead=10)])], cam=cam([0, 0, 1.0], [-10, 20, 1.06]), events=[ev('Frank^end', 'flash', after=4)])],
        [dict(place='counter', in_=PAN(0.55, w='wall'), set=dict(variant='studio', tod='day', accent='#5a5078', accent2=acc, wall='#e9e2f2', outside=0, notebook=300), people=[who('shooter', 520, 1290, 'stand', z=0.95)], cam=cam([-20, -40, 1.2], [-10, -50, 1.28])),
         dict(at='spend', place='counter', set=dict(variant='studio', tod='day', accent='#5a5078', accent2=acc, wall='#e9e2f2', outside=0, notebook=300), people=[who('shooter', 520, 1290, 'cheer', z=0.95)], cam=cam([10, -80, 1.45], [10, -90, 1.52]))],
        [dict(place='shoot', in_=DIS(0.5), set=dict(sweep='#8a78b8', wall='#22203a', camera=False), cam=cam([0, 0, 1], [10, -10, 1.05], shake=1), dim=0.45, card=dict(type='lesson', key=['plan']))],
        [dict(place='street', in_=DIS(0.4), set=shop(), cam=cam([0, 40, 1.0], [30, 70, 1.12])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(), cam=cam([-20, 60, 1.3], [-10, 60, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 'p:lit')]),
         dict(at='website', place='street', set=on(), cam=cam([0, 460, 1.6], [10, 460, 1.64]), insert=feat('website', **web), label=lab('a website')),
         dict(at='customers', place='street', set=on(), cam=cam([10, 460, 1.64], [20, 460, 1.68]), insert=feat('booking', finger=False, openEv='openT', **bk), label=lab('customers book your real open times', 48), events=[ev('open', 'openT'), ev('times', 'pick')]),
         dict(at='pay', place='street', set=on(), cam=cam([20, 460, 1.68], [30, 460, 1.72]), insert=feat('booking', finger=False, picked=True, **bk), label=lab('pay in full or leave a deposit', 50), events=[ev('deposit', 'booked')]),
         dict(at='money', place='street', set=on(), cam=cam([30, 460, 1.72], [40, 460, 1.76]), insert=feat('lock', wall1='#2a2448', wall2='#cf8fb0', notes=[dict(ev='n1', icon='check', title='deposit', sub='to your account', color='#23a26b')]), label=lab('straight to your account'), events=[ev('straight', 'n1')]),
         lockup(tod='night', horizon=1480, moonX=780, moonY=360, seed=71, tint='#8a63d2')]]
    save('ah-photographer-uncle-frank', dict(accent=acc, handheld=2, cast=cast, clock=[dict(from0=True, text='11:08', icon='moon'), dict(at='b1:Everyone', hide=True)],
         lesson=dict(breakBefore=['turns']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='D6C2FF', captions=True, chunks=3))


def detailer():
    acc, DT = '#1f8fc0', 'Detailer'
    cast = dict(nora=dict(seed=121, hair='curly', skin=4, hairCol=1, top='#e2ad4b', bottom='#3d2e29'), det=dict(seed=122, hair='short', skin=1, hairCol=4, top='#1f8fc0', bottom='#22314f', apron='#22314f'),
                buyer=dict(seed=123, hair='ponytail', skin=0, hairCol=5, top='#cf5f8d', bottom='#2a3150'))
    boot = lambda **k: dict(dict(body='#b8472f', tod=0.42), **k)
    n = lambda pose, **k: [who('nora', 800, 1650, pose, z=1.12, scale=1.08, **k)]
    H = dict(hand='nora')
    web = dict(title=DT, trade='detailer', cta='Book', accent=acc, heroBg='#a9d9ec', chips=['Every service', 'its price'])
    bk = dict(title=DT, sub='deep clean', day='Friday', pick='eight', icon='cal', accent=acc, dayIndex=1)
    shop = lambda **k: dict(tod='night', lamps=[-140, 1210], moonX=300, seed=82, shops=[{**dict(id='d', x=170, w=680, sign=DT, trade='detailer', awning=acc, facade='#4a6a80', doorSign='Closed', lit=0, upstairs=[0, 1]), **k}])
    on = lambda: shop(lit=1, doorSign='', upstairs=[1, 1])
    day = dict(shop(lit=1, doorSign='Open'), tod='day', car=dict(x=600, y=1640, body='#b8472f', stripe='#a03a26', sign=False), cardoor=dict(smell=True))
    mail = lambda **k: dict(screen='email', subject='review', badge='review', icon='star', accent=acc, **{'from': DT}, **k)
    beats = [
        [dict(place='trunk', set=boot(), people=n('stand', poses=[dict(at='tip', pose='startled')]), cam=cam([0, 40, 1.0], [10, 40, 1.08], ease='sine'), events=[ev('tip', 'tip', lead=8), ev('over', 'kick')]),
         dict(at='buyer', place='trunk', set=boot(milk=True), people=n('phone'), cam=cam([40, 0, 1.2], [50, 0, 1.24]), insert=dict(screen='lock', wall1='#5a2a3a', wall2='#e8a06a', x=430, notes=[dict(ev='n1', icon='user', title='The buyer', sub='is coming on Saturday', color='#cf5f8d')], **H), events=[ev('buyer', 'n1', lead=-3)])],
        [dict(place='trunk', in_=DIS(0.3), set=boot(milk=True, smell='#c6d68a', tod=0.3), people=n('startled'), cam=cam([-20, 40, 1.05], [0, 40, 1.12])),
         dict(at='tries', place='trunk', set=boot(milk=True, soda=True, smell='#c6d68a', tod=0.3), people=n('working', flip=-1), cam=cam([-20, 20, 1.2], [-10, 20, 1.26])),
         dict(at='Now', place='trunk', set=boot(milk=True, soda=True, smell='#ff9ac0', tod=0.3), people=n('stand', mouth='none'), cam=cam([-40, 40, 1.3], [40, 30, 1.4]))],
        [dict(place='trunk', set=boot(milk=True, soda=True, nojug=True, tod=0.2), people=n('phone'), cam=cam([40, 0, 1.25], [50, 0, 1.3]), insert=dict(screen='website', x=430, **web, **H)),
         dict(at='real', place='trunk', set=boot(milk=True, soda=True, nojug=True, tod=0.2), people=n('phone'), cam=cam([50, 0, 1.3], [55, 0, 1.32]), insert=dict(screen='booking', x=430, openEv='openT', **bk, **H), events=[ev('open', 'openT')])],
        [dict(place='trunk', set=boot(milk=True, soda=True, nojug=True, tod=0.2), people=n('phone'), cam=cam([55, 0, 1.32], [60, 0, 1.38]), insert=dict(screen='booking', x=430, **bk, **H), events=[ev('eight', 'pick'), ev('eight', 'tap', after=9), ev('eight^end', 'booked', after=8)],
              stamp=dict(at='No', text='No phone call', x=480, y=1290, size=50, color=acc))],
        [dict(place='street', in_=PAN(0.6), set=day, people=[who('det', 330, 1650, 'stand', z=1.13, poses=[dict(at='opens', pose='working'), dict(at='closes', pose='startled')])], cam=cam([-20, 260, 1.1], [0, 280, 1.2]), events=[ev('opens', 'door:open'), ev('closes', 'door:shut'), ev('closes', 'kick')]),
         dict(at='Then', place='trunk', in_=DIS(0.3), set=boot(milk=True, tod='day', nojug=True), people=[who('det', 270, 1640, 'working', z=1.12, scale=1.08)], cam=cam([-10, 20, 1.15], [10, 20, 1.22]))],
        [dict(place='trunk', in_=DIS(0.4), set=boot(clean=True, tod='day'), people=[who('buyer', 260, 1640, 'stand', z=1.12, scale=1.08, eyes='closed', poses=[dict(at='yes', pose='cheer')]), who('nora', 820, 1650, 'stand', z=1.12, scale=1.08, flip=-1, poses=[dict(at='yes', pose='cheer')])], cam=cam([0, 40, 1.0], [0, 40, 1.08])),
         dict(at='evening', place='trunk', in_=DIS(0.4), set=boot(clean=True, tod=0.42), people=n('phone'), cam=cam([40, 0, 1.2], [50, 0, 1.25]), insert=mail(x=430, **H), events=[ev('email', 'arrive')]),
         dict(at='She', place='trunk', set=boot(clean=True, tod=0.42), people=n('typing'), cam=cam([50, 0, 1.25], [60, 0, 1.3]), insert=dict(screen='review', title=DT, sub='review', reviewLabel='review', single=True, accent=acc, x=430, **H))],
        [dict(place='backdrop', in_=DIS(0.5), set=dict(tod=0.6, horizon=1480, seed=82, sunX=300, sunY=700), cam=cam([0, 0, 1], [20, -10, 1.05], shake=1), card=dict(type='lesson', key=['embarrassing'], size=78))],
        [dict(place='street', in_=DIS(0.4), set=shop(), cam=cam([0, 40, 1.0], [30, 70, 1.12])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(), cam=cam([-20, 60, 1.3], [-10, 60, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 'd:lit')]),
         dict(at='website', place='street', set=on(), cam=cam([0, 460, 1.6], [10, 460, 1.64]), insert=feat('website', **{**web, 'chips': ['services', 'prices']}), label=lab('your services, prices and real open times', 46)),
         dict(at='online', place='street', set=on(), cam=cam([10, 460, 1.64], [20, 460, 1.68]), insert=feat('booking', finger=False, picked=True, **bk), label=lab('online booking'), events=[ev('booking', 'booked')]),
         dict(at='every', place='street', set=on(), cam=cam([20, 460, 1.68], [30, 460, 1.74]), insert=feat('email', **{k: v for k, v in mail().items() if k != 'screen'}), label=lab('asked for a review after their appointment', 46), events=[ev('asked', 'arrive')]),
         lockup(tod=0.4, horizon=1480, moonX=780, seed=82, tint='#1f8fc0')]]
    save('ah-detailer-spilled-milk', dict(accent=acc, handheld=3, cast=cast, clock=[dict(from0=True, text='6:34', icon='sun'), dict(at='b1:She', hide=True)],
         lesson=dict(breakBefore=['people']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='9FDCF5', captions=True, chunks=3))


def tailor():
    acc, TL = '#1f8a66', 'Tailor'
    nd = dict(seed=131, hair='bun', skin=3, hairCol=0, top='#1f7a5a', bottom='#1f7a5a', gown=True)
    cast = dict(nadia=nd, shut=dict(nd, zip='closed'), torn=dict(nd, zip='open'), tail=dict(seed=132, hair='short', skin=1, hairCol=6, top='#7a4a6a', bottom='#2a3150'))
    bed = dict(variant='bedroom', tod='night', wall=['#3a2438', '#d9a090', '#f0dcd2'], blanket='#c98a4a', lamp='on', cello=235)
    n = lambda who_='nadia', pose='phone', **k: [who(who_, 560, 1420, pose, z=1.08, **k)]
    H = dict(hand='nadia')
    q = 'can you replace a zipper by Friday?'
    ch = dict(screen='chat', title=TL, accent=acc, **H)
    card = dict(ev='card', kind='slots', day='Wednesday', pick='nine', pickEv='pick', tapEv='tap', bookedEv='booked', tapFinger=True)
    old = [dict(who='me', text=q), dict(who='them', text='Yes. A zipper takes two days.')]
    shop = lambda **k: dict(tod='night', rain=True, lamps=[-140, 1210], moonX=860, seed=93, shops=[{**dict(id='t', x=170, w=680, sign=TL, trade='tailor', awning=acc, facade='#6a4a4a', doorSign='Closed', lit=0, upstairs=[0, 0]), **k}])
    on = lambda: shop(lit=1, doorSign='', upstairs=[1, 0])
    beats = [
        [dict(place='room', set=bed, people=n('shut', 'back'), cam=cam([10, 20, 1.15], [20, -20, 1.3], ease='sine')),
         dict(at='breaks', place='room', set=bed, people=n('torn', 'back', react='breaks'), cam=cam([20, 10, 1.7], [20, 0, 1.9]), events=[ev('breaks', 'kick')])],
        [dict(place='stage', in_=DIS(0.35), set=dict(cello=480), people=[who('nadia', 480, 1310, 'cello', z=1.0)], cam=cam([0, 40, 1.0], [0, 20, 1.08])),
         dict(at='owns', place='pins', set={}, cam=cam([0, 0, 1.0], [10, 20, 1.14]))],
        [dict(place='room', in_=DIS(0.3), set=bed, people=n(), cam=cam([20, -20, 1.4], [30, -30, 1.46]), insert=dict(screen='website', title=TL, trade='tailor', cta='Book', accent=acc, heroBg='#c9e2d6', chatLabel='chat', **H), events=[ev('chat', 'chat')]),
         dict(at='types', place='room', set=bed, people=n(pose='typing'), cam=cam([30, -30, 1.46], [40, -30, 1.52]), insert=dict(ch, draft=dict(ev='draft', send='m1', text=q), msgs=[dict(ev='m1', who='me', text=q)]), events=[ev('can', 'draft'), ev('Friday^end', 'm1')])],
        [dict(place='room', set=bed, people=n(), cam=cam([40, -30, 1.52], [50, -30, 1.58]), insert=dict(ch, msgs=[old[0], dict(ev='m2', typingEv='typing', who='them', text=old[1]['text'])]), events=[ev('answers', 'typing'), ev('Yes', 'm2')])],
        [dict(place='room', set=bed, people=n(), cam=cam([50, -30, 1.58], [60, -30, 1.62]), insert=dict(ch, msgs=old + [card]), events=[ev('Wednesday', 'card'), ev('nine', 'pick'), ev('takes', 'tap'), ev('Booked', 'booked')]),
         dict(at='Now', place='room', in_=DIS(0.4), set=dict(bed, lamp='off', sleeper=True, cello=None), people=[who('nadia', 250, 958, 'asleep')], cam=cam([-60, 60, 1.2], [-70, 60, 1.28], ease='sine'))],
        [dict(place='stage', in_=dict(type='tilt', dir=-1, dur=0.7, wiperColor='#3a1420'), set=dict(cello=480), people=[who('nadia', 480, 1310, 'cello', z=1.0, eyes='closed')], cam=cam([20, -20, 1.35], [0, 40, 1.0], ease='inOut'))],
        [dict(place='stage', in_=DIS(0.5), set=dict(cello=480), cam=cam([0, 0, 1], [10, 10, 1.05], shake=1), dim=0.6, card=dict(type='lesson', key=['answer']))],
        [dict(place='street', in_=DIS(0.4), set=shop(), cam=cam([0, 40, 1.0], [30, 70, 1.12])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(), cam=cam([-20, 60, 1.3], [-10, 60, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 't:lit')]),
         dict(at='AI', place='street', set=on(), cam=cam([0, 460, 1.6], [10, 460, 1.64]), insert=feat('website', title=TL, trade='tailor', accent=acc, heroBg='#c9e2d6', chatLabel='AI chat'), label=lab('an AI chat on your website', 50), events=[ev('chat', 'chat')]),
         dict(at='answers#2', place='street', set=on(), cam=cam([10, 460, 1.64], [20, 460, 1.68]), insert=feat('chat', title=TL, accent=acc, msgs=[old[0], dict(ev='m2', who='them', text=old[1]['text'])]), label=lab('answers from your own information', 48), events=[ev('own', 'm2')]),
         dict(at='takes', place='street', set=on(), cam=cam([20, 460, 1.68], [30, 460, 1.72]), todKeys=[dict(at='day', tod='day', dur=0.4), dict(at='night', tod='night', dur=0.5)], insert=feat('chat', title=TL, accent=acc, msgs=old + [dict(card, ev=None, tapFinger=False)]), label=lab('takes bookings day and night', 50), events=[ev('bookings', 'pick'), ev('day', 'booked')]),
         dict(at='saves', place='street', set=on(), cam=cam([30, 460, 1.72], [40, 460, 1.76]), insert=feat('customers', title='every customer', accent=acc, rows=[dict(icon='user', ev='r1', isNew=True)], old=3), label=lab('saves every customer'), events=[ev('every', 'r1')]),
         lockup(tod='night', horizon=1480, moonX=300, moonY=380, seed=93, tint='#1f8a66')]]
    save('ah-tailor-cello-zipper', dict(accent=acc, handheld=2, cast=cast, clock=[dict(from0=True, text='12:48', icon='moon'), dict(at='b1:On', hide=True)],
         lesson=dict(breakBefore=['She']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='A6E8C9', captions=True, chunks=3))


def florist():
    acc, FS = '#d9527e', 'Flower shop'
    cast = dict(andre=dict(seed=141, hair='short', skin=5, hairCol=0, top='#7fa8c8', bottom='#2a3150'), wife=dict(seed=142, hair='waves', skin=3, hairCol=1, top='#f2b8a0', bottom='#3a2f4a'),
                flo=dict(seed=143, hair='ponytail', skin=0, hairCol=3, top='#efe7d8', bottom='#3d2e29', apron='#2f7a50'))
    bed = dict(variant='bedroom', tod='night', wall=['#1f2f52', '#a8b0d0', '#e0e4f0'], blanket='#4f6fb0', sleeper=True)
    ab = lambda **k: [who('wife', 235, 950, 'asleep', z=1.0), who('andre', 560, 1290, 'sit', **k)]
    H = dict(hand='andre')
    q = 'flower shop early'
    sr = dict(screen='search', query=q, results=[dict(title=FS, icon='pin', color='#7a8ab0'), dict(title=FS, icon='pin', color='#e2ad4b'), dict(title=FS, icon='pin', color=acc)], **H)
    pf = lambda **k: dict(screen='profile', title=FS, facts=True, slide='force', **k)
    good = dict(photos=True, hoursText='open at seven', accent=acc)
    web = dict(title=FS, trade='flowers', cta='Order' if False else 'Book', accent=acc, heroBg='#f7d3dd', chips=['open at seven'])
    web.pop('cta')
    shop = lambda **k: dict(tod='night', lamps=[-140, 1210], moonX=860, seed=104, shops=[{**dict(id='f', x=170, w=680, sign=FS, trade='flowers', awning=acc, facade='#3f6a58', doorSign='Closed', lit=0, upstairs=[0, 1]), **k}])
    on = lambda: shop(lit=1, doorSign='', upstairs=[1, 1])
    brk = dict(kind='breakfast', tod=0.85, flowers=True, chairs=[290, 790])
    beats = [
        [dict(place='room', set=bed, people=[who('wife', 235, 950, 'asleep', z=1.0), who('andre', 560, 1290, 'rest')], cam=cam([10, 20, 1.15], [120, 20, 1.3], ease='sine'), events=[ev('lights', 'notify')]),
         dict(at='anniversary', place='room', set=dict(bed, nightPhone='lit'), people=ab(mouth='o'), cam=cam([20, -30, 1.4], [30, -40, 1.46]), insert=dict(screen='lock', wall1='#1f2f52', wall2='#d98aa8', notes=[dict(ev='n1', icon='star', title='anniversary', sub='tomorrow', color=acc)], **H), events=[ev('anniversary', 'n1', lead=-3)])],
        [dict(place='room', set=bed, people=ab(mouth='none'), cam=cam([-240, 0, 1.5], [-200, 0, 1.55], ease='sine')),
         dict(at='He', place='room', set=bed, people=ab(mouth='o'), cam=cam([10, -90, 1.75], [10, -100, 1.85], shake=0.5))],
        [dict(place='room', set=bed, people=ab(), cam=cam([20, -50, 1.5], [30, -60, 1.56]), insert=dict(sr), events=[ev('Very', 'type'), ev('shop', 'results')])],
        [dict(place='room', set=bed, people=ab(), cam=cam([30, -60, 1.56], [35, -60, 1.58]), insert=pf(missing='hours', accent='#7a8ab0', heroBg='#dfe3ec', **H), events=[ev('no', 'miss')]),
         dict(at='second', place='room', set=bed, people=ab(), cam=cam([35, -60, 1.58], [40, -60, 1.6]), insert=pf(missing='photos', accent='#c98a1f', **H), events=[ev('no#2', 'miss')]),
         dict(at='third', place='room', set=bed, people=ab(), cam=cam([40, -60, 1.6], [50, -60, 1.66]), insert=pf(**good, **H), events=[ev('open', 'hours'), ev('photos#2', 'photos')])],
        [dict(place='street', in_=PAN(0.6), set=dict(shop(lit=1, doorSign='Open'), tod=0.6), people=[who('andre', -80, 1330, 'stand', z=1.05, scale=0.95, move=[dict(at='beat', to=[560, 1330], dur=2.2, ease='out')])], cam=cam([-60, 60, 1.05], [20, 40, 1.2]))],
        [dict(place='table', in_=PAN(0.6, w='wall'), set=brk, people=[who('andre', 290, 1420, 'stand', z=0.95), who('wife', 790, 1420, 'stand', z=0.95, flip=-1, poses=[dict(at='She', pose='cheer')])], cam=cam([0, 20, 1.0], [0, 0, 1.08])),
         dict(at='He', place='table', set=brk, people=[who('andre', 290, 1420, 'stand', z=0.95), who('wife', 790, 1420, 'stand', z=0.95, flip=-1)], cam=cam([-150, -90, 1.6], [-160, -110, 1.8]))],
        [dict(place='counter', in_=DIS(0.5), set=dict(variant='flowers', tod=0.5, accent='#2f7a50', accent2=acc, outside=0, pace=0), cam=cam([40, -60, 1.0], [60, -70, 1.06]), dim=0.55, card=dict(type='lesson', key=['first']))],
        [dict(place='street', in_=DIS(0.4), set=shop(), cam=cam([0, 40, 1.0], [30, 70, 1.12])),
         dict(at='Busier', place='street', in_=DIS(0.3), set=shop(), cam=cam([-20, 60, 1.3], [-10, 60, 1.36]), label=lab('one system', at='system'), events=[ev('Busier', 'f:lit')]),
         dict(at='website', place='street', set=on(), cam=cam([0, 460, 1.6], [10, 460, 1.64]), insert=feat('website', **web), label=lab('a website built for you')),
         dict(at='Google', place='street', set=on(), cam=cam([10, 460, 1.64], [20, 460, 1.68]), insert=feat('profile', title=FS, facts=True, **good), label=lab('your Google Business Profile set up', 48), events=[ev('Google', 'photos', lead=-8), ev('hours', 'hours')]),
         dict(at='both', place='street', set=on(), cam=cam([20, 460, 1.68], [30, 460, 1.74]), insert=feat('profile', title=FS, facts=True, shown=True, **good), label=lab('both say the same')),
         lockup(tod=0.3, horizon=1480, moonX=780, moonY=360, seed=104, tint='#d9527e')]]
    save('ah-florist-anniversary', dict(accent=acc, handheld=2, cast=cast, clock=[dict(from0=True, text='11:49', icon='moon'), dict(at='b1:His', hide=True)],
         lesson=dict(breakBefore=['they']), beats=fix([{'shots': b} for b in beats])), dict(mood='warm', hi='FFB8CC', captions=True, chunks=3))


if __name__ == '__main__':
    for f in (snow, barber, sandwich, photo, detailer, tailor, florist):
        f()
    print('seven plans written')
