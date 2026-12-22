# SOP: recreate a video style

1 Intake · 2 Watch · 3 Break down · 4 Plan · 5 Match · 6 Full video · 7 Cost and rights · 8 Working with the other skills · 9 Tested so far

Needs Python 3 with `opencv-python-headless` and `numpy`, FFmpeg, and `yt-dlp` for links. All free. `PROJECT` is a new folder outside this skill, private to the person.

## 1. Intake
Ask for what is missing, in one message: up to 5 links or files (five from one creator is best, because what repeats is the style), **one short story**, **one clear object** to explain. If the idea needs two objects, it is two videos.

```bash
python3 SKILL/scripts/recreate.py intake PROJECT LINK1 LINK2 LINK3 LINK4 LINK5 --story "..." --object "..."
```
Records link, title, channel, length, shape and frame rate in `project.json`. Read the titles back so the person can confirm they are the right videos.

- **"link not found"**: the ID was probably misread. Capital I, small l, 0 and O look alike. Tell the person and ask. Never swap in another video on your own, even when you are nearly sure.
- **"no video"**: the site refused. Ask for the file or a screen recording and carry on with the others. No logins, cookies, mirror sites or ways around the refusal. The breakdown will say "not studied".

## 2. Watch
Words first, so each shot knows its line (skip this for a video without speech). Use the path shown as `file` in `project.json`; a file the person sent stays where it was. With the video-editor skill installed:
```bash
python3 VIDEO_EDITOR/scripts/transcribe.py PROJECT/refs/01/video.mp4 --words PROJECT/refs/01/words.json
```
Any transcriber will do if it saves `[["word", start, end], ...]` in seconds. Then:
```bash
python3 SKILL/scripts/recreate.py sheets PROJECT
```
**30 frames a second:** a video within 0.3 of 30 (such as 29.97) keeps every real frame. Anything else is read at 30 a second by taking the nearest real frame: 24 and 25 repeat some, 60 drops half. No frames are blended. Say which happened; `project.json` records it.

Look at **all** of these, not a sample:

| File in `refs/01/` | Shows |
|---|---|
| `sheets/sheet-000.jpg` ... | every frame, labelled `f0123 4.10s` |
| `joins-00.jpg` | each place a shot may change: cut, whip move or dissolve |
| `shots-00.jpg` | first, middle and last frame of each shot |
| `shots.json` | the draft shot list with measured camera, colours, brightness, words and sound levels |

The shot detector is a first draft. Fix it from the pictures **before filling anything in**: `sheets PROJECT --only 1 --cuts 93,253,280` (all cuts, each the first frame of a new shot). It remembers them. The fields you filled stay with any shot whose first frame did not move. The measured camera follows corners in the picture; below about 50% `sure`, trust your eyes on the sheets instead.

## 3. Break down
In each `shots.json`, fill every empty field for every shot: `framing`, `camera_move` (direction and speed), `subject`, `action`, `lighting`, `materials`, `text`, `audio`, `transition_in`, `transition_out`, `idea` (the single thing this shot explains, one line). Shot number, times and length are already there.
```bash
python3 SKILL/scripts/recreate.py breakdown PROJECT
```
It writes `breakdown.md` and fails while anything is empty. If something cannot be told, write that: "music present, track unknown" is a real answer.

Then write `PROJECT/style-rules.md`. **A rule needs evidence:** which videos show it, and a number where there is one. Seen in only one of several videos, it is a one-off, not a rule. With a single reference, call them "seen here" and say that one video cannot prove a habit. If the person or a guide says the style is X and the frames say otherwise, report both.
```
Hook        first frame, first words, seconds until something happens
Pacing      typical shot length, shortest, longest; what triggers a change
Camera      moves during a shot, speed; moves between shots
One idea    how each shot earns its place
Look        models, materials, light, depth of field
Colour      hex values; scene colours against the one accent
Attention   how the eye is led to the important part
Type        font feel, size and height in % of the frame, words at a time, how it arrives
Sound       voice pace, gaps, effects on moves, music level
Ending      the payoff, last frame, call to action or none
Not used    things people assume that the frames do not show
```

## 4. Plan
Write `PROJECT/shot-list.md`. Story first: hook, 3 to 6 steps that each answer the last question, payoff on the last line. One row per shot, and **every shot names the rules it follows and the reference shot it is modelled on**. A shot that follows no rule, or explains nothing new, goes.

Each shot needs enough to be built without asking again:
```
Shot 4   3.10-4.80 s (51 frames)   idea: the door is heavier than the sea
Rules          pacing, camera, attention        Modelled on: ref 2 shot 11
Voice          exact words, start and end time
Text           exact words per caption, frame each one appears, place, size
Geometry       each object: shape, real size in metres, position; what is only suggested
Materials      base colour (hex), roughness, clear or solid, texture; which are your own work
Light          each light: place, size, strength, colour; background
Camera         lens (mm), start and end position and aim, easing, focus distance, blur
Motion         what moves, from frame to frame, easing
Sound          effect and the exact frame it lands on
In / out       how it joins the shots on both sides
```
Show the list and get a yes before building. It costs minutes to change now.

## 5. Match, one shot at a time
Choose the first shot by risk: the one that uses the hardest part of the look. Render small and short. Free ways to build: **Blender** (`pip install bpy` in its own Python folder, or the app) for realistic 3D; three.js or Remotion for flat or simple shapes.

**Practice or own shot?** To prove the look, rebuild a reference shot with your own models and drawings, for private comparison only. For a shot from the person's story, compare against the reference shot it is modelled on: the colour, camera, timing and type should match, the objects will not. In that case agree which numbers count before pass 1 and list the rest in `project.json`, such as `"skip": ["position", "size"]`. They are still shown, marked "off".

Each pass:
1. Render the shot at the original's frame rate.
2. Measure the important objects in both videos at the same frames, **with the same method for both**, and save them in `match/SHOT/boxes.json` as % of the frame: `{"plinth": {"ref": [[frame, x, y, w, h], ...], "render": [...]}}`. Frame 0 is the first frame being compared; use the same 3 or more frames in both. Measure at least the main object, and the caption if there is one. **Measure the render again every pass**: the script ignores boxes older than the render. Then open `pass-NN/boxes.jpg` and check that every box sits on its object in both videos; a wrong box gives a false pass.
3. Compare:
```bash
python3 SKILL/scripts/recreate.py compare PROJECT SHOT render.mp4 --ref 2 --shot 11 --changed "what you fixed"
```
`SHOT` is any short name for your rebuilt shot; `--ref` and `--shot` say which original it is held against. `--at` and `--length` (seconds) pick a part of the shot. `--track X Y W H` measures the camera in one area, for shots where a big part moves by itself. Fix these choices at pass 1 and keep them; if a measurement turns out wrong, correct it and **re-measure every earlier pass**, and say so in the log.

4. Open `match/SHOT/pass-NN/side-by-side.jpg`: original, render and difference at five matched moments. Write down what differs in composition, size, camera, timing, colour, light, text and motion.
5. Fix the largest difference first. One or two causes per pass, so you know what helped.
6. Go again.

**The bar.** Every line has to pass, and "not measured" is not a pass:

| Measure | Most allowed |
|---|---|
| Position of each measured object | 3% of the frame width |
| Size of each measured object | 8% |
| Zoom speed | 1.5% a second |
| Pan speed | 1.5% of the width a second |
| Length | 1 frame |
| Average colour | 8 (Lab distance on a 6 by 10 grid) |
| Worst area | 18 (same) |
| Brightness | 5% |

Then the eye check, which numbers cannot do: right shapes, right materials, text correct and readable, nothing poking through anything, movement feels the same at normal speed. Both must pass. The bar can be changed for a job in `project.json`, **before** the first pass or with the person's yes, never quietly to get a pass.

**When to stop.**
- Inside the bar and the eye check: done. Show it.
- **8 passes used:** the script refuses a ninth. Show the best pass, what is still off and what it would take. `--more` only after a yes.
- **Two passes with no real gain:** stop and offer three choices: accept it, relax one number, or simplify the shot.
- Tell the person at the start how long one pass takes, and never leave renders running unattended.

`match/SHOT/log.md` keeps every pass: what changed, each number, what was still off. Each `pass-NN/` keeps its render and picture, so before and after are always there. `recreate.py status PROJECT` lists every shot.

**What usually goes wrong, in this order**
- *Everything is slightly off:* it is the camera. Solve it from corners you can see in the original (floor line, box edges) across several frames, lens included, before touching colour. Check on frames you did not use.
- *The zoom looks right but the depth is wrong:* a lens change and a camera move look alike. Near and far things tell them apart.
- *Colours are off everywhere:* tone mapping. Set the view to plain sRGB before matching hex values.
- *One area is far off:* a light or reflection. Trace a floor reflection back to where its light must be.
- *Numbers improved but it looks worse:* trust the picture and fix it.
- *Small text measures badly:* render larger before judging it.

## 6. The full video: only after a yes
Ask with the length, shot count, render time estimated from the matched shot, and cost (normally none). Then:
- **Every shot** gets its own passes and log. Assemble only passed or accepted shots, and list the accepted ones.
- **Order:** the shot list. Hook in the first frame, payoff on the last line. No added call to action.
- **Joins:** only the kinds in the style rules, in about the same mix, each checked frame by frame across the join.
- **Captions:** one style, times from the final voice, inside the platform's safe area, spelling read once in full.
- **Voice:** the person's own, or a licensed one they approved. Never an imitation of the creator.
- **Music and effects:** note source, licence and link for each. Unknown licence means it stays out.
- **Export:** the references' shape, size and frame rate (for these Shorts 1080x1920, 30 fps, H.264, yuv420p, AAC 48 kHz), about -14 LUFS, peaks under -1 dB.
- Watch the whole export at normal speed, once with and once without sound, before showing it.
- Posting is a separate yes.

## 7. Cost and rights
- Free and local first. If a paid step would truly help, say what, why and the exact price, and wait. One yes covers one item.
- Learn structure and style: pacing, camera, colour, caption design. Do not reuse footage, sound, voice, script, characters, logos or artwork, and do not pass the result off as theirs.
- Downloading may be against a site's terms; use videos the person may study, keep them private, and delete them when the job ends if asked. Never put reference frames in a public repo or post.
- Check the licence of every font, model, texture, sound and track, including for business use, and list them in `PROJECT/licences.md`.
- Claims in the new story need their own sources. A reference is not a source.

## 8. Working with the other skills
Use them when installed; this SOP works without them.

| Skill | Use it for | Not for |
|---|---|---|
| `cook` | Long unattended look-development over many references, with fresh critics each round. Its rounds sit on top of this log | Skipping the 8-pass limit or any gate |
| `unlazy` | A full video with many shots: one gate per shot, checked by `recreate.py status` | One test shot |
| `cinetic-studio` | Hard transitions, sound timing and the final master check | Studying the references; that is steps 2 and 3 |
| `cinetic` | Ready-made Remotion parts for flat or typographic shots | Realistic 3D |
| `video-editor` | Voice, captions, music, export and platform checks for step 6 | |

## 9. Tested so far
22 December 2026, free tools only.
- **Steps 1 to 3:** four Shorts, 93 shots, 92 sheets holding all 5,383 frames, every field filled. The fifth was refused by YouTube and is marked not studied.
- **Step 5:** one 0.67 second part of one shot (20 frames, own models and drawings, Blender), 8 passes of 8. Pass 1 failed four numbers; pass 8 was inside all of them: position 2.5, size 6.5, zoom 0.5, pan 0.4, colour 6.5, worst area 12.6, brightness 1.5. By eye it is close, not identical: snow and floor are smoother, the ceiling pattern differs, the caption sits about 1.3% of the height too high.
- **What it taught:** a wrong measuring helper hid that caption gap until the pictures were looked at, and all 8 passes were measured again. That is why the script now draws the boxes.
- **How steady the numbers are:** the original against a re-encoded copy of itself gives zoom 0.3, pan 0.2, colour 0.8. A copy with an extra 4.7% a second of zoom fails, as it should.
- **Also checked** on made-up clips: 24 and 60 fps sources, a wrong shot, old boxes, an unmeasurable camera, the 8-pass stop, and one cold run by a reader who had only this page.
- **Not tested:** a shot from a new story, sound, a full video, vertical video from other sites, Windows or Mac.
- **Time:** on 4 processor cores without a graphics card, a pass of 20 frames took about 1 minute at 270x480 and 5 to 17 minutes at 540x960. Full size will be much slower.
