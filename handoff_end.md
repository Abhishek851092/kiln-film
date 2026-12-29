
## 9. Mistakes already solved (do not repeat)
- Punch shot: use a wide lens fist and hold on the inch gap; check the fist never enters the face.
- Flashback hand: check that hand and brush really touch the cheek from the camera's side.
- Black frames during lightning, a grey flash at the hit, and a fading call-to-action text were bugs; look at every flash frame by frame.
- Thumbnail: first version was overexposed and the background too dark; check it at 320 px wide.
- AAC raised the peak to -0.3 dB at 256k; use 320k and check the peak after encoding.
- `freezedetect` needs `d=0.5`; `d=.5` fails and hides the check.
- Set `PYTHONIOENCODING=utf8` for scripts that print phonemes.

## 10. Run it again
Needs Node, Google Chrome, ffmpeg and Python with numpy, scipy, soundfile, torch, kokoro 0.9.4 and faster-whisper 1.2.1. From `kiln_film/`:

```
npm install
node stills.mjs film test 2100,2640 1          # builds out/film.html and two test frames
node render.mjs frames/hd2 1 1 0 3 0 7470      # run three at once, with worker 0, 1 and 2
python tr/place2.py
python tr/mix3.py
bash enc.sh
node thumb.mjs 2 d m                           # thumbnail layers
node comp.mjs d
```

Before running on another computer:
- Two paths are fixed to the original PC: the `cd` line in `sheet.sh`, and the sound library path in the audio scripts (`C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/`). In the FULL zip the library is in `sfx_library/`.
- Chrome's path is fixed in the `.mjs` files.
- `enc.sh` adds the OLD sound (`tr/master.wav`). For the clean version use `tr/master3.wav` with AAC at 320k.
- `mix3.py` needs the large `.npy` music and effect stems, which are only in the FULL zip.
- `fix*.py`, `scratch_fix.py`, `voice.py`, `place.py` and `mix2.py` are old one-off steps, kept for history. Do not run them.

## 11. Not included
- The 7470 rendered frames (5.7 GB); the final video holds the same picture.
- The reference video, its sound and its frames.
- `node_modules`; `npm install` restores it.
- The older trailer with the rough voices. Its picture is identical to v2.

