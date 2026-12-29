# KILN: sound and voice pipeline

This file explains how the sound of the KILN hook (98.67 s, 2960 frames at 30 fps) is made:
character voices, sound effects, music, the mix, and the mouth animation that follows the voices.

Everything is code. Python + numpy/scipy + ffmpeg build the sound. The picture side (three.js) reads
the mouth data that the sound scripts write.

All commands below are run from the repo root, because every script uses paths like `hook/audio4/...`.

---

## 1. Short history

| Stage | Voices | Mouths | Where |
|---|---|---|---|
| Earlier films (trailer, valley, night) | Kokoro 82M blends, made locally | Kokoro phoneme times -> nine mouth shapes (`night/lines.py`) | trailer sound chain (`tr/`) is **not** in this repo |
| Hook V1 / V2 | Chatterbox (local, CPU) cloned from Kokoro reference clips (`hook/takes.py`, `hook/refs.py`, `hook/refs2.py`) | Kokoro phoneme timing matched to the chosen take with DTW on mel spectra (`hook/fit.py`) -> `hook/a/lip.json` | `hook/v1/`, `hook/vo/`, `hook/vo2/`, `hook/a/` |
| Hook V3 | Chatterbox for lines, Chatterbox Turbo for laughs, breaths, gasps, screams, whispers. New reference clips in `hook/audio3/ref/` | **Picture was fixed.** Voices were cut and time-stretched to fit the old mouths (`hook/audio3/fit3.py`) | `hook/audio3/` |
| Hook V3 mix | new 8-stem sound design, rooms per place, -15 LUFS | same as above | `hook/audio3/mix3.py`, `run.sh` |
| **Hook V4 (current)** | **Google Gemini TTS** (`gemini-3.8-flash-tts`), free tier. Audio kept exactly as returned | **Mouths are built FROM the chosen audio** (`hook/audio4/lipcues.py`) | `hook/audio4/` |

Why V4 happened: the V3 audit (`docs/notes/KILN_Hook_V3_Audio_Audit.md`) found the V3 voices
sounded robotic. Main causes it lists: the voices were clones of a flat synthetic (Kokoro) voice,
lines were cut out of longer takes, lines were time-stretched by up to 33 % to fit fixed mouths,
the laugh was assembled from pieces, and Chatterbox outputs only 24 kHz. It also found that the
four street lines (r1, k1, r2, k2) played over **closed mouths** (empty cues in `hook/a/lip.json`),
and that the flight scream `y3` contained a spoken "No!" at about 50.75 s.

V4 rules (from the owner):

- Character voices only from Gemini TTS, free tier. Never enable billing.
- No pitch shift, no time stretch, no stitched laughs, no repeated breath clips, no voice cloning.
- Acting direction goes in `speech_metadata.style`. The `text` field holds only the spoken words plus Gemini's own tags (`<gasp>`, `<laugh>`, `<short pause>` ...).
- ElevenLabs is used only for sound effects, music and ambience, never for voices.
- No narrator, no subtitles in the hook, the name KILN is never spoken.
- Mouths are animated from the chosen audio, not the other way round.

---

## 2. Folder map (sound only)

| Path | What is in it |
|---|---|
| `hook/el/` | 32 MP3s from the V1/V2 work: sound effects and music cues `m1`-`m8` (ElevenLabs generated) |
| `hook/audio3/sfx/` | 26 MP3s made for V3: foley, ambience, impacts, monster sounds and music cues `n1`-`n3` (ElevenLabs generated; downloaded by `hook/audio3/get.py`) |
| `hook/audio3/v/` | V3 voice clips, placed and fitted (Chatterbox / Turbo). Still used by V4 for lines that have no Gemini take yet |
| `hook/audio3/ref/` | V3 reference clips (Kokoro blends) that Chatterbox cloned |
| `hook/audio3/takes/` | V3 raw takes |
| `hook/audio3/TOOLS.md` | list of audio tools found on the PC during V3 |
| `hook/audio3/final_check.txt` | last measured result of the V3 phone file |
| `hook/audio4/` | all V4 voice work (section 5) |
| `hook/tl.json` | hook timeline: shot start times `T`, line start times `at`, laugh peak `lq` |
| `hook/a/lip.json` | V2 mouth data, reused unchanged by V3 (used by `src/hook.js`) |
| `hook/audio4/lip.json`, `hook/audio4/tl4.json` | V4 mouth data and V4 timeline (used by `src/hook4.js`) |
| `src/faceact.js` | mouth shapes, `vis()`, `drawMouth()`, moods, eyes |

Not in the repo (too big or re-creatable): rendered frames, `master.wav`, the stems WAVs, finished
MP4s, and the Chatterbox weights (`voicebox/`). Re-run the scripts to make the WAVs again.

---

## 3. Sound effects and music

**Source.** All sound effects, ambience and music files are ElevenLabs generations:
sound effects model `eleven_text_to_sound_v3`, music model `eleven_music_v2_5` (instrumental only),
as recorded in the V3 audit. The text prompts are stored in ElevenLabs, not in this repo.

| Folder | Files |
|---|---|
| `hook/el/` | boom, breath, crack, finger, fire, flare, fly, gasp, giggle, hall, heart, horse, m1-m8, out, punch, shoes, slide, splat, square, start, steps, stop, title, whip, wind |
| `hook/audio3/sfx/` | armor, bigpunch, brazier, clay, cloth, cloud, crumbs, drag, flamesout, frozen, horse2, leather, murmur, n1, n2, n3, peak, roof, rush, sand, shoeturn, snowwalk, stomp, titlehit, village, whoa |

The `m*` and `n*` files are placed on the music stem in the mixes.

**Made in code** inside `mix3.py` / `mix4.py` (no file):

| Function / block | Sound |
|---|---|
| `swish(d,f0,f1,pk,w)` | air moved by a hand, cape or ball: band-passed noise that sweeps in pitch; every call is different |
| `pulse(d,f0,f1)` | controlled low hit: a falling sine (for example 120 -> 43 Hz) with soft saturation |
| "pressure" block | a slow hum (52 / 104.6 / 211 Hz) that grows from 30.3 s to Kiln's leap |
| Nobody block | a 41 Hz sub tone under Nobody's scene |
| `step()` | eight different snow steps cut from `snowwalk` |

---

## 4. The V3 mix: `hook/audio3/mix3.py`

Usage: `python hook/audio3/mix3.py` or `python hook/audio3/mix3.py lines`
(`lines` = other version with the four street lines spoken; output goes to `hook/audio3/alt/`).

`hook/audio3/run.sh [lines]` runs the mix, encodes `film.m4a` (AAC 320k) and `phone.m4a`
(AAC 192k), then runs `check3.py` on the film file.

### 4.1 Eight stems

All sound is added into eight stereo stems at 48 kHz. Each stem already holds its own room echo,
so the stems add up exactly to the mix before the limiter.

| Stem | What goes in |
|---|---|
| `dialogue` | spoken lines, screams, the laugh, child giggle |
| `breathing` | breaths, gasps, groans |
| `foley` | steps, leather, armour, clay, swishes |
| `ambience` | village, square, murmur, fire, wind, rush |
| `magic` | time-stop sounds, heartbeats, frozen-time tones, pressure hum |
| `monster` | Nobody: cloth, shoes, stomps, finger, drag, borrowed whispers, sub tone |
| `music` | `m*` and `n*` cues |
| `impacts` | punch, boom, roof hit, title hit, `pulse()` hits |

### 4.2 Main helpers

| Helper | Job |
|---|---|
| `ld(name)` | loads a clip by name. Search order in V3: `hook/audio3/v/`, `hook/audio3/sfx/`, `hook/el/` |
| `put(stem, clip, at, db, ...)` | places a clip. Options: `a`/`z` cut points, `on` (the moment inside the clip that must land exactly on `at`), `rate` (resample), `pan`/`pan2` (pan sweep), `place` + `wet` (room), `lp`/`hp` filters, `fi`/`fo` fades, `far` (distance: duller, quieter, more room), `env` (gain curve), `rev` (reverse) |
| `lvl(clip, db)` | gain that brings the loudest 0.2 s of a clip to `db`; short clicks are held by their peak |
| `P(name, at, db, stem, ...)` | `put()` with `lvl()` gain: the normal way to place a sound |

### 4.3 Rooms per place

`room()` builds a made-up stereo impulse response: decaying noise, band-limited, with pre-delay and
a few early reflections. It is applied with `fftconvolve`.

| Room | Decay | Band | Used for |
|---|---|---|---|
| `snow` | 0.28 s | 250-3500 Hz | village square; "snow swallows the echo" |
| `frozen` | 2.4 s | 900-9000 Hz | time stands still; thin and glassy |
| `sky` | 0.8 s | 200-2500 Hz | the flight |
| `hall` | 2.3 s | 160-4600 Hz | the Queen's stone hall, title |
| `dark` | 3.3 s | 120-2600 Hz | the hall after the fires go out, Nobody |

### 4.4 Scene order in the script

| Block | Time (s) |
|---|---|
| 1. village square | 0 - 11.25 |
| 2. time stands still | 11.25 - 23.98 |
| 3. time runs again, stare-down | 24 - 39.6 |
| 4. the blow and the flight | 39.64 - 51.77 |
| 5. the stone hall | 51.77 - 70.59 |
| 6. dark | 70.59 - 84.47 |
| 7. Nobody | 84.47 - 93.77 |
| 8. title (one clay hit) | from `T['title']` |

### 4.5 Ducking

The dialogue stem makes a slow envelope (the flight 39.6-52 s counts at 35 %). It is held for
0.22 s and smoothed. Then other stems step back under the words:

| Stem | Max reduction |
|---|---|
| music | 62 % |
| ambience | 40 % |
| foley | 30 % |
| magic | 35 % |
| monster | 35 % |

### 4.6 True silences

- `quiet(a, b)` sets every stem to exact zero between `a` and `b` (8 ms fade in front). Used for the freeze right after 11.25 s.
- The breath before the blow: all stems are zero for the last 0.225 s before the punch.
- The laugh stop at 66.11 s (`LE`): when the Queen sees the hand, every stem except `ambience` stops dead (12 ms fade).
- Before the title: everything fades over 0.12 s and is zero from `T['title'] + 0.02`.
- The last 0.35 s of the film fades out.

### 4.7 Master and limiter

1. All stems are summed and written as `raw.wav` (32-bit float).
2. Loudness is measured with ffmpeg `ebur128`. Target `TG = -15.0` LUFS.
3. ffmpeg chain: `volume`, upsample to 192 kHz, `alimiter=limit=0.76` (about -2.4 dBFS, attack 3 ms, release 90 ms), back to 48 kHz, 24-bit `master.wav`.
4. Steps 2-3 repeat three times so the master lands on -15 LUFS.
5. Stems get one shared gain (kept under -1 dBFS peak) and are written as 24-bit WAVs in `stems/`, plus `stems_reference_mix.wav`. Gains go to `gain.json`.

The script also prints: the peak of each stem, loudness per second, and for each line how many dB
the dialogue sits over the rest (300-6000 Hz band).

V3 result (`hook/audio3/final_check.txt`): -15.2 LUFS, LRA 9.5, true peak -1.4 dBTP, 0 clipped samples.

---

## 5. V4 voices: `hook/audio4/`

### 5.1 Scripts

| File | Job |
|---|---|
| `gen.py` | first Gemini TTS test: two takes each for Kiln, Prince, Queen with library voices. `--dry` prints the requests and sends nothing |
| `check.py` | no-cost checks: is the key accepted, does the model exist, list voices -> `voices.json` |
| `find_voices.py` | searches the voice library (free call) -> `library_search.json` |
| `design.py` | makes one designed voice per character (type `prompted`) and speaks test lines -> `designed/`, `designed_voices.json`. Kiln's design was refused (child voice) |
| `audition.py`, `audition2.py` | join test takes into one audition WAV (1.2 s silence between) and measure each take |
| `measure.py` | quick measure of any WAV files given as arguments |
| `hook_lines.py` | **all hook lines** with acting styles; makes the takes |
| `lipcues.py` | **picks one take per line**, places it in its shot window, builds mouth cues from the audio |
| `mix4.py` | **V4 mix**: the V3 sound design with the new voices |
| `preview.sh` | cuts a 3-shot preview video (Prince, Kiln, Queen) |

### 5.2 Casting

| Character | Voice | Source |
|---|---|---|
| Kiln | library voice `en-us-assistant-3` | `cast.json` (chosen after `hook_lines.py cast`) |
| Prince | designed voice | `designed_voices.json` -> `prince.id` |
| Ash Queen | designed voice | `designed_voices.json` -> `queen.id` |
| Nobody | designed voice | `designed_voices.json` -> `nobody.id` |

Kiln candidates tried (`KILN_CANDIDATES` in `hook_lines.py`): `leda`, `achernar`,
`en-us-assistant-3`, `en-us-commercial-9`. The casting takes are in `hook_takes/cast_kiln_*.wav`.
Puck was tried first in `gen.py` and rejected (sounded adult). The designed voices are stored in the
owner's Google AI Studio project; `designed_voices.json` lists an expiry of 29 Dec 2027.

### 5.3 Making takes: `hook_lines.py`

```
python hook/audio4/hook_lines.py cast     # Kiln casting: one line in 4 candidate voices
python hook/audio4/hook_lines.py lines    # all hook lines, 1-2 takes each (resumable)
```

- Model `gemini-3.8-flash-tts`, API `v1beta`, `google-genai` SDK (`client.interactions.create`).
- Takes are saved as `hook/audio4/hook_takes/<id>_<n>.wav`, byte for byte as returned.
- A take that already exists is skipped, so the script can be run again every day.
- 6 s pause between requests.
- The key is read only from the `GEMINI_API_KEY` environment variable (or the Windows user environment in the registry). It is never printed; any error text is cleaned of it.

### 5.4 Gemini free-tier limit

- Free tier for `gemini-3.8-flash-tts`: **10 requests per day** (found on 29 Dec 2026).
- Every script (`gen.py`, `design.py`, `hook_lines.py`) **stops at the first 429 / RESOURCE_EXHAUSTED / quota error** and sends nothing more.
- Each take is one request. `hook_lines.py lines` asks for 37 takes in total. 7 of them already exist, so about 30 requests are left: about 3 free days at 10 per day.
- Voice design refuses child voices.
- Free-tier text may be used by Google to improve its products.
- An idea from the handoff note (not in the code yet): one request per character holding all of that character's lines, then cut at the silences. If Gemini ignores the per-line styles, go back to one line per request.

### 5.5 Line list

From `LINES` in `hook_lines.py` (who, words, takes) and `W` in `lipcues.py` (shot window, seconds in
the hook). "Earliest" and "latest" are the limits; "usual" is where the line starts if it fits.
Status = takes in `hook/audio4/hook_takes/` now.

| id | Character | Line (text sent to Gemini) | Takes | Earliest | Usual start | Latest end | Status |
|---|---|---|---|---|---|---|---|
| pg | Prince | `<gasp>` | 2 | 5.56 | 5.56 | 6.9 | made |
| r1 | Prince | How DARE you! Do you know who I am? | 2 | 26.75 | 26.883 | 30.45 | made |
| k1 | Kiln | You hit children. `<short pause>` That is who you are. | 2 | 30.25 | 30.55 | 34.05 | missing |
| r2 | Prince | Kneel, boy! KNEEL! | 2 | 34.10 | 34.15 | 36.15 | missing |
| k2 | Kiln | No. `<short pause>` You kneel. | 2 | 36.10 | 36.233 | 38.40 | made (1 take) |
| kh | Kiln | `<grunt>` | 2 | 38.887 | 38.887 | 39.40 | missing |
| py | Prince | `<scream>` | 2 | 40.32 | 40.32 | 41.8 | missing |
| y1 | Prince | `<scream>` | 1 | 47.05 | 47.05 | 49.4 | missing |
| y2 | Prince | `<shriek>` | 1 | 49.45 | 49.45 | 50.6 | missing |
| pn | Prince | `<groan> <heavy breath>` | 2 | 53.967 | 53.967 | 55.6 | missing |
| q1 | Queen | Who threw you? | 2 | 55.60 | 55.917 | 58.6 | missing |
| p1 | Prince | `<heavy breath>` A child. | 2 | 58.20 | 58.767 | 60.6 | missing |
| ql | Queen | `<chuckle> <chuckle> <laugh> <laugh> <laughter>` | 2 | 60.60 | 60.767 | 66.11 (hard stop) | missing |
| qg | Queen | `<gasp>` | 2 | 71.167 | 71.167 | 72.9 | missing |
| q2 | Queen | It's... still alive. | 2 | 73.05 | 73.767 | 76.3 | made |
| q3 | Queen | What is its name? | 2 | 76.20 | 76.417 | 78.6 | missing |
| p2 | Prince | I don't know. `<short pause>` Nobody knows. | 2 | 78.40 | 78.717 | 81.9 | missing |
| q4 | Queen | `<gasp>` NOBODY! | 2 | 81.50 | 82.217 | 84.4 | missing |
| q5 | Queen | Go and ask. | 2 | 88.80 | 89.067 | 90.95 | missing |
| wn | Nobody | `<whispering>` I know your name. | 1 | 86.0 | 86.0 | 92.0 | missing; not placed by `mix4.py` yet |

Each line also has an acting `style` in `hook_lines.py` (for example r1: "genuine fury, sharp and
loud, offended royal arrogance, voice rising on the question"). Read the file for all of them.

Made so far and placed (`pick4.json`): pg at 5.56 s (0.42 s), r1 at 26.883 s (2.95 s),
k2 at 36.233 s (2.15 s), q2 at 73.311 s (2.989 s; it was too long for the usual start, so it was
moved earlier to end on time). For pg, Whisper heard a word-like sound in both gasp takes;
take 0 was used (see `pick4_report.json`).

### 5.6 Picking takes and building mouths: `lipcues.py`

```
python -I hook/audio4/lipcues.py
```

Needs `faster-whisper` (model `small.en`, CPU) and `kokoro` (used **only** for its British
phonemizer, `lang_code='b'`, `model=False`; no Kokoro audio is made).

For every line id in `W`:

1. Load all takes `hook_takes/<id>_*.wav`.
2. Measure each take: real sound span (envelope over 3 % of max), Whisper words.
3. Rank takes: words correct first (for word lines, Whisper must hear exactly the expected words; for non-word sounds, no words should be heard), then "fits in the shot window", then take number.
4. Trim only the silence around the chosen take (40 ms kept before, 120 ms after). Nothing else is changed.
5. Place it: at the usual start if it fits, else as early as needed so it ends at the latest end.
6. Laugh `ql` only: it is placed to end at 66.11 s (but not before its earliest start, 60.60 s) and cut dead at 66.11 s (8 ms fade), the moment the Queen sees the hand.
7. Write the clip to `hook/audio4/v/<id>.wav`.

Mouth cues for word lines:

1. Whisper gives word times on the chosen clip.
2. Each word is shrunk to its own loud part. Loud bits before the first word (a gasp, a breath) become "mouth opens" cues (`D`, then `X`).
3. Kokoro phonemes of each word are mapped to the nine shapes (table in section 6). Vowels get 2.2x the time of consonants inside the word.
4. If the gap to the next word is over 70 ms, the mouth closes (`X`).
5. Every `A` (lips together) is moved to the real dip in loudness within +-50 ms, then 20 ms earlier.
6. Repeated shapes are merged, cues are at least 18 ms apart, and the line ends on `X`.

Non-word sounds (gasp, laugh, scream, groan) get no mouth cues. They get a loudness curve `env`,
one value per frame (30 fps), which moves the body.

Outputs:

| File | Content |
|---|---|
| `hook/audio4/v/<id>.wav` | chosen take, placed, unchanged except trimmed silence (and the laugh's dead stop) |
| `hook/audio4/lip.json` | mouth data for the render. Lines not made yet keep their V3 entry from `hook/a/lip.json` so the render still works |
| `hook/audio4/pick4.json` | chosen take, start time, length per line |
| `hook/audio4/pick4_report.json` | every take with length, words heard, ok / too long |
| `hook/audio4/tl4.json` | `hook/tl.json` with the new line times, plus `lq` (laugh peak, s into the laugh) and `q4on` (when the "NOBODY!" shout really starts) |

Note: lines still on V3 data in `hook/audio4/lip.json` include k1 and r2, which have **empty
cues** (closed mouths). They will get real cues once their Gemini takes exist.

### 5.7 `lip.json` format

One entry per line id. Times in seconds. `at` is the hook time where the clip starts; cue times
are relative to `at`.

Word line:

```json
"k2": {"at": 36.233, "len": 2.15, "text": "No. You kneel.",
       "cues": [[0, "B"], [0.165, "F"], [0.33, "X"], [1.21, "B"], [1.332, "F"],
                [1.6, "B"], [1.905, "H"], [2.0, "X"], [2.0, "X"]],
       "fit": 1}
```

Non-word sound:

```json
"pg": {"at": 5.56, "len": 0.42, "text": "", "cues": [],
       "env": [0.24, 0.742, 1.0, 0.662, 0.154, 0.017, 0.179, 0.241, 0.222, 0.202, 0.138, 0.059, 0.012, 0]}
```

`env` = loudness per frame (30 fps), scaled so the loudest frame is 1, ending with 0.

### 5.8 The V4 mix: `mix4.py`

```
python -I hook/audio4/mix4.py
```

It is `mix3.py` with these changes:

| Change | Detail |
|---|---|
| Clip search order | `hook/audio4/v/` first, then `hook/audio3/v/`, `hook/audio3/sfx/`, `hook/el/`. So lines without a Gemini take still use their V3 voice |
| Timeline | line times from `pick4.json`; laugh peak `lq` and shout onset `q4on` from `tl4.json` |
| Street lines | always spoken (`ALT=True`): r1, k1, r2, k2 |
| Removed | all character breath clips `b_k*`, `b_p*`, `b_q*` (no repeated breath clips), the Queen's in-breath `q4i`, and the flight scream `y3` (the one with the hidden "No!") |
| Kept | crowd breaths `b_w1`, `b_w2`; Nobody's borrowed whispers `w_k`, `w_q`, `w_p` and the child `giggle` (slowed, some reversed, filtered, 90 % wet dark room) |
| Output | `hook/audio4/mix/`: `raw.wav`, `master.wav`, `stems/`, `stems_reference_mix.wav`, `gain.json` |

Same rooms, ducking, silences, limiter and -15 LUFS target as V3. The street-line check at the end
reads `hook/audio4/lip.json`.

Last recorded V4 result (handoff note `docs/notes/00_START_HERE.md`): -15.1 LUFS, true peak -2.3 dBTP.

### 5.9 Preview: `preview.sh`

Cuts three shots with their V4 sound from frames in `hook/film4/` and `hook/audio4/mix/master.wav`:

| Shot | Time (s) | Line |
|---|---|---|
| Prince | 26.633 - 30.100 | r1 |
| Kiln | 36.033 - 38.467 | k2 |
| Queen | 72.967 - 76.067 | q2 |

Each piece gets a short fade through black. Output `KILN_Hook_V4_voice_preview.mp4` one folder up.
**Note:** the script starts with a hard-coded `cd` to the original working folder. Change that line
before running it from this repo.

---

## 6. Mouth shapes and how the face uses them

### 6.1 The nine shapes

Defined as `VIS` in `src/faceact.js`. Each shape is five numbers:
width (`vw`), open (`vo`), round (`vr`), teeth (`vt`), tongue (`vg`).
The phoneme groups are the `SH` map in `lipcues.py` (same map as `night/lines.py`).

| Shape | Sounds | width | open | round | teeth | tongue | Looks like |
|---|---|---|---|---|---|---|---|
| X | rest, pauses | 1 | 0 | 0 | 0 | 0 | closed, ink line |
| A | p b m | 0.90 | 0 | 0 | 0 | 0 | lips pressed |
| B | s z t d n k g h j i and similar consonants | 1.08 | 0.26 | 0 | 2 | 0 | slightly open, teeth |
| C | ɛ æ ə ʌ | 1.02 | 0.55 | 0 | 1 | 0.55 | open, mid vowel |
| D | ɑ a and the "eye"/"ow" vowels | 0.98 | 1 | 0.12 | 1 | 0.7 | wide open |
| E | ɔ ɜ ɹ and "oy"/"er" | 0.88 | 0.58 | 0.5 | 0.6 | 0.45 | half round |
| F | u ʊ w and "oh" | 0.82 | 0.34 | 1 | 0 | 0.2 | small round |
| G | f v | 0.94 | 0.22 | 0 | 3 | 0 | top teeth on lip |
| H | l | 0.98 | 0.60 | 0.05 | 1 | 1.5 | tongue up |

### 6.2 `vis(cues, t)` in `src/faceact.js`

- Finds the shape active at a given time by walking the cue list.
- Blends three samples (15 ms ahead x0.28, 45 ms ahead x0.44, 20 ms back x0.28), so the jaw eases over about three frames and never pops. The mouth leads the sound a little.
- Teeth are not blended: they take the shape 20 ms ahead.
- Returns `{vw, vo, vr, vt, vg}`.

### 6.3 `drawMouth()` in `src/faceact.js`

- If open (`vo`) is under 0.05: draws one thin ink line, curved by smile (`vs`). This is the simple ink-line mouth the owner asked for.
- Otherwise: a dark filled mouth shape, then tongue (`vg`) and teeth (`vt`) inside it, then the ink outline.
- `Face` in `src/v_human.js` calls it when a face has `mouth: 'vis'`. `src/hcloth.js` and `src/outfit.js` also call it for Tam's mouth (`tamMouth`).

### 6.4 Helpers in the render entry (`src/hook4.js`)

`src/hook4.js` imports `../hook/audio4/lip.json` as `LIP` and `../hook/audio4/tl4.json` as the
timeline. (`src/hook.js` is the V2/V3 version and reads `hook/a/lip.json` and `hook/tl.json`.)

| Helper | What it does |
|---|---|
| `TF(face)` | Every pose's face passes through it. If the face has `talk: [id, v]`, it looks up `LIP[id]`, fades in from 0.12 s before the line to 0.01 s after its start, fades out over the last 0.05 s to 0.10 s after its end, and sets `mouth: 'vis'` with `vis(cues, t - at)`. `v` is the smile value during the line (negative = hard, angry). If `v < -0.5`, the mouth opens 1.55x (max 1.1), widens 1.22x, rounds less, and shows teeth when open |
| `nod(id, t)` | while the line plays, returns how open the mouth is (30 ms behind). Shots add it to head and chest angles, so the head moves with the words |
| `EV(id, t)` | reads the `env` loudness curve of a non-word sound at time t (linear between frames). In `hook4.js` it drives the laugh shot (`ql`): flames and body follow her laugh |

`talk` values used in `src/hook4.js`: k1 -0.55, k2 -0.6, r1 -0.6, r2 -0.7, p1 -0.4, p2 -0.3,
q1 -0.6, q2 -0.6, q3 -0.6, q4 -1.2, q5 -0.1.

`src/mend.js` has its own copies of `TF`, `nod` and `EV` (plus a simpler `sp(id, t)` lookup). `src/kitchen.js` has only `sp(id, t)`.

---

## 7. Measurement and check tools

Nobody in this pipeline can hear. Choices are made from measurements; acting, accent and emotion
must be judged by ear by the owner.

| Tool | Measures |
|---|---|
| `hook/audio4/audition2.py` | joins six test lines into `KILN_hook_voice_audition_1.wav`; per clip: length, sample rate, peak, pitch median and p10/p90 (pyworld `harvest`), Whisper words -> `audition_1.json` |
| `hook/audio4/audition.py` | older version of the same (takes from `takes/`) |
| `hook/audio4/measure.py <wav ...>` | length, pitch median, p10/p90, Whisper words, for any files |
| `hook/audio4/check.py` | free API checks (model exists, voice list). Makes no speech |
| `hook/audio4/pick4_report.json` | written by `lipcues.py`: per take, words heard and fit |
| `mix3.py` / `mix4.py` printout | stem peaks, loudness per second, dialogue-over-rest dB per line |
| `hook/audio3/check3.py <file> [lines]` | full check of an encoded film sound: LUFS, LRA, true peak, clipped samples; level in the planned silences vs 1 s before; mono loss; whether each hit lands on its picture frame (in frames); a phone-speaker simulation (300 Hz-8 kHz, soft clip); Whisper on every line in full and phone versions; a whole-film transcript; checks that the name "Kiln" is never heard and counts "nobody" |
| `hook/audio3/final_check.txt` | last saved result of `check3.py` (V3) |
| `hook/audio3/words.py` | do the finished V3 lines still say the right words |
| `hook/audio3/pick.py` | V3 take measures: word times, Whisper certainty, pitch, pitch movement, brightness, longest gap |
| `hook/audio3/evt.py` | loudness and pitch of non-word takes every 0.1 s |
| `hook/audio3/form.py` | voice size: mean formants F1-F4 |
| `hook/audio3/look.py` | loudness over time of every SFX file in `hook/audio3/sfx/` |
| `hook/chk.py` | older check: are the hits on the picture times (reads `hook/a/master.wav`) |

Note: `check3.py` is written for V3. It reads `hook/a/lip.json` and `hook/tl.json`, so for V4 it
needs the V4 files instead. That change is not made yet.

---

## 8. How to finish V4 (from the handoff notes)

Steps from `docs/notes/NEXT_SESSION_PROMPT.md`, with the files that exist here:

1. Make the missing takes, max 10 requests per day, stop at the first 429:
   `python hook/audio4/hook_lines.py lines`
2. Pick takes, place them, build mouths:
   `python -I hook/audio4/lipcues.py`
3. Mix (8 stems, -15 LUFS):
   `python -I hook/audio4/mix4.py`
4. Bundle the render entry:
   `npx esbuild src/hook4.js --bundle --outfile=out/hook4.bundle.js --log-level=error --loader:.json=json`
   Then re-render only the talking shots (26.6-38.5 s and 55.5-93.8 s) into `hook/film4/`. First delete
   those frames from `hook/film4/`, because `rd.mjs` skips frames that already exist. Then run
   `ENT=hook4 node hook/rd.mjs hook/film4 1 1 0 1 <from> <to>` (frame numbers).
5. Encode like `hook/final2.sh`, but with `hook/audio4/mix/master.wav`.
6. Check: Whisper every line, look at mouth frames at cue times, loudness, and make sure no old V3 voice is left.

Python packages used by the sound scripts: numpy, scipy, soundfile, pyworld, faster-whisper,
kokoro (phonemizer only in V4), google-genai, and pedalboard (V2 and V3 fitting only, not V4). ffmpeg must be on
the PATH.
