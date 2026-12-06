"""Voice audition: read one story with several text-to-speech models through OpenRouter, so Sam can pick by ear.
Usage: python3 audition.py <audition.json> <out dir>
The key comes from the environment (OPENROUTER_API_KEY, a GitHub secret); it is never printed or written.

audition.json:
  { "story": "dominos",            story folder under stories/
    "beats": [0, 1, 5, 6],         optional: only these beats (default: all)
    "probe": ["/models?output_modalities=speech"],   optional read-only API paths to save in probe.json
    "list": true,                  also write models.json: every speech model OpenRouter lists, with its voices
    "auto_free": 2,                try every model whose id ends with ":free", with up to N of its voices
    "paid": false,                 paid takes run only when this is true
    "cap_usd": 1.0,                hard cap: the paid takes' estimated cost must fit, or nothing paid runs
    "takes": [ { "label": "eleven-v4-george", "model": "elevenlabs/eleven-v4", "voice": "george",
                 "usd_per_m_chars": 80, "pause": "[pause]", "format": "mp3", "extra": {} } ] }
"narrator": "a" on a take uses a narrator Sam picked (../voices.json: model, voice, format, respellings, voice reference).
"replace": {"Busier": "Bizzy er"} on a take respells words in the spoken text (pronunciation tests).
"format": "pcm" is raw 16-bit mono at "pcm_rate" (default 24000; HeyGen's free voice sends 44100).
A take with "usd_per_m_chars" or "est_usd" is a paid take. Results: <label>.mp3 (or .wav) and report.json.
"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error

API = 'https://openrouter.ai/api/v1'
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
KEY = os.environ.get('OPENROUTER_API_KEY', '')
here = os.path.dirname(os.path.abspath(__file__))
story = json.load(open(os.path.join(here, '..', 'stories', cfg['story'], 'script.json')))


def spoken(pause, repl=None):
    beats = story['beats']
    if cfg.get('beats') is not None: beats = [beats[i] for i in cfg['beats']]
    lines = []
    for b in beats:
        t = re.sub(r'\{[^|}]*\|([^}]*)\}', r'\1', b['say'])
        t = re.sub(r'\s*//\s*', ' ' + pause + ' ' if pause else ' ', t)
        for k, v in (repl or {}).items(): t = t.replace(k, v)   # say a word another way, for this take only
        lines.append(re.sub(r'\s+', ' ', t).strip())
    return '\n\n'.join(lines)


def call(path, body=None, timeout=300):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.headers.get('Content-Type', ''), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Content-Type', ''), e.read()
    except Exception as e:  # network trouble: report it, keep going
        return 0, '', str(e).encode()


def voices_all(m):
    v = m.get('supported_voices') or (m.get('architecture') or {}).get('supported_voices') or []
    names = []
    for x in v:
        if isinstance(x, str): names.append(x)
        elif isinstance(x, dict): names.append(x.get('id') or x.get('name') or x.get('voice') or '')
    return [n for n in names if n]


def voices_of(m):
    names = voices_all(m)
    en = [n for n in names if re.search(r'(^|[^a-z])en[-_]', n.lower())]
    return en or names


def clean(raw):  # an error body may carry the account's id: keep it out of public files and logs
    return re.sub(r'"user_id"\s*:\s*"[^"]*"', '"user_id":"(removed)"', raw[:400].decode('utf-8', 'replace'))


report = {'story': cfg['story'], 'takes': [], 'skipped': []}
NARR = json.load(open(os.path.join(here, '..', 'voices.json')))
takes = [dict(NARR[t['narrator']], **t) if t.get('narrator') else t for t in cfg.get('takes', [])]   # a picked narrator's settings

if cfg.get('probe'):  # read-only looks at the API (which models and voices exist); costs nothing
    probes = {}
    for path in cfg['probe']:
        if not path.startswith('/models'): print('probe refused (models only):', path); continue
        st, ct, raw = call(path, timeout=60)
        probes[path] = {'status': st, 'bytes': len(raw), 'body': raw[:int(cfg.get('probe_bytes', 6000))].decode('utf-8', 'replace')}
        print('probe', path, st, len(raw))
    json.dump(probes, open(os.path.join(out, 'probe.json'), 'w'), indent=1)

if cfg.get('list') or cfg.get('auto_free'):
    st, ct, raw = call('/models?output_modalities=speech', timeout=60)
    models = []
    if st == 200:
        models = json.loads(raw).get('data', [])
    else:
        report['models_error'] = [st, raw[:300].decode('utf-8', 'replace')]
    slim = [{'id': m.get('id'), 'name': m.get('name'), 'pricing': m.get('pricing'), 'voices': voices_all(m),
             'description': (m.get('description') or '')[:400]} for m in models]
    json.dump(slim, open(os.path.join(out, 'models.json'), 'w'), indent=1)
    print('speech models listed:', len(models))
    for m in slim:
        print(' ', m['id'], '|', json.dumps(m['pricing'])[:120], '| voices:', len(m['voices']))
    n = int(cfg.get('auto_free') or 0)
    if n:
        for m in models:
            if not m.get('id', '').endswith(':free'): continue
            vs = voices_of(m)[:n] or [None]
            for v in vs:
                lab = re.sub(r'[^a-z0-9]+', '-', (m['id'].split('/')[-1].replace(':free', '') + '-' + (v or 'default')).lower()).strip('-')
                takes.append({'label': 'free-' + lab, 'model': m['id'], 'voice': v})


def est(t, chars):
    if 'est_usd' in t: return float(t['est_usd'])
    if 'usd_per_m_chars' in t: return chars * float(t['usd_per_m_chars']) / 1e6
    return 0.0


plan, total = [], 0.0
for t in takes:
    text = spoken(t.get('pause', ''), t.get('replace'))
    c = est(t, len(text))
    if c > 0 and not cfg.get('paid'):
        report['skipped'].append({'label': t['label'], 'why': 'paid take, audition is free only', 'est_usd': round(c, 4)}); continue
    total += c; plan.append((t, text, c))
cap = float(cfg.get('cap_usd', 0))
if total > cap + 1e-9:
    print(f'OverBudget: estimated US${total:.3f} is over the cap US${cap:.2f}; paid takes dropped')
    report['over_budget'] = {'est_usd': round(total, 4), 'cap_usd': cap}
    for t, text, c in plan:
        if c > 0: report['skipped'].append({'label': t['label'], 'why': 'over the cap', 'est_usd': round(c, 4)})
    plan = [p for p in plan if p[2] == 0]; total = 0.0
report['est_usd'] = round(total, 4)

if plan and not KEY:
    print('no OPENROUTER_API_KEY in the environment: nothing can be voiced'); report['error'] = 'no key'; plan = []

for t, text, c in plan:
    fmt = t.get('format', 'mp3')
    body = {'model': t['model'], 'input': text, 'response_format': fmt}
    if t.get('voice'): body['voice'] = t['voice']
    if t.get('ref_audio'):   # voice reference: the model reads in the voice of this clip (its words in ref_text)
        import base64
        clip = base64.b64encode(open(os.path.join(here, '..', t['ref_audio']), 'rb').read()).decode()
        body['input_references'] = [{'type': 'input_audio', 'input_audio': {'data': 'data:audio/mpeg;base64,' + clip}},
                                    {'type': 'text', 'text': t['ref_text']}]
    body.update(t.get('extra') or {})
    t0 = time.time(); st, ct, raw = call('/audio/speech', body)
    rec = {'label': t['label'], 'model': t['model'], 'voice': t.get('voice'), 'chars': len(text), 'est_usd': round(c, 4),
           'status': st, 'seconds_to_make': round(time.time() - t0, 1)}
    if st == 200 and len(raw) > 2000 and 'json' not in ct:
        if fmt == 'pcm':
            p = os.path.join(out, t['label'] + '.wav')
            subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(t.get('pcm_rate', 24000)), '-ac', '1', '-i', 'pipe:0', p], input=raw, check=False)
        else:
            p = os.path.join(out, t['label'] + '.' + fmt); open(p, 'wb').write(raw)
        d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip()
        rec['file'] = os.path.basename(p); rec['duration'] = float(d) if d else None
        print('ok  ', t['label'], rec['duration'], 's')
    else:
        rec['error'] = clean(raw)
        print('FAIL', t['label'], st, rec['error'][:200])
    report['takes'].append(rec)

json.dump(report, open(os.path.join(out, 'report.json'), 'w'), indent=1)
print(json.dumps({k: report[k] for k in ('est_usd', 'skipped') if k in report}))
