"""Shows the real text behind every hadith number named in the script files, to compare with what the script says. Usage: check.py <folder with eng-*.json of github.com/fawazahmed0/hadith-api> file.txt [...]"""
import json, re, sys
B = {'Sahih al-Bukhari': 'bukhari', 'صحيح البخاري': 'bukhari', 'Sahih Muslim': 'muslim', 'صحيح مسلم': 'muslim', 'Sunan Abi Dawud': 'abudawud', 'سنن أبي داود': 'abudawud', 'Jami at-Tirmidhi': 'tirmidhi', 'سنن الترمذي': 'tirmidhi', 'Sunan Ibn Majah': 'ibnmajah'}; D = {}
def text(b, n):
    if b not in D: D[b] = json.load(open(f'{sys.argv[1]}/eng-{b}.json'))['hadiths']
    f = 'arabicnumber' if b == 'muslim' else 'hadithnumber'; h = [x for x in D[b] if int(float(x.get(f) or 0)) == n]; return ' // '.join(re.sub(r'\s+', ' ', x['text'])[:330 if len(h) < 4 else 160] for x in h[:6]) or 'NOT FOUND'
for p in sys.argv[2:]:
    for l in open(p):
        if l.startswith('==='): print('\n##', l.split('|')[0][4:].strip())
        if not l.startswith('src'): continue
        for k, b in B.items():
            for m in re.finditer(re.escape(k) + r' ((?:\d+)(?:(?:,| and| to) \d+)*)', l):
                for n in re.findall(r'\d+', m[1]): print(f'- {l[4:].strip()[:90]}\n    [{b} {n}]', text(b, int(n)))
