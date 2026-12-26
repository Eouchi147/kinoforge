"""drafts.py <film> ... : the text under a finished film, written from its script (its three caption lines, its sources, its tags) into drafts/<film>.txt. It goes to captions/ with a day when Sam has marked the film Good.
Needs the plan of the finished film (new.json of the finishing step: length, background, recitation). A text already in drafts/ or captions/ is left alone."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../noor-films/scripts/'; N = json.load(open(os.environ.get('PLAN', '/home/user/build/finish/work/new.json')))
MORE = {  # films written before the scripts carried their own caption: youtube title, three lines, tags
    'story-fire': ('Abraham and the fire that did not burn', ['They built a fire for a young man who asked one question too many. And they threw him into it.', "Fire has one job. It has always burned. Until the One who made it spoke to it.\n\nThe story of Abraham, peace be upon him, as the Qur'an tells it.", 'Is everyone around you sure, and you are standing alone? Send this to someone who knows that feeling.'], 'Islam Quran Abraham Ibrahim Stories'),
    'story-joseph': ('Joseph: one shirt, three times', ['One shirt tells the whole story of Joseph. The first time, it is covered in blood.', 'The second time, it is torn from the back. Watch what it does the third time.', 'Is there someone you could say it to: no blame on you today?'], 'Islam Quran Joseph Yusuf Forgiveness'),
    'story-makkah': ('The day the Prophet ﷺ could have taken revenge', ['For twenty years they starved, hurt and hunted his people. Now he is back, with ten thousand men.', 'Everyone in Makkah knows what a conqueror does. They are standing in front of him, waiting.', 'What would you have said to them?'], 'Islam Seerah Makkah Mercy History'),
    'story-rock': ('Three men, one rock, no way out', ['A rock shuts the door of the cave. Dark. The rain washed away their footprints. Nobody will come.', 'One of them says: ask God by the best thing you ever did.', 'What would you say, if you were the fourth one in the cave?'], 'Islam Hadith Dua Sincerity Stories'),
    'story-thawr': ('He looked up, and saw their feet', ['A hundred camels for him, dead or alive. The hunters are standing on top of the cave.', 'If one of them looks down, it is over. And the Prophet ﷺ says the calmest words his friend ever heard.', 'Send this to someone who is afraid tonight.'], 'Islam Seerah Hijrah Trust Friendship'),
    'days-3': ('When trust is lost: a sign of the Last Hour', ['A man walked in and asked: when is the last hour? He got an answer. It was not a date.', 'No fire in the sky. No earthquake. Something much quieter, and it can happen in your own house.', 'Who is the one person you would trust with everything?'], 'Islam LastDays Trust Hadith EndTimes'),
    'days-4': ('Why does time go so fast? A sign of the Last Hour', ['Where did this year go? Everybody says it, every year.', 'The Prophet ﷺ spoke about it: a year like a month, a month like a week, a week like a day.', 'Call the oldest person you know today. What will you ask them?'], 'Islam LastDays Time Hadith EndTimes'),
    'lantern-branch': ('The man who moved one branch | A story for kids', ['There was a branch on the road, full of sharp thorns. He could step over it. Everybody else did.', 'A small story from the words of the Prophet ﷺ, made of felt and wood, for small children and the people who read to them.', 'Tomorrow, find one thing on the ground that could hurt someone. Who will find it first?'], 'KidsStories IslamForKids MuslimFamily Kindness Bedtime')}
MORE |= {k: (v['youtube'], v['lines'], v['tags']) for k, v in json.load(open(H + '/older.json')).items()}  # and the other early ones
WHO = {'husary': 'Mahmoud Khalil al-Husary', 'abdulbasitmurattal': 'Abdul Basit Abdus Samad'}
def write(f):
    out = f'{H}/drafts/{f}.txt'
    if os.path.exists(out) or os.path.exists(f'{H}/captions/{f}.txt'): return print('kept', f)
    d = json.load(open(f'{S}{f}.json')); b = f.split('-', 1)[1]; n = N[f if f in N else b if b in N else 'n-' + b]; yt, c, tags = MORE.get(f) or (d['title'], d['caption'], ' '.join(d['tags']))
    c = [x.strip() for x in c]; m = re.match(r'(.*?)\s*More at noorcodex\.com$', c[-1]); src = ''
    if m: src = m[1].strip(); c = c[:-1]
    W = f"What does {f.split('-', 1)[1]} mean?"  # a film in Arabic: its first words come in Arabic and in English
    if d.get('lang') == 'ar' and f not in MORE: yt = f"{d['title']} {W}"; c[0] = ' '.join(re.sub('[\u064b-\u0652]', '', x[0]) for x in d['beats'][0]) + '\n\n' + c[0]
    elif len(yt) < 34: yt += {'One Line': ' | One line from the Prophet ﷺ', 'Show Me How': ' | Step by step', 'The Thread': ' | Women who built Islam'}.get(d['series'], '')
    ar = d['title'] if d.get('lang') == 'ar' else ' '.join(x[1] for x in d['beats'][0]) if d['series'] == 'One Line' else ''; bed = 'Background voices: VocalSet (CC BY 4.0)' if n['bed'] == 'voices' else ''
    short = '\n\n'.join(c + ['More at noorcodex.com']); text = '\n\n'.join(x for x in [c[0], '\n\n'.join(c[1:-1]), c[-1], ar, src, 'More at noorcodex.com', bed] if x); y = 'Sources\n' + '\n'.join(d['sources']) + ('\n\nVocalSet: Wilkins, Seetharaman, Wahl and Pardo, zenodo.org/record/1193957, changed for this film.' if bed else '')
    rec = {WHO.get(r[0].split('-')[0], 'Ali al-Hudhaify') for r in n['rec']}; ser = {'كلمة': 'Kalima, in Arabic'}.get(d['series'], d['series'])
    s = f"series: {ser}\ntitle: {d['title'] if d.get('lang') != 'ar' else W}\nyoutube: {yt}\napproved: no\nday: 2027-04-01\nseconds: {n['total']}\n" + (f"reciter: {' and '.join(sorted(rec))}\n" if rec else '') + f"tags: {tags}\n[short]\n{short}\n[text]\n{text}\n[youtube]\n{y}\n"
    assert len(yt) < 90 and len(short) < 380 and not re.search('[\u2013\u2014]|\\.\\.\\.|\u2026', s), (f, len(yt), len(short)); open(out, 'w').write(s); print('wrote', f, len(yt), len(short), len(text))
for f in sys.argv[1:]: write(f)
