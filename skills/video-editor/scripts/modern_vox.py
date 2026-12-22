#!/usr/bin/env python3
"""The Modern Vox look: a paper board that builds up above the speaker, with burnt-orange words along the seam.
  modern_vox.py new PROJECT       a new project with the look and an example edit to change (never writes over a folder)
  modern_vox.py check PROJECT     dry run: reads the edit and reports problems. Renders nothing, costs nothing.
Fields and rules: references/modern-vox.md"""
import argparse, json, pathlib, shutil, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('do', choices=['new', 'check'])
ap.add_argument('project')
a = ap.parse_args()
A = pathlib.Path(__file__).resolve().parent.parent / 'assets'
P = pathlib.Path(a.project).expanduser()
load = lambda f: json.loads(f.read_text(encoding='utf-8'))

if a.do == 'new':
    if P.exists():
        sys.exit(f'{P} already exists. Give a new folder name.')
    shutil.copytree(A / 'starter', P, ignore=shutil.ignore_patterns('node_modules'))
    for f in ('edit.json', 'words.json'):
        shutil.copy2(A / 'effects/modern-vox' / f, P / 'src' / f)
    shutil.copy2(A / 'styles/modern-vox.json', P / 'src/style.json')
    print(f'Made {P}. Put the video in {P / "public"}, change src/edit.json and src/words.json, then run: modern_vox.py check {P}')
    sys.exit()

NEED = {'tag': ['text'], 'headline': [], 'photo': [], 'note': ['text'], 'stamp': ['text'], 'card': ['text'], 'chip': [], 'prompt': ['text'], 'bars': ['items'], 'line': ['points'], 'strip': ['text'], 'cross': [], 'stopwatch': [], 'phone': []}
try:
    E, W = load(P / 'src/edit.json'), load(P / 'src/words.json')
except (OSError, ValueError) as e:
    sys.exit(f'Cannot read the project: {e}')
bad, warn = [], []
if not (P / 'src/board.jsx').exists():
    bad.append('src/board.jsx is missing: this project was made from an older starter. Make a new one and move edit.json over.')
tall, boards = E['height'] > E['width'], [s for s in E['scenes'] if s.get('type') == 'board']
if not boards:
    bad.append('no board scenes')
if not E.get('video'):
    warn.append('no speaker video yet: the speaker half will be empty')
elif not (P / 'public' / E['video']).exists():
    bad.append(f'video not found in public: {E["video"]}')
if any(y['from'] < x['to'] - 1e-6 for x, y in zip(sorted(E['scenes'], key=lambda s: s['from']), sorted(E['scenes'], key=lambda s: s['from'])[1:])):
    warn.append('two scenes overlap in time')
split_time = 0
for n, s in enumerate(boards, 1):
    split, items, tag = s.get('layout') != 'full', s.get('items', []), f'board {n} ({s["from"]}-{s["to"]} s)'
    if not 0 <= s['from'] < s['to'] <= E['duration'] + 1e-6:
        bad.append(f'{tag}: runs outside the video')
    split_time += (s['to'] - s['from']) * split
    if not items:
        bad.append(f'{tag}: empty')
    if len(items) > 6:
        warn.append(f'{tag}: {len(items)} things on one board, keep it to 5 or so')
    if not s.get('why'):
        warn.append(f'{tag}: no "why", so say what this board helps the viewer understand')
    if s.get('captions') is False:
        warn.append(f'{tag}: the words are switched off, and they are part of this look')
    if items and min(i.get('at', s['from']) for i in items) > s['from'] + 0.6:
        warn.append(f'{tag}: the board is empty for more than half a second')
    for i, it in enumerate(items, 1):
        k, at, t = it.get('kind'), it.get('at', s['from']), f'{tag}, item {i} {it.get("kind")}'
        if k not in NEED:
            bad.append(f'{t}: unknown kind. Use one of: {", ".join(NEED)}')
            continue
        for f in NEED[k]:
            if not it.get(f):
                bad.append(f'{t}: needs "{f}"')
        if k == 'headline' and not (it.get('lines') or it.get('serif')):
            bad.append(f'{t}: needs "lines" or "serif"')
        if k == 'chip' and not it.get('text') and it.get('value') is None:
            bad.append(f'{t}: needs "text" or "value"')
        if not s['from'] - 1e-6 <= at < s['to']:
            bad.append(f'{t}: arrives at {at}, outside its board')
        elif s['to'] - at < 0.5:
            warn.append(f'{t}: on screen for under half a second')
        x, y, w = it.get('x', 50), it.get('y', 50), it.get('w', 0)
        left = x if it.get('anchor') == 'left' else x - w / 2
        if left < 2 or left + w > 98 or not 5 <= y <= 95:
            warn.append(f'{t}: runs close to or past the edge')
        if split and y > 84:
            warn.append(f'{t}: sits where the words go (keep y under 84 on a split board)')
        if not split and y < s.get('captionY', 12) + 5:
            warn.append(f'{t}: sits where the words go (keep y over {s.get("captionY", 12) + 5} on a full board)')
        if k == 'photo':
            if not it.get('src'):
                warn.append(f'{t}: still a placeholder, ask the person for the picture')
            elif not (P / 'public' / it['src']).exists():
                bad.append(f'{t}: picture not found in public: {it["src"]}')
        if k in ('bars', 'line'):
            v = [b.get('value') for b in it.get('items', [])] if k == 'bars' else it.get('points', [])
            if len(v) < 2 or any(not isinstance(q, (int, float)) or q < 0 for q in v) or max(v) == 0:
                bad.append(f'{t}: needs two or more numbers, none below zero')
            if not it.get('source') or 'EXAMPLE' in it['source'].upper():
                warn.append(f'{t}: the numbers have no real source yet')
if any(not (isinstance(w, list) and len(w) >= 3 and w[1] <= w[2]) for w in W):
    bad.append('words.json: each word should be ["word", start, end]')
elif W and W[-1][2] > E['duration'] + 0.5:
    bad.append('words.json runs past the end of the video')
print(f'{E["width"]}x{E["height"]}, {E["duration"]} s, {len(boards)} boards, {sum(len(s.get("items", [])) for s in boards)} items, split screen {100 * split_time / E["duration"]:.0f}% of the time ({"board on top" if tall else "board on the left"})')
for x in bad:
    print('PROBLEM ', x)
for x in warn:
    print('look at ', x)
print(f'{len(bad)} problems, {len(warn)} things to look at. Nothing was rendered.')
sys.exit(1 if bad else 0)
