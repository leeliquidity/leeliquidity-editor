#!/usr/bin/env python3
"""Check a clip coming in, or a finished file going out, for the faults that spoil an upload.
  probe.py clip.mov                 report only, change nothing
  probe.py clip.mov --fix           write clip-fixed.mp4 next to it: standard colour (SDR), steady frame rate, 48 kHz sound
  probe.py final.mp4 --for reels    also check against that platform's upload limits (reels, shorts, tiktok, youtube)
It looks for: HDR phone colour (goes grey or blown out after upload), a wobbling frame rate (sound drifts out of sync),
a bitrate or file size over the platform limit, an unusual sound rate, a file that is not H.264 / 8-bit, sideways video.
The original file is never changed. Limits are defaults gathered in December 2026; check the platform's own page."""
import argparse, json, os, pathlib, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('video')
ap.add_argument('--fix', action='store_true')
ap.add_argument('--out')
ap.add_argument('--for', dest='plat', choices=['reels', 'shorts', 'tiktok', 'youtube'])
ap.add_argument('--tone', choices=['hable', 'mobius'], default='hable', help='how bright HDR is squeezed: hable keeps detail, mobius keeps colour truer')
a = ap.parse_args()
LIMITS = {  # megabits a second, megabytes, longest seconds, widest pixels (None = no limit found)
    'reels': (25, 300, 900, 1920), 'shorts': (None, None, 180, None), 'tiktok': (None, 500, 600, None), 'youtube': (None, None, None, None)}


def sh(*c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-500:] or 'could not read the file')
    return r.stdout


def frac(s):
    try:
        n, d = s.split('/')
        return float(n) / float(d) if float(d) else 0.0
    except Exception:
        return 0.0


src = pathlib.Path(a.video)
if not src.is_file():
    sys.exit('No such file: %s' % src)
P = json.loads(sh('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(src)))
v = next((s for s in P['streams'] if s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic')), None)
au = next((s for s in P['streams'] if s['codec_type'] == 'audio'), None)
if not v:
    sys.exit('No picture in this file.')
dur = float(P['format'].get('duration') or 0)
size_mb = os.path.getsize(src) / 1e6
mbps = (float(v.get('bit_rate') or 0) or float(P['format'].get('bit_rate') or 0)) / 1e6
w, h = int(v['width']), int(v['height'])
rot = 0
for sd in v.get('side_data_list', []):
    if 'rotation' in sd:
        rot = int(sd['rotation'])
if abs(rot) in (90, 270):
    w, h = h, w
r_fps, avg_fps = frac(v.get('r_frame_rate', '0/1')), frac(v.get('avg_frame_rate', '0/1'))
trc = v.get('color_transfer', '')
hdr = trc in ('arib-std-b67', 'smpte2084')
ten_bit = '10' in v.get('pix_fmt', '')
vfr = bool(r_fps and avg_fps and abs(r_fps - avg_fps) / r_fps > 0.01)
warn, ok = [], []
print('%s\n  %dx%d  %.2f s  %.3g fps  %s  %s  %.1f Mbps  %.1f MB' % (src.name, w, h, dur, avg_fps or r_fps, v.get('codec_name'), v.get('pix_fmt'), mbps, size_mb))
if hdr:
    warn.append('HDR colour (%s). Phones record this by default; after upload it often looks grey or blown out. Fix: --fix' % ('HLG' if trc == 'arib-std-b67' else 'PQ'))
else:
    ok.append('standard colour')
if vfr:
    warn.append('Frame rate wobbles (%.3g nominal, %.3g average). Sound can drift out of sync in an editor. Fix: --fix' % (r_fps, avg_fps))
else:
    ok.append('steady frame rate')
if ten_bit and not hdr:
    warn.append('10-bit picture. Most apps want 8-bit; --fix converts it.')
if v.get('field_order', 'progressive') not in ('progressive', 'unknown'):
    warn.append('Interlaced picture. Platforms want progressive.')
if au:
    sr = int(au.get('sample_rate') or 0)
    if sr != 48000:
        warn.append('Sound is %d Hz; 48000 is the standard for video. --fix converts it.' % sr)
    else:
        ok.append('48 kHz sound')
else:
    warn.append('No sound in this file.')
if a.plat:
    mb, sz, secs, wide = LIMITS[a.plat]
    if mb and mbps > mb:
        warn.append('%.1f Mbps is over the %s limit of %d. Render again at a lower quality setting or cap the bitrate.' % (mbps, a.plat, mb))
    if sz and size_mb > sz:
        warn.append('%.0f MB is over the %s limit of %d MB.' % (size_mb, a.plat, sz))
    if secs and dur > secs:
        warn.append('%.0f s is longer than %s allows (%d s).' % (dur, a.plat, secs))
    if wide and w > wide:
        warn.append('%d px wide is over the %s limit of %d.' % (w, a.plat, wide))
    if v.get('codec_name') not in ('h264', 'hevc'):
        warn.append('%s video. Upload H.264 to be safe.' % v.get('codec_name'))
    if a.plat in ('reels', 'shorts', 'tiktok') and w > h:
        warn.append('The picture is wider than tall; %s is a 9:16 format.' % a.plat)
for line in warn:
    print('  ! ' + line)
print('  ok: ' + ', '.join(ok) if ok else '', end='\n' if ok else '')
if not warn:
    print('  Nothing to fix.')
if not a.fix:
    sys.exit(0)
out = pathlib.Path(a.out) if a.out else src.with_name(src.stem + '-fixed.mp4')
if out.resolve() == src.resolve():
    sys.exit('The fixed file must have a different name from the original.')
fps = round(avg_fps or r_fps or 30)
fps = min((24, 25, 30, 50, 60), key=lambda x: abs(x - fps))
have = sh('ffmpeg', '-hide_banner', '-filters')
vf = []
if hdr:
    if ' zscale ' in have and ' tonemap ' in have:
        vf.append('zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=%s:desat=0,zscale=t=bt709:m=bt709:r=tv' % a.tone)
    else:
        print('  This ffmpeg has no zscale/tonemap filter, so HDR colour cannot be converted here. Install a full ffmpeg build.')
vf += ['fps=%d' % fps, 'format=yuv420p']
cmd = ['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-vf', ','.join(vf), '-c:v', 'libx264', '-crf', '16', '-preset', 'medium',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart']
cmd += ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000'] if au else ['-an']
r = subprocess.run(cmd + [str(out)], capture_output=True, text=True)
if r.returncode:
    sys.exit('Could not convert: ' + r.stderr[-400:])
nd = float(json.loads(sh('ffprobe', '-v', 'error', '-show_format', '-of', 'json', str(out)))['format']['duration'])
print('  Wrote %s (%d fps, standard colour). Length %.2f s, was %.2f s%s' % (out, fps, nd, dur, '' if abs(nd - dur) < 0.1 else '  <-- length changed, check sync'))
print('  Look at one bright frame and one dark frame before using it.')
