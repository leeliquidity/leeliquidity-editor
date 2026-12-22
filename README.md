# VSL Video Editor

A whole edit team inside Claude. It watches your reference videos frame by frame, copies the editing style, and builds captions, cuts, graphics, music and sound. It can make the whole video without you filming, using ElevenLabs and HeyGen. It works with your other agents and remembers what you like.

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
- Around 140 companion skills can be downloaded from their original makers' pages. Each keeps its own licence.
- Graphics are drawn with Remotion, which bigger companies need a paid licence for.
- Lessons it saves stay on your computer, unless you put that folder in a synced one.
- Only use faces, voices and client results you have permission to use.
