#!/usr/bin/env python3
"""Check a finished video before showing it to anyone.
  qc.py final-v1.mp4 --duration 131.0 [--sheet sheet.png]
Finds wrong length, broken frames, black or frozen parts, bad loudness and scrambled single frames,
and makes a sheet of 24 frames that must be opened and looked at."""
import argparse, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2
import numpy as np

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('file')
ap.add_argument('--duration', type=float)
ap.add_argument('--sheet')
ap.add_argument('--lufs', type=float, default=-14)
a = ap.parse_args()
bad = []


def ff(*c):
    return subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', a.file, *c, '-f', 'null', '-'], capture_output=True, text=True).stderr


def say(ok, name, info):
    print(f"{'pass' if ok else 'LOOK'}  {name}: {info}")
    if not ok:
        bad.append(name)


p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', a.file], capture_output=True, text=True).stdout or '{}')
V = next((s for s in p.get('streams', []) if s['codec_type'] == 'video'), None) or sys.exit('No picture in this file')
A = next((s for s in p['streams'] if s['codec_type'] == 'audio'), None)
d = float(p['format']['duration'])
with ThreadPoolExecutor(3) as ex:
    j = [ex.submit(ff, *c) for c in (('-an', '-vf', 'blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0005:d=1.5'), ('-vn', '-af', 'ebur128=peak=true'), ('-xerror',))]
    vis, aud, dec = [x.result() for x in j]
say(True, 'format', f"{V['width']}x{V['height']} {V['codec_name']} {V.get('pix_fmt')} {V['r_frame_rate']} fps, {d:.2f} s, {int(p['format']['size']) / 1e6:.0f} MB")
if a.duration:
    say(abs(d - a.duration) < .15, 'length', f'{d:.2f} s, expected {a.duration:.2f} s')
err = [l for l in dec.splitlines() if re.search(r'error|invalid|corrupt', l, re.I)]
say(not err, 'decodes cleanly', err[:2] or 'yes')
b = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', vis)
say(not b, 'black parts', b or 'none')
fz = re.findall(r'freeze_start: ([\d.]+)', vis)
say(not fz, 'frozen parts', [f'{float(x):.1f}s' for x in fz] or 'none')
if A:
    L, pk = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', aud)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', aud)[-1])
    say(abs(L - a.lufs) <= 1 and pk <= -.9, 'loudness', f'{L} LUFS (goal {a.lufs}), true peak {pk} dBFS')
else:
    say(False, 'sound', 'there is no audio track')
c = cv2.VideoCapture(a.file)
W, n, hits, shots = [], 0, [], []
total, fps = max(1, int(c.get(7))), c.get(5) or 30
want = {int((i + .5) * total / 24) for i in range(24)}
while True:
    ok, x = c.read()
    if not ok:
        break
    if n in want:
        s = cv2.resize(x, (int(270 * x.shape[1] / x.shape[0]), 270))
        cv2.putText(s, f'{n / fps:.1f}s', (8, 24), 0, .7, (0, 0, 0), 4)
        cv2.putText(s, f'{n / fps:.1f}s', (8, 24), 0, .7, (255, 255, 255), 1)
        shots.append(s)
    W.append(cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), (240, 240), interpolation=cv2.INTER_AREA).astype(np.int16))
    for k in (1, 2, 3):
        if len(W) >= k + 2:
            p0, m, p1 = W[-k - 2], W[-k - 1], W[-1]
            if ((np.minimum(abs(m - p0), abs(m - p1)) > 30) & (abs(p0 - p1) < 14)).mean() > .1:
                hits.append(round((n - k) / fps, 2))
                break
    W = W[-5:]
    n += 1
say(not hits, 'scrambled single frames', f'open these moments: {sorted(set(hits))[:12]}' if hits else 'none')
if a.sheet and shots:
    shots += [np.zeros_like(shots[0])] * (-len(shots) % 6)
    cv2.imwrite(a.sheet, np.vstack([np.hstack(shots[i:i + 6]) for i in range(0, len(shots), 6)]))
    print('Now open and look at', a.sheet)
print('\nLOOK marks something to open and judge by eye, not proof of a fault.' if bad else '\nAll automatic checks pass. The frames and the sound still need a person.')
sys.exit(bool(bad))
