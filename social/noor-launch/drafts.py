"""drafts.py <film> ... : the text under a finished film, written from its script (its three caption lines, its sources, its tags) into drafts/<film>.txt. It goes to captions/ with a day when Sam has marked the film Good.
Needs the plan of the finished film (new.json of the finishing step: length, background, recitation). A text already in drafts/ or captions/ is left alone."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../noor-films/scripts/'; N = json.load(open(os.environ.get('PLAN', '/home/user/build/finish/work/new.json')))
MORE = {  # films written before the scripts carried their own caption: youtube title, three lines, tags
    'days-3': ('When trust is lost: a sign of the Last Hour', ['A man walked in and asked: when is the last hour? He got an answer. It was not a date.', 'No fire in the sky. No earthquake. Something much quieter, and it can happen in your own house.', 'Who is the one person you would trust with everything?'], 'Islam LastDays Trust Hadith EndTimes'),
    'days-4': ('Why does time go so fast? A sign of the Last Hour', ['Where did this year go? Everybody says it, every year.', 'The Prophet ﷺ spoke about it: a year like a month, a month like a week, a week like a day.', 'Call the oldest person you know today. What will you ask them?'], 'Islam LastDays Time Hadith EndTimes'),
    'lantern-branch': ('The man who moved one branch | A story for kids', ['There was a branch on the road, full of sharp thorns. He could step over it. Everybody else did.', 'A small story from the words of the Prophet ﷺ, made of felt and wood, for small children and the people who read to them.', 'Tomorrow, find one thing on the ground that could hurt someone. Who will find it first?'], 'KidsStories IslamForKids MuslimFamily Kindness Bedtime')}
MORE |= {k: (v['youtube'], v['lines'], v['tags']) for k, v in json.load(open(H + '/older.json')).items()}  # and the other early ones
WHO = {'ayyub': 'Muhammad Ayyub', 'aaqib': 'Aaqib Azeez', 'husary': 'Mahmoud Khalil al-Husary', 'abdulbasitmurattal': 'Abdul Basit Abdus Samad'}
STORY = {  # who or where a Story film is about: people look for the name, the title says what happens
    'ark': 'The son of Noah', 'archers': 'The battle of Uhud', 'ayyub': 'The story of Prophet Job (Ayyub)', 'bedouin': 'What the Prophet ﷺ did next', 'bilal': 'The story of Bilal', 'boat': 'Moses and Khidr', 'ditch': 'The people of the ditch', 'garden': 'The man with two gardens',
    'fire': 'The story of Abraham', 'joseph': 'The story of Joseph', 'makkah': 'The Prophet ﷺ returns to Makkah', 'rock': 'A story the Prophet ﷺ told', 'thawr': 'The Prophet ﷺ and Abu Bakr', 'basket': 'The story of Moses', 'elephant': 'The year of the elephant', 'sleepers': 'The people of the cave',
    'gold': 'The story of Korah (Qarun)', 'guests': 'Abraham and the angels', 'harvest': 'The owners of the garden', 'hundred': 'A true story from the Qur\'an', 'hunter': 'The story of Suraqa', 'idols': 'Abraham and his father', 'king': 'The Negus and the first refugees of Islam',
    'log': 'The loan that crossed the sea', 'ninety': 'Can God forgive him?', 'pot': 'A story the Prophet ﷺ told', 'prisoner': 'The story of Thumama', 'queen': 'Solomon and the Queen of Sheba', 'salman': 'The story of Salman the Persian', 'shecamel': 'The camel of Thamud', 'shoes': 'Moses in the holy valley',
    'stars': 'Abraham, the star, the moon and the sun', 'stone': 'Saul, David and Goliath', 'sweeper': 'The woman who cleaned the mosque', 'taif': 'The day the Prophet ﷺ was stoned', 'three': 'The leper, the bald man and the blind man', 'treasure': 'Moses and Khidr', 'trench': 'A miracle at the Trench',
    'wind': 'The people of Aad', 'zakariya': 'The story of Prophet Zechariah'}
LATE = {'culture-trade', 'culture-housework', 'culture-colour'}  # like Myth or Truth, these open with words that are not true: TikTok takes the still from the last card instead of the first second
def write(f):
    out = f'{H}/drafts/{f}.txt'
    if (os.path.exists(out) and '-new' not in sys.argv) or os.path.exists(f'{H}/captions/{f}.txt'): return print('kept', f)
    d = json.load(open(f'{S}{f}.json')); b = f.split('-', 1)[1]; n = N[f if f in N else b if b in N else 'n-' + b]; yt, c, tags = MORE.get(f) or (d['title'], d['caption'], ' '.join(d['tags']))
    c = [x.strip() for x in c]; m = re.match(r'(.*?)\s*More at noorcodex\.com$', c[-1]); src = ''
    if m: src = m[1].strip(); c = c[:-1]
    W = f"What does {f.split('-', 1)[1]} mean?"  # a film in Arabic: its first words come in Arabic and in English
    if d.get('lang') == 'ar' and f not in MORE: yt = f"{d['title']} {W}"; c[0] = ' '.join(re.sub('[\u064b-\u0652]', '', x[0]) for x in d['beats'][0]) + '\n\n' + c[0]
    elif b in STORY and f.startswith('story-') and f not in MORE: yt += ' | ' + STORY[b]
    elif len(yt) < 34: yt += {'One Line': ' | One line from the Prophet ﷺ', 'Show Me How': ' | Step by step', 'The Thread': ' | Women who built Islam'}.get(d['series'], '')
    ar = d['title'] if d.get('lang') == 'ar' else ' '.join(x[1] for x in d['beats'][0]) if d['series'] == 'One Line' else ''; bed = 'Background voices: VocalSet (CC BY 4.0)' if n['bed'] == 'voices' else ''
    short = '\n\n'.join(c + ['More at noorcodex.com']); text = '\n\n'.join(x for x in [c[0], '\n\n'.join(c[1:-1]), c[-1], ar, src, 'More at noorcodex.com', bed] if x); y = 'Sources\n' + '\n'.join(d['sources']) + ('\n\nVocalSet: Wilkins, Seetharaman, Wahl and Pardo, zenodo.org/record/1193957, changed for this film.' if bed else '')
    rec = {WHO.get(r[0].split('-')[0], 'Ali al-Hudhaify') for r in n['rec']}; ser = {'كلمة': 'Kalima, in Arabic'}.get(d['series'], d['series'])
    s = f"series: {ser}\ntitle: {d['title'] if d.get('lang') != 'ar' else W}\nyoutube: {yt}\napproved: no\nday: 2027-04-01\nseconds: {n['total']}\n" + (f"cover_at: {n['total'] - 2:.1f}\n" if f.startswith('myth-') or f in LATE else '') + (f"reciter: {' and '.join(sorted(rec))}\n" if rec else '') + f"tags: {tags}\n[short]\n{short}\n[text]\n{text}\n[youtube]\n{y}\n"
    assert len(yt) < 90 and len(short) < 380 and not re.search('[\u2013\u2014]|\\.\\.\\.|\u2026', s), (f, len(yt), len(short)); open(out, 'w').write(s); print('wrote', f, len(yt), len(short), len(text))
for f in sys.argv[1:]: f == '-new' or write(f)  # -new: again from a corrected script
