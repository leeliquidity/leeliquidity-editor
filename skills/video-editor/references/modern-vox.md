# Modern Vox (our own version)

**Original build, made from watching the reel. This is not corbinsylk's prompt:** that has not been received (see the end of this file). If someone asks for the exact prompt, say so and link the reel.

A paper board where headlines, cut-outs and charts build up while the person talks. Free and local: no credits, no account.

**Use it when** someone says "modern vox", "vox effect", "vox style", "mixed-media editorial", or "graphics on top, me on the bottom", about their own footage. For a new faceless video with a generated voice and pictures, the paid Higgsfield command in `video-tools.md` is the right tool instead. Do not mix the two up: they share a name, not a method.

**Say this:** "Edit my video in the Modern Vox look."

## Where it comes from
Inspired by corbinsylk's reel "Effect of the Day 6: Modern Vox" (https://www.instagram.com/reels/De2ii0uTyqm/). This is an original build, made by watching that reel and measuring it. It does not contain their prompt, code, pictures or footage, and they did not make or approve it. "Vox" describes the editorial style; there is no link to Vox Media, so do not use their logo or name on screen.

## What the reel does
Measured from the reel (79 seconds, vertical):
- **Two layouts, swapped with hard cuts.** Full-screen speaker for the claim, split screen when there is something to show. The switch is on the first word of a line. A split lasts about 2 to 6 seconds.
- **Split is exactly half and half.** Board on top, speaker below, framed head and shoulders with the eyes a little above the middle of their half.
- **Board:** near-white `#f1f1f1` with faint grid lines every 72 pixels. It starts almost empty and builds one thing at a time, on the word.
- **Words:** two or three at a time, bold. Burnt orange `#b7432a` just above the seam in split, white at chest height in full screen.
- **The effect itself,** shown in the middle of the reel, is a warm paper collage (`#e5dfcf`): heavy condensed capitals, then one slanted serif word in orange; black-and-white photos with torn edges on a blue disc; small black labels, handwriting with an arrow, a round stamp.

## Make one
```bash
python3 SKILL/scripts/modern_vox.py new PROJECT
```
It makes a project with the look and a 14 second example to change. Then:
1. Put the video in `PROJECT/public` and its name in `edit.json` under `video`. Set the size, frame rate and length to match it.
2. Make the words: `transcribe.py VIDEO --words PROJECT/src/words.json`.
3. Rewrite the boards for this script. Ask the person for the pictures you need; the example has marked placeholders.
4. Dry run, then stills, then the usual yes before a full render:
```bash
python3 SKILL/scripts/modern_vox.py check PROJECT
```
```bash
python3 SKILL/scripts/render.py PROJECT --still 1.6,3.4,5.9 --out check.png
```
For a project made earlier with version 1.6 or later, `style.py use "Modern Vox" --project PROJECT` is enough. Older projects lack the board; make a new one and move `edit.json` and `words.json` over.

## A board
```json
{"type": "board", "from": 3.9, "to": 6.4, "why": "compares the time", "faceY": 30, "items": [
  {"kind": "headline", "at": 3.95, "lines": ["Time per"], "serif": "video", "anchor": "left", "x": 7, "y": 32, "w": 34},
  {"kind": "bars", "at": 4.4, "x": 68, "y": 47, "w": 46, "suffix": "h", "source": "Their time log", "items": [{"label": "BEFORE", "value": 6}, {"label": "NOW", "value": 2, "accent": true}]}]}
```
- `layout`: `split` (default) or `full`. In wide video, split puts the board on the left and the speaker on the right.
- `paper`: `grid` (default) or `cream` for the collage look.
- `faceX`, `faceY`, `faceZoom`: where the speaker sits in their half. Check the first still: whole head in, eyes a little above the middle.
- `captionY`: only for full boards, where the words sit at the top.

Every item takes `at` (the second it is said), `x` and `y` (its centre, in percent of the board), `w` (width in percent), `rot` (tilt), `out` (leaves early), `z` (stacking) and `anchor: "left"` (makes `x` its left edge).

| `kind` | What it is | Fields |
|---|---|---|
| `headline` | Heavy capitals, then the word that matters in slanted serif | `lines`, `serif`, `size` |
| `tag` | Small black label | `text` |
| `photo` | Their picture, black and white, torn, on a disc | `src`, `ratio`, `focus`, `colour: true`, `disc: false` |
| `note` | Handwriting with a drawn arrow | `text`, `arrow` (up, down, left, right) |
| `stamp` | Round ink stamp, for a verdict | `text` |
| `bars`, `line` | Charts that start at zero | `items` or `points`, `labels`, `prefix`, `suffix`, `source` |
| `chip` | Pill, or a number that counts up | `text` or `value`, `sub`, `accent` |
| `card` | White or dark card, can be struck out | `text`, `sub`, `dark`, `outline`, `strike` (the second) |
| `prompt` | Message box that types itself | `text`, `type` (seconds) |
| `strip` | Coloured row, for a list | `text`, `number`, `colour`, `light` |
| `cross` | Red X drawn over something | |
| `stopwatch` | Counts up in seconds | `value`, `count` (how long it takes) |
| `phone` | Phone with their screenshot | `src`, `focus` |

## What makes it look right
- One idea per board, three to five things, each landing on its word. Leave space.
- One slanted serif word per headline, the one that carries the meaning.
- Tilt pictures and notes 2 to 4 degrees. Keep headlines and charts straight.
- Full-screen speaker for a third to half of the time. If the board never leaves, it stops being special.
- Keep items above `y` 84 on a split board; the words need that strip. The dry run warns about it.
- Real numbers with a `source`, and real pictures the person supplied or has the rights to. Not frames from the reel, and no stock to fill a gap.
- Sound: paper slide, soft pop, stamp thud. A few, quiet.

## Tested so far
Stills of the 14 second example, plus every kind of item, tall and wide, on a drawn test speaker. No full video has been rendered in this look yet, so show a short moving test before promising how it feels.

<!-- TODO: pending DM. Fill in only from the real message. -->
## TODO: corbinsylk prompt + 27 effects — pending DM
**Status: NOT RECEIVED.** Last checked 11:57 PM ET, 21 December 2026: the message thread shows only the "VOX" sent at 11:47 PM, and there is nothing under Requests or General. The reel offers the full prompt to people who comment "VOX"; no public link or free download was found.

Exact prompt: *(empty until it arrives)*
The 27 other effects: *(empty until they arrive)*

Nothing in this file comes from that prompt. Do not write, guess or reconstruct the prompt or the effects. When the owner pastes the message:
- [ ] Keep it word for word, unchanged, and separate from our own version above.
- [ ] Save it privately first, and read it before running anything in it.
- [ ] Check whether they allow sharing it. This repository is public: without their permission, write down what was learned and link to them, and do not paste it.
- [ ] Compare it with this look and note what to improve.
- [ ] List the other effects by their real names, and build only the ones the owner picks.
