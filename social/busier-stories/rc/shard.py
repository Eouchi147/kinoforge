"""Voice one share of a job list on one runner: python3 shard.py <job.json> <out dir> <share> <shares>
Uses fewer runners than one per part. Asks only for takes that are still missing, so a retry never repeats a good take,
and stops at once when the free models' daily limit is reached (every refused call would be wasted). Free models only."""
import glob, json, os, re, shutil, subprocess, sys, tempfile, time

job, out, i, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
RC = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(RC, '..', 'lib', 'audition.py')
os.makedirs(out, exist_ok=True)
left, made = [], 0


def have(part, label):
    return any(glob.glob(os.path.join(d, f'{part}__{label}.*')) for d in (out, os.path.join(RC, 'takes')))


for part in json.load(open(job))[i::n]:
    cfg = json.load(open(os.path.join(RC, part + '.json')))
    for k in range(4):
        todo = [t for t in cfg['takes'] if not have(part, t['label'])]
        if not todo: break
        if k: time.sleep(25 * k)
        tmp = tempfile.mkdtemp(); c = os.path.join(tmp, 'cfg.json')
        json.dump(dict(cfg, takes=todo, paid=False, cap_usd=0), open(c, 'w'))
        p = subprocess.run([sys.executable, AUD, c, tmp], capture_output=True, text=True)
        print(part, p.stdout.strip(), p.stderr.strip()[-600:], flush=True)
        for t in todo:
            wav, mp3 = os.path.join(tmp, t['label'] + '.wav'), os.path.join(tmp, t['label'] + '.mp3')
            to = os.path.join(out, f"{part}__{t['label']}.mp3")
            if os.path.exists(wav): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', wav, '-ac', '1', '-b:a', '112k', to], check=True); made += 1
            elif os.path.exists(mp3): shutil.move(mp3, to); made += 1
        shutil.rmtree(tmp)
        if re.search(r'FAIL .*per-day', p.stdout):
            print(f'::error::the daily limit of the free voices is reached: stopped after {made} takes'); sys.exit(1)
    left += [f"{part}__{t['label']}" for t in cfg['takes'] if not have(part, t['label'])]
print(f'share {i + 1} of {n}: {made} takes made, {len(left)} missing', *left)
sys.exit(1 if left else 0)
