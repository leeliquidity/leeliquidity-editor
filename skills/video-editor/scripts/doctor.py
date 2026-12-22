#!/usr/bin/env python3
"""Checks what this computer has for video editing and prints the install command for anything missing. Installs nothing."""
import importlib.util, json, pathlib, platform, re, shutil, subprocess, sys

osn = {'Darwin': 'mac', 'Windows': 'win'}.get(platform.system(), 'linux')
need, nice = [], []


def ver(*c):
    try:
        p = shutil.which(c[0])
        if not p:
            return None
        r = subprocess.run([p, *c[1:]], capture_output=True, text=True, timeout=20)
        return (r.stdout or r.stderr).strip().splitlines()[0]
    except Exception:
        return None


def row(ok, name, why, fix, req=True):
    print(f"{'OK     ' if ok else 'MISSING' if req else 'OPTION '} {name:<24} {why}")
    if not ok:
        (need if req else nice).append((name, fix[osn] if isinstance(fix, dict) else fix))


n = ver('node', '--version')
row(bool(n) and int(re.findall(r'\d+', n)[0]) >= 18, 'Node.js 18+', n or 'runs the graphics engine',
    {'mac': 'brew install node', 'win': 'winget install --id OpenJS.NodeJS.LTS -e', 'linux': 'https://nodejs.org (LTS version)'})
f = ver('ffmpeg', '-version')
row(bool(f), 'FFmpeg', (f or 'cuts, joins and exports')[:45],
    {'mac': 'brew install ffmpeg', 'win': 'winget install --id Gyan.FFmpeg -e', 'linux': 'sudo apt install ffmpeg'})
row(sys.version_info >= (3, 9), 'Python 3.9+', platform.python_version(),
    {'mac': 'brew install python', 'win': 'winget install --id Python.Python.3.12 -e', 'linux': 'sudo apt install python3 python3-venv'})
g = ver('git', '--version')
row(bool(g), 'Git', g or 'downloads the skills',
    {'mac': 'xcode-select --install', 'win': 'winget install --id Git.Git -e', 'linux': 'sudo apt install git'})
pip = f'"{sys.executable}" -m pip install '
for mod, p, why in (('numpy', 'numpy', 'music, sounds and checks'), ('cv2', 'opencv-python-headless', 'blurring and frame checks'),
                    ('whisper', 'openai-whisper', 'turns speech into timed words')):
    row(importlib.util.find_spec(mod) is not None, p, why, pip + p)
row(bool(shutil.which('yt-dlp')), 'yt-dlp', 'reads public reference links',
    {'mac': 'brew install yt-dlp', 'win': 'winget install --id yt-dlp.yt-dlp -e', 'linux': pip + 'yt-dlp'}, False)

S = json.loads((pathlib.Path(__file__).parent / 'skills.json').read_text(encoding='utf-8'))['skills']
roots = [pathlib.Path.home() / '.claude', pathlib.Path.cwd() / '.claude']
have = sum(any((r / (f"agents/{s['name']}.md" if s['kind'] == 'agent' else f"skills/{s['name']}")).exists() for r in roots) for s in S)
free = shutil.disk_usage(pathlib.Path.home()).free / 1e9
print(f'\nCompanion skills: {have} of {len(S)} installed')
print(f'Free disk: {free:.0f} GB' + ('  (low: free up at least 10 GB)' if free < 10 else ''))
print('HeyGen and ElevenLabs: this script cannot see them. Claude checks its own connected tools (references/setup.md).')
for title, l in (('Install these first:', need), ('Optional:', nice)):
    if l:
        print('\n' + title)
        for x, y in l:
            print(f'  {x}:  {y}')
print('\nChecked with ' + sys.executable + '. If you made a separate Python folder for this skill, run doctor.py with that one.')
block = [x for x, _ in need if x in ('Node.js 18+', 'FFmpeg', 'Python 3.9+')]
print('\nREADY' if not need else '\nNOT READY' if block else '\nALMOST READY: the interview and plan can start, install the rest before building')
sys.exit(bool(need))
