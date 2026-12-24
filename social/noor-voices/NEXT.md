# The next recording
- Tonight's list is ready: `next/27-night-one.json` (600 lines, made by `night.py` from the corrected scripts). To start it after 00:00 UTC: copy it to `jobs/27-night-one.json` and push. Files `23` to `26` in `jobs/` are replaced by it; do not push them again.
- The night after: `python3 night.py next/28-night-two.json 600` (it lists only what is still missing), copy, push.
- After a recording: `python3 deep.py` for every film read by voice F, and look for lines whose `heard` is far from their `text`.
- All corrections of 24 Dec are in the scripts themselves (`../noor-films/scripts/src`), so nothing has to be changed by hand any more. The AI voice never says words of the Qur'an in Arabic; a real reciter reads them.
