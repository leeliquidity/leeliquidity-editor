# Dead silence, retakes, filler words and voice clean-up

This is the first job on any recorded footage. A tight, clean take makes every later step easier, and changing it later moves every graphic. Tell the person they can record messily: stop, look at notes, repeat a line until it is right.

## The order
1. **Ask for the script too**, if one exists. It shows which lines to keep, which are missing, and how names are spelled.
2. **Check each clip:** `probe.py clip.mov`. It warns about HDR phone colour (goes grey after upload) and a wobbling frame rate (sound drifts). `--fix` writes a corrected copy.
3. **Line up sound and picture.** If the microphone was separate, sync it first; one clap at the start of each take makes that easy. Some cameras run slightly behind their sound, so check lips against words before cutting.
4. **Clean the voice** (below) if there is hiss, echo or traffic. It makes speech-to-text and silence finding more accurate.
5. **Transcribe:** `transcribe.py raw.mp4 --words words.json`
6. **Failed takes and retakes.** When a line was said several times, keep the **last complete take**, because people stop once they get it right. Listen to the others before dropping them, and ask which take they remember liking.
7. **Dead silence:** `cut.py raw.mp4 --plan cuts.json --words words.json`, read the list, then `cut.py raw.mp4 --apply cuts.json --out clean-v1.mp4`
8. **Filler words** (um, uh, er). `cut.py` lists them as "ask". Set `"do": true` for the ones to cut. Leave one if cutting it makes a visible jump or clips a word. Speech-to-text often hides fillers, so also listen.
9. **Check** (below), report the numbers ("2:46 became 0:31, 14 pauses, 3 repeated lines"), and get a **yes on the rough cut before any graphics**.

## How much silence to cut
| `--style` | Cuts pauses over | Leaves each side | For |
|---|---|---|---|
| `tight` | 0.18 s | 0.06 s | Shorts, ads, high energy |
| `natural` | 0.28 s | 0.10 s | Most talking videos |
| `calm` | 0.50 s | 0.16 s | Long sales videos, stories, serious topics |

Editors we studied disagree, from 0.25 to 0.5 s, so the video decides. Whatever the setting:
- **Keep the pause before a reveal and after a big line.** Set `"do": false` for it. Automatic cutting kills these first.
- A breath is neither silence nor a word. Keep natural ones, trim gasps.
- Cut silence before the first word and after the last word of every clip before joining clips, or each join gets a hole.
- **"Keep every word" and "don't touch my timing" win over all of this.**
- For an avatar, cut the voice before sending it to HeyGen, so nobody pays for dead air.

## Hiding the joins
Each cut makes the head jump. Cover it with a picture, or change the zoom by 8 to 15 percent, or let the sound of the next line start slightly before its picture (a J-cut) or run slightly after (an L-cut). If a jump shows for a moment before a full-screen graphic, start the graphic earlier.

## Check every join
- Listen across each one. The usual faults: the end of a sentence clipped, a word cut at the front, a leftover extra word. Give that cut more room and apply again.
- `transcribe.py clean-v1.mp4 --compare words.json` shows lost words. Words you meant to drop will be listed; nothing else should be.
- Read the new transcript for the same phrase twice in a row, half sentences and self-corrections.
- One wrong fact, such as an old price? Re-record that one line and swap it in.

## Voice clean-up
Free, on this computer. Low rumble out, light noise reduction, gentle levelling, then loudness in two passes. One pass can make the volume ride up and down; measuring first keeps it steady.
```
F="highpass=f=80,afftdn=nr=6:nf=-40,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120"
ffmpeg -i raw.mp4 -vn -af "$F,loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json" -f null - 2>&1 | tail -12
ffmpeg -i raw.mp4 -vn -af "$F,loudnorm=I=-16:TP=-1.5:LRA=9:measured_I=IN_I:measured_LRA=IN_LRA:measured_TP=IN_TP:measured_thresh=IN_THRESH:linear=true" -ar 48000 voice-clean.wav
```
Copy the four `input_` numbers from the first command into the second. For a higher voice raise the first number to 100 or 120. Harsh "s" sounds: add `deesser=i=0.4` after the compressor, and stop before it lisps. Compare raw and cleaned. If the voice sounds squashed, watery or like a phone, drop the noise step or go back to the original. For heavy echo or noise: `elevenlabs__voice-isolator`, Auphonic or Adobe Podcast (accounts, some paid). The raw file is never changed.

**Room tone.** Hard silence cuts leave holes where the background hiss disappears and comes back. Ask for 30 seconds of the empty room and lay it quietly under the whole cut. More on sound: `craft.md`.

## Eyes and mouth
Moments worth covering with a picture: eyes off the lens for half a second or more, a head turn past about 12 degrees, a fumble. Ordinary blinks are fine. `ghost-editor` can find these, but look at the worst ones yourself. If more than about half the video needs hiding, record again or use lip-sync.
