"""Turns the script files (src/*.txt) into the film files (../<id>.json) and one page to read them all on a phone. Usage: make.py page.html
A script: "=== id | title | series | layout | lang", then "src ..." lines, then lines "spoken | subtitle", an empty line between beats, "@verse 2:255" for a verse on screen in silence, "cover", "cap", "tags" and "page" for the post. Old scripts that live only as json are on the page too."""
import glob, html, json, os, re, sys, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, 'verses.json'); C = json.load(open(V)) if os.path.exists(V) else {}
def verse(r):
    if r not in C:
        s, a = r.split(':'); a = a.split('-'); ar, en = [], []
        for n in range(int(a[0]), int(a[-1]) + 1):
            d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.alquran.cloud/v1/ayah/{s}:{n}/editions/quran-uthmani,en.sahih', headers={'User-Agent': 'curl/8'}), timeout=40))['data']; t = d[0]['text'].lstrip('\ufeff')
            if n == 1 and s not in ('1', '9'): t = ' '.join(t.split()[4:])  # the opening line is not part of the verse
            ar.append(t); en.append(d[1]['text'])
        C[r] = {'ar': ' '.join(ar), 'en': ' '.join(en), 'ref': f"Qur'an {r}"}; json.dump(C, open(V, 'w'), ensure_ascii=False, indent=0)
    return C[r]
def parse(p):
    out = []; d = None
    for l in open(p).read().split('\n') + ['=== end']:
        l = l.strip()
        if l.startswith('==='):
            if d: d['beats'] = [b for b in d['beats'] if b]; out.append(d)
            if l == '=== end': break
            q = [x.strip() for x in l[3:].split('|')]; long = q[3] == 'long'; d = {'id': q[0], 'title': q[1], 'series': q[2], 'layout': q[3], 'size': [1920, 1080] if long else [1080, 1920], 'lang': q[4] if len(q) > 4 else 'en', 'sources': [], 'beats': [[]]}
        elif l.startswith('src '): d['sources'].append(l[4:])
        elif l.startswith('cover '): d['cover'] = l[6:]  # the few words on the thumbnail
        elif l.startswith('cap '): d.setdefault('caption', []).append(l[4:])
        elif l.startswith('tags '): d['tags'] = l[5:].split()
        elif l.startswith('flag '): d.setdefault('flags', []).append(l[5:])  # a point the owner should weigh before saying yes
        elif l.startswith('page '): d['page'] = l[5:]  # where on noorcodex.com the film leads
        elif l.startswith('# '): d.setdefault('chapters', []).append([len([b for b in d['beats'] if b]), l[2:]])
        elif l.startswith('@verse'): d.setdefault('verses', []).append({'after': len([b for b in d['beats'] if b]) - 1, **verse(l.split()[1])})
        elif l.startswith('@say '): a, b = l[5:].split(' | '); d['beats'][-1].append([b, a, 'say'])  # said by the Arabic speaker, the narrator hands over just before
        elif l.startswith('@silent '): a, b = l[8:].split(' | '); d['beats'][-1].append([b, a, 'silent'])  # written on the screen only
        elif l.startswith('@'): d.setdefault('notes', []).append([len([b for b in d['beats'] if b]), l[1:]])
        elif not l: d['beats'].append([]) if d['beats'][-1] else None
        else: a, b = [x.strip() for x in l.split(' | ')]; assert not re.search('[—–]|\\.\\.\\.|…', a), l; d['beats'][-1].append([a, b])
    return out
def words(d): return len(re.findall(r'\S+', ' '.join(l[0] for b in d['beats'] for l in b)))
def link(s):
    s = html.escape(s, quote=False); s = re.sub(r"(Qur'an|القرآن) (\d+):(\d+)", r'<a href="https://quran.com/\2/\3">\1 \2:\3</a>', s)
    for n, k in (('Sahih al-Bukhari', 'bukhari'), ('صحيح البخاري', 'bukhari'), ('Sunan Abi Dawud', 'abudawud'), ('سنن أبي داود', 'abudawud'), ('Jami at-Tirmidhi', 'tirmidhi'), ('سنن الترمذي', 'tirmidhi'), ('Sunan Ibn Majah', 'ibnmajah')): s = re.sub(n + r' (\d+)', rf'<a href="https://sunnah.com/{k}:\1">{n} \1</a>', s)
    return re.sub(r'(Sahih Muslim|صحيح مسلم) (\d+)', r'<a href="https://sunnah.com/muslim:\2">\1 \2</a>', s)
INTRO = {  # what a viewer gets, one line each; picture = a still of the film that set the look
 'Myth or Truth?': ('myth-kaaba_12', 'A quick quiz. You vote, then the answer.'), 'Faith or Culture?': ('culture-wedding_12', 'What God asked for, and what families added.'), 'Real Life': ('real-life_60', 'Phones, exams, money, being alone.'), 'You Asked': ('you-asked-paper_12', 'Honest questions, answered in cut paper.'), 'Say This': ('say-this-rain_35', 'One short prayer for one moment, on a foggy window.'),
 'One Line': ('one-line-candle_60', 'One saying of the Prophet ﷺ, one real thing.'), 'The Story': ('story-elephant_35', 'Old stories, told like a documentary.'), 'The Thread': ('the-thread-zubaydah_60', 'Women who built Islam, sewn in thread.'), 'What Would You Do?': ('what-would-you-do-dog_60', 'You choose first. Then you hear what happened.'), 'Show Me How': ('show-me-how-bow-2_35', 'Prayer and worship, step by step.'),
 'The Names': ('the-names_35', 'One Name of God, one moment you know.'), 'Creations of Allah': ('creations-bee_35', 'Animals, the sky and your own body.'), 'Kalima, in Arabic': ('kalima-ink-3_35', 'One Arabic word, written in ink. Spoken in Arabic.'), 'Say It Right': ('say-it-right_60', 'Words you say every day, said well.'), 'Little Lantern': ('little-lantern_35', 'Small stories for small children.'),
 'Made by Muslims': ('made-astrolabe_35', 'Real inventions, taken apart.'), 'Small World': ('small-world-baghdad_35', 'Muslim cities as tiny models.'), 'The Last Days': ('the-last-days-preview_60', 'The signs, in order. No dates, no guessing.'), "Tonight's Juz": ('tonights-juz_12', 'One part of the Quran for each night of Ramadan.'), 'Ramadan films': ('the-cave-preview_12', 'The four long films, the trailer and Eid.')}
SER = lambda d: 'The Last Days' if d['series'].startswith('The Last Days') else 'Ramadan films' if 'Ramadan film' in d['series'] else 'Kalima, in Arabic' if d['series'] == 'كلمة' else re.sub(r', part.*', '', d['series'])
def prayers():  # the thirty short prayers live in ../../../noor-window/duas.py, one row each
    for r in re.search(r"T = r\'\'\'(.*?)\'\'\'", open(H + '/../../../noor-window/duas.py').read(), re.S)[1].strip().split('\n'):
        i, _, first, ar, en, last, src = [x.strip() for x in r.split(' | ')]; j = lambda x: ' '.join(y.strip() for y in x.split('/')); yield dict(id='dua-' + i, title=j(first), series='Say This', lang='en', sources=[src], beats=[[[j(first), '']], [[j(en), j(ar), 'say']], [[j(last), '']]])
def row(d, ok):
    vs = [v if 'ar' in v else {**verse(v['ref']), **v} for v in d.get('verses') or ([d['verse']] if d.get('verse') else [])]; w = words(d); whole = lambda t: t if t.count('"') % 2 == 0 else t[:-1] if t.endswith('"') else t + '"'; sub = ' '.join(l[1] for x in d['beats'] for l in x if l[1] and len(l) < 3)
    r = dict(id=d['id'], s=SER(d), t=d['title'], n=f"{round(w / 145)} min" if w > 400 else f'{max(10, round(w / 2.5 / 5) * 5)} s', b=[[[l[0], l[1]] if len(l) > 2 else l[0] for l in x] for x in d['beats']], v=[[v['after'], v['ar'], whole(v['en']), link(v['ref'])] for v in vs], c=d.get('chapters', []), src=[link(x) for x in d['sources']], sub=sub, f=d.get('flags', []), k=d.get('cover', ''), ar=d['lang'] == 'ar', ok=ok)
    return {k: v for k, v in r.items() if v}
if __name__ == '__main__':  # make.py [folder of the reading page]: the films' files, and scripts.json beside page.html
    A = []; ok = set(open(H + '/approved.txt').read().split())
    for p in sorted(glob.glob(H + '/*.txt')):
        if os.path.basename(p) != 'approved.txt':
            for d in parse(p): json.dump({k: v for k, v in d.items() if k != 'id'}, open(f"{H}/../{d['id']}.json", 'w'), ensure_ascii=False, indent=0); A.append(d)
    new = {d['id'] for d in A}
    for p in sorted(glob.glob(H + '/../*.json')):
        i = os.path.basename(p)[:-5]
        if i not in new: d = json.load(open(p)); d['id'] = i; A.append(d)
    A += prayers(); assert len({d['id'] for d in A}) == len(A); assert {SER(d) for d in A} <= set(INTRO), {SER(d) for d in A} - set(INTRO); n = sum(d['id'] not in ok for d in A)
    if len(sys.argv) > 1:
        R = [row(d, d['id'] in ok) for d in sorted(A, key=lambda d: (list(INTRO).index(SER(d)), d['id'] in ok, [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', d['id'])]))]
        open(sys.argv[1] + '/scripts.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in R) + '\n]\n'); open(sys.argv[1] + '/index.html', 'w').write(open(H + '/page.html').read().replace('/*SERIES*/[]', json.dumps([[k, *v] for k, v in INTRO.items()], ensure_ascii=False)))
    print(len(A), 'scripts,', n, 'new,', sum(bool(d.get('flags')) for d in A), 'with a point to weigh')
