# Working with agents

Agents are recommended, not required. The gain is that research, style study and checking happen while the edit moves forward, and the checker is not in love with the edit. Use them for work that can run on its own. A caption fix does not need a team.

## Ask what they have
"Do you have Muse, Grok Bot, Hermes or another agent? If yes, what is it already connected to?"

| Agent | Good job for it | Notes |
|---|---|---|
| Claude Code | Runs this skill, edits, renders, starts its own helpers | The main editor. Needs a computer or cloud session with files |
| Muse | Audience research, prompts, reading reference pages | Two forms: the terminal version reportedly finds skills in `~/.claude/skills`; the cloud app cannot see files on the person's computer |
| Grok Bot | What people say on X, trends, daily research routine | Paste the task prompt, or add skills from inside Grok Bot. Guides online disagree about skill folders, so check its own help page |
| Hermes | Long-running research and repeat jobs | Reported to use the same SKILL.md format, in `~/.hermes/skills` |
| Codex, OpenClaw, others | A second pair of eyes, scripts, HeyGen jobs | OpenClaw has a HeyGen plugin, see `resources.md` |

Setup details for other agents change often. Read that agent's current help before giving someone steps, and say when you could not confirm one. Pass work between agents as files or pasted text. Never ask for another agent's password or key.

## Handing work over
A helper cannot see this chat. Give it the goal, the brief, exact files or links, what is already ruled out, what to return and how long. Ask for sources. Treat its answer as a draft: open the key source yourself before anything goes in a video.

Money, posting, messages and deleting stay with the person. No helper may spend credits.

## Ready prompts
**Audience researcher**
> Research [audience] who want [result]. Find how they describe the problem in their own words: 15 short quotes with links, the 5 biggest doubts, what they already tried, and words they use that marketers don't. Public pages only, no logins. Mark anything you could not verify. One page, no advice.

**Style scout**
> Study this video: [link or file]. Run watch.py on it (2 frames a second), open every sheet, then every frame around the first 10 cuts. Fill in this style card: [paste the card from copy-a-style.md]. Give a time for every claim. Say what you could not see or hear. Do not describe the topic, only the editing.

**Hook writer**
> Here is the script and the audience notes: [paste]. Write 10 first lines of 12 words or fewer using only facts from the script. For each: the picture on the first frame and why someone stops. No new claims, prices or numbers.

**Prompt writer (HeyGen, image or video tools)**
> Turn this scene into one prompt: [scene row]. Include subject, setting, framing, light, movement, length, shape, and what must not appear. Keep the exact spoken words unchanged. Match this style card: [paste].

**Asset scout**
> For each line in this script list the one picture that explains it fastest, whether the person already has it, and the exact shot to ask for: what, moment, seconds on screen, shape. No stock footage.

**Cold checker**
> You are seeing this video for the first time: [file]. Brief: [paste]. Go through this checklist: [paste checks.md]. List problems by time, worst first, with what you saw. If something is fine, don't mention it.

## In Claude Code
Start independent helpers in one message so they run together. Useful companions if installed: `grilling`, `research`, `handoff`, `dispatching-parallel-agents`, `last30days`, and the agents Short-Video Editing Coach, Video Optimization Specialist and Instagram Curator.
