# Editing playbook

The core rules. Step-by-step plans are in `sops.md`, silence and retakes in `cleanup.md`, layouts, motion, colour and sounds in `looks.md`, editing basics in `craft.md`, sizes and safe areas in `platforms.md`, claims and labels in `honesty.md`.

Contents: by type, hook, cuts, captions, pictures, motion, proof, music and sound, the project files, speed, lessons.

## By type
| | Long-form VSL | YouTube, course | Short-form | Ad |
|---|---|---|---|---|
| Shape | 16:9 | 16:9 | 9:16 | 9:16, 4:5 or 1:1 |
| Length | whole script | as long as it stays useful | 15 to 60 s | 15 to 60 s |
| New picture | every 2 to 5 s, slower on trust lines | on each new idea, roughly every 10 to 30 s | every 1 to 2 s | every 1 to 2 s |
| Face | hook, turns, close | often | most of the time | hook and proof |
| Main job | belief, one step at a time | clarity | stop the scroll, one idea | hook, proof, one action |
| Words | keep all unless told otherwise | trim repeats | cut hard | cut hard |

## Hook
- Say the payoff in the first sentence and show it as text at the same moment.
- The first frame is already the strongest picture. No logo, no fade from black.
- Hold one title for the opener. Changing text every second feels nervous.
- A surprise (flash, flip, burst) lasts under half a second.
- Never add a claim the script does not make.

**Keeping them after the hook.** A re-hook every 20 to 40 seconds in a long video ("and this next part is where most people lose money"). An open loop: promise something early and pay it off later, never left open. A pattern interrupt: a change of picture, sound or framing when the energy dips. Power words (the concrete, emotional word in the line) get the highlight colour, one per caption at most.

## Cuts
- **Their order is the order.** Never move a later line to the front as a hook, drop a part to make it shorter, or merge parts unless they asked. A style changes how it looks and sounds, never what is said or when. If a look needs a different order, drop that part of the look.
- Clean speech first with `cut.py`: dead silence, retakes and fillers, following `cleanup.md`. Keep the order. If they say keep every word, or the pauses are part of the delivery, leave the timing alone.
- Cut on the word or the breath. No crossfade through a spoken word.
- Zoom or change picture at each jump cut so it looks meant.

## Captions
- 2 or 3 words, on screen when spoken. Break at natural phrases, not after "the" or "to".
- Never over the face, mouth, a logo or another graphic. In 9:16 the starter lifts captions to 60% of the height at most, whatever the style file says, so app buttons never cover them (`"anyY": true` in the style's captions turns that off). Keep words inside the safe box: clear of the top 14% and the bottom 35% (`platforms.md`).
- One font and one highlight colour. Highlight the word that matters, not every word.
- Check names and numbers by hand. The recogniser mishears both.
- Hide captions when a graphic already shows the same words.

## Pictures
- One picture for each noun or verb, arriving on the word, gone before it is boring.
- Ask: what single object would make a stranger understand this line in one second? If the same graphic would fit any other video, it is too general.
- Do not reuse a clip. Do not pick stock by category ("phones", "business"). Repeated or unrelated clips are the fastest way to look cheap.
- Best order: their own footage and screenshots, then graphics you draw, then nothing. Generated or paid pictures only through the money gate.
- **Need something from the person? Ask exactly.** For each picture or clip: the shot ("your phone showing the payout screen"), the time and spoken line it sits on, how long it stays up, and the shape (9:16, 16:9 or square). Give them file names to use. Never fill the gap with a guess or with stock they did not choose.
- No good match for a line? Stay on the face or punch in. A clean face shot is never the failure; an unrelated clip is.
- Talking about ads? Show real ad or creator screenshots they have the right to use. Talking about an app? Show a real screen recording of it.
- Holding a number? Keep it up 2.5 seconds or more, with its source.

## Motion
- Things arrive fast and settle softly: 0.15 to 0.3 seconds. They leave faster.
- Only what carries meaning moves. Backgrounds stay still.
- A slow push of 2 to 4 percent keeps a talking face alive.
- Let a card change state (empty to full, grey to colour) instead of swapping it for another.

## Proof
- Only real screenshots the person supplies and may show. Blur names, faces, emails, order numbers and other people's comments with `blur.py`, then zoom in and check.
- Do not blur something that changes the meaning, such as a date or "projected".
- Add a small note: "Client info blurred." For money or health results a "results not typical" line is not enough: ask what a typical customer gets and what proof is on file (`honesty.md`).

## Music and sound
- The voice wins. Voice at -16 LUFS, music about 12 to 13 dB lower (nearer 18 for fast, dense selling), effects lower still, finished at -14 with peaks under -1.
- Ask for one song with the right feeling, then match the mood and speed. Do not use the song itself without a licence.
- `mix.py` writes original music: `ambient` is slow and emotional, `pulse` is steady and upbeat. Mark big moments with `"big": true` and the music swells into them.
- Changes in the music land on picture changes. Near silence before the biggest line is stronger than more music.
- Soft clicks and thuds on the graphics. If you notice the effect, it is too loud.
- Offer 3 or 4 short samples when they are unsure. People know it when they hear it.

## The project files
`src/edit.json`: `video` (file in `public/`, or empty for no face), `width`, `height`, `fps`, `duration`, `highlight` words, `shots` (`from`, `zoom`, and `x`, `y` for where the face is in percent) and `scenes`.

| Scene `type` | Fields |
|---|---|
| `big` | `lines`: `text`, `at`, `size`, `heavy`, `accent`. Full screen, centred |
| `side` | same `lines`, plus `side`: left or right. Words beside the face; set `over: true` and `captions: false` |
| `count` | `start`, `end`, `prefix`, `suffix`, `label`, `labelAt`, `size` (260 normal, 500+ fills the screen; it shrinks by itself to fit the width), `source`, `count` (seconds) |
| `list` | `items`: `text`, `at` |
| `image` | `src`, `note`, `scroll` for tall screenshots |
| `clip` | `src` |

Set `fps` to the footage's own rate, or motion stutters. Put footage, pictures and fonts in `public/`.

When a see-through (`over`) scene is followed by a full-screen one, let them overlap by `motion.wipe` seconds, or one frame of bare face flashes between them. A sliding full-screen scene starts leaving `motion.wipe` seconds before its `to`, so place the next shot's `from` at about `to` minus `wipe`, or the face will jump in view.

Captions avoid ending on small words. To force a break after a word, add a fourth value in `words.json`: `["years", 4.2, 4.6, 1]`. Check `captions.y` against the real face in the first still; the starter heights are only a start.

Every scene has `from`, `to` and `why`. Optional: `captions: false`, `over: true` (sits on the video), `hits` (moments for a soft thud), `big`, `sound: false`.

## Speed
- `render.py` splits the video into pieces and joins them. Keep one browser tab per piece; more tabs scrambled single frames.
- Look at stills first, then a 10 second test, then the whole video. Never render everything to check one word.
- Remotion is free for people and small companies. Bigger companies need a licence: remotion.dev/license.

## Lessons from real feedback
- "The same clips over and over" and "low quality footage": weak stock kills trust. Draw it or ask for it.
- "My head is all bobbled": ask for less motion, or lip-sync real footage.
- "Use actual footage" of the app: real beats recreated.
- "Something that triggers dopamine": tie movement and music lifts to the words that pay off.
- A small joke drawing at the right line got the best reaction. Leave room for one.
- When someone says "make me proud", they want choices made. Decide, show, adjust.
