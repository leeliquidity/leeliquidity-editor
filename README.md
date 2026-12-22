# Video Editor

A whole edit team inside Claude. It watches your reference videos frame by frame, copies the editing style, and builds captions, cuts, graphics, music and sound. It can make the whole video without you filming, using ElevenLabs and HeyGen. It works with your other agents and remembers what you like.

## What it does
- Cuts dead silence, retakes and filler words without clipping a sentence
- Copies the editing styles you send, a whole batch at once, saves each by name, and mixes them
- Long-form VSLs, YouTube, courses, Reels, Shorts, TikToks, ads, podcast clips and faceless videos
- Captions, counters, charts, screenshots, music, sound effects and blurring of private details
- Avatar reels from one green-screen photo: script table, clip prompt, green removal that keeps the real shadow, giant keywords, sounds and checks
- **Recreate any video style** (`recreate-video`): send up to 5 links and your own story. It studies every frame, writes the shot list, then rebuilds one shot at a time and compares it side by side with the original
- **Helps you prompt** (`prompt-help`): "Is this what you mean? Here's how I'd prompt it", then only the details that are missing
- Nine ready-made styles, including an explainer look, a numbers look with charts, meters and sliders, and Modern Vox: a paper board with cut-outs and charts above the speaker
- Videos without recording, with ElevenLabs and HeyGen
- A review page where you type notes on each scene
- A guided first-time setup, and a tip to switch to voice so you can talk through changes
- Asks which platform each video is for and sets the safeguards: size, safe areas, length, music and export settings, plus a check for phone-footage faults
- A guide to AI-generated video: which tool, prompts, order of work, cost
- Knows when to reach for Ghost Editor, FFmpeg Skill, Claude Shorts, OpenMontage and Higgsfield, and sets up all five in one step
- A skill finder that looks for a new skill when a job needs one
- Works with other agents for research and a second opinion, and gets smarter after every round of feedback

## Install

**Claude app:** download [`video-editor.skill`](https://github.com/leeliquidity/leeliquidity-editor/raw/main/video-editor.skill) and upload it where you manage skills in Claude's settings.

To recreate video styles too, do the same with [`recreate-video.skill`](https://github.com/leeliquidity/leeliquidity-editor/raw/main/recreate-video.skill). The Claude Code install below includes both.

**Claude Code:** run these one at a time.
```bash
claude plugin marketplace add leeliquidity/leeliquidity-editor
```
```bash
claude plugin install video-editor@leeliquidity-editor
```

Start a new chat and say **"edit my video"**. It walks you through the rest. Not sure what to say? Try **"help me prompt this"** with your rough idea and it says back what you mean, writes the prompt, and asks only for what is missing. For a style: **"Recreate this style: [links]. My story is [story]. The object is [object]."**

## What you need
- **Free:** Node.js, FFmpeg, Python and Git. The skill checks what is missing and gives you the command for your computer.
- **An editing studio: HeyGen is recommended**, plus ElevenLabs for the voice. It works with other studios too (CapCut, Premiere, DaVinci Resolve, Final Cut, Descript, After Effects) and has a free one built in. Avatars and lip-sync need HeyGen. HeyGen and ElevenLabs are paid, on your own accounts. Once you have them, the skill adds their companion skills for you, and it always shows the cost and waits for your yes before using credits.
- Rendering needs Claude Code. The normal chat can do the interview, plan and prompts.

## Good to know
- Around 180 companion skills can be downloaded from their original makers' pages. Each keeps its own licence.
- Graphics are drawn with Remotion, which bigger companies need a paid licence for.
- Lessons it saves stay on your computer, unless you put that folder in a synced one.
- Only use faces, voices and client results you have permission to use.

## Licence
MIT, see `LICENSE`. Use it, change it, share it. The companion skills and programs it helps you install belong to their makers and keep their own licences.
