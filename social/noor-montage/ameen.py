"""You Asked: what does Ameen mean? Three doors, the answer, the knocker, a whole mosque saying one word, the night sky above its roof (only stars), the list of names, the secret.   python3 ameen.py sheet out.jpg | out.mp4"""
from paperprops import *
begin('ameen'); say = lambda s, z, c='WHITE', sd=-1: says(s, z, c, sd)
# 1. three doors, one small word
scene('#D9B98A'); D = [door(.62), door(.62, '#3E6E93'), door(.62, '#5C7434')]
for i, w in enumerate(('jews', 'christians', 'muslims')): P(D[i], 210 + 330 * i, 1130, w, d=.02 + .02 * i)
head('Jews say it.', 'Christians say it.', 'Muslims say it.', size=(110, 110, 124), cols=('WHITE', 'GOLD', 'CLAY'))
for i in range(3): P(art(150, 130, ('M20 30Q60 65 20 100M60 14Q120 65 60 116M100 0Q176 65 100 130', '#FBF8F0', 13), lip=3), 210 + 330 * i, 1440, f'small+{.12 * i:.2f}', r=90, d=.06, mv=bob(9, 3, i))
head('One small word', 'after a prayer.', size=(140, 130)); head('never|What does it', 'means|mean?', size=(140, 230), cols=('WHITE', 'CLAY'))
# 2. the answer
scene('CLAY'); P(palm(True), 330, 1330, None, -5, .92, d=.02, lift=2.6, mv=bob(6, 1.4)); P(palm(False), 750, 1330, None, 5, .92, d=.02, lift=2.6, mv=bob(6, 1.4, 1)); head('Short answer:', size=(130,), cols=('WHITE', 'GOLD')); P(say('God,\nplease answer.', 150, 'GOLD'), 540, 700, 'god', d=.10, lift=3)
# 3. the knock on the door
scene('OLIVE'); P(door(1.45), 540, 1130, lift=2.4); tk = tm('knock'); P(knocker(.95), 540, 1120, d=.05, mv=lambda q: (0, 0, 0, 1 + (.10 * math.sin(math.pi * min(1, max(0, (q - tk + .5) / .5))) + .08 * math.sin(math.pi * min(1, max(0, (q - tk - .25) / .4)))))); head('you|You have asked.', size=(150,)); head('Now you knock', 'door|on the door.', size=(140, 170))
[draw([(540 + a * 190, 1120 + b * 170), (540 + a * 260, 1120 + b * 232)], 'knock', .2, 'GOLD', 13) for a, b in ((-1, -.7), (1, -.7), (-1.15, .1), (1.15, .1), (-1, .9), (1, .9))]
# 4. one room, one word
scene(); heaven('#2B3348', '#55618A'); P(torn(1090, 560, hx('#C98F5E'), .9, 9), 540, 1500, d=-.04)
for i in range(6): P(group(230, 190, (shoe(112, ['#8A5A34', '#5F4A34', '#A8653A'][i % 3], True), 70, 95), (shoe(112, ['#8A5A34', '#5F4A34', '#A8653A'][i % 3], False), 150, 95)), 130 + 164 * i, 1560, d=.0, lift=1)
win = P(candlewindow(420, 430, '#F7D27A'), 540, 1330, d=-.02); head('stand|Stand at the back', 'mosque|of a mosque.', size=(120, 150)); one = P(say('Guide us along\nthe straight path.', 92, 'WHITE'), 540, 700, 'guide', d=.08); head('one|One voice', 'everybody|for everybody.', size=(140, 150), cols=('GOLD', 'CLAY')); gone('then', one); head('short|Silence.', size=(170,), cols=('WHITE', 'CLAY'))
drophead('whole-.15'); q = np.random.default_rng(6); spots = [(250, 420), (780, 330), (520, 610), (200, 800), (850, 700), (560, 260), (330, 1010), (760, 960), (130, 590), (930, 500), (560, 840), (150, 240), (940, 900)]; w0 = tm('says') - f.start[f.k]
for i, (x, y) in enumerate(spots): P(say('Ameen.', int(q.integers(64, 118)) if i > 2 else 128, ('WHITE', 'GOLD', 'CLAY', 'WHITE', 'TEAL')[i % 5], (-1) ** i), x, y, w0 + (.13 * i if i < 3 else .5 + .28 * i), d=.05 + .01 * (i % 4), mv=bob(6, 1.6, i), until='with+.1')
head('with|With one word,', "joins|everybody joins", "imam's|the imam's prayer.", size=(120, 120, 118), cols=('WHITE', 'GOLD', 'CLAY'))
# 5. above the roof
scene(); heaven('#1F2A44', '#3C4A72'); stars(34, 420, 1100, 9); P(art(900, 330, ('M0 330L0 190L900 190L900 330Z', '#C98F5E'), ('M250 190Q250 20 450 6Q650 20 650 190Z', '#6E9C97'), ('M450 8L450 -30', GOLD, 10)), 540, 1480, d=-.02); up = P(say('Ameen.', 130, 'WHITE'), 540, 1130, 'moment', d=.06, mv=go('meets-.6', 1.1, -210, -300)); dn = P(plain('Ameen.', 130, 'GOLD'), 540, 640, 'angels', d=.08, mv=go('meets-.6', 1.1, 250, 270))
head('angels|The angels', 'sky|in the sky', size=(150, 150), cols=('WHITE', 'CLAY')); head('same|At the same', 'moment|moment as you.', size=(140, 130)); pbuh(890, 640, 'prophet', .7)
head('your|Your past sins', 'forgiven|are forgiven.', size=(120, 170), cols=('GOLD', 'CLAY')); note('Sahih al-Bukhari 6402', 800, 1600, 'if')
# 6. one name on a list
scene('#7A5230'); P(torn(1090, 420, hx('#A8743E'), .8, 8), 540, 1500, d=-.04); P(big(cup(), .9), 850, 1210, d=.0); P(tint(phone(.5, False), '#2B2D26', .1), 800, 1500, r=78, d=.03); names = ['Yusuf', 'Sara', 'Adam', 'Layla', 'Omar']; L_ = torn(480, 720, WHITE, .8, 9); [glue(L_, (lambda m: np.dstack([np.zeros((*m.shape, 3), np.float32) + np.array(INK, np.float32), m]).astype(np.float32))(ink_text(s, FT(78, 600))), 250, 130 + 126 * i) for i, s in enumerate(names)]; P(L_, 340, 1120, r=-4, d=.03, lift=2.6); ring(345, 1105, 150, 62, 'friend', .6)
head("When you", 'alone|are alone', size=(120, 190)); head('pray|Pray for a friend.', 'never|Never tell him.', size=(120, 140), cols=('WHITE', 'CLAY')); head('An angel says:', 'ameen|Ameen.', 'same|And the same for you.', size=(110, 170, 104), cols=('WHITE', 'GOLD', 'CLAY'))
# 7. keep the secret
scene('NIGHT'); P(torn(1090, 420, hx('#7A5230'), .8, 8), 540, 1500, d=-.04); P(bedlamp(1.2), 540, 1080, d=.02, lift=2.6); P(torn(210, 130, WHITE, .6, 6), 540, 1490, 'keep', d=.05, lift=1.2); P(torn(210, 66, hx('#EDE6D4'), .4, 5), 540, 1460, 'keep+.3', d=.055, lift=.8); head('Choose one', 'name|name tonight.', size=(130, 170)); head('And keep', 'the secret.', size=(140, 190), cols=('GOLD', 'CLAY'))
finish()
