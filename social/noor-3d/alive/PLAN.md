# The long films in the living look: plan (26 Dec 2026; Sam approved the look and the editing the same day)

State 27 Dec 2026: all five films are cut on paper and built (`../films/<film>.txt`, `.over.json`): The Cave 9.8 min, The Road 11.1, The Wells of Badr 9.9, The Night of Decree 10, the Eid film 2.2. The Cave is drawn on the runners, the others on the Mac (`mac.py`: The Road, Badr, Eid, Decree in this order). Finishing: `cutfilm.py <film> words | beds | sound | pic | finish | sheet`. Dates: trailer 25 Jan, The Cave 6 Feb, The Road 14 Feb, Badr 23 Feb, Decree 27 Feb, Eid 9 Mar.

Words and voices stay as they are. What changes is the picture and the edit. Rules: `README.md`.

## The trailer (43 s), picture by picture
| seconds | words | picture | set |
| --- | --- | --- | --- |
| 0.0 | It started in the dark. | Makkah at night from above the roofs: oil lamps in doorways, smoke, neighbours round a fire on a roof | city, night |
| 1.3 | With one word. | a lane at night, a man with a lamp seen from behind, light sliding along the walls | market, night |
| 3.1 | Read. | the word alone, written in ink on parchment | graphics |
| 4.4 | Then came a road, with a price on every step. | the old map, the road north, the counter "100 camels for whoever finds them", then riders fanning out over the hills | map; hunt |
| 7.4 | And a small cave, | men of Makkah climb over the rocks, from behind, spears | hunt |
| 9.0 | where one of them whispered: they will see us. | from inside the cave, low: feet pass the opening, one pair stops, dust falls. One held picture, nobody inside shown | cave, feet |
| 13.1 | Then three hundred tired people, | seventy camels resting by the wells, water skins, cooking stones, the counter "about 300"; the people are Companions and are not shown | wells |
| 15.0 | in their very first Ramadan, | the map: Badr, the year, the month | map |
| 16.6 | stood in front of an army. | a thousand men come over the dune: spears, horses, dust, sun behind them | army |
| 18.7 | And one of them prayed, until his cloak fell. | the shelter of palm branches far off at dusk, the wind in it, camp fires below; nothing that stands for a person | wells, dusk |
| 22.5 | And a night that is worth more than your whole life. | a street tonight in Ramadan: strings of lanterns, families from behind on their way to the mosque | street, Ramadan |
| 25.9 | It is coming back. | a courtyard from above: the imam alone in front, straight rows of men, rows of women behind them | courtyard |
| 28.6 | Four films. One story. | four half second pictures, each with the name of its film | all |
| 30.4 | It is how these words reached you. | a real page of the Qur'an under a reading lamp | page |
| 34.0 | This Ramadan. Turn off the light. | the lamp goes out; logo and date | graphics |

Sets ready as stills (26 Dec): city and lane at night (`alive_night`), feet at the cave (`alive_mouth`), wells by day and at dusk (`alive_wells`), army (`alive_army`), street in Ramadan (`alive_street`), courtyard (`alive_court`), map (`alive_map`). Still to build: the riders over the hills and the climb to the cave (hunt), the page under the lamp.

## The four films
- Shorter and denser: 10 to 11 minutes each instead of 13 to 16, cut from the lines already recorded, every recitation kept. About 130 pictures a film.
- A third of the pictures are maps, names, numbers and written words (cheap to draw), two thirds are living scenes.
- Sets serve several films: city by day and by night, market, lane at night, hills with flocks, house from inside (things, never the family), cave and its mountain, caravan, hunt, wells, army, palm town (Madinah), street and courtyard today.
- A verse: one calm picture, no cut, only the recitation.
- Never shown: prophets, Companions, their families, angels; no light, mat, cloak or shape that stands for one of them.

## The one-minute upright pieces (27 Dec)
One from each long film, for TikTok, Reels and Shorts, so that people find the whole film: The Cave (she covered him), The Road (one word: no), Badr (what you do when you win), Decree (what do I say?), Eid (something is missing).
`films/<film>-min.txt` says which pictures of the film they take, `films/minute.py` cuts them (with the words, the voice and the lengths to draw), `films/<film>-min.over.json` holds places, labels and sounds; then `cutfilm.py <film>-min plan | words | beds | pic | sound | finish`. The upright scenes are `tall_<film>_<scene>/`, about an hour or less each on the Mac.
`cave_home2` and `cave_street2` hold pictures of The Cave drawn once more (a second lamp, lanterns without a ring): cutfilm.py takes a picture from <scene>2 when it is there.
