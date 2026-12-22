# After hours: the episode engine

A reusable 2D canvas engine for Busier's "After hours" series: short invented example scenes, one trade per episode,
each showing Busier's real features doing the work. A new episode costs a script, its timeline and a `plan.json`.
No new code.

Look: a flat illustrated editorial world with depth. Layered scenery (sky, skyline, walls, props, cast, foreground),
warm lamp light against cool night, soft gradient shadows, a parallax camera, light grain and a mood grade. Type is
Instrument Sans (display) and Inter (phone interfaces).

## Files

| File | What |
| --- | --- |
| `engine.js` | boot, plan compiler (word cues), events, camera, transitions, overlays, grade, `window.KF` |
| `core.js` | context, easing, springs, seeded random, colour, shapes, soft light and shadow, checked text, grain |
| `places.js` | the places (scenery components) |
| `people.js` | the figures (seeded looks, poses, sleeper) |
| `screens.js` | the phone insert, the hand, every screen, icons |
| `overlays.js` | Example tag, clock stamp, feature label, lesson card, stamp, rewind effect, Busier mark and lockup |

## A story folder

```
stories/<id>/script.json      the words (do not change "say")
stories/<id>/timeline.json    every word's time (from lib/voice.py and lib/asr.py)
stories/<id>/plan.json        the shot plan (this engine's input)
stories/<id>/render.json      {"mood": "warm"|"tense"|"bright", "hi": "RRGGBB", "captions": true, "chunks": 3}
stories/<id>/video/index.html the stub below
```

```html
<script type="module">
import { boot } from '../../../engines/afterhours/engine.js';
boot({ base: '../' });
</script>
```

Render as any story (`node harness/render.cjs social/busier-stories/stories/<id>/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4`).
`window.KF.marks` lists useful still times (frame 0, every beat start and middle, every feature, the lockup, the last frame).

## The shot plan (`plan.json`)

Each beat of the timeline has an ordered list of shots. Each shot starts on a word of the narration and runs until
the next shot. Inside a shot, events, pose changes, camera moves, labels and stamps are also keyed to words.
Seconds never appear: re-voice the story and the film re-times itself.

### Cue syntax (every `at`)

Trap: matching ignores case, so `"The"` also matches an earlier "the" in the same beat, and `"On"` an earlier "on". Count every occurrence (`"The#2"`) and look at a still just after the cue.

| Cue | Means |
| --- | --- |
| `"burst"` | the first word "burst" in the current beat (case and punctuation ignored, so `"Maria's"`, `"10:30"` work) |
| `"answers#2"` | the second match in the beat |
| `"b6:10:30"` | a word in beat 6 (beats count from 0) |
| `"Friday^end"` | the end of the word instead of its start |
| `"beat"`, `"beat^end"` | the start or end of the current beat |

Every cue lands 2 frames early (anticipation); override with `"lead": N` frames (negative = after) or add
`"after": N` frames on events. A missing word throws at load with the word, the beat and what the beat says.

### Top level

| Field | What |
| --- | --- |
| `accent` | episode accent (lesson card key words, kicker dot) |
| `handheld` | default camera drift amplitude (2 calm, 5 busy) |
| `cast` | `{ name: look }`, see People |
| `clock` | list of `{ at, text, icon: "moon"|"sun", dark, hide, from0, rollFrom }`: the time stamp track. `text` must be a word the narration says. `from0: true` shows it on frame 0; `hide: true` hides it at its cue; `rollFrom` spins the digits (motion blur) until 0.6 s after that cue |
| `example` | optional `{ until }`; by default the Example tag shows from frame 0 until the lesson beat starts |
| `lesson` | `{ breakBefore: [word] }` line breaks in the lesson card |
| `beats` | one entry per timeline beat: `{ shots: [shot] }` |

### Shot

| Field | What |
| --- | --- |
| `at` | cue (default `"beat"`; the very first shot always starts at frame 0) |
| `place` | a place component (below) |
| `set` | that place's parameters, plus `tod`: `"night"`, `"dusk"`, `"dawn"`, `"morning"`, `"day"` or 0..1 |
| `todKeys` | `[{ at, tod, dur }]` animate the time of day inside the shot (sunrise, day and night) |
| `people` | `[{ who, x, y, z, pose, flip, scale, phase, poses: [{at, pose, eyes, mouth}], move: {at, to: [x, y], dur}, react }]`; `y` is the feet line, `z` the depth (1 = focal plane); `move` may be a list of moves in order, and a walk to the left turns the figure |
| `cam` | `{ from: [x, y, zoom], to: [x, y, zoom], ease, shake, moves: [{ at, to: [x, y, zoom], dur, ease }] }`; x and y shift the focal plane, zoom scales about the frame centre; layers move by their depth (parallax) |
| `in` | the transition into this shot, see Transitions |
| `insert` | a phone insert: `{ screen, hand: castName or false, x, y, scale, tilt, scrim, enter: "cut", fresh, slide, plus the screen's params }` |
| `events` | `[{ at, do }]`: named events read by the place and the screen (`kick` shakes the camera) |
| `label` | `{ text, at, size, y }` the feature label above the phone (last beat) |
| `stamp` | `{ at, text, x, y, color, size, icon }` a stamp that springs onto the picture (for example `Booked`); `icon: false` drops the tick (a caller's question); `stamps: [...]` puts several in one shot |
| `card` | `{ type: "lesson", key: [words], size }` or `{ type: "lockup" }` |
| `dim` | 0..1 darkens the world behind everything |

Consecutive shots with an insert form a run: the phone enters once (spring from below), the screen slides when it
changes, events are shared across the run, and the phone drops out when the run ends. `fresh: true` starts a new run.
Events are scoped to their shot (and to the insert run for screens): a state that began earlier is set with a parameter
(for example `leak: "spray"`, `answered: true`, `results0: true`).

### Transitions (`in`)

| Type | Params | Use |
| --- | --- | --- |
| `cut` | | default |
| `dissolve` | `dur` | soft time jumps |
| `pan` | `dur, dir (1 or -1), wiper: "wall" "post" "leaf" "none", wiperColor` | a parallax camera move between places; a foreground occluder hides the seam |
| `whip` | same as pan | a fast pan with motion streaks (busy days) |
| `tilt` | `dur, dir, wiperColor` | vertical move (night to the next place, sky to street) |
| `push` | `dur, focus: [x, y]` | zoom through a point into the next shot |
| `rewind` | `to` (cue), `dur` | the film itself runs backward to the cue with tracking bands, then cuts in |

## Places

All places take `tod`. Colours are picked for night, dawn and day and blended by `tod`.

| Place | Params |
| --- | --- |
| `room` | `variant: "kitchen" "bedroom" "living" "study" "hall"`, `wall: [night, dawn, day]`, `lamp: "on" "off"`. Kitchen: `papers: true` (invoices spread on the table; a figure at `y: 1880, z: 1.15` sits behind it), `laptop: true` (a laptop on the table, `"off"` for closed and dark), `cards: true` (business cards standing in a holder, `cardColor`), `leak: "spray" "drip"`, `puddle` 0..1, `doors: "closed"`, `lampX`, `foreground: false`, `cabinet`; events `spray`, `off`. Bedroom: `blanket`, `sleeper: true` (blanket lump), `dress: {x, color}`, `nightPhone: "lit"`; event `notify` (the phone on the nightstand lights and buzzes). Living: `sofa`, `cushion`, `rug`, `toolbox: false`, `thermo: true` (a wall thermostat and a cold blue cast over the room; event `thermo:warm` or `warm: true` turns it orange and warms the room). Study (a tutor): a whiteboard of sums drawn as shapes, a wall calendar (`month`, `month2`, event `cal:flip` turns the page), sticky notes on the wall (`notes: n`, `notes0` already up, `notesUp`, events `note:0`..), a desk in front of the figure (stand it at `y: 1300, z: 0.95`), a laptop and a phone on the desk (`laptopOn`, `phoneOn`, `phoneX`, events `laptop:on`, `dphone:on`). Hall: a front door (`door`), a hall table with a phone (event `hp:on`), stairs with a runner (`runner`), `carpet`, `stain: 0..1` at the foot of the stairs (`stainX`, event `stain:gone` lifts it with a sparkle), `machine: x` a carpet machine and its hose |
| `street` | `shops: [shop]`, `lamps: [x]`, `van`, `moonX`, `seed`, `boxes: [[x, y, scale, z]]` (moving boxes; also in `room`), `car: {x, y, z, body, stripe, sign}` (a small car with a roof sign; `sign: false` for a plain car), `stop: {x, color}` (a bus shelter with a bench and a round sign; give figures `z: 1.03` to stand in front of it), `lawn: true` (a back yard: grass instead of sidewalk and road), `fence: {x, n, built, gap, y}` (a picket fence going up; the part still to build is a string line and stakes), `gphone: {x, y, ringing}` (a phone lying in the grass; events `gp:ring`, `gp:quiet`), `pool: {x, w, y, h, cover, lit}` (a back yard pool with a ladder, a float ring and a diving board on its right end; a figure stands on the board at `x + w - 150, y - 54`; `cover` 0..1 is the winter cover still on; `lit` glows at night; use with `lawn: true`), `snow: true` (snow on the ground and on house roofs, flakes falling at two depths) `trail: true` swaps the town for a trailhead in the woods (far hills, two rows of pines, grass and a dirt path; pass `lamps: []` and `shops: []`), with `board: x` (a map board, no words), `log: x` (a fallen log) and `sitter: {x, pants, shoe}` (the legs of a figure sitting on the log: place the figure with pose `sit` at `y: 1650`). `bike: {x, y, z, sc, color, upside, flat, spin, toX, dur}` a bicycle (`upside` rests it on the saddle, `flat` squashes the rear tyre; event `bike:go` rolls it to `toX` in `dur` seconds, give the figure the same move). A house with `kitchen: true` gets a wide lit kitchen window: a fridge with one magnet (`magnet` colour; event `<id>:magnet`) and keys on the counter (event `<id>:keys`). `van.ladder: true` straps a ladder on the roof. Shop trade `bike`. |
| shop (in `street.shops`) | `id, x, w, z, sign, trade: "plumber" "salon" "barber" "sandwich" "cafe" "books" "flowers" "groomer" "groomed" "bakery" "cleaner" "roofer" "electrician" "landscaper" "garage" "painter" "detailer" "windows" "mover" "photo" "driving" "tailor" "nails" "repair" "none", awning, awning2, facade, signBg, signColor, doorSign: "Open" "Closed", lit 0..1, upstairs: [0/1, 0/1], ringing, answered, answerGlow, pole, brick: false, inside, queue (a line of customers seen through the window), countColor, card: true (a small printed card with a square code on the door), kind: "house"` (a home front: `door`); events `<id>:card` (the card glows), `<id>:count` (ticks the line off one by one), `<id>:lit`, `<id>:ring`, `<id>:quiet`, `<id>:answer` (the phone in the window stops ringing and a voice wave rises) |
| van (in `street.van`) | `word, x, y, z, body, stripe, wordColor, arrive, fromX, leave, toX`; events `van:arrive`, `van:leave` (drives off to the right) |
| `counter` | a shop interior in a rush (a sandwich shop, or `variant: "flowers"` for a flower shop: wreath board, plant shelf, vases, buckets, bouquets on the counter; `pace: 0` leaves the bouquets waiting half made; or `variant: "cafe"`: cups on the menu board, an espresso machine, paper cups being made, pastries; `ready: x, readyName` puts a finished order on the counter; or `variant: "studio"`: framed portraits, a softbox, a camera on the desk, `notebook: x` an open notebook whose page lifts on `note:flip` to show a sticky note, `outside: 0` empties the street window; or `variant: "tailor"`: a rail of garments, a spool board, a dress form at `formX`, a sewing machine at `caseX`; or `variant: "repair"`: an appliance repair shop with washing machines behind the counter (`spin` picks the turning drum), a pegboard of tools, two work lamps, and a slate where calls are tallied in fives (`tally: n` already chalked, events `tally:1`, `tally:4`, `tally:7`, `tally:10` chalk up to that count; `slate: false` hides it)): `accent, accent2, wall, tile, ringing, phoneX, phoneY, answerGlow, builds: [x], pace, caseX`; events `phone:ring`, `phone:quiet`, `phone:answer`, `cup:take` (the finished order is lifted away) `variant: "pest"` is a pest control shop: sprayer tanks on a shelf, boxed traps, a bee suit on a hook, a round no-bugs sign, a box of traps and a clipboard at `caseX` (new plain variants register a wall and a bench in `WALLS` and `BENCH`). |
| `backdrop` | open sky for the lesson and the lockup: `horizon, hmul, moonX, moonY, sunX, sunY, seed, tint`; `lake: true` swaps the skyline for a far shore, water and a dock (`dockY`, `sitter: {x, skin, shorts}` draws the legs of a figure sitting on the edge: place the figure with pose `sit` or `rest` at `y = dockY + 250`); `beach: true` a sea, sand, a striped umbrella (`umbrella` colour), a deck chair and a phone face down in the sand (event `bp:buzz`) |

More on the `street` (set 10): `nursery: true` is a garden centre (greenhouse, hanging `sign` at `signX`, gravel, plant benches, `water: x` a watering can; people stand at `y 1450, z 1.03`; leave `sign` out when a feature label sits on top). `park: true` with `lawn: true` is a park with no buildings; `trees: [{x, s, color}]`, `leaves: colour` (falling leaves). `deck: {x, w, y, built, rail, z}` is a wooden deck on a lawn (`built` 0..1, figures stand at `y + 8`). `truck: {x, y, z, sc, word, open, body, stripe, awning}` is a food truck (`z` is only the layer: 0.97 puts people in front; `sc` is the size, 1.25 makes it taller than a person), event `truck:open`. A figure's `z` is both its size and its layer, so a figure under 0.95 is drawn behind a lawn. The kitchen also takes `tin: true` and `shoebox: true` (`shoeboxX`), events `tin:glow`, `box:glow`.

Set 11: `van2: {...}` is a second van with its own events `van2:arrive`, `van2:leave` (a van `z` under 1 puts people in front of it). `car.hood: true` lifts the bonnet. `stump: {x, y, z}` is a tree stump on a lawn. The counter takes `variant: "upholstery"` (fabric rolls on a rack, a board of swatches, an armchair on the bench at `caseX`). The study takes `boardKind: "calls"` (a call board instead of sums, for an answering service).

Set 12: the counter takes `variant: "flooring"` (a wall of plank samples, a board of tile and carpet squares, rolls of carpet at the right edge, a laptop on the counter at `caseX`, `laptopOn: false` for dark) and `variant: "butcher"` (white tiles, a rail of sausages and hams, a chalk board with no words, a scale and the order notebook with its pencil at `caseX`; for a close shot of the notebook set `nb: 2.4` (its size), `scale: false` and `smudge: true` (one number rubbed out), and aim the camera at about `[caseX - 240, -70, 1.5]`); move the wall phone with `phoneX` so it does not cover the planks or the rail. Shop trade `icecream` (three cones in the window under a striped valance). The `menu` and `order` screens take `kind: "roast"` or `"loaf"`.

Set 13: the counter takes `variant: "glass"` (an auto glass shop: windshields in a rack, suction cups, a wall calendar, a notepad and a desk lamp at `caseX`). The street takes `rain: true`; a house takes `smoke: true` (a chimney with smoke). The living room takes `cardline: {x, y, n}` (greeting cards on a string; event `cards:stars` turns them into stars one by one). The living room also takes `rain: true` (rain on the window glass, no moon or stars). The `report` screen fits long labels by itself: the first label goes on two lines beside the number, a later pair that is too wide puts its label under the big word.

Set 14: the room takes `variant: "escape"` (an escape room: a bookcase that is a secret door, event `door:open`; a clock whose hands run backwards, a chest with a padlock, a key, one bulb). The living room takes `fireplace: true` (river stone from floor to ceiling in place of the bookshelf, `fire: false` for a cold one) and `noSofa: true`. The street takes `junk: [{kind: "couch" "fridge", x, y, z, color, dolly}]` (things at the kerb on moving day) and `scaffold: {x, y, w, h, stack}` (scaffolding in front of a house, its deck at `y - h`; give the figure on it `z: 1.01`; `stack: true` adds a stone chimney beside it). The `website` screen takes `template: true` (a stock template: events `banner`, `boxes`, `shake`; `full: true` shows all, `struck: true` crosses it out), `door: true` (a custom page: a blank page, then event `door` brings a dark page with a locked door and `knock` opens it; `open: true` starts on the door) and trade `"stone"` (`old: true` a grey, faded one).

Set 15 (21 Dec 2026): the room takes `variant: "bathroom"` (wall tiles, a shower stall on the left with `water: "cold"` (pale blue, falling in front of the figure too), `"on"` or `"off"`, a curtain, a vanity and mirror at `mirrorX`, a towel, a water heater in an open closet at `heater: x` with a pilot flame, `pilot: "off"` or event `pilot:off`; the figure stands in the stall at `x 330, y 1290`). The kitchen takes `dishes: true`. Any room takes `dust: true` (motes in the lamp light). An insert takes `nails: colour` (painted nails on the hand) and `chip: true` (the thumb nail chipped). French episodes: `"lang": "fr-ca"` in script.json puts the engine's own labels in French (`L()` in core.js) and accepts the lesson as `La leçon:` (write French colons with no space before them, or a lone colon becomes a caption word).

Set 16 (22 Dec 2026, `january.js`, plans written by `lib/january.py`): new places `trunk` (a car boot with a milk jug that falls and spills), `fridge`, `table` (breakfast table with a vase), `shoot` (a photo studio and its camera, event `flash`, `solo: true` for one person on its screen), `barbershop`, `stage` (curtain, cello, audience) and `pins`. The street takes `drive` (a car under snow, events `plow` and `dig`) and `cardoor` (events `door:open`, `door:shut`). The bathroom takes `stall: false` and `clips` (hair on the floor); the bedroom takes `cello: x`; the backdrop takes `plane`, `planeAt`, `planeV`, `planeY`; the study takes `boardKind: "family"` (photos on a pinboard); new shop trade `snow`. People take hair `patchy`, `hat`, `gown`, `zip: "closed"` or `"open"`, `tool: "scissors"` and the poses `cut` and `cello`. Screens: `video`, `profile` with `facts` (events `photos`, `hours`, `miss`), website heroes for barber, flowers, photo, detailer and tailor. A calendar's second entry falls behind the phone's lower edge: use a stamp instead.

## People

A look comes from a seed (`seed`), every field can be set: `skin` (0..6 or a colour), `hair`: `short bob bun long curly
ponytail buzz scarf waves`, `hairCol` (0..7 or a colour), `scarf`, `top`, `bottom`, `shoe`, `apron`, `build`, `height`.
Poses: `stand phone typing call startled working walk point sit rest back cheer` (`back` is seen from behind, `rest` sits with both hands down), plus `asleep` (lying on a pillow, use with
the bedroom's `sleeper: true`). A `move` walks the figure automatically. `phase` desyncs idle motion between figures.

## Screens (`insert.screen`)

Every word on a screen goes through the text check. Times, prices, ratings and counts never appear: slots and lines
without narration words are drawn as abstract bars.

| Screen | Params | Events |
| --- | --- | --- |
| `search` | `query, results: [{title, color, icon, label}]` (a long title shrinks to fit) `, tap (index), pretyped, results0, skin` | `type`, `results`, `tap` |
| `call` | `name, icon, color, state: "voicemail", hangTap` | `voicemail`, `hangup` |
| `ai` | AI receptionist: `name, nameSize, icon, accent, answered, lines: [{ev, who: "ai" "me", text, icon, w, flag, flagEv, tag}], toLabel` | `answer`, each line's `ev`, `transfer` (put through to the owner) |
| `chat` | `title, sub, icon, accent, draft: {ev, send, text}, msgs: [{ev, typingEv, who, text}` or `{kind: "slots", day, pick, pickIndex, taken, pickEv, tapEv, bookedEv, tapFinger}` or `{kind: "number", ev, text, tapEv}` (a phone number handed over with a Call button, no digits)]` | as named |
| `form` | a booking half filled in: `title, fields: [words], dayIndex, picked, typed, saved, savedLabel` | `pick`, `f0`, `f1` (each field is typed), `save` (a saved chip), `dead` (the battery dies, the screen goes black) |
| `booking` | `title, sub, icon, accent, day, dayIndex, pick, pickIndex, slots, taken, openEv, picked, booked, finger` | `pick`, `tap`, `booked` |
| `order` | order ahead ticket on the owner's phone: `title, items, accent, arrived, wall1, wall2, kind: "cup"` | `arrive`, `confirm` |
| `urgent` | urgent call put through: `tag, from, word, icon` | `accept` |
| `email` | `from, subject, badge, icon, accent` | `arrive` |
| `calendar` | `day, entry, sub, accent, added, entry2, sub2, accent2` | `add`, `add2` |
| `lock` | lock screen notifications (morning summary): `notes: [{ev, icon, title, sub, color}], big, wall1, wall2` | each note's `ev` |
| `website` | `title, trade ("salon" "sandwich" "mover" "cafe" "heating" "bike" "garden" "chair" "floor" "icecream" "window" "stone"), cta, heroBg, accent, chatLabel`; `soon: "two words"` an unfinished page; `draft: true` a site builder, nearly empty `loading: true` a heavy page that never finishes (a grey block, a turning ring, a stuck bar); `blank: true` a white page with one line of error; trade `bike`; `chips: [words]` plain facts under the title; `ctaW` button width, event `cta` presses it. | `chat` (chat launcher pops); draft: `template`, `write` |
| `menu` | the shop's own website menu: `title, items, pickIndex, accent, kind: "cup"` | `add`, `order` |
| `profile` | a plain "Google profile" style card: `title, heroBg, accent` | |
| `hours` | the owner's own hours page: `title, sub, row, rowLabel, closed, savedLabel` | `flip` (the day switches to Closed), `save` |
| `invoice` | an invoice made on the phone: `title, lines, sentLabel, paidLabel, sent, paid` | `l0`, `l1` (lines typed), `total`, `send`, `paid` (a paid stamp) |
| `customers` | one list of customers: `title, rows: [{icon, ev, isNew}], old` | each row's `ev`, `call` |
| `review` | the review request a customer gets: `title, reviewLabel, privateLabel, typed`; `opened: true` starts with the private note open, `single: true` shows only the stars and one button (a public review page) | `private` (the private note opens), `type`, `send`, `rate` (four stars go grey, one turns red) |
| `report` | the one page monthly report: `title, stats: [{big, label, ev}]` (up to three), `bars, late` | each stat's `ev` |
| `scan` | the phone camera over a printed code card: `label` | `found` |
| `list` | a short page whose lines get a check: `title, icon, rows: [{label, ev, bad}]` (`bad: true` marks the row in red; a long label shrinks to fit) | each row's `ev` |
| `locked` | a login that will not open: `title` | `try` |
| `transcript` | the written record of one call: `title, lines: [{ev, text, text2, mark, who}]` (`text` is the key word, large, `mark: true` runs a highlighter under it, `text2` the rest of the line below; a line with no text is two grey bars), `markColor` | each line's `ev` |
| `money` | money in and out on one page: `title, inLabel, outLabel, leftLabel` (leave `leftLabel` out for two lines) | `in`, `out`, `left` |

Icons (`icon`): `phone check pin search voicemail mail cal scissors wrench sandwich moon sun chat bag up bolt globe doc user star lock key`.

## Overlays (automatic)

A feature label wider than the safe width breaks into two lines near its middle and only then shrinks, so a long feature line stays readable (ask for `size` 52 to 56 and let it wrap).

- Captions are burned in by the render, not the engine, so local stills do not show them: one line centred at about y 1380 to 1440. A stamp must stay out of y 1335 to 1490 (use 1320 or higher, or about 1535), and nothing goes under 1600.
- Example tag: frame 0 until the lesson beat (top left of the safe area).
- Clock stamp: from the `clock` track, under the tag.
- Lesson card: the words after "lesson:" (with its colon; a story may say the plain word earlier) in the lesson beat, each landing on its spoken word; `key` words in the accent.
- Feature label: the shot's `label`, above the phone.
- Lockup (`card: lockup`): lands on `busier.ca` (2 frames early) and holds with life: the ring draws, the node springs
  in at 45 degrees upper right, the wordmark rises through a mask, then `More booked customers.` and `busier.ca`.
  Mark: ring stroke 18% of its diameter in `#2f7df6`, node `#79b4ff`, wordmark Instrument Sans 600, drawn in code.

## The honesty gate

At load the engine renders every shot (start, middle, end, every event) on a tiny canvas. Any unknown place, screen,
pose, transition, cast member or icon throws with its name. Any on-screen word that is neither a narration word nor one
of the allowed labels throws with the word (`ALLOWED` in `core.js`: `Example`, `Booked`, `Busier`, `More booked
customers.`, `busier.ca` and interface labels that state no fact such as `Calling`, `Confirm`, `Inbox`, `Calendar`,
`Menu`, `Pickup`, `Open`, `Closed`). Em dashes, en dashes and three dots throw too.

## Making episode four

1. Voice it (`lib/voice.py`, `lib/asr.py`) to get `timeline.json`.
2. Copy the closest plan, then change per beat: the place and its props (trade, sign word, awning, facade, room
   variant), the cast seeds, the screens and their words, and the cues. Pick a palette accent, a time of day, a
   transition grammar and a camera energy (`handheld`, pans or whips or dissolves) that differ from the last episode.
3. Write `render.json` and the stub `video/index.html`.
4. Stills: `KF.marks`, a contact sheet; fix the plan, not the engine. A new trade usually needs only a new `trade` prop
   drawing in `places.js` `tradeProps` (about 10 lines) if none of the existing ones fit.

Speed: about 0.05 to 0.07 s per frame at 1080x1920 including the JPEG encode (6 Dec, 4 shared cores).
