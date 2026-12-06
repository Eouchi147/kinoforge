# The app that did too much (Instagram): kinetic typography

The words are the film. One Canvas 2D page (`index.html` + `main.js`), no three.js, no images.

## How it is built
- Drives everything from `../timeline.json`: words are looked up by text and beat (`BW[beat](key, n)`), never by
  hard-coded seconds, so a re-voice re-times the film. Words start entering 3 frames before they are spoken (`ANT`).
- Fonts: Bebas Neue (display), Playfair Display italic 400/700 (contrast), Instrument Sans (labels, phone, lockup),
  all loaded with FontFace before `KF_READY`.
- Frame pipeline: background field (gradient, two drifting glows, slow diagonal light sweep, flare on hits, very faint
  huge back word per beat with parallax) then the type layer under a 2D camera (push per beat, slow drift, shake on
  hits, whips on beat starts 1, 3, 4, 5, 6; beat 2 continues the same poster) then a directional smear on whip frames,
  vignette and seeded grain (overlay).
- Beats: hook "DID TOO MUCH" set huge and cropped at frame 0, pushed back behind "Instagram started as an APP that",
  slammed home on its words; Burbn features land as a jostling jumble that shoves itself around (money words pile on);
  founders as credits over the receded clutter, "CLUTTERED." with jostling letters; the clutter snaps into a list,
  struck through on "cut", "almost", "everything." and falls away; PHOTOS swaps into italic "Photos," with
  "comments, likes." in empty space, "THAT'S IT." lands hard; October sixth, 2010 stacked, push in to a small
  bracketed "iPhone only."; rolling odometers 10,000 then 1,000,000; the lesson with ONE huge and FRIENDS echoing out;
  "Your one thing is the work." alone, then "Let Busier handle the rest." holding the middle, "ONE SYSTEM" big
  that rises to head the page, then (6 Dec ending) one card per feature the narration names, cutting carousel style just
  before each verb, the feature words big under each card: "builds your WEBSITE," (a browser frame draws on and the page
  builds block by block, a shine passes on "website"), "sets up your GOOGLE PROFILE," (a card headed with the plain words
  "Google profile", a pin drops on a map strip, shop row and hours, phone and address rows fill in, a tick draws on;
  no stars, no numbers), "answers your CALLS and CHATS," (a phone rings and wiggles, is answered on "calls" and shows a
  live voice waveform, then shifts left as a speech-bubble chat panel slides in on "chats": question, typing dots,
  reply, a second exchange), "and BOOKS the JOB," (a month grid, a day and a time slot fill amber on "books", the
  Booked stamp lands on "job"), "DAY and NIGHT." takes the header; everything clears and the lockup builds
  (ring draws from the node point, node lands on `busier.ca`, wordmark letters set, then the two lines), ring sheen and
  node pulse keep it alive to the last frame (about 4.6 s hold).
- Word lookups throw (and log `word not found in timeline`) when a word is missing: no fallback times.
- Deterministic: only seeded noise (`rng`, `noise1`), no clock.

## Re-render (from the repo root)
```
node harness/render.cjs social/busier-stories/stories/instagram/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4
cd social/busier-stories && python3 lib/finish.py <scratch>/video.mp4 stories/instagram <scratch>/instagram.mp4 --hi FFB03A --no-captions
```
Stills: `node social/busier-stories/stories/instagram/video/stills.cjs --times 0,19.4,37.1,41.8,45 --w 540 --h 960 --out DIR --sheet 3`

## Speed
Measured 6 Dec 2026 with stills.cjs at 1080x1920 on frames 1125, 1235, 1305 (website card, calendar, lockup): about
0.11 s per frame including the JPEG encode (busy shared cores). Earlier harness figure 0.06 to 0.08 s per frame; a full
render took 3.4 to 6.5 min wall clock on the shared 4 cores, including the encode.

## Weak spots
- Re-voiced again 6 Dec 2026 (47.8 s); the feature ending is checked on stills, a 1.5 s contact sheet and one 3 s
  motion range only, not in a full render.
- The narration is fast: the website and Google profile cards are each fully on screen for about 1 s, the chat panel
  for about 0.6 s before the calendar arrives.
- For one or two frames at "day" the incoming DAY overlaps the outgoing ONE SYSTEM header.
- Odometers mid-roll show partial digits (by design of a rolling counter, but busy for a few frames); the intermediate
  values are not figures the narration says.
- The Burbn jumble is deliberately crowded; at 8 to 10 s PHOTOS and the money words overlap more than a strict reader
  would like (dark knockout edges keep the newest word legible).
- Whip frames are near empty for 3 to 4 frames at each beat start (the smear carries them).
- The design is centred on the safe area (x 482), so compositions sit slightly left of the frame centre.
