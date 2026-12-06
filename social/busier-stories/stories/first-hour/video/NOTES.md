# The first hour (2011 lead response study): kinetic typography on a clock face

The words and numbers are the actors; one clock is the stage and never cuts. One Canvas 2D page (`index.html` +
`main.js`), no three.js, no images. Engine pieces (maths, seeded noise, `dt`/`line`/`stagger`/`group`, hits, grain, the
lockup's ring and node logic) were copied from `stories/instagram/video/main.js`; the world, palette, fonts, staging and
transitions are new and do not match instagram (night poster, Bebas) or long-call (digital call clock, Oswald).

## How it is built
- Drives everything from `../timeline.json` (or `?tl=<file>` relative to this folder, for testing). Every time the film
  uses is looked up once at load into `K` by text, beat and occurrence (`wd(beat, 'word#n')`); a missing word **throws**
  (`first-hour: word not found in timeline`) and a load pass renders the start, middle and end of every beat, so a bad
  re-voice never reaches `KF_READY`. Words start entering 3 frames before they are spoken (`ANT`).
- Fonts: Inter 800/600 set lowercase and tight (display and numbers), IM Fell English italic and roman (connective words,
  the study's name), Instrument Sans (phone label, lockup).
- Palette: warm paper and ink with a vermilion "hot lead" (`#E0432A`); it cools to steel paper on "a day or more",
  turns to a cold night with frost for the lesson, and thaws back to paper on "Busier". Busier blue only in the last beat.
- Through lines: the **clock** (`clockLayer`, state tweened by `CLK` keys) with its **hour hand** keyed to words (`HAND`:
  rewinds on "Reply", sweeps the first hour on "within an hour", sweeps the second hour on "waiting one more hour",
  spins two turns on "a day or more", springs back to one o'clock on "first", creeps during the question, snaps to twelve
  on "right away", runs two turns on "day and night"). The **first-hour wedge** is the hero and goes cold in the lesson.
  A **ghost dial** turns slowly low in the frame (below the safe area) so the lower picture is never empty.
- Transitions: beats 1, 3, 5, 6 open with a clock wipe (a vermilion second hand sweeps one turn round the clock centre and
  reveals the new type behind it); beats 2 and 4 continue on the same stage (dots travel, clock grows).
- Beats: 0 hook frame is the finished poster: "Reply to a lead / within an hour," over the clock, the hot first-hour
  wedge, giant "seven times", "as likely to reach the decision maker."; it lifts away and rebuilds on its words.
  1 "In 2011," and the study's name; envelopes fly out on "sent web inquiries"; exactly 2,241 dots (the number parsed
  from the timeline word) drift in and gather into the digits "2,241" on its word; "companies.". 2 the 2,241 dots form a
  ring round the clock; "37 percent" lands hot and the first 37 percent of the ring ignites; "23 percent" lands cold on the
  right, the last 23 percent of the ring cools and sags, frost grows over the 23 on "never replied.". 3 "In over a million
  leads," over a faint field of the word, rises to a header; the hand sweeps the hour on "replying within the hour";
  "seven" is set seven times as a stack of layers (front copy hot); "than waiting one more hour." swaps in cold as the hand
  sweeps the second hour. 4 the hand spins two turns with motion blur on "a day or more,", paper cools; the hand springs
  back and the wedge glows on "the first hour"; the sixty minute ticks ignite in a sweep on "sixty", "sixty" slams in.
  5 cold night: "lead" glows hot, then on "cold" it cools to ice and frosts over, "cold" slams in frosted, frost creeps in
  from the frame edges. 6 "How fast" while the hand creeps and an unanswered inquiry pulses; "Busier" sets, the hand
  snaps to twelve on "right away" with a blue pulse and a blue reply bubble; the clock face becomes a lens and each feature
  arrives with a clock wipe inside it, its words above and below: "a chat / on your website," (browser, chat opens,
  question, typing, reply), "an AI receptionist / on your phone," (phone rings, answered, live waveform, label "AI
  receptionist"), "and every inquiry / saved and sent to you," (inquiries drop into a list, ticked on "saved", one flies
  to the owner's phone and lands as a notification on "you"), "day and night." (a sky turning day and night while the hand
  runs two turns); the lens then shrinks into the Busier ring, the node lands on `busier.ca`, wordmark and lines set, ring
  sheen and node pulse to the last frame (about 4.6 s hold).
- Facts on screen are only the narration's words and numbers; dial spans show only 37 and 23 percent; no logos.

## Re-render (from the repo root)
```
node harness/render.cjs social/busier-stories/stories/first-hour/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4
cd social/busier-stories && python3 lib/finish.py <scratch>/video.mp4 stories/first-hour <scratch>/first-hour.mp4 --hi E0432A --no-captions
```
Stills: `node social/busier-stories/stories/first-hour/video/stills.cjs --times 0,10.8,32,47.6 --w 540 --h 960 --out DIR --sheet 4`

## Speed
Measured 6 Dec 2026 with stills.cjs at 1080x1920, 10 frames minus a 1 frame run, JPEG encode included, shared cores:
frames 300 to 309 (dots) about 0.11 s per frame, 1000 to 1009 (frost) about 0.16 s, 1300 to 1309 (lens) about 0.07 s.
Estimate for the 1552 frame film: about 3 to 4 minutes of rendering. Not rendered in full locally (shared cores; the
film is rendered on GitHub).

## Weak spots
- Checked on 540x960 stills, a 1.5 s contact sheet and two 3 s motion ranges (9.7 to 12.7 s, 45.7 to 48.7 s) only.
- The type sits over the clock face; the hour hand passes behind words such as "nearly" and "the first hour".
- The seven layered copies of "seven" read as a stacked extrusion; the count of seven is honest but not instantly counted.
- "night." is fully readable about 1.0 s (the whole "day and night." card about 1.5 s) because the lockup lands at once.
- The 2,241 dot field in beat 1 is busy for about a second before it gathers.
- The phone label "AI receptionist" inside the lens is small; the headline above carries the words.
