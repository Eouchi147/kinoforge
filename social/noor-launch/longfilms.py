"""longfilms.py [film ...]: the post text of the long Ramadan films (YouTube only, "format: long"), written into drafts/film-<name>.txt. The chapter times are read from noor-3d/films/<name>.json, so run it again after the last cut.
Sources come from the film's script. A film goes to captions/ when Sam has marked it Good."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../noor-films/scripts/film-'; J = H + '/../noor-3d/films/'
SERIES = {'cave': ('The Cave', '2027-02-06'), 'road': ('The Road', '2027-02-14'), 'badr': ('The Wells of Badr', '2027-02-23'), 'decree': ('The Night of Decree', '2027-02-27')}
FILM = {
    'cave': ('The Cave: the night the Qur\'an began | A Ramadan film', 'الغار', '''Turn off the light, if you can. This story begins in the dark.

A tired world. A valley with no river and no trees. A man everybody trusted, who climbed a mountain to be alone. And one word that nobody expected: Read.

This is how the Qur'an began, told slowly, from the first sad days of an orphan to the book in your hands.''', 'Ramadan Quran Seerah ProphetMuhammad Hira IslamicHistory'),
    'road': ('The Road: they left everything and kept walking | A Ramadan film', 'الطريق', '''A man lies on burning sand with a stone on his chest. He could stand up if he said one word. He says another one.

This is the road out of Makkah: across the sea to a just king, up to a city that threw stones, through one night above the heavens, and into a small cave where a whisper said: they will see us.

Muslims count their years from this road. This is why.''', 'Ramadan Hijrah Seerah ProphetMuhammad Makkah Madinah'),
    'badr': ('The Wells of Badr: hungry, few, and not alone | A Ramadan film', 'آبار بدر', '''You are fasting, and you are watching the clock. Now think of the first people who ever fasted this month.

They were poor. They had two horses and shared their camels, three to one. And in the middle of that first Ramadan, an army was waiting for them.

One night of rain, one long prayer, and a promise that was kept.''', 'Ramadan Badr Seerah ProphetMuhammad IslamicHistory Fasting'),
    'decree': ('The Night of Decree: one night, better than a lifetime | A Ramadan film', 'ليلة القدر', '''How long is a life? Maybe a thousand months. This film is about one night that is better than all of them.

What came down that night. How it reached you, through skin, bone, memory and people who refused to let one word be lost. And what to say if tonight is the night.

Nobody knows for certain which night it is. That is part of the gift.''', 'Ramadan LaylatulQadr NightOfDecree Quran Dua LastTenNights'),
    'eid': ('The morning after Ramadan | A short Eid film', 'صباح العيد', '''It is very early. And something is missing. Nobody has to wake up to eat before the fast.

A queue for the bathroom, a lost shoe, a few dates before you go. One morning, from blue to gold, and one small thing to keep.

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
