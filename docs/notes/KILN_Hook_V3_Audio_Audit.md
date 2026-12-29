# KILN Part 1: Nobody, hook V3: audio audit

Date: 29 Dec 2026. Read-only audit: no code changed, no audio generated, no credits used, no render.

Sources: project scripts in `kiln_film/hook/` and `kiln_film/hook/audio3/`, the Chatterbox package source in `kiln_film/voicebox/env`, logs (`takes2.log`, `turbo.log`, `turbo2.log`, `run.log`, `final_check.txt`, `pick.txt`, `pick_e.txt`), the ElevenLabs flow `kNY22Tu2nWpZMk2lRPEe` (read only), and new measurements of the finished files.

Labels: **verified** = seen in code, logs or a measurement in this audit. **Not verified** = could not be checked; says why.

---

## 0. Summary

| Question | Short answer |
|---|---|
| Speech engine | **Chatterbox TTS 0.1.7** (Resemble AI), CPU, local weights in `voicebox/cb` |
| Non-verbal sounds | **Chatterbox Turbo** (same package), local weights in `voicebox/turbo` |
| Voice identity | No voice IDs. Each character is a **reference WAV** built from blended **Kokoro-82M** voices, and Chatterbox clones it |
| ElevenLabs | Only **sound effects** (`eleven_text_to_sound_v3`) and **music** (`eleven_music_v2_5`). No ElevenLabs voice, voice ID or voice slot is used (account: 0 of 10 slots) |
| Edge TTS, Piper, Google TTS | Edge TTS 7.4.2 is installed in the system Python but **not used** anywhere in `kiln_film`. Piper and Google TTS are not installed |
| Fallback engine | None in the V3 pipeline. If Chatterbox failed, the script would stop |
| Pitch shift / time stretch | **Yes, both**, at several stages (section 7) |
| Lip sync | The picture was rendered first with fixed mouth shapes. V3 audio was cut and stretched to fit them (section 11) |
| Words at 47–51 s | The Prince's flight screams (`y1`, `y2`, `y3`). They were generated from the text **"[fear] AAAH! AAAAH! No!"**, and `y3` still contains the spoken **"No!"** at about **50.75 s** (section 13) |
| Main reason for "robotic" | The character voices are copies of a **flat synthetic voice (Kokoro)**, and the lines are then **cut from longer takes and stretched** to fit mouths (section 12) |

---

## 1. TTS engine and model

**Verified.**

| Item | Value | Source |
|---|---|---|
| Spoken lines | `chatterbox.tts.ChatterboxTTS`, package `chatterbox-tts 0.1.7` | `audio3/takes.py`, `takes2.py`; `pip list` in `voicebox/env` |
| Weights | `voicebox/cb/t3_cfg.safetensors` (2.13 GB), `s3gen.safetensors` (1.06 GB), `ve.safetensors`, `tokenizer.json`, `conds.pt` | folder listing |
| Non-verbal sounds | `chatterbox.tts_turbo.ChatterboxTurboTTS` | `audio3/turbo.py`, `turbo2.py` |
| Turbo weights | `voicebox/turbo/t3_turbo_v1.safetensors` (1.92 GB), `s3gen_meanflow.safetensors` (1.06 GB), `ve.safetensors`, GPT-2 style tokenizer | folder listing |
| Device | `'cpu'`. `torch 2.6.0+cpu`, `cuda False` | `C.from_local('voicebox/cb','cpu')`; torch check |
| Output sample rate | 24 kHz (`S3GEN_SR = 24000`), then resampled to 48 kHz | package source |
| Watermark | `resemble-perth 1.0.1`, "PerthNet (Implicit) at step 250,000" | logs |
| Python | 3.12.10 in `voicebox/env` | `python --version` |

How a take is made (`audio3/takes2.py`, simplified):

```python
from chatterbox.tts import ChatterboxTTS as C
m = C.from_local('voicebox/cb', 'cpu')
m.prepare_conditionals('hook/audio3/ref/q_e.wav', exaggeration=.5)   # voice = reference clip
torch.manual_seed(100 + n*7)
m.generate(text, exaggeration=ex*[1,1.25,.8,1.1][n],
           cfg_weight=cf, temperature=[.7,.8,.75,.9][n])
# the voice stage (s3gen) runs after all texts, then the Perth watermark is applied
```

The script splits Chatterbox in two stages to save memory. First it makes all speech tokens. Then it unloads that model and turns the tokens into sound. The result is the same as a normal `generate()` call: the same stages and the same watermark.

## 2. Voice per character

**Verified.** There is **no voice ID** for any character. A "voice" is a reference WAV. Chatterbox copies its timbre, accent and much of its speaking style.

| Character | Reference file | How it was built |
|---|---|---|
| Kiln | `hook/ref/k.wav` (8.8 s) | Kokoro blend `0.55 am_puck + 0.45 af_heart`, American (`lang_code='a'`). Speed 0.98/1.10, resampled by 1.10 (≈ +1.7 semitones). Then **+3 semitones** with pedalboard (`hook/refs2.py`) |
| Prince | `hook/audio3/ref/p_a.wav` (8.9 s) | Kokoro blend `0.7 am_eric + 0.3 am_puck`, **British** (`lang_code='b'`), speed 1.0 (`audio3/refs.py`) |
| Ash Queen | `hook/audio3/ref/q_e.wav` (11.2 s) | Kokoro blend `0.6 af_heart + 0.4 af_nova`, British, speed 0.86. Then **−3.4 semitones** with ffmpeg `rubberband=pitch=0.822:formant=preserved` (`audio3/refs_d.py`) |
| Nobody | no voice | Built from the other characters' whispers with the voice removed (section 6) |
| Child (giggle) | ElevenLabs sound effect `giggle` | From V2 (`hook/el/giggle.mp3`) |

The reference texts were written by me, for example the Queen's: *"Come closer. Do not be afraid of me, not yet. I have burned cities for less than this…"*

Built but **not used** in V3: `q_a`, `q_b`, `q_c`, `q_d`, `p_b`.

## 3. Engines in use

| Engine | Installed | Used in V3 | For |
|---|---|---|---|
| Chatterbox (original) | yes | **yes** | all spoken lines |
| Chatterbox Turbo | yes | **yes** | laugh, breaths, gasps, screams, whispers |
| Kokoro 0.9.4 / Kokoro-82M | yes | **indirectly** | only to build the reference clips (section 2) and, in V2, the mouth timing (section 11). Never heard directly in the film |
| ElevenLabs | via connector | **yes, sound and music only** | 26 sound effects + music in V3; more from V1/V2 in `hook/el/` |
| Edge TTS 7.4.2 | yes (system Python) | **no** | not referenced in any `kiln_film` script (searched) |
| eSpeak NG | yes (`C:\Program Files\eSpeak NG`) | **not verified** | Kokoro's phonemizer can call eSpeak for unknown words; I could not confirm it happened |
| Piper, Google TTS (gTTS), Coqui/XTTS, Bark, F5, StyleTTS2, Parler, Dia, Orpheus, CosyVoice | **not installed** | no | — |
| `google-genai` 3.9.0 | yes | no | not used for audio here |

## 4. Fallback or offline engine

**Verified:** the V3 pipeline has **no fallback**. Every voice step is offline (local Chatterbox on CPU). Only the sound effects and music need the internet (ElevenLabs). The files were generated once and stored in `hook/audio3/sfx/` and `hook/el/`. The mix itself runs offline.

## 5. Settings per character and line

Chatterbox has **no "stability", "similarity" or "speed" settings**. Those are ElevenLabs voice settings and do not exist here. The real controls are:

- `exaggeration`: emotional intensity, 0–2
- `cfg_weight`: how strictly it follows the text and pace; lower is slower and freer
- `temperature`: randomness
- `seed`
- `repetition_penalty` 1.2, `min_p` 0.05, `top_p` 1.0 (package defaults, unchanged)

Speed is changed only afterwards by time-stretching.

Chosen takes (`audio3/pick3.json`). Values are computed from the script formulas for that take number (n):

| Line (text in film) | Take | Script | exaggeration | cfg | temperature | seed | Stretch after | Final pitch median (p10–p90) | Pitch movement |
|---|---|---|---|---|---|---|---|---|---|
| Kiln k1 "You hit children. That is who you are." *(alt version only)* | k1_k_0 | takes.py | 0.60 | 0.45 | 0.70 | 100 | none | 188 Hz (120–237) | 4.5 st |
| Kiln k2 "No, you kneel." *(alt only)* | k2_k_0 | takes.py | 0.60 | 0.45 | 0.70 | 100 | 1.00 / 0.97, gap closed | 198 Hz (150–228) | 3.3 st |
| Prince r1 "How dare you. Do you know who I am?" *(alt only)* | r1_a_0 | takes.py | 0.70 | 0.45 | 0.70 | 100 | none | 147 Hz (123–211) | 3.7 st |
| Prince r2 "Kneel, boy… Kneel!" *(alt only)* | r2_a_3 | takes.py | 0.88 | 0.40 | 0.90 | 121 | 1.01 / 1.01, middle removed | 162 Hz (118–231) | 4.2 st |
| Prince p1 "A child." | p1_a_0 | takes.py | 0.65 | 0.40 | 0.70 | 100 | **0.81** (slowed 23 %) | 134 Hz (98–161) | 3.2 st |
| Prince p2 "I don't know. Nobody knows." | p2_a_3 | takes.py | 0.88 | 0.40 | 0.90 | 121 | 1.03 / **0.79**, gap shortened | 198 Hz (119–240) | 4.6 st |
| Queen q1 "Who threw you?" | q1_e_2 | takes2.py | 0.48 | 0.40 | 0.75 | 114 | 0.90 | 182 Hz (115–213) | 4.3 st |
| Queen q2 "It's still alive." | q2t_e_1 | takes2.py | 1.00 | 0.20 | 0.80 | 107 | 1.02 | 161 Hz (115–224) | 4.0 st |
| Queen q3 "What is its name?" | q3_e_1 | takes2.py | 1.00 | 0.35 | 0.80 | 107 | **0.75** (slowed 33 %) | 162 Hz (115–299) | 6.4 st |
| Queen q4 "Nobody!" | q4_e_0 | takes2.py | 0.80 | 0.35 | 0.70 | 100 | 1.01 | 202 Hz (142–268) | 4.0 st |
| Queen q5 "Go and ask." | q5_e_1 | takes2.py | 0.69 | 0.35 | 0.80 | 107 | 1.10 | 165 Hz (141–192) | 2.0 st |

Stretch below 1 means the audio was made **longer** (slower). Pitch figures are measured now on `hook/audio3/v/*.wav` with pyworld `harvest`.

Chatterbox Turbo (`turbo.py`, `turbo2.py`):

- temperature `[.8, 1.0, .9, 1.1][n]`, seed `17 + n*29`, `top_k` 1000, `top_p` 0.95, `repetition_penalty` 1.2, `norm_loudness` True.
- `exaggeration` and `cfg_weight` are **ignored by Turbo**. The package says so: *"CFG, min_p and exaggeration are not supported by Turbo version and will be ignored."*
- Emotion comes **only** from text tags.

## 6. Laughter, breathing, screaming, crying, whispers

All from **Chatterbox Turbo** with paralinguistic tags, then cut by hand-picked time ranges. **Verified.**

Tags the Turbo tokenizer knows: `[angry] [chuckle] [clear throat] [cough] [crying] [dramatic] [fear] [gasp] [groan] [happy] [laugh] [narration] [sarcastic] [shush] [sigh] [sniff] [surprised] [whispering]` (plus `[advertisement]`).

| Sound | Prompt text | Used as |
|---|---|---|
| Queen laugh | `[chuckle] Hm hm hm hm hm.` / `[laugh] Oh... ha ha ha ha! [laugh] HA HA HA HA!` / `[happy] [laugh] Ah ha ha ha ha! Ha ha ha ha ha!` | `ql`: **4 pieces from 3 takes** joined (`laugh3.py`) |
| Queen breaths | `[fear] [gasp] Hhh... [sigh] hhh...` and `[gasp] Hhh!` | `b_q1`, `b_q2`, `qg`, `q4i` |
| Prince breaths | `[groan] Uhh... [sigh] hhh...`, `[cough] Hh... [sigh] hhh...`, `[angry] [sigh] Hhh! Hmph.` | `b_p1`–`b_p6`, `pn`, `pg` |
| Prince screams | `[surprised] AAAAAH!` (punch, `py`) and **`[fear] AAAH! AAAAH! No!`** (flight, `y1`–`y3`) | see section 13 |
| Kiln breaths | `[sigh] Hhh... hhh...`, `[gasp] Hh!`, `[sniff] [sigh] Hhh...` | `b_k1`–`b_k6`; `b_w1`/`b_w2` = Kiln gasps **+4 semitones** used as crowd breaths |
| Kiln effort | `[angry] YAAAH!` | `kh` (the leap) |
| Crying | `[crying]` **not used** anywhere in V3 | — |
| Nobody whispers | `[whispering] Come closer. I know your name.` (Queen), `[whispering] Do you know who I am? Kneel.` (Prince), `[whispering] You kneel. You kneel. Who are you?` (Kiln) | `w_q`, `w_p`, `w_k` |

How the laugh is built (`laugh3.py`):

```python
for f,a,b,t,d,st,g in (('cx_1',1.06,2.12,.36,1.10,0,-13), ('ly_3',4.52,5.68,1.93,1.17,0,-4),
                       ('ly_3',.95,2.36,3.45,1.38,.5,-1), ('lx_2',2.18,2.80,4.80,.62,1.0,0)):
    y = time_stretch(y, SR, stretch_factor=(b-a)/d, pitch_shift_in_semitones=st, high_quality=True)
# then the loudness is forced toward the on-screen shoulder curve:
g = ((E/tb + .12) / (e/big + .12))**.75; g = smooth(clip(g, .18, 2.0)); o *= g   # applied twice
```

The laugh is therefore **stitched, stretched, pitched up by +0.5 and +1 semitone in the later parts, and gain-ridden** between ×0.18 and ×2.0 to follow the animation. The match to the picture curve was only 0.47 correlation (agent's log).

How Nobody's whispers are built (`laugh3.py`): the words are re-synthesised with the **pyworld vocoder** with pitch set to zero and aperiodicity 0.9999. That keeps only breath noise in the shape of the words:

```python
f0,t = pw.harvest(y,s); sp = pw.cheaptrick(y,f0,t,s); ap = np.ones_like(sp)*.9999
w = pw.synthesize(np.zeros_like(f0), sp, ap, s)
```

In `mix3.py` these are then played at 0.55–0.85 speed, some **reversed**, band-limited to 180–3400 Hz and placed in a dark-hall echo at 90 % wet.

## 7. Pitch shifting and time stretching

**Yes. Verified at every stage:**

| Where | Tool | What |
|---|---|---|
| Kiln reference | `pedalboard.time_stretch(..., pitch_shift_in_semitones=3.0)` + resampling by 1.10 | about +4.7 semitones in total, formants shifted with it |
| Queen reference | ffmpeg `rubberband=pitch=0.822:formant=preserved:pitchq=quality` | −3.4 semitones, formants kept |
| Fitting lines to mouths (`fit3.py`) | `pedalboard.time_stretch(high_quality=True)` | factors 0.75–1.10 (table in section 5) |
| Laugh (`laugh3.py`) | same | stretch 0.45–1.02 per piece, +0.5 and +1.0 semitones |
| Crowd breaths `b_w1`, `b_w2` | same | +4 semitones |
| Mix (`mix3.py`) | `scipy.signal.resample_poly` (`rate=`) | changes pitch and speed together. Used on many sound effects, whispers (0.55–0.85) and some breaths (0.92–1.12) |

## 8. Emotional voice acting

This is all that is done for emotion. **Verified:**

1. **Text:** punctuation, capitals and repeated words in the prompt, for example `"Who threw you here? Answer me. Who threw you?"`.
2. **`exaggeration`**: one global number per take (0.48–1.0 in the chosen takes). It cannot be set per word.
3. **`cfg_weight`**: lowered to 0.2–0.45 for slower, freer delivery.
4. **Reference clip**: sets the base character, but it is a flat Kokoro voice (section 12).
5. **Several takes** (4 per line, 3–4 per Turbo sound) with different seeds and temperatures. Then a **choice by measurement**: Whisper word certainty, pitch median, pitch movement and the longest gap between words (`pick.py`). **Nobody listened to any take.**
6. **Context trick:** each line was generated inside a longer sentence, and only the needed phrase was cut out. For example "Who threw you?" was cut from the end of a 3.4 s take (2.29–3.10 s).
7. **Turbo tags** for non-verbal sounds.

There is no emotion model, no per-word prosody control and no human performance anywhere in the chain.

## 9. Sound effects and music

**Verified** from the ElevenLabs flow `kNY22Tu2nWpZMk2lRPEe` (read only) and the scripts:

- **Sound effects:** model `eleven_text_to_sound_v3`, one text prompt per sound. Prompts start with, for example, "Outdoor winter village…", "Leather whip swung…", "Dry terracotta clay…", "Body bursting through…", "Constant roaring wind…", "Dozens of old empty…". One prompt ("Seven year old girl…") **failed with `internal_moderation`**. One sfx node and one music node were never run.
- **Music:** model `eleven_music_v2_5`, instrumental prompts ("Instrumental film score…", "Instrumental horror…", "Original restrained…", "Original intimate horror…", "Original short cinematic…").
- **Download:** `audio3/get.py` fetched the generated MP3s into `hook/audio3/sfx/` (26 files). V1/V2 files are in `hook/el/` (32 files).
- **Made in code (`mix3.py`), no download:**
  - `swish()`: band-passed noise air moves
  - `pulse()`: sine bass hits from 120→43 Hz, with tanh saturation
  - the rising "pressure" hum of 52/104/211 Hz from 30.3 s to the leap
  - Nobody's 41 Hz sub tone
  - the five-shoe stomp layering
- **Credits** (ElevenLabs account, read now): **13,008 of 40,000 used**, starter plan, 0 voice slots used. The agent reported 11,861 → 12,307 for its V3 work (446). Usage has grown by **701 more credits since then**. **Not verified** what used them: it was not this audit (no generation here). Another session using the same account is possible.
- The full prompts are stored in ElevenLabs, not in project files. I did not copy them here.

## 10. Audio processing filters

**Verified** (`fit3.py`, `laugh3.py`, `mix3.py`, `run.sh`):

| Stage | Processing |
|---|---|
| Each line | high-pass 85 Hz (Butterworth, order 2) |
| Each line | **presence boost:** +0.28 × band-pass 2.3–5.2 kHz added in parallel |
| Each line | slow gain rider: lifts quiet parts toward the 60th percentile ×1.2, exponent 0.4, 10 ms smoothing |
| Each line | fades of 6 ms in and 30 ms out, peak-normalised to 0.7 |
| Rooms | **made-up impulse responses:** decaying stereo noise, band-limited, with pre-delay and a few early reflections. Rooms: snow (0.28 s decay), frozen time (2.4 s), sky (0.8 s), stone hall (2.3 s), dark hall (3.3 s). Applied with `fftconvolve` |
| Distance | low-pass `16000·(1−far)²+900` Hz, −9 dB × far, +50 % room |
| Panning | linear gain pan, with optional sweep |
| Ducking | dialogue envelope reduces music by up to 62 %, ambience 40 %, foley 30 %, magic and monster 35 % |
| Silences | sample-exact zeros: freeze 11.254–11.72 s, before punch, laugh stop at 66.11 s, before title |
| Master | ffmpeg `volume`, upsample to 192 kHz, `alimiter limit=0.76` (−2.4 dBFS, attack 3 ms, release 90 ms), back to 48 kHz, 24-bit |
| Encode | AAC 320 kb/s (film), AAC 192 kb/s (phone) |
| Result | −15.2 LUFS, LRA 9.6, true peak −2.1 dBTP (film) / −1.4 dBTP (phone), 0 clipped samples (logs, matches my own re-measurement) |

There is **no** EQ per character, **no** de-esser, **no** real convolution reverb from a real room, and **no** noise reduction.

## 11. Lip synchronisation

**Verified.**

1. **The mouth shapes in the film are not taken from the V3 voices.** They were made in V2 from a **Kokoro rendering of the same text**. Kokoro's phoneme timestamps were mapped to 9 mouth shapes (`night/lines.py`):

   ```python
   SH = {**dict.fromkeys('pbm','A'), **dict.fromkeys('fv','G'), 'l':'H',
         **dict.fromkeys('sztdnkg...','B'), **dict.fromkeys('ɛæəʌ...','C'),
         **dict.fromkeys('ɑaIWɒ','D'), **dict.fromkeys('ɔɜɹYɚ','E'), **dict.fromkeys('uʊwOQ','F')}
   ```

2. In V2, `hook/fit.py` aligned those shapes to the chosen V2 take with **DTW on mel-spectrum features** and wrote `hook/a/lip.json`.
3. The renderer (`src/faceact.js`) turns each shape into mouth width, open, round, teeth and tongue values, eased over three frames: `VIS={X:[1,0,0,0,0], A:[.90,...], B:[1.08,.26,0,2,0], ...}`.
4. **V3 did the reverse:** the picture could not change, so `fit3.py` cut and stretched each new take to fit the old mouth timing (`parts` in `pick3.json`). Example: "What is its name?" was cut from 0.86 s and stretched to 1.15 s (factor 0.75).
5. **Lines with no mouth movement:** in `lip.json` the four street lines (r1, k1, r2, k2) have **`cues: []`**, an empty mouth track. The rendered frames confirm closed mouths. **Cause, verified:** these four entries were written by the branch of `fit.py` meant for laughs and breaths (text `''`, loudness `env` only). That happens when the line is missing from `hook/ref/lip.json`, which still holds only `q1 p1 q2 q3 p2 q4 q5`. `refs2.py` should have added them. Why it did not at that run is **not verified**, as there is no log of it. **This is my V2 mistake. It is also why V2 played these lines over closed mouths.**
6. The laugh, breaths, `kh`, `py` and `pn` move the body from their loudness envelope (`env`), not the lips.
7. The Prince's flight screams `y1`–`y3` have **no entry** in `lip.json`. They were added only in V3 audio, with nothing in the picture tied to them.

No lip-sync tool is installed (no Rhubarb, no Wav2Lip and similar).

## 12. Why the voices still sound robotic

I **cannot hear**. These are the causes I can **show in code and measurements**. Which one you notice most is for your ear to judge.

1. **The voices are copies of a synthetic voice.** All three references are Kokoro-82M blends (section 2). Kokoro has no emotional range; in my own `TOOLS.md` I called it "flat and robotic". Chatterbox clones the reference's timbre and much of its delivery, so it starts from a TTS voice, not a human one. Two references were also pitch-shifted before cloning (Kiln about +4.7 st, Queen −3.4 st), which adds processing artefacts to the base voice.
2. **Lines are cut out of longer takes.** Every Queen line is a fragment, for example 0.81 s from a 3.4 s take. A cut-out phrase loses its own breath-in and onset, and starts mid-melody of a longer sentence.
3. **Time-stretching to fit fixed mouths.** Factors 0.75 (q3), 0.79 (p2), 0.81 (p1), 0.90 (q1), 1.10 (q5). Stretching by 20–33 % with a phase-vocoder method (rubberband/pedalboard) is a known source of "phasey", metallic speech.
4. **Gaps removed inside lines.** p2, r2 and k2 have the pause between their phrases shortened or cut (`parts`), which can make delivery feel spliced.
5. **The laugh is assembled.** It has 4 pieces from 3 takes, stretched, pitch-shifted and gain-ridden ×0.18–×2.0 toward an animation curve (section 6).
6. **Turbo ignores emotion controls.** Its sounds depend only on tags. It also uses a 2-step "meanflow" decoder (`n_cfm_timesteps=2`), built for speed.
7. **24 kHz output.** Chatterbox outputs nothing above 12 kHz. Measured: the references have −100 dB above 12 kHz, and "Who threw you?" has only −30 dB in 4–8 kHz. That makes it dull and "boxed", not airy.
8. **Even-out and presence boost on every line** (section 10) flatten natural loud and soft changes and add an edge at 2–5 kHz.
9. **Nobody's whispers are vocoder noise on purpose.** The pyworld resynthesis with zero pitch is by design artificial.
10. **Selection without listening.** Takes were picked by numbers (Whisper certainty, pitch, movement), and only 4 per line, because each takes 9–38 s on this CPU (logs).

## 13. Words at 00:47–00:51 in the flight

**Verified source:** the **dialogue stem**, from three Prince scream clips placed in `mix3.py`:

```python
for t,n,g,p in ((F0+.45,'y1',-25,-.3), (T['sand']+.25,'y2',-25,.3), (T['roof']+.22,'y3',-23,-.2)):
    P(n,t,g,'dialogue',pan=p,pan2=-p,place='sky',wet=.4,fo=.15)
```

| Clip | Placed at | Cut from | Turbo prompt |
|---|---|---|---|
| y1 | 47.05 s | `t_p_yx_1` 1.00–1.85 s | `[fear] AAAH! AAAAH! No!` |
| y2 | 49.45 s | `t_p_yx_2` 0.72–1.35 s | same |
| y3 | 50.72 s | `t_p_yx_3` 1.95–2.50 s | same |

Whisper on the source takes heard `AAAH! … No!`. In take `yx_3`, **"No!" starts at 1.98 s, inside the 1.95–2.50 s cut**. So `y3` contains the word **"No!" at about 50.75 s**.

Whisper on the V3 dialogue stem (46–51.8 s) heard *"Triple A… Triple A… Two!"*. The "AAAH" screams are spoken by Chatterbox as voiced syllables that sound like words, and "Two!" is the "No!".

Why it happened:

- The prompt asked the TTS to **say words** ("AAAH", "No!") instead of a pure scream.
- The cuts were chosen by time range without checking the words inside each cut.
- The agent's final check only looked for the expected dialogue lines, not for extra words in the flight.

**Ruled out:**

- **V2** has no words there (Whisper heard nothing in 46–51.8 s).
- The ElevenLabs wind/rush/sand sound effects gave Whisper's typical false text "Thanks for watching!", with a high no-speech probability (0.64–0.80). That is a known Whisper error on noise, not real speech. Whether those effects have voice-like texture can only be judged by ear.

## 14. Expressive voice models available now

| Option | Where | Status | Note |
|---|---|---|---|
| Chatterbox (original) | local | installed, in use | English; global emotion control; voice cloning |
| Chatterbox Turbo | local | installed, in use | 18 non-verbal and emotion tags; no exaggeration control |
| Chatterbox multilingual (`mtl_tts.py`) | local | code present, **weights not downloaded** | — |
| Kokoro-82M | local | installed | no emotion |
| Edge TTS (Microsoft neural voices) | online, free | installed, unused | **Not verified** whether emotion styles work through this package |
| ElevenLabs `eleven_v3`, `eleven_v4`, `eleven_multilingual_v2` (speech) | ElevenLabs connector | available on the account | **Excluded by your rule** (no ElevenLabs character voices) |
| ElevenLabs voice design (`eleven_ttv_v4`) and speech-to-speech (`eleven_voice_changer_v2`, `eleven_multilingual_sts_v2`) | ElevenLabs connector | available | Speech-to-speech can carry a **human performance** into another voice. Excluded by the same rule |
| Higgsfield audio and voice-change tools | Higgsfield connector | connected | **Not verified:** model list and quality not checked in this audit |
| XTTS, F5-TTS, StyleTTS2, Bark, Dia, Orpheus, CosyVoice, Parler, IndexTTS | — | **not installed** | would need a download (your approval first) |

## 15. Limits that block cinematic performances

1. **No human voice in the chain.** By rule, no real person's voice is copied, and the references are synthetic. Without an actor's take (yours or a hired voice actor's) or a voice designed from scratch by a premium tool, the base timbre stays "TTS".
2. **Your rule excludes ElevenLabs voices**, the most expressive engine we can reach here.
3. **Fixed picture.** Mouths were animated before the V3 voices existed, so voices must be cut and stretched to old timing instead of the mouths following a free performance.
4. **No GPU.** Intel Iris Xe, `torch 2.6.0+cpu`, i5-13500H, 15.6 GB RAM. One Chatterbox take takes 9–38 s, so only 3–4 takes per line were tried.
5. **Global emotion only.** Chatterbox sets intensity per sentence, not per word; Turbo ignores it.
6. **24 kHz voice output.**
7. **No listening in the loop.** Every choice was made from measurements; acting quality cannot be measured that way.

## Files

- Voice scripts: `kiln_film/hook/audio3/refs.py`, `refs_d.py`, `takes.py`, `takes2.py`, `turbo.py`, `turbo2.py`, `pick.py`, `fit3.py`, `laugh3.py`
- Choices: `kiln_film/hook/audio3/pick3.json`
- Mix: `kiln_film/hook/audio3/mix3.py`, `run.sh`, `check3.py`
- Logs: `kiln_film/hook/audio3/takes2.log`, `turbo.log`, `turbo2.log`, `run.log`, `final_check.txt`, `pick.txt`, `pick_e.txt`
- Mouth data: `kiln_film/hook/a/lip.json`, `kiln_film/hook/ref/lip.json`, `kiln_film/night/lines.py`, `kiln_film/src/faceact.js`
- Engine: `kiln_film/voicebox/cb`, `kiln_film/voicebox/turbo`, `kiln_film/voicebox/env`
