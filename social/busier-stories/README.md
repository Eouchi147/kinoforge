# Busier Stories: narrated true business stories (samples, 3 Dec 2026)

Under-a-minute 9:16 stories for Busier's Instagram and Facebook: hook, problem, turn, payoff, one lesson, a question back.
Facts only from the sources in each `stories/<id>/script.json`; numbers outlets disagree on are left out.

1. `python3 lib/voice.py stories/<id> --models DIR` : Kokoro-82M narration (models from the kokoro-onnx GitHub release:
   kokoro-v1.0.onnx, voices-v1.0.bin; `pip install kokoro-onnx soundfile`) -> voice.wav + timeline.json.
2. `python3 lib/asr.py stories/<id> --model DIR` : Parakeet TDT 0.6B (sherpa-onnx GitHub release) prints what it heard per
   beat (the pronunciation check) and moves caption words to the times it heard them.
3. `python3 lib/sound.py stories/<id> warm|tense|bright` : music played from real recorded instruments (VSCO-2 CE, CC0; set `VSCO_DIR`) and effects played on the same instruments in the key of the music (no recorded noises: Sam, 7 Dec, found the recorded whooshes and page turns unpleasant and asked for simple and pleasant), ducked under the voice, -14 LUFS -> mix.wav. Sam approved this sound on 7 Dec 2026; the synthetic `lib/mix.py` is retired and must not be used for a video he will see.
4. `node harness/dom-render.cjs social/busier-stories --w 1080 --h 1920 --param story=<id> [--param theme=night|paper|pop|ink] [--param until=SECONDS]`, then mux mix.wav. Looks: night (documentary), paper (cut paper on twos, after Paper Kingdom), pop (flat colour fields, hard cuts), ink (motion comic, after Ink and Ember).
Generated wav files are not committed. Nothing is posted: Sam approves every script and video first.
