# Film look (Muse characters, words set in code)

One 13.9 s scene of the cereal story with the look of a studio animated feature. Shown to Sam 3 Dec 2026.

## How it is made
1. Muse on Sam's Mac (needs his screen; see the project memory note on driving Muse). Stills first, then clips:
   - 4 vertical 9:16 stills of the same two made-up characters (TOM tall, curly auburn hair, green hoodie; BEN shorter,
     black hair, round glasses, blue checked shirt) in a small kitchen at night, 2008, TV showing bunting only.
     "No text, letters, numbers or logos anywhere. All packaging, cards and paper are blank."
   - 4 clips, each "animating its image exactly as it is". Clips come as 704x1248, 24 fps, 10 s.
   - Two of the first four failed (a character's hair changed, two actions swapped) and were remade by naming the fault.
2. The cut (24 fps): clip 1 frames 0..77, clip 2 frames 0..40, clip 3 frames 0..105, hero clip frames 1..109.
   Cuts at 3.25 s, 4.96 s and 9.375 s, on the narration beats.
3. Words: the hero box front is plain cream in the clip. `label.py` draws the OBAMA O's label with the $40 sticker;
   `comp.py` tracks the panel in every frame and lays the label on it. No word is ever drawn by the video model.
4. Upscale to 1080x1920 (lanczos, light unsharp), then `lib/finish.py ... --fps 24` for captions and sound.

## Limits, plainly
- Needs Sam's Mac and about ten minutes of his screen per scene. Not renderable on GitHub runners.
- Character drift between shots is the main risk. Check every clip frame by frame, remake by naming the fault.
- Source is 704x1248, upscaled. Fine on a phone, soft on a big screen.
- AI-made footage: label it where the platform asks (docs/decisions/0012). Instagram may add its own AI tag.
- The second box on the table stays blank (too small to carry CAP'N McCAIN'S legibly).
- No likeness of the real founders or of any politician; the TV shows bunting only.
