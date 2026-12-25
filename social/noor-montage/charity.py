"""You Asked: why give away 2.5 percent? Forty coins, the share, what is not counted, three addresses, the gap, the sheep that was given away (a butcher's drawing), the lit houses, the coin that stays.   python3 charity.py sheet out.jpg | out.mp4"""
from paperprops import *
begin('charity'); cn = coin(46); OLD = tint(coin(46), '#8E9490', .72)
grid = lambda skip=None: [(540 + 108 * (i % 8) - 378, 760 + 150 * (i // 8)) for i in range(40)]
# 1. one in forty
scene('NIGHT'); G = grid(); [P(cn, x, y, d=0, lift=1) for i, (x, y) in enumerate(G) if i != 28]; P(cn, *G[28], None, d=.03, lift=1.4, mv=both(go('not', .8, 40, 215, 200, 1.7), lambda q: (0, 0, 0, 1))); head('One coin in', 'forty|every 40', 'not|is not yours.', size=(120, 150, 130)); head('two|2.5%', size=(240,), cols=('GOLD', 'CLAY'))
# 2. a share, a right
scene('CLAY'); P(bowl(), 540, 1330, d=.0, lift=2.4); P(coin(120), 540, 960, 'share', d=.05, lift=2.6, mv=go('right-.5', .7, 0, 210, 160, .8)); head('Short answer:', 'God|God gave the poor', 'share|a share in it.', size=(100, 126, 150)); head("qur'an|The Qur'an's word?", size=(124,), cols=('WHITE', 'GOLD')); head('right|A right.', size=(230,), cols=('GOLD', 'OLIVE')); note("Qur'an 51:19", 830, 1540, 'word')
# 3. what is counted
scene('SKYB'); h_ = P(hut(1.05), 300, 1010, 'home-.3', d=.02); tx = P(big(taxi(), .8), 330, 1380, 'home', d=.04); di = P(group(420, 420, (plate(190), 210, 210), (big(sandwich(), .42), 210, 190)), 780, 1090, 'dinner', d=.04); head('Nobody counts', 'home|your home.', size=(130, 170)); head('nobody~2|Nobody counts', 'dinner|your dinner.', size=(130, 160), cols=('GOLD', 'CLAY')); gone('comes', h_, tx, di)
P(jar(1.3, '#C9D8D6'), 420, 1180, 'money', d=.02, lift=2.6); [P(cn, 420 + (i % 4 - 1.5) * 74 + (i // 4 % 2) * 18, 1390 - 46 * (i // 4), f'saved+{.05 * i:.2f}', d=.024, lift=.6, how='') for i in range(16)]; draw([(190, 1195), (420, 1210), (660, 1196)], 'line', .4, 'CLAY', 14); P(tag('1 year', CLAY), 810, 1130, 'whole', r=5, d=.06, k=1.1); head('money|Only money', 'saved|you saved,', size=(130, 170)); head('above|above a set line,', 'need|not needed', 'whole|for a whole year.', size=(120, 130, 130), cols=('WHITE', 'GOLD', 'CLAY'))
# 4. it has an address
scene('SAND'); P(art(1080, 260, ('M0 150Q300 20 560 130Q820 230 1080 110L1080 180Q820 300 560 200Q300 90 0 220Z', '#8E9490'), lip=4), 540, 1330, d=-.04); P(big(bowl(), .5), 190, 1010, 'poor', d=.03); P(big(group(420, 300, (envelope(330, 220), 210, 150), (strip('DEBT', 80, CLAY, WHITE, (22, 14), .4), 210, 160)), .84), 540, 1060, 'debt', r=-4, d=.04); P(big(suitcase(), .56), 890, 1010, 'traveller', d=.05); P(coin(62), 130, 1330, d=.07, lift=2, mv=lambda q, a=tm('poor-.4'), b=tm('home'): (lambda u: (800 * u, -70 * math.sin(6.3 * u) * .8, 900 * u, 1))(float(np.clip((q - a) / (b - a), 0, 1))))
head('And it has', 'address|an address.', size=(130, 170)); head('The poor.', size=(190,), cols=('WHITE', 'CLAY')); head('The one drowning', 'debt|in debt.', size=(114, 180), cols=('GOLD', 'CLAY')); head('traveller|The traveller', 'cannot|who cannot get home.', size=(130, 108), cols=('WHITE', 'OLIVE'))
# 5. less?
scene('NIGHT'); [P(cn, x, y, d=0, lift=1) for i, (x, y) in enumerate(G) if i != 28]; ring(*G[28], 74, 70, 'less-.4', .5); head('But will I', 'not|not have less?', size=(140, 160), cols=('WHITE', 'CLAY'))
# 6. a sheep, almost all of it given away
scene('#A9C6B4'); line = '#7A4A2A'; MEAT = ['#D98A6A', '#C97B63', '#B8664E', '#D9A080', '#C4745A']
body = [('M0 60Q40 10 110 20L130 170Q60 180 20 150Z', 0, 150, 250), ('M0 14L150 0L160 220L20 200Z', 1, 290, 265), ('M0 0L190 6L186 236L6 222Z', 2, 456, 270), ('M0 6L160 14Q190 120 150 232L0 238Z', 3, 625, 276), ('M10 0L110 0L90 170L30 170Z', 4, 300, 450), ('M10 0L110 0L90 170L30 170Z', 4, 640, 450)]
pc = [P(art(200, 250, (p, MEAT[c])), 160 + x * .95, 720 + y * 1.05, d=.02, lift=2) for p, c, x, y in body]; hd = P(art(170, 150, ('M160 40Q100 0 50 30Q10 60 6 96Q30 120 80 110L160 130Z', '#4A4335'), ('M130 36Q170 0 168 60Z', '#4A4335'), ('c 74 62 8', '#F2E9D6')), 190, 960, d=.02, lift=2)
head('One day,', 'sheep|a sheep.', size=(130, 220)); pbuh(890, 640, "prophet's", .72); gone('almost', hd, pc[0], pc[4], pc[5], mark=False); gone('almost+.6', pc[3], mark=False); gone('given', pc[2]); head('almost|Almost all of it', 'given|was given away.', size=(120, 140), cols=('WHITE', 'CLAY')); head('what|What is left?', size=(160,), cols=('GOLD', 'CLAY')); head('only|Only', 'shoulder|the shoulder.', size=(150, 160), cols=('WHITE', 'CLAY')); ring(436, 1000, 150, 160, 'shoulder', .6); note("Jami at-Tirmidhi 2470", 800, 1540, 'what')
# 7. all of it is left
scene(); heaven('#2B3348', '#55618A'); stars(22, 480, 760, 3); ground('#5F4A34', 1430, 300); H_ = [(190, 1290, .95), (500, 1330, 1.05), (840, 1300, 1.), (330, 1060, .7), (680, 1050, .75)]
for i, (x, y, k) in enumerate(H_): P(hut(k), x, y, d=-.02 + .01 * (i < 3)); P(hut(k, lit_=True), x, y, f'all+{.25 * i:.2f}', how='', d=-.02 + .01 * (i < 3))
head('He said:', 'all|All of it', 'left|is left.', size=(110, 190, 190), cols=('WHITE', 'GOLD', 'CLAY')); head('Except', 'shoulder|the shoulder.', size=(150, 160), cols=('WHITE', 'CLAY'))
# 8. gone, and waiting
scene('TEAL'); P(plate(210), 290, 1080, d=.02); P(hut(1.25, lit_=True), 760, 1060, 'give', d=.04, lift=2.6); head('What you eat', 'gone|is gone.', size=(130, 200)); head('give|What you give', 'waiting|is waiting for you.', size=(130, 120), cols=('GOLD', 'CLAY')); cross(290, 1080, 130, 'gone+.2')
# 9. count again
scene('NIGHT'); [P(OLD, x, y, d=0, lift=1) for i, (x, y) in enumerate(G) if i != 28]; P(cn, *G[28], None, d=.04, lift=2, mv=both(go('never', .8, -(G[28][0] - 540), -(G[28][1] - 1060), 360, 3.2), lambda q: (0, 0, 3 * math.sin(q), 1))); head('Count your coins', 'again|again.', size=(120, 210)); head('one|The one that was', 'never|never yours', size=(116, 170), cols=('WHITE', 'GOLD')); head('one~2|is the one', 'keep|you get to keep.', size=(130, 136), cols=('WHITE', 'CLAY'))
finish()
