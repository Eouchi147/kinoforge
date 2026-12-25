# Building a film's pictures (for a builder who gets one series)

The owner wants "Hollywood level" and "not quick AI slop". One approved film exists in your series: it is the bar, never the ceiling. Look at it first (contact sheet), read its code, then build the others so that each has its own idea, its own light, its own picture to remember, and is plainly from the same series.

**Never**
- No Allah, prophet, angel, Companion or Dajjal in any form, not a shadow, not an outline, not a light standing for them. No women in The Thread (objects only). No symbol of another faith. No emoji, no cartoon icons, no fake writing: letters are real and correct, set in code.
- Nothing floats, nothing is held by nobody, every light has a source you can see or believe, every shadow belongs to the scene and falls the right way. Hands, arms and feet are right: thumb side, palm side, elbows, toes. Look at them zoomed in, in every step.
- Words never lie on top of a thing and never touch each other. Read at phone size (a sheet of frames 270 px wide). Few words. No em dash, no en dash, no "...".
- Not the same shot order film after film. No slow zoom on a still picture as a way out.

**Every film**
- 1080x1920. The first second must already be a picture that stops a thumb: no title card, no logo first. It ends on the logo with noorcodex.com the way the approved film does (light logo on dark, dark logo on light).
- Everything that moves has a reason, starts and stops softly, and every change from one picture to the next is one movement, not a cut to something unrelated.
- The narrator's lines come from the script file (`social/noor-films/scripts/src/<series>.txt`, form in BRIEF.md there). A second reader may be correcting the wording right now: read the lines from the file when the film is built, find them by their order, never copy the sentence into your code unless it is short text drawn in the picture. Until the voice exists, estimate a line at 2.45 words a second plus .35 s; when `social/noor-voices/takes/<take>.json` exists its real times are used. Nothing may break when a time changes.
- A verse on screen: Uthmani text (script or `scripts/uthmani` data), a real reciter, everything else silent, enough seconds.
- The bottom 340 px and the right 130 px hold no words (the apps cover them).

**Working here**
- The machine has 4 cores shared with other builders. One render at a time, `nice -n 10`, at most 2 threads (`OMP_NUM_THREADS=2`, `NUMBA_NUM_THREADS=2`; Blender: `scene.render.threads_mode='FIXED'; threads=2`), test stills small (360x640, few samples), never a whole film here: whole films are drawn on the free runners.
- Look at every still you make (Read the picture) and be your own harshest critic: would the owner say "this one looks cheap"? Then do it again. Say plainly in your report which picture is weakest.
- Only touch the files you are given. No git, no push, no other agents, no network beyond api.polyhaven.com and dl.polyhaven.org (CC0) with a generic user agent. Never commit or copy recordings from /tmp/box.
- Temporary files in /home/user/build/<series>/. Python: dense, short, in the style of the file you extend; a one line comment where a choice isn't obvious.

**The older series (scripts approved, voices recorded): where things are**
- Script: `social/noor-films/scripts/<film>.json` (`beats`: one per take, each a list of [English, Arabic]; `sources`). Takes: `social/noor-voices/takes/<film>-f<NN>__<voice>.json/.mp3` (`words` = [start, end, word]); voice F is always `__fd`, never `__f`. A film's `<x>_time.py` turns takes into the times the drawing uses and prints the line for the voice track: write one like its neighbours, with room for the verse and 3 to 4 s for the logo at the end.
- Verses: the Uthmani text and the English come from `social/noor-films/scripts/src/verses.json` (161 verses), or `https://api.alquran.cloud/v1/ayah/<s>:<a>/editions/quran-uthmani,en.sahih`, letter by letter, never from memory. The reciter (Ali al-Hudhaify) is `/mnt/project-files/video-series/recitation/hudhaify-SSSAAA.mp3`, or `https://cdn.islamic.network/quran/audio/128/ar.hudhaify/<number of the verse in the whole Qur'an>.mp3` (save it in the same folder under the same kind of name). `social/noor-voices/heard/SSSAAA.json` has the time of every word when it exists (pull is not yours: ask the file system again later). Show the verse only for the part that is recited, cut between words at a breath. While it is recited nothing moves loudly and no other words are on screen but its translation and reference.
- `social/noor-creations/` (Creations of Allah, The Names, Say It Right, Tonight's Juz): one `<x>.js` + `<x>.html` + `<x>_time.py`; helpers in `kit.js`, `world.js`; stills `PAGE=<x>.html node render.cjs still out.jpg 3 9.5 ...`.
- `social/noor-montage/` (You Asked, cut paper): one `<x>.py` + `<x>_time.py`; helpers in `film.py`, `talk.py`, `cutouts.py`; stills `python3 <x>.py still out.jpg 3 9.5 ...`.
- `social/noor-story/` (The Story, engraving): the same form.
- `social/noor-films/stories/<film>.js` (Myth or Truth, drawn by `quiz.html`): `python3 build.py <film> a ../noor-voices/takes <dir>` then `node render.mjs <dir>/<film>.json <out> at 1.2,7,...`; `looks.py` has the film's row (verse, texts).
- `social/noor-films/long/<film>.shots` + its row in `SETS` of `long/film.py`: a 3D film made of shots of sets in `social/noor-3d/` (`python3 film.py plan <film>`; `shots.py` lists what the sets hold). Reuse shots, build only what is missing, in a set of your own.
- `social/noor-3d/lantern*/` (Little Lantern, felt and wood): one folder a film, `blender.py`, `times.py`, `over.html`.
- Leave a contact sheet of the finished film (20 to 24 frames, every scene, words on) at `/home/user/build/sheets/<film>.jpg`, at most 2000 px wide, and one line a film in `/home/user/build/sheets/<your name>.txt`: length, where the verse stands (from, to, recording, cut), three to five moments where one of the ten sounds could point at something seen (page, drip, air, colour, tick, cup, flutter, click, swirl, songbird).
- If a line of the script is wrong against its own source, don't change it: say it in your report.
