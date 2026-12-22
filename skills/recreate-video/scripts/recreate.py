#!/usr/bin/env python3
"""Study reference videos frame by frame, then match a rebuilt shot against the original.
  recreate.py intake PROJECT LINK_OR_FILE x5 --story "one short story" --object "one clear object"
  recreate.py sheets PROJECT [--only 2]         every frame at 30 fps on labelled sheets, plus a draft shot list
  recreate.py breakdown PROJECT                 write breakdown.md; fails while any shot has an empty field
  recreate.py compare PROJECT SHOT RENDER --ref 2 --shot 4 --changed "what was fixed"
  recreate.py status PROJECT                    where every shot stands
Free and local. It never logs in, uses cookies or renders a full video. Steps and limits: references/sop.md"""
import argparse, json, pathlib, re, shutil, subprocess, sys, urllib.parse, urllib.request
try:
    import cv2
    import numpy as np
except ImportError:
    sys.exit('Missing a free part. Run: python3 -m pip install opencv-python-headless numpy')

EYES = ['framing', 'camera_move', 'subject', 'action', 'lighting', 'materials', 'text', 'audio', 'transition_in', 'transition_out', 'idea']
BAR = {'position': 3.0, 'size': 8.0, 'zoom': 1.5, 'pan': 1.5, 'frames': 1, 'colour': 8.0, 'worst_colour': 18.0, 'brightness': 5.0}
UNIT = {'position': '% of frame width', 'size': '% of its size', 'zoom': '% a second', 'pan': '% of width a second', 'frames': 'frames',
        'colour': 'average colour distance (Lab)', 'worst_colour': 'worst area, colour distance (Lab)', 'brightness': '% brightness'}
MAX, STALL = 8, 2


def load(p, d=None):
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else d


def save(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,avg_frame_rate,nb_frames,duration:format=duration', '-of', 'json', str(f)], capture_output=True, text=True)
    if r.returncode or not json.loads(r.stdout).get('streams'):
        sys.exit(f'Cannot read {f}')
    j = json.loads(r.stdout)
    s = j['streams'][0]
    a, b = map(int, s['avg_frame_rate'].split('/'))
    return dict(width=s['width'], height=s['height'], fps=round(a / (b or 1), 3), duration=round(float(s.get('duration') or j['format']['duration']), 3))


def frames(f, w, fps=None, t0=0, t1=None):
    """Yield (time, picture) with ffmpeg, so every codec works. fps=None keeps every real frame."""
    i = probe(f)
    h = round(w * i['height'] / i['width'] / 2) * 2
    vf = (f'fps={fps}:round=near,' if fps else '') + f'scale={w}:{h}:flags=area'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(f), '-an', '-vf', vf, *([] if fps else ['-fps_mode', 'passthrough']), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    n, r = 0, fps or i['fps']
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        if n >= round(t0 * r) and (t1 is None or n < round(t1 * r)):
            yield n / r, np.frombuffer(b, np.uint8).reshape(h, w, 3)
        n += 1
        if t1 is not None and n >= round(t1 * r):
            p.kill()
            break
    p.wait()


def rate(fps):
    """Source within 1% of 30: keep every real frame. Anything else: nearest frame at 30 a second."""
    return None if abs(fps - 30) < .3 else 30


def camera(L, r, box=None):
    """How the picture as a whole moves: zoom, pan and roll per second. Follows corners, ignores the caption band and moving objects.
    box = x, y, w, h in % of the frame: look only there, for a shot where a big part moves on its own."""
    if len(L) < 4:
        return dict(zoom=0.0, pan_x=0.0, pan_y=0.0, roll=0.0, sure=0.0)
    step = max(1, round(r / 10))
    G = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in L[::step]]
    h, w = G[0].shape
    m = np.full((h, w), 255, np.uint8)
    m[int(h * .66):int(h * .82)] = 0
    if box:
        x, y, bw, bh = [v / 100 for v in box]
        k = np.zeros_like(m)
        k[int(h * y):int(h * (y + bh)), int(w * x):int(w * (x + bw))] = 255
        m &= k
    M, sure = np.eye(3), []
    for a, b in zip(G, G[1:]):
        p = cv2.goodFeaturesToTrack(a, 300, .01, 7, mask=m)
        if p is None or len(p) < 12:
            sure.append(0)
            continue
        q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None)
        p, q = p[ok[:, 0] == 1], q[ok[:, 0] == 1]
        A, inl = cv2.estimateAffinePartial2D(p, q, ransacReprojThreshold=1.0) if len(p) > 8 else (None, None)
        if A is None:
            sure.append(0)
            continue
        sure.append(float(inl.mean()))
        M = np.vstack([A, [0, 0, 1]]) @ M
    T = (len(G) - 1) * step / r
    c = M @ np.array([w / 2, h / 2, 1])
    return dict(zoom=round((float(np.hypot(M[0, 0], M[1, 0])) - 1) * 100 / T, 2), pan_x=round((c[0] - w / 2) / w * 100 / T, 2), pan_y=round((c[1] - h / 2) / w * 100 / T, 2),
                roll=round(float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))) / T, 2), sure=round(float(np.mean(sure)), 2))


def palette(x, k=5):
    p = cv2.cvtColor(cv2.resize(x, (48, 84), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    cv2.setRNGSeed(1)
    _, l, c = cv2.kmeans(p, k, None, (3, 30, .5), 3, cv2.KMEANS_PP_CENTERS)
    c = cv2.cvtColor(c[np.argsort(-np.bincount(l[:, 0], minlength=k))].astype(np.uint8)[None], cv2.COLOR_LAB2RGB)[0]
    return ['#%02x%02x%02x' % tuple(int(v) for v in q) for q in c]


def joins(X):
    """Where one shot becomes the next: hard cuts, and also whip moves and dissolves, which plain cut detection misses."""
    S = [cv2.resize(x, (36, 64), interpolation=cv2.INTER_AREA)[:42] for x in X]
    B = np.array([cv2.cvtColor(x, cv2.COLOR_BGR2LAB) for x in S]).astype(np.int16)
    D = np.r_[0, np.abs(np.diff(B, axis=0)).max(3).mean((1, 2))]
    H = [cv2.normalize(cv2.calcHist([cv2.cvtColor(x, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [12, 6, 6], [0, 180, 0, 256, 0, 256]), None, 1, 0, cv2.NORM_L1) for x in S]
    G, out = np.convolve(D, np.ones(3) / 3, 'same'), []
    H1 = {i for i in range(4, len(X) - 4) if D[i] > 12 and D[i] > 3 * max(np.median(np.r_[D[max(0, i - 5):i - 1], D[i + 2:i + 6]]), 1)}
    for i in range(4, len(X) - 4):
        hard = i in H1
        if not hard and any(j in H1 for j in range(i - 8, i + 9)):
            continue
        soft = G[i] == G[max(0, i - 9):i + 10].max() and G[i] > 1.5 * np.median(G[max(0, i - 45):i + 46])
        far = cv2.compareHist(H[max(0, i - 9)], H[min(len(X) - 1, i + 9)], cv2.HISTCMP_BHATTACHARYYA)
        if (hard or (soft and far > .3)) and not (out and i - out[-1][0] < 9):
            out.append((i, 'cut' if hard else 'move'))
    return out


def sound(f, W):
    """Level 20 times a second: everything, and only the low end. Separates voice from what plays between the words. It cannot name a tune."""
    def level(extra):
        a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(f), '-vn', '-ac', '1', '-af', extra, '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
        a = a[:len(a) // 800 * 800].reshape(-1, 800)
        return 20 * np.log10(np.sqrt((a ** 2).mean(1)) + 1e-6)
    full, low = level('anull'), level('lowpass=f=90,lowpass=f=90')
    t = np.arange(len(full)) * .05
    voice = np.zeros(len(full), bool)
    for _, a, b in W:
        voice |= (t + .05 > a - .03) & (t < b + .03)
    n = min(len(full), len(low))
    hits = [i * .05 for i in range(2, n) if low[i] > -36 and low[i] - min(low[i - 2:i]) > 9]
    return t, full, voice, hits


def label(x, s, bar=16, scale=.36):
    y = np.zeros((x.shape[0] + bar, x.shape[1], 3), np.uint8)
    y[bar:] = x
    cv2.putText(y, s, (3, bar - 5), 0, scale, (255, 255, 255), 1, cv2.LINE_AA)
    return y


def grid(T, cols):
    T = T + [np.zeros_like(T[0])] * (-len(T) % cols)
    return np.vstack([np.hstack(T[i:i + cols]) for i in range(0, len(T), cols)])


def intake(a):
    P = pathlib.Path(a.project)
    if (P / 'project.json').exists():
        sys.exit(f'{P} already has an intake. Use a new folder.')
    R = []
    for n, s in enumerate(a.refs, 1):
        d = P / 'refs' / f'{n:02d}'
        d.mkdir(parents=True, exist_ok=True)
        e = dict(n=n, source=s, title=None, channel=None, status='ok', note='')
        f = pathlib.Path(s).expanduser()
        if re.match(r'https?://', s):
            if re.search(r'youtu\.?be', s):
                try:
                    o = json.load(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(s, safe=''), timeout=20))
                    e.update(title=o['title'], channel=o['author_name'])
                except Exception as x:
                    e.update(status='link not found', note=f'YouTube answered {x}. Ask for the right link; do not pick another video. Capital I, small l, 0 and O are easy to misread.')
                    R.append(e)
                    continue
            exe = shutil.which('yt-dlp') or sys.exit('yt-dlp is missing. Run: python3 -m pip install yt-dlp   or pass files instead of links.')
            r = subprocess.run([exe, '--no-playlist', '--no-warnings', *(['--js-runtimes', 'node'] if shutil.which('node') else []), '-f', 'bv*[height<=1920]+ba/b', '--merge-output-format', 'mp4', '--write-info-json', '-o', str(d / 'video.%(ext)s'), s], capture_output=True, text=True)
            j = load(d / 'video.info.json', {})
            e.update(title=j.get('title') or e['title'], channel=j.get('channel') or j.get('uploader') or e['channel'])
            f = d / 'video.mp4'
            if not f.exists():
                e.update(status='no video', note=((r.stderr.strip().splitlines() or ['refused'])[-1])[:220] + ' Ask for the file or a screen recording.')
                R.append(e)
                continue
        elif not f.exists():
            e.update(status='no video', note='file not found')
            R.append(e)
            continue
        i = probe(f)
        g = np.gcd(i['width'], i['height'])
        e.update(i, file=str(f.resolve()), title=e['title'] or f.stem, aspect=f"{i['width'] // g}:{i['height'] // g}",
                 frames_kept='every real frame' if rate(i['fps']) is None else f"nearest frame at 30 a second from {i['fps']}")
        R.append(e)
    save(P / 'project.json', dict(story=a.story, object=a.object, refs=R, bar=BAR, skip=[], max_passes=MAX))
    for e in R:
        print(f"{e['n']}. {e['status']:<14} {e['title'] or '?'} | {e['channel'] or '?'} | {e.get('duration', '?')} s | {e.get('aspect', '?')} | {e.get('fps', '?')} fps  {e['note']}")
    print('' if a.story and a.object else 'Still needed: one short story and one clear object to explain.')


def refs(P, only=None):
    for e in (load(P / 'project.json') or sys.exit('Run intake first.'))['refs']:
        if e.get('file') and (not only or e['n'] in only):
            yield e, P / 'refs' / f"{e['n']:02d}"


def sheets(a):
    P = pathlib.Path(a.project)
    for e, d in refs(P, a.only):
        r = rate(e['fps'])
        hz = r or e['fps']
        old = load(d / 'shots.json', {})
        L = list(frames(e['file'], 216, r))
        (d / 'sheets').mkdir(parents=True, exist_ok=True)
        for k in range(0, len(L), 60):
            T = [label(cv2.resize(x, (108, round(108 * x.shape[0] / x.shape[1])), interpolation=cv2.INTER_AREA), f'f{k + i:04d} {t:.2f}s') for i, (t, x) in enumerate(L[k:k + 60])]
            cv2.imwrite(str(d / 'sheets' / f'sheet-{k // 60:03d}.jpg'), grid(T, 12), [1, 88])
        J = joins([x for _, x in L])
        if J:
            T = [label(cv2.resize(L[min(max(i + o, 0), len(L) - 1)][1], (108, 192), interpolation=cv2.INTER_AREA), f'f{min(max(i + o, 0), len(L) - 1)}' + (f' {kind}' if o == 0 else '')) for i, kind in J for o in (-9, -5, -1, 0, 1, 5, 9)]
            for k in range(0, len(T), 98):
                cv2.imwrite(str(d / f'joins-{k // 98:02d}.jpg'), grid(T[k:k + 98], 14), [1, 90])
        cuts = [i for i, _ in J]
        hand = old.get('cuts_by_hand')
        if e['n'] in (a.only or []) and a.cuts:
            hand = None if a.cuts == 'auto' else sorted(int(c) for c in a.cuts.split(','))
        cuts = cuts if hand is None else hand
        E = [0, *cuts, len(L)]
        W, S, T = load(d / 'words.json', []), [], []
        st, sl, sv, hits = sound(e['file'], W)
        keep = {s['start_frame']: s for s in old.get('shots', [])}
        for n, (i, j) in enumerate(zip(E, E[1:]), 1):
            X = [x for _, x in L[i:j]]
            m = X[len(X) // 2]
            s = dict(shot=n, start_frame=i, end_frame=j - 1, start=round(i / hz, 3), end=round(j / hz, 3), duration=round((j - i) / hz, 3), measured_camera=camera(X, hz),
                     brightness=round(float(cv2.cvtColor(m, cv2.COLOR_BGR2LAB)[..., 0].mean()) / 2.55, 1), colours=palette(m), words=' '.join(q[0] for q in W if i / hz <= q[1] < j / hz))
            q = (st >= i / hz) & (st < j / hz)
            s['sound'] = dict(voice_db=round(float(np.median(sl[q & sv])), 1) if (q & sv).any() else None, between_words_db=round(float(np.median(sl[q & ~sv])), 1) if (q & ~sv).any() else None,
                              low_hits=[round(h, 2) for h in hits if i / hz <= h < j / hz])
            s.update({k: keep.get(i, {}).get(k, '') for k in EYES})
            S.append(s)
            T += [label(X[int(q * (len(X) - 1))], f"shot {n}  f{i + int(q * (len(X) - 1)):04d}  {(i + int(q * (len(X) - 1))) / hz:.2f}s", 18, .42) for q in (0, .5, 1)]
        for k in range(0, len(T), 24):
            cv2.imwrite(str(d / f'shots-{k // 24:02d}.jpg'), grid(T[k:k + 24], 9 if len(T) > 9 else 3), [1, 90])
        save(d / 'shots.json', dict(ref=e['n'], title=e['title'], frame_rate=hz, sampling=e['frames_kept'], frames=len(L), cuts_by_hand=hand, shots=S))
        print(f"{e['n']}. {len(L)} frames on {-(-len(L) // 60)} sheets, {len(S)} shots, typical {np.median([s['duration'] for s in S]):.2f} s. {e['frames_kept']}")
    print('joins-*.jpg shows each place where the shot may change (cut, whip move or dissolve). Look at them, shots-*.jpg and the sheets, then fill in the empty fields in shots.json. Fix wrong cuts first, with --only N --cuts f1,f2,... (remembered next time; --cuts auto goes back).')


def breakdown(a):
    P, bad, O = pathlib.Path(a.project), 0, ['# Shot-by-shot breakdown', '']
    for e in load(P / 'project.json')['refs']:
        O += [f"## {e['n']}. {e['title'] or e['source']}", f"{e['source']} | {e['channel']} | {e.get('duration', 'unknown')} s | {e.get('width', '?')}x{e.get('height', '?')} | {e.get('fps', '?')} fps, {e.get('frames_kept', '')}", '']
        S = load(P / 'refs' / f"{e['n']:02d}" / 'shots.json')
        if not S:
            O += [f"**Not studied: {e['status']}.** {e['note']}", '']
            continue
        O += ['| Shot | Time (s) | Length | ' + ' | '.join(k.replace('_', ' ') for k in EYES) + ' | measured camera | main colours |', '|' + '---|' * (len(EYES) + 5)]
        for s in S['shots']:
            miss = [k for k in EYES if not str(s.get(k, '')).strip()]
            bad += len(miss)
            c = s['measured_camera']
            O.append(f"| {s['shot']} | {s['start']:.2f}-{s['end']:.2f} | {s['duration']:.2f} | " + ' | '.join(str(s.get(k) or '**EMPTY**').replace('|', '/') for k in EYES)
                     + f" | zoom {c['zoom']:+.1f}%/s, pan {c['pan_x']:+.1f}/{c['pan_y']:+.1f}%/s, roll {c['roll']:+.1f}°/s (sure {c['sure']:.0%}) | {' '.join(s['colours'][:4])} |")
        O.append('')
    (P / 'breakdown.md').write_text('\n'.join(O) + '\n', encoding='utf-8')
    print(P / 'breakdown.md', '' if not bad else f'{bad} empty fields. Look at the frames and fill them; do not guess.')
    sys.exit(1 if bad else 0)


def compare(a):
    P = pathlib.Path(a.project)
    pj = load(P / 'project.json')
    bar, top, skip = {**BAR, **pj.get('bar', {})}, pj.get('max_passes', MAX), pj.get('skip', [])
    e, d = next(refs(P, [a.ref]), (None, None))
    if not e:
        sys.exit('That reference has no video, so nothing can be matched against it.')
    s = next((x for x in load(d / 'shots.json')['shots'] if x['shot'] == a.shot), None) or sys.exit('No such shot.')
    t0, t1 = s['start'] + a.at, min(s['end'], s['start'] + a.at + (a.length or 1e9))
    D = P / 'match' / a.name
    log = load(D / 'log.json', [])
    if len(log) >= top and not a.more:
        sys.exit(f'{top} passes used. Stop and show the person the best pass, what is still off and what it would take. Go on only with their yes (--more).')
    r = rate(e['fps'])
    A = [x for _, x in frames(e['file'], 360, r, t0, t1)]
    hz = r or e['fps']
    B = [x for _, x in frames(a.render, 360, None if abs(probe(a.render)['fps'] - hz) < .3 else hz)]
    if not A or not B:
        sys.exit('No frames to compare.')
    B = [cv2.resize(x, A[0].shape[1::-1], interpolation=cv2.INTER_AREA) if x.shape != A[0].shape else x for x in B]
    N, v = min(len(A), len(B)), {'frames': abs(len(A) - len(B))}
    ca, cb = camera(A, hz, a.track), camera(B, hz, a.track)
    v['zoom'] = abs(ca['zoom'] - cb['zoom'])
    v['pan'] = float(np.hypot(ca['pan_x'] - cb['pan_x'], ca['pan_y'] - cb['pan_y']))
    unsure = min(ca['sure'], cb['sure']) < .3
    if unsure:
        del v['zoom'], v['pan']
    Q = [round(q * (N - 1)) for q in (0, .25, .5, .75, 1)]
    cells, light, maps = [], [], []
    lab = lambda x: cv2.cvtColor(x.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)
    for i in Q:
        x, y = lab(A[i]), lab(B[i])
        c = np.linalg.norm(cv2.resize(x, (6, 10), interpolation=cv2.INTER_AREA) - cv2.resize(y, (6, 10), interpolation=cv2.INTER_AREA), axis=2)
        cells.append(c)
        light.append(abs(float(x[..., 0].mean() - y[..., 0].mean())))
        maps.append(cv2.applyColorMap(cv2.resize(np.clip(c * 6, 0, 255).astype(np.uint8), A[0].shape[1::-1], interpolation=cv2.INTER_NEAREST), cv2.COLORMAP_INFERNO))
    v['colour'], v['worst_colour'], v['brightness'] = float(np.mean(cells)), float(np.mean(cells, 0).max()), max(light)
    boxes = load(D / 'boxes.json', {})
    if boxes and (D / 'boxes.json').stat().st_mtime < pathlib.Path(a.render).stat().st_mtime:
        print('  boxes.json is older than this render, so it is ignored. Measure this render again.')
        boxes = {}
    off = []
    for k, b in boxes.items():  # {"name": {"ref": [[frame, x, y, w, h], ...], "render": [...]}}, in % of the frame; frame 0 = first compared frame
        if [x[0] for x in b.get('ref', [])] != [x[0] for x in b.get('render', [])] or len(b.get('ref', [])) < 3:
            sys.exit(f'{k}: measure the same frames in both videos, at least 3.')
        for p, q in zip(b['ref'], b['render']):
            w, h = A[0].shape[1::-1]
            off.append((float(np.hypot(p[1] + p[3] / 2 - q[1] - q[3] / 2, (p[2] + p[4] / 2 - q[2] - q[4] / 2) * h / w)), max(abs(q[3] / p[3] - 1), abs(q[4] / p[4] - 1)) * 100, k, p[0]))
    if off:
        v['position'], v['size'] = max(o[0] for o in off), max(o[1] for o in off)
    v = {k: round(float(x), 2) for k, x in v.items()}
    miss = {k: round(v[k] / max(bar[k], 1e-6), 2) for k in v}
    fail = sorted((k for k in v if v[k] > bar[k] and k not in skip), key=lambda k: -miss[k])
    n = len(log) + 1
    F = D / f'pass-{n:02d}'
    F.mkdir(parents=True, exist_ok=True)
    if pathlib.Path(a.render).resolve() != (F / pathlib.Path(a.render).name).resolve():
        shutil.copy2(a.render, F / pathlib.Path(a.render).name)
    rows = []
    for tag, L in (('original', [A[i] for i in Q]), (f'pass {n}', [B[i] for i in Q]), ('difference', maps)):
        rows.append(np.hstack([label(x, f'{tag}  +{i / hz:.2f}s  f{i}', 24, .55) for i, x in zip(Q, L)]))
    cv2.imwrite(str(F / 'side-by-side.jpg'), np.vstack(rows), [1, 90])
    if boxes:  # draw the boxes, so a wrong measurement can be seen
        T, I = [], sorted({q[0] for b in boxes.values() for q in b['ref'] if q[0] < N})
        for tag, L in (('ref', A), ('render', B)):
            for i in I:
                x = L[i].copy()
                h, w = x.shape[:2]
                for b in boxes.values():
                    for q in b[tag]:
                        if q[0] == i:
                            cv2.rectangle(x, (round(q[1] * w / 100), round(q[2] * h / 100)), (round((q[1] + q[3]) * w / 100), round((q[2] + q[4]) * h / 100)), (0, 255, 255), 1)
                T.append(label(x, f'{tag}  f{i}', 24, .55))
        cv2.imwrite(str(F / 'boxes.jpg'), grid(T, len(I)), [1, 90])
        save(F / 'boxes.json', boxes)
    need = [k for k in BAR if k not in v and k not in skip]
    log.append(dict(name=n, changed=a.changed, measured=v, times_over_bar=miss, failing=fail, score=round(sum(max(miss[k] - 1, 0) for k in miss if k not in skip), 2), camera_original=ca, camera_render=cb,
                    worst_box=max(off)[2:] if off else None, not_measured=need, ref=a.ref, shot=a.shot, render=str(pathlib.Path(a.render).name)))
    save(D / 'log.json', log)
    O = [f'# Match log: {a.name}', f"Original: reference {a.ref}, shot {a.shot}, {t0:.2f}-{t1:.2f} s. Numbers are the gap to the original; the bar is the most allowed.", '',
         '| Pass | What changed | ' + ' | '.join(f'{k} (max {bar[k]:g})' for k in BAR) + ' | Still off, worst first |', '|' + '---|' * (len(BAR) + 3)]
    O += [f"| {l['name']} | {l['changed']} | " + ' | '.join(str(l['measured'].get(k, 'not measured')) for k in BAR) + f" | {', '.join(l['failing']) or 'nothing'} |" for l in log]
    O += ['', 'Units: ' + '; '.join(f'{k} = {u}' for k, u in UNIT.items()) + '.']
    (D / 'log.md').write_text('\n'.join(O) + '\n', encoding='utf-8')
    for k in BAR:
        print(f"  {'off' if k in skip else '-- ' if k not in v else 'FIX' if k in fail else 'ok '} {k:<13} {v.get(k, 'not measured')}  (max {bar[k]:g} {UNIT[k]})")
    if unsure:
        print('  Zoom and pan could not be measured: too few steady corners, or parts moving on their own. Try --track on a steady area, or agree to judge them by eye ("skip" in project.json).')
    best = min(log, key=lambda l: l['score'])
    if fail or need:
        print(f"Pass {n} of {top}: NOT matched. " + (f"Fix first: {fail[0]}." if fail else 'Not measured: ' + ', '.join(need) + '.'))
        if len(log) > STALL and all(l['score'] > best['score'] * .95 for l in log[-STALL:]) and best not in log[-STALL:]:
            print(f"No real gain in {STALL} passes (best is pass {best['name']}). Stop and ask the person: accept it, relax the bar, or simplify the shot.")
    else:
        print(f'Pass {n} of {top}: inside every number' + (f" ({', '.join(skip)} agreed not to count)" if skip else '') + f'. Now look at {F / "side-by-side.jpg"} and check the parts numbers miss: shapes, materials, words, how it moves.')
    print(F / 'side-by-side.jpg')


def status(a):
    P = pathlib.Path(a.project)
    for l in sorted((P / 'match').glob('*/log.json')):
        L = load(l)
        b = min(L, key=lambda x: x['score'])
        print(f"{l.parent.name}: {len(L)} passes, best is pass {b['name']}, " + ('inside the bar' if not b['failing'] and not b['not_measured'] else 'still off: ' + ', '.join(b['failing'] + b['not_measured'])))


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = ap.add_subparsers(dest='do', required=True)
p = sp.add_parser('intake'); p.add_argument('project'); p.add_argument('refs', nargs='+'); p.add_argument('--story', default=''); p.add_argument('--object', default=''); p.set_defaults(f=intake)
p = sp.add_parser('sheets'); p.add_argument('project'); p.add_argument('--only', type=int, nargs='*'); p.add_argument('--cuts'); p.set_defaults(f=sheets)
p = sp.add_parser('breakdown'); p.add_argument('project'); p.set_defaults(f=breakdown)
p = sp.add_parser('compare'); p.add_argument('project'); p.add_argument('name'); p.add_argument('render'); p.add_argument('--ref', type=int, required=True); p.add_argument('--shot', type=int, required=True)
p.add_argument('--at', type=float, default=0, help='seconds into the shot'); p.add_argument('--length', type=float); p.add_argument('--track', type=float, nargs=4, metavar=('X', 'Y', 'W', 'H'), help='measure the camera only here, in %% of the frame'); p.add_argument('--changed', default='first try'); p.add_argument('--more', action='store_true'); p.set_defaults(f=compare)
p = sp.add_parser('status'); p.add_argument('project'); p.set_defaults(f=status)
a = ap.parse_args()
a.f(a)
