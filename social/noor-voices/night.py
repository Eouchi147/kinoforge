"""One night of recording: every line of the approved scripts that has no take yet, in the order below, up to a limit (the free models answer 1,000 requests a day, shared with another project; they start again at 00:00 UTC).
Usage: python3 night.py <out.json> [limit 600] [films.txt: only these films, in this order]. The words come from ../noor-films/scripts/<film>.json, so a correction made there is what gets recorded. Pushing the result as jobs/<name>.json starts the recording."""
import glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../noor-films/scripts/'; lim = int(sys.argv[2]) if len(sys.argv) > 2 else 600
WHO = dict(asked='d', culture='d', say='d', lantern='d', real='d', creations='a', myth='a', juz='a', made='f', days='f', names='f', story='f', film='f', kalima='weston', line='f', how='a', world='a', thread='d', choice='d')
FIRST = 'days-5 line-animal line-body line-brother line-charity line-cheat line-date line-heart line-intention line-key line-little line-orphan line-plant line-silent line-stone line-strong line-traveller line-two line-wall how-bow how-direction how-dry how-ground how-sit how-socks how-stand how-travel how-two how-wash thread-aishah thread-asiyah thread-asma thread-fatimah thread-fihri thread-hafsah thread-hajar thread-ijliyyah thread-khadijah thread-maryam thread-nusaybah thread-rufaydah thread-sumayyah thread-umm-sulaym thread-ummsalamah thread-zubaydah choice-well world-baghdad'.split()  # their pictures are ready
ORDER = FIRST + '''lantern-ant say-salam juz-30 names-wadud creations-mountain creations-rain creations-camel asked-white asked-fast asked-pork asked-hair story-basket story-sleepers myth-moon myth-dogs
lantern-bird real-phone culture-eye culture-housework made-camera made-map days-1 days-2 film-badr film-trailer film-eid
kalima kalima-hamd kalima-salam kalima-rahma kalima-tawba kalima-taqwa kalima-baraka kalima-subhan
creations-throne creations-you myth-innocent myth-jesus myth-women asked-death asked-god asked-words culture-colour culture-daughters culture-divorce culture-funeral lantern-tree lantern-camel lantern-smile lantern-branch
creations-jinn creations-angels names-sami names-ghaffar names-latif names-jabbar names-razzaq names-hafiz names-nur real-again real-anxiety real-alone real-unanswered real-anger real-family real-focus days-3 days-4 days-5 days-6 days-7 days-8 days-9 days-10 days-11 days-12
story-joseph story-thawr story-rock story-makkah story-fire made-surgery made-algorithm made-crank say-bismillah say-alhamdulillah say-inshallah say-quran say-muhammad lantern-hoopoe lantern-nughayr myth-mary'''.split() + [f'juz-{i}' for i in range(1, 30)]
ORDER += sorted(os.path.basename(p)[:-5] for p in glob.glob(S + '*-*.json') if os.path.basename(p)[:-5] not in ORDER and not os.path.basename(p).startswith(('film-', 'cave')) and os.path.basename(p).split('-')[0] in WHO)  # then every other script
NEXT = 'kalima names line thread choice story juz myth lantern made world say creations asked culture days real how'.split(); ORDER.sort(key=lambda f: NEXT.index(f.split('-')[0]) if f.split('-')[0] in NEXT else -1)  # from 26 Dec 2026: the series whose pictures are drawn come first
ORDER = [f for f in dict.fromkeys(ORDER) if f not in 'myth-kaaba creations-bee culture-wedding story-elephant asked-five made-astrolabe'.split()]  # those six are finished films
MORE = {'thread-zubaydah': [('thread-zubaydah-ar', 'weston', 'ar', 'زُبَيْدَةُ')], 'lantern-ant': [('lantern-ant-20', 'd', 'en', "This is how the Qur'an tells it.")]}  # lines a film needs that the script does not have; Little Lantern's ant was recorded before the scripts had numbers
def names(f):  # The Names: one take a beat (name.py counts beats), the Arabic speaker says the Name after the first; a line marked "silent" repeats the next one and is not read twice
    B = json.load(open(S + f + '.json'))['beats']; cap = lambda l: l[0] if len(l) < 3 else l[0][0].upper() + l[0][1:] + '.'
    ar = [l[1] for b in B for l in b if len(l) > 2]
    return [(f'{f}-f{i:02d}', 'f', 'en', ' '.join(cap(l) for l in b if len(l) < 3 or l[2] != 'silent')) for i, b in enumerate(B)] + [(f'{f}-ar', 'weston', 'ar', a) for a in ar]
def lines(f):  # the narrator's beat is one take; where an Arabic speaker comes in, the beat is cut there
    d = json.load(open(S + f + '.json')); out = []; who = WHO[f.split('-')[0]]
    for b in d['beats']:
        cur = []
        for l in b:
            if len(l) > 2:
                if cur: out.append((who, 'en', ' '.join(cur))); cur = []
                out.append(('weston', 'ar', l[1]))
            else: cur.append(l[0])
        if cur: out.append((who, d['lang'], ' '.join(cur)))
    return [(f'{f}-f{i:02d}', *x) for i, x in enumerate(out)]
def film(f): return [(f'{f}-{i:03d}', 'f', 'en', ' '.join(l[0] for l in b)) for i, b in enumerate(json.load(open(S + f + '.json'))['beats'])]  # the long films: one take a beat, three digits
def tale(f): return [(t.replace('story-', 'tale-', 1), v, g, s) for t, v, g, s in lines(f)]  # The Story in its storybook look has its own takes; the old ones belong to the refused films
# names the English voices would read as another word, spelled for the voice only (28 Dec 2026)
SAID = dict(Makkah='Mecca', Makkan='Meccan', Makkans='Meccans', Khidr='Khidder', Hud='Hood', Aad='Aahd', Thamud='Thamood', Taif='Taa-if', Job='Jobe', Umm='Oom', Jafar='Jaafar', Salih='Saalih', Uhud='Oohud', Salman='Salmaan', Suraqa='Suraaqa', Suraqah='Suraaqa', Thumama='Thumaama', Thumamah='Thumaama', Jabir='Jaabir', Sufyan='Sufyaan', Hakim='Hakeem', Mughith='Mugheeth', Masud='Masood', Dimam='Dimaam', Amr='Ahmr', Usamah='Usaamah', Umamah='Umaamah', Dhul='Thul', Waraqah='Waraaqah', Yasar='Yasaar', Asiyah='Aasiyah', Asma='Asmaa', Karimah='Kareemah', Sumayyah='Sumayyah', Nusaybah='Nusaybah', Rufaydah='Rufaydah', Talhah='Talha')
said = lambda x: re.sub(r'\b(' + '|'.join(SAID) + r')\b', lambda m: SAID[m[1]], x)
def long(f):  # the long films are cut finer, in their own jobs
    J = json.load(open(H + '/jobs/20-films-rest.json')); J2 = json.load(open(H + '/jobs/25-shorts-two.json')); T = {**J['texts'], **J2['texts']}; return [(t, 'f', 'en', T[t]['text']) for t in sorted(T) if re.fullmatch(f + r'-\d+', t)]
sys.path.insert(0, H + '/../noor-window'); import duas  # Say This: the Arabic speaker reads the whole prayer once; verses are left to a real reciter
MORE.update({i: [(i, 'weston', 'ar', ' '.join(d['rows']))] for i, d in duas.ALL.items() if not d['verse']}); ORDER = list(MORE) + [f for f in ORDER if f not in MORE]
SKIP = {'say-inna-f08', 'say-dad-f10'}  # verses: a real reciter reads them
if len(sys.argv) > 3: ORDER = open(sys.argv[3]).read().split(); MORE = {}
have = lambda t, v: os.path.exists(f'{H}/takes/{t}__{v}.json')
do, texts, n, left = [], {}, {}, []
for f in ORDER:
    L = MORE[f] if f in MORE else tale(f) if f.startswith('story-') and len(sys.argv) > 3 else film(f) if f.startswith('film-') and len(sys.argv) > 3 else long(f) if f == 'film-badr' else names(f) if f.startswith('names-') else lines(f)
    for t, v, lang, s in L:
        if t in SKIP: continue
        if have(t, v):
            if json.load(open(f'{H}/takes/{t}__{v}.json'))['text'].strip() == s.strip(): continue
            print('said differently before, again:', t)
        if len(do) >= lim: left += [f]; break
        do.append([v, t]); texts[t] = {'text': s, 'lang': lang, **({'said': said(s)} if lang == 'en' and said(s) != s else {})}; n[f] = n.get(f, 0) + 1
# words the Arabic speaker got wrong once: the same text, spelled in other ways for the voice; the best one is chosen by listening (noor-listen) and copied over the first
ALT = {'kalima-dua-f05': ['هَمْسَة، تَكْفِي.', 'هَمسَةٌ واحِدَةٌ تَكْفِي.'], 'kalima-tawakkul-f02': ['احْذِفْ حَرْفًا وَاحِدًا، يَتَغَيَّرِ الْمَعْنَى. اَلتَّوَكُّلْ.', 'احذف حرفًا واحدًا، يتغيّر المعنى. التوكّل.'], 'names-hadi-ar': ['اَلْهَادِي.', 'الهادي'], 'names-wasi-ar': ['اَلْوَاسِعْ.', 'الواسع'], 'names-hakim-ar': ['اَلْحَكِيمْ.', 'الحكيم'], 'thread-zubaydah-ar': ['زُبَيْدَة.', 'زبيدة'], 'dua-heart': ['يَا مُقَلِّبَ الْقُلُوبْ، ثَبِّتْ قَلْبِي عَلَى دِينِكْ.', 'يا مقلّب القلوب، ثبّت قلبي على دينك'], 'kalima-subhan-f07': ['فَإِذَا ثَقُلَتْ عَلَيْكَ الْأَيَّامُ، قُلْهَا، وَاطْفُو.']}
for t, L in ALT.items():
    for i, x in enumerate(L):
        if t in texts and len(do) < lim + 20: do.append(['weston', f'{t}-v{i + 1}']); texts[f'{t}-v{i + 1}'] = {'text': texts[t]['text'], 'said': x, 'lang': 'ar'}
W = {'model': 'heygen/heygen-voice-1-turbo:free', 'voice': 'weston', 'format': 'pcm', 'pcm_rate': 44100}
json.dump({'texts': texts, 'voices': {**{k: {'narrator': k} for k in 'adf'}, 'weston': W}, 'do': do}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print(len(do), 'lines', n); print('left for the next nights:', len(left), 'films, first', left[:8])
