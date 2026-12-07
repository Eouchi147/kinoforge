#!/bin/bash
# assets.sh [repo]: every file of the two Busier Stories releases, one per line: id, name, updated_at, release
# (tab separated). Where a name is in both, use the row with the later updated_at.
REPO=${1:-${GH_REPO:-Eouchi147/kinoforge}}
for r in busier-stories busier-stories-2; do
  RID=$(gh api "repos/$REPO/releases/tags/$r" --jq .id 2> /dev/null) || continue
  p=1
  while :; do
    L=$(gh api "repos/$REPO/releases/$RID/assets?per_page=100&page=$p" --jq ".[] | [.id, .name, .updated_at, \"$r\"] | @tsv") || break
    [ -z "$L" ] && break
    echo "$L"; p=$((p + 1))
  done
done
