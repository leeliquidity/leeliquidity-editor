# Avatar reels: one green-screen photo to a finished edit

Read this for a short reel where an AI version of the person sits in a clean studio and giant words and graphics appear around them. Also for "avatar reel", "train Claude to edit my avatar", or a folder of green-screen talking clips.

**Say this:** "Make an avatar reel about [topic]." With clips ready: "Edit the clips in my clips folder as an avatar reel."

Workflow learned from Harshit Nagvanvats's free guide "Train your Claude to edit AI avatar reels" (harshit_nagvanvats on Instagram; comment TRAIN on the "First 3 Seconds" reel to get the original). This page is our own wording, and the scripts and look are our own build. Their guide says to change any rule to your taste, so treat the numbers here as a starting point.

**What costs money:** only the talking clips (step 3). Script, cut-out, edit and checks are free and run on the person's computer.
**Whose face:** the person's own, or someone who agreed. The post needs the app's AI label.

## 1. Script
About 2.7 spoken words a second, so an 8 second clip holds about 20 words. Four or five clips make 25 to 35 seconds.
- First line: a whole sentence that makes people stay. One idea per clip. Never split a sentence over two clips.
- Ask how it should end: save, follow, comment a word, or nothing. Do not add an ending they did not ask for.
- Decide the picture now, because the gesture is filmed into the clip. Make this table and get a yes:

`clip | exact words | one big word | emoji | graphic | gesture, on which word, which side`

The graphic goes on the side the hand points to. **Left and right mean the viewer's side**, in the table, in the clip prompt and in `edit.json`; write "to the left of the picture" so no tool mirrors it. Prefer a big word with the letter O in it: the emoji sits inside the O.

## 2. The photo
One sharp photo, whole body with feet and some floor, sitting on a stool with hands on the knees. Plain, bright, evenly lit green behind and below. No green clothes, nothing shiny. The same photo starts every clip, so face, clothes and light never change.

## 3. The talking clips (paid)
Google Flow is what the guide uses; any tool that starts from a photo and speaks will do, HeyGen included. Read the price per clip from the person's own account, say it, and wait for a yes.

**Before spending anything,** build the edit with the still photo in place of the clips and a temporary voice. Then make **clip 1 alone**. Go on only when face, voice, hands and floor all look right, and ask for the same voice as clip 1 in the rest. Fill in per clip:

```
Vertical 9:16, 8 seconds, starting exactly on the attached photo. It should look like real footage.
Keep unchanged from first to last frame: face, hair, clothes, stool, skin, soft even light, flat bright green background.
Camera on a tripod: no movement, no zoom, whole body and floor always visible.
They stay seated and upright and blink naturally. The only gesture: [gesture] towards the [left/right] of the picture on the word "[word]".
Hands are complete and never pass in front of the face.
Voice: [age, accent, mood], the same voice in every clip, lips matching the words.
They start within half a second and say exactly this, in this order: "[words]"
Then they close their mouth and smile until the end. No music, no on-screen text, no other sounds.
```

Save as `clip1.mp4`, `clip2.mp4` in script order. Check that every word was said before paying for another try. If the tool puts a visible mark on the clips, leave it there.

## 4. Join, tighten, cut out
```bash
python3 SKILL/scripts/avatar_reel.py join clip1.mp4 clip2.mp4 clip3.mp4 --out joined.mp4
```
```bash
python3 SKILL/scripts/cut.py joined.mp4 --plan cuts.json --pause 0.3
```
```bash
python3 SKILL/scripts/cut.py joined.mp4 --apply cuts.json --out cut-v1.mp4
```
```bash
python3 SKILL/scripts/avatar_reel.py new PROJECT
```
```bash
python3 SKILL/scripts/avatar_reel.py key cut-v1.mp4 --out PROJECT/public/cutout.webm
```
`key` keeps the shadow that is really in the clip, so **never draw a second one**. Try `--seconds 2` first and open the check picture: hair, fingers, gaps under the arms, feet. A grey patch at the feet: lower `--shadow`, or raise `--floor` (0.6 means shadows are kept only in the bottom 40%). Then get the word times: `transcribe.py cut-v1.mp4 --words PROJECT/src/words.json`.

## 5. The edit
In `edit.json` set `cutout` to `cutout.webm` and `duration` to the length of `cut-v1.mp4`, then one scene per line, back to back:
```json
{"type": "stage", "from": 2.4, "to": 5, "why": "time runs out", "lead": "so before they", "keyword": "SCROLL", "emoji": "👀", "red": true, "at": 3.1, "side": "right",
 "items": [{"kind": "stopwatch", "at": 3.4, "value": 3, "w": 34, "y": 44}]}
```
| Field | What it does |
|---|---|
| `lead` | Small line above, typed letter by letter (`leadAt`, `typing` seconds) |
| `keyword`, `at` | The giant word, on the second it is said. Up to about 8 letters stays giant. `red` for one line in two or three |
| `emoji` | Inside the first O, or after the word when there is no O. It looks different on Apple, Windows and Linux |
| `side` | Where the graphic goes. The presenter slides the other way |
| `zoom` | 1.1 on the big lines |
| `items` | `stopwatch`, `phone`, and every kind in `modern-vox.md`: cards, chips, charts, photos, notes, stamps |

`avatar` sets the size and place of the presenter (`scale`, `shift`, `y`). Graphics leave towards their own edge; nothing just fades. Rendering at 60 frames a second makes words and graphics smooth, while the person stays at the clip's own rate, often 24.

Sound comes from the same file: `mix.py cut-v1.mp4 --edit PROJECT/src/edit.json --out mix.wav --music none` gives key clicks while a line types, a soft thump and shimmer on each big word, a pop per graphic, no whooshes, and the whole mix near -14 LUFS. Music only if they ask.

```bash
python3 SKILL/scripts/avatar_reel.py check PROJECT
```
Then stills, the short test, their yes, and the full render as in `SKILL.md`.

## 6. Check before showing
- Transcribe the finished video and compare it with the script, word by word.
- Two pictures a second on one sheet: `watch.py VIDEO --out check`. No text on the face, nothing over the hands, no grey patch or doubled shadow at the feet, no green rim.
- `qc.py` for loudness and peak, `probe.py --for reels` for size.
- Say plainly what was not checked. You cannot hear how the voice feels.

## 7. Fix it in one line
| They say | Do |
|---|---|
| "The graphic is late" | Set its `at` to the first word of that line in `words.json` |
| "It covers my hand" | Look at stills through the gesture, find the furthest point of the hand, move `x`, `y` or `w` clear of it |
| "The shadow is too dark" | `key` again with a lower `--shadow`, new file name |
| "It feels slow" | Pauses over 0.3 s out, `zoom` on the hook |
| "Make a before and after" | Raw clips small and muted on the left, the finished edit large on the right, both starting together |

**This is how it learns them:** when they dislike something or say "add this to my style", save it with `memory.py learn`, and keep a look they love with `style.py save`. Next time one line is enough.

## Tested so far
Join, pause cut, cut-out, sound and stills, on a drawn figure on a green background with a floor shadow. Not yet on a real person's hair, on a real Flow clip, or as a full moving video, so the first real job starts with `--seconds 2` and a short test.
