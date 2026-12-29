# KILN visual style guide

This guide describes how KILN should look and which code makes each part of the look.
Every picture in KILN is made from code: three.js scenes, canvas-painted textures and shaders, rendered frame by frame in headless Chrome. There are no AI video tools and no downloaded 3D models.

All paths are relative to the repo root. File and function names were checked against the code in this repo.

The look takes a third-party reference film as inspiration only. Its frames, sound and story are not in this repo. Do not try to copy them.

---

## 1. The look in one paragraph

Toon-shaded 3D characters stand in front of hand-painted walls. A hard sun lights their faces. The walls look like watercolour and ink: soft washes, dark wet edges and broken ink lines. Every set is full of props. The air is clean, with no haze. Shadows are purple, never grey or black. Night is deep blue, never black. Faces are flat painted 2D faces wrapped on round 3D heads. They have big eyes, ink-line mouths and the same design in every shot. The goal is a painted animated feature, **not photorealism**.

### Measured targets (picture)

Measure every new still and contact sheet against these targets. The numbers use a 0-255 brightness scale.

| Measure | Target |
|---|---|
| Mean brightness | 88 - 141 |
| Contrast (standard deviation of brightness) | 48 - 68 |
| Darkest | 16 - 49 |
| Brightest | 215 - 238 |
| Saturation | 39 - 49 % |

The repo does not say which percentiles define "darkest" and "brightest" in these targets.

Tools:
- `kmeas.py <name>` prints mean, std, the 2/50/98 percentiles and saturation for every `kit/t/<name>_*.jpg`. These are the closest measures in the repo to the table above (2nd percentile for darkest, 98th for brightest is an assumption).
- `hook/lum.py <sheet> <labels> <columns>` prints mean, p25 and p5 brightness for each tile of a contact sheet in `hook/t/`.
- `ksheet.sh` makes a kitchen preview sheet. **Warning:** its first line `cd`s into the original working folder (`kiln_film`), not this repo. Change that line before you use it here.

Rule: make and approve still frames first. Make the video only after that. Show storyboards as real 3D stills of the real characters, not drawings.

---

## 2. Rendering stage and default grade

The hook stage is `src/hlib.js`. Every hook shot uses it.

| Item | Value | Where |
|---|---|---|
| Frame size | 1920 x 1080, scaled by the `?q=` URL value (`QS`) | `hlib.js` `W`, `Hh` |
| Frame rate | 30 fps | `hlib.js` `FPS` |
| Default lens | `PerspectiveCamera(30, ...)` (vertical field of view in degrees) | `hlib.js` `cam` |
| Tone mapping | none in the renderer; the grade shader does it | `R.toneMapping=T.NoToneMapping` |
| Sun shadows | 4096 x 4096 map, PCF, radius 2.4 | `hlib.js` `sun.shadow` |
| Shadow area | `shad(r)` sets the shadow box size | `hlib.js` `shad` |
| Toon ramp | `flat`: two flat tones with a hard step near 0.27-0.31, and a small lift on the lit side | `hlib.js` `flat` |
| Wall relief | `A.REL.value=.8` turns on painted relief | `hlib.js` (sets `REL` from `hpaint.js`) |

### Default post settings for every hook shot

`run(SH, pre, GR)` in `src/hlib.js` passes these values to `Post.frame` in `src/base.js`. A shot can override any of them in its return object.

| Key | Default | Meaning |
|---|---|---|
| `ink` | .62 | strength of the depth-edge ink lines |
| `ao` | .35 | contact shade (purple tint `(.42,.34,.46)` in the ink pass) |
| `hz` | 0 | **haze off** (clean air) |
| `bloom` / `bt` / `br` | .42 / .90 / .66 | bloom strength, threshold, radius |
| `vig` | .12 | light vignette |
| `gn` | .012 | very light grain |
| `ana` | 0 | **no anamorphic streaks** |
| `ca` | .12 | slight colour fringe at the edges |
| `con` | 1.36 | strong contrast S-curve |
| `sat` | .92 | slightly calm colour |
| `lift` | `#06040c` | black point tint |
| `sh` | `#141038` | deep indigo added into the shadows |
| `exp` | (shot `exp` or `GR.exp` or 1.2) x 1.26 | `src/hook.js` passes `GR={exp:1.15}` |
| `bar` | not set, so 0 | **full 16:9 frame, no letterbox** |

`hlib.js` also patches the grade shader (`lens.gr`) with a levels step: black point .055, white points .835 / .825 / .80 (R / G / B), then a small extra S-curve (.18). This gives deep blacks and bright highlights. The trailer lacked both.

### Per-frame quality

- Motion blur and antialiasing: `run()` renders N = 4 sub-frames over 0.4 of a frame (`?n=` multiplies N). Each sub-frame moves the sun a little, which softens the shadow edges. It also shifts the camera by a sub-pixel amount using `setViewOffset`.
- Depth of field: each shot returns `foc` (focus distance) and `ap` (aperture). `Post` in `src/base.js` blurs with these values. In the hook, `ap` is mostly 0.3 to 2.4.
- Every frame is a pure function of time. Any frame can be rendered alone, in any order.

---

## 3. Light setups

The light presets are in `src/hook.js`. They all call `light(c, o)` from `src/hlib.js`. `light()` sets one sun (`sun`) and one sky/ground fill (`hemi`). `d` is the direction toward the sun, `k` the sun strength, `h` the fill strength, `col` the sun colour, `sc` and `gc` the fill's sky and ground colours, and `r` the shadow box size.

`src/hook.js` is **generated**. `hook/stage.py` builds it from `hook/stage1.js`, `hook/queen_shots.txt` and `hook/fly.txt`. Edit those three files, then run `python hook/stage.py`.

| Setup | Code | Sun | Fill (sky / ground) | Used in hook shots |
|---|---|---|---|---|
| **Day** (snowy village, flight) | `DAY(c,o)` | `#ffe2b0`, k 2.35, from upper left front `[-.55,.62,.56]` | h 2.15, `#a9b4e0` / `#c8b8d0` | boots ... tam (everything in the square); the flight shots cloud, mount, sand, roof call `DAY` with their own values inside `fly()` |
| **Hot palace fire** (Queen's court, first half) | `HOT(c,o)` | `#ffc890`, k 2.1, from the right `[.55,.62,.62]` | h 1.75, `#b088b8` / `#e07a50` | slide, who, child, laugh, print |
| **Cold** (court after the fire dies, Nobody) | `COLD(c,o)` | `#9cb8ff`, k 1.45, `[-.60,.60,.35]` | h 1.05, `#5f70c8` / `#3a3270` | out, alive, name, nobodyknows, call, eyes, shoes, ask, finger |
| **Fire flare inside cold** | `light([.8,1.4,-2.6],{...})` in shot `call` | `#ffc9a0`, flickers with the flame | `#7058b8` / `#c04a30` | call (only while the Queen's flames burn) |
| **Title** | `light([0,.6,0],{...})` in shot `title` | `#ffd6a0`, fades in | `#8a9ae0` / `#e07a40` | title |
| Generic default | `light()` defaults in `hlib.js` | `#ffe6bc`, k 2.15, `[-.74,.52,.43]` | h 2.35, `#c0a6c0` | design sheets (`src/hdesign.js` uses its own `lit()`) |

Rules:
- **Hard sun on faces.** The key light is always a directional sun with crisp shadows. Do not use soft studio light.
- The fill is a coloured hemisphere light (lilac or blue). It is never neutral grey. Together with the purple paint shadows, this gives the painted colour.
- Cold shots keep exposure high (`exp` 1.42 - 1.5; `out` ramps from 1.2 to 1.42 as the fire dies) so subjects stay readable.
- **The Queen's palace lighting is approved. Do not change it.** This covers the `HOT` and `COLD` presets, the `Court()` set in `src/hset.js` (round ember window, dais, throne) and `Gate()` in `src/hsky.js` (gate, banners, ash guards, braziers).

### Night blue ("time stop")

This was approved on 29 Dec. The reference still is `hook/t/u8.jpg`.

While time is stopped, the village sinks into **deep night blue, never black**. The characters stay fully lit and readable.

How it works (`src/hook.js`, end of file):
- `VOID = new T.Fog('#27357c', ...)` is the blue. `vd(t)` ramps it in from 11.45 s to 12.75 s, up to 0.70. It stops at `TL.T1` (time resumes, 23.98 s in `hook/tl.json`).
- `pre(t,s)` sets near/far values on `VOID` that tint the set evenly, not by distance.
- Hero materials (Kiln, Wren, Prince, horse, whip, snow, birds and others) get `m.fog=false`. The blue never touches them.
- Sky dome colours are scaled toward blue: red x (1-.84q), green x (1-.78q), blue x (1-.50q).
- Frozen-time shots (`stop`, `wake`, `walkin`, `grab`, `snap`) also lower saturation to about .60-.80.
- `snap` adds a short exposure pulse when time starts again (`puls(... T1 ...)`).

What stops:
- `WT` (world time) is held at `FR = 11.25` from 11.25 s until `TL.T1`.
- Falling snow and pigeons in `Square()` (`src/hset.js`) run on this village clock. They freeze in the air.
- `frozenSquare()` in `src/hook.js` holds the Prince, the horse and the whip in their frozen pose.

### Nobody's darkness

The shots `shoes`, `ask` and `finger` add `S.fog=DARK`. `DARK` is `new T.Fog('#07061a', ...)`, on top of `COLD`. Each shot sets its own near / far: `shoes` 2.4 / 6.2, `ask` 2.2 / 4.3, `finger` 1.9 / 3.5. It is only used for Nobody's reveal. With `exp` 1.46 - 1.5 the frame still reads blue, not black (see the bottom row of `hook/t/u8.jpg`).

### Clean air

- No fog or haze unless the story needs it. The `hz` default is 0 in `run()`. Fog is only used for the night blue (`VOID`) and Nobody's darkness (`DARK`).
- The trailer's haze lifted the blacks (darkest 1% was 0.144 against 0.077 in the reference; see `docs/notes/KILN_comparison_notes.md`). Do not bring it back.

---

## 4. Colour and grading

| Rule | How |
|---|---|
| Shadows lean purple / indigo, not grey | Paint shadows mix toward `#23103a` (`wc()` in `src/hpaint.js`). The grade adds `sh:#141038` in the darks. Contact shade is tinted `(.42,.34,.46)`. |
| Highlights are warm cream | Paint highlights mix toward `#fff0c0`. The grade's highlight tint `hi` is `#fff0dc` (`Post` in `src/base.js`). |
| Ink is warm dark brown, never pure black | `INK='#2b1a18'` (`src/hpaint.js`). Face ink is set per character (Kiln `#1c1226`). |
| Colours slightly calm | `sat` .92 by default. The trailer was too saturated and too orange (0.454 against 0.371 in the reference). |
| Bright days | Day exposure about 1.45 after the x1.26 factor. Measure the mean brightness against the 88-141 target. |
| Contrast | `con` 1.36 plus the levels patch in `hlib.js`. |
| No letterbox | Full 16:9. `bar` stays 0. (The old trailer used `bar` .4444. That is not the current look.) |

Per-shot overrides are allowed for story beats:
- a radial zoom blur `rb` on impacts (`leap`, `hit`, `boom`)
- a short over-exposure flash on the punch (`hit`: `exp:1.2+1.5*Math.exp(-x*16)`)
- desaturation while time is frozen

Look at every flash frame one by one. Black frames and grey flashes were bugs in the trailer.

---

## 5. Painted walls, props and surfaces

Files:
- `src/painted.js`: the Tam's kitchen version
- `src/hpaint.js`: the same code with more exports, used by the hook, `src/hcast.js`, `src/nobody2.js` and `src/hcloth.js`

All drawing units are centimetres, with y pointing down.

| Function | What it paints |
|---|---|
| `wc(g,p,c,b,r,o)` | The basic painted shape: base wash, random pigment pools, a darker corner (lower right) and a lit corner (upper left), a dark wet edge, then a broken, doubled ink line with a slight offset. Options: `ink`, `lit`, `shade`, `edge`, `n`, `in` (extra painting inside the clip). |
| `plaster(G,w,h,c,r,stones)` | Wall plaster: 240 soft washes, drips, stains, hairline cracks, speckle, and `hole()` patches. |
| `hole(...)` | Plaster fallen away, with stones showing inside, a lit lip and cracks running out of it. |
| `stone(...)`, `wood(...)` | Stones (rounded squares with mottling and a highlight stroke) and planks (grain lines and knots). |
| `stamp(G,k,x,y,w,h,fn,sh)` | Draws a prop in its own canvas, then lays a soft purple cast shadow (`#3a1c3c`), offset down and right, before the prop itself. |
| `shelf(...)`, `hang(...)` | Shelves full of pots, jugs, jars and plates; hanging pans, herbs, garlic and ladles. |
| `sunPatch(...)`, `tint(...)` | Blurred window-light patches (overlay `#ffc878`) and gradient colour washes (multiply or overlay). |
| `wallBack`, `wallWindow`, `wallHearth`, `floorTex`, `tableTex`, `plankTex`, `jugTex`, `soupTex` | The finished kitchen textures. |
| `wcSurf(m,w,h,k)` | Shader patch on any material with a `map`. It adds edge wobble, pigment pooling with wet rims, granulation and paper grain inside the shader, so close-ups stay sharp. |
| `REL` | Painted relief: the texture lights itself from one side. The direction is `(-.62,.78)`. For materials with `userData.fire`, it comes from the fire instead. `0` = off. The hook uses .8. |

Rules:
- Walls and props are **painted textures on simple geometry**, not modelled detail.
- Every room is **full**: shelves, hanging tools, stone patches and props. Empty rooms look cheap next to the reference.
- Light comes from the upper left in the paint itself (`lit` corner, the `REL` direction). It agrees with the `DAY` sun direction.
- `tune(H)` in `src/hlib.js` applies `wcSurf(m,1,1,.42)` to every textured character material except the face. Characters and walls then share the same painted grain.

### Toon material

`toon(o)` in `src/base.js` is a `MeshToonMaterial` with extra shader code. Its options:
- `rim`, `rimColor`: rim light
- `gloss`: hard specular
- `env`: environment reflection
- `sss`: warm skin glow at the terminator
- `bmp`: texture bump
- `craq`: porcelain crackle
- `dry`: dry-brush edge

`tune(H)` in `src/hlib.js` sets every character material for the painted look:
- `gradientMap=flat`
- bump off (`uB=0`)
- gloss x .35, env x .30, sss x .25, crackle x .5

`M(o)` in `hlib.js` makes set materials (`rim:.12`, no bump, `flat` ramp).

---

## 6. Characters and proportions

All characters are built by `Human` in `src/v_human.js` with an IK rig. Garments are lofted surfaces (`Loft`). Hanging cloth uses `Drape`, where each row lags a little further behind so the cloth trails and settles. Hands have three-joint fingers (`Hand`). Boots have real soles (`boot`).

### Body numbers (scene units)

| Character | Factory | hipH | torso | headR | upper / fore arm | scale | Rough height* | Heads tall* |
|---|---|---|---|---|---|---|---|---|
| Kiln (hero) | `Kiln()` in `src/v_cast.js` | .53 | .36 | .25 | .175 / .165 | 1 | 1.43 | about 2.9 |
| Cinder (dark Kiln) | `Kiln(S,{dark:true})`; hook design `CinderBurnt()` in `src/hcast.js` | same as Kiln | | | | | | |
| Tam (roofer) | `Tam()` in `src/v_cast.js`; young Tam `TamYoung()` in `src/hcast.js` | .622 | .45 | .26 | .21 / .20 | 1 | 1.62 | about 3.1 |
| Wren | `Wren()` in `src/hcast.js` | .405 | .285 | .245 | .138 / .128 | 1 | 1.21 | about 2.5 |
| Prince | `Prince()` in `src/hcast.js` | .735 | .47 | .238 | .225 / .215 | 1 | 1.73 | about 3.6 |
| Ash Queen | `Queen()` in `src/hcast.js` | .92 | .54 | .232 | .265 / .255 | 1 | 2.01 | about 4.3 |
| Village folk | `Folk()` / `FOLK` in `src/hcast.js` | .60 | .43 | .25 | .20 / .19 | `o.sc` | 1.56 | about 3.1 |
| **Nobody** (villain) | `Nobody()` in **`src/nobody2.js`** | 1.16 | .86 | .200 | **.74 / .80** | **2.0** | about 5.2 | about 6.5 |

\* Rough height = (hipH + torso + neck + 2 x headR) x scale. This is an estimate from the rig numbers, not a measured render. It puts Nobody at about 3.6 times Kiln's height, inside the required 3-4x.

Rules:
- Heroes are short, with very big heads (2.5-3 heads tall). Adults get taller and slimmer as their status rises: Tam, then the Prince, then the Queen.
- **Faces are locked.** Each character is built once per film by its factory (`src/hook.js` builds `K`, `CX`, `Tm`, `W`, `PR`, `QU`, `NO` once). Acting changes face *values*, never the design. Do not tweak colours, eye sizes or hair per shot.
- Line-up checks: `src/hdesign.js` (sheet entry with `ST` poses and a `line` row of all characters), `src/nsamp.js` and `src/nsheet.js` (Nobody samples). Approved pictures: `hook/KILN_New_Characters_1.jpg`, `hook/KILN_New_Characters_2.jpg`, `hook/KILN_Nobody_New_Design.jpg`. The trailer-era cast sheets are in `art/characters/`.

### Character colours (from code)

| Character | Skin | Eyes (iris dark / mid / light) | Notes |
|---|---|---|---|
| Kiln | porcelain `#fff0de` | `#6a2604` / `#e2820e` / `#ffe88a` (amber) | Brow `#1d3a7a`, `eyeH` 1.20, `eyeW` 1.06, `lash` 1.2. Blue grooved hair. Gold crack seams (`M.seam`). |
| Cinder | `#2c2530`; hook `CinderBurnt` uses `#7a6680` | `#2a0204` / `#c41a10` / `#ff8a4a` (red) | Red grooved hair, ember rim `#ff6a3a`, heavy dark fur collar. |
| Prince | `#f8d4b6` | (see `Prince()`) | Red `#a81c34`. A wet blue hand print (`PR.print`) appears after the `boom` shot. |
| Ash Queen | pale `#eee4e6` | slit, glowing (`slit:1, glow:.35` in `ST.queen`) | Ember accent `#ff6a2a`. Crown of burnt branches with a flame on each tip. Ash-feather mantle. |
| Nobody | burnt patchwork coat (`pc` palette: deep reds, browns, near-black) | amber slit eyes (shader `H.eye`) | Smoke head, horns, ember holes in the coat. |
| Folk hair | `HC` palettes `br`, `bk`, `or`, `gr`, `bl` in `src/hcast.js` | per person | `HAIR.mop`, `HAIR.bun`, `HAIR.hat` |

### Nobody

`src/nobody2.js` holds the approved design. Do **not** use `Nobody` in `src/hcast.js`; it is the first, milder design.

- **Size:** 3-4x Kiln's height. He is bent, with very long arms (`ua` .74, `fa` .80) and big hands (`hand` 1.6).
- **Colours:** burnt. The patchwork coat has ember holes. The head is smoke over a dark shell. The rim light is orange `#c8683a` / `#d8783a`.
- **Eyes:** thin and slanted. Two curved eye planes are tilted `rotation.z = s*.50`. The `H.eye` shader draws a narrow amber slit eye. `H.blink(o)` opens and closes them.
- **Horns:** big and broken (`M.horn`).
- **Smile:** `H.smile(k,o)` drives the grin. Use it **only at special moments**.
- **Hook rule:** show **only his eyes, his shoes and one finger**, never the body.
  - `H.only(v)` hides everything except the eyes (`eyes`, `ask` shots).
  - `Shoes()` in `src/hcast.js` makes the circle of stolen shoes (`shoes` shot).
  - `LongHand()` in `src/nobody2.js` makes the single finger (`finger` shot).

---

## 7. Faces

Faces are 2D canvases painted live onto the 3D head by `Face` in `src/v_human.js` (`Face.draw(f)`). Close-ups need sharp faces:
- The face canvas is 1536 px by default.
- `pre()` in `src/hook.js` raises Kiln's face to 3584 px only in the `wake` close-up (`faceN(K, ...)`; the code also names `glint`, which is not a current hook shot). All other shots use 1536 px.
- Skin faces skip `wcSurf`, so painted grain never blurs the eyes.

### Eyes (the approved "win" style)

`tune()` in `src/hlib.js` sets `st.win=1` and `browY 1.2` for every hook character. The cast in `src/hcast.js` and `src/nobody2.js` is created with `new Face({win:1,browY:1.2,...})`.

| Rule | Code in `Face.draw` (win branch) |
|---|---|
| Iris nearly fills the eye | Iris size is `w*(.90-.11*wide)` by `h*(1.0-.12*wide)`. |
| Dark top on the iris | Gradient `U` darkens the upper iris; a ring gradient `D` darkens the rim. |
| Big pupil | Pupil scale `clamp(.62+.38*pup, .80, 1.08)`. Even `fear` keeps a large pupil. |
| Highlights | One large oval highlight upper left (grows with `gl`), plus one small dot lower right. |
| Thick upper lash line | A filled ink shape with an outer flick (`lash`). |
| Tapered lower lid line | A filled ink taper (win branch). |
| Lower lid shadow | A purple gradient `rgba(50,20,60,...)` under the upper lid. |

Special eye values:
- `slit:1`: slit pupil (Queen, Cinder, Kiln's fury).
- `glow`: ember glow in the iris.
- `ang`: angry slant of the upper lid.
- `refl` + `big`: a picture drawn into the eye. In the hook this is the Prince, rendered live from Kiln's point of view and shown in Kiln's eye.
- `dead`: no highlight.

### Moods

`MOOD` in `src/faceact.js` holds these moods: `calm`, `joy`, `laugh`, `tender`, `wonder`, `fear`, `sad`, `cry`, `angry`, `wary`, `smug`, `sly`. `mood(name, k, extra)` blends calm toward a mood.

Face value keys:
- `by`: brow lift
- `br`: brow angle (+ = angry, - = sad)
- `bs`: one brow raised
- `sq`: lower lid up
- `lid`: upper lid down
- `wide`: eyes wide open
- `gx`, `gy`: gaze
- `pup`: pupil size
- `gl`: highlight size
- `blush`
- `tear`
- `sweat`

`src/hook.js` also has two hook-only faces: `MAD` (angry with a closed mouth) and `FURY` (slit pupils, `ang:.9`, small pupils). `FURY` is inserted into `hook.js` by `hook/stage.py`.

Show anger clearly: low brows, narrowed lids, `ang`. The owner asked for visible emotion.

### Living eyes

`eyes(t, seed, f, o)` in `src/faceact.js`:
- Gaze holds for 0.45 - 1.70 s, then jumps in about 2 frames (0.055 s). Lids follow the gaze up and down.
- Blinks come every 1.7 - 4.0 s and last about 6 frames. About 28 % of blinks are double blinks.
- `noblink:1` turns blinking off for held or frozen poses.

### Mouths: simple ink lines only

`drawMouth()` in `src/faceact.js` draws all mouths. `vis(cues, t)` reads lip-sync cues.

- **Closed mouth:** a single ink line. It curves with smile `vs` and has small corner ticks when smiling.
- **Open mouth:** dark red inside `#4c0f1c`, tongue, upper / lower teeth, and the same ink outline.
- Nine mouth shapes `VIS` (`X`, `A` to `H`), each with width / open / round / teeth / tongue values. `vis()` mixes three nearby time samples, so the jaw never pops.
- Tam's mouth sits between moustache and beard: `tamMouth()` in `src/hcloth.js` (also in `src/outfit.js`).

Lip sync must come **from the chosen audio take**. The cues are built by `hook/audio4/lipcues.py` (V4) and read from `hook/a/lip.json` by `src/hook.js`, or from the V4 lip file by `src/hook4.js`. Rebuild the bundle after the lip file changes. Mouths must open on words and close in pauses. In V3, mouths stayed closed during the street lines (26-38 s); do not repeat that.

**Rejected:** thick, tinted, per-character lips. The rejected version is kept only for history in `storm/bak/lipsv2/`. The approved simple mouth came from `kit/faceact_before_storm.js`.

---

## 8. Hair

Hair is made of grooved locks.

| Function | File | Used for |
|---|---|---|
| `strandHair(H, ramp, dk)` | `src/khair.js` (kitchen / hook Kiln), `src/hkhair.js` (same code plus exports `tex` and `lock`) | Kiln (`dk=0`, blue) and Cinder (`dk=1`, red) |
| `lock(pts, w0, flat, tip, out)` | `src/hkhair.js` | One ridged lock along a curve: flattened section, ridges on top, tapered tip |
| `tex(base, light, dark)` | `src/hkhair.js` | Strand texture with deep dark grooves between strands |
| `Mop`, `hairM`, `HAIR.mop` / `bun` / `hat` | `src/hcast.js` | Wren, the Prince, the Queen, folk, young Tam: locks that run along the skull |

How `strandHair` works:
- It hides the old glaze shell (`H.M.glaze`).
- It builds 3 layers of locks (24, 22 and 15).
- It adds **three swept tufts** (5 locks each). They make Kiln's silhouette.

Colours:
- Kiln: `tex('#3a88e2','#b4deff','#17439a')`, rim `#d8ecff`
- Cinder: `tex('#a22a30','#f79a7c','#560e20')`, rim `#ff9a70`

Rules:
- **No shine.** Hair materials use `gloss:0, env:0, sss:0`. The old shiny glaze hair looked like plastic and was rejected.
- Hair lag: head turns drive hair lag in `v_human.js` ("angular velocity of the head drives hair lag").
- The blue of Kiln's hair is part of his locked design. Keep it in every shot.

---

## 9. Clothes and cloth

Files:
- `src/hcloth.js`: cloth helpers for the new hook cast, uses `hpaint.js`. Imported by `src/hcast.js` and `src/nobody2.js`.
- `src/outfit.js`: the kitchen version, uses `painted.js`
- `outfits(...)` (in both files) dresses Kiln, Cinder and Tam. `src/hook.js` and `src/hook4.js` import it from `src/outfit.js` and call `outfits(K,CX,Tm,flat)`.

| Helper | What it draws |
|---|---|
| `cloth(w,h,k,c,seed,fn)` | Woven cloth ground with washes and soft folds (units: cm) |
| `seam`, `dash`, `zig`, `hem`, `spiral`, `patch`, `path` | Seams, running stitches, zig-zag trim, scroll hems, spirals, patches, free lines |
| `flame` | Our own small kiln-flame emblem (embroidered on waistcoats) |
| `furGeo`, `furMat`, `cuffs`, `ring` | Fur made of leaf-shaped tufts, dark at the root and light at the tip (collars and cuffs) |

Costume rules from the code:
- Kiln: waistcoat with scroll hem, piped edges and flame emblems; shirt with shoulder seams and cuff bands; light wool trim on rolled sleeves; tooled leather belt with stitched edges (`#8a4f2c`).
- Cinder: the same cut in dark colours, with a heavy fur collar and cuffs (`#2e2438` ... `#c9b3c4`).
- Tam: corded waistcoat with a pocket and a sheepskin collar.
- Hook Kiln: `KilnNew()` in `src/hcast.js` hides the vest, scarf, seams and brass and keeps the shirt, pants and boots.
- Cloth always shows **craft detail** (stitches, embroidery, patches). Plain flat colour looks cheap.
- Cloth moves with the body (`Loft`) and trails behind it (`Drape`). Never freeze cloth in a held pose; holds "creep" slightly (see the `seq` comment in `v_human.js`).

---

## 10. Sets and skies

| Set | Code | Notes |
|---|---|---|
| Sky dome | `dome()` in `src/hset.js` | Painted dome that follows the camera |
| Snowy village square | `Square()` in `src/hset.js` | Pines, mountains, well, barrels, stall, bunting, 620 snowflakes, pigeons; snow and birds run on the village clock |
| Flight | `Sky2(HP)` in `src/hsky.js` (`Flight()` in `hset.js` is the older version, replaced by `hook/stage.py`) | Cloud sea, snow range, dune sea with half-buried kilns, ash city at dusk |
| Ash court (palace) | `Court()` in `src/hset.js` + `Gate()` in `src/hsky.js` | Round ember window, three-step dais, throne of burnt roots, beams and dust from the hole; **lighting approved, do not change** |
| Title | `Title()` in `src/hset.js` | See section 13 |
| Tam's kitchen | `src/kitchen.js` with the walls in `src/painted.js` | The first painted-look test |

---

## 11. Camera and lenses

- `setCam(position, target, fov, {roll, sh})` in `src/hlib.js`. `fov` is the **vertical** angle in degrees.
- In the 38 `setCam` calls of `src/hook.js`, the field of view runs from 15 to 46. Most shots use 26-40.

Approximate full-frame focal lengths (my conversion, 24 mm frame height):

| fov | Lens | Use |
|---|---|---|
| 46 | about 28 mm | wide establishing shot |
| 40 | about 33 mm | wide |
| 30 | about 45 mm | standard (default) |
| 24 | about 56 mm | close-up push-ins (`lerp(30,24,k)`) |
| 15 | about 90 mm | long-lens compression |

Rules:
- **Hand-held feel:** pass `{sh: hand(t, k)}`. `hand()` adds a small noise drift (about .004 x k). Use `k` .25 to .6. 27 of the 40 hook shots use it.
- **Slow push-ins** on faces. They narrow the field of view and pull focus at the same time (`lerp(fov...)`, `foc` easing).
- **Shallow depth of field** for faces (`ap` 1.1 - 2.4). Deep focus for wides (`ap` .3 - .7). Set `foc` to the real distance to the eyes. Some shots compute it from the head position (`dd` in `wake`).
- Moves use the eases in `EASE` (`src/v_human.js`). Do not use linear moves.
- Punch / fist shots: use a wide lens close to the fist and hold on the gap. Check that the fist never enters the face (lesson from the trailer).
- Nobody shots: low, slow, from far away, with long focus on the eyes. Never frame his body.

---

## 12. VFX: fire, embers, magic

| Effect | Code | Look rule |
|---|---|---|
| Fire | `Vfx.flame(p,w,h,t,o)` in `src/vfx.js` | One **connected** body of fire. Ridged noise makes pointed tongues, a rising warp bends them, and the tips tear off. Palettes `HOT` (red, orange, yellow) and `GOLD`. |
| Firelight on surfaces | `Vfx` glow planes (`gm()` material) | Light that **brightens the paint below it** (result = paint x (1 + light)). It never paints over it. |
| Shared flicker | `Vfx.lit(t,H)` | One flicker value for flames, stones, floor and faces |
| Hearth | `Vfx.hearth(t,H)` | `H` 1 = cosy, 2.5 = eruption; the front row swells and leans out |
| Lightning | `Vfx.arc(a,b,t,o)` | Jagged arc that jumps to a new path 15 times a second |
| Golden sparks | `Vfx.burst(fx,p,t,n,c)` | Thrown up, then floating; default `#ffd070` |
| Flash envelope | `flash(t,L)` in `src/vfx.js` | Fast attack and a short second pulse. Check every flash frame. |
| Embers, dust, puffs, sparks, rings, light shafts, speed streaks | `FX` in `src/world.js` (`embers`, `dust`, `puff`, `spark`, `ring`, `shaft`, `streaks`) | Used in the hook through `fx.*` |
| Queen's flames | `flames(t,k)` in `src/hook.js` | Drive the gate emissive and the warm `light()` flare in `call` |
| Nobody's inside | `H.void` shader in `src/nobody2.js` | Night with one small warm light for every person he took |
| Impact | `rb` radial blur + exposure spike + `sat` dip (`hit`, `boom`) | Short. It must not leave black or grey frames. |

**Rejected fire:** flat "graphic" flame cards. Compare V2 and V3 in `art/look/KILN_Storm_V2_vs_V3_look.jpg`. V3, the connected fire shader, is the standard.

---

## 13. Title and text

- **The only text on screen is the title.** No subtitles, no captions, no narrator cards in the hook. There is no narrator at all.
- The name KILN is **never spoken**. It only appears as the title.
- The title is `Title()` in `src/hset.js`: four letters of **fired clay** in Kiln's blue glaze, with **one crack** running through all four. It is shown in the `title` shot of `src/hook.js`:
  - the letters land one by one (`EASE.back`, 0.09 s apart)
  - the crack grows (`TI.crack(c)`)
  - a warm glow rises behind them
  - lighting is the warm `#ffd6a0` title light
- The title is big, centred, cinematic and 3D, not a flat font overlay. See the last tile of `hook/t/u8.jpg`.
- The trailer-era text cards and caption files (`docs/notes/*.srt`) belong to the old narrated trailer. They are not part of the current look.

---

## 14. Rejected looks: do not do

| Rejected | Why / what to do instead |
|---|---|
| Photorealism (the "realistic 3D" pipeline) | Wrong direction. Keep painted walls plus toon 3D. |
| Shiny glazed shell hair | Looked like plastic. Use grooved locks (`strandHair`, `Mop`) with no gloss. |
| Thick, tinted, per-character lips | "Useless". Use simple ink-line mouths (`drawMouth`). Old version: `storm/bak/lipsv2/`. |
| Small pupils, big whites, washed-out iris, window-shaped shine | Fixed by the win eye style in `Face.draw`: iris fills the eye, dark top, big pupil, oval highlight. |
| Changing a face between shots | Faces are locked. Build each character once and act with face values only. |
| Haze or fog everywhere | Lifted the blacks. Clean air (`hz:0`); fog only for night blue and Nobody's dark. |
| Black night | Night is deep blue (`VOID` `#27357c`) with readable subjects. Reference: `hook/t/u8.jpg`. |
| Re-lighting the Queen's palace | Approved as it is (`HOT`, `COLD`, `Court()`, `Gate()`). |
| Letterbox bars, anamorphic streaks, heavy grain (trailer grade) | Full 16:9, `ana:0`, `gn` .012. |
| Dull, low-contrast, too-orange frames | Measure against the targets in section 1. |
| Flat "graphic" flame cards | Use the connected fire in `Vfx.flame`. |
| The first Nobody (`Nobody` in `src/hcast.js`), or showing Nobody's body in the hook | Use `src/nobody2.js`. In the hook show only eyes, shoes and one finger. Smile only at special moments. |
| Mouths closed while a character speaks | Build lip cues from the chosen audio take and check 8-10 frames per line. |
| Subtitles, narrator, spoken "KILN", text cards in the hook | Only the title is text. |
| Ink-drawn or 2D storyboards | Show real 3D stills with the real characters instead. |
| Empty, plain rooms | Fill sets with painted props, stone patches, shelves and hanging tools. |

---

## 15. Quick reference images

| Image | Shows |
|---|---|
| `hook/t/u8.jpg` | **Approved** night-blue time stop, the Queen's court, Nobody's eyes, shoes and finger, the title |
| `hook/t/*.jpg` | Other hook contact sheets (working stills) |
| `art/look/KILN_Storm_V2_vs_V3_look.jpg` | Painted kitchen, graphic fire (V2, rejected) against connected fire (V3) |
| `art/look/KILN_soft_light_test.jpg`, `art/look/KILN_Trailer_Thumbnail.jpg` | Light test and trailer thumbnail |
| `KILN_new_look_frames.jpg`, `KILN_expressions.jpg`, `KILN_costumes.jpg` (repo root) | Painted-look frames, expression sheet, costume sheet |
| `kit/e1_moods.jpg`, `kit/e1_mouths.jpg` | Mood and mouth-shape sheets |
| `hook/KILN_New_Characters_1.jpg`, `hook/KILN_New_Characters_2.jpg`, `hook/KILN_Nobody_New_Design.jpg` | Approved new cast and the Nobody design |
| `art/characters/*.png` | Trailer-era character references (Kiln, Tam, Duke, Ash Queen, Cinder) |
