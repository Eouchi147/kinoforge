# covers of the Myth or Truth films: bash quiz-covers.sh <folder of the timelines> <out folder> [film ...]
# quiz-covers.txt: film | second of the picture | the question | the same in Arabic
cd "$(dirname "$0")"; T=$1; O=$2; shift 2; export T O
grep -E "^($(IFS='|'; echo "${*:-.*}"))\|" quiz-covers.txt | tr '\n' '\0' | xargs -0 -P 3 -I{} bash -c 'IFS="|" read -r f t en ar <<< "$1"; node render.mjs "$T/myth-$f.json" "$O" cover "$t" "$en|$ar"' _ {}
