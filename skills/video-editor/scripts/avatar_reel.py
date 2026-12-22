#!/usr/bin/env python3
"""Avatar reel: green-screen talking clips on a clean studio stage, one giant keyword per line.
  avatar_reel.py join clip1.mp4 clip2.mp4 ... --out joined.mp4    one video, same size and frame rate (then cut the pauses with cut.py)
  avatar_reel.py key joined.mp4 --out PROJECT/public/cutout.webm  remove the green, keep the real floor shadow, add a check picture
  avatar_reel.py new PROJECT                                      a new project with the look and an example edit
  avatar_reel.py check PROJECT                                    dry run: lists problems, renders nothing
Steps, prompts and fields: references/avatar-reels.md. All of this is local and free; making the clips is not."""
import argparse, json, pathlib, shutil, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = ap.add_subparsers(dest='do', required=True)
p = sp.add_parser('join'); p.add_argument('clips', nargs='+'); p.add_argument('--out', required=True); p.add_argument('--size', default='1080x1920'); p.add_argument('--fps', type=float, help='default: the first clip')
p = sp.add_parser('key'); p.add_argument('video'); p.add_argument('--out', required=True); p.add_argument('--floor', type=float, default=.6, help='shadows are kept only below this height, 0 is the top')
p.add_argument('--shadow', type=float, default=.8, help='shadow strength, 0 removes it'); p.add_argument('--start', type=float, default=0); p.add_argument('--seconds', type=float, help='only this many seconds, for a quick test')
for n in ('new', 'check'):
    sp.add_parser(n).add_argument('project')
a = ap.parse_args()
A = pathlib.Path(__file__).resolve().parent.parent / 'assets'


def info(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(f)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'Cannot open {f}')
    d = json.loads(r.stdout)
    v = next((s for s in d['streams'] if s['codec_type'] == 'video'), None) or sys.exit(f'{f} has no picture')
    x, y = map(int, v['avg_frame_rate'].split('/'))
    return int(v['width']), int(v['height']), x / (y or 1), any(s['codec_type'] == 'audio' for s in d['streams']), float(d['format'].get('duration', 0))


if getattr(a, 'out', None) and pathlib.Path(a.out).exists():
    sys.exit(f'{a.out} already exists. Use a new name so nothing is lost.')
if a.do == 'join':
    I = [info(c) for c in a.clips]
    quiet = [c for c, i in zip(a.clips, I) if not i[3]]
    if quiet:
        sys.exit('No sound in: ' + ', '.join(quiet))
    fps, (w, h) = a.fps or I[0][2], a.size.split('x')
    f = ''.join(f'[{n}:v]scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},fps={fps},setsar=1,format=yuv420p[v{n}];[{n}:a]aresample=48000,aformat=channel_layouts=stereo[a{n}];' for n in range(len(I)))
    f += ''.join(f'[v{n}][a{n}]' for n in range(len(I))) + f'concat=n={len(I)}:v=1:a=1[v][a]'
    c = ['ffmpeg', '-v', 'error', *sum((['-i', x] for x in a.clips), []), '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-c:a', 'aac', '-b:a', '256k', a.out]
    if subprocess.run(c).returncode:
        sys.exit('Joining failed')
    t = 0
    for c, i in zip(a.clips, I):
        print(f'{t:7.2f} s  {c}')
        t += i[4]
    print(f'{a.out}: {t:.1f} s. Now transcribe it, then cut.py with --pause 0.3.')
elif a.do == 'key':
    try:
        import cv2
        import numpy as np
    except ImportError:
        sys.exit('opencv or numpy is missing. Run doctor.py.')
    W, H, fps, _, _ = info(a.video)
    c = cv2.VideoCapture(a.video)
    c.set(cv2.CAP_PROP_POS_MSEC, a.start * 1000)
    ok, x = c.read()
    if not ok:
        sys.exit('No picture there')
    f = x.astype(np.float32)
    side = np.concatenate([f[:H // 2, :W // 12].reshape(-1, 3), f[:H // 2, -W // 12:].reshape(-1, 3)])
    bg = np.median(side, 0)
    r0 = (bg[1] - max(bg[0], bg[2])) / max(bg[1], 1)
    if r0 < .25 or bg[1] < 60:
        sys.exit(f'The edges of the picture are not green (they are about #{int(bg[2]):02x}{int(bg[1]):02x}{int(bg[0]):02x}). This needs a plain, bright green background.')
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-crf', '18', '-b:v', '0', '-deadline', 'realtime', '-cpu-used', '6', '-row-mt', '1', '-auto-alt-ref', '0', a.out], stdin=subprocess.PIPE)
    ramp = np.clip((np.linspace(0, 1, H, dtype=np.float32)[:, None] - a.floor) / .06, 0, 1)
    n, last, looks, spill = 0, int((a.seconds or 1e9) * fps), [], []
    while ok and n < last:
        f = x.astype(np.float32)
        G, o = f[..., 1], np.maximum(f[..., 0], f[..., 2])
        q = np.clip(((G - o) / np.maximum(G, 24) / r0 - .3) / .5, 0, 1)
        fg = cv2.erode(1 - q * q * (3 - 2 * q), np.ones((3, 3), np.uint8))
        fg = np.clip((cv2.GaussianBlur(fg, (3, 3), 0) - .06) / .88, 0, 1)
        sh = np.clip((1 - G / bg[1] - .08) / .92, 0, 1) * a.shadow * ramp * (1 - fg) if a.shadow else 0 * fg  # the green got darker there: that is the real shadow
        f[..., 1] = np.minimum(G, o * 1.02)  # no green rim on hair and hands
        al = np.clip(fg + sh, 0, 1)
        out = np.dstack([f * (fg / np.maximum(al, 1e-3))[..., None], al * 255])
        e.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
        if n % max(1, int(fps * 2)) == 0 and len(looks) < 6:
            looks.append(cv2.resize((f * fg[..., None] + (1 - al)[..., None] * 222).clip(0, 255).astype(np.uint8), (W * 480 // H, 480), interpolation=cv2.INTER_AREA))
            spill.append(float(((fg > .1) & (fg < .9)).mean()))
        n += 1
        ok, x = c.read()
    e.stdin.close()
    if e.wait():
        sys.exit('Writing the cut-out failed')
    chk = pathlib.Path(a.out).with_suffix('.check.png')
    cv2.imwrite(str(chk), np.hstack(looks))
    print(f'{a.out}: {n / fps:.1f} s at {fps:g} frames a second. See-through edge pixels: {100 * max(spill):.1f}% (over about 4% means uneven light or something green on the person).')
    print(f'Open {chk} and look at hair, fingers, gaps under the arms and the floor shadow.')
elif a.do == 'new':
    P = pathlib.Path(a.project).expanduser()
    if P.exists():
        sys.exit(f'{P} already exists. Give a new folder name.')
    shutil.copytree(A / 'starter', P, ignore=shutil.ignore_patterns('node_modules'))
    for f in ('edit.json', 'words.json'):
        shutil.copy2(A / 'effects/avatar-reel' / f, P / 'src' / f)
    shutil.copy2(A / 'styles/avatar-stage.json', P / 'src/style.json')
    print(f'Made {P}. Next: avatar_reel.py key JOINED.mp4 --out {P / "public" / "cutout.webm"}, then change src/edit.json.')
else:
    P = pathlib.Path(a.project).expanduser()
    try:
        E, words = (json.loads((P / 'src' / f).read_text(encoding='utf-8')) for f in ('edit.json', 'words.json'))
    except (OSError, ValueError) as e:
        sys.exit(f'Cannot read the project: {e}')
    bad, warn, S = [], [], sorted((s for s in E['scenes'] if s.get('type') == 'stage'), key=lambda s: s['from'])
    said = ' '.join(w[0] for w in words).lower()
    if not (P / 'src/stage.jsx').exists():
        bad.append('src/stage.jsx is missing: this project was made from an older starter')
    if not S:
        bad.append('no stage scenes')
    if not E.get('cutout'):
        warn.append('no presenter yet: set "cutout" in edit.json')
    elif not (P / 'public' / E['cutout']).exists():
        bad.append(f'cut-out not found in public: {E["cutout"]}')
    if len(S) and S[0]['from'] > 0:
        warn.append('the first scene starts after 0, so the video opens empty')
    for x, y in zip(S, S[1:]):
        if y['from'] < x['to'] - 1e-6:
            bad.append(f'scenes at {x["from"]} and {y["from"]} s overlap')
        elif y['from'] > x['to'] + .05:
            warn.append(f'nothing on screen from {x["to"]} to {y["from"]} s')
    for s in S:
        t, k = f'{s["from"]}-{s["to"]} s', s.get('keyword', '')
        if not 0 <= s['from'] < s['to'] <= E['duration'] + 1e-6:
            bad.append(f'{t}: runs outside the video')
        if not k:
            warn.append(f'{t}: no keyword')
        elif len(k) > 11:
            warn.append(f'{t}: "{k}" is long, so it will be small. Pick a shorter word')
        elif k.lower() not in said:
            warn.append(f'{t}: "{k}" is never said in words.json')
        if s.get('items') and s.get('side') not in ('left', 'right'):
            warn.append(f'{t}: has a graphic but no side, so the presenter does not make room')
        for i in s.get('items', []):
            at, x = i.get('at', s['from']), i.get('x', {'left': 25, 'right': 75}.get(s.get('side'), 50))
            if not s['from'] <= at < s['to']:
                bad.append(f'{t}: {i.get("kind")} arrives at {at}, outside its line')
            if (s.get('side') == 'left' and x > 45) or (s.get('side') == 'right' and x < 55):
                warn.append(f'{t}: {i.get("kind")} is not on the {s["side"]} side, so it may cover the person')
            if i.get('src') and not (P / 'public' / i['src']).exists():
                bad.append(f'{t}: picture not found in public: {i["src"]}')
            if i.get('kind') in ('bars', 'line') and 'EXAMPLE' in i.get('source', 'EXAMPLE').upper():
                warn.append(f'{t}: the numbers have no real source yet')
    gaps = [(x[2], y[1]) for x, y in zip(words, words[1:]) if y[1] - x[2] > .3]
    if gaps:
        warn.append(f'{len(gaps)} pauses over 0.3 s, the first at {gaps[0][0]} s: cut them with cut.py')
    print(f'{E["width"]}x{E["height"]}, {E["fps"]} frames a second, {E["duration"]} s, {len(S)} lines, {sum(len(s.get("items", [])) for s in S)} graphics')
    for x in bad:
        print('PROBLEM ', x)
    for x in warn:
        print('look at ', x)
    print(f'{len(bad)} problems, {len(warn)} things to look at. Nothing was rendered.')
    sys.exit(1 if bad else 0)
