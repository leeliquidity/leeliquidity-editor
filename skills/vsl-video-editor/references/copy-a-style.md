# Copy any editing style

The aim is that a viewer says "same energy", while every frame is the person's own.

## 1. Get the video
Best: the person sends the file. `watch.py` also takes a public link; try it once or twice. If it refuses, ask for a screen recording. Do not use someone's login or work around a paywall. If you could not watch it, say so, and never describe a style from its caption or title.

## 2. Study it like an editor
```
python3 SKILL/scripts/watch.py ref.mp4 --out study/NAME
python3 SKILL/scripts/watch.py ref.mp4 --out study/NAME-hook --fps 10 --from 0 --to 4 --no-words
```
Look at every sheet. Run the second line again on the best transitions, at 15 to 30 frames a second for a second or two. The `watch` skill is a good alternative for quick questions about a video. Count, don't guess: seconds between cuts, words per caption, how long a word takes to arrive.

## 3. Fill in the style card
```
STYLE CARD: [name]            Source: [link], watched [all / part]
Pace        seconds per shot at the start, middle, end; what triggers a cut
Hook        first frame, first words, first movement
Captions    words at a time, size, place, font feel, colour, how they arrive, what gets highlighted
Colour      background, text, one accent (hex values read from frames)
Motion      how things enter and leave, time in seconds, camera pushes, overshoot or smooth
Pictures    paper, screenshots, 3D, cut-outs, charts; full screen or beside the face
Face        size, position, how often it is on screen
Sound       music mood and speed, effects on what, where it goes silent
Signature   the 2 or 3 moves that make it theirs
Avoid       things in it that don't fit this person
```

## 4. Turn it into a style file
Copy the nearest file from `assets/styles/` and change it.

| Starter | Feels like |
|---|---|
| `editorial-dark` | Premium, near-black, one warm red, heavy key word |
| `clean-light` | Modern software, white cards, blue accent |
| `bold-boxes` | Creator tutorial, solid caption boxes, hard swaps |
| `kinetic` | High energy, big capitals that slam in |
| `documentary` | Story, serif titles, slow fades |

`motion.in` is seconds for something to arrive, `motion.push` is how far the camera creeps, `motion.type` is slide, rise, slam or fade, `motion.cut` is wipe or hard, `captions.words` is words at a time, `captions.y` is height in percent. A font file goes in `public/` with its name in `fontFile`.

Signature moves need their own component in `src/index.jsx`: whip pans, a photo behind a giant word, paper texture, tickers, words behind the head. Build the signature first; it carries most of the likeness. For words behind the head use a person cut-out (`Barty-Bart__object-separation`).

## 5. Prove it
Render the same 8 to 12 seconds of the person's video. Put a still beside the reference and compare pace, type, colour and motion. Fix the biggest difference, then show the person.

## Several references
Ask what they love in each. Take one as the base and borrow single moves from the others ("pace from the first, captions from the second"). Averaging them gives mush. To offer a choice, render the same three stills in 2 or 3 styles by swapping only `style.json`, then save the winner in memory.

## Other tools for this
`copy-video-style` (one short example), `rea-video` (takes a video apart shot by shot), `reverse-any-video` (rebuilds a video as an editable project), `style-sampling` (ready-made styles), `shotlist` (cinematic shots). Match the job, don't run them all.
