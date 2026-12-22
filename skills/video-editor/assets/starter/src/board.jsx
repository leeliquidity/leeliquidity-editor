// Scene type "board": a paper canvas where cut-outs, headlines and charts build up. Used by the Modern Vox look, works with any style.
// Tall video, layout "split": board on the top half, speaker on the bottom half. Wide video: board left, speaker right. layout "full": board only.
// Every item says what it is (kind), when it arrives (at), where its centre is (x, y in percent of the board) and how wide it is (w, in percent).
// anchor: 'left' makes x the left edge instead of the centre, handy for lining up a tag and a headline.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useVideoConfig, random, delayRender, continueRender} from 'remotion';
import anton from '@fontsource/anton/files/anton-latin-400-normal.woff2';
import serif from '@fontsource/instrument-serif/files/instrument-serif-latin-400-italic.woff2';
import hand from '@fontsource/caveat/files/caveat-latin-700-normal.woff2';
import sans5 from '@fontsource/inter/files/inter-latin-500-normal.woff2';
import sans8 from '@fontsource/inter/files/inter-latin-800-normal.woff2';
import mono from '@fontsource/space-mono/files/space-mono-latin-700-normal.woff2';
import EDIT from './edit.json';
import S from './style.json';

const B = {canvas: '#f1f1f1', grid: '#e2e2e2', cell: 72, paper: '#e5dfcf', ink: '#141311', accent: '#b7432a', disc: '#1f4fc4', card: '#ffffff', ...(S.board || {})};
const HEAD = "'BoardHead','Arial Narrow',Impact,sans-serif", SERIF = "'BoardSerif',Georgia,serif", HAND = "'BoardHand',cursive", SANS = "'BoardSans',Arial,sans-serif", MONO = "'BoardMono',monospace";
if (EDIT.scenes.some((s) => s.type === 'board' || s.type === 'stage')) {
  const wait = delayRender('board fonts');
  const fonts = [['BoardHead', anton, {}], ['BoardSerif', serif, {style: 'italic'}], ['BoardHand', hand, {weight: '700'}], ['BoardSans', sans5, {weight: '500'}], ['BoardSans', sans8, {weight: '800'}], ['BoardMono', mono, {weight: '400 700'}]]; // own names, so no other style changes
  Promise.all(fonts.map(([n, u, d]) => new FontFace(n, `url(${u})`, d).load().then((f) => document.fonts.add(f)))).then(() => continueRender(wait));
}
export const isSplit = (s) => s?.type === 'board' && s.layout !== 'full';
// where things sit, as percent of the whole frame
export const boardBox = (s, tall) => (!isSplit(s) ? {left: 0, top: 0, width: 100, height: 100} : tall ? {left: 0, top: 0, width: 100, height: 50} : {left: 0, top: 0, width: 50, height: 100});
export const faceBox = (s, tall) => (!isSplit(s) ? {left: 0, top: 0, width: 100, height: 100} : tall ? {left: 0, top: 50, width: 100, height: 50} : {left: 50, top: 0, width: 50, height: 100});
export const pct = (b) => Object.fromEntries(Object.entries(b).map(([k, v]) => [k, `${v}%`]));

const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => 1 - Math.pow(1 - cl(x), 3);
const pop = (x) => {const p = cl(x) - 1; return 1 + 2.2 * p * p * p + 1.2 * p * p;}; // lands with a small overshoot
const money = (it, v) => `${it.prefix || ''}${v.toLocaleString('en-US', {minimumFractionDigits: it.decimals || 0, maximumFractionDigits: it.decimals || 0})}${it.suffix || ''}`;
const torn = (seed) => { // a ragged paper edge, the same on every frame
  const n = 22, j = (i, side) => random(`${seed}-${side}-${i}`) * 2.6, p = [];
  for (let i = 1; i < n; i++) p.push([(100 * i) / n, j(i, 't')]);
  for (let i = 1; i < n; i++) p.push([100 - j(i, 'r'), (100 * i) / n]);
  for (let i = n - 1; i > 0; i--) p.push([(100 * i) / n, 100 - j(i, 'b')]);
  for (let i = n - 1; i > 0; i--) p.push([j(i, 'l'), (100 * i) / n]);
  return `polygon(${p.map(([x, y]) => `${x.toFixed(2)}% ${y.toFixed(2)}%`).join(',')})`;
};
const drop = 'drop-shadow(0 14px 18px rgba(30,20,10,.22))';

export const KINDS = {
  tag: ({it, k}) => <span style={{display: 'inline-block', background: it.colour || B.ink, color: '#fff', fontFamily: MONO, fontWeight: 700, fontSize: 24 * k, letterSpacing: '.08em', padding: `${7 * k}px ${14 * k}px`, whiteSpace: 'nowrap'}}>{it.text}</span>,
  headline: ({it, k, W, t}) => { // heavy condensed lines, then the word that matters in slanted serif
    const all = [...(it.lines || []), it.serif || ''], long = Math.max(...all.map((l) => l.length)), f = Math.min((it.size || 120) * k, W / (long * 0.46));
    const row = (i) => {const q = ease((t - i * 0.12) / 0.3); return {clipPath: `inset(-20% -20% ${100 * (1 - q) - 20}% -20%)`, transform: `translateY(${(1 - q) * 24 * k}px)`};};
    return <div style={{width: W, textAlign: it.align || 'left', lineHeight: 1.06}}>{(it.lines || []).map((l, i) => <div key={i} style={{...row(i), fontFamily: HEAD, fontSize: f, color: B.ink, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>{l}</div>)}{it.serif ? <div style={{...row((it.lines || []).length), fontFamily: SERIF, fontStyle: 'italic', fontSize: f * 1.06, color: B.accent, whiteSpace: 'nowrap'}}>{it.serif}</div> : null}</div>;
  },
  photo: ({it, k, W, t}) => { // a real picture the person gave you, torn out and laid on a colour disc
    const h = W / (it.ratio || 1), d = Math.max(W, h) * 1.2, q = pop((t - 0.08) / 0.4);
    return <div style={{position: 'relative', width: W, height: h}}>
      {it.disc === false ? null : <div style={{position: 'absolute', left: (W - d) / 2, top: (h - d) / 2, width: d, height: d, borderRadius: '50%', background: it.disc || B.disc, transform: `scale(${q})`}} />}
      <div style={{position: 'absolute', inset: 0, filter: drop}}><div style={{position: 'absolute', inset: 0, background: '#fbf9f3', clipPath: torn(it.src || it.label || 'p'), padding: 14 * k, boxSizing: 'border-box'}}>
        <div style={{position: 'relative', width: '100%', height: '100%', overflow: 'hidden', background: '#cfcabd'}}>
          {it.src ? <Img src={staticFile(it.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: it.focus || '50% 30%', filter: it.colour ? 'none' : 'grayscale(1) contrast(1.15)'}} /> : <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: MONO, fontSize: 22 * k, color: B.ink}}>{it.label || 'YOUR PHOTO HERE'}</div>}
          {it.colour || !it.src ? null : <div style={{position: 'absolute', inset: 0, backgroundImage: `radial-gradient(rgba(0,0,0,.5) 28%,transparent 32%)`, backgroundSize: `${6 * k}px ${6 * k}px`, mixBlendMode: 'soft-light'}} />}
        </div></div></div>
    </div>;
  },
  note: ({it, k, t}) => { // handwriting, with an arrow drawn towards what it is about: arrow "up", "down", "left" or "right"
    const deg = {up: -90, down: 90, left: 180, right: 0}[it.arrow], row = it.arrow === 'left' || it.arrow === 'right';
    const arrow = it.arrow ? <svg viewBox="0 0 100 60" width={84 * k} height={50 * k} style={{transform: `rotate(${deg}deg)`, flexShrink: 0, margin: row ? 0 : `${16 * k}px 0`}}><path d="M6 44 C 28 8, 62 10, 88 30 M70 14 L90 31 L66 42" fill="none" stroke={it.colour || B.disc} strokeWidth="6" strokeLinecap="round" strokeLinejoin="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - ease((t - 0.2) / 0.4)} /></svg> : null;
    return <div style={{display: 'flex', flexDirection: row ? 'row' : 'column', alignItems: 'center', gap: 6 * k, fontFamily: HAND, fontWeight: 700, fontSize: (it.size || 56) * k, color: it.colour || B.disc, whiteSpace: 'nowrap', lineHeight: 1}}>{it.arrow === 'left' || it.arrow === 'up' ? arrow : null}<span>{it.text}</span>{it.arrow === 'right' || it.arrow === 'down' ? arrow : null}</div>;
  },
  stamp: ({it, W, t}) => <div style={{width: W, height: W, borderRadius: '50%', border: `${W * 0.03}px solid ${B.accent}`, boxSizing: 'border-box', padding: W * 0.035, transform: `scale(${1.5 - 0.5 * ease(t / 0.18)})`}}><div style={{width: '100%', height: '100%', borderRadius: '50%', border: `${W * 0.014}px solid ${B.accent}`, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: HEAD, color: B.accent, fontSize: Math.min(W * 0.24, (W * 1.45) / Math.max(4, it.text.length)), textTransform: 'uppercase', lineHeight: 1.05}}>{it.text}</div></div>,
  card: ({it, k, W}) => <div style={{width: W, boxSizing: 'border-box', background: it.dark ? '#121212' : B.card, color: it.dark ? '#fff' : B.ink, borderRadius: 26 * k, border: `${3 * k}px solid ${it.outline ? B.accent : 'transparent'}`, padding: `${26 * k}px ${32 * k}px`, boxShadow: '0 16px 40px rgba(0,0,0,.12)', textAlign: 'left'}}><div style={{fontFamily: SANS, fontWeight: 800, fontSize: Math.min(42 * k, (W - 70 * k) / (it.text.length * 0.6)), letterSpacing: '-.03em', whiteSpace: 'nowrap', textDecoration: it.strike && it.now >= it.strike ? `line-through ${B.accent} ${5 * k}px` : 'none', opacity: it.strike && it.now >= it.strike ? 0.6 : 1}}>{it.text}</div>{it.sub ? <div style={{fontFamily: MONO, fontSize: 24 * k, opacity: 0.6, marginTop: 6 * k}}>{it.sub}</div> : null}</div>,
  chip: ({it, k, t}) => <div style={{display: 'inline-flex', alignItems: 'baseline', gap: 14 * k, background: it.accent ? B.accent : '#121212', color: '#fff', borderRadius: 99, padding: `${14 * k}px ${30 * k}px`, whiteSpace: 'nowrap', boxShadow: '0 12px 28px rgba(0,0,0,.18)'}}><span style={{fontFamily: SANS, fontWeight: 800, fontSize: 40 * k, fontVariantNumeric: 'tabular-nums'}}>{it.value === undefined ? it.text : money(it, it.value * ease(t / (it.count || 1)))}</span>{it.sub ? <span style={{fontFamily: MONO, fontSize: 23 * k, opacity: 0.75}}>{it.sub}</span> : null}</div>,
  prompt: ({it, k, W, t}) => { // a message box that types itself
    const n = Math.round(it.text.length * cl((t - 0.2) / (it.type || 1.2)));
    return <div style={{width: W, boxSizing: 'border-box', display: 'flex', alignItems: 'center', gap: 18 * k, background: B.card, borderRadius: 22 * k, padding: `${20 * k}px ${24 * k}px`, boxShadow: '0 14px 34px rgba(0,0,0,.12)', textAlign: 'left'}}><span style={{flex: 1, fontFamily: SANS, fontWeight: 500, fontSize: Math.min(32 * k, (W - 140 * k) / (it.text.length * 0.54)), color: B.ink, whiteSpace: 'nowrap'}}>{it.text.slice(0, n)}<span style={{color: B.accent}}>|</span></span><span style={{width: 48 * k, height: 48 * k, borderRadius: 13 * k, background: B.accent, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: n ? 1 : 0.35}}><svg viewBox="0 0 24 24" width={28 * k}><path d="M12 20V5M5 12l7-7 7 7" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" /></svg></span></div>;
  },
  bars: ({it, k, W, t}) => { // always from zero, so the lengths stay true
    const top = Math.max(...it.items.map((b) => b.value)), H = (it.height || 330) * k;
    return <div style={{width: W, fontFamily: SANS, color: B.ink}}><div style={{display: 'flex', alignItems: 'flex-end', gap: 26 * k, height: H, borderBottom: `${5 * k}px solid ${B.ink}`}}>{it.items.map((b, i) => {const q = ease((t - i * 0.18) / 0.6); return <div key={i} style={{flex: 1, height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'flex-end', textAlign: 'center'}}><div style={{fontWeight: 800, fontSize: 38 * k, opacity: cl(q * 3), fontVariantNumeric: 'tabular-nums'}}>{money(it, b.value * q)}</div><div style={{height: (H - 60 * k) * (b.value / top) * q, background: b.accent ? B.accent : B.ink}} /></div>;})}</div><div style={{display: 'flex', gap: 26 * k, marginTop: 10 * k}}>{it.items.map((b, i) => <div key={i} style={{flex: 1, textAlign: 'center', fontFamily: MONO, fontSize: 24 * k}}>{b.label}</div>)}</div>{it.source ? <div style={{fontFamily: MONO, fontSize: 20 * k, opacity: 0.6, marginTop: 8 * k, textAlign: 'left'}}>{it.source}</div> : null}</div>;
  },
  line: ({it, k, W, t}) => { // points: the values in order, drawn left to right, from zero
    const H = (it.height || 300) * k, top = Math.max(...it.points), X = (i) => 10 + (i * (W - 20)) / (it.points.length - 1), Y = (v) => H - 6 - (H - 30) * (v / top), q = ease((t - 0.1) / 0.9), d = it.points.map((v, i) => `${i ? 'L' : 'M'}${X(i)} ${Y(v)}`).join(' '), e = it.points.length - 1;
    return <div style={{width: W}}><svg width={W} height={H} style={{overflow: 'visible', display: 'block'}}><path d={`M0 0V${H}H${W}`} fill="none" stroke={B.ink} strokeWidth={5 * k} /><path d={d} fill="none" stroke={B.accent} strokeWidth={11 * k} strokeLinejoin="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - q} /><circle cx={X(e)} cy={Y(it.points[e])} r={15 * k * pop((t - 0.9) / 0.25) * (t > 0.9 ? 1 : 0)} fill={B.accent} /></svg><div style={{display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24 * k, color: B.ink, marginTop: 10 * k}}>{(it.labels || []).map((l) => <span key={l}>{l}</span>)}</div>{it.source ? <div style={{fontFamily: MONO, fontSize: 20 * k, color: B.ink, opacity: 0.6, marginTop: 6 * k, textAlign: 'left'}}>{it.source}</div> : null}</div>;
  },
  strip: ({it, k, W}) => <div style={{position: 'relative', width: W, boxSizing: 'border-box', background: it.colour || '#a9b8ee', color: it.light ? '#fff' : B.ink, padding: `${22 * k}px ${30 * k}px`, borderRadius: 8 * k, textAlign: 'left'}}><div style={{fontFamily: HEAD, fontSize: Math.min(62 * k, (W - 120 * k) / (it.text.length * 0.44)), textTransform: 'uppercase', lineHeight: 1.1, whiteSpace: 'nowrap'}}>{it.text}</div>{it.number ? <div style={{position: 'absolute', right: 16 * k, top: 12 * k, fontFamily: MONO, fontWeight: 700, fontSize: 20 * k}}>{it.number}</div> : null}</div>,
  cross: ({it, W, t}) => <svg width={W} height={W} viewBox="0 0 100 100"><path d="M12 12 L88 88" stroke={B.accent} strokeWidth="11" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - ease(t / 0.14)} /><path d="M88 12 L12 88" stroke={B.accent} strokeWidth="11" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - ease((t - 0.12) / 0.14)} opacity={t > 0.12 ? 1 : 0} /></svg>,
  stopwatch: ({it, k, W, t}) => { // counts up to value seconds, the ring fills with it
    const v = (it.value || 3) * cl(t / (it.count || 1.4)), q = v / (it.of || it.value || 3);
    return <svg width={W} height={W * 1.16} viewBox="0 0 200 232" style={{filter: drop}}><rect x="86" y="2" width="28" height="18" rx="6" fill={B.ink} /><rect x="94" y="16" width="12" height="18" fill={B.ink} /><rect x="160" y="38" width="22" height="12" rx="5" fill={B.ink} transform="rotate(45 171 44)" /><circle cx="100" cy="130" r="96" fill={B.ink} /><circle cx="100" cy="130" r="82" fill="#fff" /><circle cx="100" cy="130" r="70" fill="none" stroke="#e4e4e6" strokeWidth="12" /><circle cx="100" cy="130" r="70" fill="none" stroke={B.accent} strokeWidth="12" pathLength="1" strokeDasharray={`${q} 1`} transform="rotate(-90 100 130)" opacity={q > 0.002 ? 1 : 0} /><text x="100" y="148" textAnchor="middle" fontFamily={SANS} fontWeight="800" fontSize="50" fill={B.ink}>{v.toFixed(1)}</text></svg>;
  },
  phone: ({it, k, W}) => <div style={{width: W, height: W * 2.02, boxSizing: 'border-box', background: '#111113', borderRadius: W * 0.15, padding: W * 0.035, filter: drop}}><div style={{position: 'relative', width: '100%', height: '100%', overflow: 'hidden', borderRadius: W * 0.12, background: '#e9e9ec', display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: MONO, fontSize: 24 * k, color: B.ink}}>{it.src ? <Img src={staticFile(it.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: it.focus || '50% 0%'}} /> : it.label || 'YOUR SCREENSHOT'}</div></div>,
};

export const Board = ({T, s}) => {
  const {width, height} = useVideoConfig(), tall = height > width, box = boardBox(s, tall), W = (width * box.width) / 100, H = (height * box.height) / 100, k = Math.min(width, height) / 1080 * (tall ? 1 : isSplit(s) ? 0.9 : 1.15);
  const cream = s.paper === 'cream', c = B.cell * (Math.min(width, height) / 1080), life = (T - s.from) / Math.max(0.1, s.to - s.from);
  const bg = cream ? {background: B.paper} : {backgroundColor: B.canvas, backgroundImage: `linear-gradient(${B.grid} 2px,transparent 2px),linear-gradient(90deg,${B.grid} 2px,transparent 2px)`, backgroundSize: `${c}px ${c}px`};
  return <div style={{position: 'absolute', ...pct(box), overflow: 'hidden', ...bg}}>
    <AbsoluteFill style={{transform: `scale(${1 + (s.push ?? 0.025) * cl(life)})`}}>{(s.items || []).map((it, i) => {
      const at = it.at ?? s.from + 0.1 + i * 0.3;
      if (T < at || (it.out && T > it.out + 0.2)) return null;
      const t = T - at, gone = it.out ? ease((T - it.out) / 0.2) : 0, still = it.kind === 'headline' || it.kind === 'stamp' || it.kind === 'cross', q = still ? 1 : pop(t / 0.36), K = KINDS[it.kind];
      if (!K) throw new Error(`board item ${i + 1}: unknown kind "${it.kind}". Use one of: ${Object.keys(KINDS).join(', ')}`);
      return <div key={i} style={{position: 'absolute', left: `${it.x ?? 50}%`, top: `${it.y ?? 50}%`, zIndex: it.z ?? i, opacity: cl(t / 0.1) * (1 - gone), transform: `translate(${it.anchor === 'left' ? 0 : -50}%,-50%) translateY(${(1 - q) * 46 * k + gone * 30 * k}px) rotate(${(it.rot || 0) + (1 - q) * 4}deg) scale(${0.9 + 0.1 * q})`}}><K it={{...it, now: T}} k={k} W={((it.w ?? 40) * W) / 100} H={H} t={t} /></div>;
    })}</AbsoluteFill>
  </div>;
};
