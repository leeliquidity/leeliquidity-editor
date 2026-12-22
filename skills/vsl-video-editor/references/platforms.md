# Where it will run: sizes, safe areas, export, posting

Read this at the storyboard step and again before delivery.

**How far to trust the numbers.** They were gathered in December 2026 from search summaries of the platforms' pages and of guides that quote them. Most could not be opened and confirmed on the official page, and platforms change them often. Use them as defaults. Before a paid campaign, or when a number decides something, open the platform's own page or its upload screen and check.

## Contents
0. Safeguards by platform
1. Safe areas for text
2. One master file
3. Per app: Reels, TikTok, Shorts
4. YouTube long videos
5. Paid ads
6. Sales page players, web pages, email
7. Podcasts
8. Music that is allowed
9. What to hand over with the video
10. Numbers to read after posting

## 0. Safeguards by platform

Ask which platform before every video, then switch on its row. "Check" is run on the finished file. Tell the person in a line or two what you set.

| Platform | Shape and words | Length | Music | Check |
|---|---|---|---|---|
| Instagram, Facebook Reels | 9:16, words clear of the top 15%, bottom 35%, 6% each side | up to 3 min to reach strangers | business account: no chart songs | `probe.py FILE --for reels` |
| TikTok | 9:16, words inside the shared box in section 1 | no stated cap; keep to the idea | business account: its commercial library only | `probe.py FILE --for tiktok` |
| YouTube Shorts | 9:16, words inside the shared box | up to 3 min | over 1 min: nothing with a copyright claim | `probe.py FILE --for shorts` |
| YouTube long | 16:9, words in the middle 90% | as long as it is useful; last 5 to 20 s clean | nothing with a copyright claim | `probe.py FILE --for youtube` |
| Sales page | usually 16:9, nothing vital under the centre play button | whole script | licensed or built-in | opening makes sense on mute |
| Email | still or short silent GIF that links out | 3 to 5 s | none | opens in a browser |

**Every platform:** no watermark from another app; text easy to read on the brightest frame; nothing flashing more than three times a second; the AI label switched on when a realistic avatar, cloned voice or generated scene is used.

**Paid ads, on top of that.** These are common reasons an ad is refused. If one applies, say so and offer a rewrite; the person decides.
- **Meta:** lines that point at the viewer's own health, money trouble, age or similar ("are you broke?"). Talk about the product instead.
- **Meta and TikTok:** body before-and-after pictures, and promised results in a set time.
- **Google and YouTube:** guaranteed earnings, or a public figure endorsing something through AI.
- **Any:** a big customer result needs proof on file, and a paid or gifted speaker is said to be one.
- An ad with a legal line: keep the bottom 40% clear.

## 1. Safe areas for text (9:16)

The apps cover the top, the bottom and the right side with their own buttons and text. Faces and footage can fill the whole frame. Words, logos and anything that must be read stay inside the box.

| App | Keep clear (on 1080x1920) |
|---|---|
| Instagram and Facebook Reels | top 14 to 15% (about 270 to 288 px), bottom 35% (about 670 px), 6% each side (about 65 px) |
| YouTube Shorts | top 10 to 15%, bottom 25 to 35%, right about 10 to 18% |
| TikTok | no fixed figures; it depends on the length of the post text. TikTok offers overlay files to download |

**One box that clears all three:** x 65 to 888, y 288 to 1248. It sits a little left of centre because of the button column on the right. This box is arithmetic from the figures above, not something a platform publishes.

- Captions at 50 to 65% of the height are inside the box. Captions in the bottom third are not.
- A long post text makes the app's overlay taller. If the post text will be long, lift captions another 5%.
- An ad that carries a disclosure or legal line (a results claim usually needs one): keep the bottom 40% clear.
- Check it: draw the box on a still (`render.py --still`), and for an ad use the overlay the ads manager shows at upload.
- 16:9: keep text inside the middle 90% (about 96 px from the sides and 54 px from top and bottom on 1920x1080).

## 2. One master file

Make one high-quality master and make every other copy from it, never a copy of a copy.

- MP4, H.264, 8-bit, 4:2:0, standard colour (SDR, Rec.709), not interlaced, a steady frame rate equal to the footage, AAC sound at 48 kHz, index at the front (`+faststart`). `render.py` already produces this.
- Stay in one frame-rate family (24/30/60). Never convert 24 to 30 or 30 to 60 just to match a spec; it stutters and gains nothing.
- Never upscale 1080 to 4K hoping for quality.
- `scripts/probe.py FILE` checks a clip or a finished file for the things that go wrong: HDR phone colour, a wobbling frame rate, too high a bitrate, too large a file, odd sound rate. Run it on every clip coming in and on the final file going out.
- Phone footage filmed in HDR looks grey or blown out after upload. `probe.py FILE --fix` converts it to standard colour and a steady frame rate. For next time: iPhone Settings > Camera > Record Video > HDR Video off.

## 3. Per app

| | Instagram Reels | TikTok | YouTube Shorts |
|---|---|---|---|
| Frame | 1080x1920 | 1080x1920 | 1080x1920 (square also counts) |
| Shown to strangers up to | 3 minutes | no stated cap | 3 minutes |
| Post text | about 2,200 characters | about 2,200 | title 100, description about 5,000 |
| Hashtags | 5 at most | no stated cap | 3 show above the title |

- **Length is not the lever.** Studies disagree about the best length. Make it as long as the idea needs. 15 to 60 seconds is a safe default for one idea; longer is allowed when the story needs it.
- **Instagram upload limits by its developer pages:** at most 1920 px wide, video at most 25 Mbps, 3 seconds to 15 minutes, 300 MB. A grainy render can exceed 25 Mbps; `probe.py` warns. Keeping a short under 250 MB avoids every limit found.
- **Instagram quality switch:** Settings > Media quality > Upload at highest quality. Tell the person once. Sending the file through a chat app first softens it.
- **Covers.** Reels: make 1080x1920, but the profile grid shows only the middle 1080x1440, so the face and headline go in that band. Shorts: custom covers were rolling out in late 2026; check their Studio before promising one.
- **Watermarks and reposts.** A visible watermark from another app gets a video shown to fewer people on Instagram and TikTok. Export a clean file and upload that to each app; never download from one app and upload to another. Accounts that mostly repost other people's work stop being recommended.
- **Someone else's clip.** Use the app's own stitch, duet or remix so the credit is recorded. A downloaded clip edited in is a repost unless the edit adds real commentary, and it needs their permission.
- **Words are searchable.** Say the key phrase early, show it as text, and put it in the first line of the post text. Instagram posts from professional accounts are indexed by Google.
- **Shorts cut from a long video:** in Studio set "Related video" on each Short to the full video. Links typed into a Short's description are not clickable.
- **Free hook tests on Instagram:** Trial Reels show a Reel to non-followers only and keep it off the grid (reported to need 1,000 followers). Post each hook as a trial, compare after a day, share the winner to everyone.
- **Being paid for views.** TikTok's rewards scheme is reported to count only original videos longer than a minute. YouTube does not pay for mass-produced look-alike videos, so vary the format on faceless channels.

## 4. YouTube long videos

- **Upload:** 1080p at about 8 Mbps (12 at 50 or 60 fps); 4K at 35 to 45 Mbps. Sending more is fine.
- **Loudness:** -14 is a working convention, not a published rule. YouTube turns loud videos down and leaves quiet ones quiet, so too quiet is the worse mistake.
- **Chapters:** the first is `00:00`, at least three, each at least 10 seconds, written in the description. Name each by what the viewer gets.
- **End screen:** the last 5 to 20 seconds, up to four buttons. Leave that stretch clean, with nothing important where buttons land. Cut straight from the last useful line to it; "that's it for today" makes people leave.
- **Cards:** up to five.
- **Cover:** 1280x720, under 2 MB. Studio can test up to three titles and covers against each other and picks by watch time, so hand over three clearly different ones.
- **Title:** 100 characters allowed; put the promise in the first 60.
- **Ad breaks:** on videos of 8 minutes or more. Leave clean breath points between sections and note their times.
- **Other languages:** YouTube's own automatic dubbing is free for eligible channels. Offer it first, reviewed by someone who speaks the language. Use the paid voice and lip-sync route when they need their own voice, moving lips, or a file for other platforms. Translate the title and description too.
- **Fixing after upload:** Studio can trim and blur without a new link. A saved edit cannot be undone, so keep the original.

## 5. Paid ads

- Ask which placement: Reels and Stories (tall) or feed (4:5), or both.
- **Meta:** Reels and Stories 9:16 (1440x2560 recommended, 1080x1920 accepted); feed 4:5. Export both shapes from one edit instead of letting Meta crop. Feed ads work best at 15 seconds or less.
- **TikTok:** 9:16, up to 500 MB. Use TikTok's overlay file for the safe area.
- **YouTube:** skippable ads can be skipped at 5 seconds; bumpers are 6 seconds. For a paid YouTube ad, say and show the brand in the first 5 seconds (product in hand, spoken name), then again. Still no logo animation as the opener.
- **Sound off first:** the hook must read with no sound in the first 3 seconds.
- **Cut ads in parts:** hooks, bodies and endings as separate files named like `H1_B1_E1`, so winners can be recombined.
- **Variants must really differ.** Five ads that differ by one caption word are treated as one ad. Change the person, the setting, the format or the angle.
- **Hook rate** = 3-second views divided by times shown. Compare hooks only at the same total length. A good hook rate with poor sales means the body or the offer is the problem.
- **A tired ad:** clicks falling week on week while cost per result climbs. Try a new hook on the same body first.

## 6. Sales page players, web pages, email

- **Ask which player hosts a sales video.** Many autoplay muted with a "click to unmute" overlay, then restart from the beginning with sound. So the opening must make sense silent (moving, captioned), will be seen twice, and nothing important sits under the centre overlay.
- Players can hide the progress bar. Cut filler like "as you'll see in a minute", and make a clear moment where the button appears. Ask for that timestamp.
- **Hand over with a sales video:** the master, a small web copy, the caption file, a poster image with a play button (1280x720), and a short unmute line tied to the hook.
- **A loop on a web page** is a silent MP4 (and WebM), not a GIF: far smaller. It must start muted, and on phones needs `playsinline`. Remove the sound track, cap at 720p, end on the first frame so it joins, and supply a poster image.
- **Email does not play video.** Send a still with a play button, or a short silent GIF of the best 3 to 5 seconds, linked to the page.

## 7. Podcasts

- The video for YouTube finishes at -14. The audio-only file for podcast apps finishes at -16 (a mono file about -19), peaks at or under -1.
- A YouTube podcast is a playlist set as a podcast, with a square 1280x1280 cover and full episodes only.
- Hand over: full video, audio file, square cover, chapter list, 3 to 5 clips, caption file, show notes.

## 8. Music that is allowed

- **Business accounts cannot use chart songs.** TikTok business accounts are limited to its Commercial Music Library; Instagram points businesses to Meta's Sound Collection. A promotional post from a personal account is treated the same way.
- A song added inside one app is not in the exported file and is not licensed on the others. For one edit on several apps, use the built-in music from `mix.py` or a track they hold a licence for, mixed into the file.
- **YouTube Shorts over one minute** with a music copyright claim are blocked. Use music with no claim.
- **AI music:** Suno gives commercial rights only on a paid plan and only for counted downloads; its free plan is personal use. Udio downloads were switched off. ElevenLabs Music free plan is non-commercial. Check the current terms with the person before a business uses any of them.

## 9. What to hand over with the video

- The video, in each shape asked for.
- The caption file (`transcribe.py --srt`). Upload it to YouTube; on TikTok and Instagram correct the automatic captions.
- Post text per app: a plain first line with the words people search, 3 to 5 specific hashtags on Instagram, a YouTube title and description.
- A cover per app.
- The label answers: AI label on or off, paid partnership on or off.
- For YouTube: chapters, end screen plan, three covers and titles, related video for each Short.

## 10. Numbers to read after posting

No app publishes what "good" is. Compare each video with the person's own last ten. A week after delivery, ask for a screenshot of the retention graph, read it with this table, and save the lesson with `memory.py learn`. Change one thing in the next edit.

| What they see | What it means | Change in the next edit |
|---|---|---|
| Most people leave in the first 3 seconds (Instagram skip rate, Shorts "swiped away") | The first frame and first line did not earn the stay | Open on the payoff picture; cut the greeting |
| The graph slopes down gently | Normal; every video does | Nothing; only steepness matters |
| A sharp dip at one moment | People left or skipped there | Watch the 10 seconds before it; cut or cover what is there |
| A bump or spike | People rewatched: a great moment, or an unclear one | Look before copying it; it is also the first place to find a short |
| A flat stretch | People watched straight through | Do more of what was on screen there |
| A drop at the very end | They heard a sign-off | Cut from the last useful line straight to the end |
| The same cliff in several videos | A repeated segment causes it | Move or shorten that segment |
| Few shares or sends | Nothing was worth passing on | Make one line or frame worth sending: a clear tip, a number, a joke |
| Watched to the end is low but the start is good | The payoff comes too late or the end drags | Move the payoff earlier; cut the outro |
| On YouTube the "Intro" figure (still watching at 30 seconds) is low | The opening is slow | Start on the result or the action |
