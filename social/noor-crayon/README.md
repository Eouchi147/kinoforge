# noor-crayon: story films made from the picture books' own crayon paintings

Approved by Sam as a test on 1 Jan 2027: three upright story films of 2 to 3 minutes, and one whole book read aloud with turning pages.
**No painting, cut-out, page picture or full book text belongs in this public repository.** They lie in the project files (`teach-islam/<book>/`, `story-films/src/`).

Environment: `STORY` = work folder (cut-outs, plates, voice, films), `BOOKS` = copies of the paintings, `PAGES` = pages of the print PDF as `q-01.png`, `q-02.png` ... and `cover.png`.

| Step | Command |
| --- | --- |
| Empty places (people painted out) | `python3 plates.py <book> [names]` with `films/<book>-plates.py` |
| Cut-outs that can move | rules per figure in `films/<book>-rig.py` |
| The boy's reading, seconds of every word | `python3 voice.py <film> [-v]` (takes from `noor-voices`, voices `fb1` and `fb1b`, chosen by Sam) |
| Look at single moments | `python3 crayon.py <film> still out.jpg 0.5 3 12` |
| The picture of the film | `python3 crayon.py <film> film out.mp4 [from to]` |
| Sounds and background | `python3 sound.py <film> pic.mp4 out.mp4` with `films/<film>-sound.json` |
| Book: where each printed word stands | `python3 wordbox.py <film> <pages folder> [sheet.jpg]` |
| Book: the film with turning pages | `python3 bookturn.py <film> still|film ...` |
| Book read by several voices | `python3 cast.py <film>`: one timed voice track from every reader's takes (ROLE, CAST, PICK, WAIT in the film file); tall pages: RATIO .75, OPEN = first pages that turn by themselves, EDGE = the camera stays on the book |

Rules learned: the first two seconds show the problem and a real movement; a new picture every 2 to 3 seconds; nothing printed on the page that is being read may be cut off by the camera; the Prophet's words get one calm page, no joke and no sound under them; the book's pages are never changed.

## Cover
`python3 cover.py <film> <second> "My mother is a *burglar" "the Arabic" out.jpg [size] [top] [ink] [drop]`: a picture of the film without its words, the title large in the same hand; drop slides the picture down so that the title lies on nobody.
