"""Fetches CC0 photoscanned rock (polyhaven.com, free for any use) on a runner and keeps it next to the scenes. Usage: get.py want.json out"""
import json, os, sys, time, urllib.request
W = json.load(open(sys.argv[1])); out = sys.argv[2]; R = 'https://dl.polyhaven.org/file/ph-assets/'; log = []
def get(u, p):
    if os.path.exists(p): return True
    try: d = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (free film assets)'}), timeout=60).read(); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(d); log.append(f'ok {len(d)} {u}'); return True
    except Exception as e: log.append(f'no {e} {u}'); return False
    finally: time.sleep(.4)
for n in W.get('textures', []):
    for m in ('diff', 'nor_gl', 'disp', 'rough'): get(f'{R}Textures/jpg/2k/{n}/{n}_{m}_2k.jpg', f'{out}/{n}/{m}.jpg')
for n in W.get('models', []):
    r = '2k'
    if not get(f'{R}Models/gltf/{r}/{n}/{n}_{r}.gltf', f'{out}/{n}/{n}.gltf'): continue
    g = json.load(open(f'{out}/{n}/{n}.gltf'))
    for b in g['buffers']: any(get(f'{R}Models/gltf/{q}/{n}/{b["uri"]}', f'{out}/{n}/{b["uri"]}') for q in ('8k', '4k', r))
    for i in g.get('images', []): any(get(u, f'{out}/{n}/{i["uri"]}') for u in (f'{R}Models/jpg/{r}/{n}/{os.path.basename(i["uri"])}', f'{R}Models/gltf/{r}/{n}/{i["uri"]}'))
for n in W.get('skies', []): get(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/{n}_4k.hdr', f'{out}/skies/{n}.hdr')
open(f'{out}/log.txt', 'w').write('\n'.join(log)); print('\n'.join(log))
