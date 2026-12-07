# Re-sound queue (GitHub runners)

Push a JSON file here, for example `2026-12-07-true-stories.json`:

    { "stories": ["dominos", "mailchimp"] }

`.github/workflows/busier-stories.yml` then runs one job per story without rendering the picture again: it times the
narration, builds the sound (`lib/sound.py`, the story's `render.json` mood), takes `<id>.mp4` and `<id>-web.mp4` from the
release `busier-stories`, replaces their sound (the picture is copied bit for bit) and uploads both again. A job stops if
the picture and the timeline differ in length by 0.2 s or more: render that story again through `queue/` instead.

Use it when the sound engine changes and the pictures do not. A push that adds a file in `queue/` is always a render;
do not add files to both folders in one push.
