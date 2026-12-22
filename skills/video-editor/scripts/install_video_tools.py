#!/usr/bin/env python3
"""Set up the five video tools in one go: Ghost Editor, FFmpeg Skill, Claude Shorts, Higgsfield, OpenMontage.
  install_video_tools.py --check                     what is ready and what is missing (changes nothing)
  install_video_tools.py                             set up everything that is missing
  install_video_tools.py --only shorts,openmontage   just some: skills, shorts, higgsfield, openmontage
Free: makes no video, uses no credits, asks for no keys. Everything is pinned, and nothing already there is replaced.
OpenMontage is AGPL-3.0, so it is downloaded to its own folder and never copied into this skill."""
import argparse, os, pathlib, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
HOME = pathlib.Path.home()
WIN = os.name == 'nt'
HF = '1.2.5'
OM_REPO, OM_SHA = 'https://github.com/OpenMontageInc/OpenMontage.git', '4daa0566053be270ee6109dee0b0c940bcce7301'
PINS = ['mediapipe==0.10.21', 'av<17', 'faster-whisper', 'opencv-python']  # newer mediapipe / av break Claude Shorts
PARTS = ['skills', 'shorts', 'higgsfield', 'openmontage']
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--check', action='store_true')
ap.add_argument('--only', default=','.join(PARTS))
ap.add_argument('--dest', default=str(HOME / '.claude' / 'skills'), help='skills folder')
ap.add_argument('--tools-dir', default=str(HOME / 'video-tools'), help='where OpenMontage goes')
a = ap.parse_args()
only = set(a.only.split(','))
if only - set(PARTS):
    ap.error('--only takes: ' + ', '.join(PARTS))
dest, om = pathlib.Path(a.dest).expanduser(), pathlib.Path(a.tools_dir).expanduser() / 'OpenMontage'
venv = HOME / '.shorts-skill'
vpy = venv / ('Scripts/python.exe' if WIN else 'bin/python')
env = {**os.environ, 'HYPERFRAMES_NO_TELEMETRY': '1', 'HIGGSFIELD_DISABLE_TELEMETRY': '1'}
env.pop('VIRTUAL_ENV', None)
env.pop('CONDA_PREFIX', None)


def run(cmd, cwd=None):
    exe = shutil.which(cmd[0])
    if not exe:
        raise RuntimeError(f'{cmd[0]} is missing. Run doctor.py for the install command.')
    r = subprocess.run([exe, *cmd[1:]], cwd=cwd, env=env, capture_output=True, text=True, errors='replace')
    if r.returncode:
        raise RuntimeError(' | '.join(((r.stdout + r.stderr).strip().splitlines() or ['failed'])[-4:])[:600])
    return r.stdout


def shorts_python_ok():
    code = 'import mediapipe, av, cv2, faster_whisper; mediapipe.solutions.face_detection; assert int(av.__version__.split(".")[0]) < 17'
    return vpy.exists() and subprocess.run([str(vpy), '-c', code], capture_output=True).returncode == 0


NAMES = ['ghost-editor', 'ffmpeg-skill', 'shorts', 'higgsfield-generate']
ready = {
    'skills': lambda: all((dest / n / 'SKILL.md').exists() for n in NAMES),
    'shorts': lambda: shorts_python_ok() and (dest / 'shorts/remotion/node_modules').is_dir(),
    'higgsfield': lambda: bool(shutil.which('higgsfield')),
    'openmontage': lambda: (om / '.venv').is_dir() and (om / 'remotion-composer/node_modules').is_dir(),
}


def do_skills():
    print(run([sys.executable, str(HERE / 'install_skills.py'), '--groups', 'higgsfield', '--names', ','.join(NAMES[:3]), '--dest', str(dest)]).strip())


def do_shorts():
    if not shorts_python_ok():
        if venv.exists():
            raise RuntimeError(f'{venv} is there but has versions that break Claude Shorts. Rename that folder, then run this again.')
        if shutil.which('uv'):
            run(['uv', 'venv', '-q', '--seed', '--python', '3.12', str(venv)])
        else:
            py = next((p for p in ('python3.12', 'python3.11', 'python3.10') if shutil.which(p)), None)
            if not py:
                raise RuntimeError('needs Python 3.10, 3.11 or 3.12 beside your main one (newer ones do not work with it yet)')
            run([py, '-m', 'venv', str(venv)])
        run([str(vpy), '-m', 'pip', 'install', '-q', *PINS])
    rem = dest / 'shorts/remotion'
    if not (rem / 'package.json').exists():
        raise RuntimeError('the shorts skill is not installed yet; run the skills part first')
    if not (rem / 'node_modules').is_dir():
        run(['npm', 'ci' if (rem / 'package-lock.json').exists() else 'install', '--no-audit', '--no-fund'], cwd=rem)


def do_higgsfield():
    run(['npm', 'install', '-g', f'@higgsfield/cli@{HF}'])


def do_openmontage():
    if not (om / '.git').is_dir():
        if om.exists():
            raise RuntimeError(f'{om} already holds something else')
        om.mkdir(parents=True)
        run(['git', 'init', '-q'], cwd=om)
        run(['git', 'remote', 'add', 'origin', OM_REPO], cwd=om)
    if not (om / 'Makefile').exists():
        run(['git', 'fetch', '-q', '--depth', '1', 'origin', OM_SHA], cwd=om)
        run(['git', 'checkout', '-q', 'FETCH_HEAD'], cwd=om)
    run(['make', 'setup'], cwd=om)


WHAT = {'skills': 'Ghost Editor, FFmpeg Skill, Claude Shorts and Higgsfield skills', 'shorts': 'Claude Shorts working parts',
        'higgsfield': 'Higgsfield command line tool', 'openmontage': f'OpenMontage in {om}'}
bad = 0
for p in PARTS:
    if p not in only:
        continue
    if ready[p]():
        print(f'ready    {WHAT[p]}', flush=True)
    elif a.check:
        print(f'missing  {WHAT[p]}')
        bad += 1
    else:
        print(f'setting up {WHAT[p]} ...', flush=True)
        try:
            {'skills': do_skills, 'shorts': do_shorts, 'higgsfield': do_higgsfield, 'openmontage': do_openmontage}[p]()
            if not ready[p]():
                raise RuntimeError('finished, but the check afterwards did not pass')
            print(f'ready    {WHAT[p]}', flush=True)
        except (RuntimeError, OSError) as e:
            print(f'FAILED   {WHAT[p]}: {e}', flush=True)
            bad += 1
print('\nStill by hand: Higgsfield needs your own sign-in (`higgsfield auth login`, or its connector) and uses paid credits. Start a new session to see new skills.')
sys.exit(1 if bad else 0)
