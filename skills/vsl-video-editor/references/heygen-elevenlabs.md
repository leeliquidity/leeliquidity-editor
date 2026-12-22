# Make videos without recording: ElevenLabs + HeyGen

ElevenLabs makes the voice. HeyGen makes the face. This studio does the edit. The raw avatar video is never the finished video: captions, pictures, pacing and music are what make it feel real.

## Set up once
1. The person makes their own HeyGen and ElevenLabs accounts. Both are paid for serious use and prices change, so check the current plan pages with them. Never enter their password or card.
2. Connect both to Claude: claude.ai, Settings, Connectors, add **HeyGen** and **ElevenLabs**, sign in. In Claude Code, connectors from the same account usually appear too. Start a new session afterwards.
3. Check that you can see the tools by asking each for the account or credit balance. That is free.
4. Without connectors they can use both websites by hand. Give them the exact file and settings, and they bring back the result.
5. Companion skills: `heygen-avatar`, `heygen-video`, `heygen-translate`, and the `elevenlabs` group.

Keys belong in the connector or the app's own sign-in. Never in chat, a file or memory.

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
- 1 to 2 minutes a take, a few takes, once wide and once tall.
- Eyes on the lens the whole time. Reading shows.
- Microphone and hands below the chin. Anything over the mouth breaks the lip-sync.
- Talk to one person, a bit more alive than normal, because the avatar comes out calmer.
- Two seconds still with lips closed at the start and end.
- The person records and approves the consent clip themselves.

## Step by step
**1. Script.** Write for the ear, about 2.5 words a second. 20 words is about 8 seconds, 330 words about 2:10. Short sentences. Read it aloud.

**2. Voice.** Their own cloned voice (they record or upload the sample on ElevenLabs' page) or a library voice they pick. A cleaner sample gives a better clone. Quote the cost, generate a short sample, let them listen, then do the rest in sections by paragraph so one bad line can be redone alone. Starting point: stability about 0.45, similarity about 0.8, style low, speed close to 1. Newer models use fewer of these, so check which apply. Energy in the voice becomes energy in the face, so fix a flat read here. Export clean, with no music. Fix names and numbers by spelling them as they sound.

**3. Test 20 seconds.** Use the hardest part: fast words, a name, a gesture. Quote credits first. Upload files to HeyGen as assets, because it cannot read files on a computer.
   - Lip-sync: `precision` mode for a finished video, `speed` for drafts.
   - Avatar: pass the finished audio, not the script, so the voice stays the same. For a calm sales video ask for less motion ("calm, small open-hand gestures, steady head"). Set the shape on purpose, 16:9 or 9:16.
   - Leave HeyGen's burned-in captions off. Ours match the style.
   - Exact words needed: use the avatar or lip-sync route. Video Agent may rewrite.

**4. Check the face.** Look at the mouth up close at six moments, and at eyes, teeth, hands, the edges of the frame, and head movement. Compare with real footage. Cover a weak second with a picture instead of paying for a whole new render.

**5. Full video.** Quote it from the test: test credits ÷ test seconds × full seconds. Measured on one account in December 2026: lip-sync of 2:11 cost 21 credits, the top avatar engine for 2:11 cost 87. Treat those as examples; the test on their account is the real number. Send once. If it seems stuck, check its status, because sending again charges again.

**6. Edit.** Bring it into Step 6 of the skill and transcribe the finished video for word times. Never time captions from the script.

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

## Rules
Only faces and voices the person owns or has permission for. No fake customers or testimonials. Some platforms ask for a label on AI-made people, and ads and health or money claims have extra rules, so check the platform before posting.
