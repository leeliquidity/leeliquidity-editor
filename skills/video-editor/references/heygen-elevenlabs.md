# Make videos without recording: ElevenLabs + HeyGen

ElevenLabs makes the voice. HeyGen makes the face. This studio does the edit. The raw avatar video is never the finished video: captions, pictures, pacing and music are what make it feel real.

## Set up once
1. The person makes their own HeyGen and ElevenLabs accounts. Both are paid for serious use and prices change, so check the current plan pages with them. Never enter their password or card.
2. Connect both to Claude: claude.ai, Settings, Connectors, add **HeyGen** and **ElevenLabs**, sign in. In Claude Code, connectors from the same account usually appear too. Start a new session afterwards.
3. Check that you can see the tools by asking each for the account or credit balance. That is free.
4. Without connectors they can use both websites by hand. Give them the exact file and settings, and they bring back the result.
5. As soon as they have the accounts, install the companion skills: `python3 SKILL/scripts/install_skills.py --groups heygen,elevenlabs` (`heygen-avatar`, `heygen-video`, `heygen-translate` and seven ElevenLabs ones). They show up in a new session.

Keys belong in the connector or the app's own sign-in. Never in chat, a file or memory.

## The editing studio
**Recommend HeyGen**, and say in one line why it fits their job. Then use what they choose.

| Studio | How you work with it |
|---|---|
| **HeyGen (recommended)** | Through the connector: scenes with an avatar, pictures and clips, lip-sync, voices, filler-word removal, background removal and brand kit. Check which of these tools you can see; each paid step needs a yes at its exact cost. |
| Built in here (Remotion + FFmpeg) | Always there and free. Exact captions, silence cuts, styles, charts, music and checks. Use it alongside HeyGen: HeyGen for the person, this for the finish. |
| CapCut, Premiere, Resolve, Final Cut, Descript | You cannot press their buttons without a connector. Make the parts and hand them over: tightened cut, caption file (`.srt`), graphics as clips, music mix, and a list of what goes where with times. They place them. |
| After Effects | Same hand-over, or directly if they have a connector such as Surehand. |

Say plainly which studio made what. Never claim work was done in HeyGen when it was made here.

## Pick the route
| Situation | Route |
|---|---|
| Good real footage of them talking, but the words or sound must change | **Lip-sync the real footage.** Eyes, hands and room stay real, so it looks most natural |
| No usable footage, their own face | **Digital twin** from a filmed clip of them, then avatar video |
| Only a photo | **Photo avatar**. Fine for short clips, watch it closely |
| They don't want to be seen | Stock or designed avatar, or no face at all |
| Long video to many shorts | HeyGen AI clipping, or the `shorts` skill, which runs locally |
| Another language | HeyGen translate |

On the project behind this skill the fully generated avatar bobbed its head too much, and lip-sync on real footage looked better. Suggest lip-sync first when they have any decent take.

## Film once, use for months
One good session feeds the twin, the lip-sync and every later video. Follow HeyGen's current guide (link in `resources.md`). What mattered here:
- Camera locked at eye level, 1080p or 4K, steady light from the front, nothing bright behind.
- About 2 minutes of clean talking in one unbroken take suits most twins; the newest twin type asks for only about 15 seconds with the consent spoken in the same clip, so follow the screen. Guides differ, from 30 seconds to 10 minutes, so check the current screen. One wide and one tall if both are needed.
- **It copies your body.** Swaying, still hands and habits all come back in every video. Film the gestures you want and none you don't.
- Get clothes, room and light right on camera. Changing them afterwards tends to change the face and add faults.
- Eyes on the lens the whole time. Reading shows.
- Hands move at chest height or lower, never pointing at the lens. Microphone below the chin. Anything over the mouth breaks the lip-sync.
- Pause about a second between sentences with lips closed. Speak freely from bullet points, not from a page.
- Exposure, focus and white balance locked, stabilisation off, one steady frame rate, normal colour (not log). On a phone, stand back and use 2x.
- Talk to one person, a bit more alive than normal, because the avatar comes out calmer.
- Two seconds still with lips closed at the start and end.
- The person records and approves the consent clip themselves.

## Step by step
**1. Script.** Write for the ear, about 2.5 words a second. 20 words is about 8 seconds, 330 words about 2:10. Short sentences. Read it aloud.

**2. Voice.** Their own cloned voice (they record or upload the sample on ElevenLabs' page) or a library voice they pick. A cleaner sample gives a better clone: 1 to 2 minutes for an instant clone, 20 or more for a professional one, microphone a hand's width or two away, no echo, no music. Record it separately instead of reusing the avatar clip's sound. Quote the cost, generate a short sample, let them listen, then do the rest in sections by paragraph so one bad line can be redone alone. Starting point is the maker's own default: stability about 50, similarity about 75, style 0, speed 1, then adjust by ear. The newest models replace the stability slider with three modes (Creative, Natural, Robust); use Natural for a real voice. A longer sample is not better for an instant clone: past two or three minutes it can get worse. Each model has a limit on characters per request, so send by paragraph. If an accent comes out wrong, compare voice models on the same sentence. Some models take cues in square brackets such as `[whispers]`; test one line first and compare it with the script, since a cue can add words. Punctuation and contractions help it breathe, and real pauses are best added in the edit. Rushed? Shorten the script before slowing the voice. Energy in the voice becomes energy in the face, so fix a flat read here. Export clean, with no music. Fix names and numbers by spelling them as they sound.

Proofread names, offer facts and disclosures now. A mistake in the audio is baked into every later step. Then cut the dead air (`cleanup.md`) before paying for the face.

**3. Test 20 seconds.** Use the hardest part: fast words, a name, a gesture. Quote credits first. Upload files to HeyGen as assets, because it cannot read files on a computer.
   - Lip-sync: `precision` mode for a finished video, for a head that turns, or for a hand or microphone near the mouth; `speed` for drafts. The footage must be at least as long as the audio, with the mouth visible throughout. Set final loudness after, not before.
   - Avatar: pass the finished audio, not the script, so the voice stays the same. For a calm sales video ask for less motion ("calm, small open-hand gestures, steady head"). Set the shape on purpose, 16:9 or 9:16.
   - Leave HeyGen's burned-in captions off. Ours match the style.
   - Exact words needed: use the avatar or lip-sync route. Video Agent may rewrite.

**4. Check the face.** Look at the mouth up close at six moments, and at eyes, teeth, hands, the edges of the frame, and head movement. Compare with real footage. Cover a weak second with a picture instead of paying for a whole new render.

Test one change at a time with the same audio. The first faults to appear are teeth, lip corners and lip colour, then repeated gestures and flat words.

**5. Full video.** Quote it from the test: test credits ÷ test seconds × full seconds. Measured on one account in December 2026: lip-sync of 2:11 cost 21 credits, the top avatar engine for 2:11 cost 87. Treat those as examples; the test on their account is the real number. Send once. If it seems stuck, check its status, because sending again charges again.

**6. Edit.** Bring it into Step 7 of the skill and transcribe the finished video for word times. Never time captions from the script.

## Long-form without recording
- Split the script into chapters of 60 to 120 seconds, one job each. A failed chapter is then cheap.
- Same voice, look, light and framing for every chapter. Join them behind a full-screen picture so small jumps don't show.
- Show the face for the hook, the turns and the close. Use graphics, screen recordings and proof for the explaining. Nobody watches an avatar talk for ten minutes.
- HeyGen's studio tool can join avatar, image and clip scenes in one video. Useful for a simple version; use this studio when style matters.

## Short-form without recording
- One idea, 15 to 45 seconds. The hook is on screen as text in the first second.
- Make a batch: 5 hooks on one body. Generate the body once and only the hooks separately.
- 9:16, face in the upper middle, captions clear of the app buttons at the bottom and right.
- Long to short: choose moments that make sense alone, start on the strong sentence, and cut the wind-up.

## Other routes
- **Green-screen photo to talking clips** (Google Flow or Gemini, paid; full steps in `avatar-reels.md`): one sharp full-body photo on flat green starts every clip. 8 seconds and about 20 words each, never splitting a sentence. Make clip 1 alone and approve it, then change only the words. Lock face, outfit, light, colour and camera in the prompt. Build the whole edit first from the still photo with a temporary voice, so paid clips come last. Match every clip's colour to the photo, trim the edge by a pixel, keep the real floor shadow.
- **HeyGen Video Agent**, when wording may change: put the length in the prompt, a style paragraph (colours, art direction, how things move), the script scene by scene with times, and how each attachment is used. Scenes of 5 to 10 seconds. Review its plan before it builds.
- **Translate:** say how many people speak, since that affects quality most. Start from a version without burned-in captions and with the face visible. Expect some languages to run longer or shorter.
- **Tutorial with an avatar:** record screen and voice, cut the silence, make the avatar from that audio, lay it on the same timeline and mute the double track.
- **Soft output:** if the avatar clip comes back softer than the rest of the edit, upscale or sharpen that clip lightly (paid upscalers go through the money gate) before grading everything together.
- **More looks:** add looks to one approved avatar rather than making new ones.

## Rules
Only faces and voices the person owns or has permission for; the voice owner does the clone step on their own account. An avatar is never a customer: no fake testimonials. A cloned voice plus lip-sync is "a real person saying words they did not record", so the app's AI label goes on when it is posted, and an ad with an AI presenter carries a small visible note. Generated clips, pictures and music: `ai-video.md`.
