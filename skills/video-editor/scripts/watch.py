#!/usr/bin/env python3
"""Watch a video: turns a file or public link into pictures, cut times and words that Claude can study.
  watch.py VIDEO_OR_LINK --out study/NAME [--fps 2] [--from 0 --to 15] [--no-words]
Makes sheet-*.jpg (frames with times), cuts-*.jpg (just before and after each cut), words.json and watch.md.
No logins or cookies are used. If a link refuses, ask the person for the file or a screen recording."""
import argparse, json, math, pathlib, re, shutil, statistics, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('video')
ap.add_argument('--out', required=True)
ap.add_argument('--fps', type=float, default=2)
ap.add_argument('--from', dest='a', type=float, default=0)
ap.add_argument('--to', dest='b', type=float)
ap.add_argument('--no-words', action='store_true')
ap.add_argument('--cut', type=float, default=.3, help='how different two frames must be to count as a cut')
a = ap.parse_args()
try:
    import cv2
    import numpy as np
except ImportError:
    sys.exit('opencv or numpy is missing. Run doctor.py.')
O = pathlib.Path(a.out)
O.mkdir(parents=True, exist_ok=True)
src = a.video
if re.match(r'https?://', src):
    exe = shutil.which('yt-dlp') or sys.exit('yt-dlp is missing. Run doctor.py, or ask for the file.')
    r = subprocess.run([exe, '--no-playlist', '--no-warnings', '-f', 'bv*[height<=1080]+ba/b[height<=1080]/b', '--merge-output-format', 'mp4', '-o', str(O / 'video.%(ext)s'), src], capture_output=True, text=True)
    got = sorted(O.glob('video.*'))
    if r.returncode or not got:
        sys.exit('The site refused this link: ' + (r.stderr.strip().splitlines() or ['unknown'])[-1][:300] + '\nAsk the person for the file or a screen recording. Do not guess what is in it.')
    src = str(got[0])
c = cv2.VideoCapture(src)
fps, total = c.get(5) or 30, int(c.get(7))
if not c.isOpened() or total < 1:
    sys.exit('Cannot open ' + src)
D, W, H = total / fps, int(c.get(3)), int(c.get(4))
b = min(a.b or D, D)
tw, th = (320, round(320 * H / W)) if W >= H else (200, round(200 * H / W))


def tile(x, t):
    x = cv2.resize(x, (tw, th), interpolation=cv2.INTER_AREA)
    for col, w in (((0, 0, 0), 4), ((255, 255, 255), 1)):
        cv2.putText(x, f'{t:.2f}', (6, 20), 0, .55, col, w)
    return x


def sheets(L, name, cols, rows):
    n = 0
    for i in range(0, len(L), cols * rows):
        p = L[i:i + cols * rows]
        p += [np.zeros_like(p[0])] * (-len(p) % cols)
        cv2.imwrite(str(O / f'{name}-{n:02d}.jpg'), np.vstack([np.hstack(p[j:j + cols]) for j in range(0, len(p), cols)]), [1, 88])
        n += 1
    return n


F, cuts, pairs, prev, prevfull, n, nxt = [], [], [], None, None, 0, a.a
c.set(1, int(a.a * fps))
n = int(a.a * fps)
while n / fps < b:
    ok, x = c.read()
    if not ok:
        break
    t = n / fps
    g = cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2HSV), (64, 64), interpolation=cv2.INTER_AREA).astype(np.int16)
    if prev is not None and (abs(g - prev).max(2) > 40).mean() > a.cut and (not cuts or t - cuts[-1] > .15):
        cuts.append(round(t, 2))
        if len(pairs) < 48:
            pairs += [tile(prevfull, t - 1 / fps), tile(x, t)]
    if t >= nxt:
        F.append(tile(x, t))
        nxt += 1 / a.fps
    prev, prevfull = g, x
    n += 1
s, k = sheets(F, 'sheet', 6 if W >= H else 8, 6 if W >= H else 4), sheets(pairs, 'cuts', 6 if W >= H else 8, 6 if W >= H else 4) if pairs else 0
gaps = np.diff([a.a, *cuts, b])
R = [f'# Watched: {a.video}', f'{W}x{H}, {fps:.0f} fps, {D:.1f} s. Studied {a.a:.1f} to {b:.1f} s at {a.fps:g} frames a second.', '',
     f'Big picture changes: {len(cuts)}. Typical shot {statistics.median(gaps):.1f} s, shortest {min(gaps):.1f}, longest {max(gaps):.1f}.',
     'Counts whole-frame changes only, so fast movement can count as a cut and a small graphic does not. Check against the sheets.', 'Times: ' + ', '.join(map(str, cuts[:80])), '',
     f'Look at every picture before saying you watched it: {s} sheet file(s), {k} cut file(s).']
if not a.no_words:
    w = O / 'words.json'
    r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name('transcribe.py')), src, '--words', str(w)], capture_output=True, text=True)
    if r.returncode == 0 and w.exists():
        L = [q for q in json.loads(w.read_text(encoding='utf-8')) if a.a <= q[1] < b]
        R += ['', f'## Words ({len(L)}, {len(L) / max(b - a.a, .1):.1f} a second)', ' '.join((f'[{q[1]:.0f}s] ' if i % 12 == 0 else '') + q[0] for i, q in enumerate(L))]
    else:
        R += ['', 'No words: ' + ((r.stderr or r.stdout).strip().splitlines() or ['no speech or sound found'])[-1][:200]]
(O / 'watch.md').write_text('\n'.join(R) + '\n', encoding='utf-8')
print('\n'.join(R))
