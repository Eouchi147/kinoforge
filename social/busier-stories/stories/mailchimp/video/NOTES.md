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
- Beat 6 timing (6 Dec): the lesson line holds until "Often" and the question bubbles merge into the next beat's bubble.
- Beat 7, the Busier beat (rebuilt 6 Dec for the new narrator and Sam's direction; about 15.6 s: "Often, it is the simplest
  one: can I book? For a salon or a barber shop, Busier is one system: online booking with your real open times, a chat
  that answers day and night, and every booking sent straight to your phone. busier.ca"). Word by word:
  "Often" the big navy bubble shows "?"; "can I book?" types in word by word; "For" lifts the bubble; "salon" builds the
  shopfront with scissors on its sign and a salon chair in the window; "barber" springs a turning barber pole by the door;
  "Busier" morphs the bubble into a phone and the question travels into its chat; "system" draws the blue frame and clasp
  round shop and phone. "online booking": a navy pill label "online booking" above the frame, and the phone builds a
  booking page (header "online booking", a row of days, six time slots); "real" picks a day and greys out two taken slots;
  "open" lights up the open slots in blue; "times" runs a pulse over them. "chat": the label swaps to "a chat that
  answers", the sun rises and typing dots appear; "answers" brings a blue reply and a slot fills "Booked"; "day" to
  "night" the sky goes dusk to night (sun sets, moon, stars, shop lit), a second question arrives and is answered (a
  small moon in the reply), and a second slot fills "Booked". "every": the label swaps to "straight to your phone" and
  the owner's phone rises above the shop; "sent" and "straight": each "Booked" flies (motion blurred arc) from its slot
  to the owner's phone and lands as a card with a tick; "phone" makes it buzz with a ripple. On "busier.ca" the scene
  sinks, the phone shrinks into the node and the lockup builds as before, holding about 4.5 s to the last frame.
  On-screen words in this beat: "can I book?", "online booking", "a chat that answers", "straight to your phone",
  "Booked", the lockup. No numbers, no times, no names, no logos.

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
Speed (6 Dec, 1633 frames, 54.43 s): 0.10 s per frame at 1080x1920 on frames 1458 to 1460, 0.09 s per frame over
frames 1428 to 1517 (last beat flights and lockup). With 4 shared cores, most of the wall
time is the ffmpeg `-preset slow` encode inside render.cjs.

## Weak spots
- Last beat: the booking page and chat are drawn small inside a 320 px phone; the slot "Booked" text is 18 px at
  1080 wide. The pill label above the frame carries each feature name large. The owner's phone sits close above the
  shop sign. Between the owner's phone rising and the first flight (about 0.6 s) only the ambient motion moves.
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
