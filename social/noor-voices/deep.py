"""Voice F as Sam chose it on 23 Dec 2026 ("1. Deeper"): a little lower and slower, close and firm. deep.py [text id prefix]: every take <id>__f becomes <id>__fd, its word times moved with it.
A take whose deeper copy is there and says the same words is left alone. Only the .json is kept in git: the .mp3 comes back by running this again."""
import glob, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)) + '/takes'; K = 1 / (.91 * 1.05)
FX = 'highpass=f=45,equalizer=f=120:t=q:w=0.9:g=2.5,equalizer=f=320:t=q:w=1.2:g=-2,highshelf=f=4500:g=3,acompressor=threshold=-24dB:ratio=3:attack=8:release=140:makeup=2'
def one(p):
    q = p[:-6] + 'fd.json'; j = json.load(open(p))
    if os.path.exists(q) and os.path.exists(q[:-4] + 'mp3') and json.load(open(q))['text'] == j['text'] and os.path.getmtime(q) >= os.path.getmtime(p[:-4] + 'mp3'): return 0
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', p[:-4] + 'mp3', '-ac', '1', '-af', f'aresample=48000,asetrate=48000*0.91,aresample=48000,atempo=1.05,{FX}', '-ar', '48000', '-b:a', '192k', q[:-4] + 'mp3'], check=True)
    j['duration'] = round(j['duration'] * K, 3); j['words'] = [[round(a * K, 3), round(b * K, 3), w] for a, b, w in j['words']]; j['voice'] = 'fd'; json.dump(j, open(q, 'w'), ensure_ascii=False); return 1
with ThreadPoolExecutor(4) as T: print(sum(T.map(one, sorted(glob.glob(f'{H}/{sys.argv[1] if len(sys.argv) > 1 else ""}*__f.json')))), 'made')
