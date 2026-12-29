# KILN: full project handoff (read this first)

You are continuing an existing project. Everything here was built from code: no AI video generator, no downloaded 3D models. Read this file, look at `KEYFRAMES/` and `KILN_Characters/`, then the source in `kiln_film/src/`. Keep the characters, look and sound below unless the user asks for a change.

## 1. What the user wants
- Original cinematic toon-3D story, ultra premium look, English video. Reply to the user in simple Hindi/Hinglish.
- Kiln is the main character. The trailer is done; a full film of about 30 minutes is planned later, only when the user asks.
- No ElevenLabs for KILN; voices and sound are made locally. Do not mix in the user's other projects.
- Quality target: the reference video by Lenda Studio (not included). Apply section 8 to every new video.
- Show a live countdown during long renders (`kiln_film/timer/`).
- Every fall, hit, effort and fright needs a human sound from that character.

## 2. What is finished
| File | What it is |
|---|---|
| `KILN_Trailer_1080p_v2.mp4` | Final trailer, 4:09, 1920x1080, 30 fps, 7470 frames, clean voices |
| `KILN_Trailer_share_v2.mp4` | Same trailer, 145 MB |
| `KILN_1080p.mp4` | First 91-second film (V1) |
| `KILN_Trailer_Thumbnail.jpg` | 1280x720 thumbnail, "BOW, KID!" |
| `KILN_Characters/` | Character sheets, 2560x1440: front, three-quarter, back, face |
| `*_captions_en.srt` | English captions |

The videos are only in the FULL zip. The CHAT zip has code, sheets, keyframes, captions and an MP3 of the final sound.

## 3. Story
A dying town made a god out of river mud 40 years ago. Only Tam, the old roofer, gave him a name: Kiln. The Duke kicks Tam's ladder because he did not bow; Kiln stops time, returns the hat, and stops his fist one inch from the Duke's face. Kiln then learns to fix roofs, laugh and belong, but each use of power cracks him. The Ash Queen, who drank the river, wakes a clay army led by Cinder, Kiln's dark double. Kiln breaks while saving Tam. Tam mends him with gold. "What are you?" "My name... is Kiln." Ends with title, a roof joke and a subscribe call.

## 4. Characters
| Character | Look | Main colours in code |
|---|---|---|
| Kiln (hero) | Porcelain boy, about 3 heads tall, dripping blue glaze hair with three tufts, amber eyes, gold cracks, scarf, vest, chest strap | skin #fff0de, glaze #1d4a9e, iris #e2820e, vest #2f5fa8, scarf #e8952a, pants #5a4636, boots #6b3d25 |
| Tam (roofer) | White beard, green patched hat with feather, red plaid shirt, patched trousers | skin #d99a72, shirt #b5503a, hat #3f7a55 |
| Duke | Swept white hair, gold band, white goatee, blue eyes, tall red collar, red coat, lace, navy cape | skin #f6d3c0, coat #8c1730, waistcoat #2a2438, gold #d9ae58 |
| Ash Queen | Very tall, spiked crown, long pale hair, slit red-orange eyes, black robe with ember edges | see `src/cast2.js` |
| Cinder | Kiln's body in burnt black clay, red glaze hair, slit red eyes, ember cracks | skin #2c2530, iris #c41a10, vest #4a1420 |
| Clay army | Up to 260 instanced soldiers with glowing red eyes | `Army` in `src/cast2.js` |

Kiln's proportions in scene units: hip height .53, thigh .235, shin .225, torso .36, head radius .25, shoulder half-width .128. The other bodies are in `cast.js` and `cast2.js`.

## 5. How the picture works
- three.js 0.175.0, esbuild 0.28.2, puppeteer-core 26.3.0, headless Chrome with d3d11. Made on an Intel Iris Xe laptop.
- Every frame is a pure function of time, so any frame can be rendered alone and in any order.
- Default grade in `film.js` `draw()`: exposure 1.10, saturation 1.12, contrast 1.16, vignette .30, grain .032, anamorphic .45, bar value .4444 (wide letterbox). Shots override these.
- Motion blur comes from averaging several sub-frames across half a frame's duration (default 4, set per shot).
- The final render took about 50 minutes with 3 workers, near 1 second per frame per worker.

| Source file | Contents |
|---|---|
| `src/base.js` | Maths, noise, painted textures, toon material (rim, gloss, subsurface, crackle) |
| `src/human.js` | Body rig, face, mouth shapes, hair, cloth, walk, pose blending |
| `src/cast.js`, `src/cast2.js` | Kiln, Cinder, Tam, hat, Duke, villagers; Queen, army |
| `src/world.js`, `src/world2.js` | Sky, village, workshop; hall, fire, night town, moon |
| `src/film.js` | Lights, camera, effects, post, first story shots, timeline |
| `src/acts.js` | All later trailer shots, cards, title, call to action |
| `src/thumb.js` | Thumbnail and character sheets |
| `src/lips.json` | Lip-sync data |

`film.js` shots use their own clock: trailer time = shot time + 17 s (`OFF`).

## 6. How the sound works
Chain: `tr/lines.py` -> `voice2.py` -> `place2.py` -> `groan.py` -> `sfx2.py` and `score2.py` -> `curves.py` + `mix3.py` -> `tr/master3.wav`.

Kokoro 82M, American English. Clean pitch: synthesise at a different speed, then resample. Never use a stretching tool such as rubberband; it made the first voices rough.

| Role | Voice blend | Speed | Resample ratio |
|---|---|---|---|
| Narrator | .72 am_michael + .28 am_adam | .94 | .97 |
| Duke | .75 am_eric + .25 am_puck | .95 | 1.00 |
| Kiln | .55 am_puck + .45 af_heart | .92 | 1.12 |
| Tam | .70 am_adam + .30 am_eric | .86 | .91 |
| Queen | .70 af_nova + .30 af_heart | .80 | .95 |
| Cinder | .8 am_puck + .2 am_adam | .88 | .95 |

- "Kiln" in the line "My name... is Kiln" uses the phonemes `kˈɪlnː`; the default was heard as "killed". That take, "Bow" and "Nobody breathed" were re-recorded by hand, so re-running `voice2.py` overwrites them. Keep `tr/clean/`.
- Human sounds are built from each character's own vowels (`groan.py`); 24 placements with times and levels are in `mix3.py`.
- Mix rules: voice at least 13 dB over everything else, music and effects limited on their own, gentle compression, de-essing.

## 7. Measured results for the final trailer
| Check | Result |
|---|---|
| Length | 249.0 s, 7470 frames, sound the same length |
| Loudness | -14.1 LUFS, range 5.3 LU, peak -1.3 dBFS |
| Voice over music and effects | 13 dB or more on all 57 lines |
| Silence before the big hit, then the hit | -44.0 dB, then -8.4 dB |
| Frozen frames | none |
| Black frames | only the opening, title card at 13-17 s, 222.3-222.7 s and the end |
| Speech recognition | most lines exact; "You dropped this" heard as "drop", "Clay?" as "A clay" |

The sound was measured, never listened to. The user was asked to check 0:31-0:34, 0:39 and 3:40 by ear.

## 8. Gap to the reference (fix these next)
