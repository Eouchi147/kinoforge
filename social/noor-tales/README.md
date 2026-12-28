# The Story: painted storybook films

The look Sam approved on 28 Dec 2026 for every film of the series The Story (1080 x 1920, 30 pictures a second,
drawn on a canvas by our own code, nothing generated). 40 films: `pot` (the pilot) and the 39 in `stories-1.txt`
and `stories-2.txt`.

## From a text to a film
1. The text: one block per film in `stories-*.txt`; `python3 write.py` turns the blocks into
   `../noor-films/scripts/story-<film>.json` (English, Arabic subtitles, sources, the verse and its place).
   Every text follows the clear way of telling: the first lines say when, where and who; everybody has a name or one
   fixed title; at most four people; one event per sentence; the last lines say what it means.
2. The voices: takes `tale-<film>-fNN`, voice f, then `../noor-voices/deep.py tale-<film>` (writes `__fd`).
3. `python3 tale.py <film> [-v]` writes `<film>-time.js` (every line and word with its second) and `<film>.html`.
   Without recordings it guesses the speed. `-v` also prints the voice layout for the sound. The recitation comes from
   `$RECITE` (`<reciter>-SSSAAA.mp3`, `$RECITER`, default aaqib) and stands alone: no narrator, no sound under it.
4. `NODE_PATH=$(npm root -g) PAGE=<film>.html node render.cjs still out.jpg 3 12 40` gives stills, `render.cjs` without
   `still` the film (four processes, about three minutes for 90 seconds).
   For the shelf the farm draws it: commit `<film>-time.js` and push `../noor-films/draw.json` with `["tales", "<film>"]`;
   it refuses a film with a line that is not recorded yet and brings back `drawn-tales-<film>.mp4`.
5. The sound: background `voices` or `strings`, three or four of the ten dry sounds, silence under the verse.

## Files
| File | What |
| --- | --- |
| `kit.js`, `talekit.js` | paint, people, houses, name plates, captions, the shots |
| `world.js` | skies, lands, Makkah, Madinah, sea, weather, trees |
| `things.js` | halls, caves, gardens, tools, crowds, soldiers, today's city |
| `beasts.js`, `camelkit.js` | cows, sheep, donkeys, elephant, birds, riders, camels |
| `<film>.js` | the shots of one film: `S(beat, line, draw, [camera])`, `SW` at a word, `SV` for the verse |

## Rules that are easy to miss
- Prophets, angels, Companions and their families are never drawn, not as a shadow or a thing that stands for them.
  They get a name plate over a place. No drawn person stands near such a plate: a viewer would take them for that person.
- No lone lamp, open bright door, empty seat, walking stick, shoe or footprint under a line about them.
- Name plates stay clear of heads, houses and captions; things that matter stay above y 1240.
- Low houses shrink their windows by themselves (`house` in `talekit.js`); `f` in `LAND_` draws on the ground, `f0`
  behind the near hills.
