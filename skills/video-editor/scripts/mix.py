#!/usr/bin/env python3
"""Build the final sound: voice in front, music and soft effects behind it, finished at -14 LUFS.
  mix.py voice.wav --edit PROJECT/src/edit.json --out mix.wav [--music ambient|pulse|none|/path/track.mp3] [--level -29]
The built-in music and effects are generated here from scratch, so they need no licence.
Use a file with --music only when the person has the right to use that track."""
import argparse, json, pathlib, re, subprocess, sys, tempfile
import numpy as np

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('voice')
ap.add_argument('--edit', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--music', default='ambient')
ap.add_argument('--level', type=float, default=-29, help='music loudness; the voice sits at -16')
ap.add_argument('--fx', type=float, default=-34)
a = ap.parse_args()
SR = 48000
E = json.loads(pathlib.Path(a.edit).read_text(encoding='utf-8'))
D = float(E['duration'])
N = int(D * SR)
rng = np.random.default_rng(7)
tmp = pathlib.Path(tempfile.mkdtemp())


def read(p, ch):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    if r.returncode or not r.stdout:
        sys.exit(f'Cannot read sound from {p}')
    x = np.frombuffer(r.stdout, np.float32).astype(float).reshape(-1, ch).T
    return np.pad(x, ((0, 0), (0, max(0, N - x.shape[1]))))[:, :N]


def save(x, p):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', str(p)], input=x.T.astype(np.float32).tobytes(), check=True)


def lufs(x):
    save(x, tmp / 't.wav')
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(tmp / 't.wav'), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])


def to(x, L):
    return x * 10 ** ((L - lufs(x)) / 20) if np.abs(x).max() > 1e-6 else x


def band(x, lo, hi):
    q = np.fft.rfftfreq(x.shape[-1], 1 / SR) + 1e-6
    return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / q) ** 4) / np.sqrt(1 + (q / hi) ** 4), x.shape[-1])


def add(b, x, t, g=1., pan=0.):
    i = int(t * SR)
    if 0 <= i < N:
        n = min(len(x), N - i)
        b[0, i:i + n] += x[:n] * g * (1 - pan * .5)
        b[1, i:i + n] += x[:n] * g * (1 + pan * .5)


def T(d):
    return np.arange(int(d * SR)) / SR


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


scenes = E.get('scenes', [])
big = [s['from'] for s in scenes if s.get('big')]
mus = np.zeros((2, N))
if a.music in ('ambient', 'pulse'):
    bpm = 68 if a.music == 'ambient' else 100
    b = 60 / bpm
    bar = 4 * b
    chords = [(50, 57, 60, 65, 69), (46, 53, 57, 62, 65), (53, 57, 60, 64, 69), (48, 55, 58, 62, 67)]
    for q in range(int(D / bar) + 1):
        x, c = q * bar, chords[q % 4]
        for m in c[1:]:
            t = T(bar + 1.5)
            e = np.minimum(t / 1.1, 1) ** 1.5 * np.minimum((t[-1] - t) / 1.5, 1).clip(0)
            for det, pan in ((-.003, -.7), (.003, .7)):
                add(mus, .05 * e * sum(np.sin(2 * np.pi * hz(m) * (1 + det) * h * t + m) / h ** 1.7 for h in (1, 2, 3, 4)), max(0, x - .4), 1, pan)
        t = T(bar)
        add(mus, .22 * np.minimum(t / .08, 1) * np.minimum((t[-1] - t) / .2, 1).clip(0) * np.sin(2 * np.pi * hz(c[0] - 12) * t), x)
        for i in range(4 if a.music == 'ambient' else 8):
            t, m = T(2.6), c[1 + (i * 2 + q) % 4] + 12
            add(mus, .12 * np.minimum(t / .015, 1) * np.exp(-t * (1.3 if a.music == 'ambient' else 4)) * (np.sin(2 * np.pi * hz(m) * t) + .3 * np.exp(-t * 3) * np.sin(4 * np.pi * hz(m) * t)), x + i * bar / (4 if a.music == 'ambient' else 8), 1, (-.4, .4)[i % 2])
        for o in ((0, 2.5) if a.music == 'ambient' else (0, 1, 2, 3)):
            t = T(.4)
            add(mus, .5 * np.exp(-t * 9) * np.sin(2 * np.pi * (46 * t + 3 * (1 - np.exp(-t * 25)))), x + o * b)
    for x in big:
        n = int(1.4 * SR)
        add(mus, band(rng.standard_normal(n), 300, 2600) * (np.arange(n) / n) ** 3 * .1, max(0, x - 1.4))
        t = T(2)
        add(mus, .5 * np.exp(-t * 2) * np.sin(2 * np.pi * (41 * t + 4 * (1 - np.exp(-t * 12)))), x)
    mus = np.stack([band(x, 25, 5500) for x in mus])
elif a.music != 'none':
    mus = read(a.music, 2)
f = np.fft.rfftfreq(N, 1 / SR) + 1e-6
dip = 1 - .34 * np.exp(-(np.log2(f / 1900) / .95) ** 2)
fade = np.minimum(np.arange(N) / SR / .6, 1) * np.minimum((D - np.arange(N) / SR) / 1.5, 1)
mus = np.stack([np.fft.irfft(np.fft.rfft(x) * dip, N) for x in mus]) * fade
fx = np.zeros((2, N))
for i, s in enumerate(scenes):
    if s.get('type') == 'stage' and s.get('sound', True):  # keys while the small line types, a soft thump and shimmer on the keyword, pops for graphics, no whoosh
        lead, t0 = s.get('lead', ''), s.get('leadAt', s['from'])
        d = s.get('typing') or min(1, len(lead) * .045)
        for j, c in enumerate(lead):
            if c != ' ':
                t = T(.03)
                add(fx, band(rng.standard_normal(len(t)), 1800, 6500) * np.exp(-t * 260) * .5, t0 + d * j / len(lead), .8 + .3 * rng.random(), (-.15, .15)[j % 2])
        if s.get('keyword'):
            t, at = T(.5), s.get('at', s['from'] + .25)
            add(fx, .55 * np.exp(-t * 16) * np.sin(2 * np.pi * (68 * t + 3 * (1 - np.exp(-t * 40)))), at)
            add(fx, sum(np.sin(2 * np.pi * f * t) for f in (2093, 2637, 3136, 4186)) * np.exp(-t * 9) * np.minimum(t / .03, 1) * .035, at + .03)
        for j, it in enumerate(s.get('items', [])):
            t = T(.09)
            add(fx, .4 * np.exp(-t * 55) * np.sin(2 * np.pi * (420 * t + 1500 * t * t)), it.get('at', s['from'] + .4 + j * .3))
    elif s.get('from', 0) > .2 and s.get('sound', True):
        n = int(.42 * SR)
        u = np.arange(n) / n
        add(fx, band(rng.standard_normal(n), 300, 3200) * np.sin(np.pi * u) ** 2 * .3, s['from'] - .08, .8, (-.3, .3)[i % 2])
    for x in s.get('hits', []):
        t = T(.2)
        add(fx, .5 * np.exp(-t * 24) * np.sin(2 * np.pi * (80 * t + 4 * (1 - np.exp(-t * 50)))), x)
v = to(read(a.voice, 1).repeat(2, 0), -16)
pre = v + to(mus, a.level) + to(fx, a.fx)
g = -14 - lufs(pre)
save(pre, tmp / 'pre.wav')
for _ in range(3):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp / 'pre.wav'), '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=false:attack=3:release=60,aresample={SR}', '-c:a', 'pcm_s24le', a.out], check=True)
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', a.out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    L, pk = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1])
    if abs(L + 14) < .3:
        break
    g += -14 - L
print(f'{a.out}: {L} LUFS, true peak {pk} dBFS, music at {a.level}, voice at -16')
