# The 9:47 leak (After hours, plumber)

Built with the shared engine `social/busier-stories/engines/afterhours/` (see its README). This folder holds only the
stub `index.html`; the film is `../plan.json` (shots keyed to words) and `../render.json` (mood tense, captions hi 5FD4F0).

Grammar for this episode: night, cold blue with cyan water and a warm pendant lamp; tense handheld camera (handheld 4),
hard cuts and pans behind a lamp post, camera kicks on "burst" and "answers".

- Hook (frame 0): Maria's kitchen at night, water spraying from under the sink, puddle on the checker floor, clock 9:47,
  Example tag. Push in to the spray on "pipe", back to Maria on "Maria's".
- Search: phone in her hand, "plumber" typed, two generic "Plumber" results. Call: ringing, pan to the first plumber's
  dark shop with the phone ringing in the window, push in on "And rings", voicemail. Hang up, tap the second result.
- Second dark shop: its phone rings, then answers (blue glow and voice wave). AI receptionist screen with the name
  "Plumber"; "What is wrong?", the word "burst" flagged "urgent", put straight through to the owner; pan to the owner at
  home, phone to the ear on "owner".
- 10:30: the van arrives outside Maria's house; kitchen, water off, owner at the sink, "Booked" stamp on "booked".
- Lesson: both shops side by side, only the answering one lit, the van outside it.
- Busier beat: both shops ringing at 9:47; the second shop lights up on "Busier" ("one system"); features on their
  words: "answers every call" (AI receptionist), "books the work" (booking page, Tuesday slot, Booked), "puts the urgent
  ones through" (urgent call, accepted on "you"), "day and night" (sky flips to day and back); lockup on busier.ca.

Re-render (repo root):
```
O=/tmp/claude-0/-home-user/8cb9c912-7713-5653-b22c-03860a7fe2d7/scratchpad/stories-out/ah-plumber-leak
node harness/render.cjs social/busier-stories/stories/ah-plumber-leak/video --w 1080 --h 1920 --fps 30 --jpg --out $O --mp4
cd social/busier-stories && python3 lib/finish.py $O/video.mp4 stories/ah-plumber-leak $O/ah-plumber-leak.mp4 --hi 5FD4F0
```
Speed: 0.065 s per frame at 1080x1920 (draw plus JPEG encode, 6 Dec). No full render made yet (shared cores); checked
on 540x960 stills, a contact sheet and two 3 s motion ranges.

Weak spots: both plumber shops share a layout (colour and facade differ); the "Booked" stamp lands during a busy frame;
the hand is the same drawing in every insert; no mix.wav yet in this folder (lib/mix.py tense must run before finish.py).
