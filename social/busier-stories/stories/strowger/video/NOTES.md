# "The undertaker and the operator" as a 1930s rubber-hose short on tinted nitrate stock

46.0 s (timeline `duration`), 1080x1920, 30 fps, drawn in code on a 2D canvas, rendered with `harness/render.cjs`. Engine
and helpers copied from `stories/dollar-shave/video/` (rig, pen, film pass, word landing, lockup); players, props, sets,
cards, tint baths, wipes and the whole choreography are new. Built 6 Dec 2026. Cost 0 USD. Not rendered in full locally
(rendered on GitHub); checked with stills and a 1.5 s contact sheet.

## Format grammar (what makes it not the other rubber-hose films)
- Each shot is dyed in its own tint bath (amber parlour, rose street, green exchange, night blue, violet workshop, gold
  patent, pink town, cyan machine hall, sepia card, red turn). On "Busier" the stock blooms into full colour: today.
- Shots change by a wire wipe: a hanging cord sweeps across with a spark running down it (no irises, no Deco cards).
- Words live on things: shop sign, plate, patent, banner, town board, the board of four lines.
- Calls are little balls of crackling light with faces that travel down the wires; the ones asking for Strowger wear his
  top hat.

## Shots (every time is a word lookup in `../timeline.json`; a missing word throws)
| Shot | From | What happens |
| --- | --- | --- |
| hook | 0 | Parlour at dusk. Frame 0: the undertaker leaps, hat in the air, receiver at his ear; through the window a call swerves off the wire into the rival's lit window. "invented": he hangs up (arm stretches), presents his stepping switch; it climbs on "automatic", turns on "exchange". Push in to the window; on "calls" another call swerves to the rival on "rival.", steam. |
| street | beat 1 | Kansas City facade: "Almon" "Strowger" land on the sign, he tips his hat; "Kansas City." on the plate. |
| board | beat 2 | Exchange: lamps burst on "every call", a call drops in, the operator plugs cords with stretching arms on "went through", turns to us on "operator.". |
| suspect | beat 3 | Cobweb on his silent phone, a spider drops; eyes narrow on "convinced"; thought cloud of the grinning rival. |
| plug | "callers" | Close on the board: calls in top hats queue, raise hats on "asking", one points to his top hat jack on "business"; the plug swerves into the bowler jack on "were". |
| row | "put" | Night, two parlours, one pole: calls run past his door into the rival's; rival laughs on "competitors.", he fumes. |
| workshop | beat 4 | Attic: claps on "set out", tears the switchboard sketch down on "remove", the switch wakes on "operator.". |
| patent | "In" | The patent drops in, "1891," lands, it unrolls on "granted", "patent." lands, wax seal stamps. |
| laporte | beat 5 | "1892," on the banner, "La Porte," "Indiana," on the town board, ribbon snaps on "opened", hats fly. |
| hall | "first" | Three switches wake, climb, turn, pass calls along the cable, bow on "exchange.". No operator. |
| lesson | beat 6 | Card, line by line; below, a call runs past your door into another, a customer steps in there, the door shuts on "never", your door opens on no one on "meet.". |
| turn | beat 7 | Today, red tint: owner up a ladder, hands full, phone rings; the calls sag and drift to the rival's door; rival winks on "competitor?". |
| counter | "Busier" | Full colour. "Busier" on the board crest. The phone with a headset rings, answers on "answers", the shop's picture in its bubble on "business's name,"; window sun to moon on "day and night,"; booking grid, a slot picked on "books", "Booked" on "work," (held to "through", 1.6 s); a red urgent call flies in on "puts" and is tossed along a cord to the owner, who answers on "you.". Each line lights its lamp and plug on its words and stays. |
| lockup | "busier.ca" | Lockup crisp on the card (after the film pass), a call gliding on a wire, sparkles; holds 4.5 s to the last frame. |

On-screen words: Almon Strowger, Kansas City., 1891, patent., 1892, La Porte, Indiana, the lesson lines, the last beat's
feature words, Busier, Booked, the lockup. No phone company marks; generic figures; no coffins or bodies.

## Files
`main.js` (fonts: Cormorant Garamond 700, Oswald 600, Instrument Sans; timeline; KF contract), `tl.js` (word lookup,
throws), `ink.js`, `film.js` (print damage; grade lightened), `cast.js` (rig plus UNDERTAKER, OPERATOR, RIVAL, OWNER),
`props.js` (wall phone, calls, wires, stepping switch, patent, jacks and cords, the modern phone, thought cloud, shop
pictogram), `sets.js` (ten painted sets), `cards.js` (card, word landing, lockup), `scene.js` (shots, choreography, dye
baths, wire wipe).

## Re-render (repo root)
```
node harness/render.cjs social/busier-stories/stories/strowger/video --w 1080 --h 1920 --fps 30 --jpg --out $OUT --mp4
cd social/busier-stories && python3 lib/finish.py $OUT/video.mp4 stories/strowger $OUT/strowger.mp4 --hi F4C67E
```
Seconds per frame at 1080x1920 (6 Dec, frames 0, 170, 1180): 0.28, 0.39 (a wipe frame, two shots drawn), 0.25. About
6 to 7 min for 1380 frames. About 0.07 s at 540x960.

## Weak spots
- Motion judged only from stills and a contact sheet (no local full render); wipe spacing and fast moves need a real viewing.
- "day and night," is 0.9 s of narration: the sun to moon change is quick, though the line and the night window stay.
- Calls are small in the wide shots (window in the hook, the row); their faces are tiny.
- The patent shot's lower half is empty desk until "granted".
- The lesson and lockup leave a plain table under the card (the caption band area).
- The stepping switch is a simplified cartoon, not an accurate Strowger switch; the operator's arm in the plug close-up is a long plain tube.
