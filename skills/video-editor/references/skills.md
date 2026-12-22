# Companion skills

Pick the one or two that fit the job; they overlap. Read a skill's own SKILL.md before using it. If two disagree, the person's wishes win, then this skill.
Install a group with `install_skills.py --groups NAME`. Repo, tested commit and licence for each: `scripts/skills.json`. Setup and example prompts for Ghost Editor, FFmpeg Skill, Claude Shorts, Higgsfield and OpenMontage: `video-tools.md`.

## Which one for what
| Job | Reach for |
|---|---|
| Tighten a talking take | `cut`, `ghost-editor`, `video-use` |
| Captions | this skill's starter, `captions`, `remotion-captions` |
| First three seconds | `hook-opening`, `iart-ai__animation-principles` |
| B-roll graphics from a transcript | `Barty-Bart__motion-broll`, `iart-ai__talking-head-b-roll` |
| Words behind a person | `Barty-Bart__object-separation` |
| Take a reference apart | `watch`, `rea-video`, `reverse-any-video`, `copy-video-style` |
| Charts and numbers | `iart-ai__chart-animation`, `iart-ai__animated-infographic` |
| Cinematic shots | `shotlist`, `cinematic-camera`, `video-shotcraft` |
| News or article on screen | `liamrjohnston__article-highlights` |
| Long video to shorts | `shorts` |
| Sound effects and music | `liamrjohnston-ave__sound-effects`, `real-sound`, `earshot`, `music` |
| Voice | `elevenlabs__text-to-speech`, `elevenlabs__voice-isolator` |
| Avatar | `heygen-avatar`, then `heygen-video` |
| Script and sales copy | `coreyhaines31__copywriting`, `coreyhaines31__marketing-psychology`, `humanizer` |
| Sharpen the plan | `grilling`, `brainstorming` |
| Research | `research`, `last30days` |
| Launch film, product update or ad made from motion design | `cinetic-studio`; `cinetic` for its ready-made Remotion parts |
| Recreate a reference video's style for a new story, 3D explainer Shorts included | `recreate-video`, comes with this editor, free |
| Match a reference as closely as possible over many rounds | `cook` |
| A long job that must not come back half done | `unlazy` |
| Product or website promo | `brag`, `Barty-Bart__explainer-high-energy` |
| Find a skill for something new | `find-skills` |
| Prompt for an AI video model | `video-prompting`, `fal-prompting`, `smixs__video` |
| Plan an AI film shot by shot | `storyboard-previsualization`, `cinematic-director`, `shortfilm-prompt` |
| YouTube script, chapters, title, retention | `yt-script`, `long-form-youtube`, `yt-chapters`, `yt-package`, `yt-retention` |
| Loudness, reframe, captions from an SRT, export | `ffmpeg-skill` |
| Avatar reel from a green-screen photo or clips | built in, `avatar-reels.md`; only making the clips costs money |
| "Modern Vox" or Vox-style graphics over the person's own video | built in and free, `modern-vox.md` |
| Faceless editorial motion graphics | Higgsfield connector, uses credits, `video-tools.md` |
| Podcast or long video into clips | `shorts`, `clipify` |
| Ad and UGC scripts | `coreyhaines31__ad-creative`, `ugc-scriptwriter` |
| After Effects reel looks | the Wajid pack, installed from the person's own zip |

## core (22)
Cutting, captions, music, covers, Remotion and FFmpeg. Install for every job.

`captions`, `cover`, `cut`, `ffmpeg-skill`, `ghost-editor`, `hook-opening`, `hyperframes`, `hyperframes-cli`, `liamrjohnston-ave__motion-graphics`, `liamrjohnston-ave__sound-effects`, `music`, `real-sound`, `remotion-best-practices`, `remotion-captions`, `remotion-create`, `remotion-docs`, `remotion-markup`, `remotion-render`, `style`, `video-use`, `ychoi-kr__claude-ffmpeg-skill`, `clipify`

## style-copy (5)
Watch a reference, take it apart, rebuild its style.

`copy-video-style`, `rea-video`, `reverse-any-video`, `watch`, `style-sampling`

## brain (11)
Interview, research, hand work to agents, check before claiming done.

`grilling`, `grill-me`, `handoff`, `to-questionnaire`, `writing-for-agents`, `research`, `brainstorming`, `dispatching-parallel-agents`, `verification-before-completion`, `cook`, `unlazy`

- `cook` is built to run for hours with many helpers and not ask questions on the way. That uses up the person's Claude allowance quickly, so agree a time limit first. **The yes before any spending, publishing or full render still applies during a run.**
- `unlazy` writes down what "done" means and checks it with commands. Read a check before approving it. Its optional hook changes Claude Code's settings: leave it off unless the person asks.

## motion (50)
Animated graphics, explainers, product and launch videos, shorts.

`Barty-Bart__explainer-default`, `Barty-Bart__explainer-engaging`, `Barty-Bart__explainer-high-energy`, `Barty-Bart__motion-broll`, `Barty-Bart__object-separation`, `Barty-Bart__sound-effects`, `brag`, `brag-slim`, `cinematic-camera`, `diagram-design`, `earshot`, `gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils`, `iart-ai__animated-infographic`, `iart-ai__animation-principles`, `iart-ai__chart-animation`, `iart-ai__explainer-video`, `iart-ai__javascript-animation`, `iart-ai__lower-thirds`, `iart-ai__motion-art-direction`, `iart-ai__remotion-video`, `iart-ai__repo-launch-video`, `iart-ai__talking-head-b-roll`, `impeccable`, `liamrjohnston-ave__article-highlights`, `remotion-elements`, `remotion-interactivity`, `remotion-license`, `remotion-maps`, `remotion-multimedia`, `remotion-saas`, `remotion-studio`, `remotion-upgrade`, `shorts`, `shotlist`, `taste-skill`, `terminal-inserts`, `video-shotcraft`, `hyperframes-registry`, `liamrjohnston__article-highlights`, `liamrjohnston__motion-graphics`, `media-use`, `cinetic-studio`, `cinetic`

- `cinetic-studio`: two of its text-effect scripts (`kinetic.py`, `lettering.py`) need two free packages: `skia-python` and `uharfbuzz`.
- `cinetic-studio` lists outside music, each track with its own licence and credit line. Check the licence allows the use, and add the credit.
- `cinetic` includes other companies' logos. Show one only when the person really uses or has the right to show that brand.

## heygen (3)
Avatars, presenter videos, translation.

`heygen-avatar`, `heygen-translate`, `heygen-video`

## elevenlabs (7)
Voice, music, sound effects, clean-up, dubbing. Uses paid credits.

`elevenlabs__text-to-speech`, `elevenlabs__sound-effects`, `elevenlabs__music`, `elevenlabs__voice-isolator`, `elevenlabs__voice-changer`, `elevenlabs__speech-to-text`, `elevenlabs__dubbing`

## higgsfield (9)
Pictures, clips, thumbnails, product shots and more through the person's Higgsfield account. Uses paid credits, so quote each item and wait for a yes. Install the command line tool with npm first (`video-tools.md`).

`higgsfield-generate`, `higgsfield-faceless-video`, `higgsfield-video-explainer`, `higgsfield-youtube-thumbnail`, `higgsfield-soul-id`, `higgsfield-product-photoshoot`, `higgsfield-marketplace-cards`, `higgsfield-brandkit`, `higgsfield-websites`

## copy (8)
Scripts, sales copy, sounding human, page design.

`coreyhaines31__copy-editing`, `coreyhaines31__copywriting`, `coreyhaines31__marketing-psychology`, `humanizer`, `taste-copywriting`, `hallmark`, `coreyhaines31__ad-creative`, `ugc-scriptwriter`

## finder (1)
Finds a skill when a job needs something this list does not cover.

`find-skills`

How to use it: say what is needed in a few words, search (`DISABLE_TELEMETRY=1 npx skills find WORDS`, which needs Node.js), and check the public directory at skills.sh. Before recommending anything, check who made it, how many installs and stars it has, and read its SKILL.md. Show the person the choices and install only on their yes, without `-y` or `-g`. Skills found this way are not tested by this skill and are not pinned to a version, so prefer one from this list when it does the job. Never install one whose set-up pipes a web script into the shell, asks for keys in chat, or switches off permission prompts.

## ai-video (8)
Prompts, storyboards and shot planning for generated video. Text guides: reading them is free; the generators they describe are paid.

`video-prompting`, `smixs__video`, `shortfilm-prompt`, `cinematic-director`, `storyboard-previsualization`, `fal-prompting`, `google-veo`, `coreyhaines31__video`

- `video-prompting`: prompts per model (Veo, Seedance, Wan and others). `fal-prompting`: prompt rules for Kling and picture models; running them needs a paid fal.ai key.
- `smixs__video` is CC-BY-4.0: credit Serge Shima (smixs/visual-skills) if its text is reused.
- `google-veo` needs the person's own paid Google key, and its price table is a snapshot. Quote from their account.
- Model facts in these go out of date quickly. `references/ai-video.md` and the maker's own page win.

## youtube (6)
Long-video work around the edit: script, an edit list from a transcript, chapters, title and cover text, reading the retention export.

`yt-script`, `yt-edit`, `yt-chapters`, `yt-package`, `yt-retention`, `long-form-youtube`

`yt-chapters` only runs with `yt-edit` installed beside it. `yt-retention` reads a file the person exports from YouTube Studio by hand; no login.

## trends (1)
What people said about a topic this month.

`last30days`

## memory (1)
Searchable history of past sessions.

`context-memory`

## obsidian (5)
Notes, tables and canvases in an Obsidian vault.

`obsidian-markdown`, `obsidian-bases`, `obsidian-cli`, `json-canvas`, `defuddle`

## second-brain (1)
Runs a whole Obsidian vault as memory. Large; for people who already live in Obsidian.

`obsidian-second-brain`

## agents (3)
Specialist helpers for short video, YouTube and Instagram.

`marketing-instagram-curator`, `marketing-short-video-editing-coach`, `marketing-video-optimization-specialist`

## 3d (37)
Three.js scenes and objects, only for real 3D.

`cloudai-x__threejs-animation`, `cloudai-x__threejs-asset-pipeline`, `cloudai-x__threejs-fundamentals`, `cloudai-x__threejs-geometry`, `cloudai-x__threejs-interaction`, `cloudai-x__threejs-lighting`, `cloudai-x__threejs-loaders`, `cloudai-x__threejs-materials`, `cloudai-x__threejs-performance`, `cloudai-x__threejs-postprocessing`, `cloudai-x__threejs-react-three-fiber`, `cloudai-x__threejs-shaders`, `cloudai-x__threejs-textures`, `impertio__threejs-agents-model-optimizer`, `impertio__threejs-agents-scene-builder`, `impertio__threejs-core-math`, `impertio__threejs-core-raycaster`, `impertio__threejs-core-renderer`, `impertio__threejs-core-scene-graph`, `impertio__threejs-errors-performance`, `impertio__threejs-errors-rendering`, `impertio__threejs-impl-animation`, `impertio__threejs-impl-audio`, `impertio__threejs-impl-drei`, `impertio__threejs-impl-ifc-viewer`, `impertio__threejs-impl-lighting`, `impertio__threejs-impl-physics`, `impertio__threejs-impl-post-processing`, `impertio__threejs-impl-react-three-fiber`, `impertio__threejs-impl-shadows`, `impertio__threejs-impl-webgpu`, `impertio__threejs-impl-xr`, `impertio__threejs-syntax-controls`, `impertio__threejs-syntax-geometries`, `impertio__threejs-syntax-loaders`, `impertio__threejs-syntax-materials`, `impertio__threejs-syntax-shaders`

## Licences
Almost all are MIT or Apache-2.0 (one is CC-BY-4.0 and asks for credit), and each repo's licence file is copied in with the skill. `remotion-*` comes from Remotion, whose own licence asks bigger companies to pay. Wajid's pack came without a licence, so it is never downloaded or bundled.

## Looked at and left out
So nobody repeats the search. Left out because the set-up pipes a web script into the shell, changes Claude's settings, needs a paid service for everything, triggers on every mention of "video", or has no licence: the fal generation skills that need the genmedia installer, `banana`, `claude-youtube`, `color-grading` (this skill's `probe.py --fix` does the HDR conversion), and several Higgsfield, Kling and Seedance prompt repos with no licence. Nothing licensed was found for subtitle translation or audio mastering beyond what is already listed (`heygen-translate`, `elevenlabs__dubbing`, `ffmpeg-skill`).
