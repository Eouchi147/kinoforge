"""Real footage that may be used commercially: public domain, CC0 or CC BY only (never SA, NC or ND). Two sources: Wikimedia Commons and NASA.
Usage: python3 find.py <job.json> <out dir>. job: {"find": {"<name>": ["search words", ...]}} makes a list with pictures to choose from; {"get": {"<id>": {"url": .., "from": s, "secs": n, "credit": ..}}} cuts 1080 wide clips."""
import io, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
J = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); UA = {'User-Agent': 'FootageFinder/1.0 (generic media client)'}
def get(u, n=3):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except Exception as e: err = e; time.sleep(3 * k + 1)
    print('miss', u[:110], err); return b''
js = lambda u: json.loads(get(u) or b'{}')
def commons(q):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', generator='search', gsrnamespace=6, gsrlimit=40, gsrsearch=f'{q} filetype:video', prop='videoinfo', viprop='url|size|extmetadata|mime', viurlwidth=320))
    for p in js(u).get('query', {}).get('pages', {}).values():
        v = p['videoinfo'][0]; m = v.get('extmetadata', {}); lic = m.get('LicenseShortName', {}).get('value', '')
        if v.get('height', 0) < 1000 or not re.match(r'(?i)(public domain|cc0|cc by \d|pd)', lic) or 'sa' in lic.lower().split(): continue
        yield dict(src='commons', title=p['title'][5:], url=v['url'], thumb=v.get('thumburl'), w=v['width'], h=v['height'], secs=round(v.get('duration', 0)), lic=lic, by=re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', ''))[:80].strip(), page=v['descriptionurl'])
def nasa(q):
    for it in js('https://images-api.nasa.gov/search?' + urllib.parse.urlencode(dict(q=q, media_type='video', page_size=12))).get('collection', {}).get('items', [])[:12]:
        d = it['data'][0]; th = next((l['href'] for l in it.get('links', []) if l.get('render') == 'image'), None)
        yield dict(src='nasa', title=d['title'][:90], url=it['href'], thumb=th, w=0, h=0, secs=0, lic='NASA, public domain', by=d.get('center', 'NASA'), page='https://images.nasa.gov/details/' + d['nasa_id'])
if 'find' in J:
    from PIL import Image, ImageDraw
    for name, qs in J['find'].items():
        seen, L = set(), []
        for q in qs:
            for r in list(commons(q))[:14] + list(nasa(q))[:4 if len(qs) > 1 else 8]:
                if r['url'] not in seen: seen.add(r['url']); L.append(r)
        L = L[:40]; S = Image.new('RGB', (5 * 330, -(-len(L) // 5) * 215 or 10)); d = ImageDraw.Draw(S)
        for i, r in enumerate(L):
            try: im = Image.open(io.BytesIO(get(urllib.parse.quote(r['thumb'], safe=':/%?=&'), 2))).convert('RGB'); im.thumbnail((324, 184)); S.paste(im, (i % 5 * 330, i // 5 * 215))
            except Exception as e: pass
            d.text((i % 5 * 330 + 2, i // 5 * 215 + 186), f"{i} {r['title'][:44]}", 'white'); d.text((i % 5 * 330 + 2, i // 5 * 215 + 199), f"{r['w']}x{r['h']} {r['secs']}s {r['lic'][:20]}", '#aaa')
        S.save(f'{out}/{name}.jpg', quality=80); json.dump(L, open(f'{out}/{name}.json', 'w'), ensure_ascii=False, indent=0); print(name, len(L))
import hashlib
def fetch(u):  # one polite download per file, then cut from the disk (the archives refuse many ranged reads)
    f = '/tmp/' + hashlib.md5(u.encode()).hexdigest()
    for k in range(7):
        if os.path.exists(f + '.ok'): return f
        r = subprocess.run(['curl', '-sfL', '-A', UA['User-Agent'], '-C', '-', '-o', f, u]).returncode; print('fetch', r, u[-70:], os.path.exists(f) and os.path.getsize(f) >> 20, 'MB', flush=True)
        if r == 0: open(f + '.ok', 'w').close(); time.sleep(4); return f
        time.sleep(20 + 25 * k)
    return f
for i, c in J.get('get', {}).items():
    u = c['url'].split('?utm')[0]
    if u.endswith('collection.json') or 'images-assets' in u and u.endswith('.json'):
        fs = [f.replace('http:', 'https:') for f in json.loads(get(urllib.parse.quote(u, safe=':/%')))]; u = next((f for s in ('~orig.mp4', '~large.mp4', '~medium.mp4', '.mp4', '.mov') for f in fs if f.endswith(s)), None)
    W, H = c.get('size', [1080, 1920]); x = c.get('x', .5); cmd = ['ffmpeg', '-nostdin', '-y', '-v', 'error', '-ss', str(c.get('from', 0)), '-i', fetch(urllib.parse.quote(u, safe=':/%?=&')), '-t', str(c['secs']), '-an', '-vf', f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-ow)*{x}:(ih-oh)/2,fps=30,format=yuv420p", '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', f'{out}/{i}.mp4']
    print(i, subprocess.run(cmd).returncode, u); subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', f'{out}/{i}.mp4', '-vf', 'fps=1,scale=216:-1,tile=6x1', '-frames:v', '1', f'{out}/{i}.jpg'])
if 'get' in J: json.dump({k: v.get('credit', '') for k, v in J['get'].items()}, open(f'{out}/credits.json', 'w'), ensure_ascii=False, indent=1)
