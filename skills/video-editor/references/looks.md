# Layouts, captions, motion, pictures and colour

A menu to choose from. Follow the reference first; use this when it leaves a gap. One energy level per video.

## Layouts, 9:16
| Layout | How |
|---|---|
| **Seam split** (the most common) | Graphic in the top 45 to 55%, face below, caption on the join at about 50 to 53% down |
| Full face | Caption at chest height, about 60 to 65% down, never on the chin |
| Pop above the head | Two or three icons or cards over the head. Needs space above, so film with it |
| Cut-out | The person in front of a page they point at, or a big word behind the head |
| Checklist | A box low in frame, items tick as they are said |
| Headline box | A solid box, bold white, upper third, changes only with the topic. Can replace captions |
| Moody | Black and white, film grain, words building, key word in an italic serif |

One measured creator: 42% split, 30% full face, 28% full picture, a new clip about every 1.3 seconds.

## Layouts, 16:9
Face to one side with words in the empty half. One big word behind the speaker. Two lists either side for a comparison. Blurred face with words on top. Full-screen number, chart or quote. Paper collage: photos on light paper, a giant word behind, black bars closing on the punchline.

## Captions
- 2 or 3 words is the safe default. Single words suit very fast shorts; up to 4 suits calm video. Copy the reference.
- They arrive on the first word's sound. If words run together, make the font a little smaller and add word spacing.
- Long videos: full captions, key words only, or none. Ask.
- Emphasis: one device every 3 to 5 seconds. A filled box, a colour, or a slam from 1.35 to 1 in 0.12 s.

## Premium text
Five words or fewer. The key words large and bold in the middle, the rest small above or below. A plain sans plus one italic serif for the special word. One accent colour, two fonts at most, one spacing rule.

## Which picture for which line
| The line is | Show |
|---|---|
| Growth or steady progress | A line drawing upwards |
| A number | Count up, big, with its source |
| A comparison | Two bars (`bars`) or two lists |
| "Three things" | Three items, landing on their words. The count must match |
| A person | Photo card with a name |
| A website, app or news | The real page: slow scroll, zoom, box, short label |
| A share of a group | Twelve grey faces, two turn to colour |
| An idea | A metaphor card, or five big words |
| A joke or a feeling | A quick cutaway or a small drawing |
| The closing thought | A quote card, then plain black |
| A platform | Its real logo, one by one |

If the line is not a number, a list or something you can picture, stay on the face. Match the meaning, not the word: "cut" in an editing video is a timeline, not a knife.

## Motion
- Say it in seconds and camera words: "push in 4% over 3 s", not "cinematic" or "slow". With no direction, defaults come out fast and bouncy.
- **Three zooms:** a quick punch on a key word, a slow push on an important thought, a sudden pull back to reset. Never crop the head.
- **Bar reveal:** a solid bar wipes across in 0.25 s and leaves the heavy word behind.
- **Whip:** about 8 blurred frames, sideways then vertical, only when moving between two worlds such as face to paper.
- **Match cut:** two pictures share a shape, for example a circle.
- **Punchline:** black bars close, one word flashes, then a plain card to rest the eye.
- **Muffled dip:** the music goes dull under a serious line, then opens up again.
- Start a graphic just before its word. Tie its end to a word too.
- Bars grow from zero. Text stays long enough to read twice.

## Colour
Do it lightly, after the cut. A little more contrast and saturation, slightly lower shadows, skin still natural. Match every clip to the best face shot, and give all B-roll the same treatment so it looks like one video. In a project this is `grade` in `style.json`. Warm for stories, neutral for trust, cool and dark for drama. A colour change can be the hook: grey, then colour floods in on the payoff.

## Sounds
Keep 10 to 15 approved sounds. Play them once for the person and keep the ones they like. Pop: something appears. Click: something is pressed. Deep soft thud: the heavy word. Whoosh: big moves only. Name the sound for each moment and land it within a tenth of a second. The first pass is usually too busy, so remove a third.

## Explainer and number scenes
Built into the starter, no After Effects needed. They suit the `explainer` and `numbers` styles and work in any other.

| `type` | For a line that | Fields |
|---|---|---|
| `phrase` | turns on one word | `lead`, `key`, `tail`, `mark: true` for the marker stroke |
| `bars` | compares amounts | `items: [{label, value, at, accent: false}]`, bars always start at zero |
| `meter` | gives a share | `value`, `of` (100 unless set), `label` |
| `slider` | goes from one number to another | `start`, `end`, `label`, `min`, `max` |

All take `from`, `to`, `at` (the second the word is said), `title`, `source`, `prefix`, `suffix`, `decimals`. Example over a face:
```json
{"type": "bars", "from": 12, "to": 15, "over": true, "side": "left", "title": "TIME PER VIDEO", "suffix": "h", "items": [{"label": "Before", "value": 6, "at": 12.4, "accent": false}, {"label": "Now", "value": 2, "at": 13.5}]}
```
- `over` plus `side` keeps the face in view. Tall video puts the card at chest height; check the first still and move it with `bottom`.
- **One object per line.** Pick the thing a viewer would understand in a second with no sound. If the same graphic would fit any other video, choose again.
- **Finish on the spoken number.** Set `at` about a second before the number is said (`count` changes the length), so the count lands with the voice.
- **Real numbers only,** from the script or a source, with `source` filled in. A forecast is labelled as one.
- Hold for a beat after it lands, then clear it before the next. Two objects at once split the eye.
- Make it carry on: when the next line builds on the same thing, keep the card and change it, rather than bringing in a new one.

## The 13 After Effects looks (Wajid's pack, from the person's own zip)
Limelight: local services. Afterglow: premium, moody. Cutaway: ads with real-world footage. Headliner: launches, events, hiring. Narrator: opinion and teaching. Brandstory: brand stories. Glowgrid: tech explainers with diagrams. Bluehour: serious business ads. Screentime: app how-tos. Neonhud: fast offers. Ghostfill: tips and lists. Datapulse: scripts full of numbers. Showreel: polished reels with constant small payoffs. Without After Effects, use the `explainer` and `numbers` styles above for teaching and number videos, or build a similar feel here, and say that it is not the pack.

## Two limits on every look
- **Flashing:** nothing flashes more than three times in one second. One quick flash on a hit is fine; a strobe is not.
- **Contrast:** words need an outline, shadow or box over moving footage. Test on the brightest frame they cross.
