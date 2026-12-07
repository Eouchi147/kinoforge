# Render queue (GitHub runners)

Push a JSON file here, for example `2026-12-05-batch1.json`:

    { "stories": ["dominos", "mailchimp"] }

`.github/workflows/busier-stories.yml` then runs one job per story on a free runner: it voices the script
(Kokoro af_heart), checks the speech (Parakeet), builds the sound from real recordings (`lib/sound.py`, `render.json` mood), renders the video page in
`stories/<id>/video/` frame by frame, burns the captions and adds the sound (`lib/finish.py`), and uploads
`<id>.mp4`, `<id>-web.mp4` (720p, under 15 MB), `<id>-cover.jpg` and `<id>-asr.txt` to the release `busier-stories`.
Each story's `render.json` holds its mix mood, caption highlight colour, captions on or off, and the number of render
chunks run side by side. Nothing is posted anywhere: Sam approves every video first.
