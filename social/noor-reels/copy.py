#!/usr/bin/env python3
"""Copy the older NOOR reels into this repository's releases.

files.tsv lists every file: release tag, name, size, sha256. Each one is
downloaded from the noor repository, checked against that sha256, and put on
the release of the same tag here, so only the repository name in its address
changes. A file already here with the right sha256 is skipped, so a run that
stopped can simply be started again. Nothing is ever deleted.

    GH_TOKEN=... python3 copy.py          copy what is missing
    GH_TOKEN=... python3 copy.py --check  only compare what is here with the list
"""
import hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "https://github.com/Eouchi147/noor/releases/download/"
REPO = os.environ.get("GITHUB_REPOSITORY", "Eouchi147/kinoforge")
API = "https://api.github.com/repos/" + REPO
UP = "https://uploads.github.com/repos/" + REPO
# GitHub allows about 500 uploads an hour, and the film farm shares them
PACE = 8.0


def call(method, url, data=None, ctype="application/json", tries=6):
    for n in range(tries):
        req = urllib.request.Request(url, data=data, method=method, headers={
            "Authorization": "Bearer " + os.environ["GH_TOKEN"], "Content-Type": ctype,
            "Accept": "application/vnd.github+json", "User-Agent": "noor-reels"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (404, 422):
                return e.code, e.read()[:300]
            wait = int(e.headers.get("Retry-After") or 0) or 60 * (n + 1)
            print("  %s, waiting %d s" % (e.code, wait), flush=True)
        except OSError as e:
            wait = 20 * (n + 1)
            print("  %s, waiting %d s" % (e, wait), flush=True)
        time.sleep(wait)
    raise SystemExit("gave up on %s %s" % (method, url))


def fetch(url, tries=5):
    for n in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return r.read()
        except OSError as e:
            print("  %s: %s" % (url, e), flush=True)
            time.sleep(15 * (n + 1))
    return b""


def release(tag, make):
    st, j = call("GET", API + "/releases/tags/" + tag)
    if st == 404 and make:
        kind = tag.split("-", 1)[1]
        st, j = call("POST", API + "/releases", json.dumps({
            "tag_name": tag, "target_commitish": "main", "name": "Noor reels: " + kind,
            "body": "The older %s reels of NOOR Codex of Light. The site plays them from here: do not remove." % kind,
            "make_latest": "false"}).encode())
    return j["id"] if st in (200, 201) else None


def present(rid):
    out, page = {}, 1
    while rid:
        _, j = call("GET", "%s/releases/%d/assets?per_page=100&page=%d" % (API, rid, page))
        out.update({a["name"]: a.get("digest") for a in j if a["state"] == "uploaded"})
        if len(j) < 100:
            break
        page += 1
    return out


def main():
    check = "--check" in sys.argv
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "files.tsv"), encoding="utf-8")]
    bad, done, last = [], 0, 0.0
    for tag in sorted({r[0] for r in rows}):
        rid = release(tag, not check)
        here = present(rid)
        for _, name, size, sha in [r for r in rows if r[0] == tag]:
            if here.get(name) == sha:
                done += 1
                continue
            if check or name in here:
                bad.append(tag + "/" + name)
                continue
            data = fetch(SRC + tag + "/" + name)
            if "sha256:" + hashlib.sha256(data).hexdigest() != sha:
                bad.append(tag + "/" + name)
                continue
            time.sleep(max(0, PACE - (time.time() - last)))
            last = time.time()
            st, j = call("POST", "%s/releases/%d/assets?%s" % (UP, rid, urllib.parse.urlencode({"name": name})),
                         data, "video/mp4" if name.endswith(".mp4") else "image/jpeg")
            if st == 201 and j.get("digest", sha) == sha:
                done += 1
            else:
                bad.append(tag + "/" + name)
            if done % 50 == 0:
                print("%d of %d" % (done, len(rows)), flush=True)
    print("%d of %d are here and identical" % (done, len(rows)))
    if bad:
        raise SystemExit("not right: " + ", ".join(bad[:40]))


main()
