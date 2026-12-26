"""The list the website posts from. python3 shelf.py : captions/<id>.txt -> manifest.json, with every limit checked.
A caption file: "key: value" lines, then the parts [short] (Threads, Pinterest), [text] (all others), [youtube] (extra lines there: sources), and [telegram] when [text] is over its 1,024. Only films Sam approved carry "approved: yes". A film tied to its day (Ramadan nights, Hajj) carries "day_only: yes": it never goes out late."""
import json, re, subprocess, sys, glob, os
from pathlib import Path
H = Path(__file__).parent; B = 'https://github.com/Eouchi147/kinoforge/releases/download/noor-videos/'; rows = []
for f in sorted(glob.glob(str(H / 'captions/*.txt'))):
    s = open(f, encoding='utf-8').read(); head, *parts = re.split(r'^\[(\w+)\]\n', s, flags=re.M); k = dict(l.split(': ', 1) for l in head.strip().splitlines()); p = {parts[i]: parts[i + 1].strip() for i in range(0, len(parts), 2)}; i = Path(f).stem
    tags = k['tags'].split(); T = ' '.join('#' + t for t in tags); say = (f"The Qur'an is recited by {k['reciter']}. " if 'reciter' in k else '') + 'Narrated with an AI voice.'  # said openly: the networks ask for it
    if 'telegram' in p: p['telegram'] += ('\n' if 'CC BY' in p['telegram'] else '\n\n') + say  # a shorter text where Telegram's limit needs one
    p['text'] = p['text'] + ('\n' if 'CC BY' in p['text'] else '\n\n') + say; p['short'] += '\n\n' + ('Background voices: VocalSet (CC BY 4.0)\n' if 'CC BY' in p['text'] else '') + say; yt = p['text'] + '\n\n' + p.get('youtube', '')
    c = {n: p['text'] for n in ('instagram', 'facebook', 'telegram', 'tiktok')}; c |= {n: p['short'] for n in ('threads', 'pinterest')}; c['telegram'] = p.get('telegram', p['text']); c |= {'youtube_title': k['youtube'], 'youtube_description': yt.strip()}
    for n, lim in dict(instagram=2200, facebook=2200, telegram=1024, tiktok=2200, threads=500, pinterest=500, youtube_description=4900).items(): assert len(c[n]) + len(T) + 2 <= lim, (i, n, len(c[n]) + len(T) + 2)
    assert len(k['youtube']) < 90, (i, 'youtube title'); assert not re.search('[\u2013\u2014]|\\.\\.\\.|\u2026', s), (i, 'dash or dots'); assert re.fullmatch(r'\d{4}-\d\d-\d\d', k['day'])
    rows.append(dict(id=i, series=k['series'], title=k['title'], approved=k['approved'] == 'yes', publish_on=k['day'], format='short', video=B + i + '.mp4', cover=B + i + '.jpg', seconds=float(k['seconds']), captions=c, hashtags=tags, **({'day_only': True} if k.get('day_only') == 'yes' else {})))  # day_only: on its own day or not at all
rows.sort(key=lambda r: r['publish_on']); days = [r['publish_on'] for r in rows if r['approved']]; assert len(days) == len(set(days)), 'one new film a day'
json.dump({'videos': rows}, open(H / 'manifest.json', 'w'), ensure_ascii=False, indent=1); print(len(rows), 'films;', *[r['publish_on'] + ' ' + r['id'] for r in rows], sep='\n')
