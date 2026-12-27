#!/bin/bash
# keep.sh <folder of takes> <branch> <run id>: commit takes to the tip of the branch, also when others pushed to it meanwhile.
# Always starts again from the newest tip with depth 1. "git pull --rebase" in a shallow checkout fetches the whole history and hung for 10 minutes (27 Dec 2026).
set -e; N=$(realpath "$1"); B=$2; T=social/busier-stories/rc/takes
ls "$N"/*.mp3 > /dev/null || { echo '::error::no takes to keep'; exit 1; }
git config user.name 'github-actions[bot]'; git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
for k in 1 2 3 4 5; do
  git fetch -q --depth=1 origin "$B"; git checkout -q -f --detach FETCH_HEAD; mkdir -p $T; cp "$N"/*.mp3 $T/; git add $T
  git diff --cached --quiet && { echo 'already kept'; exit 0; }
  git commit -qm "Voice takes of run $3"; git push -q origin "HEAD:refs/heads/$B" && { ls "$N"; exit 0; }; sleep $((k * 5))
done; exit 1
