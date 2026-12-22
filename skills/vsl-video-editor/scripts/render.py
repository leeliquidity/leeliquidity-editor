#!/usr/bin/env python3
"""Render a project made from assets/starter, in parallel pieces, then join it with the finished sound.
  render.py PROJECT --still 1.5,4,9 --out check.png           quick look at single moments on one sheet
  render.py PROJECT --from 0 --to 12 --out test.mp4           short test window
  render.py PROJECT --audio mix.wav --out final-v1.mp4        the whole video
Each piece uses one browser tab: several tabs in one browser sometimes scramble single frames."""
import argparse, json, math, os, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('project')
ap.add_argument('--out', required=True)
ap.add_argument('--audio')
ap.add_argument('--still')
ap.add_argument('--from', dest='a', type=float, default=0)
ap.add_argument('--to', dest='b', type=float)
ap.add_argument('--jobs', type=int, default=max(1, min(4, (os.cpu_count() or 2) - 1)))
ap.add_argument('--crf', type=int, default=16)
ap.add_argument('--browser', help='path to Chrome, if Remotion should not use its own')
a = ap.parse_args()
P, out = pathlib.Path(a.project).resolve(), pathlib.Path(a.out).resolve()
if out.exists() and not a.still:
    sys.exit(f'{out.name} already exists. Use a new version name so no version is ever lost.')
E = json.loads((P / 'src' / 'edit.json').read_text(encoding='utf-8'))
fps = E['fps']
npx = shutil.which('npx') or sys.exit('Node.js is missing. Run doctor.py.')
if not (P / 'node_modules').exists():
    print('First run: installing Remotion into this project')
    if subprocess.run([shutil.which('npm'), 'install', '--no-fund', '--no-audit', '--loglevel=error'], cwd=P).returncode:
        sys.exit('npm install failed')
opts = ['--log=error'] + ([f'--browser-executable={a.browser}', '--chrome-mode=chrome-for-testing'] if a.browser else [])


def run(*c):
    r = subprocess.run([npx, 'remotion', *c], cwd=P, capture_output=True, text=True)
    if r.returncode:
        sys.exit((r.stderr or r.stdout)[-2500:])


with tempfile.TemporaryDirectory(dir=P) as T:
    T = pathlib.Path(T)
    if not a.browser:
        run('browser', 'ensure', '--log=error')
    run('bundle', 'src/index.jsx', f'--out-dir={T / "bundle"}', '--log=error')
    if a.still:
        times = [float(x) for x in a.still.split(',')]
        with ThreadPoolExecutor(a.jobs) as ex:
            list(ex.map(lambda i: run('still', str(T / 'bundle'), 'Edit', str(T / f's{i:03d}.png'), f'--frame={round(times[i] * fps)}', *opts), range(len(times))))
        c = min(3, len(times))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(T / 's%03d.png'), '-vf', f'scale=640:-2,tile={c}x{math.ceil(len(times) / c)}:padding=6', '-frames:v', '1', str(out)], check=True)
        print(out)
        sys.exit()
    f0, f1 = round(a.a * fps), round((a.b or E['duration']) * fps) - 1
    n = max(1, min(a.jobs * 3, math.ceil((f1 - f0 + 1) / (fps * 2))))
    cut = [f0 + (f1 + 1 - f0) * i // n for i in range(n + 1)]

    def seg(i):
        run('render', str(T / 'bundle'), 'Edit', str(T / f'{i:03d}.mp4'), f'--frames={cut[i]}-{cut[i + 1] - 1}', '--concurrency=1', f'--crf={a.crf}', '--muted', '--color-space=bt709', *opts)
        print(f'piece {i + 1} of {n} done', flush=True)

    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(seg, range(n)))
    (T / 'l.txt').write_text(''.join(f"file '{i:03d}.mp4'\n" for i in range(n)))
    snd = a.audio or (P / 'public' / E['video'] if E.get('video') else None)
    c = ['ffmpeg', '-v', 'error', '-f', 'concat', '-i', str(T / 'l.txt')]
    if snd:
        c += ['-ss', str(f0 / fps), '-i', str(snd), '-map', '0:v', '-map', '1:a?', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str((f1 + 1 - f0) / fps)]
    if subprocess.run([*c, '-c:v', 'copy', '-movflags', '+faststart', str(out)]).returncode:
        sys.exit('Joining failed')
print(out, f'{(f1 + 1 - f0) / fps:.1f} s')
