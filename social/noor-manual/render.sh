#!/bin/bash
# render.sh <film.py> <out.mp4> [processes]: draws it in pieces side by side and joins them without loss
export NUMBA_NUM_THREADS=1; set -e; f=$1; o=$2; p=${3:-4}; H=$(dirname "$(realpath "$0")"); d=$(mktemp -d); n=$(python3 -c "import re,sys; print(round(float(re.search(r'TOTAL = ([\d.]+)', open(sys.argv[1]).read())[1]) * 30))" "$f")
for i in $(seq 0 $((p - 1))); do python3 "$H/manual.py" "$f" "$d/$i.mp4" $((n * i / p)) $((n * (i + 1) / p)) & done; wait
for i in $(seq 0 $((p - 1))); do [ -s "$d/$i.mp4" ] || { echo "piece $i is missing"; exit 1; }; echo "file $d/$i.mp4"; done > "$d/l"; ffmpeg -v error -y -f concat -safe 0 -i "$d/l" -c copy "$o"; echo "$o $n frames"
