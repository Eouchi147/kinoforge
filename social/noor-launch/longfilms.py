"""longfilms.py [film ...]: the post text of the long Ramadan films (YouTube only, "format: long"), written into drafts/film-<name>.txt. The chapter times are read from noor-3d/films/<name>.json, so run it again after the last cut.
Sources come from the film's script. A film goes to captions/ when Sam has marked it Good."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../noor-films/scripts/film-'; J = H + '/../noor-3d/films/'
SERIES = {'cave': ('The Cave', '2027-02-06'), 'road': ('The Road', '2027-02-14'), 'badr': ('The Wells of Badr', '2027-02-23'), 'decree': ('The Night of Decree', '2027-02-27')}
FILM = {
    'cave': ('The Cave: the night the Qur\'an began | A Ramadan film', 'الغار', '''This is the story of how the Qur'an began, in Makkah, about fourteen hundred years ago.

Muhammad grows up without his father and mother. People call him the Trustworthy One. At forty he is praying alone in a cave above the city, when the angel Gabriel comes to him with one word: Read. His wife Khadijah is the first person to believe him.

Turn off the light, if you can. This story begins in the dark.''', 'Ramadan Quran Seerah ProphetMuhammad Hira IslamicHistory'),
    'road': ('The Road: they left everything and kept walking | A Ramadan film', 'الطريق', '''This is the story of the Hijrah: how the first Muslims left Makkah, and how the Prophet Muhammad came to Madinah.

Bilal lies on burning sand with a stone on his chest, and does not give up his faith. A fair Christian king in Africa protects the Muslims. The town of Ta'if throws stones at the Prophet. Then the Prophet and his friend Abu Bakr hide in a small cave, while riders look for them everywhere.

Muslims count their years from this road. This film shows why.''', 'Ramadan Hijrah Seerah ProphetMuhammad Makkah Madinah'),
    'badr': ('The Wells of Badr: hungry, few, and not alone | A Ramadan film', 'آبار بدر', '''This is the story of Badr, in the first Ramadan that Muslims ever fasted.

About three hundred Muslims leave Madinah with two horses and seventy camels. They are looking for a caravan. They meet an army from Makkah, three times as big as theirs. The Prophet Muhammad prays all night. God sends rain, and then angels. And when the Muslims have won, they give their bread to the prisoners.

If you are fasting today, this is the story of the first people who did.''', 'Ramadan Badr Seerah ProphetMuhammad IslamicHistory Fasting'),
    'decree': ('The Night of Decree: one night, better than a lifetime | A Ramadan film', 'ليلة القدر', '''This film is about the Night of Decree. The Qur'an says that this one night is better than a thousand months.

What happens in that night. How the Qur'an came down over twenty three years, and how it was written down, learned by heart and kept safe until it reached you. And the one line that the Prophet Muhammad taught his wife Aishah to say, if she found that night.

Nobody knows for certain which night it is. Look for it in the last ten nights of Ramadan.''', 'Ramadan LaylatulQadr NightOfDecree Quran Dua LastTenNights'),
    'eid': ('The morning after Ramadan | A short Eid film', 'صباح العيد', '''It is the morning after Ramadan, the morning of Eid. Nobody has to wake up to eat before the fast, and something is missing.

A queue for the bathroom, a lost shoe, a few dates before you go. Then the whole city prays together. One morning, from the first light on, and one small thing to keep from Ramadan.

Happy Eid. May God accept it, from you, and from us.''', 'Eid EidMubarak Ramadan EidAlFitr Islam')}
clock = lambda s: f'{int(s) // 60}:{int(s) % 60:02d}'
def write(f):
    yt, ar, words, tags = FILM[f]; d = json.load(open(f'{S}{f}.json')); e = json.load(open(f'{J}{f}.json')); C = [(0, (d.get('chapters') or [[0, '']])[0][1])] + [(c['at'], c['en']) for c in e['chapters']]
    ch = 'Chapters\n' + '\n'.join(f'{clock(a)} {n}' for a, n in C) if len(C) > 2 else ''; rec = sorted({v['who'] for v in e['verses']})
    more = 'The Ramadan films\n' + '\n'.join(n for k, (n, _) in SERIES.items()); look = f"Every picture is made on a computer. God, the prophets, the angels and the Companions are never shown. The narrator's voice is made on a computer too. The recitation is real: {' and '.join(rec)}."
    y = '\n\n'.join(x for x in (ch, 'Sources\n' + '\n'.join(d['sources']), look, more, 'Thanks to\nVocalSet: Wilkins, Seetharaman, Wahl and Pardo, zenodo.org/record/1193957, changed for this film (CC BY 4.0)\nMicrosoft Rocketbox avatars (MIT)\nPoly Haven (CC0)') if x)
    day = SERIES[f][1] if f in SERIES else '2027-03-09'; first = words.split('\n\n')
    s = f"series: Ramadan films\ntitle: {d['title']}\nyoutube: {yt}\napproved: no\nformat: long\nday: {day}\nseconds: {round(e['frames'] / 24, 3)}\nreciter: {' and '.join(rec)}\ntags: {tags}\n[short]\n{first[0]}\n\n{first[-1]}\n\nMore at noorcodex.com\n[text]\n{words}\n\n{ar}\n\nMore at noorcodex.com\n[youtube]\n{y}\n"
    assert len(yt) < 90 and len(words + y) < 4700 and not re.search('[\u2013\u2014]|\\.\\.\\.|\u2026', s), (f, len(yt), len(words + y)); open(f'{H}/drafts/film-{f}.txt', 'w').write(s); print(f, len(yt), len(words + y))
for f in sys.argv[1:] or FILM: write(f)
