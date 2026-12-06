# Warby Parker, "Sold out in three weeks": motion graphics (canvas 2D)

Format: flat motion graphics, but with its own grammar: the whole film is seen through a pair of glasses. Each beat
opens through a lens wipe (a pair of tortoiseshell lenses grows from the centre until it fills the frame), and the
field is an optician's: linen hatch, a faint tumbling E chart (drawn as shapes, not letters) under the caption band,
an optometer dial and a focus target. Engine (kit.js, grain, camera drift, impacts) is copied from the Mailchimp film.

## Colour system
Bottle green `#0f2c26`, warm cream `#f4ecdc`, tortoiseshell amber `#eba23c` with tortoise brown spots, signal red
`#e5473a` for complaints, an oxblood field `#2a1012` for the phone storm. Busier blues `#2f7df6` / `#79b4ff` only in the
last beat. Caption highlight `--hi F2B544`. Type: Instrument Sans; Playfair Display 800 only for the two magazine titles.

## Beats (every cue is a word lookup)
- Hook (frame 0 finished): tortoiseshell glasses, a 52-week track already full to a bullseye target, the first three
  weeks standing tall in amber under a bracket, "three weeks". Glasses bounce on "glasses", the target takes the hit on
  "hit" (burst, camera kick), a light sweeps the year on "first year", the words punch on "three" and "weeks". On
  "complaints" red call bubbles burst out, lenses turn red, the right lens cracks on "started".
- Beat 1 (cream): a browser window; "Warby Parker" rises word by word, product cards cascade on "launched online", a
  tear-off calendar "February" then "2010", a cursor clicks a pair on "selling", two bars: the amber one drops on "far",
  labels "far less" and "usual price" on their words.
- Beat 2 (green, spotlight): two generic covers slam in with camera flashes on "GQ" and "Vogue" (names as plain words in
  our type, a generic face in glasses), headline lines write on "wrote", glints sweep on "about it".
- Beat 3 (cream): a full shelf of glasses empties in a rush from "ran" to "stock", a red bar strikes the empty shelf;
  it shrinks away as waitlist tokens fill the frame, accelerating; a plate counts to "20,000" on its word with
  "about" and "people" on theirs.
- Beat 4 (oxblood): nine call cards pop and ring through "People started calling", "!" bubbles on "complain"; four
  generic founders in headsets rise behind a desk on "founders", bow in turn on "apologized", wavy speech lines grow
  on "explained", a sprout in a pot grows on "just" and opens its leaves on "started".
- Beat 5 (night green): customers walk to an apartment door, a knock on "came", one window flares on "apartment"; the
  camera pushes through that window into the room on "found": four founders on an amber couch with laptops, order
  slips pinned on a line on "orders", phones ringing on "calls", customers in the doorway.
- Beat 6 (cream, lesson): the left lens fills amber with a pin on "found", the right lens stays empty and pulses on
  "half"; the 15 lesson words rise on their own words; five customers send bubbles into the empty lens on "reaches";
  on "answer" it fills and every customer gets a tick.
- Beat 7: a demand bar doubles on "doubled" (ghost line at the old height), phones double from three to six and ring
  red on "who would answer every call", with a red "?". On "Busier" the glasses return; the phones line up on top and
  dive into the lenses, one by one, answered in blue, on "answers them all". The frame turns Busier blue and the bridge
  locks with a node on "system"; a small optician's shop sits under the glasses from "one". Left lens: a call rings,
  goes blue and is answered on "receptionist" (headset badge, live waveform, louder on "phone"); a turning globe and a
  voice bubble cycling colours on "caller's own language". Right lens: the shop's website; a chat widget opens on
  "chat" with a question and a blue reply on "website"; it turns into a time picker on "online", one time picked on
  "booking", then "Booked"; a second time books on "night". Labels "AI receptionist", "own language", "chat",
  "online booking" land on their words. Day turns to night (moon, stars, lit shop). On "busier.ca" the left lens
  morphs into the ring, the right lens into the node at 45 degrees, the wordmark slides out, the line and address
  rise; the hold breathes (glow, travelling highlight, node ripples, stars, chart drift, grain).

## Timeline
Fetched from `../timeline.json` (`?tl=` overrides it, only for local drafts). `buildKeys` throws (and logs) on any
missing word, any non-finite key, a lesson that is not 15 words, or any cue name the code reads that was never
looked up (the key table is a Proxy). A re-voice with the same words re-times everything with no code edits.

## Render (from the repo root)
```
O=/tmp/claude-0/-home-user/8cb9c912-7713-5653-b22c-03860a7fe2d7/scratchpad/stories-out/warby-parker
node harness/render.cjs social/busier-stories/stories/warby-parker/video --w 1080 --h 1920 --fps 30 --jpg --out $O --mp4
cd social/busier-stories && python3 lib/finish.py $O/video.mp4 stories/warby-parker $O/warby-parker.mp4 --hi F2B544
```
Speed: about 0.06 s per frame at 1080x1920 (measured on 4 frames: 57 to 61 ms including JPEG encode), so the frames of
a 53 s film take about 2 minutes; the encode dominates.

## Weak spots
- The picture lives in the safe area (y 288 to 1250); the lower third is the E chart only, so frames weigh to the top.
- Figures are minimal (squash, bow, walk bob); no character acting. Four founders are shown as four generic figures.
- In the apartment interior the floor fills the lower half: dark and plain.
- The 20,000 counter flashes intermediate digits while it rolls; they read as motion, not as figures.
- Beat 7 is dense: two lenses, two labels each and a shop. Lens UI is small at phone size; it reads as icons more
  than as an interface.
- On the cream fields the amber caption highlight is weaker than on green.
