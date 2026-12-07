#!/bin/bash
# put.sh <file>...: publish files to the Busier Stories releases (needs GH_TOKEN and GH_REPO).
# A GitHub release holds 1000 files at most and "busier-stories" reached that on 7 Dec 2026, so a name that is
# not already there goes to "busier-stories-2". A name lives in one release only: if it is in the second it is
# replaced there; otherwise the first is tried (a name it already holds is replaced), then the second.
# To find a file afterwards use lib/assets.sh, which lists both releases.
set -u
NOTES="Busier Stories: narrated true-story videos (9:16) rendered in code. Waiting for Sam's approval; nothing here is posted automatically."
for r in busier-stories busier-stories-2; do
  gh release view "$r" > /dev/null 2>&1 || gh release create "$r" --title "$r" --notes "$NOTES" || true
done
RID=$(gh api "repos/$GH_REPO/releases/tags/busier-stories-2" --jq .id)
IN2=""; p=1
while :; do
  L=$(gh api "repos/$GH_REPO/releases/$RID/assets?per_page=100&page=$p" --jq '.[].name') || break
  [ -z "$L" ] && break
  IN2="$IN2"$'\n'"$L"; p=$((p + 1))
done
rc=0
for f in "$@"; do
  [ -f "$f" ] || continue
  n=$(basename "$f")
  if printf '%s\n' "$IN2" | grep -qxF "$n"; then
    gh release upload busier-stories-2 "$f" --clobber || rc=1
  elif gh release upload busier-stories "$f" --clobber 2> put.err; then
    :
  else
    echo "busier-stories did not take $n ($(tr '\n' ' ' < put.err)); sending it to busier-stories-2"
    gh release upload busier-stories-2 "$f" --clobber || rc=1
  fi
done
rm -f put.err
exit $rc
