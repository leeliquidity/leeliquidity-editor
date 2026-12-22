#!/usr/bin/env python3
"""Cut dead silence, filler words and repeated takes, without clipping a word.
  cut.py raw.mp4 --plan cuts.json --words words.json       find the cuts and list them, change nothing
  cut.py raw.mp4 --apply cuts.json --out clean-v1.mp4      make the video from the plan
A short from a long video: add --part 62.5-95 to --plan, and only those seconds are kept.
Speed: --style calm (pauses over 0.5 s), natural (0.28 s, the default), tight (0.18 s). Or set --pause and --keep.
Silence is measured in the sound itself, because speech-to-text times stretch over pauses.
Fillers and repeats need --words from transcribe.py. They are listed as "ask" and only cut once "do" is true in the plan."""
import argparse, json, os, pathlib, re, subprocess, sys, tempfile, wave

try:
    import numpy as np
except ImportError:
    sys.exit('numpy is missing. Run doctor.py.')
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('video')
ap.add_argument('--plan')
ap.add_argument('--apply')
ap.add_argument('--out')
ap.add_argument('--words')
ap.add_argument('--style', choices=['calm', 'natural', 'tight'], default='natural')
ap.add_argument('--pause', type=float, help='cut silences longer than this many seconds')
ap.add_argument('--keep', type=float, help='seconds of air left on each side of a cut')
ap.add_argument('--part', help='keep only this part, e.g. 62.5-95 (seconds): for pulling a short out of a long video')
ap.add_argument('--fillers', default='um,uh,umm,uhh,uhm,er,erm,hmm,mm')
a = ap.parse_args()
if bool(a.plan) == bool(a.apply) or (a.apply and not a.out):
    sys.exit('Use --plan FILE to look first, then --apply FILE --out NEW.mp4')
SR = 48000


def run(*c, **k):
    r = subprocess.run(c, capture_output=True, **k)
    if r.returncode:
        sys.exit((r.stderr if isinstance(r.stderr, str) else r.stderr.decode(errors='ignore'))[-600:])
    return r.stdout


P = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', a.video))
v = next((s for s in P['streams'] if s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic')), None)
if not any(s['codec_type'] == 'audio' for s in P['streams']):
    sys.exit('This file has no sound, so there is no silence to find.')
n, d = map(int, (v['avg_frame_rate'] if v and v['avg_frame_rate'] != '0/0' else '100/1').split('/'))
fps, dur = n / d, float(P['format']['duration'])
# the audio is lined up with the picture's own start, so nothing drifts
snd = np.frombuffer(run('ffmpeg', '-v', 'error', '-i', a.video, '-vn', '-af', 'aresample=async=1:first_pts=0', '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'), dtype=np.int16).reshape(-1, 2)

if a.plan:
    pause = a.pause or {'calm': .5, 'natural': .28, 'tight': .18}[a.style]
    keep = a.keep if a.keep is not None else {'calm': .16, 'natural': .1, 'tight': .06}[a.style]
    if keep * 2 >= pause:
        sys.exit('--keep must be less than half of --pause')
    H = SR // 100
    m = snd[:len(snd) // H * H].astype(np.float32).mean(1).reshape(-1, H)
    db = 20 * np.log10(np.sqrt((m ** 2).mean(1)) / 32768 + 1e-6)
    db = np.convolve(db, np.ones(3) / 3, 'same')
    lo, hi = np.percentile(db, 5), np.percentile(db, 90)
    if hi - lo < 12:
        print('Careful: speech and background are nearly as loud (music or noise under the voice?). Clean the voice first or check every cut by ear.')
    thr = min(max(lo + .35 * (hi - lo), hi - 32), hi - 10)
    quiet, cuts, i = db < thr, [], 0
    while i < len(quiet):
        j = i
        while j < len(quiet) and quiet[j] == quiet[i]:
            j += 1
        if quiet[i] and (j - i) / 100 > pause:
            s, e = i / 100 + (keep if i else 0), j / 100 - (keep if j < len(quiet) else 0)
            if i == 0:
                e = max(0, j / 100 - max(keep, .1))
            if j == len(quiet):
                s, e = min(dur, i / 100 + max(keep, .3)), dur
            if e - s > .04:
                cuts.append({'from': round(s, 3), 'to': round(e, 3), 'why': f'silence {(j - i) / 100:.2f} s', 'do': True})
        i = j
    if a.words:
        W = json.loads(pathlib.Path(a.words).read_text(encoding='utf-8'))
        B = [re.sub(r"[^\w']", '', w[0].lower()) for w in W]
        F = set(a.fillers.split(','))
        cuts += [{'from': w[1], 'to': w[2], 'why': f'filler "{w[0]}"', 'do': False} for w, b in zip(W, B) if b in F]
        i = 0
        while i < len(B) - 6:  # the same 3+ words said again soon after: usually a retake, the last one is usually best
            hit = next((j for j in range(i + 3, min(i + 40, len(B) - 2)) if B[i:i + 3] == B[j:j + 3] and W[j][1] - W[i][1] < 20), None)
            if hit:
                cuts.append({'from': W[i][1], 'to': W[hit][1], 'why': 'said again: "' + ' '.join(w[0] for w in W[i:hit])[:160] + '"', 'do': False})
                i = hit
            else:
                i += 1
    if a.part:
        p0, p1 = (float(x) for x in a.part.split('-'))
        cuts = [c for c in cuts if c['from'] >= p0 and c['to'] <= p1]
        cuts += [{'from': 0, 'to': round(p0, 3), 'why': 'before the part', 'do': True}] * (p0 > 0) + [{'from': round(p1, 3), 'to': round(dur, 3), 'why': 'after the part', 'do': True}] * (p1 < dur)
    cuts.sort(key=lambda c: c['from'])
    pathlib.Path(a.plan).write_text(json.dumps({'video': os.path.basename(a.video), 'seconds': round(dur, 2), 'cuts': cuts}, ensure_ascii=False, indent=1), encoding='utf-8')
    on = [c for c in cuts if c['do']]
    on_all = on
    on = [c for c in on if c['why'].startswith('silence')]
    print(f"{len(on)} silences, {sum(c['to'] - c['from'] for c in on):.1f} s of dead air in {dur:.1f} s -> about {dur - sum(c['to'] - c['from'] for c in on_all):.1f} s")
    for c in cuts:
        if not c['do']:
            print(f"  ask  {c['from']:.2f}-{c['to']:.2f}  {c['why']}")
    print(f'Plan saved to {a.plan}. Nothing has been cut yet.')
    sys.exit()

out = pathlib.Path(a.out)
if out.exists():
    sys.exit(f'{out} already exists. Use a new name, versions are never overwritten.')
plan = json.loads(pathlib.Path(a.apply).read_text(encoding='utf-8'))
if abs(plan['seconds'] - dur) > .05:
    sys.exit('This plan was made for a different video.')
N = int(min(dur, len(snd) / SR) * fps)
on = np.ones(N, bool)
for c in plan['cuts']:
    if c['do']:
        on[int(np.ceil(c['from'] * fps)):int(c['to'] * fps)] = False
edge = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0]))
keepers = [(int(s), int(e)) for s, e in zip(edge[::2], edge[1::2])]
if not keepers:
    sys.exit('The plan removes everything.')
f = int(.005 * SR)
ramp = np.linspace(0, 1, f)[:, None]
parts = []
for s, e in keepers:  # 5 ms fades stop clicks at the joins
    x = snd[round(s / fps * SR):round(e / fps * SR)].astype(np.float32)
    if len(x) > 2 * f:
        x[:f] *= ramp
        x[-f:] *= ramp[::-1]
    parts.append(x)
with tempfile.TemporaryDirectory() as t:
    wav, script = os.path.join(t, 'a.wav'), os.path.join(t, 'f.txt')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes(np.concatenate(parts).astype(np.int16).tobytes())
    if v:
        pathlib.Path(script).write_text(f"[0:v]fps={n}/{d},select='{'+'.join(f'between(n,{s},{e - 1})' for s, e in keepers)}',setpts=N/({n}/{d})/TB[v]")
        flag = ['-/filter_complex', script] if int(re.search(r'version n?(\d+)', subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True).stdout + 'version 7')[1]) >= 7 else ['-filter_complex_script', script]
        run('ffmpeg', '-v', 'error', '-i', a.video, '-i', wav, *flag, '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', str(out))
    else:
        run('ffmpeg', '-v', 'error', '-i', wav, str(out))
print(f'{out}: {on.sum() / fps:.1f} s, was {dur:.1f} s, {len(keepers) - 1} joins.')
print('Now run transcribe.py on it with --compare and the words from the original, and listen to the joins.')
