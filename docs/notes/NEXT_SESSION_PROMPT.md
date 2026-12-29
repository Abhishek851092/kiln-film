# Prompt to paste in a new session (after Gemini quota resets, about 13:30 on 30 Dec 2026)

```
Continue the KILN hook V4 voices. Project: C:\Users\abhis\Videos\Captures\kiln_film (three.js r175, esbuild, puppeteer).
Read first: hook/audio4/ (hook_lines.py, lipcues.py, mix4.py, preview.sh) and the handoff notes 00_START_HERE.md.

Goal: finish V4 of the 98.67 s hook with every character voice from Gemini TTS, mouths built from that audio, V3 sound design kept.

Rules:
- Gemini model gemini-3.8-flash-tts, v1beta, google-genai SDK. Key only from env GEMINI_API_KEY (or HKCU\Environment). Never print or write the key.
- Free tier only, never enable billing, no ElevenLabs credits for voices. Free tier = 10 requests per day: stop at the first 429.
- Acting direction in speech_metadata.style; text = spoken words + native tags (<gasp>, <laugh>, <short pause> ...).
- No pitch shift, no time stretch, no stitched laughs, no repeated breath clips, no voice cloning.
- Casting: Kiln = en-us-assistant-3 (cast.json); Prince, Queen, Nobody = designed voices in designed_voices.json.
- No narrator, no subtitles, the name KILN never spoken. Do not change the picture except mouths and body moves driven by the new audio.

Steps:
1. Save requests: make one request per character holding all of that character's missing lines (one text part per line, each with its own style), then cut at the silences. If the model ignores the per-line styles, fall back to one line per request over two days.
   Missing: k1, r2, kh (Kiln); py, y1, y2, pn, p1, p2 (Prince); q1, ql (laugh), qg, q3, q4, q5 (Queen). Optionally re-take k2 with a crisper "kneel".
   Save takes as hook/audio4/hook_takes/<id>_<n>.wav.
2. python -I hook/audio4/lipcues.py   (picks takes, places them in their shot windows, writes v/, lip.json, tl4.json)
3. python -I hook/audio4/mix4.py      (V4 mix + 8 stems, target -15 LUFS)
4. npx esbuild src/hook4.js --bundle --outfile=out/hook4.bundle.js --log-level=error --loader:.json=json
   Delete from hook/film4 only the frames of talking shots (26.6-38.5 s and 55.5-93.8 s), then render them:
   ENT=hook4 node hook/rd.mjs hook/film4 1 1 0 1 <from> <to>   (retry in a loop; skips existing frames)
5. Encode like hook/final2.sh but with hook/audio4/mix/master.wav -> KILN_Hook_Intro_V4.mp4 and _phone.mp4.
6. Check: Whisper every line, mouth frames at cue times, loudness, no old V3 voice left. Then send video + stems.
```
