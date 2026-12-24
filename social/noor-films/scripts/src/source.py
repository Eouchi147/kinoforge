"""Opens the real sources for a script, and checks a finished script file. Set NOOR_BOOKS to a folder with {eng,ara}-<book>.json (github.com/fawazahmed0/hadith-api) and the other books (github.com/AhmedBaset/hadith-json, data/by_book).
source.py get bukhari 528 [muslim 162 ...]     the whole text in English and Arabic, with the scholars' grades
source.py find [en|ar] "a few words" [book]    where a sentence is; Arabic is matched without its marks
source.py verse 12:93-96 [...]                 the verse in Uthmani text, with the meaning in English
source.py tafsir 12:93 [slug]                  what the old commentaries say (slugs: en-tafisr-ibn-kathir, ar-tafsir-al-tabari, ar-tafsir-muyassar ...)
source.py lint file.txt [...]                  the house rules a machine can check"""
import glob, json, os, re, sys, urllib.request
H = os.environ.get('NOOR_BOOKS', '/home/user/writers/books'); CACHE = {}
bare = lambda s: re.sub('[\u064b-\u0652\u0670\u200e\u200f\u0640]', '', s).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا').replace('ى', 'ي').replace('ة', 'ه')
def web(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'curl/8'}), timeout=60))
def book(b):
    """Every hadith of a book as (number, English, Arabic, grades)."""
    if b in CACHE: return CACHE[b]
    e = f'{H}/eng-{b}.json'
    if os.path.exists(e):
        k = 'arabicnumber' if b == 'muslim' else 'hadithnumber'; ar = {str(x['hadithnumber']): x['text'] for x in json.load(open(f'{H}/ara-{b}.json'))['hadiths']}
        out = [(str(x.get(k)), x['text'], ar.get(str(x['hadithnumber']), ''), ', '.join(f"{g['name']}: {g['grade']}" for g in x.get('grades') or [])) for x in json.load(open(e))['hadiths']]
    else: out = [(str(x['idInBook']), f"{x['english']['narrator']} {x['english']['text']}", x['arabic'], '') for x in json.load(open(f'{H}/{b}.json'))['hadiths']]
    CACHE[b] = out; return out
def books(): return sorted({re.sub('^(eng|ara)-', '', os.path.basename(p))[:-5] for p in glob.glob(f'{H}/*.json')})
def show(b, h): print(f'== {b} {h[0]}' + (f'   [{h[3]}]' if h[3] else '') + f'\n{re.sub(chr(92) + "s+", " ", h[1])}\n{re.sub(chr(92) + "s+", " ", h[2])}\n')
def get(a):
    for b, n in zip(a[::2], a[1::2]):
        found = [h for h in book(b) if h[0].split('.')[0] == n]; [show(b, h) for h in found[:12]]
        if not found: print(f'== {b} {n}: NOT IN THIS COPY, search for its words instead')
def find(a):
    lang = a.pop(0) if a[0] in ('en', 'ar') else 'en'; q = bare(a[0]) if lang == 'ar' else a[0].lower(); k = 0
    for b in a[1:] or books():
        for h in book(b):
            if q in (bare(h[2]) if lang == 'ar' else re.sub(r'\s+', ' ', h[1]).lower()):
                k += 1
                if k <= 8: show(b, h)
    print(f'{k} found')
def verse(a):
    for r in a:
        s, v = r.split(':'); v = v.split('-')
        for n in range(int(v[0]), int(v[-1]) + 1): d = web(f'https://api.alquran.cloud/v1/ayah/{s}:{n}/editions/quran-uthmani,en.sahih')['data']; print(f'{s}:{n}\n{d[0]["text"]}\n{d[1]["text"]}\n')
def tafsir(a):
    s, v = a[0].split(':'); print(web(f'https://raw.githubusercontent.com/spa5k/tafsir_api/main/tafsir/{a[1] if len(a) > 1 else "en-tafisr-ibn-kathir"}/{s}/{v}.json')['text'][:9000])
MOST = {'kalima': 105, 'dua': 60, 'line': 45, 'lantern': 185, 'story': 260, 'thread': 175, 'say': 160, 'how': 135, 'world': 135, 'choice': 130, 'days': 240}  # spoken words in one film
WORN = ('sounds familiar', 'but here is the thing', "here's the thing", 'let that sink in', 'game changer', 'think about that', 'little did', 'in a world', 'mind-blowing', 'buckle up')
def lint(a):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import make; bad = 0
    for p in a:
        for d in make.parse(p):
            say, w = [], make.words(d); L = [l for b in d['beats'] for l in b]
            if not d['sources']: say.append('no source line')
            if w > MOST.get(d['layout'], 200): say.append(f'{w} words, at most {MOST.get(d["layout"], 200)}')
            for k in ('cover', 'caption', 'tags', 'notes'):
                if not d.get(k): say.append(f'no {k}')
            if len(d.get('cover', '').split()) > 6: say.append('cover is longer than six words')
            if len(' '.join(d.get('caption', []))) > 330: say.append('caption is longer than 330 letters')
            for l in L:
                en, ar = (l[1], l[0]) if d['lang'] == 'ar' and len(l) < 3 else (l[0], l[1])
                if re.search('[\u0600-\u06ff]', en): say.append(f'Arabic letters in the English: {en}')
                if not re.search('[\u0600-\u06ff]', ar): say.append(f'no Arabic: {en}')
                if len(en.split()) > 15: say.append(f'{len(en.split())} words in one breath: {en}')
                if re.search('[—–…]|\\.\\.\\.', en + ar): say.append(f'dash or dots: {en}')
                if 'Prophet' in en and re.search(r'النبي(?! ?ﷺ)(?!ّ|ا|ي)', bare(ar)) and re.search(r'\bthe Prophet\b', en): say.append(f'ﷺ missing: {ar}')
                if [x for x in WORN if x in en.lower()]: say.append(f'worn phrase: {en}')
            t = ' '.join(l[0] for l in L); k = len(re.findall(r"\b(?:is|was|are|were) not [^.?!]{2,40}[.,] (?:It|He|She|They|This|That) (?:is|was|are|were)\b", t))
            if k > 1: say.append(f'"not this, it is that" used {k} times')
            print(('  ok   ' if not say else '  LOOK ') + f"{d['id']}  {w} words"); [print('         ' + s) for s in say]; bad += bool(say)
    print(f'{bad} to look at')
if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('get', 'find', 'verse', 'tafsir', 'lint'): sys.exit(__doc__)
    {'get': get, 'find': find, 'verse': verse, 'tafsir': tafsir, 'lint': lint}[sys.argv[1]](sys.argv[2:])
