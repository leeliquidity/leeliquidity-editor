# Checks before anyone sees it

Automatic: `probe.py FILE --for APP` (colour, frame rate, bitrate and size against the app's limits), `qc.py` (length, broken, black or frozen parts, loudness, scrambled frames) and `transcribe.py --compare` (lost words). A LOOK result means open that moment and judge it; a very fast wipe is often reported as a scrambled frame and is fine.

Do it in two passes, because mixing them hides problems: first the **graphics** (plays twice, flashes by, text late, pops in, overlaps), then the **person** (face covered, repeated word, lips off, head cropped).

The platform's row in `platforms.md` "Safeguards by platform" is met, for every platform they named.

By eye, on the sheet and on stills at every new graphic:
- [ ] First frame would stop a stranger
- [ ] Captions clear of face, mouth, logos and graphics, all the way through
- [ ] Every name and number spelled as they spell it
- [ ] Each picture fits the exact words at that moment; none used twice
- [ ] Nothing cut off at the edges; in 9:16 all words inside the safe box (clear of the top 14% and bottom 35%), checked on a still
- [ ] Same font, colours and motion from start to end
- [ ] Private details blurred, checked at full size, including while things move
- [ ] Numbers have a source; no claim that is not in the script
- [ ] Every result shown has proof on file and the typical result beside it; any paid or gifted speaker is disclosed in picture and sound
- [ ] AI face, voice or realistic scene: consent on file, the label answer handed over, no AI "customer"
- [ ] Words have clear contrast on the brightest frame they cross; nothing flashes more than three times a second
- [ ] One effect per cut at most; no dissolve between two takes of the same face; no volume jump between clips
- [ ] Every join in the cut: no clipped word, no leftover word, no lost pause before a big line
- [ ] Spoken numbers and shown numbers match, including how many items are in a list
- [ ] Readable at phone size, and it makes sense on mute
- [ ] No picture chosen from a misheard word
- [ ] No old music or old end action left from the source clip
- [ ] Eyes and head: long looks away are covered
- [ ] Avatar or lip-sync: mouth, eyes, teeth and hands at six moments
- [ ] Matches the style card, side by side with the reference
- [ ] Same parts in the same order as the source, and the full length (compare with the script; explain any gap over 2 seconds)
- [ ] Every point from the voice messages is done, or named as not done

By ear, which needs a person (ask them to play it once on a phone speaker at half volume): is the voice always clear, does the music feel right, do the lifts land? Say plainly that you measured the sound but did not hear it.

## Say only what happened
People trust the report, so it must match what was done.
- "Watched" means you looked at frames and read the words. If you only read a caption or a title, say that.
- Name a skill, studio or tool as used only if you ran it in this job and can point at what it produced. A plain FFmpeg command is not the ffmpeg skill; a command-line render is not a studio preview.
- Could not open a link, file or project? Say which, with the exact error, and ask for it. Never describe what you could not see.
- Never invent a style and put a creator's name on it. Never invent a skill, a number, a review or a result.

- **A job that is still running is not done.** Keep checking a render or a paid generation until it finishes, check the finished file, and only then report. If something blocks the work, say so at once with the exact error instead of at the end.
- Several files to deliver: check every one, not the first.

After a fix, check the fixed part and the whole file again. Source files must be unchanged.
