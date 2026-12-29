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

### Picture
| Measure | Reference | KILN trailer | Do next time |
|---|---|---|---|
| Darkest 1% (0 = black) | 0.077 | 0.144 | Less haze and fog, deeper blacks |
| Brightest 1% (1 = white) | 0.936 | 0.778 | Brighter highlights on skin, sky and windows |
| Contrast (spread of brightness) | 0.213 | 0.156 | About a third more contrast |
| Average brightness | 0.485 | 0.396 | Brighter daytime scenes |
| Colour saturation | 0.371 | 0.454 | Slightly calmer colours, fewer all-orange frames |
| Fine detail | 0.0181 | 0.0151 | Sharper image, richer textures |

By eye: the reference has painted textures, full rooms with many props, clear window light with visible rays, detailed landscapes behind characters, and strong rim light. Its frame is full 16:9 with no black bars.

### Sound
- The reference has about 3 to 5 dB more of its energy in the speech range (1 to 6 kHz) and about 4 dB less in deep bass than the first KILN mix.
- Do not pitch-shift voices with a stretching tool. Change synthesis speed and resample instead.
- Keep voice at least 13 dB above music and effects.
- Limit music and effects separately, so a loud hit never pushes the voice down.
- Every fall, hit, effort and fright needs a human sound from that character.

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

## 12. Every shot (115, average 2.2 s)

| # | Start | Length | Code name | Keyframe |
|---|---|---|---|---|
| 1 | 0:00.00 | 3.90 s | ember | 001_0m00.00s_ember.jpg |
| 2 | 0:03.90 | 3.10 s | drought | 002_0m03.90s_drought.jpg |
| 3 | 0:07.00 | 1.70 s | nighttown | 003_0m07.00s_nighttown.jpg |
| 4 | 0:08.70 | 1.25 s | nightman | 004_0m08.70s_nightman.jpg |
| 5 | 0:09.95 | 3.10 s | sleep | 005_0m09.95s_sleep.jpg |
| 6 | 0:13.05 | 3.95 s | cardtr | 006_0m13.05s_cardtr.jpg |
| 7 | 0:17.00 | 1.55 s | wide | 007_0m17.00s_wide.jpg |
| 8 | 0:18.55 | 1.07 s | dukewalk | 008_0m18.55s_dukewalk.jpg |
| 9 | 0:19.62 | 1.30 s | bowwave | 009_0m19.62s_bowwave.jpg |
| 10 | 0:20.92 | 2.08 s | tamwork | 010_0m20.92s_tamwork.jpg |
| 11 | 0:23.00 | 2.32 s | tamcu | 011_0m23.00s_tamcu.jpg |
| 12 | 0:25.32 | 1.54 s | dukelook | 012_0m25.32s_dukelook.jpg |
| 13 | 0:26.86 | 1.59 s | twoshot | 013_0m26.86s_twoshot.jpg |
| 14 | 0:28.45 | 1.75 s | dukestill | 014_0m28.45s_dukestill.jpg |
| 15 | 0:30.20 | 1.82 s | kick | 015_0m30.20s_kick.jpg |
| 16 | 0:32.02 | 0.53 s | teeter | 016_0m32.02s_teeter.jpg |
| 17 | 0:32.55 | 0.93 s | fall | 017_0m32.55s_fall.jpg |
| 18 | 0:33.48 | 1.44 s | impact | 018_0m33.48s_impact.jpg |
| 19 | 0:34.92 | 1.10 s | gasp | 019_0m34.92s_gasp.jpg |
| 20 | 0:36.02 | 2.16 s | hatroll | 020_0m36.02s_hatroll.jpg |
| 21 | 0:38.18 | 2.37 s | stomp | 021_0m38.18s_stomp.jpg |
| 22 | 0:40.55 | 1.47 s | tamreach | 022_0m40.55s_tamreach.jpg |
| 23 | 0:42.02 | 1.53 s | nobody | 023_0m42.02s_nobody.jpg |
| 24 | 0:43.55 | 2.47 s | eye | 024_0m43.55s_eye.jpg |
| 25 | 0:46.02 | 1.33 s | freeze | 025_0m46.02s_freeze.jpg |
| 26 | 0:47.35 | 1.27 s | incrowd | 026_0m47.35s_incrowd.jpg |
| 27 | 0:48.62 | 1.58 s | kilncu | 027_0m48.62s_kilncu.jpg |
| 28 | 0:50.20 | 3.22 s | river | 028_0m50.20s_river.jpg |
| 29 | 0:53.42 | 2.20 s | mud | 029_0m53.42s_mud.jpg |
| 30 | 0:55.62 | 1.88 s | birth | 030_0m55.62s_birth.jpg |
| 31 | 0:57.50 | 1.55 s | power | 031_0m57.50s_power.jpg |
| 32 | 0:59.05 | 1.57 s | prayers | 032_0m59.05s_prayers.jpg |
| 33 | 1:00.62 | 2.83 s | gold | 033_1m00.62s_gold.jpg |
| 34 | 1:03.45 | 1.50 s | name | 034_1m03.45s_name.jpg |
| 35 | 1:04.95 | 1.20 s | feet | 035_1m04.95s_feet.jpg |
| 36 | 1:06.15 | 1.40 s | pastcrowd | 036_1m06.15s_pastcrowd.jpg |
| 37 | 1:07.55 | 1.33 s | pastduke | 037_1m07.55s_pastduke.jpg |
| 38 | 1:08.88 | 1.24 s | pickup | 038_1m08.88s_pickup.jpg |
| 39 | 1:10.12 | 1.10 s | brush | 039_1m10.12s_brush.jpg |
| 40 | 1:11.22 | 1.64 s | giveback | 040_1m11.22s_giveback.jpg |
| 41 | 1:12.86 | 1.26 s | dropped | 041_1m12.86s_dropped.jpg |
| 42 | 1:14.12 | 0.90 s | tamtear | 042_1m14.12s_tamtear.jpg |
| 43 | 1:15.02 | 1.93 s | turn | 043_1m15.02s_turn.jpg |
| 44 | 1:16.95 | 2.17 s | whoiam | 044_1m16.95s_whoiam.jpg |
| 45 | 1:19.12 | 2.30 s | whatiam | 045_1m19.12s_whatiam.jpg |
| 46 | 1:21.42 | 1.40 s | dukefear | 046_1m21.42s_dukefear.jpg |
| 47 | 1:22.82 | 1.43 s | storm | 047_1m22.82s_storm.jpg |
| 48 | 1:24.25 | 1.17 s | eye2 | 048_1m24.25s_eye2.jpg |
| 49 | 1:25.42 | 0.70 s | stamp | 049_1m25.42s_stamp.jpg |
| 50 | 1:26.12 | 0.50 s | windup | 050_1m26.12s_windup.jpg |
| 51 | 1:26.62 | 0.70 s | fistlens | 051_1m26.62s_fistlens.jpg |
| 52 | 1:27.32 | 0.44 s | hit | 052_1m27.32s_hit.jpg |
| 53 | 1:27.76 | 1.39 s | release | 053_1m27.76s_release.jpg |
| 54 | 1:29.15 | 1.47 s | behind | 054_1m29.15s_behind.jpg |
| 55 | 1:30.62 | 2.93 s | inch | 055_1m30.62s_inch.jpg |
| 56 | 1:33.55 | 2.63 s | sky | 056_1m33.55s_sky.jpg |
| 57 | 1:36.18 | 1.20 s | bow | 057_1m36.18s_bow.jpg |
| 58 | 1:37.38 | 2.04 s | kneel | 058_1m37.38s_kneel.jpg |
| 59 | 1:39.42 | 1.00 s | allkneel | 059_1m39.42s_allkneel.jpg |
| 60 | 1:40.42 | 4.98 s | bowtotam | 060_1m40.42s_bowtotam.jpg |
| 61 | 1:45.40 | 3.90 s | roofpair | 061_1m45.40s_roofpair.jpg |
| 62 | 1:49.30 | 2.10 s | fixroof | 062_1m49.30s_fixroof.jpg |
| 63 | 1:51.40 | 2.00 s | laugh | 063_1m51.40s_laugh.jpg |
| 64 | 1:53.40 | 2.80 s | belong | 064_1m53.40s_belong.jpg |
| 65 | 1:56.20 | 2.00 s | spot | 065_1m56.20s_spot.jpg |
| 66 | 1:58.20 | 2.40 s | where | 066_1m58.20s_where.jpg |
| 67 | 2:00.60 | 2.80 s | clayfire | 067_2m00.60s_clayfire.jpg |
| 68 | 2:03.40 | 4.20 s | handcrack | 068_2m03.40s_handcrack.jpg |
| 69 | 2:07.60 | 3.00 s | askbreak | 069_2m07.60s_askbreak.jpg |
| 70 | 2:10.60 | 3.00 s | tamans | 070_2m10.60s_tamans.jpg |
| 71 | 2:13.60 | 3.20 s | promise | 071_2m13.60s_promise.jpg |
| 72 | 2:16.80 | 3.00 s | hallwide | 072_2m16.80s_hallwide.jpg |
| 73 | 2:19.80 | 2.80 s | dukeplea | 073_2m19.80s_dukeplea.jpg |
| 74 | 2:22.60 | 2.60 s | queeneyes | 074_2m22.60s_queeneyes.jpg |
| 75 | 2:25.20 | 3.40 s | queencu | 075_2m25.20s_queencu.jpg |
| 76 | 2:28.60 | 4.00 s | queenstand | 076_2m28.60s_queenstand.jpg |
| 77 | 2:32.60 | 2.80 s | wake | 077_2m32.60s_wake.jpg |
| 78 | 2:35.40 | 3.00 s | rows | 078_2m35.40s_rows.jpg |
| 79 | 2:38.40 | 2.10 s | marchwide | 079_2m38.40s_marchwide.jpg |
| 80 | 2:40.50 | 2.10 s | marchlow | 080_2m40.50s_marchlow.jpg |
| 81 | 2:42.60 | 1.80 s | cinder | 081_2m42.60s_cinder.jpg |
| 82 | 2:44.40 | 2.80 s | rainstreet | 082_2m44.40s_rainstreet.jpg |
| 83 | 2:47.20 | 3.40 s | kilnrain | 083_2m47.20s_kilnrain.jpg |
| 84 | 2:50.60 | 2.80 s | tamrain | 084_2m50.60s_tamrain.jpg |
| 85 | 2:53.40 | 4.20 s | stand | 085_2m53.40s_stand.jpg |
| 86 | 2:57.60 | 1.80 s | gate | 086_2m57.60s_gate.jpg |
| 87 | 2:59.40 | 1.00 s | card1 | 087_2m59.40s_card1.jpg |
| 88 | 3:00.40 | 1.40 s | krun | 088_3m00.40s_krun.jpg |
| 89 | 3:01.80 | 1.20 s | kleap | 089_3m01.80s_kleap.jpg |
| 90 | 3:03.00 | 1.20 s | kslam | 090_3m03.00s_kslam.jpg |
| 91 | 3:04.20 | 1.00 s | card2 | 091_3m04.20s_card2.jpg |
| 92 | 3:05.20 | 1.40 s | clash | 092_3m05.20s_clash.jpg |
| 93 | 3:06.60 | 1.00 s | trade | 093_3m06.60s_trade.jpg |
| 94 | 3:07.60 | 1.80 s | cindercu | 094_3m07.60s_cindercu.jpg |
| 95 | 3:09.40 | 1.20 s | tamhit | 095_3m09.40s_tamhit.jpg |
| 96 | 3:10.60 | 1.20 s | dukeshield | 096_3m10.60s_dukeshield.jpg |
| 97 | 3:11.80 | 1.00 s | card3 | 097_3m11.80s_card3.jpg |
| 98 | 3:12.80 | 1.40 s | queenwrath | 098_3m12.80s_queenwrath.jpg |
| 99 | 3:14.20 | 1.20 s | beam | 099_3m14.20s_beam.jpg |
| 100 | 3:15.40 | 0.80 s | shatter | 100_3m15.40s_shatter.jpg |
| 101 | 3:16.20 | 2.40 s | slowfall | 101_3m16.20s_slowfall.jpg |
| 102 | 3:18.60 | 2.60 s | hatrain | 102_3m18.60s_hatrain.jpg |
| 103 | 3:21.20 | 3.60 s | broken | 103_3m21.20s_broken.jpg |
| 104 | 3:24.80 | 3.80 s | hands | 104_3m24.80s_hands.jpg |
| 105 | 3:28.60 | 2.80 s | mend | 105_3m28.60s_mend.jpg |
| 106 | 3:31.40 | 1.80 s | eyesopen | 106_3m31.40s_eyesopen.jpg |
| 107 | 3:33.20 | 2.20 s | queenask | 107_3m33.20s_queenask.jpg |
| 108 | 3:35.40 | 4.20 s | myname | 108_3m35.40s_myname.jpg |
| 109 | 3:39.60 | 2.60 s | charge | 109_3m39.60s_charge.jpg |
| 110 | 3:42.20 | 0.50 s | black1 | 110_3m42.20s_black1.jpg |
| 111 | 3:42.70 | 5.30 s | title | 111_3m42.70s_title.jpg |
| 112 | 3:48.00 | 2.90 s | stinger | 112_3m48.00s_stinger.jpg |
| 113 | 3:50.90 | 1.80 s | purpose | 113_3m50.90s_purpose.jpg |
| 114 | 3:52.70 | 2.70 s | fallTile | 114_3m52.70s_fallTile.jpg |
| 115 | 3:55.40 | 13.60 s | cta | 115_3m55.40s_cta.jpg |

## 13. Every spoken line (57)

| Start | End | Who | Line | id |
|---|---|---|---|---|
| 0:01.00 | 0:03.29 | Narrator | They say every god is born of fire. | p1 |
| 0:04.50 | 0:06.15 | Narrator | This one... was born of mud. | p2 |
| 0:07.40 | 0:11.70 | Narrator | A dying town. An old man. And a boy who was never meant to wake up. | p3 |
| 0:17.50 | 0:20.40 | Narrator | When the Duke rides through town, everybody bows. | a1 |
| 0:21.00 | 0:24.79 | Narrator | Everybody... except one old roofer, who never heard the bells. | a2 |
| 0:25.60 | 0:27.22 | Duke | Is he deaf? Or just stupid? | a3 |
| 0:28.50 | 0:31.18 | Narrator | The Duke didn't shout. He just kicked the ladder. | a4 |
| 0:34.20 | 0:35.92 | Narrator | The old man hit the stones. | a5 |
| 0:36.10 | 0:37.94 | Narrator | His hat rolled across the square. | a6 |
| 0:38.30 | 0:39.60 | Narrator | And the Duke stepped on it. | a7 |
| 0:40.90 | 0:42.88 | Narrator | Nobody moved. Nobody breathed. | a8 |
| 0:43.80 | 0:45.86 | Narrator | And then, the whole world... stopped. | a9 |
| 0:46.70 | 0:49.29 | Narrator | Because in that crowd, stood a boy made of clay. | a10 |
| 0:50.60 | 0:52.74 | Narrator | Forty years ago, this town was dying. | a11 |
| 0:53.45 | 0:57.53 | Narrator | So they took the last mud from the river, and they built themselves a god. | a12 |
| 0:57.80 | 1:00.36 | Narrator | They gave him power. They gave him prayers. | a13 |
| 1:00.65 | 1:03.04 | Narrator | But only the roofer, ever gave him a name. | a14 |
| 1:03.80 | 1:04.43 | Narrator | Kiln. | a15 |
| 1:05.00 | 1:07.75 | Narrator | So Kiln walked. Past the crowd. Past the Duke. | a16 |
| 1:08.90 | 1:12.87 | Narrator | He picked up the hat, brushed off the dust, and put it back where it belonged. | a17 |
| 1:13.10 | 1:14.01 | Kiln | You dropped this. | a18 |
| 1:15.00 | 1:16.64 | Narrator | And then, he turned around. | a19 |
| 1:17.35 | 1:18.67 | Duke | Do you know who I am? | a20 |
| 1:19.45 | 1:20.40 | Kiln | Do you know what I am? | a21 |
| 1:21.70 | 1:25.56 | Narrator | The Duke finally understood why this town never needed walls. | a22 |
| 1:30.60 | 1:32.73 | Narrator | The fist stopped one inch from his face. | a23 |
| 1:33.60 | 1:35.20 | Narrator | The sky behind him, did not. | a24 |
| 1:36.65 | 1:37.16 | Kiln | Bow. | a25 |
| 1:40.00 | 1:45.12 | Narrator | And from that day on, the only man anyone bowed to, was the one fixing their roof. | a26 |
| 1:45.90 | 1:49.08 | Narrator | That summer, he learned the things no god had ever learned. | b1 |
| 1:49.50 | 1:50.73 | Narrator | How to fix a roof. | b2 |
| 1:51.70 | 1:52.60 | Narrator | How to laugh. | b3 |
| 1:53.80 | 1:54.81 | Narrator | How to belong. | b4 |
| 1:56.60 | 1:57.91 | Tam | You missed a spot. | b5 |
| 1:58.60 | 1:59.05 | Kiln | Where? | b6 |
| 2:01.10 | 2:02.80 | Narrator | But clay remembers the fire. | c1 |
| 2:03.70 | 2:07.33 | Narrator | And every time he used his power... a little more of him broke. | c2 |
| 2:08.30 | 2:09.92 | Kiln | Tam? What happens, when I break? | c3 |
| 2:11.30 | 2:13.03 | Tam | Then I'll put you back together. | c4 |
| 2:14.10 | 2:14.72 | Kiln | Promise? | c5 |
| 2:20.10 | 2:22.32 | Duke | My Queen. They have a god. A boy, made of clay. | q1 |
| 2:23.40 | 2:24.21 | Queen | Clay? | q2 |
| 2:25.90 | 2:27.83 | Queen | That river was mine. | q3 |
| 2:29.00 | 2:32.47 | Narrator | She drank the river dry. And now, she wants the last of it. | q4 |
| 2:33.20 | 2:35.11 | Queen | Wake up, my children. | q5 |
| 2:38.90 | 2:41.95 | Narrator | They are not coming for the town. They are coming for him. | q6 |
| 2:47.70 | 2:49.58 | Kiln | They want me. If I go, you all live. | r1 |
| 2:51.20 | 2:53.02 | Tam | You are not going anywhere, boy. | r2 |
| 2:54.40 | 2:56.99 | Tam | You want the boy? You will have to go through the roofer! | r3 |
| 3:07.80 | 3:09.22 | Cinder | You are mud. Just like me. | f1 |
| 3:21.90 | 3:24.13 | Narrator | Break a god, and he is gone forever. | g1 |
| 3:25.20 | 3:28.22 | Narrator | But break a boy... and someone will put him back together. | g2 |
| 3:33.80 | 3:34.84 | Queen | What are you? | g3 |
| 3:36.10 | 3:37.29 | Kiln | My name... is Kiln. | g4 |
| 3:48.90 | 3:50.20 | Tam | You missed a spot. | e1 |
| 3:51.20 | 3:52.36 | Kiln | I did it on purpose. | e2 |
| 3:56.30 | 4:00.78 | Narrator | The full story is coming. Subscribe now, and be there when the fire is lit. | z1 |
