# VSL Video Editor

A whole edit team inside Claude. It watches your reference videos frame by frame, copies the editing style, and builds captions, cuts, graphics, music and sound. It can make the whole video without you filming, using ElevenLabs and HeyGen. It works with your other agents and remembers what you like.

## What it does
- Cuts dead silence, retakes and filler words without clipping a sentence
- Copies the editing styles you send, a whole batch at once, saves each by name, and mixes them
- Long-form VSLs, YouTube, courses, Reels, Shorts, TikToks, ads, podcast clips and faceless videos
- Captions, counters, charts, screenshots, music, sound effects and blurring of private details
- Videos without recording, with ElevenLabs and HeyGen
- A review page where you type notes on each scene
- A guided first-time setup, and a tip to switch to voice so you can talk through changes
- Sizes, safe areas and export settings for each app, plus a check for phone-footage faults
- Rules for ad claims, testimonials, AI labels and music, so a video is not rejected
- A guide to AI-generated video: which tool, prompts, order of work, cost
- A skill finder that looks for a new skill when a job needs one
- Works with other agents for research and a second opinion, and gets smarter after every round of feedback

## Install

**Claude app:** download [`vsl-video-editor.skill`](https://github.com/leeliquidity/leeliquidity-editor/raw/main/vsl-video-editor.skill) and upload it where you manage skills in Claude's settings.

**Claude Code:** run these one at a time.
```bash
claude plugin marketplace add leeliquidity/leeliquidity-editor
```
```bash
claude plugin install vsl-video-editor@leeliquidity-editor
```

Start a new chat and say **"edit my video"**. It walks you through the rest.

## What you need
- **Free:** Node.js, FFmpeg, Python and Git. The skill checks what is missing and gives you the command for your computer.
- **Optional, paid:** HeyGen and ElevenLabs, for videos without recording. It always shows the cost and waits for your yes.
- Rendering needs Claude Code. The normal chat can do the interview, plan and prompts.

## Good to know
- Around 165 companion skills can be downloaded from their original makers' pages. Each keeps its own licence.
- Graphics are drawn with Remotion, which bigger companies need a paid licence for.
- Lessons it saves stay on your computer, unless you put that folder in a synced one.
- Only use faces, voices and client results you have permission to use.

## Licence
MIT, see `LICENSE`. Use it, change it, share it. The companion skills and programs it helps you install belong to their makers and keep their own licences.
