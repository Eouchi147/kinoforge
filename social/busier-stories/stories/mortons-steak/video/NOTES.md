# Steak at arrivals: Vox style paper collage explainer on a split-flap departures wall

Canvas 2D page, 1080x1920, 30 fps, length from `../timeline.json` (51.606 s). Engine copied from
`stories/dominos/video/` (lib.js, paper.js toolkit, pose stepping at 12 fps, glide motion blur, grain, lockup drawing)
and directed afresh for this story.

## The idea

The whole film is staged on one giant airport split-flap board. The wall itself is the background (a tiled texture of
blank flaps on a 64 x 96 world grid), and each beat is a stop further down the wall: its header flips letter by letter
on the wall's own flaps (cells flip through spare flaps, left to right), and paper pieces are taped over the flaps:
boarding pass, torn map, phone, kitchen ticket, paper bag, luggage tags. A folded paper plane carries the story: it
flies Newark to Tampa and back on the map, leaves the phone as the message and drops onto the kitchen rail as the
ticket, lands on the runway at arrivals, and zips past on "fast". Glides between stops roll the camera slightly like a
dropping flap card. Palette: charcoal flaps, cream flap letters, amber marker on the wall, crimson marker on paper,
amber highlighter, luggage-tag orange.

## Beats

0. Hook (frame 0 finished): STEAKHOUSE / AIRPORT on the board, a generic tuxedo figure holding a paper bag, a phone with
   a wordless bubble. Underline on "steakhouse", ring on "airport", arrow phone to man on "met a customer", DINNER flips
   in on "dinner", "one joking tweet" writes on.
1. AUGUST 2011 flips; boarding pass (PETER SHANKMAN, NEWARK, TAMPA, AUGUST 2011) lands on "Peter", name highlighted;
   "Morton's steakhouse" card and "a regular"; tilt down on "flew" to a torn east coast map: pins and labels on
   "Newark" and "Tampa", plane flies out (red dashes) and back (ink dashes), a clock sweeps one turn over "in one day".
2. FLYING HOME flips; the phone rises on "joked", "joked on Twitter" writes on; a bubble grows and shows only the
   narrated words Morton's, Newark, porterhouse? on their words (grey bars between, no invented text, no logo).
3. The message leaves as a paper plane, the camera follows it down to the kitchen: MORTON'S flips, the ticket (same
   three words) drops on the rail, chef bust, loop and "saw it".
4. NEWARK / LANDED; the plane lands on the runway on "landed"; a car drives in and parks; the tuxedo figure rises on
   "man", bow tie ringed and "tuxedo"; the bag with "Morton's" in plain type lands in his hands on "Morton's bag".
5. INSIDE: an open bag; each item comes out of it on its word with a luggage tag: steak ("24 ounce porterhouse"),
   shrimp, potatoes, bread.
6. THE LESSON: flips; typed strips "every message from a customer" / "is a chance." (highlight, underline); ANSWER IT,
   then FAST. flips quickly while the plane zips past with speed lines.
7. Busier: the steak lands on "deliver" and is crossed on "steak"; seven wordless message bubbles pile in on "answer
   every message"; a clean sheet lands on "Busier" with "Busier is one system" / "that answers for you:" and every
   bubble gets a tick; bubbles fly out. Features, each its own visual and tag, all held to the lockup (5 s or more):
   website card with a chat panel talking ("a chat on your website") on "chat"; phone rings on "an", answers with a live
   voice wave on "receptionist" ("AI receptionist" tag on "AI"); conversation cards fly from the chat and the phone into
   the owner's tray on "conversation" and "sent" ("every conversation sent to you"). The wall flips DAY then NIGHT. The
   lockup card (shaped like a boarding pass, perforation, no barcode) lands on "busier.ca", centred at x 480, taped,
   highlighter under the tagline; the side features fly out under it; holds 4.4 s to the last frame with drift.

## Timing

Every action is `T(word, beat)` from the timeline (lookups throw if a word is missing; the boot logs
`timeline: all word lookups found`). Camera keys are forced monotonic so a re-voice cannot fold the path.

## Re-render

From the repo root:

    node harness/render.cjs social/busier-stories/stories/mortons-steak/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/render --mp4
    cd social/busier-stories && python3 lib/finish.py <scratch>/render/mortons-steak.mp4 stories/mortons-steak <scratch>/mortons-steak.mp4 --hi FFB648

Seconds per frame at 1080x1920 (single stills, 6 Dec, shared CPU): 0.09 s (frame 0), 0.10 s (41.0 s, Busier
features), 0.10 s (48.5 s, lockup); glide frames with motion blur 0.3 to 0.5 s. Estimated full render about 4 to 5 min.
Not rendered locally (rendered on GitHub).

## Weak spots

- The tuxedo man is a shoulders-only bust; the bag covers most of his torso, so the hands sit near the shoulders.
- The hook has empty wall in its lower third (kept for the captions band), and the board letters are about 60 px tall.
- "Morton's saw it." is 1.3 s: the kitchen is fully still for only about 0.6 s between two camera moves.
- The phone screen is blank for about 1.4 s between landing and the bubble starting on "Could".
- The map coastline is stylised; Tampa reads as on the coast, not precisely on its bay.
- The inside-the-bag items are about 200 to 260 px wide at 1080: readable with their tags, not large.
- The lesson stop has empty wall below FAST. apart from the plane pass.
- Only stills and two 3 s motion ranges were checked locally (no full render, no finish.py, no sound check).
