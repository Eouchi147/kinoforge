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
  "Your one thing is the work." alone, then the header, "ONE SYSTEM" big in the middle that rises to head the page,
  "that gets you FOUND," with a search panel where the shop climbs from third result to first and a pin drops on it,
  "ANSWERS every customer" with the phone ringing and answering each incoming message, "and BOOKS the job," with the
  Booked stamp on the phone, "DAY and NIGHT."; everything clears and the lockup builds
  (ring draws from the node point, node lands on `busier.ca`, wordmark letters set, then the two lines), ring sheen and
  node pulse keep it alive to the last frame.
- Deterministic: only seeded noise (`rng`, `noise1`), no clock.

## Re-render (from the repo root)
```
node harness/render.cjs social/busier-stories/stories/instagram/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4
cd social/busier-stories && python3 lib/finish.py <scratch>/video.mp4 stories/instagram <scratch>/instagram.mp4 --hi FFB03A --no-captions
```
Stills: `node social/busier-stories/stories/instagram/video/stills.cjs --times 0,19.4,44 --w 540 --h 960 --out DIR --sheet 3`

## Speed
About 0.06 to 0.08 s per frame at 1080x1920 (harness figure); a full render took 3.4 to 6.5 min wall clock on the
shared 4 cores, including the encode.

## Weak spots
- Re-voiced 5 Dec 2026 to the new Busier wording (no website or AI wording on screen); the new last beat has been
  checked on stills only, not in a full render.
- Odometers mid-roll show partial digits (by design of a rolling counter, but busy for a few frames); the intermediate
  values are not figures the narration says.
- The Burbn jumble is deliberately crowded; at 8 to 10 s PHOTOS and the money words overlap more than a strict reader
  would like (dark knockout edges keep the newest word legible).
- Whip frames are near empty for 3 to 4 frames at each beat start (the smear carries them).
- The design is centred on the safe area (x 482), so compositions sit slightly left of the frame centre.
