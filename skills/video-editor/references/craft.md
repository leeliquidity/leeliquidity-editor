# Editing craft: the basics behind every style

Read this when someone is new to editing, when a simple edit feels off, or when a choice (which cut, how loud, what colour) needs a reason. The numbers are common working practice gathered in December 2026, mostly from summaries of editing guides; treat them as starting points and let eyes and ears decide.

## The order of work

1. **Assembly:** everything in order. 2. **Rough cut:** the words right. 3. **Fine cut:** the timing right.
4. **Picture lock:** timing frozen and approved. 5. **Colour and sound** only after the lock, because any later trim breaks both. 6. **Graphics, captions, export.**

The two most common beginner mistakes are decorating before the story works, and bad sound. Words and sound first, decoration last.

## Cuts, and when to use each

| Cut | What it is | Use it for |
|---|---|---|
| Hard cut | Next shot, no effect | Nearly everything |
| Jump cut | Same framing, time skipped | Talking videos; hide it with a picture or a crop change |
| J-cut | Next sound starts before its picture | Pulling the viewer forward |
| L-cut | Sound carries on over the next picture | Holding a feeling over a reaction or cutaway |
| Cut on action | Cut in the middle of a movement | Hiding a join: cut on the gesture, not the still face |
| Cutaway | Leave for something related, then return | Covering a join, showing proof, resting the eye |
| Cut-in | A close detail of something already in shot | Showing what they point at |
| Cross-cut | Back and forth between two things | Before and after, problem and fix; each return shorter |
| Montage | A run of short shots | Squeezing time; needs music and a clear start and end |
| Match cut | Two shots share a shape or movement | A showpiece; once or twice a video |
| Smash cut | Sudden quiet to loud, or the reverse | A joke or a shock; once |

**Choosing a cut:** it should serve the feeling first, then the story, then the rhythm, then where the eye already is. In fast short video keep the point of interest in the same part of the frame across a cut so the viewer does not hunt for it.

## Screen direction

- With two people, picture a line between them and keep every camera on one side of it. Then person A always looks right and person B always looks left.
- Never mirror a shot to fix framing; it flips which way they face.
- When someone looks off-screen, the next shot shows what they see.
- Cropping wide to tall: leave more room on the side the person is looking toward.

## Rhythm

- Under speech, the words set the rhythm. If music and words fight, move the music.
- Do not cut on every beat; it becomes a metronome. Cut on strong beats and on changes in the song, and hold a shot through a quiet passage.
- Vary shot length. Short for energy, long for weight. Let the shot after a big line run longer.
- Rough ranges editors use: calm talking or teaching, a change every 4 to 8 seconds; fast short video, every 1 to 2 seconds; long videos, every 10 to 30 seconds. These are habits, not platform rules. The reference video and the retention graph decide.
- Over-editing is real: constant zooms and whooshes tire people.

## Sound

- **While editing:** speech peaks between -12 and -6 on the meter; 0 is permanent distortion. Music under speech sits about 18 to 25 below the top.
- **Voice chain, in order:** remove clicks and hum; cut the rumble (below 80 to 100 Hz for a low voice, 100 to 150 for a higher one); cut a little at 200 to 400 Hz if boxy; compress gently; tame harsh "s" sounds (around 6 to 7 kHz) only if they sting; lift a little at 3 to 5 kHz only if dull; set loudness last. Cut before boosting, and only a few dB.
- **Noise removal:** light is safe; heavy sounds watery. Several light passes beat one heavy one.
- **Room tone:** cutting silence leaves holes where the background hiss vanishes and returns, which people hear as "edited". Ask for 30 seconds of the empty room and lay it under the whole cut. Do not loop a short piece.
- **Tiny fades** (a few thousandths of a second) on each side of every sound cut stop clicks. `cut.py` does this.
- **Ducking:** music drops when the voice is present and rises in gaps: 6 to 12 dB for a gentle dip, more for dense speech, falling fast and recovering over about half a second.
- **Phones:** their speakers play almost nothing below about 200 Hz, so a deep thud vanishes; give low sounds some body higher up. Phones are nearly mono, so check the mix in mono. Ask the person to play it once on a phone speaker at half volume and once on mute.
- **Loudness:** finish video at -14 with peaks at or under -1. Measure first, then set, in two passes (`cleanup.md`); a single pass can make the volume ride up and down.

## Colour

- **Two jobs, in order:** correct it (exposure, white balance, contrast, saturation), then give it a look. A look on an uncorrected clip behaves unpredictably.
- **White balance:** find something that should be white or grey and make it neutral, before judging skin.
- **Exposure:** nothing important clipped to pure white. Faces usually sit in the middle to upper-middle of the brightness range; the face must look right.
- **Skin:** if faces drift green or magenta, white balance is off. Check again after any look.
- **Ready-made looks (LUTs):** a conversion one turns flat "log" footage into normal colour, once, at full strength. Never put it on footage that is already normal, such as ordinary phone footage. A creative one goes on at 30 to 60%, never 100%, then exposure is re-checked.
- If skin looks right and nothing is clipped, leave the colour alone.

## Text

- Clear contrast with what is behind it; an outline, shadow or box over moving footage.
- One or two fonts, consistent sizes.
- Long enough to read twice.
- Inside the safe box (`platforms.md`).

## Transitions

- The cut is the transition. A different effect between every clip is the classic beginner tell.
- A dissolve means a little time passed or the place changed. A fade to black means a lot of time passed or a chapter ended.
- Never dissolve between two takes of the same talking head; the face melts. Use a cutaway or a crop change.

## Speed

- Slow motion has to be filmed for it: at least double the delivery frame rate (60 filmed for 30 delivered gives half speed).
- If frames must be invented, try blending first. The smarter method smears on hands, hair and busy backgrounds. Always watch the result.
- A speed ramp skips the dull middle of a movement. For cutaways only.
- Never change the speed of someone talking to fit a gap.

## Shake

- Stabilise only shots meant to be still or smooth. It always crops; if the head is near the edge it will be cut off.
- Start low. A little leftover movement looks more natural than a locked frame.
- For faces use the simple method (position, scale, rotation); the warping kind makes faces ripple.

## Recording a screen (tell them before they record)

- 1920x1080 or more, 30 frames a second.
- Make everything bigger first: zoom the app to 110 to 125% (code larger still).
- Plain desktop, bookmarks hidden, notifications off, bigger cursor.
- Move the mouse slower than feels natural; pause before and after each click.
- Highlight in the edit, not by selecting text with the mouse.

## Files and backups

- Three copies of the footage, on two kinds of storage, one somewhere else. Back up before editing.
- Keep the working files too: `edit.json`, `style.json`, `words.json`, cut lists and the memory folder.

## What a simple edit leaves alone

- Pauses that carry meaning: before a reveal, a breath, a laugh.
- The speed of speech.
- Colour that is already fine.
- A steady shot.
- Sound that is already clean.
- The frame rate and shape of the footage.
- Screen direction.
- The original files.
