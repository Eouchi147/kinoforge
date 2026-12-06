# Task: direct `turkey-line` by hand, in cut paper theatre

This is a test. Sam wants to know whether a second director can make Busier story videos at the level of the 22 that
exist, without making them feel alike. Your video will be shown to him beside those 22. His words for the bar:
"premium, professional results", "sloppy is not an option", "I need to be blown away". He rejected every earlier batch
that was "the same scene in different skins".

## Before you write any code

1. Follow `AGENTS.md` section 1. If `bash tools/verify.sh` is red only on the `director` gate because a Python module
   is missing on this machine, that is not yours to fix; any other red gate, stop and say so.
2. Read `docs/PLAYBOOKS/make-a-busier-story.md` from top to bottom. It is the method. Then
   `social/busier-stories/stories/BRIEF.md` (the build contract and the hard limits) and
   `social/busier-stories/stories/LEDGER.md`.
3. Study the three finished cut paper theatre videos: `stories/ben-jerry/video/`, `stories/lululemon/video/` and
   `stories/hawaiian-pizza/video/` (their `NOTES.md`, their code, and their `<id>-sheet.jpg` in release
   `busier-stories`). You may reuse their stage, paper and puppet helpers by copying them into your folder. You may not
   reuse their sets, their staging, their palette or their opening image: apply the sameness rule of the playbook to
   these three and write your five comparisons in `video/NOTES.md` before you build.

## The job

Inputs, already made, do not change them: `stories/turkey-line/script.json` (the words and the picture intent of each
beat in `v.show`, with sources), `narration.mp3`, `narration.json`, `timeline.json` (every word's time).

Build `stories/turkey-line/video/` (page contract in `BRIEF.md`: `window.KF`, 1080 by 1920, 30 fps, every action keyed
to a narration word from `../timeline.json`) and `stories/turkey-line/render.json`
(`{"mood": "warm", "hi": "RRGGBB", "captions": true, "chunks": 3}`, `hi` being your caption highlight colour).

Work in the four passes of the playbook: beat sheet in `video/NOTES.md`, blocking stills, motion, polish. The comedy in
beat 4 (the turkey left in the car, the suntan lotion) is played straight and warm; nobody is mocked. The home
economists are generic paper figures, no likeness. The company's name may appear only as plain words in your own type,
and only where the narration says it; no logo, no brand colours. The last beat shows each named feature as its own clear
visual in paper (a website chat answering at night; a phone answered by the AI receptionist in the business's name),
at least 1.5 s each, then the Busier lockup exactly as `BRIEF.md` describes it.

## Checking

Stills only on this machine, never a full local render:
`node harness/render.cjs social/busier-stories/stories/turkey-line/video --w 540 --h 960 --fps 30 --jpg --out out/busier-stories/turkey-line --start N --end M`.
Look at frame 0, every beat start and middle, the lesson, every feature, the lockup, then one frame every 2 s, at full
size, against the playbook's list of faults. Fix what you find and look again. If you cannot view images, say so plainly
and list which checks that leaves undone.

## Handing back

1. Work on a new branch `muse/turkey-line`, made from `origin/claude/project-thread-p0w2yy`. Touch only
   `social/busier-stories/stories/turkey-line/video/` and `social/busier-stories/stories/turkey-line/render.json`.
   `bash tools/verify.sh`, `git add` those paths only, commit, push the branch.
2. Then add `social/busier-stories/queue/2026-12-06-muse-turkey.json` with `{"stories": ["turkey-line"]}`, commit and
   push: GitHub renders the video (workflow `busier-stories`, release `busier-stories`). Wait for the run, then look at
   `turkey-line-sheet.jpg` from the release. One round of fixes and one more render is allowed if you find faults.
3. Do not edit `docs/LOG.md`, `docs/STATUS.md` or `LEDGER.md` for this test, do not merge, and post or send nothing.
4. Finish `video/NOTES.md`: the beat sheet, the five sameness comparisons, how it is built, seconds per frame, the run
   id, every check you did and did not do, and the weak spots you still see. Be blunt in it.
