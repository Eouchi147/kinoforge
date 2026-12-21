"""Plans for the three Priya-style remakes (21 Dec 2026): plumber, nail studio, cleaner, each in English and French.
One function per film writes both languages from one shot list, so the two cuts stay the same film.
Usage: python3 lib/remakes.py  (writes stories/<id>/plan.json, render.json and video/index.html)"""
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stories')
STUB = """<!doctype html>
<html><head><meta charset="utf-8"><style>html,body{margin:0;background:#000}canvas{display:block}</style></head>
<body><script type="module">
import { boot } from '../../../engines/afterhours/engine.js';
boot({ base: '../' });
</script></body></html>
"""

def save(id, plan, render):
    d = os.path.join(B, id); os.makedirs(os.path.join(d, 'video'), exist_ok=True)
    plan = dict(episode=id, **plan)
    json.dump(plan, open(os.path.join(d, 'plan.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(render, open(os.path.join(d, 'render.json'), 'w'))
    open(os.path.join(d, 'video', 'index.html'), 'w').write(STUB)

def ins(screen, **k):
    return dict(screen=screen, **k)

FEAT = dict(hand=False, x=480, y=860, scale=0.8, tilt=0.0, scrim=0.5)

# ---------------------------------------------------------------- plumber: Omar's cold shower (AI receptionist)
def plumber(fr):
    W = (lambda en, f: f if fr else en)
    PL = W('Plumber', 'Plombier'); CL = W('Closed', 'Fermé')
    acc = '#3a9ad9'
    cast = {'omar': {'seed': 31, 'hair': 'short', 'skin': 3, 'hairCol': 0, 'top': '#6f8fa8', 'bottom': '#2a3150', 'shoe': '#efe9de'},
            'owner': {'seed': 44, 'hair': 'bun', 'skin': 1, 'hairCol': 2, 'top': '#efe7d8', 'bottom': '#3d2e29'}}
    bath = lambda **k: dict(variant='bathroom', tod='night', heater=860, mirrorX=1400, **k)
    shops = lambda **k: [dict(id='p1', x=40, w=480, sign=PL, trade='plumber', awning='#c8553d', facade='#7a6a5a', doorSign=CL, lit=0, upstairs=[0, 1]),
                         {**dict(id='p2', x=560, w=480, sign=PL, trade='plumber', awning=acc, facade='#5a6a7a', awning2='#2b2433', doorSign=CL, lit=0, upstairs=[0, 0]), **k}]
    street = lambda **k: dict(tod='night', snow=True, lamps=[-120, 1180], moonX=900, shops=shops(**k))
    omar = lambda pose, **k: [dict(who='omar', x=330, y=1290, pose=pose, **k)]
    call = dict(screen='call', hand='omar', name=PL, color=acc)
    aiS = dict(screen='ai', hand='omar', name=PL, accent=acc, icon='wrench')
    l1 = W('What happened?', 'Que se passe-t-il?'); l2 = W('ice cold', 'glacée'); l3 = W('Which morning works?', 'Quel matin vous convient?')
    l4 = W('Thursday at eight is open.', "Jeudi à huit heures, c'est libre.")
    lines = [dict(ev='l1', who='ai', text=l1), dict(ev='l2', who='me', text=l2), dict(ev='l3', who='ai', text=l3), dict(ev='l4', who='ai', text=l4)]
    bed = dict(variant='bedroom', wall=['#2c2a40', '#d9b48a', '#efe2c8'], blanket='#6f8fd6')
    beats = []
    # 0 hook: the cold shower, then his phone: parents on Friday
    beats.append({'shots': [
        dict(place='room', set=bath(), people=omar('startled', react=W('cold', 'glacée')),
             cam=dict(**{'from': [-210, 120, 1.18]}, to=[-200, 110, 1.24], ease='sine', moves=[dict(at=W('cold', 'glacée'), to=[-160, 60, 1.42], dur=0.5)]),
             events=[dict(at=W('cold', 'glacée'), do='kick')]),
        dict(at='parents', place='room', set=bath(), people=omar('phone'), cam=dict(**{'from': [-120, -40, 1.5]}, to=[-100, -50, 1.56]),
             insert=dict(screen='lock', hand='omar', wall1='#2a4a66', wall2='#d9a06a',
                         notes=[dict(ev='n1', icon='cal', title=W('Friday', 'vendredi'), sub='parents', color=acc)]),
             events=[dict(at=W('Friday', 'vendredi'), do='n1')])]})
    # 1 the water heater is silent; the plumbers closed; he calls one
    beats.append({'shots': [
        dict(place='room', in_=dict(type='pan', dir=1, dur=0.6, wiper='none'), set=bath(), people=omar('stand'),
             cam=dict(**{'from': [380, -40, 1.5]}, to=[420, -10, 1.62]), events=[dict(at=W('silent', 'bruit'), do='pilot:off', lead=4)]),
        dict(at=W('Every', 'Tous'), place='street', in_=dict(type='pan', dir=1, dur=0.6, wiper='post'), set=street(),
             cam=dict(**{'from': [40, 0, 1.18]}, to=[60, 10, 1.24])),
        dict(at=W('calls', 'appelle'), place='room', in_=dict(type='dissolve', dur=0.3), set=bath(), people=omar('call'),
             cam=dict(**{'from': [-110, -50, 1.56]}, to=[-100, -50, 1.6]), insert=dict(call))]})
    # 2 he expects voicemail; a calm voice answers in the plumber's name
    beats.append({'shots': [
        dict(place='room', set=bath(), people=omar('call'), cam=dict(**{'from': [-100, -50, 1.6]}, to=[-90, -50, 1.64]), insert=dict(call)),
        dict(at=W('answers', 'répond'), place='street', in_=dict(type='pan', dir=1, dur=0.55, wiper='post'), set=street(ringing=True),
             cam=dict(**{'from': [300, 120, 1.7]}, to=[330, 230, 2.2]), events=[dict(at=W('answers', 'répond'), do='p2:answer', lead=-3)]),
        dict(at=W("plumber's", 'plombier'), place='room', in_=dict(type='dissolve', dur=0.25), set=bath(), people=omar('call'),
             cam=dict(**{'from': [-90, -50, 1.62]}, to=[-80, -50, 1.66]), insert=dict(aiS, enter='cut', fresh=True), events=[dict(at=W("plumber's", 'plombier'), do='answer')])]})
    # 3 the AI receptionist asks
    beats.append({'shots': [
        dict(place='room', set=bath(), people=omar('call'), cam=dict(**{'from': [-80, -50, 1.66]}, to=[-60, -60, 1.72]),
             insert=dict(aiS, answered=True, lines=lines),
             events=[dict(at=W('asks', 'demande'), do='l1'), dict(at=W('happened^end', 'passe-t-il^end'), do='l2', after=4), dict(at=W('which', 'quel'), do='l3')])]})
    # 4 booked before he hangs up
    beats.append({'shots': [
        dict(place='room', set=bath(), people=omar('call'), cam=dict(**{'from': [-60, -60, 1.72]}, to=[-50, -60, 1.76]),
             insert=dict(aiS, answered=True, lines=lines), events=[dict(at=W('Thursday', 'Jeudi'), do='l4')]),
        dict(at=W('Booked', 'Réservé'), place='room', in_=dict(type='dissolve', dur=0.25), set=bath(water='off', pilot='off'), people=omar('cheer'),
             cam=dict(**{'from': [120, 40, 1.12]}, to=[140, 40, 1.18]), stamp=dict(at=W('Booked', 'Réservé'), text=W('Booked', 'Réservé'), x=560, y=560))]})
    # 5 the owner asleep; morning: the job on her phone and in her calendar
    sub = W('Thursday at eight', 'Jeudi à huit heures')
    beats.append({'shots': [
        dict(place='room', in_=dict(type='tilt', dir=-1, dur=0.7, wiperColor='#12141e'), set=dict(bed, tod='night', sleeper=True),
             people=[dict(who='owner', x=250, y=958, pose='asleep')], cam=dict(**{'from': [-160, 60, 1.48]}, to=[-140, 50, 1.54], ease='sine')),
        dict(at=W('morning', 'matin'), place='room', in_=dict(type='dissolve', dur=0.5), set=dict(bed, tod=0.3), todKeys=[dict(at=W('morning', 'matin'), tod='morning', dur=1.6)],
             people=[dict(who='owner', x=330, y=1290, pose='sit')], cam=dict(**{'from': [60, 20, 1.18]}, to=[40, 0, 1.24]), events=[dict(at=W('morning', 'matin'), do='notify')]),
        dict(at=W('job', 'travail'), place='room', set=dict(bed, tod='morning'), people=[dict(who='owner', x=330, y=1290, pose='sit')],
             cam=dict(**{'from': [40, 0, 1.24]}, to=[30, -10, 1.3]),
             insert=dict(screen='lock', hand='owner', notes=[dict(ev='n1', icon='check', title=W('Booked', 'Réservé'), sub=sub, color='#23a26b')]), events=[dict(at=W('job', 'travail'), do='n1')]),
        dict(at=W('calendar', 'calendrier'), place='room', set=dict(bed, tod='morning'), people=[dict(who='owner', x=330, y=1290, pose='sit')],
             cam=dict(**{'from': [30, -10, 1.3]}, to=[20, -20, 1.34]),
             insert=dict(screen='calendar', hand='owner', day=W('Thursday', 'Jeudi'), entry=W('water heater', 'chauffe-eau'), sub=sub, accent=acc), events=[dict(at=W('calendar', 'calendrier'), do='add')])]})
    # 6 the lesson over a snowy street at dawn
    beats.append({'shots': [
        dict(place='street', in_=dict(type='dissolve', dur=0.5), set=dict(street(), tod='dawn'), cam=dict(**{'from': [0, -190, 0.92]}, to=[10, -200, 0.95]),
             card=dict(type='lesson', key=[W('happens', 'arrive')]))]})
    # 7 Busier: answers, day and night, books during the call, urgent calls through
    st = lambda **k: street(lit=1, answered=True, doorSign='', **k)
    beats.append({'shots': [
        dict(place='street', in_=dict(type='dissolve', dur=0.4), set=street(ringing=True), cam=dict(**{'from': [0, 40, 1.0]}, to=[40, 80, 1.14])),
        dict(at='Busier', place='street', in_=dict(type='dissolve', dur=0.3), set=street(upstairs=[1, 1]), cam=dict(**{'from': [300, 80, 1.55]}, to=[310, 70, 1.62]),
             label=dict(at=W('system', 'système'), text=W('one system', 'un seul système')), events=[dict(at='Busier', do='p2:lit', lead=-4)]),
        dict(at=W('AI', 'réceptionniste'), place='street', set=st(), cam=dict(**{'from': [320, 300, 1.9]}, to=[330, 310, 1.94]),
             insert=dict(aiS, **FEAT), label=dict(text=W('an AI receptionist', 'une réceptionniste IA')), events=[dict(at=W('answers#2', 'répond#2'), do='answer')]),
        dict(at=W('answers#2', 'répond#2'), place='street', set=st(), cam=dict(**{'from': [330, 310, 1.94]}, to=[340, 310, 1.98]),
             insert=dict(aiS, answered=True, **FEAT), label=dict(text=W("answers every call in your business's name", 'répond à chaque appel au nom de votre entreprise'), size=50)),
        dict(at=W('day', 'jour'), place='street', set=st(), todKeys=[dict(at=W('day', 'jour'), tod='day', dur=0.45), dict(at=W('night', 'nuit'), tod='night', dur=0.6)],
             cam=dict(**{'from': [340, 310, 1.98]}, to=[350, 300, 1.92]), insert=dict(aiS, answered=True, **FEAT), label=dict(text=W('day and night', 'jour et nuit'))),
        dict(at=W('books', 'prend'), place='street', set=st(), cam=dict(**{'from': [350, 300, 1.92]}, to=[350, 320, 1.98]),
             insert=dict(screen='booking', title=PL, day=W('Thursday', 'Jeudi'), pick=W('eight', 'huit'), accent=acc, icon='wrench', finger=False, **FEAT),
             label=dict(text=W('books the work during the call', "prend le rendez-vous pendant l'appel"), size=50),
             events=[dict(at=W('work', 'rendez-vous'), do='pick'), dict(at=W('during', 'pendant'), do='booked')]),
        dict(at=W('puts', 'transfère'), place='street', set=st(), cam=dict(**{'from': [350, 320, 1.98]}, to=[360, 330, 2.02]),
             insert=dict(screen='urgent', **{'from': W('AI receptionist', 'Réceptionniste IA')}, word=W('urgent', 'urgents'), tag=W('urgent', 'urgents'), **FEAT),
             label=dict(text=W('puts urgent calls through to you', 'vous transfère les appels urgents'), size=48), events=[dict(at=W('you', 'urgents'), do='accept')]),
        dict(at='busier.ca', place='backdrop', in_=dict(type='dissolve', dur=0.45), set=dict(tod='night', horizon=1440, moonX=780, moonY=360, seed=4, tint='#3a6a9a'),
             cam=dict(**{'from': [0, 0, 1.0]}, to=[30, -20, 1.06], shake=1), card=dict(type='lockup'))]})
    for b in beats:
        for s in b['shots']:
            if 'in_' in s: s['in'] = s.pop('in_')
    plan = dict(accent=acc, handheld=3, cast=cast,
                clock=[dict(from0=True, text=W('12:07', '0:07'), icon='moon'), dict(at=W('b1:Every', 'b1:Tous'), hide=True)],
                lesson=dict(breakBefore=[W('Not', 'Pas')]), beats=beats)
    save('ah-plumber-cold-shower' + ('-fr' if fr else ''), plan, dict(mood='warm', hi='9CD4FF', captions=True, chunks=3))

def fix(beats):
    for b in beats:
        for s in b['shots']:
            if 'in_' in s: s['in'] = s.pop('in_')
    return beats

# ---------------------------------------------------------------- nail studio: Leila's chipped nail (book and pay online)
def nails(fr):
    W = (lambda en, f: f if fr else en)
    NS = W('Nail studio', "Salon d'ongles"); acc = '#c2417a'; pol = '#c2417a'
    cast = {'leila': {'seed': 52, 'hair': 'waves', 'skin': 1, 'hairCol': 1, 'top': '#7fb0a8', 'bottom': '#3a2f4a'},
            'owner': {'seed': 63, 'hair': 'ponytail', 'skin': 4, 'hairCol': 0, 'top': '#f2b134', 'bottom': '#2a3150'}}
    liv = lambda **k: dict(variant='living', tod='night', sofa='#6a4a7a', cushion='#c2417a', toolbox=False, rug='#3a2f4a', **k)
    leila = lambda pose='sit': [dict(who='leila', x=520, y=1360, pose=pose, z=1.0)]
    H = dict(hand='leila', nails=pol, chip=True)
    web = dict(screen='website', title=NS, trade='salon', cta=W('Book', 'Réserver'), accent=acc, **H)
    bk = dict(screen='booking', title=NS, sub=W('fresh set', 'nouvelle pose'), day=W('Friday', 'vendredi'), pick=W('five', 'cinq'), icon='scissors', accent=acc, openEv='openT', finger=True, **H)
    shops = lambda **k: [dict(id='n0', x=-300, w=520, trade='flowers', awning='#3f8a5a', facade='#4a5a7a', lit=0),
                         {**dict(id='n1', x=260, w=600, sign=NS, trade='nails', awning=acc, facade='#7a5a7a', doorSign=W('Closed', 'Fermé'), lit=0, upstairs=[1, 0]), **k}]
    street = lambda **k: dict(tod='night', lamps=[120, 1120], moonX=880, rain=False, shops=shops(**k))
    bed = dict(variant='bedroom', wall=['#1f3a2e', '#c9b48a', '#e9e6d2'], blanket='#d98a5a')
    sub = W('Friday at five', 'vendredi à cinq heures')
    beats = [
      {'shots': [
        dict(place='room', set=liv(), people=leila(), cam=dict(**{'from': [-20, -40, 1.42]}, to=[-10, -50, 1.48], ease='sine')),
        dict(at=W('chipped', 'cassé'), place='room', set=liv(), people=leila(), cam=dict(**{'from': [40, -40, 1.5]}, to=[60, -50, 1.56]),
             insert=dict(screen='lock', wall1='#3a2f4a', wall2='#d68aa0', notes=[dict(ev='n1', icon='cal', title=W('Saturday', 'samedi'), sub=W('engagement photos', 'photos de fiançailles'), color=acc)], **H),
             events=[dict(at=W('engagement', 'fiançailles'), do='n1')])]},
      {'shots': [
        dict(place='street', in_=dict(type='pan', dir=1, dur=0.7, wiper='post'), set=street(), cam=dict(**{'from': [120, -40, 1.3]}, to=[150, -20, 1.38]),
             events=[dict(at=W('closed', 'fermé'), do='kick')]),
        dict(at=W('opens', 'ouvre'), place='room', in_=dict(type='dissolve', dur=0.35), set=liv(), people=leila(), cam=dict(**{'from': [40, -50, 1.5]}, to=[50, -60, 1.56]), insert=dict(web))]},
      {'shots': [
        dict(place='room', set=liv(), people=leila(), cam=dict(**{'from': [50, -60, 1.56]}, to=[60, -60, 1.6]), insert=dict(web), events=[dict(at=W('Book', 'Réserver'), do='cta')]),
        dict(at=W('picks', 'choisit'), place='room', set=liv(), people=leila(), cam=dict(**{'from': [60, -60, 1.6]}, to=[70, -60, 1.64]), insert=dict(bk), events=[dict(at=W('open', 'libres'), do='openT')])]},
      {'shots': [
        dict(place='room', set=liv(), people=leila(), cam=dict(**{'from': [70, -60, 1.64]}, to=[80, -60, 1.68]), insert=dict(bk, picked=False),
             events=[dict(at='beat', do='openT', lead=40), dict(at=W('five', 'cinq'), do='pick'), dict(at=W('taps', 'touche'), do='tap')]),
        dict(at=W('pays', 'paie'), place='room', set=liv(), people=leila(), cam=dict(**{'from': [80, -60, 1.68]}, to=[90, -60, 1.72]), insert=dict(bk),
             events=[dict(at='beat', do='openT', lead=80), dict(at='beat', do='pick', lead=60), dict(at='beat', do='tap', lead=40)],
             stamp=dict(at=W('pays', 'paie'), text=W('pays online', 'paie en ligne'), x=540, y=1320))]},
      {'shots': [
        dict(place='room', set=liv(), people=leila(), cam=dict(**{'from': [90, -60, 1.72]}, to=[90, -60, 1.74]), insert=dict(bk),
             events=[dict(at='beat', do='openT', lead=80), dict(at='beat', do='pick', lead=60), dict(at='beat', do='tap', lead=40), dict(at=W('Booked', 'Réservé'), do='booked')]),
        dict(at='confirmation', place='room', set=liv(), people=leila(), cam=dict(**{'from': [90, -60, 1.74]}, to=[100, -60, 1.78]),
             insert=dict(screen='email', **{'from': NS}, subject='confirmation', icon='scissors', accent=acc, **H), events=[dict(at=W('lands', 'arrive'), do='arrive')])]},
      {'shots': [
        dict(place='room', in_=dict(type='pan', dir=1, dur=0.7, wiper='wall', wiperColor='#14201a'), set=dict(bed, tod='night', sleeper=True),
             people=[dict(who='owner', x=250, y=958, pose='asleep')], cam=dict(**{'from': [-140, 80, 1.44]}, to=[-120, 70, 1.5], ease='sine')),
        dict(at=W('wakes', 'réveil'), place='room', in_=dict(type='dissolve', dur=0.5), set=dict(bed, tod=0.3), todKeys=[dict(at=W('wakes', 'réveil'), tod='morning', dur=1.4)],
             people=[dict(who='owner', x=330, y=1290, pose='sit')], cam=dict(**{'from': [60, 20, 1.18]}, to=[40, 0, 1.24]), events=[dict(at=W('wakes', 'réveil'), do='notify')]),
        dict(at=W('booking', 'rendez-vous'), place='room', set=dict(bed, tod='morning'), people=[dict(who='owner', x=330, y=1290, pose='sit')], cam=dict(**{'from': [40, 0, 1.24]}, to=[30, -10, 1.3]),
             insert=dict(screen='lock', hand='owner', notes=[dict(ev='n1', icon='check', title=W('Booked', 'Réservé'), sub=sub, color='#23a26b'), dict(ev='n2', icon='check', title=W('already paid', 'déjà payé'), color=acc)]),
             events=[dict(at=W('booking', 'rendez-vous'), do='n1'), dict(at=W('paid', 'payé'), do='n2')])]},
      {'shots': [
        dict(place='backdrop', in_=dict(type='dissolve', dur=0.5), set=dict(tod='night', lake=True, dockY=1500, moonX=760, moonY=520, seed=14), cam=dict(**{'from': [0, 0, 1.0]}, to=[20, -10, 1.05], shake=1),
             card=dict(type='lesson', key=[W('lose', 'perdu')]))]},
    ]
    lit = lambda: street(lit=1, doorSign='', upstairs=[1, 1])
    beats.append({'shots': [
        dict(place='room', in_=dict(type='dissolve', dur=0.45), set=dict(bed, tod='night', sleeper=True), people=[dict(who='owner', x=250, y=958, pose='asleep')], cam=dict(**{'from': [0, 0, 1.0]}, to=[40, 30, 1.12], ease='sine')),
        dict(at='Busier', place='street', in_=dict(type='pan', dir=1, dur=0.7, wiper='post'), set=street(), cam=dict(**{'from': [150, -20, 1.3]}, to=[170, -10, 1.36]),
             label=dict(at=W('system', 'système'), text=W('one system', 'un seul système')), events=[dict(at='Busier', do='n1:lit')]),
        dict(at=W('website', 'site'), place='street', set=lit(), cam=dict(**{'from': [170, 380, 1.6]}, to=[180, 390, 1.64]), insert=dict(web, **FEAT), label=dict(text=W('a website', 'un site Web'))),
        dict(at=W('book#2', 'réservent'), place='street', set=lit(), cam=dict(**{'from': [180, 390, 1.64]}, to=[190, 400, 1.68]), insert=dict(bk, **FEAT, finger_=0),
             label=dict(text=W('book your real open times', 'réservent vos vraies heures libres'), size=50), events=[dict(at=W('open', 'libres'), do='openT'), dict(at=W('times', 'heures'), do='pick')]),
        dict(at=W('pay#2', 'paient'), place='street', set=lit(), cam=dict(**{'from': [190, 400, 1.68]}, to=[200, 400, 1.7]), insert=dict(bk, **FEAT),
             label=dict(text=W('pay online', 'paient en ligne')), events=[dict(at='beat', do='openT', lead=200), dict(at='beat', do='pick', lead=180), dict(at=W('online', 'ligne'), do='booked')]),
        dict(at=W('every', 'chaque'), place='room', in_=dict(type='dissolve', dur=0.35), set=dict(bed, tod='night', sleeper=True, nightPhone='lit'), people=[dict(who='owner', x=250, y=958, pose='asleep')],
             cam=dict(**{'from': [200, 20, 1.3]}, to=[220, 10, 1.34]),
             insert=dict(screen='lock', wall1='#1f3a2e', wall2='#d98a5a', notes=[dict(ev='n1', icon='check', title=W('Booked', 'Réservé'), sub=sub, color='#23a26b')], **FEAT),
             label=dict(text=W('sent straight to your phone', 'envoyé directement à votre téléphone'), size=48), events=[dict(at=W('straight', 'directement'), do='n1')]),
        dict(at=W('calendar', 'calendrier'), place='room', set=dict(bed, tod='night', sleeper=True, nightPhone='lit'), people=[dict(who='owner', x=250, y=958, pose='asleep')],
             cam=dict(**{'from': [220, 10, 1.34]}, to=[230, 0, 1.38]),
             insert=dict(screen='calendar', day=W('Friday', 'vendredi'), entry=W('fresh set', 'nouvelle pose'), sub=sub, accent=acc, **FEAT),
             label=dict(text=W('and your calendar', 'et à votre calendrier')), events=[dict(at=W('calendar', 'calendrier'), do='add')]),
        dict(at='busier.ca', place='backdrop', in_=dict(type='dissolve', dur=0.45), set=dict(tod='night', horizon=1480, moonX=820, moonY=360, seed=14, tint='#a0507a'),
             cam=dict(**{'from': [0, 0, 1.0]}, to=[30, -20, 1.06], shake=1), card=dict(type='lockup'))]})
    for b in beats:
        for s in b['shots']:
            if 'insert' in s: s['insert'].pop('finger_', None)
    plan = dict(accent=acc, handheld=2, cast=cast,
                clock=[dict(from0=True, text=W('11:36', '23:36'), icon='moon'), dict(at=W('b1:opens', 'b1:ouvre'), hide=True)],
                lesson=dict(breakBefore=[W('is', 'cest')]), beats=fix(beats))
    save('ah-nails-chipped' + ('-fr' if fr else ''), plan, dict(mood='warm', hi='FFB3D1', captions=True, chunks=3))

# ---------------------------------------------------------------- cleaner: Jason's move-out text (AI chat on the website)
def cleaner(fr):
    W = (lambda en, f: f if fr else en)
    CO = W('Cleaning', 'Ménage'); acc = '#2f9270'
    cast = {'jason': {'seed': 71, 'hair': 'curly', 'skin': 4, 'hairCol': 0, 'top': '#d9624a', 'bottom': '#2a3150', 'shoe': '#efe9de'},
            'owner': {'seed': 82, 'hair': 'bob', 'skin': 2, 'hairCol': 4, 'top': '#3f8a96', 'bottom': '#3d2e29'}}
    bx = [[150, 1330, 1.5, 1.03], [330, 1350, 1.1, 1.04], [210, 1150, 1.1, 1.02], [900, 1320, 1.6, 1.03], [960, 1130, 1.0, 1.02]]
    apt = lambda **k: dict(variant='hall', tod='night', boxes=bx, dust=True, runner='#2f9270', carpet='#d9cdb8', **k)
    kit = lambda **k: dict(variant='kitchen', tod='night', dishes=True, dust=True, doors='closed', foreground=False, **k)
    jason = lambda pose='phone': [dict(who='jason', x=560, y=1300, pose=pose)]
    H = dict(hand='jason')
    q = W('can you do a move out clean on Thursday?', 'pouvez-vous faire un ménage de départ jeudi?')
    yes = W('Yes.', 'Oui.'); slot = W('Thursday at nine is open.', "Jeudi à neuf heures, c'est libre.")
    chatS = dict(screen='chat', title=CO, accent=acc, icon='chat', **H)
    msgs = lambda: [dict(ev='m1', who='me', text=q), dict(ev='m2', typingEv='typing', who='them', text=yes),
                    dict(ev='card', kind='slots', day=W('Thursday', 'Jeudi'), pick=W('nine', 'neuf'), pickEv='pick', tapEv='tap', bookedEv='booked', tapFinger=True)]
    shops = lambda **k: [dict(id='c0', x=-260, w=520, sign=CO, trade='cleaner', awning='#5a7ad0', facade='#6a5a7a', doorSign=W('Closed', 'Fermé'), lit=0, upstairs=[0, 1]),
                         {**dict(id='c1', x=300, w=560, sign=CO, trade='cleaner', awning=acc, facade='#5a6a5a', doorSign=W('Closed', 'Fermé'), lit=0, upstairs=[1, 0]), **k}]
    street = lambda **k: dict(tod='night', snow=True, lamps=[60, 1150], moonX=780, shops=shops(**k))
    bed = dict(variant='bedroom', wall=['#2a2a3e', '#c9a0a0', '#efe0da'], blanket='#2f9270')
    beats = [
      {'shots': [
        dict(place='room', set=apt(), people=jason('phone'), cam=dict(**{'from': [-20, 20, 1.3]}, to=[0, 10, 1.38], ease='sine')),
        dict(at=W('inspection', "L'inspection"), place='room', set=apt(), people=jason('phone'), cam=dict(**{'from': [60, -40, 1.5]}, to=[70, -50, 1.56]),
             insert=dict(screen='lock', wall1='#2a3a4a', wall2='#8fc1b5', notes=[dict(ev='n1', icon='chat', title=W('landlord', 'propriétaire'), sub=W('Friday at noon', 'vendredi midi'), color=acc)], **H),
             events=[dict(at=W('Friday', 'vendredi'), do='n1')])]},
      {'shots': [
        dict(place='room', in_=dict(type='dissolve', dur=0.3), set=apt(), people=jason('stand'), cam=dict(**{'from': [-200, 200, 1.4]}, to=[300, 200, 1.4], ease='inOut')),
        dict(at=W('dishes', 'vaisselle'), place='room', in_=dict(type='pan', dir=1, dur=0.5, wiper='wall'), set=kit(), cam=dict(**{'from': [260, 0, 1.6]}, to=[280, 10, 1.66])),
        dict(at=W('needs', 'faut'), place='room', in_=dict(type='dissolve', dur=0.3), set=kit(), people=[dict(who='jason', x=330, y=1340, pose='phone')], cam=dict(**{'from': [-80, 40, 1.3]}, to=[-60, 30, 1.36]))]},
      {'shots': [
        dict(place='street', in_=dict(type='pan', dir=1, dur=0.6, wiper='post'), set=street(), cam=dict(**{'from': [20, 0, 1.14]}, to=[40, 10, 1.2])),
        dict(at=W('But', 'Mais'), place='room', in_=dict(type='dissolve', dur=0.3), set=apt(), people=jason(), cam=dict(**{'from': [60, -50, 1.5]}, to=[70, -60, 1.56]),
             insert=dict(screen='website', title=CO, cta=W('Book', 'Réserver'), accent=acc, chatLabel=W('Chat', 'Clavardage'), **H), events=[dict(at=W('chat', 'clavardage'), do='chat')])]},
      {'shots': [
        dict(place='room', set=apt(), people=jason('typing'), cam=dict(**{'from': [70, -60, 1.56]}, to=[80, -60, 1.6]),
             insert=dict(chatS, draft=dict(ev='draft', send='m1', text=q), msgs=msgs()),
             events=[dict(at=W('types', 'écrit'), do='draft'), dict(at=W('Thursday^end', 'jeudi^end'), do='m1'), dict(at=W('answer', 'réponse'), do='typing'), dict(at=W('Yes', 'Oui'), do='m2')])]},
      {'shots': [
        dict(place='room', set=apt(), people=jason(), cam=dict(**{'from': [80, -60, 1.6]}, to=[90, -60, 1.64]),
             insert=dict(chatS, msgs=[dict(m, ev=None) if m['ev'] in ('m1', 'm2') else m for m in msgs()]),
             events=[dict(at=W('Thursday', 'Jeudi'), do='card'), dict(at=W('nine', 'neuf'), do='pick'), dict(at=W('takes', 'prend'), do='tap'), dict(at=W('Booked', 'Réservé'), do='booked')])]},
      {'shots': [
        dict(place='room', in_=dict(type='tilt', dir=1, dur=0.7, wiperColor='#14141e'), set=dict(bed, tod='night', sleeper=True), people=[dict(who='owner', x=250, y=958, pose='asleep')],
             cam=dict(**{'from': [-160, 70, 1.5]}, to=[-140, 60, 1.56], ease='sine')),
        dict(at=W('morning', 'matin'), place='room', in_=dict(type='dissolve', dur=0.5), set=dict(bed, tod=0.3), todKeys=[dict(at=W('morning', 'matin'), tod='morning', dur=1.4)],
             people=[dict(who='owner', x=330, y=1290, pose='sit')], cam=dict(**{'from': [60, 20, 1.18]}, to=[40, 0, 1.24]), events=[dict(at=W('morning', 'matin'), do='notify')]),
        dict(at=W('booking', 'rendez-vous'), place='room', set=dict(bed, tod='morning'), people=[dict(who='owner', x=330, y=1290, pose='sit')], cam=dict(**{'from': [40, 0, 1.24]}, to=[30, -10, 1.3]),
             insert=dict(screen='lock', hand='owner', notes=[dict(ev='n1', icon='check', title=W('Booked', 'Réservé'), sub=W('Thursday at nine', 'Jeudi à neuf heures'), color='#23a26b')]),
             events=[dict(at=W('booking', 'rendez-vous'), do='n1')]),
        dict(at=W('saved', 'enregistré'), place='room', set=dict(bed, tod='morning'), people=[dict(who='owner', x=330, y=1290, pose='sit')], cam=dict(**{'from': [30, -10, 1.3]}, to=[20, -20, 1.34]),
             insert=dict(screen='customers', hand='owner', title='Jason', accent=acc, rows=[dict(icon='user', ev='r1', isNew=True)], old=3),
             events=[dict(at=W('new', 'nouveau'), do='r1')])]},
      {'shots': [
        dict(place='street', in_=dict(type='dissolve', dur=0.5), set=dict(street(), tod='dawn'), cam=dict(**{'from': [0, -190, 0.92]}, to=[10, -200, 0.95]),
             card=dict(type='lesson', key=[W('gone', 'parties')]))]},
    ]
    lit = lambda: street(lit=1, doorSign='', upstairs=[1, 1])
    cs = lambda **k: dict(chatS, hand=False, msgs=[dict(who='me', text=q), dict(ev='m2', typingEv='typing', who='them', text=yes)], **{kk: v for kk, v in FEAT.items() if kk != 'hand'}, **k)
    beats.append({'shots': [
        dict(place='street', in_=dict(type='dissolve', dur=0.4), set=street(), cam=dict(**{'from': [0, 40, 1.0]}, to=[40, 80, 1.12])),
        dict(at='Busier', place='street', in_=dict(type='dissolve', dur=0.3), set=street(upstairs=[1, 1]), cam=dict(**{'from': [80, 80, 1.5]}, to=[90, 70, 1.56]),
             label=dict(at=W('system', 'système'), text=W('one system', 'un seul système')), events=[dict(at='Busier', do='c1:lit', lead=-4)]),
        dict(at=W('AI', 'clavardage'), place='street', set=lit(), cam=dict(**{'from': [100, 320, 1.9]}, to=[110, 320, 1.94]), insert=cs(),
             label=dict(text=W('an AI chat on your website', 'un clavardage IA sur votre site'), size=50)),
        dict(at=W('answers#2', 'répond#2'), place='street', set=lit(), cam=dict(**{'from': [110, 320, 1.94]}, to=[120, 320, 1.98]), insert=cs(),
             label=dict(text=W('answers questions', 'répond aux questions')), events=[dict(at=W('answers#2', 'répond#2'), do='typing'), dict(at=W('questions', 'questions'), do='m2')]),
        dict(at=W('takes', 'prend'), place='street', set=lit(), cam=dict(**{'from': [120, 320, 1.98]}, to=[130, 320, 2.0]),
             insert=dict(screen='booking', title=CO, day=W('Thursday', 'Jeudi'), pick=W('nine', 'neuf'), accent=acc, icon='chat', finger=False, **FEAT),
             label=dict(text=W('takes bookings', 'prend les rendez-vous')), events=[dict(at=W('takes', 'prend'), do='pick'), dict(at=W('bookings', 'rendez-vous'), do='booked')]),
        dict(at=W('day', 'jour'), place='street', set=lit(), todKeys=[dict(at=W('day', 'jour'), tod='day', dur=0.45), dict(at=W('night', 'nuit'), tod='night', dur=0.6)],
             cam=dict(**{'from': [130, 320, 2.0]}, to=[130, 300, 1.92]), insert=cs(), label=dict(text=W('day and night', 'jour et nuit'))),
        dict(at=W('every', 'chaque'), place='room', in_=dict(type='dissolve', dur=0.35), set=dict(bed, tod='night', sleeper=True), people=[dict(who='owner', x=250, y=958, pose='asleep')],
             cam=dict(**{'from': [200, 20, 1.3]}, to=[210, 10, 1.32]),
             insert=dict(screen='customers', title=W('customer', 'client'), accent=acc, rows=[dict(icon='user', ev='r1', isNew=True), dict(icon='user', ev='r2', isNew=True)], old=2, **FEAT),
             label=dict(text=W('every customer saved', 'chaque client enregistré')), events=[dict(at=W('every', 'chaque'), do='r1'), dict(at=W('saved', 'enregistré'), do='r2')]),
        dict(at=W('every#2', 'chaque#2'), place='room', set=dict(bed, tod='night', sleeper=True, nightPhone='lit'), people=[dict(who='owner', x=250, y=958, pose='asleep')],
             cam=dict(**{'from': [210, 10, 1.32]}, to=[220, 0, 1.36]),
             insert=dict(screen='lock', wall1='#2a2a3e', wall2='#2f9270', notes=[dict(ev='n1', icon='check', title=W('Booked', 'Réservé'), sub=W('Thursday at nine', 'Jeudi à neuf heures'), color='#23a26b'), dict(ev='n2', icon='check', title=W('Booked', 'Réservé'), color='#23a26b')], **FEAT),
             label=dict(text=W('sent straight to your phone', 'envoyé directement à votre téléphone'), size=48), events=[dict(at=W('booking', 'rendez-vous#2'), do='n1'), dict(at=W('straight', 'directement'), do='n2')]),
        dict(at='busier.ca', place='backdrop', in_=dict(type='dissolve', dur=0.45), set=dict(tod='night', horizon=1460, moonX=820, moonY=380, seed=21, tint='#2f7060'),
             cam=dict(**{'from': [0, 0, 1.0]}, to=[30, -20, 1.06], shake=1), card=dict(type='lockup'))]})
    plan = dict(accent=acc, handheld=4, cast=cast,
                clock=[dict(from0=True, text=W('11:58', '23:58'), icon='moon'), dict(at=W('b1:beat', 'b1:beat'), hide=True)],
                lesson=dict(breakBefore=[W('By', 'matin')]), beats=fix(beats))
    save('ah-cleaner-move-out' + ('-fr' if fr else ''), plan, dict(mood='bright', hi='9EE6C8', captions=True, chunks=3))

if __name__ == '__main__':
    for fr in (False, True): plumber(fr); nails(fr); cleaner(fr)
    print('plans written')
