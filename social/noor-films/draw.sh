#!/bin/bash
# draw.sh <engine> <film> <out.mp4> [processes]: the older 2D engines (creations, montage, story, kalima) and the quiz of Myth or Truth, drawn in pieces side by side and joined without loss. The length comes from the film's own times.
set -e; e=$1; f=$2; o=$(realpath -m "$3"); p=${4:-4}; cd "$(dirname "$(realpath "$0")")/../noor-$([ $e = quiz ] && echo films || echo $e)"; d=$(mktemp -d); trap 'rm -rf "$d"' EXIT; . "../noor-films/waits.sh" "$e" "$f"
case $e in
  creations | tales) n=$(python3 -c "import re; print(round(float(re.search(r'END = ([0-9.]+)', open('$f-time.js').read())[1]) * 30))"); go() { PAGE=$f.html node render.cjs "$@"; }
    [ $e = creations ] || grep -qE 'recorded ([0-9]+) of \1$' $f-time.js || { echo "$f: a line has no voice yet"; exit 1; } ;;
  quiz) mkdir -p "$d/q"; python3 build.py $f a ../noor-voices/takes "$d/q" > /dev/null; n=$(python3 -c "import json, math; F = json.load(open('$d/q/$f.json')); print(math.ceil(F['dur'] * F['fps']))"); go() { node render.mjs "$d/q/$f.json" "$d/q" piece "$2-$3" "$1"; } ;;
  montage | story) n=$(python3 -c "import json; print(round(json.load(open('time-$f.json'))['end'] * 24))"); go() { python3 $f.py "$@"; } ;;
  kalima) python3 film.py $f > "$d/t"; cat "$d/t"; awk '/ recorded /{for (i = 1; i < NF; i++) if ($i == "recorded") exit $(i + 1) != $(i + 3)}' "$d/t" || { echo "$f: a line has no voice yet"; exit 1; }  # its times come from the voices as they are now, never from an older guess
    n=$(python3 -c "import json; print(round(json.load(open('films/$f.json'))['total'] * 30))"); go() { python3 write.py films/$f.json "$@"; } ;;
esac
case $e in montage | story) n=$((n + $(longer 24))) ;; *) n=$((n + $(longer 30))) ;; esac  # a verse with another reciter: the picture waits for him
have() { ffmpeg -nostdin -v error -i "$1" -map 0:v -c copy -f framecrc - 2> /dev/null | grep -vc "^#" || true; }
piece() { local i k; for i in 1 2 3; do rm -f "$1"; go "$1" "$2" "$3" < /dev/null || true; k=$([ -s "$1" ] && have "$1" || echo 0); [ "$k" = $(($3 - $2)) ] && return 0; echo "$1: $k of $(($3 - $2)) pictures, try $i"; done; rm -f "$1"; }  # a browser that dies leaves a short piece: it is drawn again, never joined short
if [ -s "../noor-films/parts/$e-$f.json" ]; then  # only the changed stretches are drawn, the rest is cut from the old film (noor-films/parts.py)
  P=$(realpath "../noor-films/parts/$e-$f.json"); q() { python3 -c "import json, sys; P = json.load(open('$P')); $1"; }
  m=$(q 'print(P["frames"])'); [ $((n - m)) -ge -3 ] && [ $((n - m)) -le 3 ] || { echo "$f: $n frames, the plan says $m"; exit 1; }
  curl -sfL --retry 5 -o "$d/old.mp4" "${OLD:-https://github.com/Eouchi147/kinoforge/releases/download/noor-videos}/$(q 'print(P["from"])')"; c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$d/old.mp4" 2> /dev/null | tr -d ,) || c=; [ -z "$c" ] || [ "$c" = "$(q 'print(P["old"])')" ] || { echo "the old film has $c frames, not $(q 'print(P["old"])')"; exit 1; }
  q "[print(k, x + (y - x) * i // $p, x + (y - x) * (i + 1) // $p, j, i) for j, (k, x, y) in enumerate(P['cut']) if k == 'new' for i in range($p)]" > "$d/new"
  while read -r _ x y j i; do [ "$x" = "$y" ] || piece "$d/n$j-$i.mp4" "$x" "$y" < /dev/null & [ "$i" != $((p - 1)) ] || wait; done < "$d/new"; wait
  python3 - "$P" "$d" "$o" "$p" <<'Q'
import json, os, subprocess, sys
P, d, o, p = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3], int(sys.argv[4]); I, F, k = ['-i', d + '/old.mp4'], [], 0; olds = [c for c in P['cut'] if c[0] == 'old']; pad = 'scale=1080:1920,format=yuv420p,setsar=1'
L = []; i = 0
if olds: F.append(f"[0:v]fps={P['fps']},{pad},split={len(olds)}" + ''.join(f'[s{i}]' for i in range(len(olds))))  # nothing kept: the old film is not read
for j, (w, x, y) in enumerate(P['cut']):
    if w == 'old': F.append(f'[s{i}]trim=start_frame={x}:end_frame={y},setpts=PTS-STARTPTS[v{j}]'); i += 1; L.append(f'[v{j}]'); continue
    for n in range(p):
        q = f'{d}/n{j}-{n}.mp4'
        if (y - x) * n // p == (y - x) * (n + 1) // p: continue
        assert os.path.getsize(q) > 1000, q
        k += 1; I += ['-i', q]; F.append(f"[{k}:v]fps={P['fps']},{pad},setpts=PTS-STARTPTS[w{k}]"); L.append(f'[w{k}]')
F.append(''.join(L) + f'concat=n={len(L)}:v=1:a=0[o]'); subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *I, '-filter_complex', ';'.join(F), '-map', '[o]', '-an', '-frames:v', str(P['frames']), '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', o], check=True); print(o, P['frames'], 'frames,', len(olds), 'stretches from the old film')
Q
  exit 0
fi
for i in $(seq 0 $((p - 1))); do piece "$d/$i.mp4" $((n * i / p)) $((n * (i + 1) / p)) & done; wait
for i in $(seq 0 $((p - 1))); do [ -s "$d/$i.mp4" ] || { echo "piece $i is missing"; exit 1; }; echo "file $d/$i.mp4"; done > "$d/l"; ffmpeg -nostdin -v error -y -f concat -safe 0 -i "$d/l" -c copy "$o"; echo "$o $n frames"
