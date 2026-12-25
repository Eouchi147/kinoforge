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
