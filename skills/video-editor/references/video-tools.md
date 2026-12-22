# Five video tools: which one, how to set it up, what to say

Read this when a job fits one of the five below, or when someone asks for "the five Claude video-editing skills". Three install like any other companion skill, one is a paid connector, one is a separate program.

| Tool | Use it when | Say this | Cost | Licence |
|---|---|---|---|---|
| Ghost Editor (`ghost-editor`) | One talking take needs to become a tight vertical reel | "Cut the silences and false starts from this talking-head clip, add word-by-word captions, and export it as a 9:16 Reel." | Free | MIT |
| FFmpeg Skill (`ffmpeg-skill`) | A known job on a file: cut, captions from an SRT, reframe, loudness, export, delivery check | "Normalize this video's loudness to -14 LUFS, burn in captions from this SRT, and export a 9:16 version." | Free | MIT |
| Higgsfield Editorial Motion Graphics | A faceless, narrated piece in a mixed-media editorial look | "Use the Editorial Motion Graphics skill to turn this video into an editorial motion-graphics clip with animated text, cutouts, and b-roll." | **Credits** | Skills and command line tool MIT; the service is paid |
| Claude Shorts (`shorts`) | One long video needs its best moments cut into Shorts | "Find the best 30-45 second moments in this long video and cut them into vertical Shorts with animated captions." | Free | MIT |
| OpenMontage | A whole animated explainer from a topic, run as its own project | "Make a 30-second animated explainer about why short-form video works, with voiceover and captions." | Free parts, plus paid providers it can use | AGPL-3.0 |

The three gates in `SKILL.md` still apply to all of them: cost first, storyboard and short test before a full render, consent for faces and voices. This skill's own cut, captions and checks stay the default; reach for these when they do the job better.

## Set up all five in one go
```bash
python3 SKILL/scripts/install_video_tools.py
```
Run it with `--check` first to see what is missing. Before the full run, tell the person what it adds: the skills, a private Python folder for Claude Shorts, the Higgsfield command line tool, and OpenMontage in `~/video-tools/OpenMontage` (about 1.1 GB). It takes a few minutes, needs no keys and spends nothing. `--only skills,shorts` does part of it. It never replaces what is there, so it is safe to run again after a problem. OpenMontage needs `make`, which most Windows computers do not have; there, skip it. The sections below are for doing it by hand or fixing a problem.

## Install the free three
```bash
python3 SKILL/scripts/install_skills.py --names ghost-editor,ffmpeg-skill,shorts
```
Copies each at the commit recorded in `scripts/skills.json`, never runs its installer, and never replaces a copy that is already there. Then start a new session.

### Ghost Editor
- Install the whole repo folder, which is what the command above does. Its `skills/` subfolder holds only an add-on that posts to social accounts through Zernio, so copying just that subfolder does not install the editor.
- Gemini is optional. Do not ask for a key or add one. Without it, the scripts that check B-roll pictures (`insert_prep.py`, `broll_vision.py`, parts of `broll_qa.py`) cannot run, and its own final check fails any B-roll shot it could not inspect. Look at those shots yourself and say so.
- `scripts/doctor.sh` lists what is missing. Set `HYPERFRAMES_NO_TELEMETRY=1` first. It was made for Apple silicon Macs, so on other computers do a short test before promising a render.

### FFmpeg Skill
FF = the installed `ffmpeg-skill/scripts` folder. Every tool takes `--dry-run`, `--json-brief` and `--help`.

| Need | Command |
|---|---|
| Is it ready | `python3 FF/_contract.py doctor` |
| Facts about a file | `python3 FF/probe.py in.mp4` |
| Cut | `python3 FF/cut.py --help` |
| Captions from an SRT | `python3 FF/caption.py in.mp4 --srt c.srt -o cap.mp4` |
| Loudness, measure only | `python3 FF/loudness.py in.mp4 --measure-only` |
| Reframe | `python3 FF/fit.py in.mp4 --aspect 9:16 --fit crop -o v.mp4` |
| Export for Reels at -14 LUFS | `python3 FF/export.py cap.mp4 --preset reels --fit crop --normalize -o out.mp4` |
| Delivery check | `python3 FF/check.py out.mp4 --platform reels` |

`--fit crop` fills the tall frame and loses the sides; `--fit pad` keeps everything and adds bars. Look at a frame before choosing.

### Claude Shorts
It needs its own Python folder and its Remotion parts. Its `setup.sh` takes the newest version of everything, and as of December 2026 that breaks two steps: new `mediapipe` breaks finding faces, and new `av` breaks the transcript. Use these versions, on Python 3.12:
```bash
python3.12 -m venv ~/.shorts-skill
```
```bash
~/.shorts-skill/bin/pip install "mediapipe==0.10.21" "av<17" faster-whisper opencv-python
```
```bash
cd ~/.claude/skills/shorts/remotion && npm ci
```
Run its Python scripts with `~/.shorts-skill/bin/python`. Check with `bash scripts/preflight.sh VIDEO`, which should say `"pass": true`. Pass `--model base.en` or `small` to `transcribe.py`; the default is a download of about 3 GB.

## Higgsfield Editorial Motion Graphics
**Asked for "Modern Vox" or Vox-style graphics on their own talking video?** That is built in and free: `modern-vox.md`. Use this connector only for a new faceless video with a generated voice and pictures.

Making anything here costs credits. Get the price, say it, wait for a yes to that item.

**The connector is the way to this look.** In the Claude app: Customize, Connectors, +, Add custom connector, name `Higgsfield`, address `https://mcp.higgsfield.ai/mcp`, Add, then sign in. In Claude Code:
```bash
claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp
```
Then type `/mcp` and sign in. This plugin does not switch the connector on by itself, because it needs each person's own paid account.

Once connected, load the instructions with `get_preset_instructions` and `/editorial-motion-graphics` (its own name for it is `/vox-mixed-media`). Loading is free and makes nothing. It builds a **new narrated faceless video from a topic or script**. It does not edit the person's footage, whatever the example prompt suggests, so tell them that and use their video's transcript as the script. To put graphics on their own footage, use this skill's starter instead.

**The command line tool and its skills** are an extra, for pictures, clips, thumbnails and more:
```bash
npm i -g @higgsfield/cli@1.2.5
```
```bash
python3 SKILL/scripts/install_skills.py --groups higgsfield
```
```bash
higgsfield auth login
```
The login opens a browser, so the person does that part. The second line copies the same nine skills as `npx skills add higgsfield-ai/skills`, at a recorded commit. The Editorial Motion Graphics look is not one of the nine. Install the tool with npm first: several of those skills otherwise say to pipe a web script into the shell, which this skill does not do. A cloud session also has to allow `clerk.higgsfield.ai`, `fnf.higgsfield.ai` and `fnf-api-gw.higgsfield.ai`. Set `HIGGSFIELD_DISABLE_TELEMETRY=1` to ask it not to send usage data.

## OpenMontage
A separate program with an AGPL licence. Keep it in its own folder, outside this skill and outside any product. Never copy its code in here: sharing changed AGPL code, or running it as a service for others, means publishing the source.
```bash
git clone https://github.com/OpenMontageInc/OpenMontage && cd OpenMontage && git checkout 4daa0566053be270ee6109dee0b0c940bcce7301
```
```bash
HYPERFRAMES_NO_TELEMETRY=1 make setup
```
It takes about a minute and 1.1 GB. `make setup` also writes a `.env` with empty key slots; leave them empty unless the person wants a paid provider and has seen the price.

- `make demo-list` names the free demos. `make preflight` lists which providers are ready.
- `make demo` needs no keys and costs nothing, but renders every demo in full. For a quick look, render two seconds:
```bash
cd remotion-composer && npx remotion render src/index.tsx Explainer test.mp4 --props public/demo-props/focusflow-pitch.json --frames=0-59
```
- With no keys it has no voice until a free Piper voice file is downloaded. Until then make the voice elsewhere, or build without one.
- To use it, start Claude Code inside its folder so it reads its own instructions, then bring the finished file back here for checks.
