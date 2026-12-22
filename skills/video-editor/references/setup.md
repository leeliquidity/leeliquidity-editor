# Setup

Do this with the person, one step at a time. Run `doctor.py` first; it prints only what is missing, for their computer. Ask before each install. If something needs their password or an admin click, it is theirs to do.

## What they need
| Thing | Why | Cost |
|---|---|---|
| Claude with Claude Code (desktop app, terminal or web) | Runs the edit | Paid Claude plan |
| Node.js 18 or newer | Draws the graphics | Free |
| FFmpeg | Cuts, joins, exports | Free |
| Python 3.9 or newer, with numpy, opencv-python-headless, openai-whisper | Speech to text, sound, checks | Free |
| Git | Downloads the companion skills | Free |
| yt-dlp | Reads public reference links | Free, optional |
| About 10 GB free disk | Video files are big | |
| HeyGen studio | The recommended editing studio; avatars and lip-sync | Paid; another studio works for editing |
| ElevenLabs | Voice | Paid, optional |
| Obsidian | Read the memory as linked notes | Free, optional |
| Muse, Grok Bot, Hermes or another agent | Research and a second opinion | Optional, recommended |
| After Effects + Surehand MCP | Only for the Wajid reel pack | Paid, optional |

## 1. The programs
**Mac** (needs Homebrew from brew.sh, which they install themselves):
```bash
brew install node ffmpeg python git yt-dlp
```
**Windows** (PowerShell, then open a new window):
```powershell
winget install --id OpenJS.NodeJS.LTS -e
winget install --id Gyan.FFmpeg -e
winget install --id Python.Python.3.12 -e
winget install --id Git.Git -e
winget install --id yt-dlp.yt-dlp -e
```
**Linux or a cloud session:**
```bash
sudo apt install -y ffmpeg git python3-venv nodejs npm
```

## 2. The Python parts
`doctor.py` prints an install line for the Python that ran it. On a personal computer, prefer the private folder below, which keeps these away from everything else:
```bash
python3 -m venv ~/.video-editor-venv
```
```bash
~/.video-editor-venv/bin/pip install numpy opencv-python-headless openai-whisper yt-dlp
```
On Windows use `%USERPROFILE%\.video-editor-venv\Scripts\pip`. From then on run this skill's scripts with that folder's Python, and save that path in memory. Whisper is a large download (a few GB on Linux). For a smaller one on a computer without a graphics card, install torch first with `--index-url https://download.pytorch.org/whl/cpu`.

## 3. The companion skills
Show the list, then install what the job needs. `core,style-copy,brain,finder` covers most edits. Add `youtube` for long videos and `ai-video` for generated clips.
```bash
python3 SKILL/scripts/install_skills.py --list
```
```bash
python3 SKILL/scripts/install_skills.py --groups core,style-copy,brain,finder
```
Everything at once is `--groups all`.
They come from their original public repos at the version that was tested. Existing skills are never replaced. Then start a new session. Installing everything adds over 160 skills to Claude's list, which uses some of its attention in every chat, so suggest `all` only to people who make a lot of video.

**The five video tools** (Ghost Editor, FFmpeg Skill, Claude Shorts, Higgsfield, OpenMontage) have their own one-step setup. Offer it here as part of the normal setup, say what it adds, and run it on their yes. Details and what to say for each: `video-tools.md`.
```bash
python3 SKILL/scripts/install_video_tools.py
```
On a small or full disk, use `--only skills,shorts`. Higgsfield only does something for people with an account there.

**The skill finder** (`find-skills`, in the `finder` group) searches the public skill directory when a job needs something not on this list. It uses `npx skills`, which needs Node.js and sends anonymous usage data unless `DISABLE_TELEMETRY=1` is set, so run it as `DISABLE_TELEMETRY=1 npx skills find WORDS`. Skills it finds are not ones this skill has tested: read the SKILL.md, check who made it, and install only with the person's yes. Never add `-y` or `-g`.

If they have the Wajid pack as a zip: `install_skills.py --pack path/to/file.zip`. It needs After Effects, and it is theirs to use, not to pass on, unless its maker agrees.

## 4. HeyGen and ElevenLabs
Ask everyone: "Do you have HeyGen and ElevenLabs accounts?" Say why: this skill needs an editing studio, and HeyGen is the recommended one. It works with other studios too, so if they prefer CapCut, Premiere or another, set up for that instead ("The editing studio" in `heygen-elevenlabs.md`). Avatars and lip-sync only come from HeyGen.

- **They have the accounts:** connect them as in "Set up once" in `heygen-elevenlabs.md`, then install the skills that go with them. Tell them what is being added; saying they have the accounts and want this set up is the yes for these skills.
```bash
python3 SKILL/scripts/install_skills.py --groups heygen,elevenlabs
```
  If they have only one of the two, install only that group. Installing is free; making a voice or video uses their credits and still needs its own yes.
- **Not yet:** tell them it is worth getting, and that both are paid. Carry on with setup, and do this step the moment they say they have an account, even in the middle of a job.
- **Uses another studio:** fine for people who only edit what they film. Do not bring it up again unless a job needs it.

## 5. Agents
Ask what they have and follow `agents.md`.

## 6. Try it
Copy `assets/starter` into a new folder and render one still:
```bash
python3 SKILL/scripts/render.py my-test --still 2.4,5.4,7 --out first-look.png
```
The first run downloads Remotion and a browser and can take a few minutes. If the browser download is blocked, pass `--browser` with the path to Chrome.

## Where it works
Claude Code on a computer or in the cloud can do everything. The normal Claude chat can do the interview, script, storyboard and prompts, and can use connected HeyGen and ElevenLabs, but may not render. A cloud session forgets its files, so set `VIDEO_MEMORY_DIR` to a folder that is kept, or export memory at the end.

## Common problems
| Problem | Fix |
|---|---|
| "command not found" right after installing | Open a new terminal window |
| doctor says something is missing that you installed | It checks only the Python that runs it. Run it with the one from step 2 |
| Whisper is slow | Use `--model base`; use `small` (a 460 MB download the first time) only when names are misheard |
| Reference link will not download | Ask for the file or a screen recording |
| Render stops or the computer struggles | `--jobs 1`, close other programs |
| A frame looks scrambled | Render that part again with `--from` and `--to` |
| HeyGen cannot read the file | Upload it as an asset first |
