# AI-made video: clips, pictures, music

Read this when a clip, picture or song will be generated instead of filmed. For an AI presenter and voice, read `heygen-elevenlabs.md`. Every generation here costs money, so the money gate applies: name the item and the cost, wait for a yes.

**How far to trust this.** Gathered in December 2026 from search summaries, not read on the makers' pages. This field changes monthly: versions, prices and limits below may already be wrong. Quote prices only from the person's own account, and run one cheap test before relying on any claim.

## 1. Which tool for which job

Use what the person already pays for. If they are choosing, this is a first guess to test:

| Tool | Good for | Notes |
|---|---|---|
| Google Veo | Realistic shots, speech that matches lips, premium cutaways | Short clips (4 to 8 seconds). Cheaper draft tiers exist. Files are reported to be deleted after about two days, so download at once |
| Kling | Several shots in one go, longer takes, value | Has a multi-shot mode |
| Seedance | Mixing many reference pictures and clips | Limits differ between hosts |
| Runway | Controlled motion, changing existing footage, copying a performance | App credits and developer credits are separate wallets |
| Luma | Footage that grades well | Free and lowest plans are personal use only |
| Midjourney video | Painterly, stylised motion from a Midjourney picture | No sound |
| Hailuo | Cheap physical action | |
| Wan | Free, on their own strong graphics card | Check which version is really open |
| Higgsfield | One login for many models, camera-move presets | Credits drain quickly |

- **Sora was shut down in 2026.** Tutorials built on it are out of date.
- **First-frame pictures:** make the frame as a still before paying for video. Picture models that handle readable text and logos: GPT Image, Nano Banana Pro. For a recurring person: Nano Banana Pro or FLUX with a reference picture. Test on their own character; rankings disagree.

## 2. The order of work

1. **Script, then a shot list.** One row per clip: what is seen, camera, length, words, sound.
2. **Lock the references:** the person or product, the place, one frame that sets the look.
3. **Storyboard as stills.** One still per row. Each approved still becomes that clip's first frame. Approve the whole board before any video.
4. **Cut the stills to the voice first.** The timing is settled while it is nearly free.
5. **Generate video last:** shortest length, lowest resolution, cheapest tier. One clip, approve, then the rest.
6. **Download immediately.** Save the prompt, the model, the seed and the cost beside each file.
7. **Redo only the chosen shots at full quality**, then upscale only those.
8. **Match, grade, grain, sound, captions** in this studio. Label on upload (`honesty.md`).

## 3. Writing the prompt

Plain sentences in this order beat clever formats:

```
Shot: [size, angle, one camera move]. Subject: [who, clothes, age].
Action: [one thing, start to end]. Place and light: [where, time of day, light direction].
Style: [film look, colour]. Sound: [room sound, effects].
[Name] says: "[about 20 words at most for 8 seconds]". Avoid: [list].
```

- One camera move per shot, named in film words: dolly, tracking, crane, aerial, slow pan, point of view.
- Sound gets its own sentence. Spoken lines go in quotes with the speaker named.
- Quoted speech often makes the model burn in subtitles. Plan to regenerate, crop, or generate silent and add the voice in the edit.
- Where there is a separate "avoid" field, list things as nouns ("subtitles, text, watermark"), not "no" sentences.
- **JSON prompts are not magic.** No maker documents one. What helps is the structure, which the lines above already give.
- Picture-to-video: let the picture carry the look and the words carry the motion.
- **Never ask the model to write on-screen words.** Letters come out garbled. Add text in the edit.

## 4. Keeping one person or product the same

- Make a character sheet first: front, three-quarter and full body in the exact outfit. Make about four, pick one, never change it mid-project.
- Use that same picture as the reference for every related shot.
- Repeat one fixed description of the outfit, word for word, in every prompt.
- **Chaining "last frame of clip 1 becomes first frame of clip 2" drifts.** Faces and colours slide a little each hop. Keep chains to two or three, or start every clip from a fresh still made from the same sheet, and hide joins with a cut to another angle.
- For a real person's face, use the avatar or lip-sync route with their consent. Generating a real person from photos in a general model is the route most likely to be blocked and to break the rules.

## 5. Fixing faults

- **Name it first.** Brightness or texture pulsing on a steady subject is flicker. A hand, face or product changing shape is morphing.
- Ask for less: one simple action, a short shot, a clean reference.
- Hands: frame them out or keep them slow.
- Morphing across the whole shot cannot be repaired. Regenerate. A small local glitch can be cropped, covered or cut around.
- Do not upscale a flickering clip; it sharpens the flicker.

## 6. Making it sit next to real footage

- AI clips are too clean and too sharp. Add a slight blur and moving grain until the AI clip and the real clip look equally noisy paused side by side. Same grain on both.
- Match each AI clip to a real reference shot, then apply the project look to everything.
- Bring every generated clip to the project's frame rate before editing.
- Grain is a last matching step on an approved cut, never a rescue for a weak one.
- Order: upscale, then colour, then grain.

## 7. AI cutaways under a talking head

- Their own footage and screenshots first, drawn graphics second, AI third.
- A few seconds each, three to five a minute at most. Trust comes from seeing the person.
- Use AI for ideas and moods. A realistic "my office" or "my customer" that never existed needs a label and can mislead.

## 8. Keeping the cost down

- Still first. Fix the composition, face and clothes on a picture that costs cents, not a clip that costs dollars.
- Shortest clip that covers the cut. A cutaway is on screen two or three seconds.
- Draft tier first; it can be many times cheaper per try.
- Quote two or three tries per kept shot, not one.
- Know which wallet is being spent.
- Send once. If a job looks stuck, check its status; sending again charges again.

## 9. Often taught, and why not

| Tutorials say | The problem | Do instead |
|---|---|---|
| Make customer testimonials with AI actors | Fake testimonials, banned and fined | AI presenter explains; real customers give real words |
| Remove the watermark or hidden data so it is not flagged | Deception; breaks the tools' terms; grants no licence | Keep the marks; label honestly |
| Use the free plan and crop the mark | Free plans are mostly non-commercial | Paid plan before commercial use |
| Clone a famous voice or face | Likeness and voice laws; tools forbid it | Their own face and voice, or a stock avatar |
| "In the style of" a named studio or artist | Copyright suits in progress | Describe light, lens, colour, era |
| JSON prompts double the quality | No evidence | Labelled plain sentences |
| Chain frames for a two-minute shot | Drift builds each hop | Fresh still per shot; cut between angles |
| Generate at 4K, 8 seconds straight away | Dearest way to learn the shot is wrong | Still, cheap draft, then final |
| Have the AI write the on-screen text | Garbled letters | Add text in the edit |
| Upscale to fix flicker | Sharper flicker | Regenerate, then upscale |
| No need to label, nobody can tell | Platforms detect it; penalties for hiding | Label realistic AI every time |
