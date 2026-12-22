// Scene type "stage": a cut-out presenter in a light studio, one giant keyword per line, a graphic on the side they point to.
// The presenter comes from edit.json "cutout" (made by avatar_reel.py key) and runs through the whole video, so scenes only move it.
import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useVideoConfig, delayRender, continueRender} from 'remotion';
import black from '@fontsource/inter/files/inter-latin-900-normal.woff2';
import EDIT from './edit.json';
import S from './style.json';
import {KINDS} from './board.jsx';

const G = {top: '#f4f4f5', floor: '#d9dadd', ink: '#111113', accent: '#c1121f', move: 0.45, ...(S.stage || {})}, A = {scale: 0.82, shift: 17, y: 0, ...(EDIT.avatar || {})};
const STAGES = EDIT.scenes.filter((s) => s.type === 'stage').sort((a, b) => a.from - b.from);
if (STAGES.length) {
  const wait = delayRender('stage font');
  new FontFace('StageHead', `url(${black})`, {weight: '900'}).load().then((f) => {document.fonts.add(f); continueRender(wait);});
}
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (x) => {const p = cl(x); return p * p * (3 - 2 * p);};
const ease = (x) => 1 - Math.pow(1 - cl(x), 3);
const pop = (x) => {const p = cl(x) - 1; return 1 + 2.2 * p * p * p + 1.2 * p * p;};
const place = (s) => ({x: s?.side === 'left' ? 1 : s?.side === 'right' ? -1 : 0, z: s?.zoom ?? 1}); // the presenter slides away from the graphic

const Keyword = ({T, s, k, W}) => { // the emoji sits inside the first letter O, or after the word when there is none
  const at = s.at ?? s.from + 0.25, q = pop((T - at) / 0.3), gone = ease((T - s.to + 0.18) / 0.18), w = s.keyword || '', i = s.emoji ? w.toUpperCase().indexOf('O') : -1;
  const f = Math.min((s.size || 230) * k, (W * 0.9) / (Math.max(3, w.length + (s.emoji && i < 0 ? 1.3 : 0)) * 0.72));
  const lead = s.lead || '', t0 = s.leadAt ?? s.from, n = Math.ceil(lead.length * cl((T - t0) / (s.typing || Math.min(1, lead.length * 0.045)))), lf = Math.min(62 * k, (W * 0.86) / Math.max(1, lead.length * 0.56));
  const bubble = {fontSize: f * 0.4, lineHeight: 1, fontFamily: "'Apple Color Emoji','Segoe UI Emoji','Noto Color Emoji'", letterSpacing: 0};
  return <div style={{position: 'absolute', left: 0, right: 0, top: `${s.top ?? 8}%`, textAlign: 'center', fontFamily: "'StageHead',Inter,Arial,sans-serif", fontWeight: 900, opacity: 1 - gone, transform: `translateY(${-70 * k * gone}px)`}}>
    <div style={{height: 78 * k, fontSize: lf, color: G.ink, letterSpacing: '-.02em', whiteSpace: 'pre'}}>{lead.slice(0, n)}</div>
    {T >= at ? <div style={{fontSize: f, lineHeight: 1, letterSpacing: '-.055em', color: s.red ? G.accent : G.ink, whiteSpace: 'nowrap', opacity: cl((T - at) / 0.08), transform: `translateY(${(1 - q) * 40 * k}px) scale(${0.8 + 0.2 * q})`}}>{[...w.toUpperCase()].map((c, j) => (j === i ? <span key={j} style={{position: 'relative', display: 'inline-block'}}>{c}<span style={{...bubble, position: 'absolute', left: '47%', top: '51%', transform: 'translate(-50%,-50%)'}}>{s.emoji}</span></span> : <span key={j}>{c}</span>))}{s.emoji && i < 0 ? <span style={{...bubble, fontSize: f * 0.75, marginLeft: f * 0.18}}>{s.emoji}</span> : null}</div> : null}
  </div>;
};

export const Stage = ({T, s}) => {
  const {width: W, height: H} = useVideoConfig(), k = Math.min(W, H) / 1080, n = STAGES.indexOf(s), a = place(n > 0 && s.from - STAGES[n - 1].to < 0.05 ? STAGES[n - 1] : s), b = place(s), m = smooth((T - s.from) / G.move);
  const x = (a.x + (b.x - a.x) * m) * A.shift, z = (a.z + (b.z - a.z) * m) * (1 + 0.02 * cl((T - s.from) / (s.to - s.from))) * A.scale;
  return <AbsoluteFill style={{background: `linear-gradient(${G.top} 0%,${G.top} 62%,${G.floor} 100%)`, overflow: 'hidden'}}>
    <Keyword T={T} s={s} k={k} W={W} />
    {EDIT.cutout ? <div style={{position: 'absolute', inset: 0, transform: `translate(${x}%,${A.y}%) scale(${z})`, transformOrigin: '50% 100%'}}><OffthreadVideo transparent muted src={staticFile(EDIT.cutout)} style={{width: '100%', height: '100%', objectFit: 'contain', objectPosition: '50% 100%'}} /></div> : null}
    {(s.items || []).map((it, i) => {
      const at = it.at ?? s.from + 0.4 + i * 0.3, end = it.out ?? s.to - 0.18, K = KINDS[it.kind];
      if (!K) throw new Error(`stage item ${i + 1}: unknown kind "${it.kind}". Use one of: ${Object.keys(KINDS).join(', ')}`);
      if (T < at || T > end + 0.2) return null;
      const t = T - at, q = pop(t / 0.36), g = ease((T - end) / 0.18), dir = s.side === 'left' ? -1 : 1; // leaves towards its own edge, never a plain fade
      return <div key={i} style={{position: 'absolute', left: `${it.x ?? (s.side === 'left' ? 25 : s.side === 'right' ? 75 : 50)}%`, top: `${it.y ?? 46}%`, zIndex: it.z ?? i, opacity: cl(t / 0.1), transform: `translate(-50%,-50%) translate(${g * dir * W * 0.6}px,${(1 - q) * 50 * k}px) rotate(${it.rot || 0}deg) scale(${0.85 + 0.15 * q})`}}><K it={{...it, now: T}} k={k} W={((it.w ?? 38) * W) / 100} t={t} /></div>;
    })}
  </AbsoluteFill>;
};
