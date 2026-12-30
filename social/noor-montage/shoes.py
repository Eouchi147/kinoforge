"""You Asked: why take your shoes off? The mosque of mud and one question, the door today, the mosque of mud and palm branches, the question, the sole, the street, the valley (Qur'an 20:12, recited), the door again.   python3 shoes.py sheet out.jpg | out.mp4"""
from paperprops import *
begin('shoes', verse={6: dict(part='aaqib-020012', a=0.2, b=12.6, t=[0, 3.65, 5.96], ar=['إِنِّىٓ أَنَا۠ رَبُّكَ', 'فَٱخْلَعْ نَعْلَيْكَ ۖ', 'إِنَّكَ بِٱلْوَادِ ٱلْمُقَدَّسِ طُوًۭى'], en=['Indeed, I am your Lord, so remove', 'your sandals. Indeed, you are in', 'the sacred valley of Tuwa.'], ref="Qur'an 20:12")})
pr = lambda k=1., c='#8A5A34': group(300 * k, 230 * k, (shoe(150 * k, c, True), 92 * k, 115 * k), (shoe(150 * k, c, False), 200 * k, 115 * k))
# 1. everybody's sandals move
scene('DUNE'); P(torn(1010, 1060, SAND, 1., 10), 540, 1090, d=-.05); cs = ['#8A5A34', '#6E4326', '#A8653A', '#5F4A34']; [P(palmtree(k), x, y, d=-.03, mv=sway(1.2, 1.1, x)) for k, x, y in ((.8, 140, 930), (.7, 960, 960))]; P(mudmosque(False, 1.05), 550, 1010, d=-.02, lift=2); P(mudmosque(True, 1.0), 550, 870, d=-.019, lift=2)
S1 = [P(strip('shoes off', z, c, INK, (24, 14), .4), x, y, w, d=.05 + .004 * i, lift=2, r=r) for i, (z, c, x, y, w, r) in enumerate(((120, GOLD, 540, 1240, 'shoes', -2), (92, WHITE, 270, 1390, 'everyone', 3), (92, WHITE, 770, 1385, 'everyone+.2', -3), (92, WHITE, 330, 1510, 'everyone+.4', -2), (92, WHITE, 760, 1505, 'everyone+.6', 2)))]; P(cards('?', 330, 'CLAY', 340, 400), 540, 1330, 'nobody', d=.09, lift=3, r=4)
pbuh(540, 650, 'prophet', .54); head('0|During the prayer,', 'took|the Prophet took off', 'shoes|his shoes.', y=180, size=(104, 120, 130)); head('Everyone', 'did the same.', y=200); head('Nobody', 'knew why.', y=200, cols=('GOLD', 'CLAY'))
# 2. the door today
scene('TEAL'); P(door(1.02), 540, 900, lift=2.4)
heap = [(sneaker('#C4552D'), 190, 1430, -6), (sneaker('#3E6E93'), 850, 1440, 8), (flip(sneaker('#EDAD33', .62)), 420, 1480, 4), (sneaker('#2B2D26', .9), 640, 1500, -3), (flip(sneaker('#7BA557', .55)), 270, 1330, 12), (sneaker('#C97B63', .6), 800, 1320, -10), (pr(.8), 960, 1330, 20)]
for i, (p, x, y, r) in enumerate(heap): P(p, x, y, .15 * i + .2, r, .92)
head('Why do Muslims', 'take|take their', 'shoes off?', size=(104, 104, 170)); head('Short answer:', 'our faces', 'floor|on that floor', size=(96, 170, 130), cols=('WHITE', 'GOLD', 'CLAY'))
# 3. the Prophet's mosque: earth, and a roof of palm
scene('OLIVE'); P(torn(1040, 420, SAND, 1., 9), 540, 1450, d=-.05); P(palmtree(.8), 150, 1010, d=-.04, mv=sway(1.2)); P(mudmosque(False, 1.12), 560, 1170); P(mudmosque(True, 1.08), 560, 950, d=.06, mv=go('only-.3', .9, 60, -230, -7))
P(torn(560, 150, hx('#B98A54'), .8, 7), 560, 1440, 'earth', d=.06); a = head('here|Many Muslims', 'do not know', 'know|this:', size=(120, 150, 110)); head('mosque|Only', 'earth|earth.', size=(150, 220), cols=('WHITE', 'CLAY'))
head('sometimes|Sometimes he prayed', 'in his sandals.', size=(96, 140)); pbuh(890, 650, "prophet's")
# 4. he asks
scene('CLAY'); P(torn(1010, 700, SAND, 1., 10), 540, 1330, d=-.05)
[P(palmtree(k), x, y, d=-.03, mv=sway(1.2, 1.1, x)) for k, x, y in ((.8, 170, 1160), (.7, 930, 1190))]; P(mudmosque(False, .98), 550, 1300, d=.0, lift=2); P(mudmosque(True, .94), 550, 1170, d=.001, lift=2)
head('that|The Prophet asked:', size=(110,)); b = P(plain('Why did you take\noff your shoes?', 104), 540, 650, 'why'); gone('they', b); P(plain('Because we saw\nyou do it.', 124, 'GOLD'), 540, 660, 'because')
# 5. look under your shoe
scene('SKYB'); mud_ = P(tint(splat(190, 4), '#6E4A2E', .92), 560, 980, 'dirt-.4', d=.015, lift=.6, until='look-.1'); s1 = P(sole(1.12, smear=True), 540, 1080, 'look-.2', d=.02); s2 = P(sole(1.12), 540, 1080, d=.02, t='wipe+.45', how='', z=600); P(lens(1.05), 640, 960, 'dirt', d=.09, mv=go('wipe-.2', .7, 700, 500), lift=3)
P(art(430, 260, ('M20 60Q120 10 220 40Q330 10 410 70Q430 150 390 230Q280 260 190 236Q80 260 24 210Q0 130 20 60Z', '#F7F2E6'), ('M60 90Q150 70 210 100M120 180Q220 150 340 190', '#C9D8D6', 9)), 250, 860, 'wipe', d=.1, mv=both(come('wipe', .8, 0, 0, 0), lambda q, a=tm('wipe'): (330 * min(1, max(0, (q - a) / .9)) + 50 * math.sin((q - a) * 12) * (0 < q - a < .9), 60 * math.sin((q - a) * 9) * (0 < q - a < .9), 0, 1)), until='pray')
head('angel|The angel had come:', 'dirt|dirt on his.', size=(120, 150)); pbuh(920, 640, 'prophet', .62, until='look-.3'); head('look|Look under', 'your shoes.', cols=('GOLD', 'CLAY')); head('wipe|Wipe it off', 'pray|and pray in them.', size=(150, 130)); note('Sunan Abi Dawud 650', 820, 1560, 'then')
# 6. the street, and the carpet
scene('NIGHT'); so = P(sole(1.0), 400, 1060, r=-8); st = P(art(560, 420, ('r 0 0 560 420', '#5A6670'), ('M0 300L560 250L560 420L0 420Z', '#3F474D'), ('M70 344l90 -9M240 326l90 -9M410 310l90 -9', '#F1E6CF', 12), ('r 40 90 90 200', '#8A5A4A'), ('r 150 40 110 240', '#A8653A'), ('r 290 110 100 160', '#6E9C97'), ('r 410 60 110 200', '#C98F5E'), *[(f'M{x} {y}l-10 34', '#B9D6DA', 5) for x, y in ((60, 40), (200, 20), (330, 60), (480, 24), (120, 190), (290, 220), (520, 170), (400, 280), (40, 260))]), 400, 1040, r=-8, d=.05, mv=go('street', .9, 330, 120, 26))
ex = head('shoe|Never', 'the shoe.', cols=('WHITE', 'GOLD')); head('street|The street', 'on it.', cols=('GOLD', 'CLAY')); gone('today', so, st)
for j in range(3):
    for i in range(4): P(big(mat(), .98), 165 + 250 * i, 760 + 300 * j, f'carpet+{.05 * (i + 4 * j):.2f}', d=0, lift=.8)
head('today|Today: a carpet', size=(130,)); head('hundreds|Hundreds of foreheads', 'touch|touch that spot.', size=(98, 124)); ring(415, 1040, 100, 130, 'spot')
# 7. the holy valley
scene(); heaven('#2B3348', '#C98A5A'); stars(20, 130, 520); hills(1160, ('#7A5A48', '#6B4C40'), 300, 5); ground('#8E6A4C', 1190); [P(rock(w_, c, i), x, y, d=.0, lift=1.8) for i, (w_, c, x, y) in enumerate(((190, '#8A7C68', 160, 1330), (130, '#A89A86', 330, 1420), (230, '#7C6E5C', 900, 1390), (120, '#A89A86', 720, 1500)))]
head('god|God said to Moses:', size=(120,)); head('take|Take off', 'your sandals.'); head('holy|You are in', 'valley-.4|the holy valley.', size=(120, 140), cols=('WHITE', 'OLIVE')); page()
# 8. leave the street at the door
scene('#C98A5E'); P(door(1.08), 540, 960, lift=2.4)
for i, (p, x, y, r) in enumerate(heap[:5]): P(p, x, y + 60, None, r, .9)
P(case(.8), 270, 1310, 'whatever', d=.09); P(phone(.52), 800, 1290, 'following', 10, d=.09, mv=tremble('following+.4', 1.2, 4)); head('Leave the street', 'at the door,', size=(122, 170)); head('and|and whatever', 'was following you.', size=(130, 124), cols=('GOLD', 'CLAY'))
finish()
