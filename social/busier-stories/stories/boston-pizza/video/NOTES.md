# "The Mountie's pizza" as a 1930s rubber-hose road short

48.6 s (timeline `duration` 48.625), 1080x1920, 30 fps, three-strip colour, drawn entirely in code on a 2D canvas and
rendered with `harness/render.cjs`. Built 6 Dec 2026. Engine and helpers copied from `stories/dollar-shave/video/`
(the source is untouched): the pen (`ink.js`), the rubber-hose rig, the keyframe tracks, the word landing, the film
pass and the Busier lockup. Characters, sets, props, the stage idea and the whole choreography are new. Not rendered in
full locally (the film is rendered on GitHub). Cost: 0 USD.

## The stage idea: one road that only climbs

The dollar-shave short is a theatre of Art Deco title cards and irises; Tim Hortons is a black and white short with a
top-down map. This one is a travelling road movie told as a vertical strip of country: Edmonton in the snow at the
bottom, the Rockies above it, the Okanagan at Penticton on top, then a head office tower climbed by an outside lift.
The camera only ever goes up. Beat changes push the next scene down from above (the old one drops out of the bottom),
so the film keeps climbing. There are no title cards: every word is painted on something in the world (signposts that
spring out of the snow, hanging name boards on ropes, shop boards, mileposts, a roadside billboard on a hill, a chalk
menu board). Palette: scarlet, tomato, mozzarella, basil, pine, mountain violet, lake and sky, graded as three-strip
Technicolor (the dollar-shave film is two-strip with no blue).

## What is on screen (every time is looked up from `../timeline.json` by word and beat)

| Shot | From | What happens |
| --- | --- | --- |
| 0 hook | 0 | The parlour. Frame 0: the Mountie's first bite, the cheese string stretched from his mouth to the slice, his campaign hat in the air, eyes popping, the pie on the counter beaming. The hat lands on "first"; the string snaps and he slurps it on "pizza"; "of his life,": bliss, eyes shut, he floats, hearts. "then": pull back; the oven wakes on "helped" and pops out a little shop on "build"; "Boston" "Pizza" land on a wall board; "national chain.": the oven pops out shop after shop, they hop along the counter and out of the window, where they light up across the snowy prairie. He cheers, hat flying. |
| 1 edmonton | beat 1 (push) | The snowy street: he marches in and salutes on "officer"; a name board drops: "RCMP officer" / "Jim Treliving" on their words; the smell curls out of the door as a beckoning glove on "had", hooks his nose on "first" and floats him in; the door slams on "pizza", the window jolts, hearts out of the chimney; "Boston" "Pizza" land on the shop board in chasing bulbs; the signpost springs out of the snow on "Edmonton"; "since" "1964." swings under it; he comes out patting his belly on "open". The jalopy dozes at the curb. |
| 2 road | beat 2 | "left": he lifts his hat off and hangs it on the signpost; "force,": an apron flies out of the door and wraps him in a spin (white shirt, neckerchief, apron from here on); "and": he hops into the jalopy; it shoots off and the camera whips up through the clouds to the Rockies, landing on the "1968" milepost; the jalopy zigzags up the switchbacks; a second whip up and on "opened" the Penticton shop's shutters bang open among orchards, the lake and a sailboat; "Boston" "Pizza" land on its board; pennants pop on "franchise" and the apple trees smile; "Penticton," / "B" "C." on the signpost; he tosses dough. |
| 3 partners | beat 3 | Closer at the shop: the accountant (spectacles, green eyeshade, mustard waistcoat, garters, pencil behind his ear) walks in; he opens his ledger on "accountant,"; "George" "Melville." drop on a hanging board; they shake on "became" and a red bow ties their hands on "partners."; they hop together. |
| 4 tower | beat 4 (push) | The head office tower: "1983," on a milepost; little shops at its feet; they step into the outside lift on "bought", the gate closes on "into", it shoots up with the camera; the tower's face wakes on "parent" and beams on "company,"; a second climb to the roof; they grab the big wheel on "took" and steer on "control." (camera roll, flag flips, the tower winks). |
| 5 lesson | beat 5 (push) | The billboard on the hill: "The lesson:" / "big brands" / "are built" / "one local customer" / "at a time." land on their words; under it a giant pizza on a table fills one slice per customer (eight customers, each walks in with one slice and tosses it in, the last on "time."), then the whole pie beams. |
| 6 calls | beat 6 (push) | Penticton at dusk: the hillside houses light up and calls run down the telephone wires to the shop as bright beads from "customer"; the shop rings; it sprouts a second floor on "grow."; on "Answer" the owner appears in the door with a receiver, on "every one." he is juggling three, sweating. |
| 7 turn | "Busier" (push) | The billboard at dusk: "Busier" / "is one system" / "that does:"; its lamps switch on on "Busier". |
| 8 desk | "an" | The parlour again, a tin robot receptionist in a headset behind the counter with a small switchboard; the chalk board above carries each feature's own words, and the camera moves to each feature. "an AI receptionist answers each call": the switchboard rings and flashes, the robot pops awake on "AI", plugs the cord in on "answers" and talks. "in your business's name,": its speech bubble shows a drawing of the shop. "in your caller's own language,": three callers pop up with bubbles in three drawn scripts (Arabic-like, CJK-like, Devanagari-like strokes, no real words) and the robot answers each in the same script and colour. "and books the work,": a booking card pops on the wall, a slot is circled on "books", "Booked" lands on "work,". "day and night.": the window goes from sun to moon and stars, the room darkens, the lamp glows, "Booked" stays up. |
| 9 lockup | "busier.ca" (push) | The billboard at night under its three lamps, the valley lights twinkling: the Busier lockup lands crisp (after the film pass) and holds to the last frame (about 4.6 s); below it little shops pop up and light across the hill one at a time, a customer stepping into each; stars, moon, fireflies. |

Words on screen: Boston Pizza (hook, Edmonton, Penticton, as plain words in Bangers, no logo), RCMP officer, Jim
Treliving, Edmonton, since 1964., 1968, Penticton, B C., George Melville., 1983,, the lesson line, Busier is one system
that does:, the Busier sentence on the chalk board in its own words, Booked, the lockup. No insignia: the Mountie is a
generic cartoon in a red tunic and campaign hat, no badge, no crest. No likeness of anyone.

## How it is built

| File | Job |
| --- | --- |
| `index.html`, `main.js` | Page, fonts (Oswald, Bangers, IM Fell English, Instrument Sans), loads `../timeline.json`, the `window.KF` contract. `?mode=sheet&page=1|2` shows the model sheets. `?raw=1` skips the film pass. |
| `tl.js` | Copied unchanged: word lookup by text, beat and occurrence; throws on any word it cannot find, so a re-voice that drops a keyed word fails loudly. |
| `ink.js` | The pen (copied) with a new three-strip palette. |
| `cast.js` | The rig (copied) with new players: the Mountie (tunic or chef mode via `chef`), the accountant, customers in toques and fedoras; hats drawn alone when they fly or hang. |
| `props.js` | Effects copied (puff, impact, sparkle, speed lines, sun, moon, clouds). New: pizza with a face and missing slices, slice, cheese string, the brick oven that bakes shops, little shop, jalopy, signpost, apple tree, ledger, steering wheel, tin robot receptionist, script bubbles, booking card, heart. |
| `sets.js` | Cached watercolour paintings: the parlour and its counter, the three-storey strip (one painting function cut into three layers, so the storeys join), the tower, the billboard hill. |
| `cards.js` | Word landing, fit, the Busier lockup (copied). |
| `scene.js` | Shot table, choreography keyed to words, the pushes between beats, compositing (cels with a soft drop shadow over the paintings), the screen-space chalk board. |
| `film.js` | Gate weave, flicker, halation, grain, dust, hairs, scratches (copied), regraded for three-strip colour. The lockup runs it light. |

Drawings on twos (restarted at each shot), camera and film damage on ones. Everything seeded by frame number.

## Re-render (from the repo root)

```
OUT=<scratch dir outside the repo>
node harness/render.cjs social/busier-stories/stories/boston-pizza/video --w 1080 --h 1920 --fps 30 --jpg --out $OUT/render --mp4
cd social/busier-stories
python3 lib/finish.py $OUT/render/video.mp4 stories/boston-pizza $OUT/boston-pizza.mp4 --hi E2512F
```

Speed (measured 6 Dec, stills script that renders and encodes a JPEG like the harness): 0.28 to 0.35 s per frame at
1080x1920 (frames 0, 700, 1240: 0.279, 0.346, 0.284 s; the push frames draw two scenes and are the slowest), so
about 7 to 8 minutes for 1459 frames on one core; about 0.08 s at 540x960. Caption highlight: tomato `E2512F`.

## Weak spots (honest)

- Checked from stills at 540x960 (every beat start, mid beats, the lesson, the lockup, the last frame), a contact sheet
  at one still per 1.5 s and two 3 s motion ranges (0 to 3 s, 39.5 to 42.5 s). Never watched in real time; fast moves
  (the two whip cranes in beat 2, the lift in beat 4, the pushes) may want spacing tweaks after a viewing.
- The partners are small in the tower shot (about a fifth of the frame height in the lift), so their faces read but
  their expressions do not. The driver in the jalopy is tiny during the climb.
- The Mountie reads lanky in the Edmonton street (the rig's long hose legs); a cartoon proportion, not a likeness.
- Lower thirds are calm on purpose (road and snowbank, counter front, grass): that is the caption band and the area
  the app covers, but some frames (lesson, lockup hill) have a quiet bottom third.
- The "business's name" feature is shown as the robot's speech bubble holding a drawing of the shop; it implies the
  name, it does not spell one (no invented business name on screen).
- The language gag uses drawn script-like strokes, not real text, so nothing is claimed; a viewer may read them as
  "three languages" only from context and the chalk words.
- "Booked" is up from about 42.7 s to the push at 43.9 s (about 1.2 s, held through "day and night.").
- The lockup's light beams pass behind the lockup panel and slightly tint its edges; the lockup itself is crisp.
- The film grain makes the file heavy at crf 17; Instagram will recompress it.
