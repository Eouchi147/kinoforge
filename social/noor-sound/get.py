"""Fetches real recorded sounds that are free for any use, on a runner. Kenney packs are CC0. Commons files are taken only when public domain or CC0. Usage: get.py want.json out"""
import io, json, os, re, sys, time, urllib.parse, urllib.request, zipfile
W = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); log = []; UA = {'User-Agent': 'Mozilla/5.0 (free film sound)'}
def rd(u, t=90): time.sleep(1); return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read()
for k in W.get('kenney', []):
    try:
        h = rd(f'https://kenney.nl/assets/{k}').decode('utf8', 'ignore'); z = urllib.parse.urljoin('https://kenney.nl/', re.search(r"[^\"'\s=]+\.zip", h).group(0)); Z = zipfile.ZipFile(io.BytesIO(rd(z)))
        for n in Z.namelist():
            if n.lower().endswith(('.ogg', '.wav')): p = f'{out}/{k}/{os.path.basename(n)}'; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(Z.read(n))
        log.append(f'ok {k} {z}')
    except Exception as e: log.append(f'no {k} {e}')
for k in W.get('oga', []):
    try:
        h = rd(f'https://opengameart.org/content/{k}').decode('utf8', 'ignore'); cc0 = 'CC0' in h
        for z in sorted(set(re.findall(r'https?://opengameart\.org/sites/default/files/[^"\']+\.(?:zip|ogg|wav|flac|mp3)', h)))[:4]:
            b = rd(z); os.makedirs(f'{out}/{k}', exist_ok=True); log.append(f'ok {k} cc0={cc0} {len(b)} {z}')
            if not cc0: continue
            if z.endswith('.zip'):
                Z = zipfile.ZipFile(io.BytesIO(b))
                for n in Z.namelist():
                    if n.lower().endswith(('.ogg', '.wav', '.flac', '.mp3')) and Z.getinfo(n).file_size < 9e6: open(f'{out}/{k}/{os.path.basename(n)}', 'wb').write(Z.read(n))
            elif len(b) < 2e7: open(f'{out}/{k}/{os.path.basename(z)}', 'wb').write(b)
    except Exception as e: log.append(f'no {k} {e}')
for name, q in W.get('commons', {}).items():
    try:
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', generator='search', gsrnamespace=6, gsrlimit=15, gsrsearch=q + ' filetype:audio', prop='imageinfo', iiprop='url|size|extmetadata')); P = json.loads(rd(u)).get('query', {}).get('pages', {}).values(); n = 0
        for p in sorted(P, key=lambda p: p['index']):
            i = p['imageinfo'][0]; l = i['extmetadata'].get('LicenseShortName', {}).get('value', ''); ok = re.search(r'CC0|public domain', l, re.I) and i['size'] < 25e6; log.append(f"{'ok' if ok else '--'} {name} | {p['title']} | {l} | {i['size']} | {i['descriptionurl']}")
            if ok and n < 4: n += 1; open(f"{out}/{name}-{n}{os.path.splitext(urllib.parse.urlparse(i['url']).path)[1]}", 'wb').write(rd(i['url']))
    except Exception as e: log.append(f'no {name} {e}')
open(f'{out}/log.txt', 'w').write('\n'.join(log))
