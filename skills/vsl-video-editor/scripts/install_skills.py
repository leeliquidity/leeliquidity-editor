#!/usr/bin/env python3
"""Install the companion skills from their original public repos, at pinned commits.
  install_skills.py --list                                what would be installed, with source and license
  install_skills.py --groups core,memory                  some groups (or --groups all, or --names cut,captions)
  install_skills.py --pack ~/Downloads/All_Skills.zip     skills from a zip the person already has
Copies files only: it never runs a repo's own installer and never replaces a skill that is already there."""
import argparse, collections, json, pathlib, shutil, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--list', action='store_true')
ap.add_argument('--groups')
ap.add_argument('--names')
ap.add_argument('--pack')
ap.add_argument('--dest', default=str(pathlib.Path.home() / '.claude' / 'skills'))
a = ap.parse_args()
dest = pathlib.Path(a.dest).expanduser()
S = json.loads((HERE / 'skills.json').read_text(encoding='utf-8'))['skills']


def target(s):
    return dest.parent / 'agents' / f"{s['name']}.md" if s['kind'] == 'agent' else dest / s['name']


def git(d, *c):
    return subprocess.run(['git', '-C', str(d), *c], capture_output=True, text=True, timeout=280)


def unzip(src, d):
    with zipfile.ZipFile(src) as z:
        for i in z.infolist():
            name = i.filename.replace('\\', '/')  # some Windows zips store backslashes
            p = d / name
            if not p.resolve().is_relative_to(d.resolve()):
                sys.exit(f'Refused: {name} points outside the folder')
            if name.endswith('/'):
                p.mkdir(parents=True, exist_ok=True)
            else:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(z.read(i))


if a.list:
    by = collections.defaultdict(list)
    for s in S:
        by[s['group']].append(s)
    for g, v in by.items():
        print(f'\n[{g}] {len(v)} skills, {sum(1 for s in v if not target(s).exists())} new')
        for s in v:
            print(f"  {'have' if target(s).exists() else 'new '}  {s['name']}  <- github.com/{s['repo']}  ({s['license']})")
    sys.exit()

if a.pack:
    src = pathlib.Path(a.pack).expanduser()
    if not src.is_file():
        sys.exit(f'No such file: {src}')
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        unzip(src, t)
        for z in list(t.rglob('*.zip')):
            o = z.with_suffix('')
            o.mkdir(exist_ok=True)
            unzip(z, o)
        n = 0
        dest.mkdir(parents=True, exist_ok=True)
        for m in sorted(t.rglob('SKILL.md')):
            d = dest / m.parent.name
            if d.exists():
                print('kept existing', d.name)
                continue
            shutil.copytree(m.parent, d)
            print('installed', d.name)
            n += 1
        print(f'{n} installed from the pack. Read each SKILL.md before running its scripts.')
    sys.exit()

if not (a.groups or a.names):
    ap.error('use --list, --groups, --names or --pack')
G = set((a.groups or '').split(',')) - {''}
N = set((a.names or '').split(',')) - {''}
bad = (G - {'all'} - {s['group'] for s in S}) | (N - {s['name'] for s in S})
if bad:
    sys.exit('Unknown: ' + ', '.join(sorted(bad)))
if not shutil.which('git'):
    sys.exit('git is missing. Run doctor.py for the install command.')
todo, have = collections.defaultdict(list), 0
for s in S:
    if 'all' in G or s['group'] in G or s['name'] in N:
        if target(s).exists():
            have += 1
        else:
            todo[(s['repo'], s['commit'])].append(s)


def one(item):
    (repo, sha), ss = item
    ok, err = [], ''
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        try:
            git(t, 'init', '-q')
            git(t, 'remote', 'add', 'origin', f'https://github.com/{repo}.git')
            r = git(t, 'fetch', '-q', '--depth', '1', 'origin', sha)
            if r.returncode == 0:
                r = git(t, 'checkout', '-q', 'FETCH_HEAD')
            if r.returncode:
                return repo, ok, (r.stderr.strip().splitlines() or ['fetch failed'])[-1]
        except subprocess.TimeoutExpired:
            return repo, ok, 'timed out'
        shutil.rmtree(t / '.git', ignore_errors=True)
        for s in ss:
            p, d = t / s['path'], target(s)
            if not p.exists():
                err += f" {s['name']}: path not found;"
                continue
            d.parent.mkdir(parents=True, exist_ok=True)
            if s['kind'] == 'agent':
                shutil.copy2(p, d)
            else:
                tmp = d.with_name('.tmp-' + d.name)
                shutil.rmtree(tmp, ignore_errors=True)
                shutil.copytree(p, tmp, symlinks=True)
                for l in [*t.glob('LICEN*'), *t.glob('NOTICE*')]:
                    if l.is_file() and not (tmp / l.name).exists():
                        shutil.copy2(l, tmp / l.name)
                tmp.rename(d)
            ok.append(s['name'])
    return repo, ok, err


tot = fail = 0
with ThreadPoolExecutor(4) as ex:
    for repo, ok, err in ex.map(one, todo.items()):
        tot += len(ok)
        fail += bool(err)
        print(f"{'FAILED' if err else 'ok    '} {repo}: {len(ok)} installed {err}", flush=True)
print(f'\n{tot} installed, {have} already there, {fail} repos with problems. Start a new Claude Code session so it sees them.')
sys.exit(1 if fail else 0)
