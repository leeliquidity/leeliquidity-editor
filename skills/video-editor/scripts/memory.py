#!/usr/bin/env python3
"""The editor's memory: a plain file that survives between chats.
  memory.py start [--client NAME]                      read at the start of every job
  memory.py learn "rule" --why "..." [--client NAME] [--kind style|rule|fix|approval|project]
  memory.py search "words" | forget ID | export FILE | import FILE
Saved in ~/.video-editor-memory, with linked notes in its brain/ folder that open in Obsidian.
Set VIDEO_MEMORY_DIR to keep it somewhere else, e.g. a synced folder."""
import argparse, datetime, json, os, pathlib, re, sys

D = pathlib.Path(os.environ.get('VIDEO_MEMORY_DIR') or pathlib.Path.home() / '.video-editor-memory').expanduser()
F = D / 'lessons.jsonl'
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = ap.add_subparsers(dest='c', required=True)
sp.add_parser('start').add_argument('--client')
p = sp.add_parser('learn')
p.add_argument('text')
p.add_argument('--why', default='')
p.add_argument('--client')
p.add_argument('--kind', choices=['style', 'rule', 'fix', 'approval', 'project'])
for c, x in (('search', 'q'), ('forget', 'id'), ('export', 'file'), ('import', 'file')):
    sp.add_parser(c).add_argument(x)
a = ap.parse_args()

SECRET = re.compile(r'(sk[-_][\w-]{12,}|AKIA\w{12,}|gh[pousr]_\w{20,}|-----BEGIN|\b(password|api[ _-]?key|secret|token)\s*(is\s+(?!(?:to|that|a|an|the|in|not|when|how|always|never)\b)|[:=]\s*)\S+)', re.I)


def norm(s):
    return ' '.join(re.findall(r'\w+', (s or '').lower()))


def load(f=F):
    return [json.loads(l) for l in f.read_text(encoding='utf-8').splitlines() if l.strip()] if f.exists() else []


def dump(L):
    return ''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L)


def write(L):
    D.mkdir(parents=True, exist_ok=True)
    t = F.with_suffix('.tmp')
    t.write_text(dump(L), encoding='utf-8')
    os.replace(t, F)
    brain(L)


def brain(L):
    """Linked notes for reading in Obsidian. Rebuilt after every save, so personal notes belong in another folder."""
    B = D / 'brain'
    B.mkdir(parents=True, exist_ok=True)
    for old in B.glob('*.md'):
        if old.read_text(encoding='utf-8').startswith('<!-- made by memory.py -->'):
            old.unlink()
    safe = lambda s: re.sub(r'[^\w\s&.,-]', ' ', s).strip(' .') or 'Unnamed'
    groups = {}
    for x in L:
        who = safe('Client ' + x['client']) if x.get('client') else 'Every job'
        line = f"- **{x['id']}** ({x['date']}) {x['text']}" + (f"  \n  Why: {x['why']}" if x.get('why') else '')
        groups.setdefault(who, []).append(line + f"  [[{x['kind'].title()}]]")
        groups.setdefault(x['kind'].title(), []).append(line + f'  [[{who}]]')
    for n, v in groups.items():
        (B / f'{n}.md').write_text('<!-- made by memory.py -->\n# ' + n + '\n\n' + '\n'.join(v) + '\n\n[[Video editor brain]]\n', encoding='utf-8')
    (B / 'Video editor brain.md').write_text('<!-- made by memory.py -->\n# Video editor brain\n\n' + '\n'.join(f'- [[{n}]] ({len(v)})' for n, v in sorted(groups.items())) + '\n', encoding='utf-8')


def key(x):
    return norm(x['text']), norm(x.get('client'))


def show(x):
    who = f", {x['client']}" if x.get('client') else ''
    print(f"[{x['id']}] ({x['kind']}{who}, {x['date']}) {x['text']}" + (f"  Why: {x['why']}" if x.get('why') else ''))


L = load()
nxt = max([x['id'] for x in L], default=0) + 1
today = str(datetime.date.today())
if a.c == 'start':
    c = norm(a.client)
    V = [x for x in L if not x.get('client') or norm(x['client']) == c]
    print(f'Memory: {D}  ({len(L)} lessons, {len(V)} apply here)')
    for x in V:
        show(x)
    other = sorted({x['client'] for x in L if x.get('client') and norm(x['client']) != c})
    if other:
        print('Other clients on file, kept separate:', ', '.join(other))
    if not L:
        print('Nothing saved yet. This is the first job.')
elif a.c == 'learn':
    if SECRET.search(a.text + ' ' + a.why):
        sys.exit('Not saved: that looks like a password or key.')
    new = dict(id=nxt, date=today, kind=a.kind or 'rule', client=a.client or '', text=a.text, why=a.why)
    for x in L:
        if key(x) == key(new):
            x.update(date=today, kind=a.kind or x['kind'], why=a.why or x.get('why', ''))
            write(L)
            print('Already known, refreshed.')
            show(x)
            break
    else:
        write(L + [new])
        print('Saved.')
        show(new)
elif a.c == 'search':
    q = norm(a.q).split()
    R = [(sum(w in norm(' '.join([x['text'], x.get('why', ''), x.get('client', ''), x['kind']])) for w in q), x) for x in L]
    R = [x for s, x in sorted(R, key=lambda r: -r[0]) if s]
    for x in R[:12]:
        show(x)
    if not R:
        print('Nothing found.')
elif a.c == 'forget':
    K = [x for x in L if str(x['id']) != a.id]
    if len(K) == len(L):
        sys.exit('No lesson with that number.')
    write(K)
    print('Forgotten.')
elif a.c == 'export':
    pathlib.Path(a.file).write_text(dump(L), encoding='utf-8')
    print(len(L), 'lessons ->', a.file)
else:
    seen, n = {key(x) for x in L}, 0
    for x in load(pathlib.Path(a.file)):
        if key(x) not in seen:
            x['id'] = nxt + n
            L.append(x)
            seen.add(key(x))
            n += 1
    write(L)
    print(n, 'new lessons added.')
