# KILN Hook: everything made so far (29 Dec 2026)

## Videos (folder `videos/`)
| File | What it is |
|---|---|
| KILN_Hook_Intro_V2.mp4 / _phone | 98.67 s hook, picture final (angry version) |
| KILN_Hook_Intro_V3.mp4 / _phone | same picture, new sound design (8 stems), old Chatterbox voices |
| KILN_Hook_Intro_V3_with_street_lines_phone.mp4 | V3 with the four street lines spoken (26–38 s) |
| **KILN_Hook_V4_voice_preview.mp4** | 9 s preview: 3 shots with NEW Gemini voices and lip sync made from that audio |

## Sound stems
`KILN_Hook_V3_Stems/`: 8 stems of V3 (dialogue, breathing, foley, ambience, magic, monster, music, impacts) plus all together, 48 kHz.
`kiln_film/hook/audio4/mix/stems/`: the same 8 stems for V4. New voices are used where they exist; the others are still V3 voices.

## Report
`KILN_Hook_V3_Audio_Audit.md`: full technical audit of the old voice pipeline (why it sounded robotic, the "No!" at 47–51 s, the closed mouths at 26–38 s).

## Gemini voice work (`kiln_film/hook/audio4/`)
| File | What |
|---|---|
| design.py | made designed voices: Prince, Queen, Nobody (Kiln design was blocked by Google: child description) |
| designed_voices.json | the voice ids (they live in the user's Google AI Studio project, valid until 29 Dec 2027) |
| designed/ | voice previews (Prince 58.7 s, Queen 56.3 s, Nobody 45 s) + first test lines |
| takes/ | Kiln test lines with Puck (rejected: sounds adult, 92 Hz) |
| hook_takes/ | Kiln casting (4 voices), hook lines made so far (pg, r1, k2, q2) |
| cast.json | Kiln = `en-us-assistant-3` |
| hook_lines.py | ALL hook lines with acting styles; run `lines` to make the missing ones (resumable) |
| lipcues.py | picks the best take per line, places it in its shot, builds mouth shapes from the audio |
| v/ | the chosen takes, placed (unchanged audio) |
| lip.json, pick4.json, pick4_report.json, tl4.json | mouth cues, placements, take report, V4 timeline |
| mix4.py, mix/ | V4 mix (V3 sound + new voices), master.wav and stems |
| preview.sh | cuts the preview video |
| KILN_hook_voice_audition_1.wav, audition_1.json | first audition (6 test lines) and its measurements |
| library_english.json | 501 English library voices of Gemini (for casting) |

`kiln_film/src/hook4.js`, `out/hook4.html`, `out/hook4.bundle.js`: render entry that reads the V4 lip and timeline.
`frames_v4_preview/`: the 291 newly rendered frames (1920x1080). The other 2669 frames are V2 frames, same as before.

## Measurements
| Item | Result |
|---|---|
| Kiln casting "No. You kneel." | achernar 139 Hz, en-us-assistant-3 156 Hz (chosen), en-us-commercial-9 92 Hz, leda 159 Hz (Whisper heard "You, Neil"), Puck 92 Hz |
| Prince r1 | take r1_0, 2.95 s, Whisper: "how dare you do you know who i am" |
| Kiln k2 | 2.15 s, Whisper: "No, you kneel" (the "l" is soft; in the mix Whisper sometimes hears "know") |
| Queen q2 | take q2_0 (gasp + line), 2.99 s, Whisper: "It's still alive" |
| Queen designed voice | median pitch about 140–150 Hz (V3 Queen was 161–202 Hz) |
| V4 mix | −15.1 LUFS, true peak −2.3 dBTP |
| Preview | −14.4 LUFS, peak −2.4 dBFS, 9.0 s, 270 frames |
| Mouth check | 8–10 frames per line looked at: mouths open on words and close in pauses |

## Limits found
- Gemini `gemini-3.8-flash-tts` free tier: **10 requests per day**. Hit at about 21:47 on 29 Dec; resets about 13:30 on 30 Dec.
- Voice design refuses child voices.
- Free-tier text may be used by Google to improve products.
- I cannot hear: acting, accent and emotion must be judged by ear.

## What is left
About 15 lines: k1, r2, kh, py, y1, y2, pn, q1, p1, ql (laugh), qg, q3, p2, q4, q5 (+ Nobody's "wn" if wanted). Then lipcues → mix4 → render the talking shots → full V4. See `NEXT_SESSION_PROMPT.md`.
