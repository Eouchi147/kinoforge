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
        elif l.startswith('@'): d.setdefault('notes', []).append([len([b for b in d['beats'] if b]), l[1:]])
        elif not l: d['beats'].append([]) if d['beats'][-1] else None
        else: a, b = [x.strip() for x in l.split(' | ')]; assert not re.search('[—–]|\\.\\.\\.|…', a), l; d['beats'][-1].append([a, b])
    return out
def words(d): return len(re.findall(r'\S+', ' '.join(l[0] for b in d['beats'] for l in b)))
def link(s):
    s = html.escape(s, quote=False); s = re.sub(r"(Qur'an|القرآن) (\d+):(\d+)", r'<a href="https://quran.com/\2/\3">\1 \2:\3</a>', s)
    for n, k in (('Sahih al-Bukhari', 'bukhari'), ('صحيح البخاري', 'bukhari'), ('Sunan Abi Dawud', 'abudawud'), ('سنن أبي داود', 'abudawud'), ('Jami at-Tirmidhi', 'tirmidhi'), ('سنن الترمذي', 'tirmidhi'), ('Sunan Ibn Majah', 'ibnmajah')): s = re.sub(n + r' (\d+)', rf'<a href="https://sunnah.com/{k}:\1">{n} \1</a>', s)
    return re.sub(r'(Sahih Muslim|صحيح مسلم) (\d+)', r'<a href="https://sunnah.com/muslim:\2">\1 \2</a>', s)
if __name__ == '__main__':
    A = []
    for p in sorted(glob.glob(H + '/*.txt')):
        for d in parse(p): json.dump({k: v for k, v in d.items() if k != 'id'}, open(f"{H}/../{d['id']}.json", 'w'), ensure_ascii=False, indent=0); A.append(d)
    new = {d['id'] for d in A}
    for p in sorted(glob.glob(H + '/../*.json')):
        i = os.path.basename(p)[:-5]
        if i not in new: d = json.load(open(p)); d['id'] = i; d['ok'] = 1; A.append(d)
    O = ['Myth or Truth?', 'Faith or Culture?', 'Real Life', 'You Asked', 'كلمة', 'The Last Days', 'Creations of Allah', 'The Names', 'The Story', 'Little Lantern', 'Say It Right', 'Made by Muslims', "Tonight's Juz", 'Ramadan films']; ser = lambda d: 'The Last Days' if d['series'].startswith('The Last Days') else 'Ramadan films' if 'Ramadan film' in d['series'] else re.sub(r', part.*', '', d['series']); S = {}
    for d in A: S.setdefault(ser(d), []).append(d)
    e = lambda s: html.escape(s, quote=False); h = []
    for s in sorted(S, key=lambda s: O.index(s) if s in O else 99):
        n = [d for d in S[s] if not d.get('ok')]; h.append(f"<h2>{e(s if s != 'كلمة' else 'Kalima, in Arabic')} <small>{len(S[s])}{' · ' + str(len(n)) + ' new' if n else ''}</small></h2>")
        for d in sorted(S[s], key=lambda d: (bool(d.get('ok')), 0)):
            w = words(d); ar = d['lang'] == 'ar'; mi = max(1, round(w / 145)) if w > 400 else 0; t = f'{mi} min' if mi else f'{round(w / 2.5 / 5) * 5} s'; b = []; vs = [v if 'ar' in v else {**verse(v['ref']), **v} for v in d.get('verses') or ([d['verse']] if d.get('verse') else [])]
            for i, x in enumerate(d['beats']):
                b += [f'<h3>{e(c)}</h3>' for k, c in d.get('chapters', []) if k == i]
                b.append(f'<p{" class=ar" if ar else ""}>' + ' '.join(f'<span class=say><i>Arabic speaker</i><b>{e(l[1])}</b>{e(l[0])}</span>' if len(l) > 2 else e(l[0]) for l in x) + '</p>')
                b += [f'<blockquote><span class=ar>{e(v["ar"])}</span>{e(v["en"])}<i>{link(v["ref"])}, on screen in silence</i></blockquote>' for v in vs if v['after'] == i]
            sub = ' '.join(l[1] for x in d['beats'] for l in x)
            h.append(f"<details class=s><summary><b{' class=ar' if ar else ''}>{e(d['title'])}</b><span>{t}{' · approved' if d.get('ok') else ''}</span></summary>{''.join(b)}<details><summary>Sources</summary><ul>{''.join('<li>' + link(x) + '</li>' for x in d['sources'])}</ul></details><details><summary>{'English' if ar else 'Arabic'} subtitles</summary><p{'' if ar else ' class=ar'}>{e(sub)}</p></details></details>")
    new_n = sum(not d.get('ok') for d in A)
    open(sys.argv[1], 'w').write(f"""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Noor video scripts</title><meta name="claude:search" content="A reading page of short video scripts grouped by series. Tap a title to open the script, its sources and its subtitles."><style>
:root{{--bg:#F8F2E5;--card:#fffdf7;--ink:#353914;--mute:#6b6e45;--line:#e2dac4;--link:#6a5410}}@media(prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#1c1e0f;--card:#272a16;--ink:#F3ECDB;--mute:#b9b98a;--line:#3b3f22;--link:#EDAD33}}}}:root[data-theme=dark]{{--bg:#1c1e0f;--card:#272a16;--ink:#F3ECDB;--mute:#b9b98a;--line:#3b3f22;--link:#EDAD33}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,sans-serif;padding:28px 18px 80px}}main{{max-width:660px;margin:auto}}h1{{font-size:30px;line-height:1.15;margin:0 0 8px;letter-spacing:-.02em}}h2{{font-size:21px;margin:40px 0 10px}}h2 small{{font-weight:400;font-size:14px;color:var(--mute)}}h3{{font-size:17px;margin:26px 0 4px}}
.s{{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:8px 0;padding:0 16px}}summary{{cursor:pointer;list-style:none;padding:14px 0;display:flex;justify-content:space-between;gap:14px;align-items:baseline}}summary::-webkit-details-marker{{display:none}}summary span{{color:var(--mute);font-size:14px;white-space:nowrap}}.s[open]{{padding-bottom:12px}}.s p{{margin:0 0 12px}}.s details{{border-top:1px solid var(--line)}}.s details summary{{color:var(--mute);font-size:15px;padding:11px 0}}ul{{padding-left:18px;margin:0 0 12px;font-size:15px}}a{{color:var(--link)}}
.ar{{direction:rtl;text-align:right;font-family:'Geeza Pro','Noto Naskh Arabic',serif;font-size:19px;line-height:1.9}}.say{{display:block;margin:8px 0;padding:8px 14px;border-radius:10px;background:color-mix(in srgb,#888849 16%,transparent);font-size:15px}}.say i{{display:block;font-style:normal;font-size:13px;color:var(--mute)}}.say b{{display:block;font:22px/1.7 'Geeza Pro','Noto Naskh Arabic',serif;direction:rtl;text-align:left}}blockquote{{margin:4px 0 14px;padding:12px 14px;border-left:3px solid #EDAD33;background:color-mix(in srgb,#EDAD33 9%,transparent);border-radius:0 10px 10px 0;font-size:16px}}blockquote .ar{{display:block;margin-bottom:6px}}blockquote i{{display:block;font-size:14px;color:var(--mute);margin-top:4px;font-style:normal}}</style><main><h1>Noor video scripts</h1><p>{len(A)} written, {new_n} new for you to check. Tap a title to read it. Nothing is posted until you say yes.</p>{''.join(h)}</main></html>""")
    print(len(A), 'scripts', new_n, 'new;', {d['id']: words(d) for d in A if not d.get('ok')})
