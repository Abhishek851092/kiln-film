# KILN: Characters

One section per character: story role, look, where the code builds it, design sheets, and voice.
All paths are relative to the repo root. Colours are hex values taken from the code.

There are two versions of the story in this repo:

| Version | Where | Cast |
|---|---|---|
| **Trailer** (finished, 4:09) | `docs/notes/KILN_HANDOFF.md`, built by `src/film.js` + `src/acts.js` | Kiln, Tam, Duke, Ash Queen, Cinder, clay army, narrator |
| **Part 1: NOBODY** (current script, hook in progress) | `docs/story/KILN_Part1_Script.md`, hook built by `src/hook4.js` | Kiln, Tam, Wren, Nobody, Ash Queen, the Prince, Cinder, villagers |

The rest of this file follows Part 1 first. Trailer-only characters (Duke, clay army) are at the end.

---

## Rules for every character (from the owner)

- Faces are locked: the same character looks the same in every shot. Sharp, clean faces, crisp eyes.
- Mouths are simple ink lines. Thick tinted lips for each character were rejected. The mouth shapes are drawn by `drawMouth` in `src/faceact.js` (shapes `X`, `A` to `H` in `VIS`). Moods are in `MOOD` / `mood()` in the same file.
- Eyes: the iris nearly fills the eye, dark at the top, big pupil.
- Hair: grooved locks. The old shiny glazed hair looked like plastic and was replaced.
- Look: painted walls and toon 3D with hard sun on faces, not photorealism.
- Mouths are animated from the chosen voice audio (`hook/audio4/lipcues.py` writes `hook/audio4/lip.json`).

## Where the code lives (overview)

| File | What it builds |
|---|---|
| `src/v_cast.js` | `Kiln` (also Cinder through `Kiln(S,{dark:true})`), `Tam`, `Hat`, `Duke`, `Villager`. Used by the hook, the kitchen, night and mend scenes, and `vfilm*.js` |
| `src/cast.js` | Older copy of the same builders (`Kiln`, `Tam`, `Hat`, `Duke`, `Villager`). Used by the trailer (`src/film.js`) |
| `src/cast2.js` | Trailer `Queen` and `Army` |
| `src/hcast.js` | Part 1 cast: `Wren`, `Prince`, `Queen`, `Nobody` (first design), `Shoes`, `Folk`, `FOLK`, `KilnNew`, `TamYoung`, `CinderBurnt`, `Horse` |
| `src/nobody2.js` | New Nobody design: `Nobody` and `LongHand`. Used by `src/hook.js`, `src/hook4.js`, `src/nsheet.js`, `src/nsamp.js` |
| `src/outfit.js` | `outfits(B,C,Tm,ramp)`: painted embroidered clothes for Kiln, Cinder and Tam; also `furGeo` |
| `src/hcloth.js` | Same painted-cloth helpers for the new cast, plus `tamMouth` (Tam's drawn mouth between moustache and beard) |
| `src/khair.js`, `src/hkhair.js` | `strandHair`: thick grooved locks for Kiln and Cinder in place of the glazed shell. `hook4.js` uses `khair.js`; `KilnNew` in `hcast.js` uses `hkhair.js` |
| `src/v_human.js` / `src/human.js` | The shared rig: `Human`, `Face`, `Hair`, `Drape`, `Loft`, `Hand`, `boot` |
| `src/hdesign.js` | Design-sheet scene: shows each new character alone (`ST` holds their sheet poses) and in rows (`folk1`, `folk2`, `line`) |

In `src/hook4.js` the cast is made like this: `Kiln(S)`, `Kiln(S,{dark:true})` and `Tam(S)` from `v_cast.js`, dressed with `outfits` and `strandHair`; then `C.Wren`, `C.Prince`, `C.Horse`, `C.Queen` from `hcast.js`, and `Nobody` + `LongHand` from `nobody2.js`.

## Heights (rig values)

`hipH` is hip height in scene units, set in each builder. It shows relative size.

| Character | Builder | hipH | Note |
|---|---|---|---|
| Wren | `Wren` (`hcast.js`) | .405 | smallest |
| Kiln / Cinder | `Kiln` (`v_cast.js`) | .53 | head radius .25, about 3 heads tall |
| Villagers | `Folk` (`hcast.js`) | .60 | then scaled per person (`sc`) |
| Tam | `Tam` (`v_cast.js`) | .622 | |
| Prince | `Prince` (`hcast.js`) | .735 | |
| Duke | `Duke` (`v_cast.js`) | .755 | trailer only |
| Ash Queen | `Queen` (`hcast.js`) | .92 | very tall |
| Nobody (new) | `Nobody` (`nobody2.js`) | 1.16 | plus `scale:2.0`, so far taller than all others |

A height line-up of the new cast is the third panel of `hook/KILN_New_Characters_2.jpg`.

---

## Kiln (hero)

**Story (Part 1).** A clay boy with blue hair, made in a kiln 40 years ago by a dying village. Very strong, but he wants people to see him. Each use of power cracks his body (cheek, neck, shoulder piece, left arm, chest, then the arm breaks off). He can stop time. In the hook he saves a girl from the Prince's whip, then shows off and throws the Prince over a mountain, leaving a wet blue hand print. That print leads Nobody to his home. His name is never said aloud until he gives it himself: "I'm Kiln." His fingers never break, so the burnt finger at the end stays a mystery.

**Look.**
- Porcelain clay skin `#fff0de`, hands `#cfb29a`, gold cracks.
- Amber eyes: iris `#6a2604` / `#e2820e` / `#ffe88a`, brows `#1d3a7a`.
- Blue hair. The code still has the old drip-glaze shell (`#1d4a9e` in `src/v_cast.js` and the handoff) but it is hidden by `strandHair`, which adds grooved locks and the three swept tufts that make his silhouette.
- Clothes (from `outfits` in `src/outfit.js`): cream shirt with rolled sleeves and light wool trim, blue embroidered waistcoat (`#2f64b4` base, gold piping and flame emblems), orange zigzag scarf (`#e8952a` in `v_cast.js`), leather chest strap and pouch, plaid trousers `#5a4636`, boots `#6b3d25`.
- Simple ink-line mouth.

**Young Kiln** (first night, flashback): `KilnNew` in `src/hcast.js`. Same body, grooved hair, but vest, scarf, seams and brass are hidden and he wears plain linen (`#a8663c`) and wrappings.

**Code.** `Kiln` in `src/v_cast.js` (trailer copy in `src/cast.js`); clothes `outfits` in `src/outfit.js`; hair `strandHair` in `src/khair.js` / `src/hkhair.js`; young version `KilnNew` in `src/hcast.js`.

**Pictures.**
- `art/characters/KILN_ref_Kiln.png` (trailer-era sheet: front, three-quarter, back and face, 2560x1440, made by `thumb/sheet.py`).
- `KILN_expressions.jpg` (top row: four moods), `KILN_costumes.jpg` (left: costume), `KILN_new_look_frames.jpg` (kitchen frames).
- `hook/KILN_New_Characters_1.jpg` ("YOUNG KILN, his first night").

**Voice.** Gemini library voice `en-us-assistant-3` (`hook/audio4/cast.json`). A designed child voice was refused by Google voice design (it refuses child descriptions), so Kiln uses a library voice. Lines: k1, k2, kh in `hook/audio4/hook_lines.py`. Take made so far: `hook/audio4/hook_takes/k2_0.wav`.

---

## Tam (old bell-ringer / roofer)

**Story (Part 1).** The old village bell-man with the green hat. Forty years ago, as YOUNG TAM, he carried the small clay boy away from the angry crowd, scratched four letters (Kiln's name) into a piece of clay and fired it: "Ink washes off. Fire keeps it." He wears that piece on a cord inside his shirt. He lies three times ("Nothing") about what was under the cloth at the kiln. He gives his own name to Nobody to save Kiln ("Tam. T. A. M."), drops the bell on him, and is taken; Kiln later frees him. At the end he hides the burnt finger and whispers "I'm sorry." His secret is kept for Part 2.

In the trailer he is the old roofer who first named Kiln and mends him with gold.

**Look.**
- Skin `#d99a72`, white beard and moustache in layered locks, white brows, blue-grey eyes (`#1e2a30` / `#4a7078` / `#b8e0d8`), drawn mouth `tamMouth` (in `src/hcloth.js` and `src/outfit.js`).
- Green felt hat `#3f7a55` with a sewn patch, band and feather (`Hat` in `src/v_cast.js`).
- Red plaid shirt `#b5503a`, corded waistcoat with a pocket and sheepskin collar (`outfits`), patched trousers, boots, a hammer.

**Young Tam:** `TamYoung` in `src/hcast.js`. Same body, no hat, no hammer, short brown hair and short beard (`#5c3420`), brown work jacket.

**Code.** `Tam` and `Hat` in `src/v_cast.js` (trailer copy in `src/cast.js`); clothes `outfits` in `src/outfit.js`; `TamYoung` in `src/hcast.js`.

**Pictures.** `art/characters/KILN_ref_Tam_Roofer.png`; `KILN_expressions.jpg` (bottom row); `KILN_costumes.jpg` (right); `KILN_new_look_frames.jpg`; `hook/KILN_New_Characters_1.jpg` ("YOUNG TAM, before the grey years").

**Voice.** No Gemini voice cast yet (no Tam line in `hook/audio4/hook_lines.py`). Trailer voice (old, Kokoro): blend .70 `am_adam` + .30 `am_eric`, speed .86, resample .91 (`docs/notes/KILN_HANDOFF.md`).

---

## Wren ("Trouble")

**Story (Part 1).** A 7-year-old girl with big red boots. Everyone calls her "Trouble"; her real name is heard only at about minute 13. In the hook she throws the snowball that hits the Prince. Kiln sends her to answer the door; she is taken by Nobody and forgotten. A chalk drawing of her slowly fades. Kiln remembers her name when the fire shows the letters on the mug ("...Wren. I sent you to the door."). At the end she bravely says Kiln's name to Nobody to free him, and mends his cheek: "Every piece."

**Look.**
- Skin `#f6c6a0`, freckles, green eyes (`#12401f` / `#4c9a3a` / `#cdf07a`).
- Red-orange hair `#b4481c` in two side bunches tied with red ribbons (`#c8321f`).
- Mustard coat `#e9ac34` with red hem, seams, pockets and small coloured patches, fur collar and cuffs, wooden toggle buttons.
- Cream leggings with teal stripes, teal knitted scarf `#4f8a86`.
- Big red boots `#d3261c`.

**Code.** `Wren` in `src/hcast.js`. Sheet pose `ST.wren` in `src/hdesign.js`.

**Pictures.** `hook/KILN_New_Characters_1.jpg` ("WREN 'Trouble', 7 years old, big red boots"); height line-up in `hook/KILN_New_Characters_2.jpg`.

**Voice.** Not cast yet. She has no spoken line in the hook (`hook/audio4/hook_lines.py`).

---

## The Prince (RAJKUMAR)

**Story (Part 1).** Appears only in the hook. A proud young royal on a grey horse. He raises his whip at Wren; Kiln stops time, moves the whip, then puts a hand on his chest and throws him over a mountain. He lands in the Ash Queen's hall with a small wet blue hand print on his armour. "A child." / "I don't know. Nobody knows." Later Nobody speaks in his stolen voice.

**Look.**
- Skin `#f8d4b6`, blue eyes (`#1c2a5a` / `#5a86c8` / `#d4ecff`), golden hair `#e0a432` swept back from the brow and long at the nape.
- Gold circlet with a red jewel and two small gold points.
- Steel cuirass `#9fb0cf` with gold scroll work, crimson sleeves `#a81c34`, flame-pattern tabard, cream trousers with gold stripes, dark gloves, tall dark boots with gold cuffs, dark red cape `#7c1430`.
- A wet blue hand print on the armour, hidden until Kiln touches him (`H.print`).

**Code.** `Prince` in `src/hcast.js`. His horse: `Horse` in `src/hcast.js` (grey stallion, saddle, stirrups, reins). Sheet pose `ST.prince` in `src/hdesign.js`.

**Pictures.** `hook/KILN_New_Characters_1.jpg` ("THE PRINCE, proud, silver armour, red cape" and "THE PRINCE'S HORSE, grey stallion").

**Voice.** Gemini **designed voice, id in `hook/audio4/designed_voices.json`**. Design text: arrogant young royal of about nineteen, polished light British accent, clear bright tenor, proud and entitled. Gender male, pitch "medium", language en-GB. Lines: pg, r1, r2, py, y1, y2, pn, p1, p2 (`hook/audio4/hook_lines.py`). Takes made so far: `pg_0`, `pg_1`, `r1_0`, `r1_1`, `r1_2` in `hook/audio4/hook_takes/`; `r1_0` chosen (`hook/audio4/pick4_report.json`). Previews in `hook/audio4/designed/`.

---

## The Ash Queen

**Story (Part 1).** Only at the start and the end. In the hook she sits between two tall flames in her ash hall. She laughs at the Prince, then sees the blue clay hand print, touches it, and every fire in the hall goes out. For the first time she is afraid: "It's still alive." She calls Nobody: "Go and ask." At the end she wakes Cinder with an ember: "Yes, my love." Her palace lighting must not change.

In the trailer she drank the river dry and wakes a clay army led by Cinder.

**Look (Part 1, `hcast.js`).**
- Very tall. Pale ash skin `#eee4e6`, slit red-orange eyes (`#5a0a06` / `#e0481a` / `#ffd07a`), long lashes, fine burnt lines around the eyes.
- Long pale hair `#d9d0d6`.
- Crown of burnt branches with a small flame on every tip.
- Burnt black hands `#2b2027` with glowing ember nails; soot climbs from the fingers over the wrist.
- Dark ash robe `#37303c` with falling ash and ember hems, deep red under-robe `#8c2436` with flame pattern, dark bodice with ember scrolls, mantle of ash feathers with burning tips, long cape.
- `H.fire(k)` dims or lights all her ember parts (used when the fires go out).

**Trailer look (`cast2.js`).** Porcelain skin `#e6dcdc`, red eyes, crown of floating shards, bell sleeves, sharp fan collar.

**Code.** `Queen` in `src/hcast.js` (Part 1); `Queen` in `src/cast2.js` (trailer). Sheet pose `ST.queen` in `src/hdesign.js`.

**Pictures.** `art/characters/KILN_ref_Ash_Queen.png` (trailer design); `hook/KILN_New_Characters_1.jpg` ("ASH QUEEN, burnt hands, crown of burning branches").

**Voice.** Gemini **designed voice, id in `hook/audio4/designed_voices.json`**. Design text: mature woman in her fifties, deep, rich, velvety low voice, elegant British accent, controlled and quietly intimidating. Gender female, pitch "low", en-GB. Lines: q1, ql (laugh), qg (gasp), q2, q3, q4, q5. Takes made so far: `q2_0`, `q2_1`; `q2_0` chosen (gasp + line). Trailer voice (old, Kokoro): .70 `af_nova` + .30 `af_heart`, speed .80, resample .95.

---

## Nobody (villain)

**Story (Part 1).** A tall shape with horns, amber eyes and a long coat with nobody inside. Under the coat stand dozens of stolen shoes. He knocks three times; whoever tells him their name is taken into his coat and the world forgets them. He speaks in stolen voices. Kiln cannot hit him (the fist goes through the coat) and "You can't stop Nobody." Saying a taken person's name to his face makes a light burn inside the coat, so he pulls his collar over his eyes. Kiln breaks his horn with Tam's bell and frees everyone by saying his own name. He smiles only at special moments.

**Look (owner's rules for the new design).**
- 3 to 4 times Kiln's height, bent over, very long arms that reach the floor.
- Burnt colours, thin slanted eyes, broken horns.
- Smiles only at special moments.
- In the hook show **only** his eyes, his shoes and one finger.

**Look (in code, `nobody2.js`).**
- Rig scaled 2x (`scale:2.0`), long upper and lower arms.
- Coat of patchwork in burnt reds and browns (`#470b10`, `#560f12`, `#64130f` ...), torn at the hem, open at the front; inside is night with one small light for every person taken (`H.void`).
- Head: smoke with a "skull of nothing", two amber eyes (`H.eye`, `H.blink`).
- Two horns with stolen name tags on ropes; one horn is shorter with a jagged broken end.
- Tall collar he can pull over his eyes (`H.col`), mismatched buttons, ragged cape of dark feathers.
- `LongHand`: long burnt fingers with claws, used for the single finger in the hook.
- `H.smile(k)` shows the grin; `H.only(true)` hides everything except the eyes.
- Stolen shoes: `Shoes` in `src/hcast.js` (12 shoe styles, each with a dark hole inside).

The first design is `Nobody` in `src/hcast.js` (cooler purple-blue patchwork, normal scale). It is replaced by `src/nobody2.js` in the hook.

**Code.** `Nobody`, `LongHand` in `src/nobody2.js`; `Shoes` in `src/hcast.js`; sheet frames `src/nsheet.js`; sample shots `src/nsamp.js`.

**Pictures.** `hook/KILN_Nobody_New_Design.jpg` (made by `hook/nsheet.py`: next to Kiln, side view bent over with arms to the floor, normal face with no smile, the smile). The first design is the "NOBODY" panel of `hook/KILN_New_Characters_1.jpg`.

**Voice.** Gemini **designed voice, id in `hook/audio4/designed_voices.json`**. Design text: ancient, hollow, airy, like many stolen voices whispering together, dry and breathy, no warmth. Gender neutral, pitch "low", en-GB. One optional hook line: `wn` "I know your name." (not made yet). In V3 Nobody had no voice; his whispers were built from other voices (`docs/notes/KILN_Hook_V3_Audio_Audit.md`, section 6).

---

## Cinder

**Story (Part 1).** Only in the last shot. The Ash Queen kneels by a small burnt clay body with one finger missing (the finger nailed into Kiln's door). She puts an ember in his hand; red light runs through his cracks; he opens his eyes. He has Kiln's face, burnt: "Is it morning?" Set-up for Part 2.

In the trailer Cinder is Kiln's dark double who leads the clay army ("You are mud. Just like me."). In `docs/story/KILN_Broken_Bowl_Script.md` and the kitchen frames he lives with Tam and Kiln.

**Look.**
- Kiln's body in burnt dark clay (`#2c2530`; the sleeping version `CinderBurnt` uses `#6c5a72` / `#7a6680`), ember cracks.
- Red grooved hair, slit red eyes (`#2a0204` / `#c41a10` / `#ff8a4a`), dark brows.
- Clothes (`outfits`): red embroidered waistcoat (`#7a2434` base, ember-coloured piping), heavy purple-grey fur collar and cuffs, plaid sleeves and trousers, dark strap.

**Code.** `Kiln(S,{dark:true})` in `src/v_cast.js` (trailer: same in `src/cast.js`); clothes `outfits` in `src/outfit.js`; hair `strandHair(H,flat,1)`; sleeping Part 1 version `CinderBurnt` in `src/hcast.js` (one finger hidden).

**Pictures.** `art/characters/KILN_ref_Cinder.png`; `KILN_expressions.jpg` (middle row); `KILN_costumes.jpg` (middle); `KILN_new_look_frames.jpg`; `hook/KILN_New_Characters_1.jpg` ("CINDER, asleep, burnt clay, one finger missing").

**Voice.** Not cast in Gemini. Trailer voice (old, Kokoro): .8 `am_puck` + .2 `am_adam`, speed .88, resample .95.

---

## Villagers (Part 1)

The script names Odo, Hobb, Agnes and Max among the people freed from the coat, plus the baker, a silent boy at the window, and the bride in the flashback.

| Name in code | Who (from the sheet caption) | Builder |
|---|---|---|
| `odo` | Odo the baker | `FOLK.odo` |
| `marta` | Marta, his wife | `FOLK.marta` |
| `hobb` | Hobb the butcher | `FOLK.hobb` |
| `agnes` | Agnes the tailor | `FOLK.agnes` |
| `max`, `twin` | Max and his twin | `FOLK.max`, `FOLK.twin` |
| `boy` | The silent boy | `FOLK.boy` |
| `man`, `woman` | Man, Woman | `FOLK.man`, `FOLK.woman` |
| `bride` | The bride (old village) | `FOLK.bride` |

All are made by `Folk` in `src/hcast.js`; `FOLK` holds each person's skin, clothes, hair and hat. Hair colours are in `HC`. Picture: `hook/KILN_New_Characters_2.jpg` (made by `hook/sheet.py`).

---

## Trailer-only characters

### Duke (Duke Corvane)

**Story (trailer).** The Duke kicks Tam's ladder because Tam did not bow, then steps on his hat. Kiln stops time, returns the hat and stops his fist one inch from the Duke's face: "Bow." He later begs the Queen for help. He is not in the Part 1 script; there the proud noble is the Prince.

**Look.** Skin `#f6d3c0`, blue eyes, swept-back white mane from a sharp widow's peak, gold circlet, white goatee, tall red standing collar, red coat `#8c1730`, dark waistcoat `#2a2438` with gold scrolls `#d9ae58`, lace jabot, navy cape, white gloves.

**Code.** `Duke` in `src/v_cast.js` and `src/cast.js`.

**Picture.** `art/characters/KILN_ref_Duke.png`.

**Voice.** Trailer only (old, Kokoro): .75 `am_eric` + .25 `am_puck`, speed .95, resample 1.00.

### Clay army

Up to 260 instanced clay soldiers with pot heads, one glowing slit and spears. `Army` in `src/cast2.js`.

### Narrator

Trailer only. Part 1 and the hook have no narrator.

---

## All-cast pictures

| File | What it shows |
|---|---|
| `art/characters/KILN_ref_All_Characters.png` | Trailer cast in a line: Tam, Duke, Kiln, Queen, Cinder (`thumb/sheet.py`) |
| `art/characters/KILN_ref_*.png` | One sheet per trailer character |
| `hook/KILN_New_Characters_1.jpg` | Part 1 cast, two views each (`hook/sheet.py`) |
| `hook/KILN_New_Characters_2.jpg` | Villagers and the height line-up (`hook/sheet.py`) |
| `hook/KILN_Nobody_New_Design.jpg` | New Nobody (`hook/nsheet.py`) |
| `KILN_costumes.jpg` | Kiln, Cinder, Tam costumes (body close-ups) |
| `KILN_expressions.jpg` | Four expressions each for Kiln, Cinder, Tam |
| `KILN_new_look_frames.jpg` | Kitchen frames of Tam, Kiln and Cinder in the painted look |

The frames used by `hook/sheet.py` match the shot list in `src/hdesign.js` (8 characters, then rows `folk1`, `folk2`, `line`), so that is very likely their source. Not verified. The scripts that made the three root `.jpg` files are not verified.

---

## Voice casting summary (hook V4)

Engine: Google Gemini TTS `gemini-3.8-flash-tts`, free tier only (10 requests per day). Audio is kept exactly as returned: no pitch shift, no time stretch, no stitched laughs, no repeated breath clips. Acting direction goes in the style field; tags like `<gasp>` go in the text. ElevenLabs is used only for sound effects, music and ambience.

| Character | Voice | Where |
|---|---|---|
| Kiln | library voice `en-us-assistant-3` | `hook/audio4/cast.json` |
| Prince | designed voice, id in `designed_voices.json` | `hook/audio4/designed_voices.json` |
| Ash Queen | designed voice, id in `designed_voices.json` | `hook/audio4/designed_voices.json` |
| Nobody | designed voice, id in `designed_voices.json` | `hook/audio4/designed_voices.json` |
| Tam, Wren, Cinder | not cast yet | none |

The designed voices live in the owner's Google AI Studio project and expire on 29 Dec 2027 (`expire_time` in the json). Scripts: `hook/audio4/design.py` (makes designed voices), `hook/audio4/hook_lines.py` (casting and all hook lines), `hook/audio4/lipcues.py` (picks takes, builds mouth cues), `hook/audio4/mix4.py` (mix).

## Voice pitch: settings and measurements

No pitch target in Hz is written anywhere in the repo. What exists: the pitch setting used when the voice was designed, and measured median pitch (f0, pyworld `harvest`).

| Character | Design pitch setting | Take | Median f0 | f0 p10-p90 | Source |
|---|---|---|---|---|---|
| Kiln | (library voice) | casting "No. You kneel." `en-us-assistant-3` (chosen) | 156 Hz | not given | `docs/notes/00_START_HERE.md` |
| Kiln | | casting `achernar` | 139 Hz | not given | same |
| Kiln | | casting `leda` (Whisper heard "You, Neil") | 159 Hz | not given | same |
| Kiln | | casting `en-us-commercial-9` | 92 Hz | not given | same |
| Kiln | | test lines with Puck (rejected, sounds adult) `kiln_A` / `kiln_B` | 92 / 93 Hz | 85-104 / 69-195 | `hook/audio4/audition_1.json` |
| Prince | medium | `prince_A` (fury) | 217 Hz | 82-327 | `hook/audio4/audition_1.json` |
| Prince | medium | `prince_B` (icy, then rage) | 101 Hz | 72-169 | same |
| Prince | medium | `prince_preview` (58.7 s) | 109 Hz | 73-189 | same |
| Ash Queen | low | `queen_A` (gasp + line) | 149 Hz | 73-217 | same |
| Ash Queen | low | `queen_B` (frozen whisper) | 138 Hz | 72-536 | same |
| Ash Queen | low | `queen_preview` (56.3 s) | 148 Hz | 78-218 | same |
| Nobody | low | `nobody_preview` (45 s) | 163 Hz | 136-207 | same |

For comparison, the old V3 voices (Chatterbox, pitch-shifted, now rejected) measured Kiln 188-198 Hz, Prince 134-198 Hz and Queen 161-202 Hz (`docs/notes/KILN_Hook_V3_Audio_Audit.md`). The new Queen voice is lower, about 140-150 Hz.

Kiln's casting line was "No. You kneel." The Kiln `k2` take is 2.15 s; Whisper hears "No, you kneel" but the "l" is soft (`docs/notes/00_START_HERE.md`).
