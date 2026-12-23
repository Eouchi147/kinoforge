#!/usr/bin/env python3
"""rel.py: one name for a release that can outgrow GitHub's limit of 1,000 files.

"rc-shorts" means rc-shorts, rc-shorts-2, rc-shorts-3 and so on: the next one is made when the last one is nearly full, and it is a
draft when the first one is a draft. Every name exists once in the whole family: a new file goes to the first release with room, and a
file that is already there is replaced where it is, so its address never changes.

  rel.py put <release> <file>...            save files
  rel.py get <release> <name> <folder>      fetch one file
  rel.py ls <release>                       name, size, release and address of every file
  rel.py room <release>                     how many files each release of the family holds
  rel.py selftest                           (on a runner) fills a small draft family of its own, checks it and removes it

It needs gh, and curl plus GH_TOKEN to save. Another repository: GH_REPO=owner/name."""
import json, os, re, subprocess, sys, time, urllib.parse
CAP = int(os.environ.get('REL_CAP', 960))      # below 1,000: up to 40 machines may save at the same moment


def repo(): return os.environ.get('GH_REPO') or 'Eouchi147/rc-render'


def api(path, *more, tries=4):
    for k in range(tries):
        r = subprocess.run(['gh', 'api', f'repos/{repo()}/{path}', *more], capture_output=True, text=True)
        if r.returncode == 0: return json.loads(r.stdout) if r.stdout.strip() else None
        if re.search(r'HTTP 4(04|22)', r.stderr): break
        if k < tries - 1: time.sleep(3 * (k + 1))
    raise RuntimeError(f'{path}: {r.stderr.strip()[:300]}')


def pages(path):
    out = []
    for p in range(1, 21):
        t = api(f'{path}?per_page=100&page={p}'); out += t
        if len(t) < 100: break
    return out


def family(base):
    """The releases of one family, first to last: [{id, tag, draft}]. Drafts show only with write access."""
    pat = re.compile(re.escape(base) + r'(?:-([2-9]))?$'); L = []
    for r in pages('releases'):
        m = pat.match(r['tag_name'])
        if m: L.append((int(m[1] or 1), r['id'], {'id': r['id'], 'tag': r['tag_name'], 'draft': r['draft']}))
    return [x[2] for x in sorted(L, key=lambda x: x[:2])]


def assets(base, fam=None):
    """{name: {id, size, url, tag, rel, at}} over the whole family."""
    A = {}
    for r in fam if fam is not None else family(base):
        for a in pages(f"releases/{r['id']}/assets"):
            if a['state'] == 'uploaded' and a['name'] not in A:
                A[a['name']] = {'id': a['id'], 'size': a['size'], 'url': a['browser_download_url'], 'tag': r['tag'], 'rel': r['id'], 'at': a['updated_at']}
    return A


def fetch(asset, path):
    """Save one asset of assets() to a file."""
    for k in range(4):
        with open(path, 'wb') as o:
            r = subprocess.run(['gh', 'api', '-H', 'Accept: application/octet-stream', f"repos/{repo()}/releases/assets/{asset['id']}"], stdout=o, stderr=subprocess.PIPE)
        if r.returncode == 0 and os.path.getsize(path) == asset['size']: return path
        time.sleep(3 * (k + 1))
    raise RuntimeError(f"{path}: got {os.path.getsize(path)} of {asset['size']} bytes; {r.stderr.decode()[:200]}")


def create(tag, draft):
    try: api('releases', '-X', 'POST', '-f', f'tag_name={tag}', '-f', f'name={tag}', '-F', f'draft={str(draft).lower()}', '-f', 'make_latest=false',
             '-f', f'body=More room for {re.sub("-[0-9]+$", "", tag)}: GitHub allows 1,000 files a release. Made by shorts/tools/rel.py.', tries=1)
    except RuntimeError as e: print('create', tag, e)       # another machine made it first: the caller lists the family again


def send(rid, name, path):
    """One upload. Returns 'ok', 'full' or 'exists'; raises after four failed tries."""
    url = f'https://uploads.github.com/repos/{repo()}/releases/{rid}/assets?name={urllib.parse.quote(name)}'
    for k in range(4):
        r = subprocess.run(['curl', '-sS', '--max-time', '1800', '-K', '-', '-H', 'Content-Type: application/octet-stream', '-H', 'Accept: application/vnd.github+json',
                            '-X', 'POST', '-T', path, '-w', '\n%{http_code}', url], input=f'header = "Authorization: Bearer {os.environ["GH_TOKEN"]}"\n', capture_output=True, text=True)
        body, _, code = r.stdout.rpartition('\n')
        if code == '201':
            j = json.loads(body); assert j['size'] == os.path.getsize(path) and j['state'] == 'uploaded', j
            return 'ok'
        if code == '422': return 'exists' if 'already_exists' in body else 'full'
        print(f'upload {name}: http {code} {r.stderr.strip()[:150]} {body[:150]}', flush=True); time.sleep(5 * (k + 1))
    raise RuntimeError(f'{name} could not be saved')


def put(base, path, name=None):
    """Save one file in the family; returns the tag it went to."""
    name = name or os.path.basename(path)
    for turn in range(6):
        fam = family(base)
        if not fam: create(base, base != 'films'); time.sleep(3); continue
        held = [(r, pages(f"releases/{r['id']}/assets")) for r in fam]
        old = [(r, a) for r, L in held for a in L if a['name'] == name]
        if old:
            r, a = old[0]; api(f"releases/assets/{a['id']}", '-X', 'DELETE')
        else:
            stem = name.split('.')[0]      # the files of one film stay together (film, thumbnail, chapters), as long as they fit
            r = next((r for r, L in held if len(L) < CAP + 25 and any(a['name'].split('.')[0] == stem for a in L)), None) or next((r for r, L in held if len(L) < CAP), None)
            if not r:
                n = max(int((re.search(r'-([2-9])$', x['tag'][len(base):]) or [0, 1])[1]) for x in fam) + 1
                create(f'{base}-{n}', fam[0]['draft']); time.sleep(3); continue
        s = send(r['id'], name, path)
        if s == 'ok': print(f"{name} saved in {r['tag']} ({os.path.getsize(path) / 1e6:.1f} MB)", flush=True); return r['tag']
        print(f"{name}: {r['tag']} answered {s}, trying again", flush=True); time.sleep(4)
    raise RuntimeError(f'{name} found no room in {base}')


def get(base, name, folder='.'):
    A = assets(base)
    if name not in A: raise SystemExit(f'{name} is not in {base}')
    os.makedirs(folder, exist_ok=True); return fetch(A[name], os.path.join(folder, name))


def selftest():
    global CAP
    base = f"rel-test-{os.environ.get('GITHUB_RUN_ID', int(time.time()))}x"; CAP = 2; d = '/tmp/reltest'; os.makedirs(d, exist_ok=True)
    w = lambda n, t: (open(f'{d}/{n}', 'w').write(t), f'{d}/{n}')[1]
    try:
        tags = [put(base, w(f'f{k}.txt', f'one {k}')) for k in range(5)]
        assert tags == [base, base, base + '-2', base + '-2', base + '-3'], tags
        assert put(base, w('f0.txt', 'two, longer')) == base and put(base, w('f3.txt', 'three')) == base + '-2'      # replaced in a full release
        assert put(base, w('f1.thumb.jpg', 'with f1')) == base      # beside its film
        A = assets(base); assert len(A) == 6 and all(r['draft'] for r in family(base)), A
        assert open(get(base, 'f0.txt', d + '/back')).read() == 'two, longer' and open(get(base, 'f4.txt', d + '/back')).read() == 'one 4'
        with open(f'{d}/big.mp4', 'wb') as o: [o.write(os.urandom(1 << 20)) for _ in range(600)]      # the size of a long film
        put(base, f'{d}/big.mp4'); get(base, 'big.mp4', d + '/back'); assert subprocess.run(['cmp', f'{d}/big.mp4', f'{d}/back/big.mp4']).returncode == 0
        print('selftest ok')
    finally:
        for r in family(base): api(f"releases/{r['id']}", '-X', 'DELETE')
        assert not family(base); print('test releases removed')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['put'] and len(a) > 2: [put(a[1], f) for f in a[2:]]
    elif a[:1] == ['get'] and len(a) in (3, 4): print(get(*a[1:]))
    elif a[:1] == ['ls'] and len(a) == 2: [print(n, v['size'], v['tag'], v['url'], sep='\t') for n, v in sorted(assets(a[1]).items())]
    elif a[:1] == ['room'] and len(a) == 2: [print(r['tag'], 'draft' if r['draft'] else 'public', len(pages(f"releases/{r['id']}/assets"))) for r in family(a[1])]
    elif a == ['selftest']: selftest()
    else: sys.exit(__doc__)
