#!/usr/bin/env python3
"""A page where the person watches the video and types notes on each scene. Works offline, sends nothing.
  review.py PROJECT --video final-v1.mp4 --out review-v1.html
Keep the page and the video in the same folder. "Copy my notes" gives text to paste back in the chat."""
import argparse, html, json, os, pathlib, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('project')
ap.add_argument('--video', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()
S = pathlib.Path(a.project) / 'src'
E, W = (json.loads((S / f).read_text(encoding='utf-8')) for f in ('edit.json', 'words.json'))
if not pathlib.Path(a.video).exists():
    sys.exit('Cannot find ' + a.video)
D, rows, t = float(E['duration']), [], 0.0
for s in sorted(E['scenes'], key=lambda s: s['from']):  # stretches without a graphic get a row too, so no second is skipped
    if s['from'] - t > .3:
        rows.append((t, s['from'], 'face', ''))
    rows.append((s['from'], s['to'], s['type'], s.get('why', '')))
    t = max(t, s['to'])
if D - t > .3:
    rows.append((t, D, 'face', ''))
m = lambda x: f'{int(x // 60)}:{x % 60:04.1f}'
e = html.escape
body = ''.join(f'<section data-a="{x:.2f}" data-b="{y:.2f}"><button type="button">{i}. {m(x)} to {m(y)}</button><p><b>{e(k)}</b>{" · " + e(w) if w else ""}<br>{e(" ".join(q[0] for q in W if x <= q[1] < y))}</p><textarea rows="2" aria-label="Note for scene {i}" placeholder="Your note"></textarea></section>' for i, (x, y, k, w) in enumerate(rows, 1))
src = e(os.path.relpath(a.video, pathlib.Path(a.out).resolve().parent).replace(os.sep, '/'), True)
pathlib.Path(a.out).write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Review</title>
<style>:root{color-scheme:light dark;--l:color-mix(in srgb,CanvasText 18%,Canvas)}body{margin:0;font:16px/1.45 system-ui,sans-serif;background:Canvas;color:CanvasText}main{max-width:900px;margin:auto;padding:12px}.top{position:sticky;top:0;background:Canvas;padding-bottom:10px;border-bottom:1px solid var(--l)}video{width:100%;max-height:46vh;background:#000;border-radius:8px}section{padding:14px 10px;border-bottom:1px solid var(--l)}section.on{background:color-mix(in srgb,CanvasText 7%,Canvas)}p{margin:8px 0}button{font:inherit;font-weight:600;padding:8px 14px;border-radius:8px;border:1px solid var(--l);background:Canvas;color:CanvasText;cursor:pointer}textarea{width:100%;box-sizing:border-box;font:inherit;padding:8px;border-radius:8px;border:1px solid var(--l);background:Canvas;color:CanvasText}</style>
<main><div class="top"><video controls playsinline src="''' + src + '''"></video><button type="button" id="c">Copy my notes</button> <span id="s" role="status">Tap a time to jump there. Leave a box empty if you like that part.</span></div>''' + body + '''</main>
<script>const v=document.querySelector('video'),S=[...document.querySelectorAll('section')],K='review:'+location.pathname;let o={};try{o=JSON.parse(localStorage[K]||'{}')}catch(e){}
S.forEach((s,i)=>{const t=s.querySelector('textarea');t.value=o[i]||'';t.oninput=()=>{o[i]=t.value;try{localStorage[K]=JSON.stringify(o)}catch(e){}};s.querySelector('button').onclick=()=>{v.currentTime=+s.dataset.a;v.play()}});
v.ontimeupdate=()=>S.forEach(s=>s.classList.toggle('on',v.currentTime>=+s.dataset.a&&v.currentTime<+s.dataset.b));
document.getElementById('c').onclick=async()=>{const n=S.map(s=>[s.querySelector('button').textContent,s.querySelector('textarea').value.trim()]).filter(x=>x[1]).map(x=>x[0]+': '+x[1]).join('\\n'),m=document.getElementById('s');if(!n){m.textContent='No notes yet.';return}const x='My notes. Keep everything else the same.\\n'+n;try{await navigator.clipboard.writeText(x);m.textContent='Copied. Paste it in the chat.'}catch(e){let z=document.getElementById('z');if(!z){z=document.createElement('textarea');z.id='z';z.rows=5;m.after(z)}z.value=x;z.select();m.textContent='Select this text and copy it into the chat.'}}</script></html>''', encoding='utf-8')
print(f'{a.out}: {len(rows)} rows. Send it together with the video, in the same folder.')
