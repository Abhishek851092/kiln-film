# Audio tools found on this PC (inspected 29 Dec 2026)

## Voice
| Tool | Works | Emotion | Used in V3 for |
|---|---|---|---|
| Chatterbox (voicebox/cb, CPU) | yes, about 12 s per take | Real acting range through "exaggeration" and "cfg"; no direct control of single words; short words alone come out unclear, so they are cut from longer sentences | every spoken line |
| Chatterbox Turbo (voicebox/turbo, CPU) | yes | Tags: chuckle, laugh, gasp, sigh, groan, whispering, angry, fear, crying, cough, surprised. Not always obeyed, so several takes | laughs, breaths, gasps, whispers for Nobody |
| Kokoro 82M (7 voices on disk: 6 US English, 1 Hindi; British pronunciation rules) | yes | None. Flat and robotic | ONLY to build the reference clips that give a voice its pitch and accent. Never heard in the film |
| Whisper small.en | yes | - | checks words and word times |
| Perth watermark | yes | - | stays inside every Chatterbox voice |

No real person's voice is copied: references are blends of synthetic voices.

## Sound
| Tool | Works | Used for |
|---|---|---|
| ElevenLabs Sound Effects v3 | yes, about 1.6 credits per second | foley, ambience, impacts, monster cloth and shoes |
| ElevenLabs Music v2.5 | yes, about 7.5 credits per second | original score, instrumental only |
| numpy / scipy / pedalboard / pyworld | yes | cutting, stretching, pitch, reverb per place, panning, distance, ducking, stems |
| ffmpeg | yes | loudness, true-peak limiting, AAC, muxing without touching the picture |

## Limits
- Nobody in this pipeline can hear: everything is chosen from measurements. Acting quality needs a human ear.
- Chatterbox has no "British" switch. The accent comes only from the reference clip and is light.
- The mouths in the picture are fixed. Shots 26.6-38.5 s have CLOSED, still mouths (empty cues in lip.json), so there is no speech there.

## Final state
Queen reference used: ref/q_e.wav (pitch lowered, female resonance kept). Chosen takes and cuts: pick3.json. Order to rebuild: fit3.py, laugh3.py, run.sh (mix + encode + check), `run.sh lines` for the version with the four street lines (alt/). Last measured result of the phone file: final_check.txt.
