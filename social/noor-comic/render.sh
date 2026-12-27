#!/bin/bash
# render.sh <film.py> <out.mp4> [processes]: films every panel as ink, then draws the comic page in pieces side by side and joins them without loss (K: how large the panels are filmed)
export NUMBA_NUM_THREADS=1; set -e; f=$(realpath "$1"); o=$(realpath -m "$2"); p=${3:-4}; cd "$(dirname "$(realpath "$0")")"; d=$(mktemp -d); mkdir "$d/ink"; . ../noor-films/waits.sh comic "$(basename "${f%.*}")"
if [ "$(basename "$f")" = well.py ]; then  # the first comic keeps its own page and its own times: shoot.py films its panels, page.py draws the page
  for q in "road drink lick deep pant" "rim rest mouth" "leave" "again"; do for k in $q; do python3 shoot.py "$f" $k "$d/ink" all "${K:-.75}" --ink; done > "$d/ink-${q%% *}.log" 2>&1 < /dev/null & done; wait; n=$(python3 -c "import page, sys; print(round(page.load(sys.argv[1]).TOTAL * page.FPS))" "$f"); n=$((n + $(longer 24)))
  python3 - "$f" "$d/ink" <<'P'
import sys; from pathlib import Path; import page
for k, v in page.load(sys.argv[1]).SHOTS.items(): b = len(list(Path(sys.argv[2]).glob(k + '-*.png'))); assert b == round(v[2] * 12), f'{k}: {b} pictures of {round(v[2] * 12)}'
P
  for i in $(seq 0 $((p - 1))); do python3 page.py "$f" "$d/ink" "$d/$i.mp4" $((n * i / p)) $((n * (i + 1) / p)) > "$d/$i.log" 2>&1 & done; wait
  for i in $(seq 0 $((p - 1))); do [ -s "$d/$i.mp4" ] || { echo "piece $i is missing"; tail -3 "$d/$i.log"; exit 1; }; echo "file $d/$i.mp4"; done > "$d/l"; ffmpeg -v error -y -f concat -safe 0 -i "$d/l" -c copy "$o"; rm -r "$d"; exit 0
fi
python3 story.py "$f" - plan 2> /dev/null | tail -1 > "$d/plan.json"; n=$(python3 story.py "$f" - plan 2>&1 > /dev/null | sed -n 's/^total \([0-9.]*\) .*/\1/p' | python3 -c "print(round(float(input()) * 24))"); n=$((n + $(longer 24)))
python3 - "$d/plan.json" > "$d/two" <<'P'
import json, sys
D = json.load(open(sys.argv[1])); q = [[0, []], [0, []]]  # two cameras at work, each with about the same number of seconds
for k, v in sorted(D.items(), key=lambda x: -x[1][2]): a = min(q, key=lambda x: x[0]); a[0] += v[2]; a[1].append(k)
print(*(' '.join(x[1]) for x in q), sep='\n')
P
while read -r l; do python3 ink3d.py "$f" "$d/ink" $l --k "${K:-.75}" > "$d/ink-${l%% *}.log" 2>&1 < /dev/null & done < "$d/two"; wait; grep -h 'pictures\|Error' "$d"/ink-*.log
python3 - "$d/plan.json" "$d/ink" "$f" <<'P'
import json, sys; from pathlib import Path
sys.argv[1:] = [sys.argv[1], sys.argv[2], sys.argv[3]]; import ink3d; D = json.load(open(sys.argv[1])); ink3d.F = ink3d.load(sys.argv[3])
for k, v in D.items():
    a, b = len(range(0, max(1, round(v[2] * 12)), ink3d.inkkit.PANELS[k]['step'])), len(list(Path(sys.argv[2]).glob(k + '-*.png'))); assert a == b, f'{k}: {b} pictures of {a}'
P
for i in $(seq 0 $((p - 1))); do python3 story.py "$f" "$d/ink" "$d/$i.mp4" $((n * i / p)) $((n * (i + 1) / p)) > "$d/$i.log" 2>&1 & done; wait
for i in $(seq 0 $((p - 1))); do [ -s "$d/$i.mp4" ] || { echo "piece $i is missing"; tail -3 "$d/$i.log"; exit 1; }; k=$(ffmpeg -nostdin -v error -i "$d/$i.mp4" -map 0:v -c copy -f framecrc - | grep -vc "^#"); [ "$k" = $((n * (i + 1) / p - n * i / p)) ] || { echo "piece $i has only $k pictures"; exit 1; }; echo "file $d/$i.mp4"; done > "$d/l"; ffmpeg -v error -y -f concat -safe 0 -i "$d/l" -c copy "$o"; echo "$o $n frames"
