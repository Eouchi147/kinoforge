# . waits.sh <engine> <film>: when a film has another reciter now, its picture waits for him (noor-films/clock.py); longer <pictures a second> = how many pictures more
_w="$(dirname "$(realpath "${BASH_SOURCE[0]}")")/warp/$1-$2.json"; if [ -f "$_w" ]; then export WARP="$(python3 -c "import json, sys; print(json.dumps(json.load(open(sys.argv[1]))['warp']))" "$_w")"; fi
longer() { python3 -c "import json, os, sys; z = json.loads(os.environ.get('WARP') or '[]'); print(round((z[-1][0] - z[-1][1]) * float(sys.argv[1])) if z else 0)" "$1"; }
