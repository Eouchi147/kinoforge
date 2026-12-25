#!/bin/bash
# draw.sh <engine> <film> <out.mp4> [processes]: the four older 2D engines (creations, montage, story, kalima), drawn in pieces side by side and joined without loss. The length comes from the film's own times.
set -e; e=$1; f=$2; o=$(realpath -m "$3"); p=${4:-4}; cd "$(dirname "$(realpath "$0")")/../noor-$e"; d=$(mktemp -d)
case $e in
  creations) n=$(python3 -c "import re; print(round(float(re.search(r'END = ([0-9.]+)', open('$f-time.js').read())[1]) * 30))"); go() { PAGE=$f.html node render.cjs "$@"; } ;;
  montage | story) n=$(python3 -c "import json; print(round(json.load(open('time-$f.json'))['end'] * 24))"); go() { python3 $f.py "$@"; } ;;
  kalima) n=$(python3 -c "import json; print(round(json.load(open('films/$f.json'))['total'] * 30))"); go() { python3 write.py films/$f.json "$@"; } ;;
esac
for i in $(seq 0 $((p - 1))); do go "$d/$i.mp4" $((n * i / p)) $((n * (i + 1) / p)) & done; wait
for i in $(seq 0 $((p - 1))); do [ -s "$d/$i.mp4" ] || { echo "piece $i is missing"; exit 1; }; echo "file $d/$i.mp4"; done > "$d/l"; ffmpeg -nostdin -v error -y -f concat -safe 0 -i "$d/l" -c copy "$o"; echo "$o $n frames"
