# KILN pipeline: how a film is made, end to end

KILN is made only from code. three.js draws every frame in headless Chrome. Python and ffmpeg make the sound, mix it and encode the video. There is no AI video generator and there are no downloaded 3D models.

This file covers the steps in order: setup, scene source, timeline, voices and lips, bundle, render, review, mix and encode. The hook (98.67 s, 2960 frames) is the main example. Other scenes are described after it. A checklist to rebuild the hook is near the end.

All paths are relative to the repo root (`kiln-film/`). Run commands from there, in Git Bash.

---

## 1. The big picture

```
 shot code (hook/stage1.js + hook/fly.txt + hook/queen_shots.txt)
        |  python hook/stage.py
        v
 src/hook.js  <---- hook/tl.json (timeline)  <---- python hook/tl.py  <---- hook/a/len.json (line lengths)
        |     <---- hook/a/lip.json (mouth cues)
        |  npx esbuild ... --bundle
        v
 out/hook.bundle.js  (loaded by out/hook.html)
        |  node hook/rd.mjs  (puppeteer + headless Chrome, one JPEG per frame)
        v
 hook/film2/00000.jpg ... 02959.jpg          hook/a/master.wav (or audio3 / audio4 master)
        \                                     /
         `----------- bash hook/final2.sh ---'
                          |
                          v
          film MP4 (1920x1080) + phone MP4 (1280 wide)
```

Key idea: **every frame is a pure function of time.** Any frame can be rendered alone, in any order, by any number of workers. A crashed render can resume.

---

## 2. Setup

### 2.1 Tools

| Tool | Where it is used | Notes |
|---|---|---|
| Node.js | all `.mjs` scripts, esbuild | The build PC has Node v26.13.0. |
| npm packages | see `package.json` | `npm install` restores `node_modules/` (not in the repo). |
| Google Chrome | every render and still script | Path is fixed in each `.mjs`: `C:/Program Files/Google/Chrome/Application/chrome.exe`. Edit it on another PC. |
| ffmpeg / ffprobe | encoding, audio loading, loudness checks | Must be on `PATH`. |
| Python 3 | timeline, voices, lip cues, mix, checks | Build PC has Python 3.12. |
| Git Bash | all `.sh` scripts | They use bash syntax. |

### 2.2 npm packages (`package.json`, versions from `package-lock.json`)

| Package | Locked version | Used for |
|---|---|---|
| `three` | 0.175.0 | all 3D drawing (r175) |
| `esbuild` | 0.28.2 | bundles `src/<entry>.js` into one browser file |
| `puppeteer-core` | 26.3.0 | drives headless Chrome |
| `postprocessing` | 6.39.6 | listed, but no file in `src/` imports it (checked) |
| `n8ao` | 2.1.2 | listed, but no file in `src/` imports it (checked) |

The only outside imports in `src/` are `three` and three's own example modules (`UnrealBloomPass`, `Pass`, `BufferGeometryUtils`).

### 2.3 Chrome launch settings (frame renderers and most still scripts)

- `headless: 'new'`, `protocolTimeout: 240000` (a few still and debug scripts use a shorter timeout or none, for example `pwall.mjs`, `mend/still.mjs`, `comp.mjs`, `shots.mjs`)
- flags: `--use-angle=d3d11 --enable-gpu --ignore-gpu-blocklist --allow-file-access-from-files` (`comp.mjs` and `pwall.mjs` do not pass the ANGLE / GPU flags)
- frame renderers (`render.mjs`, `vrender.mjs`, `hook/rd.mjs`, `storm/rd.mjs`, `night/rd.mjs`) also add `--disable-background-timer-throttling`
- the page is opened as a local file: `file:///<repo>/out/<entry>.html?q=<q>&n=<n>`

### 2.4 Python packages (from the imports in the scripts)

numpy, scipy, soundfile, Pillow (PIL), pyworld, pedalboard, librosa, faster-whisper (model `small.en` in most scripts; a few use `base.en` or `large-v3-turbo`), torch, kokoro, chatterbox (`chatterbox.tts`, `chatterbox.tts_turbo`), google-genai (`from google import genai`, V4 voices only).

Not every script needs all of these. The picture side needs none of them except Pillow for sheets.

### 2.5 Things to fix before running on a new PC

1. **Hard-coded `cd` to the original working project.** These scripts start with `cd /c/Users/<owner>/Videos/Captures/kiln_film`, so they act on the *working* project, not on this repo:
   `sheet.sh`, `ksheet.sh`, `vsheet.sh`, `vreview.sh`, `v60sheet.sh`, `v60review.sh`, `hook/st.sh`, `hook/audio4/preview.sh`, `storm/finish.sh`, `storm/finish2.sh`, `storm/finish3.sh`, `storm/prev.sh`, `night/finish.sh`, `night/prev.sh`, `night/redo.sh`, `valley/finish60.sh`, `valley/dbg.sh`.
   Remove or change that `cd` line before use. Several `finish*.sh` scripts also write the MP4 to a fixed path outside the repo.
2. **Sound library path.** `audio/mix.py`, `hook/sampsnd.py`, `night/sfx.py`, `storm/mix3.py`, `storm/mix30.py`, `valley/mix.py`, `valley/mix60.py` (and `pack.py`, which packs it) read a free SFX library from a fixed path under the owner's `.claude/skills/vox-doc-sound/sfx/` folder. That library is not in this repo.
3. **Folders the scripts expect but do not create:**
   - `stills/` (written by `stills.mjs`)
   - `valley/stills/` (written by `vst.mjs`, which `hook/st.sh`, `ksheet.sh`, `kexp.sh`, `storm/st.sh`, `night/st.sh` all use)
   - `kit/t/` (read by `kmeas.py`, `kside.py`)
   Make them once: `mkdir -p stills valley/stills kit/t`.
4. **Not in the repo:** `node_modules/`, all rendered frame folders (`hook/film2`, `hook/film4`, `frames/`, `storm/film*`, `night/film`, `valley/film60`), the trailer sound folder `tr/`, the local voice engines (`voicebox/`), the generated master WAVs and the large `.npy` music stems. Scripts that read `tr/` will not run from this repo alone: `valley/voice.py`, `hook/refs.py`, `pack.py`, `scriptcheck.py`, `enc.sh` (`tr/master.wav`), the mixes `night/mix.py`, `storm/mix3.py`, `storm/mix30.py`, `valley/mix.py`, `valley/mix60.py` (room echo `tr/ir.npy`), and through `valley/voice.py` also `lipsync.py`, `storm/lines.py`, `night/lines.py`, `mend/lines.py`.
5. **Bundles are not in the repo.** `out/*.html` files are tiny loaders (`<script src="<entry>.bundle.js">`). Build the bundle before rendering (section 5). `stills.mjs` and `vst.mjs` build it for you; the frame renderers do not.

---

## 3. How a scene file works

Every scene is one ES module in `src/` that builds a three.js world and then exposes functions on `window`:

| Name | Meaning |
|---|---|
| `window.frame(f)` | draw frame `f` (time = f / 30) |
| `window.shot(f)` | same as `frame`, used by the still scripts |
| `window.ready` | set when the scene has finished building |
| `window.SH` | list of `[start time, shot name]` (hook scenes) |

For the hook, these are set by `run(SH, pre, ...)` in `src/hlib.js`.

### 3.1 URL parameters

| Param | Meaning |
|---|---|
| `q` | size scale. `q=1` gives 1920x1080. `q=.5` gives 960x540. |
| `n` | sub-frame multiplier. The renderer averages `round(4*n)` sub-frames. `n=1` gives 4, `n=.5` gives 2. |

Each sub-frame moves time forward by part of 0.4 frame (motion blur), shifts the camera by a sub-pixel (anti-aliasing) and jitters the sun (soft shadows). See `run()` in `src/hlib.js`.

Trick used by `vreview.sh` and `v60review.sh`: they pass `"1&n=2.67"` as the `q` argument, which sets both `q=1` and `n=2.67` (about 11 sub-frames).

### 3.2 Default grade (hook)

The lens and grade defaults live in `run()` in `src/hlib.js`: ink lines, AO, bloom, vignette, grain, contrast 1.36, saturation 0.92, and an exposure gain. Each shot can override them by returning values such as `foc`, `ap`, `exp`, `sat`, `rb` from its shot function.

### 3.3 Source files for the hook

| File | Contents |
|---|---|
| `src/hlib.js` | renderer, camera, lens, light helpers, `run()`; stage for the hook |
| `src/base.js` | maths, noise, painted textures, toon material |
| `src/v_human.js` | character rig: IK joints, lofted clothes, walk, pose blending |
| `src/faceact.js` | acting layer: nine mouth shapes A-H and X, moods, living eyes |
| `src/v_cast.js` | Kiln and Tam |
| `src/hcast.js` | hook cast: Prince, Queen, Wren, horse, villagers (`Folk`), shoes |
| `src/nobody2.js` | Nobody and his long hand |
| `src/outfit.js`, `src/hcloth.js` | painted cloth, fur collars, Tam's mouth |
| `src/khair.js`, `src/hkhair.js` | grooved hair locks for Kiln and Cinder |
| `src/hset.js` | hook sets: snowy square, ash court, title |
| `src/hsky.js` | the flight sets: cloud sea, snow range, dune sea, ash city; gate |
| `src/hpaint.js` | watercolour and ink painted walls and props |
| `src/world.js` | `FX` (dust, puffs, embers, streaks) |
| `src/vfx.js` | painted-look effects: flames, lightning, sparks |
| `src/hook.js` | the hook itself (generated, see 4.1) |
| `src/hook4.js` | V4 entry: same as `hook.js` but reads V4 timeline and lips |

---

## 4. Hook: scene source and timeline

### 4.1 Shot code -> `src/hook.js`

`src/hook.js` is **generated**. Do not edit it by hand if you plan to re-run the generator.

`hook/stage.py` does this:
1. reads `hook/stage1.js` (the full hook with all shots in the snowy square);
2. replaces the old `fly(u,t,n)` function with the one in `hook/fly.txt` (the four flight shots: cloud, mount, sand, roof);
3. swaps the old flight set for `Sky2(HP)` from `src/hsky.js`;
4. replaces the Queen shots `who`, `laugh`, `alive`, `name`, `call` with the versions in `hook/queen_shots.txt`;
5. adds the shared `FURY` face and `LQ` (laugh peak, from `tl.json`'s `lq`, default 1.4);
6. writes `src/hook.js`.

Checked: running this logic on the files in the repo gives a file identical to the current `src/hook.js`.

`hook/new_shots.txt` is not read by any script. Its shots (`wake` ... `hit`) are already inside `hook/stage1.js`.

`hook/fix1.py` ... `fix6.py`, `hook/e1.py` ... `e9.py` are old one-off text patches on `stage1.js` and `src/*.js`. They are history. Do not re-run them.

`src/hook4.js` differs from `src/hook.js` only in two imports:
- `hook/audio4/tl4.json` in place of `hook/tl.json`
- `hook/audio4/lip.json` in place of `hook/a/lip.json`

If you change `hook.js`, copy the change to `hook4.js` (or regenerate and re-apply the two imports).

### 4.2 Timeline: `hook/tl.py` -> `hook/tl.json`

One timeline drives both picture and sound.

- `tl.py` holds the shot list with lengths (list `D`). Some lengths depend on the voice line length from `hook/a/len.json`.
- It writes `hook/tl.json` with:
  - `T`: start time of every shot, snapped to just before a frame edge so no cut mixes two shots; `T1` = the moment frozen time resumes; `end` = 98.667 s.
  - `at`: start time of every voice line = shot start + offset (dict `O`).
- `lq` (laugh peak, now 1.9) is **not** written by `tl.py`. `hook/voices.py` adds it from `hook/a/lq.json`. If you run `tl.py` by hand, put `lq` back, or the laugh falls back to 1.4 s.

The 40 shots (start time in seconds, first frame):

| Shot | Start | Frame | Shot | Start | Frame |
|---|---|---|---|---|---|
| boots | 0.00 | 0 | mount | 47.90 | 1437 |
| arrive | 2.40 | 72 | sand | 49.20 | 1476 |
| phat | 5.20 | 156 | roof | 50.50 | 1515 |
| gasp | 6.80 | 204 | slide | 51.77 | 1553 |
| raise | 8.00 | 240 | who | 55.47 | 1664 |
| fall | 10.00 | 300 | child | 58.07 | 1742 |
| stop | 11.27 | 338 | laugh | 60.47 | 1814 |
| wake | 14.13 | 424 | print | 67.57 | 2027 |
| walkin | 17.03 | 511 | out | 70.47 | 2114 |
| grab | 19.63 | 589 | alive | 72.97 | 2189 |
| snap | 22.53 | 676 | name | 76.07 | 2282 |
| resume | 24.63 | 739 | nobodyknows | 78.27 | 2348 |
| r1 | 26.63 | 799 | call | 81.27 | 2438 |
| k1 | 30.10 | 903 | eyes | 84.47 | 2534 |
| r2 | 34.00 | 1020 | shoes | 86.67 | 2600 |
| k2 | 36.03 | 1081 | ask | 88.67 | 2660 |
| leap | 38.47 | 1154 | finger | 90.97 | 2729 |
| hit | 39.40 | 1182 | title | 93.77 | 2813 |
| boom | 40.20 | 1206 | (end) | 98.67 | 2960 |
| sky | 41.80 | 1254 | | | |
| tam | 44.70 | 1341 | | | |
| cloud | 46.60 | 1398 | | | |

---

## 5. Hook: voices and mouth cues

The picture reads mouth cues from a `lip.json`. Each line has `at` (start time), `len`, `cues` (list of `[time, shape]` with shapes A-H, X) and, for non-word sounds, `env` (loudness per frame, which moves the body). The renderer turns cues into mouth shapes in `src/faceact.js` (`vis`).

There have been three voice versions. Only V4 follows the owner's current voice rules.

| Version | Folder | Engine | Output used by the picture |
|---|---|---|---|
| V2 | `hook/vo/`, `hook/vo2/`, `hook/ref/`, `hook/a/` | Chatterbox (local), Kokoro guides | `hook/a/lip.json`, `hook/a/len.json` |
| V3 | `hook/audio3/` | Chatterbox + Turbo, ElevenLabs SFX/music | no new picture; audio fitted to V2 mouths (see the audit) |
| V4 | `hook/audio4/` | Google Gemini TTS `gemini-3.8-flash-tts`, free tier | `hook/audio4/lip.json`, `hook/audio4/tl4.json` |

### 5.1 V2 chain (what the current `src/hook.js` reads)

1. `hook/refs2.py`: Kokoro guide clips and phoneme times -> `hook/ref/lip.json`.
2. `hook/voices.py`: lists the chosen take per line, writes `hook/pick3.json`, runs `hook/fit.py`, writes `hook/a/len.json`, runs `hook/tl.py`, adds `lq` to `hook/tl.json`, and fixes the `q4` cues.
3. `hook/fit.py`: trims each chosen take, matches the guide's mouth timing to the take with DTW on mel spectra, writes `hook/a/<id>.wav` and `hook/a/lip.json`.

### 5.2 V4 chain (current rules: Gemini voices, mouths FROM the audio)

Rules built into these scripts: free tier only (10 requests per day), key only from the `GEMINI_API_KEY` environment variable (never printed or saved), audio saved exactly as returned, no pitch shift, no time stretch, no stitching.

1. `python hook/audio4/check.py` - free checks: key accepted, model and voices exist.
2. `python hook/audio4/design.py` - designed voices for Prince, Queen, Nobody -> `designed_voices.json`, previews in `designed/`.
3. `python hook/audio4/hook_lines.py cast` - Kiln casting in four library voices. The pick is stored in `cast.json` by hand (no script writes it; `hook_lines.py` reads it).
4. `python hook/audio4/hook_lines.py lines` - all hook lines, two takes each, into `hook/audio4/hook_takes/<id>_<n>.wav`. Resumable.
5. `python -I hook/audio4/lipcues.py` - picks one take per line (Whisper words), places it in its shot window, builds mouth cues from Whisper word times + Kokoro phonemes, writes `hook/audio4/v/<id>.wav`, `lip.json`, `pick4.json`, `pick4_report.json`, and `tl4.json` (`tl.json` plus new line times, `lq` and `q4on`).
6. `python -I hook/audio4/mix4.py` - the mix (section 9).

State on 29 Dec 2026 (from `docs/notes/00_START_HERE.md`): only `pg`, `r1`, `k2`, `q2` have Gemini takes. About 15 lines are still missing. See `docs/notes/NEXT_SESSION_PROMPT.md`.

Helpers in `hook/audio4/`: `gen.py` (first test), `audition.py`, `audition2.py` (audition files + measures), `find_voices.py` (lists library voices), `measure.py` (length, pitch, Whisper words).

---

## 6. Bundle with esbuild

The exact command used for the hook:

```bash
npx esbuild src/hook.js --bundle --outfile=out/hook.bundle.js --log-level=error --loader:.json=json
```

For V4:

```bash
npx esbuild src/hook4.js --bundle --outfile=out/hook4.bundle.js --log-level=error --loader:.json=json
```

`--loader:.json=json` lets the scene import `tl.json` and `lip.json` directly, so the timeline and mouth cues are baked into the bundle. **Re-bundle after every change to `tl.json` or `lip.json`.**

`out/hook.html` and `out/hook4.html` already exist and load these bundles.

---

## 7. Render frames: `hook/rd.mjs`

```
node hook/rd.mjs <outdir> <q> <n> <worker> <workers> [from] [to]
```

| Argument | Meaning |
|---|---|
| `outdir` | folder for `00000.jpg`, `00001.jpg`, ... (created if missing) |
| `q` | size scale, 1 = 1920x1080 |
| `n` | sub-frame multiplier, 1 = 4 sub-frames |
| `worker`, `workers` | this process renders frames where `f % workers == worker` |
| `from`, `to` | frame range, `to` is exclusive. **Default `to` is 2730, which is shorter than the hook (2960). Always pass `0 2960`.** |

Environment variables:

| Var | Default | Meaning |
|---|---|---|
| `ENT` | `hook` | which `out/<ENT>.html` to open (`hook4` for V4) |
| `MINB` | 140000 | if a frame's JPEG data URL is shorter, it prints `BLACK FRAME` and exits with code 2 |

Behaviour:
- **Resumable:** a frame is skipped if its file exists and is larger than 2000 bytes.
- **Safe writes:** each frame is written to `.tmp` first, then renamed.
- JPEG quality 0.95.
- A page error exits with code 1. A lost WebGL context is printed as `CONTEXT LOST`.
- Every 50 frames it prints the worker, frame and ms per frame.

Retry loop (same pattern as `storm/prev.sh` and `night/prev.sh`):

```bash
for k in 1 2 3 4 5; do ENT=hook node hook/rd.mjs hook/film2 1 1 0 1 0 2960 && break; sleep 3; done
```

Several workers, each with its own Chrome:

```bash
for w in 0 1 2; do (for k in 1 2 3 4 5; do node hook/rd.mjs hook/film2 1 1 $w 3 0 2960 && break; sleep 3; done) & done; wait
```

If a frame that should be dark stops the run with `BLACK FRAME`, lower `MINB` for that range (the storm preview used `MINB=20000`, the night preview `MINB=1000`, both at `q=.45`). Look at the frame first: it may be a real bug.

Speed: the trailer handoff notes about 1 second per frame per worker on the build laptop (Intel Iris Xe), 3 workers. Hook timing was not measured here.

### 7.1 Live countdown

`timer/server.mjs` serves a live countdown at `http://localhost:4317`. It counts `.jpg` files in the folder named in `timer/job.json` (`title`, `step`, `dir`, `total`, `after`, `done`). The `job.json` in the repo is from another job; edit it first. `server60.mjs` + `job60.json` are a second copy on port 4318.

---

## 8. Review sheets and checks

| Tool | Use | Output |
|---|---|---|
| `vst.mjs` | `node vst.mjs <entry> <name> <frame,frame,...> [q] [profile]` - builds the bundle and html for `src/<entry>.js`, renders stills with `shot(f)` | `valley/stills/<name>_<f>.jpg` |
| `hook/st.sh` | `bash hook/st.sh <entry> <name> <seconds,...> [q] [width] [cols]` - converts seconds to frames, calls `vst.mjs`, tiles a contact sheet. **Has a hard `cd`** (section 2.5). | `hook/t/<name>.jpg` |
| `hook/lum.py` | `python hook/lum.py <sheet name> <labels,...> <cols>` - mean, 25th and 5th percentile brightness of each tile | printout |
| `kmeas.py` | `python kmeas.py <name>` - mean, std, 2nd/50th/98th percentile brightness and saturation % of `kit/t/<name>_*.jpg` | printout |
| `hook/sheet.py`, `hook/nsheet.py` | character sheets from tiles in `hook/t/_sh/` and `hook/t/_n5/` (tile folders made by `hook/st.sh`; not in the repo) | `hook/KILN_New_Characters_1.jpg`, `_2.jpg`, `hook/KILN_Nobody_New_Design.jpg` |
| `hook/chkfilm.py` | reads all 2960 frames of `hook/film2`: one-frame glitches, frozen frames, black runs, big jumps not at planned cuts, mean brightness per 5 s | printout |
| `hook/chk.py` | are the loud hits in `hook/a/master.wav` on the picture times? | printout |
| `hook/audio3/check3.py` | full check of an encoded sound file: Whisper per line, loudness | printout (`final_check.txt` is the last result) |

To compare with the owner's look targets (mean 88-141, std 48-68, darkest 16-49, brightest 215-238, saturation 39-49 %), `kmeas.py` prints the same kinds of numbers. Which percentile defines "darkest" and "brightest" in those targets is not written in the repo.

Example without the hard `cd` (stills at frames 150, 900, 1800, half size):

```bash
mkdir -p valley/stills
node vst.mjs hook test 150,900,1800 .5 0
```

---

## 9. Sound mix

All three mixes run at 48 kHz, duck music and air under the voice (V3 and V4 also build 8 stems; V2 does not), limit through ffmpeg `alimiter` at 192 kHz, and measure loudness with `ebur128`.

| Version | Command | Inputs | Output |
|---|---|---|---|
| V2 | `python hook/mix.py` | `hook/el/*.mp3` (ElevenLabs SFX and music), `hook/a/*.wav`, `hook/a/lip.json`, `hook/tl.json` | `hook/a/master.wav` (target -14 LUFS) |
| V3 | `bash hook/audio3/run.sh` (`run.sh lines` = street-lines version) | `hook/audio3/v/`, `hook/audio3/sfx/`, `hook/el/` | `hook/audio3/master.wav` (or `alt/`), `film.m4a` (AAC 320k), `phone.m4a` (AAC 192k), then `check3.py` |
| V4 | `python -I hook/audio4/mix4.py` | `hook/audio4/v/` first, then V3 voices and sounds as fallback, `pick4.json`, `tl4.json` | `hook/audio4/mix/master.wav` (24-bit), `mix/stems/*.wav` (8 stems), `stems_reference_mix.wav` |

`hook/mkmix.py` generated `hook/mix.py` (and `hook/chk.py`) from the V1 mix in `hook/v1/mix.py`. Do not re-run it unless you mean to.

The 8 stems in V3/V4: dialogue, breathing, foley, ambience, magic, monster, music, impacts.

Sound rules from the owner: ElevenLabs only for SFX, music and ambience; character voices only from Gemini TTS (free tier); no narrator. `hook/audio3/TOOLS.md` lists the audio tools found on the build PC. `docs/notes/KILN_Hook_V3_Audio_Audit.md` explains the V3 processing chain and why V3 voices sounded robotic.

---

## 10. Encode

### 10.1 Final film: `hook/final2.sh`

```bash
bash hook/final2.sh
```

- Input: `hook/film2/%05d.jpg` at 30 fps + `hook/a/master.wav`.
- One ffmpeg run, the picture is split in two:
  - film: 1920x1080, `libx264 -preset medium -crf 16`, AAC 320k
  - phone: scaled to 1280 wide (lanczos), `-crf 23`, AAC 192k
- Colour: `scale=out_color_matrix=bt709:out_range=tv`, `yuv420p`, tagged `bt709` primaries, transfer and matrix.
- `-movflags +faststart`, length cut at `-t 98.667`.
- Writes `../KILN_Hook_Intro_V2.mp4` and `../KILN_Hook_Intro_V2_phone.mp4` (one folder **above** the repo), then prints stream info.

For V3 or V4, use the same command with the other master (`hook/audio4/mix/master.wav` for V4) and frame folder (`hook/film4` for V4), and a new output name.

### 10.2 V4 voice preview: `hook/audio4/preview.sh`

Cuts three talking shots (26.633-30.100 s, 36.033-38.467 s, 72.967-76.067 s) from `hook/film4` and `hook/audio4/mix/master.wav`, with short fades, and joins them. **Has a hard `cd`.**

### 10.3 Lessons kept from earlier encodes

From `docs/notes/KILN_HANDOFF.md`:
- AAC at 256k raised the peak to -0.3 dB; use 320k and check the peak after encoding.
- `freezedetect` needs `d=0.5`; `d=.5` fails silently.
- Look at every flash frame one by one (black frames and grey flashes were bugs before).

---

## 11. Other scenes in the repo

| Scene | Entry (`src/`) | Built by | Render / stills | Sound | Encode |
|---|---|---|---|---|---|
| Trailer (4:09, 7470 frames) | `film.js` (+ `acts.js`, `cast.js`, `cast2.js`, `human.js`, `world.js`, `world2.js`) | hand-written | `render.mjs` (opens `out/film.html`), `stills.mjs film ...`, `sheet.sh` | made in `tr/` (not in repo); `audio/` holds the first 91 s film's `score.py`, `mix.py`, `place.py`, Whisper tools | `enc.sh` |
| Kitchen look test | `kitchen.js` (+ `painted.js`, `outfit.js`, `khair.js`) | hand-written; backups in `kit/*.js` | `vst.mjs kitchen`, `ksheet.sh`, `kexp.sh` (moods and mouths sheets into `kit/`) | `lipsync.py` + `lipfit.py` -> `kit/a/` | none |
| Painted wall tiles | `pwall.js` (uses `painted.js`) | `npx esbuild src/pwall.js --bundle --outfile=out/pwall.bundle.js` (not automated) | `pwall.mjs <texture names>` -> `kit/<name>.jpg` | - | - |
| Storm (30 s, 900 frames) | `storm.js` | `storm/build.py` = `kitchen.js` + `storm/shots.js` | `storm/rd.mjs` (opens `out/storm.html`), `storm/st.sh`, `storm/prev.sh` | `storm/lines.py`, `storm/fit3.py`, `storm/score30.py` (-> `storm/a/mus.npy`), `storm/mix3.py` -> `storm/a/master.wav` | `storm/finish3.sh` (latest; `finish.sh`, `finish2.sh` older) |
| Storm soft-light test | `storm_soft.js` | - | `storm/soft.mjs` | - | - |
| Night sound film (30 s) | `night.js` + `night_vfx.js` | `night/build.py` (runs `night/mkshots.py`: `storm/shots.js` helpers + `night/scene.js` -> `night/shots.js`) | `night/rd.mjs`, `night/st.sh`, `night/prev.sh` | `night/takes.py`, `night/pick.py`, `night/fit.py`, `night/lines.py`, `night/score.py`, `night/sfx.py`, `night/mix.py` -> `night/a/master.wav` | `night/finish.sh` |
| Broken bowl ("mend") | `mend.js` | `mend/build.py` = `kitchen.js` + `mend/head.js`, `bowl.js`, `acts.js` | `mend/still.mjs <name> <frames> [q] [n] [cols]` (builds, renders, sheets into `mend/test/`) | `mend/lines.py` -> `mend/old/lip.json`; `mend/a/lip.json` holds the current cues; no mix script in repo | none in repo |
| River valley (30 s) | `vfilm.js` (+ `valley.js`, `valley2.js`) | hand-written | `vst.mjs vfilm`, `vsheet.sh`, `vreview.sh` | `valley/voice.py`, `valley/score.py`, `valley/mix.py` | not in repo |
| 1-minute film (60 s, 1800 frames) | `vfilm60.js` | `valley/make60.py` from `vfilm.js` | `vrender.mjs` (opens `out/vfinal.html`), `v60sheet.sh`, `v60review.sh` | `valley/voice60.py`, `valley/score60.py`, `valley/mkmix60.py` -> `valley/mix60.py` | `valley/finish60.sh` (encode + freeze, black, loudness check) |
| Hook design sheets | `hdesign.js`, `nsamp.js` (Nobody: eyes, shoes, one finger), `nsheet.js` | hand-written | `vst.mjs <entry>`, `hook/st.sh` | `hook/sampsnd.py` (sample sound) | - |
| Thumbnail and character refs | `film.js` (`window.thumb`) | `thumb.mjs` / `ref.mjs` bundle `film.js` themselves | `thumb.mjs [q] [tag] [masks]` -> `thumb/<tag>.png`; `ref.mjs` -> `thumb/ref/`; `comp.mjs <text>` -> `thumb/out.png` via `thumb/comp.html` + `thumb/opt.json` | - | - |

Notes:
- `vrender.mjs` opens `out/vfinal.html`, which loads `vfinal.bundle.js`. There is **no** `src/vfinal.js`. Which source was bundled as `vfinal` is not recorded in the repo (probably `src/vfilm60.js`; not verified).
- `valley/*.mjs` (`dbg`, `dbg1`, `feet`, `line`, `png`, `pos`, `ray`) are debug probes for the valley film (black frames, foot sliding, single lossless frames).
- `valley/fix_r*.py`, `valley/p1.py`, `storm/fix1.py`, `mend/ed.py`, `storm/mk.py`, `night/redo.sh` are one-off edits. History only.

---

## 12. Top-level scripts, one by one

| File | What it does |
|---|---|
| `render.mjs` | Frame renderer for the trailer. Same arguments as `hook/rd.mjs`, opens `out/film.html`, no black-frame check. |
| `vrender.mjs` | Frame renderer for the 1-minute valley film. Opens `out/vfinal.html`. Black-frame check only below frame 1770. |
| `stills.mjs` | `node stills.mjs <entry> <name> <frames> [q]`: bundles `src/<entry>.js`, writes `out/<entry>.html`, saves stills to `stills/<name>_<f>.jpg`. |
| `vst.mjs` | Same as `stills.mjs`, but saves to `valley/stills/`, uses a Chrome profile `valley/prof<k>` (`k` = 5th argument, default 0) and waits longer. The general still tool for later scenes. |
| `sheet.sh` | Trailer contact sheet: two `stills.mjs` runs in parallel, tiles 3x5. Hard `cd`. |
| `ksheet.sh`, `kexp.sh` | Kitchen sheets: stills via `vst.mjs kitchen`, tiles into `kit/`. `kexp.sh` makes a moods sheet and a mouths sheet. `ksheet.sh` has a hard `cd`. |
| `vsheet.sh`, `vreview.sh` | Valley 30 s: quick sheet / full-quality review stills into `valley/review/r<round>`. Hard `cd`. |
| `v60sheet.sh`, `v60review.sh` | Same for the 60 s film. Hard `cd`. |
| `enc.sh` | Trailer encode: two halves in parallel, joins them, adds `tr/master.wav` (old sound), writes `../KILN_Trailer_1080p.mp4`. |
| `thumb.mjs`, `ref.mjs`, `comp.mjs` | Thumbnail layers, character reference turnarounds, thumbnail composite (section 11). |
| `shots.mjs` | Reads `window.SHOTS` from the trailer and writes `shots.json` (shot starts and names). |
| `pwall.mjs` | Renders painted textures from `src/painted.js` into `kit/<name>.jpg`. |
| `pack.py` | Built `KILN_HANDOFF.md` from `handoff_top.md`, the comparison notes, `handoff_end.md`, `shots.json` and `tr/times.json`; picked keyframes. Writes outside the repo. |
| `handoff_top.md`, `handoff_end.md` | The parts `pack.py` joins. |
| `srt.py` | Wrote English captions for the first film to a fixed path. |
| `lipsync.py` | Kitchen lines: Kokoro phoneme times -> nine mouth shapes -> `kit/a/lip.json`. Needs `tr/`. |
| `lipfit.py` | Squeezes the last word's mouth shapes so the mouth closes when the voice stops. `python lipfit.py [dir]`. |
| `kmeas.py` | Look measures of each still `kit/t/<name>_*.jpg` (section 8). |
| `kside.py` | Side-by-side of reference frames and KILN frames. Needs `kit/ref/`, which is not in the repo. |
| `scriptcheck.py` | Speech time per scene of the full-film script, from measured speaking rates. Needs `tr/` and a script one folder up. |
| `fixscript.py` | One-off edits to the full-film script. History. |
| `fix2.py` ... `fix7.py`, `scratch_fix.py` | One-off code patches to trailer files (`src/acts.js`, `src/film.js`, `src/cast.js`, `src/cast2.js`, `src/human.js`, `src/world2.js`) and, in `fix5.py` / `fix6.py`, to scripts in `tr/`. History. Do not run. |
| `ghs.py` | Searches GitHub repos (network). Research helper, not part of the pipeline. |
| `shots.json` | Trailer shot list made by `shots.mjs`. |

---

## 13. Rebuild the hook from scratch (checklist)

Run from the repo root in Git Bash. V2 picture with the V2 sound is the only version whose every input is in the repo. V4 needs the missing Gemini takes first.

**Setup**
- [ ] Install Node, Chrome, ffmpeg, Python and the Python packages (section 2).
- [ ] Check the Chrome path in `hook/rd.mjs` and `vst.mjs`.
- [ ] `npm install`
- [ ] `mkdir -p valley/stills stills kit/t`

**Picture source** (skip if you did not change shot code)
- [ ] Edit shots in `hook/stage1.js`, `hook/fly.txt` or `hook/queen_shots.txt`.
- [ ] `python hook/stage.py` -> `src/hook.js`
- [ ] Copy the same change into `src/hook4.js` if you also render V4.

**Timeline and lips** (skip if no voice or shot length changed)
- [ ] V2: `python hook/voices.py` (runs `fit.py` and `tl.py`, adds `lq`). Needs pedalboard and the takes in `hook/vo/`, `hook/vo2/`.
- [ ] V4: `python -I hook/audio4/lipcues.py` (writes `hook/audio4/lip.json`, `tl4.json`).
- [ ] If you ran `python hook/tl.py` alone, make sure `hook/tl.json` still has `"lq"`.

**Bundle**
- [ ] `npx esbuild src/hook.js --bundle --outfile=out/hook.bundle.js --log-level=error --loader:.json=json`
- [ ] (V4) `npx esbuild src/hook4.js --bundle --outfile=out/hook4.bundle.js --log-level=error --loader:.json=json`

**Test stills before the long render**
- [ ] `node vst.mjs hook test 150,900,1800,2500 .5 0` and look at `valley/stills/test_*.jpg`.
- [ ] Check faces, night blue (not black), no fog, the Queen's palace light unchanged, Nobody shown only as eyes, shoes and one finger.

**Render**
- [ ] Edit `timer/job.json` (`dir: "hook/film2"`, `total: 2960`) and start `node timer/server.mjs` if you want the countdown.
- [ ] `for k in 1 2 3 4 5; do ENT=hook node hook/rd.mjs hook/film2 1 1 0 1 0 2960 && break; sleep 3; done`
      (or split over several workers, section 7). V4: `ENT=hook4`, folder `hook/film4`.
- [ ] Confirm 2960 files: `ls hook/film2 | grep -c jpg$`
- [ ] `python hook/chkfilm.py` (glitches, frozen, black, jumps off the cuts).

**Sound**
- [ ] V2: `python hook/mix.py` -> `hook/a/master.wav`, then `python hook/chk.py`.
- [ ] V4: `python -I hook/audio4/mix4.py` -> `hook/audio4/mix/master.wav` + stems.

**Encode and check**
- [ ] `bash hook/final2.sh` (V2). For V4, swap in `hook/film4` and `hook/audio4/mix/master.wav` and a new output name.
- [ ] Check length 98.667 s, 2960 frames, loudness about -14 to -15 LUFS, true peak below -1 dBTP, bt709 tags (`ffprobe`).
- [ ] Watch it. Sound and acting must be judged by ear; the scripts only measure.

---

## 14. Not verified / open points

- Which source file was bundled as `out/vfinal.bundle.js` (no `src/vfinal.js`).
- The exact percentiles behind the owner's "darkest" and "brightest" look targets.
- Render speed of the hook (only the trailer speed is noted).
- How the V3 MP4 was muxed (there is no V3 picture encode script in `hook/audio3/`; `run.sh` makes only the audio files).
- Whether `MINB=140000` passes every legitimately dark hook frame at `q=1`.
