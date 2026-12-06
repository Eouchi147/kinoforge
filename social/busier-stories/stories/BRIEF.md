# Busier stories: the builder's brief for a hand-directed true story (six formats)

## Why these exist (read this first)

Sam owns Busier (busier.ca): one system that gets owner-run businesses found, answers every customer and books the
job, day and night ("We get you more booked customers."). Never describe it as a website plus AI (Sam, 5 Dec). These videos run on Instagram Reels and Facebook for @busier.ca. The story earns
the attention; the last beat turns its lesson into a reason to book Busier. **Getting clients for Busier is the goal.**

Sam's bar, his words: "relevant, accurate, well directed and properly done", "premium, not AI slop", "I need to be
blown away". He rejected every earlier batch that was "the same scene in different skins". **Each story here has its
own format with its own visual grammar.** If yours could be mistaken for another format with new colours, it fails.

## Your inputs (do not change them)

`stories/<id>/`: `script.json` (beats and sources), `timeline.json` (every word: `w`, `start`, `end`, `beat`; every
beat: `start`, `end`, `word0`; `duration`), `narration.mp3` (the voice; GitHub adds score and sound). 30 fps, 1080x1920, length = `duration`.

**Drive everything from `timeline.json`**: load it at start (fetch `../timeline.json` relative to your page in
`stories/<id>/video/`) and key every action to the word it belongs to (look words up by text and beat, not by hard-coded seconds). The
narration may be re-voiced later; the video must re-time itself with no code edits. An action lands on its word, never
late. Anticipation 2 to 6 frames before is good.

## Structure every video follows

1. **Frame 0 is the hook.** Reels autoplay muted and the first frame decides the scroll. Frame 0 already shows a
   striking, finished image of the hook (no fade from black, no empty set, no logo).
2. **The story beats**, acted in your format's grammar, one strong idea per beat, cuts or transitions on beat starts.
3. **The lesson beat** (`The lesson: ...`): the moral, visually distilled.
4. **The Busier beat** (the last beat, 14 to 17 s): a turn line, then one sentence that says what Busier does for the
   trade in the story, in the site's own feature words (for example "For a restaurant, Busier is one system: your menu
   on your own website, orders ahead for pickup, and an AI receptionist that answers every call, day and night."), then
   `busier.ca`. Sam, 6 Dec: the story must be worth watching on its own, and this beat must really advertise what
   Busier does. So show every named feature as its own clear visual, landing on its words, for the trade the sentence
   names, in your format's grammar: a phone ringing and the AI receptionist answering it, a booking page with a time
   picked and "Booked", an order arriving on the owner's phone, a Google profile card, a review request. Simple
   invented interface drawings are fine; no real logos (plain words "Google profile"), no invented numbers or star
   counts, no fake customer quotes. On-screen feature labels use the narration's own words.
   Then the Busier lockup lands on the word `busier.ca` and holds to the last frame with life in it:
   - the mark: a ring (stroke about 18% of its diameter) in `#2f7df6`, with a small solid node in `#79b4ff` sitting on
     the ring at the upper right (45 degrees); draw it in code, do not import an image;
   - the wordmark `Busier` in Instrument Sans weight 600 (`social/busier-stories/fonts/`), beside the mark;
   - under it: `More booked customers.` and `busier.ca`.
   The lockup may sit on your format's own background, but it must be crisp, centred, inside the safe area, and read
   as premium. Keep the brand out of every earlier beat (subtle: the story is not an ad until its last beat).

## Hard limits (true stories about real people and real companies)

- Real people are generic stylised figures or silhouettes, never a likeness. No photos of anyone.
- **No brand logos or trademarked characters**: no Domino's domino, no Instagram camera glyph or gradient, no Mailchimp
  chimp, no Shopify bag, no Dollar Shave Club or Ben & Jerry's marks, no card networks, no Apple logo. Company names may
  appear as plain words set in your own type.
- On-screen words: only words, names, numbers and years the narration says (spelled exactly as in `script.json`'s
  shown text), plus `Booked`, `Busier`, `More booked customers.`, `busier.ca`, and tiny incidental labels that state no
  fact. No invented figures, no fake quotes, no fake UI copy that claims something. No em dash, en dash, three dots or
  emoji anywhere.
- Every word set in code with a real font (`social/busier-stories/fonts/`, `/harness/node_modules/@fontsource/`:
  bangers bebas-neue cinzel cormorant-garamond im-fell-english inter oswald permanent-marker playfair-display
  press-start-2p special-elite vt323). No default system fonts.

## Craft bar

- Directed like film: every cut, move and effect has a reason; cuts land on beats; real easing (no linear moves);
  overlap and settle; nothing ever frozen (drift, breathing, parallax, texture boil).
- A rich frame: textures, depth, light, considered palette. No flat empty backgrounds, no placeholder shapes, no
  popping, no z-fighting, no parts sliding without cause.
- Vertical 9:16, picture fills 1080x1920 edge to edge. Faces, hands, key props and words inside x 119..842,
  y 288..1250 (the app covers the right edge and the bottom). Captions are burned in later around y 1330..1480 (unless
  your brief says no captions): keep that band free of words and key props but not empty.
- Deterministic: every frame is a pure function of its frame number (seeded random only, no wall clock).

## Build and render

- Work only in `social/busier-stories/stories/<id>/video/` (create it) and the story's `render.json`. Do not edit any
  other file. Commit and push only if your task says so (a builder working under a coordinator does not). The harness
  needs `cd harness && npm ci && npx playwright install chromium` once on a new machine; nothing else is installed.
- Page contract: `window.KF = { width, height, fps: 30, duration, canvas, render(i, t) }` then `window.KF_READY = true`
  (only after timeline and fonts have loaded); width and height from the `w` and `h` query parameters; render
  must scale to any size (stills at 540x960 are cheap).
- Render from the repo root:
  `node harness/render.cjs social/busier-stories/stories/<id>/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4`
  (`--start N --end M` for a frame range; frames land in `<out>/frames/`). Scratch: `out/busier-stories/<id>/` from the
  repo root (`out/` is ignored by git), or your session's own scratch folder. Never leave frames or videos in a story folder.
  three.js: `/harness/node_modules/three/build/three.module.js` (see `social/busier-stories/scenes/paper/index.html`
  for the import map). Helpers: `harness/kit/film.js`. Chromium is CPU-only (SwiftShader): measure seconds per frame
  early and keep a full render under about 25 minutes.
- Finish (sound and captions), from `social/busier-stories/`:
  `python3 lib/finish.py <silent.mp4> stories/<id> <scratch>/<id>.mp4 --hi RRGGBB` (add `--no-captions` only if your
  brief says so). Check with `ffprobe` that the length matches `duration`.
- 4 CPU cores shared with other builders: iterate on single stills, render the full video rarely. A foreground command
  dies after 10 minutes: run long renders in the background and wait with `until [ -f flag ]; do sleep 15; done`.
- Look at your own frames with the Read tool and judge them as Sam would. Before you finish, make a contact sheet of the
  final mp4 (`ffmpeg -i x.mp4 -vf "fps=1,scale=216:-2,tile=8x6" -frames:v 1 sheet.jpg`) and look at frame 0, every beat
  start, the lesson and the lockup at full size. Fix what you would be embarrassed to show.
- Write `video/NOTES.md`: how it is built, how to re-render, weak spots, seconds per frame.
