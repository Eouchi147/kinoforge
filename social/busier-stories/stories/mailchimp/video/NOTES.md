# Mailchimp, "Two new customers": premium motion graphics (canvas 2D)

Format: flat graphic design in motion, After Effects style. Bold flat geometry, a tight colour system, a strong grid,
crisp vector shapes with grain and soft long shadows. There are no cuts: one shape turns into the next idea.

## Colour system
Deep navy `#0c1434` field, warm off-white `#f5efe4`, electric mint `#3cf0c0` (accent, caption highlight `--hi 3CF0C0`),
warm coral `#ff6b4a`. Busier blue `#2f7df6` and `#79b4ff` only appear in the last beat. Type: Instrument Sans
(variable 400 to 700) from `social/busier-stories/fonts/`.

## The chain of transformations (each keyed to its word in timeline.json)
- Hook (frame 0): an envelope on navy with "$12" (mint "$") and "billion" already set. Three client avatars wire in on "few
  clients", a coral price tag swings on "sold", the type punches on "twelve" and "billion", and a coral underline lands on "dollars".
- Beat 1: the envelope shrinks to a mint dot, which flies (motion blurred) to become the start node of a timeline on "2001".
  The year headline rises digit by digit. Ben (coral, round head) and Dan (mint, square head) rise out of the line on their
  names. The headline shrinks into the "2001" label. A browser window draws itself on "web design agency", and its layout
  blocks cascade in.
- Beat 2: the agency pulls back and six clients pop in. Each one keeps sending request bubbles. From "email" on, every
  bubble in flight morphs into an envelope and piles up in the window. On "built a tool" the layout blocks re-flow into an
  email tool, the pile condenses into one open envelope, and mail goes back to every client on "for them". The tool wobbles
  and a spark pops on "by accident".
- Beat 3: the tool window morphs into a plate. Target rings pop on "goal". Cutlery slides in on "cover". A layered lunch
  drops in on "lunch" while a progress ring fills. A row of days fills on "every day". The plate morphs into a day card.
  Two customers drop in and a mint badge counts 0, 1, 2. Ben jumps on "celebrated". On "Two!" the badge flies to the
  centre, bursts into a mint field and becomes a huge navy counter disc with a "2", with rays, a shock ring, confetti and
  a camera kick.
- Beat 4: the disc becomes the navy field. A glowing ring shields the founders, and coral arrows carrying coins hit it and
  bounce off on "never", "took", "outside" and "investment". The ring dents and ripples at each hit.
- Beat 5: the shield collapses to a dot, the timeline races to 2021, and the headline odometer rolls 2001 to 2021. The
  "Intuit" card slides in. A dashed slot and a mint chevron appear on "agreed to buy", then the "Mailchimp" card snaps into
  the slot. A $0 counter rolls with weight and lands on "twelve" with an overshoot and a camera kick. "billion" slams in on
  its word, and the underline and a ripple land on "dollars" (it bookends the hook layout).
- Beat 6: a cream circle wipes in from the counter. "The lesson", then each word rises on its spoken word, with "keep
  asking for." in coral. Five customers keep popping coral question bubbles. All their bubbles merge into one.
- Beat 7 (re-keyed 5 Dec to "Busier is one system that gets you found, answers every customer and books the job"): the
  big navy bubble shows "?", then "can I book?" word by word. On "Busier" it morphs into a phone, and the line travels
  into its chat. A shopfront builds on "one". On "system" a blue frame draws round shop and phone, the shop snaps in and
  a blue clasp locks them into one unit. On "gets you found" the phone shows a search: the shop's result rises to the top
  with a pin, and a big pin drops onto the shop. On "answers" and "customer" the phone ripples and a blue reply arrives.
  A slot fills "Booked" on "books" (tick on "job"). Day turns to dusk and then night (sun sets, moon and stars, shop
  windows light up) and a second slot fills "Booked" on "night". There is no on-screen "website", "AI" or "front desk".
  On "busier.ca" the shop sinks, the ring draws on, the phone shrinks into the node, which pops onto the ring at 45 degrees
  with overshoot, the wordmark slides out from behind the mark, and "More booked customers." and "busier.ca" rise in. The
  hold has life: glow breathing, a highlight travelling round the ring, node ripples, stars, the grid drifting and grain.

Wipes between colour fields are circles. The outgoing scene is drawn outside the circle and the incoming one inside it
(`render` in main.js), so nothing pops.

## Files
- `index.html`: the page. `main.js`: timeline keys, background, camera, wipes, all beats. `kit.js`: easing, springs,
  primitives (figure, envelope, bubble, odometer digit, confetti, motion blur).
- Timeline: fetched from `../timeline.json` (the brief's `../../stories/<id>/timeline.json` resolves to a non-existent
  path from this folder; `../timeline.json` is the same file). Every cue is a word lookup (`buildKeys`), so a re-voice
  re-times the film with no code edits, as long as the words of the script stay the same. `buildKeys` throws on
  any missing word, any non-finite key, or a lesson that is not exactly 8 words, so a script change fails loudly
  instead of silently.

## Render (from the repo root)
```
O=/tmp/claude-0/-home-user/8cb9c912-7713-5653-b22c-03860a7fe2d7/scratchpad/stories-out/mailchimp
node harness/render.cjs social/busier-stories/stories/mailchimp/video --w 1080 --h 1920 --fps 30 --jpg --out $O --mp4
cd social/busier-stories && python3 lib/finish.py $O/video.mp4 stories/mailchimp $O/mailchimp.mp4 --hi 3CF0C0
```
Speed: 0.08 to 0.09 s per frame at 1080x1920 (1441 frames in about 2 minutes). With 4 shared cores, most of the wall
time is the ffmpeg `-preset slow` encode inside render.cjs.

## Weak spots
- The lower third (below y 1250) is background only: grid, dashed arcs and an accent ring. That is by design for the
  captions and the app UI, but the frame is weighted to the top.
- The figures are deliberately minimal and act only with squash, jumps and arms; there is no character acting.
- The 2001 to 2021 roll and the $0 to $12 count flash intermediate digits for a few frames. They read as motion, not as facts.
- On the mint "Two!" field the mint caption highlight would vanish, so a navy plate sits behind the caption position for
  that beat.
- The file is large because of the grain: 168 MB for 48 s at finish.py's default CRF 20, even though the grain is light
  and refreshes every 2 frames. Pass `--crf 23` to finish.py if the upload size matters.
- On the cream lesson and Busier fields, the white captions read only through finish.py's dark outline: legible, but
  weaker than on navy.
