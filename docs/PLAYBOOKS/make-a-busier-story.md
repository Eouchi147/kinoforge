# Make a Busier story video (true story or After hours episode)

Narrated 9:16 videos of 45 to 60 s for Busier's Instagram and Facebook. The story earns the attention; the last beat
says what Busier does for the trade in the story. **The goal is clients for Busier.** Two kinds:

| Kind | What | Cost |
| --- | --- | --- |
| True story | a sourced story about a real company or study, directed by hand in one of six formats | a full build per video |
| After hours | an invented example, marked Example on screen, made by the shot-plan engine | a script and a `plan.json` |

Read first, in this order: `social/busier-stories/stories/BRIEF.md` (the bar, the structure, the hard limits, the build
contract), `social/busier-stories/engines/afterhours/README.md` (episodes), `social/busier-stories/stories/LEDGER.md`
(what already exists), `films/director/CRAFT.md`, `docs/SOUL.md`. Any agent may do this job (Claude Code, Muse Code,
Codex, Cursor): the files and the checks below are the whole method.

## What Sam has already judged (do not relearn these)

| Verdict | Rule it earned |
| --- | --- |
| Text-only shorts: rejected | A narrated story with a hook, a turn and a payoff, acted on screen |
| Colour themes on one template: rejected as "a reskin" | A new video must differ in grammar, never only in palette |
| "The same scene in different skins": rejected | Each true story is directed afresh, in a format with its own visual language |
| The Kokoro narrator: "too AI", robotic cadence | Narrators A, D and F only (`voices.json`), two takes, the better one kept |
| "Enough value to be educational and entertaining" so platforms do not read it as a pure ad, "but really advertise what Busier can do" | Story beats stay brand free; the last beat names concrete features for that trade, each one shown |
| "Entertaining, educational, hooking, even funny at times but above all, professional" | One clear idea per video; humour from the situation, never from mocking a trade |
| AI video clips with pop-ins and odd physics: "AI slop" | Motion is made in code. Generated pictures only as stills, checked at full size, with no words in them |

The six formats he approved: paper collage explainer, motion graphics, words on screen (kinetic type), pixel game,
1930s cartoon, cut paper theatre. The After hours series is the seventh look and shares one world by design.

## The sameness rule (the reason this playbook exists)

Before you write a script for a series, read the `script.json` of every earlier episode of that series (problems,
questions, trades and opening lines must not repeat; 7 Dec 2026: four scripts repeated the samples and were rewritten).
Before you build, open `stories/LEDGER.md` and write down, for the last five videos in your format (or the last five
episodes): the opening image, the palette, the camera and transition grammar, how the lesson is staged, how the
features are staged. Yours must differ from each of them in at least three of those five. Also:

- The hook image on frame 0 must not repeat any earlier frame 0 (compare the `<id>-cover.jpg` files in the release).
- No two videos in a row in the posting order share a format, a narrator or a trade.
- An episode must not reuse a place with the same props, time of day and camera as the episode before it. A new trade
  gets its own prop drawing. If the engine cannot give an episode its own world, extend the engine (a new place, a new
  screen) and document it in the engine README; do not ship a near copy.
- A feature already shown in the last three videos needs a new staging (a different screen state, place or moment).

## Directing a true story by hand (the craft, learned on the first 22)

**Study before you draw.** Each format has finished references. Read the `NOTES.md` and the code of at least two, and
look at their contact sheets in release `busier-stories` (`<id>-sheet.jpg`), before you write a line.

| Format | Its grammar (what makes it that format and no other) | References (`stories/<id>/video/`) |
| --- | --- | --- |
| Paper collage explainer | cut-out photos-of-paper shapes on a desk, tape, torn edges, hand-placed labels, a camera that moves over the table | `dominos`, `chipotle`, `pantyhose`, `yellow-pages`, `mortons-steak` |
| Motion graphics | clean geometry, one idea morphing into the next, charts that mean something, no characters needed | `mailchimp`, `warby-parker`, `yelp-stars` |
| Words on screen | the narration's own words as the actors: scale, weight, rhythm, collisions; almost no pictures | `instagram`, `long-call`, `first-hour` |
| Pixel game | a playable-looking level: sprites, a HUD made of the story's numbers, levels as chapters | `shopify`, `nike`, `cereal`, `blockbuster` |
| 1930s cartoon | rubber-hose figures, black ink on cream, bounce on every beat, iris wipes, film grain | `dollar-shave`, `tim-hortons`, `strowger`, `boston-pizza` |
| Cut paper theatre | a lit 3D stage of paper flats and jointed puppets, real shadows, scenery that slides in on rails | `ben-jerry`, `lululemon`, `hawaiian-pizza` |

**Work in four passes, in this order.** Do not polish a shot before the whole film exists.
1. **Beat sheet** (write it in `video/NOTES.md` first): for every beat one line each for the image, the one action and
   the word it lands on, the camera, the way into the next beat. If a beat's line reads like the beat before, redo it now.
2. **Blocking:** every beat as a still, no motion. The film must already read with the sound off, start to end.
3. **Motion:** every action on its word (2 to 6 frames early), eased, with overlap and a settle; something alive in
   every frame (drift, breathing, boil, parallax). Nothing linear, nothing that pops in or out without a cause.
4. **Polish:** light and shadow from one source, texture, a palette of about five colours and one accent, type
   hierarchy, the ending.

**What premium means here, concretely.** One light direction per scene. Every surface has texture or grain. Type is set
in a real font with deliberate sizes (three at most per frame). Edges are clean at 1080 by 1920. Movement has weight:
anticipation, follow-through, a hold long enough to read (a word needs about 0.3 s per word on screen, a screen at
least 1.5 s). The frame is composed at every instant, also in the middle of a transition.

**The faults that were caught on earlier builds (check for each one by name).**
- A stretch where the narration talks and the picture has nothing new (found: 2.6 s of empty screen in an ending).
- Feature visuals that flash by in a second. Start the first on its first word and give each at least 1.5 s.
- A dead lower third. Captions sit around y 1330 to 1480 and the apps cover the bottom, so nothing essential goes
  there, but it must hold scenery, texture or light, never a flat band.
- A card or a phone over the subject, or over a sign so that loose letters stick out beside it.
- A screen that is blank while its label is up; a label wider than the safe area (x 119 to 842).
- Frame 0 that is not yet the finished hook image. The first frame is the thumbnail and decides the scroll.
- On-screen words the narration never says, invented numbers, a logo shape, a face that could be the real person.
- Actions that land after their word. Late reads as sloppy; early by a few frames reads as directed.

**Review your own work three times before you call it done.** Once as a stranger with the sound off (do I follow the
story, and would I stop scrolling on frame 0?). Once frame by frame (every still at full size, the list above). Once as
the owner of Busier (does the ending make a tradesperson want this, in the site's own words, with nothing overclaimed?).
If you cannot view images or hear audio, say so in your hand-back, and list exactly which checks that leaves undone.

## Steps

1. **Topic.** True story: a story with a turn that an owner of a small business can use, from at least two reliable
   sources, kept in `script.json` `sources`. Living private people are not named; no health claims; no politics.
   After hours: one trade, one moment, one or two features, and a situation the owner will recognise at once.
2. **Script** (`stories/<id>/script.json`, copy the shape of an existing one). 8 to 10 beats, 135 to 155 spoken words.
   Beat 1 is the hook with a time or a place. The second last beat starts `The lesson:`. The last beat is a question,
   then one sentence `For a <trade>, Busier is one system ...` naming features in the site's own words, then
   `{busier.ca|Busier dot C A.}`. Feature words come only from the site's configuration (`site.config.js` in the site
   repository, or `harness/shots/policies/unmissed.md`). Never: prices, earnings promises, "website plus AI", a
   feature the site does not sell, "guaranteed", a named competitor. Numbers the voice should read differently use
   `{shown|spoken}`; `//` marks a pause. Each beat's `v.show` says in plain words what the picture does.
3. **Voice.** Push `auditions/<date>-<id>.json` with two takes of one narrator (rotate A, D, F). The `busier-voices`
   workflow puts the takes in release `busier-stories`. Word-check both with `lib/align.py` (it prints what the
   recogniser heard and every difference); keep the take with no wrong words as `narration.mp3`, with `narration.json`
   and the `timeline.json` that align writes. A take under 90 percent heard as written is a wrong take.
4. **Direct.** True story: build `stories/<id>/video/` in your format, following `BRIEF.md` to the letter. Episode:
   write `plan.json`, `render.json` and the stub page, following the engine README. Every action lands on its
   narration word; nothing is timed in seconds.
5. **Stills before any render.** Frame 0, every beat start and middle, every feature, the lesson, the lockup, then one
   frame every 2 s. Look at every one at full size and fix: an empty or frozen frame, a subject behind a card or a
   phone, text cut or overlapping, a dead lower third, a feature on screen for under 1.5 s, two beats that look alike.
   Where a camera move lands on lettering (a sign, a wall word), also check a still every 0.2 s through the landing,
   with the caption band (y 1335 to 1490) drawn on: one frame every 2 s missed a sign cut by the frame edge for 0.7 s
   in `turkey-line` (7 Dec 2026).
6. **Render on GitHub.** Push `queue/<date>-<name>.json` (`{"stories": [ids]}`); `busier-stories.yml` renders, mixes
   and uploads the video, a 720p copy, the cover, a contact sheet and a speech report to release `busier-stories`. That release is full since 7 Dec 2026 (GitHub allows 1000 files), so `lib/put.sh` sends every new name to `busier-stories-2`; `bash social/busier-stories/lib/assets.sh` lists both releases (id, name, updated_at, release) and is how to find a file.
   The sound is `lib/sound.py`: real recorded instruments only (Sam, 7 Dec 2026: synthetic sound is
   "midi gameboy", never again; recorded noises such as whooshes and page turns are out too, he wants effects
   "more pleasant than accurate", so they are played on the instruments in the key of the music). When only the sound engine changes, push `resound/<date>-<name>.json` instead: the
   picture is kept and the sound replaced (`social/busier-stories/resound/README.md`).
7. **Check the render** with `check-before-showing-sam.md`: the contact sheet at full size, the speech report, the
   length against `timeline.json`. Say plainly what you could not check (most agents cannot hear or watch motion).
8. **Write it down.** Add the video's row to `stories/LEDGER.md`, a dated line to `docs/LOG.md`, and keep
   `docs/STATUS.md` true, in the same push.

## Definition of done

- Facts sourced (true story) or the video marked Example (episode); every feature claim in the site's own words.
- The sameness rule passed, with your five comparisons written in the story's `NOTES.md` or the hand-back.
- Narration word-checked; every on-screen word is a narration word or an allowed label; no logo, no likeness.
- Stills and the rendered contact sheet looked at, weak spots named; the run id and its `success` recorded.
- `bash tools/verify.sh` passes; LEDGER, LOG and STATUS updated; committed and pushed.
- Shown to Sam as a page he can open on his phone. Nothing is posted or scheduled without his yes.
