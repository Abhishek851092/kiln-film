# KILN

KILN is an original cinematic toon-3D animated film. A dying town made a god out of river mud. Only an old roofer, Tam, gave him a name: Kiln. Kiln is a porcelain boy with blue glaze hair and gold cracks. He stands up to a cruel Duke, learns to belong, and faces the Ash Queen, her clay army and the giant villain Nobody. Every picture and sound is made from code: three.js r175 scenes are bundled with esbuild and rendered frame by frame in headless Chrome through puppeteer. Python and ffmpeg make the sound and encode the video. No AI video generator and no downloaded 3D models are used.

This repo is a curated copy of the working project. It holds the source code, build and sound scripts, notes, story scripts, character art and small audio files. Big media lives in a GitHub Release (see below).

## What is in this repo

| Folder | What it holds |
|---|---|
| `src/` | All three.js source. Shared code (`base.js`, `human.js`, `v_human.js`, `cast.js`, `cast2.js`, `v_cast.js`, `world.js`, `world2.js`, `painted.js`, `hpaint.js`, `faceact.js`, `khair.js`, `outfit.js`), the hook (`hook.js`, `hook4.js`, `hlib.js`, `hcast.js`, `hset.js`, `hsky.js`, `nobody2.js`), the trailer (`film.js`, `acts.js`), and the other films and test entries. `lips.json` is lip-sync data. |
| `out/` | Small HTML entry pages. Each one loads `<name>.bundle.js`, which esbuild builds from `src/<name>.js`. The bundles are not committed. |
| `hook/` | The 98.67 s hook intro: shot lists, take picking, lip-sync and mix scripts, the frame renderer `rd.mjs`, the encode script `final2.sh`, ElevenLabs sound effects in `el/`, small voice clips in `a/`, and design sheets (`KILN_New_Characters_1.jpg`, `KILN_New_Characters_2.jpg`, `KILN_Nobody_New_Design.jpg`). |
| `hook/audio3/` | Hook V3 sound design: mix, takes, checks. `TOOLS.md` lists the audio tools and their limits. |
| `hook/audio4/` | Hook V4 voices from Google Gemini TTS: `hook_lines.py` (makes lines), `lipcues.py` (picks takes, builds mouths from audio), `mix4.py` (V4 mix), `preview.sh` (preview cut), chosen takes in `v/`, casting in `cast.json`. |
| `audio/` | Sound for the first 91 s film (V1): word timing, `mix.py`, `score.py`, small voice files. |
| `valley/` | The river valley story film (60 s version). `make60.py` builds `src/vfilm60.js`; voice and mix scripts; small voice takes. |
| `storm/` | 30 s storm scene in the kitchen set. `build.py` writes `src/storm.js` from `src/kitchen.js` + `storm/shots.js`. |
| `night/` | 30 s night sound film. `build.py` writes `src/night.js` and `src/night_vfx.js`; voice, sfx, score and mix scripts. |
| `mend/` | The "mend" scene in the kitchen set. `build.py` writes `src/mend.js` from `src/kitchen.js` + `mend/head.js`, `mend/bowl.js`, `mend/acts.js`. |
| `kit/` | Look development: earlier versions of modules (`*_before_storm.js`, `*_v9.js`, `kitchen_m3.js`, ...), face mood and mouth sheets, test frames. |
| `thumb/` | Thumbnail layers and options (`opt.json`), and `sheet.py`, which cuts the character sheets. |
| `timer/` | Live countdown page for long renders (`server.mjs`, `index.html`). |
| `art/characters/` | Character reference images: Kiln, Tam, Duke, Ash Queen, Cinder, and all together. |
| `art/look/` | Look tests: storm V2 vs V3, soft light test, trailer thumbnail. |
| `keyframes/` | `m.mp3`, a 249 s audio file (same length as the final trailer). The keyframe images named in the handoff are not in this copy. |
| `docs/notes/` | Handoff notes, reference comparison, V3 audio audit, captions, next-session prompt. |
| `docs/story/` | Scripts: full film, Part 1 (and its earlier draft), Nobody, Broken Bowl. |
| Root files | `package.json` / `package-lock.json`; trailer tools `render.mjs`, `stills.mjs`, `enc.sh`, `thumb.mjs`, `comp.mjs`; `vrender.mjs` (valley film); character sheets `KILN_costumes.jpg`, `KILN_expressions.jpg`, `KILN_new_look_frames.jpg`; old one-off fixes (`fix*.py`, `scratch_fix.py`), kept only for history. Do not run them. |

## What is NOT in this repo (on purpose)

| Left out | Why |
|---|---|
| Rendered frame sequences (`frames/`, `hook/film2/`, `hook/film4/`, ...) | Several GB. Every frame is a pure function of time, so they can be rendered again. |
| `node_modules/` | Run `npm install`. |
| Built bundles (`out/*.bundle.js`) | Build them with esbuild (see Quick start). |
| The local Chatterbox voicebox source | Third-party tool installed on the original PC; not part of this film. |
| Browser profiles | Private local data. |
| Third-party reference material (frames, audio, story transcript of the reference film) | The look uses a reference film only as inspiration. Its material is not ours to share. |
| Big mixes, stems and finished videos (hook V2/V3 videos, V3 and V4 stems, master WAVs) | Too big for git. They are attached to the GitHub Release `kiln-media-2026-12-30`. |

## Quick start

Needs Node, Google Chrome, ffmpeg, and Python 3 with numpy, scipy and soundfile. Full steps, every script and their arguments: [docs/PIPELINE.md](docs/PIPELINE.md).

Run from the repo root:

```
npm install
npx esbuild src/hook4.js --bundle --outfile=out/hook4.bundle.js --log-level=error --loader:.json=json
ENT=hook4 node hook/rd.mjs hook/film4 1 1 0 1 0 2960
```

`hook/rd.mjs` arguments: `outdir quality subframes worker workers [from] [to]`. It skips frames that already exist, so you can stop and restart it, or run several workers at once (`0 3`, `1 3`, `2 3`).

Encode: follow `hook/final2.sh` (frames + master WAV to a 1920x1080 MP4 and a 1280-wide phone MP4). The master WAVs come from the Release.

Watch out:
- The Chrome path is fixed inside the `.mjs` render scripts.
- Some shell scripts (`hook/st.sh`, `hook/audio4/preview.sh`) `cd` into an absolute path on the original PC, and some audio scripts read a sound library at a fixed path. Change these paths on a new machine.

## Docs

| Doc | What |
|---|---|
| [docs/STYLE_GUIDE.md](docs/STYLE_GUIDE.md) | Look rules and measured picture targets |
| [docs/CHARACTERS.md](docs/CHARACTERS.md) | Every character: look, colours, proportions |
| [docs/PIPELINE.md](docs/PIPELINE.md) | Build, render and encode, step by step |
| [docs/SOUND.md](docs/SOUND.md) | Voices, sound effects, music, mix rules |
| [docs/notes/00_START_HERE.md](docs/notes/00_START_HERE.md) | Hook state on 29 Dec 2026 and measurements |
| [docs/notes/KILN_HANDOFF.md](docs/notes/KILN_HANDOFF.md) | Full project handoff: trailer, story, cast, every shot |
| [docs/notes/KILN_comparison_notes.md](docs/notes/KILN_comparison_notes.md) | Measured gap to the reference look and sound |
| [docs/notes/KILN_Hook_V3_Audio_Audit.md](docs/notes/KILN_Hook_V3_Audio_Audit.md) | Why the old voices sounded robotic |
| [docs/notes/NEXT_SESSION_PROMPT.md](docs/notes/NEXT_SESSION_PROMPT.md) | Prompt and steps to finish hook V4 |
| `docs/notes/KILN_captions_en.srt`, `docs/notes/KILN_Trailer_captions_en.srt` | English captions |
| [docs/story/KILN_Full_Film_Script.md](docs/story/KILN_Full_Film_Script.md) | Full film script |
| [docs/story/KILN_Part1_Script.md](docs/story/KILN_Part1_Script.md) | Part 1 script (current; `KILN_Part1_Script_before_final.md` is the earlier draft) |
| [docs/story/KILN_Nobody_Script.md](docs/story/KILN_Nobody_Script.md) | Nobody script |
| [docs/story/KILN_Broken_Bowl_Script.md](docs/story/KILN_Broken_Bowl_Script.md) | Broken Bowl script |

## Current status (30 Dec 2026)

| Part | State |
|---|---|
| Hook V2 | Picture final. 98.67 s, 2960 frames, angry version. |
| Hook V3 | Same picture, new sound design in 8 stems (dialogue, breathing, foley, ambience, magic, monster, music, impacts). Old Chatterbox voices. |
| Hook V4 | In progress. Every voice from Gemini TTS, mouths built from that audio. Takes chosen so far: `k2`, `pg`, `r1`, `q2` (`hook/audio4/v/`); a 9 s preview shows 3 shots. About 15 lines are left. |
| Gemini limit | Free tier allows about 10 requests per day. Stop at the first 429 error. |

Next steps: [docs/notes/NEXT_SESSION_PROMPT.md](docs/notes/NEXT_SESSION_PROMPT.md) (make the missing lines, then `lipcues.py`, `mix4.py`, re-render only the talking shots, encode V4, check).

## Rules for anyone continuing

Look
- Painted walls + toon 3D, hard sun on faces. Not photorealism.
- Measured targets per frame: mean brightness 88-141, contrast (std) 48-68, darkest 16-49, brightest 215-238, saturation 39-49 %.
- Clean air. No fog unless the story needs it.
- Night is deep night blue, never black. The subject is always readable.
- Do not change the Queen's palace lighting.

Characters
- Faces are locked: the same character looks the same in every shot. Sharp, clean faces and crisp eyes.
- Mouths are simple ink lines. Thick tinted lips were rejected.
- Eyes: the iris nearly fills the eye, dark top, big pupil.
- Hair is grooved locks. The old shiny glaze hair looked like plastic.
- Nobody: 3-4x Kiln's height, bent, long arms, burnt colours, thin slanted eyes, broken horns. He smiles only at special moments. In the hook show ONLY his eyes, his shoes and one finger.

Story and text
- No narrator. No subtitles in the hook. The name KILN is never spoken in the hook.
- Big cinematic text only for the title.

Sound
- ElevenLabs only for sound effects, music and ambience.
- Character voices: Google Gemini TTS (`gemini-3.8-flash-tts`), free tier only. Never enable billing.
- No pitch shift, no time stretch, no stitched laughs, no repeated breath clips, no voice cloning.
- Mouths are animated FROM the chosen audio, never the other way round.
- API keys come only from environment variables. Never print them or write them into a file.

Reference
- The reference film is inspiration only. Do not copy its frames, sound or story, and do not add its material to this repo.
