#!/usr/bin/env python3
"""A library of editing styles, measured from the videos a person sends.
  style.py measure a.mp4 b.mp4 c.mp4 --out study      numbers for each video, side by side
  style.py save "NAME" --project PROJECT --card card.md [--ref LINK]    keep a finished look
  style.py list                                       every saved style and the eight starters
  style.py use "NAME" --project PROJECT               put a style on an edit (the old one is kept)
  style.py mix "NEW" --project PROJECT --base "A" --captions "B" --motion "C" --colour "D"
Saved styles live beside the memory (VIDEO_MEMORY_DIR), so they are there next time."""
import argparse, datetime, json, os, pathlib, re, shutil, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = ap.add_subparsers(dest='c', required=True)
p = sp.add_parser('measure'); p.add_argument('videos', nargs='+'); p.add_argument('--out', required=True); p.add_argument('--max', type=float, default=90, help='seconds studied per video')
p = sp.add_parser('save'); p.add_argument('name'); p.add_argument('--project', required=True); p.add_argument('--card'); p.add_argument('--ref', action='append', default=[])
sp.add_parser('list')
p = sp.add_parser('use'); p.add_argument('name'); p.add_argument('--project', required=True); p.add_argument('--moves', action='store_true', help='also bring the drawn moves (index.jsx) saved with the style')
p = sp.add_parser('mix'); p.add_argument('name'); p.add_argument('--project', required=True); p.add_argument('--base', required=True)
for k in ('captions', 'motion', 'colour'):
    p.add_argument('--' + k)
a = ap.parse_args()
HERE = pathlib.Path(__file__).resolve().parent
START = HERE.parent / 'assets' / 'styles'
LIB = pathlib.Path(os.environ.get('VIDEO_MEMORY_DIR') or pathlib.Path.home() / '.video-editor-memory').expanduser() / 'styles'


def slug(s):
    return re.sub(r'[^\w]+', '-', s.lower()).strip('-') or sys.exit('Give the style a name with letters in it.')


def find(n):
    for f in (LIB / slug(n) / 'style.json', START / (slug(n) + '.json')):
        if f.exists():
            return f
    sys.exit(f'No style called "{n}". Run: style.py list')


def put(proj, data):
    f = pathlib.Path(proj) / 'src' / 'style.json'
    if not f.parent.is_dir():
        sys.exit(f'{proj} is not a project made from assets/starter')
    if f.exists():
        i = 1
        while (b := f.with_name(f'style.before-{i}.json')).exists():
            i += 1
        shutil.copy2(f, b)
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{f} is now "{data.get("name")}". Render a few stills to look at it.')


def font(src, data, proj):
    if data.get('fontFile') and (src.parent / data['fontFile']).exists():
        (pathlib.Path(proj) / 'public').mkdir(exist_ok=True)
        shutil.copy2(src.parent / data['fontFile'], pathlib.Path(proj) / 'public' / data['fontFile'])


if a.c == 'list':
    for t, L in (('Saved styles', sorted(LIB.glob('*/style.json'))), ('Starters', sorted(START.glob('*.json')))):
        print(t + ('' if L else ': none yet'))
        for f in L:
            d = json.loads(f.read_text(encoding='utf-8'))
            print(f"  {d.get('name')}: {d.get('look', '')}")
elif a.c == 'use':
    f = find(a.name)
    d = json.loads(f.read_text(encoding='utf-8'))
    put(a.project, d)
    font(f, d, a.project)
    mv = f.parent / 'index.jsx'
    if mv.exists() and a.moves:
        t = pathlib.Path(a.project) / 'src' / 'index.jsx'
        shutil.copy2(t, t.with_name('index.before.jsx'))
        shutil.copy2(mv, t)
        print('Drawn moves installed (the old file is kept as index.before.jsx).')
    elif mv.exists():
        print('This style was saved with its own drawn moves. Add --moves to bring them, or copy parts from', mv)
    if (f.parent / 'edit.example.json').exists():
        print('An edit that used this style, for the scene fields it expects:', f.parent / 'edit.example.json')
    if (f.parent / 'card.md').exists():
        print('Read its style card before building:', f.parent / 'card.md')
elif a.c == 'mix':
    f = find(a.base)
    d = json.loads(f.read_text(encoding='utf-8'))
    said = [f'base {a.base}']
    for part, keys in (('captions', ['captions']), ('motion', ['motion']), ('colour', ['bg', 'sceneBg', 'ink', 'accent', 'panel', 'grade'])):
        o = getattr(a, part)
        if o:
            x = json.loads(find(o).read_text(encoding='utf-8'))
            d.update({k: x[k] for k in keys if k in x})
            said.append(f'{part} {o}')
    if a.colour and not a.captions:
        d['captions'] = {**d['captions'], 'hitColor': d['accent']}
    d['name'], d['look'] = a.name, 'Mix: ' + ', '.join(said)
    put(a.project, d)
    font(f, d, a.project)
elif a.c == 'save':
    src = pathlib.Path(a.project) / 'src'
    d = json.loads((src / 'style.json').read_text(encoding='utf-8'))
    T = LIB / slug(a.name)
    if T.exists():
        shutil.copytree(T, T.with_name(f'{T.name}.old-{datetime.datetime.now():%Y%m%d%H%M%S}'))
        for q in LIB.glob(f'{T.name}.old-*/style.json'):
            q.rename(q.with_name('style.old.json'))
    T.mkdir(parents=True, exist_ok=True)
    d['name'] = a.name
    (T / 'style.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    shutil.copy2(src / 'index.jsx', T / 'index.jsx')  # the drawn moves are half of a style
    if (src / 'edit.json').exists():
        shutil.copy2(src / 'edit.json', T / 'edit.example.json')
    if d.get('fontFile') and (src.parent / 'public' / d['fontFile']).exists():
        shutil.copy2(src.parent / 'public' / d['fontFile'], T / d['fontFile'])
    card = pathlib.Path(a.card).read_text(encoding='utf-8') if a.card else f'# {a.name}\nNo card yet.\n'
    (T / 'card.md').write_text(card + (('\n\nReferences: ' + ', '.join(a.ref) + '\n') if a.ref else ''), encoding='utf-8')
    print(f'Saved "{a.name}" in {T}. Next time: style.py use "{a.name}" --project NEW')
else:
    try:
        import cv2
        import numpy as np
    except ImportError:
        sys.exit('opencv or numpy is missing. Run doctor.py.')
    O = pathlib.Path(a.out)
    O.mkdir(parents=True, exist_ok=True)
    rows, face = [], cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml') if hasattr(cv2, 'data') and hasattr(cv2, 'CascadeClassifier') else None
    for src in a.videos:
        c = cv2.VideoCapture(src)
        fps, W, H = c.get(5) or 30, int(c.get(3)), int(c.get(4))
        total = int(c.get(7)) / fps
        if not c.isOpened() or total <= 0:
            print('Cannot open', src)
            continue
        D, cuts, prev, n, pix, faces, looked, move = min(total, a.max), [], None, 0, [], [], 0, []
        step = max(1, round(fps / 12))
        while n / fps < D:
            if not c.grab():
                break
            if n % step == 0:
                x = c.retrieve()[1]
                g = cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2HSV), (64, 64), interpolation=cv2.INTER_AREA).astype(np.int16)
                if prev is not None:
                    q = (abs(g - prev).max(2) > 40).mean()
                    move.append(abs(g[..., 2] - prev[..., 2]).mean())
                    if q > .3 and (not cuts or n / fps - cuts[-1] > .2):
                        cuts.append(n / fps)
                prev = g
                if n % (step * 12) == 0:
                    looked += 1
                    pix.append(cv2.resize(x, (48, 48), interpolation=cv2.INTER_AREA).reshape(-1, 3))
                    if face is not None:
                        k = 480 / max(W, H)
                        f = face.detectMultiScale(cv2.cvtColor(cv2.resize(x, None, fx=k, fy=k), cv2.COLOR_BGR2GRAY), 1.15, 6, minSize=(36, 36))
                        if len(f):
                            fx, fy, fw, fh = max(f, key=lambda r: r[2])
                            faces.append(((fx + fw / 2) / (W * k), (fy + fh / 2) / (H * k), fh / (H * k)))
            n += 1
        A = np.concatenate(pix).astype(np.float32)
        _, lab, cen = cv2.kmeans(A, 5, None, (3, 20, 1.0), 2, cv2.KMEANS_PP_CENTERS)
        order = np.argsort(-np.bincount(lab.ravel(), minlength=5))
        vivid = A[(A.max(1) - A.min(1) > 110) & (A.max(1) > 150)]
        accent = 'none clear'
        if len(vivid) > len(A) * .002:  # the most common vivid colour, not an average of all of them (an average turns yellow to mud)
            b = (vivid // 32).astype(np.int32)
            key = b[:, 0] * 64 + b[:, 1] * 8 + b[:, 2]
            top = vivid[key == np.bincount(key).argmax()]
            accent = '#%02x%02x%02x' % tuple(int(q) for q in np.percentile(top, 75, 0)[::-1])
        third = lambda i: sum(D * i / 3 <= t < D * (i + 1) / 3 for t in cuts)
        r = subprocess.run(['ffmpeg', '-hide_banner', '-t', str(D), '-i', src, '-vn', '-af', 'silencedetect=n=-32dB:d=0.25,ebur128', '-f', 'null', '-'], capture_output=True, text=True, errors='ignore').stderr
        sil, lu = [float(q) for q in re.findall(r'silence_duration: ([\d.]+)', r)], re.findall(r'I:\s+(-?[\d.]+) LUFS', r)
        rows.append({'video': pathlib.Path(src).name, 'shape': f'{W}x{H}', 'length': f'{total:.0f} s', 'changes a minute': round(len(cuts) / D * 60, 1),
                     'seconds a shot, start / middle / end': ' / '.join(f'{D / 3 / (third(i) + 1):.1f}' for i in range(3)), 'first change': f'{cuts[0]:.1f} s' if cuts else 'none',
                     'movement': f'{np.mean(move):.1f}' if move else '0', 'main colours': ' '.join('#%02x%02x%02x' % tuple(int(q) for q in cen[i][::-1]) for i in order[:4]), 'brightest colour': accent,
                     'face on screen (rough)': f'{100 * len(faces) / max(1, looked):.0f}%' if face is not None else 'look', 'face centre and height': ' '.join(f'{100 * np.median([q[i] for q in faces]):.0f}%' for i in range(3)) if faces else '-',
                     'quiet gaps a minute': round(len(sil) / D * 60, 1), 'loudness': (lu[-1] + ' LUFS') if lu else 'no sound'})
    if not rows:
        sys.exit('Nothing measured.')
    keys = list(rows[0])
    md = ['# Styles side by side', '', '| | ' + ' | '.join(r['video'] for r in rows) + ' |', '|---' * (len(rows) + 1) + '|'] + [f'| {k} | ' + ' | '.join(str(r[k]) for r in rows) + ' |' for k in keys[1:]]
    md += ['', 'Counts are for whole-frame changes, so small graphics are missed and fast movement can count twice. Face numbers are across, down and height of the frame. Type, layout, signature moves and sound effects need your eyes: run watch.py on each and open every sheet.']
    (O / 'compare.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    print('\n'.join(md))
