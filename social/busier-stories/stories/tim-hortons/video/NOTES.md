# "Ten cents in a garage" as a 1930s rubber-hose short, black and white

51.2 s at the current timeline (`duration` 51.206; the film re-times itself to any new one), 1080x1920, 30 fps, drawn
entirely in code on a 2D canvas, rendered with `harness/render.cjs`. Engine and helpers copied from
`stories/dollar-shave/video/` (the source is untouched); sets, cast, props, cards and the whole choreography are new.
Built 6 Dec 2026. Cost: 0 USD. Not rendered in full locally (the film is rendered on GitHub).

## What is on screen (every time is a word lookup in `../timeline.json`, by text and beat)

| Shot | From | What happens |
| --- | --- | --- |
| 0 garage | 0 | Frame 0: a giant honey dip doughnut jolted up on a car lift in an old repair bay, glaze flying, the roll-up door flying open, the mug startled. On "began" a tyre rolls in; on "converted" a puff and it pops out a doughnut; it hops beside the mug; all cheer on "garage". Oil can and toolbox in the soft foreground. |
| 1 street | "Hamilton" | Outside: the converted garage (bay window with the mug and doughnut waving, a doughnut on the sign board), the old gas pump, mills smoking over the bay, a sedan idling, passers-by. "Hamilton," and "Ontario." land on a hanging card. Iris out. |
| 2 date | beat 1 | Black intertitle: a tear-off calendar sheds pages; "May", "17," and "1964" land on their words. |
| 3 rink | "named" | The star skates in, stops in an ice spray and snaps the puck away on "hockey", grins and glints on "star"; the "Tim Horton" banner unrolls; pages flutter by on "weeks"; arms up on "won", the silver cup drops into his arms on "Stanley Cup"; press flash pans fire on "Cup", "Toronto", "Maple", "Leafs"; hats and confetti. |
| 4 price | beat 2 | Counter close-up: the mug slides down the counter and hops onto a balance on "cost"; the dime rolls in and a "10 cents" card drops on "10 cents"; the doughnut bounces onto the other pan on "doughnut", a second "10 cents" card, the balance levels. |
| 5 plant | beat 3 | Night mill: the steam whistle blows on "Shift", the gate opens, workers with hard hats and lunch pails pour toward the lens; the stack flames flare on "steel". |
| 6 night | "made" | The shop at night: four workers at the counter, pendant lamps, a queue passing outside; mugs raised and clinked on "instant", the room jolts on "hit", doughnuts fly. |
| 7 operators | beat 4 | Operators come in, stand, leave in a smear of multiples on "operators", "came", "went"; the door swings, the clock races, the mug and doughnut watch and sweat. |
| 8 officer | "Then" | The officer walks in on "police officer", tips his cap; "Ron Joyce" card on "Ron"; on "took" his cap flies to the peg; on "on" he pours the coffee and the counter cheers. Iris out. |
| 9 map | beat 5 | A map, close on the Hamilton dot; the star and the officer pop in on their names and water it; shops sprout on "grew", "store", "store", then multiply as the camera pulls back on "national"; chain links join them on "chain". |
| 10 lesson | beat 6 | Intertitle, two pages: "The lesson:" / "your customers" / "keep their" / "own hours." with three clocks keeping different hours; "Be there" / "when they" / "need you." with a little shop lighting up under a lamp and moon. |
| 11 call | beat 7 | Split screen: a worker after his shift calls from a wall telephone on "call", the mill whistle steams on "shift"; below, the trade's owner asleep at his counter while his telephone rings unanswered ("not during yours"). |
| 12 trades | "For" | Black card, three oval portraits iris open on "plumber" (tightens a dripping pipe), "electrician" (a bulb lights), "landscaper" (trims a hedge), each labelled with its word. |
| 13 desk | "Busier" | The plumber's office at night, plumber dozing: the candlestick telephone rings, wakes and answers on "answers"; the clock races round on "any hour"; it talks with the caller (a hard hat in its bubble, no words) on "takes the call"; stamps Booked in the ledger on "books"; on "sends" a slip folds into a paper plane and lands in the plumber's hands on "summary" (a "Booked" slip) as the sun comes up. |
| 14 lockup | "busier.ca" | Iris opens on the Busier lockup on a silver intertitle (crisp, after the film pass), sparkles, held to the last frame. |

Words on screen: Hamilton, Ontario., May, 17,, 1964, Tim Horton, 10 cents (twice), Ron Joyce, Hamilton (map), the lesson
lines, plumber, electrician, landscaper, Booked, the lockup. No logos, no crests, no badge, no numbers on sweaters, no
likeness: the star and the officer are generic figures. The Busier beat uses only narrated features (answers at any
hour, takes the call, books the job, sends the summary); no invented UI copy, figures or quotes.

## How it is built

| File | Job |
| --- | --- |
| `index.html`, `main.js` | Page, fonts (Playfair Display, IM Fell English, Instrument Sans), loads `../timeline.json` (or `?tl=` for tests), the `window.KF` contract. `?raw=1` skips the film pass. |
| `tl.js` | Word lookup by text, beat, occurrence (`tl.s('call', 7, 1)`); every missing word is logged loudly (`TIMELINE: word not found`) and falls back to its beat start. |
| `ink.js` | The pen, with the palette regraded to a neutral grey scale (keys kept so the copied rig works). |
| `cast.js` | Rubber-hose rig (copied), new players: THE STAR (crew cut, striped sweater, skates), THE OFFICER (peaked cap, tunic, no badge), small players (`walker`: workers, operators, fans, owner), hats. |
| `props.js` | Copied: clock, candlestick telephone, ledger, stamp, sun, moon, effects. |
| `props2.js` | New: mug, honey dip doughnut (and tyre), coffee pot, dime, car lift, balance, price card, silver cup, stick and puck, steam whistle, stack flames, press camera, swinging door, map shop (sprout to shop), watering can, wall telephone, street lamp, van. |
| `sets.js` | Painted once: garage bay, Hamilton street, rink, mill at night, the shop (day and night), the map, the split call, the plumber's office. |
| `cards.js` | Black silent-era intertitle (double rule, curls) with a velvet curtain below the card; silver variant for the lockup; `landWord`, `lockup` copied. |
| `scene.js` | Shot table, choreography keyed to words, compositing, irises. |
| `film.js` | Gate weave, flicker, halation, grain, dust, scratches; graded to a silver black and white print. |

## Re-render (from the repo root)

```
OUT=<scratch dir outside the repo>
node harness/render.cjs social/busier-stories/stories/tim-hortons/video --w 1080 --h 1920 --fps 30 --jpg --out $OUT/render --mp4
cd social/busier-stories
python3 lib/finish.py $OUT/render/video.mp4 stories/tim-hortons $OUT/tim-hortons.mp4 --hi E8B64C
```

Seconds per frame (measured 6 Dec on 4 shared cores, 8 builders running): 0.44 s at 1080x1920 (3 frames: 0, 780,
1395), about 0.07 to 0.08 s at 540x960. A full render is about 1536 frames x 0.44 s = 11 minutes.

## Weak spots (honest)

- Checked from stills (one per 1.5 s, beat starts, lesson, lockup, last frame) and two 3 s motion ranges (0 to 3 s, the
  desk payoff 44 to 47 s); never watched in real time with sound.
- The summary payoff is short: the plane lands on "summary" and the plumber is awake about half a second before the
  lockup cut on "busier.ca". There is no iris out of the desk shot (it would eat that half second); the lockup irises in.
- The map's land mass is a generic blob, not a recognisable country; the giants overlap the outer shops.
- In the shop shots, people stand behind the counter while the painted wall reads as the street side; cartoon logic.
- The star's cup sits beside his head in the cheer frames, close to his face; the tossed hats read a little like birds.
- The officer pours from a pot that hangs near, not exactly in, his hand.
- The hook's foreground oil can and toolbox are soft grey shapes; they fill the lower frame but are crude.
- The `...` sequences in the code are JavaScript spread syntax, not on-screen text.
