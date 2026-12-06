# The 10 hour call (Zappos, 2016): kinetic typography

The words act the story around one idea: a call that will not end. One Canvas 2D page (`index.html` + `main.js`), no
three.js, no images. Engine pieces (maths, `dt`/`line`/`stagger`/`group`, hits, grain, smear, the Busier lockup) were
copied from `stories/instagram/video/main.js`; staging, palette, fonts and moves are new.

## How it is built
- Drives everything from `../timeline.json` (or `?tl=<file>` relative to this folder, for testing). Words are looked up
  by text, beat and occurrence (`BW[beat](key, n)`); a missing word **throws** and is logged as
  `long-call: word not found in timeline`, and a load-time pass renders the start, middle and end of every beat, so a bad
  re-voice never reaches `KF_READY`. Words start entering 3 frames before they are spoken (`ANT`).
- Fonts: Oswald 500/700 (display), JetBrains Mono (clock, split flaps), Cormorant Garamond italic (connective words),
  Instrument Sans (labels, phone UI, lockup).
- Palette: night teal with a warm desk lamp pool, call green `#5CF2A0` as the accent, peach for urgency and the record
  margin; beat 1 goes Las Vegas violet, beat 4 crosses dusk, night and dawn, the Busier beat goes blue.
- Through lines: the **call clock** (one function `callSec(t)` keyed to words: starts on "phone.", runs real time, races
  from "keep" to 1:00:00 on "One", 5:00:00 on "Five", 10:00:00 on "Ten", lands 10:43:00 on "minutes."); it is its own
  layer in beats 2 to 5 and never cuts. The **call line**: a voice trace across the lower frame whose amplitude is the
  narration's word activity (green on the call, lamp in beats 6 and 7, blue for Busier, calm under the lockup). The
  **time tape**: faint columns of clock numbers at both edges that race with the clock.
- Transitions: beat changes roll up like a clock digit (both beats drawn on a separate type layer, vertical smear on the type only), except beats 4 and 5, which
  cut hard under the running clock.
- Beats: 0 hook frame is the finished readout `10:43:00` with giant 10 / 43 and vertical HOURS / MINUTES; it steps back
  for "A customer service CALL LASTED", each digit slams back on its word, then "the point" with the full stop as the
  live call light. 1 split flap board JUNE / 2016 / ZAPPOS / LAS VEGAS over a night skyline whose windows light on
  "Las Vegas". 2 credit for STEVEN WEINSTEIN while a desk handset rings; on "picks" it lifts, "UP" rises, the clock
  starts on "phone.". 3 ORDERS, three parcels drop on "few things."; KEEP, then TALKING. repeats into ribbons that never
  end. 4 the hour tally ONE / FIVE / TEN. pushes itself upward as a light crosses the sky. 5 TEN HOURS, the clock lands
  10:43:00 with a ring; RECORD. over two call lines to scale, NEW 10:43 and OLD 9:37, the margin lit in peach. 6
  RELATIONSHIPS built letter by letter onto a course; RUSH SALES. rushes in from the right and is struck. 7 the lesson
  as a high bar: TEN HOURS. sits on it and is struck, the bar drops to the floor on "It's", PICKING UP. stands on it.
  8 WHO ANSWERS and RINGS?; a generic trades van "out on a JOB," with the owner's phone ringing unanswered; Busier is ONE
  SYSTEM: a phone picks up (the handset from beat 2 lifts off the answer button), the "AI receptionist" screen answers
  three calls in turn and greets in "Your business" name, slides to a booking grid where a slot is picked and Booked
  lands, then a call tagged URGENT flies from it to the owner's phone, which rings; the lockup builds on `busier.ca` and
  holds with ring sheen, node pulse and a calm blue line.
- Deterministic: only seeded noise (`rng`, `noise1`), no clock.

## Re-render (from the repo root)
```
node harness/render.cjs social/busier-stories/stories/long-call/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4
cd social/busier-stories && python3 lib/finish.py <scratch>/video.mp4 stories/long-call <scratch>/long-call.mp4 --hi 5CF2A0 --no-captions
```
Stills: `node social/busier-stories/stories/long-call/video/stills.cjs --times 0,10,40 --w 540 --h 960 --out DIR --sheet 3`

## Speed
About 0.06 to 0.07 s per frame at 1080x1920 (measured on frames 20, 600 and 1300 including the JPEG encode, shared 4
cores); the film is 1549 frames, so roughly 2 minutes of rendering plus the encode.

## Weak spots
- Not rendered as a full film locally (by instruction): checked on stills and two 3 second motion strips only.
- The racing clock shows half rolled digits in the fast stretches (beats 3 and 4); intended as motion, but busy on a
  paused frame, and the intermediate values are not figures the narration says.
- The Busier beat stage (van, owner phone, system phone) sits small in the upper two thirds; below y 1250 there is only
  the call line and the background.
- The beat 4 slam of TEN. briefly overlaps FIVE while FIVE moves up (about 6 frames).
- The last beat is fast with this narrator (about 12.6 s from "So," to `busier.ca`): "AI RECEPTIONIST" holds about one
  second and the phrase swaps are quick; a slower read would help it.
- Roll transitions leave 3 to 4 smeared frames of type at each rolled beat start (the background stays sharp).
