# "The $4,500 video" as a 1930s rubber-hose theatrical short

48.0 s (timeline `duration` 48.04, new narrator 6 Dec), 1080x1920, 30 fps, two-strip colour, drawn entirely in code on
a 2D canvas and rendered with `harness/render.cjs`. Built 5 Dec 2026 from the look Sam picked in `scenes/vintage/`
(engine copied, the old folder untouched). Ending rebuilt 6 Dec for Sam's new Busier beat (the last beat names what
Busier does for the barber shop: a chat on your website, an AI receptionist on your phone, online booking, open day and
night), re-keyed to the new narration. Not committed. Cost: 0 USD.

## What is on screen (every time is looked up from `../timeline.json` by word and beat)

| Shot | From | What happens |
| --- | --- | --- |
| 0 hook | 0 | Frame 0: the server cabinet mid-explosion (lid in the air, steam column, sparks, film strips, a burst star), the founder recoiling, hat flying. Hat lands, lid bonks back (dizzy stars, X eyes). "video": he points at it, sheepish. "crashed": a second hiccup. "first hour": the wall clock races one turn and rings. Iris out on the cabinet. |
| 1 march | beat 1 | Art Deco title card: "March" lands, "2012." stamps. |
| 2 projector | "Michael" | The founder struts in, tips his bowler on "Dubin", snaps on "posts": the projector on legs wakes and beams; the screen shows the razor dancing, then "Dollar" "Shave" "Club" in Cinzel on each word. Iris out on the screen. |
| 3 shoot | beat 2 | Clapperboard snaps on "shot"; "eight hours": the clock races eight turns, light sweeps, everyone in fast motion; "warehouse": pull back on bouncing box stacks. |
| 4 cost | "It" | Title card: "about" / "four thousand" / "five hundred" / "dollars." land on their words (words, as script.json spells them); the small money bag hops on. |
| 5 crash | beat 3 | Envelopes stream into the cabinet's mouth; it heats, sweats, shakes, stretches and blows its top on "crashed." (the hook image in its place). |
| 6 flood | "In" (forty) | The loading door bulges; the clock over it races on "forty eight hours"; the shutter flies up on "twelve" and about 46 customers pour in under a flock of envelopes; the founder is swept aside. No numbers on screen. |
| 7 director | beat 4 | Stage, spotlight: the director (beret, jodhpurs, megaphone) shouts on "said", points at the small bag on "video", spreads his arms on "would cost"; top hats bob up in the house on "most companies"; on "fifty" a fat money bag drops on the seesaw and catapults the small one, which lands dizzy on the fat one's hat. |
| 8 lesson | beat 5 | Title card, two pages: "The lesson" / "You don't need" / "a big budget." (the fat bag deflates on "budget."), then "You need a" / "clear, honest" / "pitch," / "with some" / "personality." (the razor pops up, tips its boater and winks). |
| 9 street | beat 6 | A crowd bounces along the sidewalk and across the street to the barber shop; the door swings open on "ready" and they file in. Barber pole turning, sun with a face. |
| 10 turn | "Busier" | Title card, page 1: "Busier" / "is one system" / "that answers" / "every one:" land on their words; five customers wait at the foot of the card, each pops a speech bubble on "answers" and gets a teal tick (and a hop) across "every one:". Page flip on "a": "a chat" lands, a drawn web page springs up (barber pole, grey text bars, a chat button), the customer's bubble pops on "chat", the teal reply bubble with a tick answers on "website,"; "on your website," lands under it. |
| 11 desk | "an" | Inside the barber shop, a Deco sign hangs from the ceiling with the feature's own words (drawn in screen space, always inside the safe area). "an AI receptionist / on your phone,": the dozing candlestick telephone rings on the cut, wakes on "AI", lifts its receiver on "receptionist" and talks through "phone,". Cut on "and": "and online / booking,": it hangs up, raises the stamp on "online" and stamps Booked in the ledger on "booking,". Cut on "open", wide: "open day / and night.": the sun beams on "day", dusk falls from "and", on "night." the moon is up, the room is teal, the lamp glows and it stamps Booked again. Passers-by keep walking past the window. |
| 12 lockup | "busier.ca" | Iris opens on the Busier lockup inside the Deco frame; rays turn, sparkles, the node breathes; held to the last frame (about 4.5 s). |

Irises on beat changes (0 to 1, 2 to 3, 4 to 5, 6 to 7, 7 to 8, 8 to 9, 11 to 12), hard cuts inside a beat 3 frames
before their word. Words on screen: March, 2012., Dollar Shave Club, about four thousand five hundred dollars., the two
lesson lines, the last beat's own words (Busier is one system that answers every one: / a chat on your website, /
an AI receptionist on your phone, / and online booking, / open day and night.), Booked, the lockup. The "$" on the money bags is a painted symbol, not a figure. No marks, no likeness.

## How it is built

| File | Job |
| --- | --- |
| `index.html`, `main.js` | Page, fonts (Playfair Display, Cinzel, Bebas Neue, Instrument Sans), loads `../timeline.json`, the `window.KF` contract. `?mode=sheet&page=1|2` shows the model sheets. `?raw=1` skips the film pass. |
| `tl.js` | Word lookup by text, beat and occurrence (`tl.s('crashed', 3)`); the pulse phase of the score (100 bpm, restarts at each beat start, as `lib/mix.py` plays it). Throws on any word it cannot find (and `main.js` refuses to start), so a re-voice that drops a keyed word fails loudly. |
| `ink.js` | The pen, copied from `scenes/vintage/`, plus the two-strip palette `P` (no true blue in the period world). |
| `cast.js` | The rubber-hose rig (adapted from vintage): the founder (teal suit, bow tie, bowler), the director, the crowd walkers, shared faces (`face()`), hats. |
| `props.js` | Objects with faces: server cabinet, projector or camera on legs, razor, alarm clock, money bags, candlestick telephone, ledger and stamp, sun, moon, envelopes, boxes, clapperboard, screen, shutter, barber pole, seesaw, shade; effects (clouds, sparks, impacts, sweat, dizzy stars, speed lines). |
| `sets.js` | Cached watercolour paintings: warehouse, stage, street, shop interior, desk. |
| `cards.js` | The Art Deco frame (painted once), the word landing, the Busier lockup (vector, drawn after the film pass). |
| `scene.js` | The shot table, the choreography (keyframe tracks keyed to words), compositing (cels with a soft drop shadow over the paintings), irises. |
| `film.js` | Gate weave, flicker, halation, grain, dust, hair, scratches, warm two-strip grade (copied from vintage, regraded). The lockup shot runs it light (`dirt 0.3`) and the lockup sits on top, crisp. |

Drawings on twos (restarted at each cut), camera and film damage on ones. Everything seeded by frame number.

## Re-render (from the repo root)

```
OUT=<scratch dir outside the repo>
node harness/render.cjs social/busier-stories/stories/dollar-shave/video --w 1080 --h 1920 --fps 30 --jpg --out $OUT/render --mp4
cd social/busier-stories
python3 lib/finish.py $OUT/render/video.mp4 stories/dollar-shave $OUT/dollar-shave.mp4 --hi E0694A
```

0.20 to 0.22 s per frame at 1080x1920 (measured 6 Dec on frames 1092, 1209, 1380: 0.217, 0.214, 0.202 s; about 5 min
for 1441 frames), about 0.07 s at 540x960. Caption
highlight: the palette coral `E0694A`.

## Weak spots (honest)

- The ending's features are fast: the chat page holds 1.3 s, the receptionist 1.9 s, the booking 1.2 s, day and night
  1.2 s (the narration's pace). Night lands about 0.3 s before the iris closes. The Booked stamp reads small in the
  booking framing.
- Motion judged from stills and a 1 fps contact sheet, never watched in real time. Fast moves (hat arcs, lid flight,
  clapper exit, seesaw launch) may want spacing tweaks after a real viewing.
- The file is heavy: about 150 MB at crf 20, because grain on every frame is expensive to encode. Instagram will
  recompress it. Lower the grain alpha in `film.js` for a lighter file.
- The founder is small in the warehouse shots (about a third of the frame); faces read but expressions are not close-up.
  There is no close-up anywhere in the film.
- Shot 6 (flood) and shot 9 (street) are busy: crowd figures overlap each other and partly the founder; the street
  crossers walk through the caption band.
- The razor character's head is a dome over the blade bar; it reads as a friendly razor, not a precise safety razor.
- "posts a video" is shown as the projector throwing the film onto a screen, a period metaphor, not literal uploading.
- The director's jodhpur thighs read as balloons; acceptable cartoon, not refined.
- Frame 0 shows the server and the founder, but nothing in it literally says "video" except the film strips flung out
  of the cabinet.
