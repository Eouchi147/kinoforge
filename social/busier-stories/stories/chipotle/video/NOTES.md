# A line out the door: cut paper collage explainer

Canvas 2D page, 1080x1920, 30 fps, length from `../timeline.json` (47.196 s with narrator f).
Engine and helpers copied from `stories/dominos/video/` (lib.js, paper.js, the Busier props in kit.js), directed afresh.

## How it is built

- `main.js` boots: loads `../timeline.json` (a `?tl=` query can point at another timeline for local tests only), fonts
  (Bebas Neue for clippings, IM Fell English for the newspaper name, Special Elite for tickets, Oswald labels,
  Permanent Marker annotations, Instrument Sans for the lockup), builds every sprite once, then sets `window.KF` and
  `KF_READY`. Size from `?w=&h=`; everything scales from a 1080 wide world.
- `paper.js`: copied toolkit, new palette (deep teal paper table, newsprint, chile red, foil silver, turquoise marker,
  salmon highlighter) and new tiles (ground, foil, steel, mint, pink, butcher paper, rice, beans, meat, salsa, bill,
  dusk sky, tortilla).
- `props.js`: this story's pieces: order tickets on a spike, foil burrito with an open end, the old ice cream shop with
  a cone blade sign, a Chipotle name strip pasted over the old sign, a Denver postmark, chef and father busts, generic
  bills, a cash register with a receipt tape, a tear off day page, the newspaper, a rubber stamp and its A ink, full
  body figures, block facades, a sidewalk, a steam table whose pans empty, a ladle, a ticket rail with lesson tickets,
  and the Busier interfaces (order ahead website card, pointing hand, order slips).
- `scene.js`: eight stations, one per beat, joined by hard cuts hidden under torn paper wipes (main.js `drawWipe`,
  0.5 s centred on each beat start, alternating direction and paper). Inside a station the camera moves on keys
  (tilt up the ticket spike, zoom out down the block); fast moves get a few subframes of motion blur that never cross
  a cut. Every arrival and annotation is keyed to a word by `tl.t(word, beat, nth)`; a missing word logs
  `WORD NOT FOUND` and the boot logs `timeline: all word lookups found` when clean (it does with the current timeline).

## Beats

0. Hook: a spike of 70 order tickets; break even line drawn at a tenth of the height (about a hundred vs about a
   thousand); push to the line on "hundred", ride up the spike to "about a thousand" on "thousand".
1. Ice cream shop with cone sign; 1993 lands, chef bust and "chef Steve Ells", a red Chipotle strip slaps over the
   pastel sign, Denver postmark, "old ice cream shop" loop on the cone.
2. Father bust, bills slide across on "pay", receipt tape unrolls on "took in", day page: "day one", "a few hundred dollars".
3. "October", the newspaper with "Rocky Mountain News" set as plain words, a rubber stamp presses a red A on "A.".
4. The shop door; figures queue out the door, camera zooms out as the line snakes down the block; "down the block" clip.
5. "about a thousand burritos", foil burritos pile up, the four steam table pans empty in scoops; "ran out of food".
6. Lesson tickets on a rail; seven figures rush in on "arrive faster"; a tick lands over each on "every one".
7. Restaurant with a crowd; its phone rings unanswered, "?"; "For a restaurant"; feature 1: an order ahead website
   card and a tap on "website"; feature 2: "AI receptionist" tag, the phone lights with a voice wave and a tick on
   "call"; feature 3: the owner's phone with three order slips landing on "every order reaches your phone"; the lockup
   card on "busier.ca", taped, highlighter under the tagline, held to the last frame.

## Re-render

From the repo root:

    node harness/render.cjs social/busier-stories/stories/chipotle/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/render --mp4
    cd social/busier-stories && python3 lib/finish.py <scratch>/render/video.mp4 stories/chipotle <scratch>/chipotle.mp4 --hi FFB08A

Seconds per frame at 1080x1920 (measured 6 Dec, shared cores): 0.15 at 10.0 s (hold), 0.13 at 40.3 s (hold),
0.93 at 4.0 s (blurred tilt up the spike). Most frames are holds; estimate about 0.2 average, under 6 min of frames.
Not rendered in full locally (rendered on GitHub).

## Weak spots

- The ticket spike reads as a stack of slips but its edges form a regular zigzag, a little mechanical.
- Wipes hide every cut with the same device; beat 3 to 4 (stamp to line) has no motivated link beyond the wipe.
- Busts and figures are faceless halftone silhouettes by design; the chef's head reads as a dark blob.
- Beat 7 is busy: cafe, crowd, two phones and the clipping share the frame; phone 2 holds about 1.3 s before the lockup.
- Below the caption band the table is newsprint and gingham scraps: filled, but generic.
