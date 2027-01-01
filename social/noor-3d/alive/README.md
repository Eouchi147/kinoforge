# alive: people and animals for the long films

- `bake.py` turns the free Microsoft Rocketbox figures (MIT licence, see `LICENSE-rocketbox.md`) into small files in `cast/`: men, an elder, a woman, camel, goats, sheep, donkey, horses, hens, sparrow, dressed for the time and moving.
- `hair.py` gives the two horses a loose tail and a mane (strands that follow the bones; needs the bald horse files from commit 927f2c90); run it again after a new bake of the animals.
- `cast.py` puts them in a scene: `C.add(who, move, parts, at, face, go, cloak, robe=...)`, then `C.set(t)`. Everybody faces -y at face 0.
- `wear.py` sews: turbans, cloaks (a real cloth simulation), camel loads, ropes. `town.py` builds: houses, stalls, awnings, baskets, smoke, air. `tex.py` prepares the pictures on them.
- Anybody turned to the camera wears the head cloth across the face ('veil'). Never use these figures for prophets, Companions or their families.
- Scenes: `../alive_city`, `../alive_market`, `../alive_caravan` (a thousand camels, forty riders).
- `../alive_map`: the caravan's road on an old map; heights from the open Terrain Tiles on AWS (Mapzen, SRTM and others), coloured by `paper.py`. Its last pictures melt into the first of `../alive_caravan`.
- `../alive_cut`: the edit: `cut.py all` lays voice, words, counters and names on the drawn scenes (needs them in the work folder W).
- Editing rules (Sam, 26 Dec 2026): a new picture every two to five seconds, wide to close, each cut on a word or a movement; a map or a number only where it makes the story clearer; mostly clean cuts, few special ones; no flashes, no fast zooms; a verse is one calm picture without a cut.
