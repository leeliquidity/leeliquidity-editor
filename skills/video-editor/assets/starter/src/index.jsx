// Data-driven edit: edit.json says WHAT happens and when, style.json says how it LOOKS, words.json has the timed words.
// Keep all three separate: the same edit can then be shown in several styles by swapping style.json only.
import React from 'react';
import {registerRoot, Composition, AbsoluteFill, OffthreadVideo, Img, staticFile, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender} from 'remotion';
import EDIT from './edit.json';
import S from './style.json';
import WORDS from './words.json';
import {Stage} from './stage.jsx';
import {Board, isSplit, faceBox, pct} from './board.jsx';

const fontWait = S.fontFile ? delayRender('font') : null;
if (S.fontFile) new FontFace('EditFont', `url(${staticFile(S.fontFile)})`).load().then((f) => {document.fonts.add(f); continueRender(fontWait);});
const FONT = `${S.fontFile ? 'EditFont,' : ''}${S.font}`;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const OUT = Easing.bezier(0.15, 0, 0.15, 1);
const useT = () => useCurrentFrame() / useVideoConfig().fps;
const inn = (T, at, d = S.motion.in) => OUT(cl((T - at) / d));
const enter = (p) => ({
  slide: {opacity: cl(p * 1.6), transform: `translateX(${-60 * (1 - p)}px)`},
  rise: {opacity: cl(p * 1.6), transform: `translateY(${50 * (1 - p)}px)`},
  slam: {opacity: cl(p * 3), transform: `scale(${1.35 - 0.35 * p})`},
  fade: {opacity: p},
}[S.motion.type] || {});

// ---- speaker: slow push on each shot, focus keeps the face where the captions are not
const Face = ({T, split}) => {
  const {width, height} = useVideoConfig();
  const L = EDIT.shots?.length ? EDIT.shots : [{from: 0, zoom: 1, x: 50, y: 35}];
  let i = 0;
  while (i < L.length - 1 && T >= L[i + 1].from) i++;
  const s = L[i], end = L[i + 1]?.from ?? EDIT.duration;
  const z = (s.zoom ?? 1) + S.motion.push * cl((T - s.from) / Math.max(1.5, end - s.from));
  const x = split?.faceX ?? s.x ?? 50, y = split?.faceY ?? s.y ?? 35, zoom = split?.faceZoom ? split.faceZoom + z - (s.zoom ?? 1) : z; // on a split board the speaker keeps to their own half
  return <div style={{position: 'absolute', ...pct(faceBox(split, height > width)), overflow: 'hidden', background: S.bg}}>{EDIT.video ? <OffthreadVideo muted src={staticFile(EDIT.video)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${x}% ${y}%`, transform: `scale(${zoom})`, transformOrigin: `${x}% ${y}%`, filter: S.grade}} /> : null}</div>;
};

// ---- captions: 2-3 words, broken at pauses and punctuation, one highlighted word
const strong = new Set((EDIT.highlight || []).map((w) => w.toLowerCase()));
const bare = (w) => w.toLowerCase().replace(/[^\p{L}\p{N}$%]/gu, '');
const WEAK = new Set('a an the to of and or but by from in on at for with my your our their his her its is are was i we you if that this'.split(' ')); // a line should not end on these
const LINES = (() => {
  const out = [];
  let c = [];
  WORDS.forEach((w, i) => {
    c.push(w);
    const n = WORDS[i + 1];
    if (!n || w[3] || /[.,!?;:]$/.test(w[0]) || n[1] - w[2] > 0.35) {out.push(c); c = [];} // a 4th value in words.json ([word, start, end, 1]) forces a break
    else if (c.length >= S.captions.words) {
      const carry = c.length > 1 && WEAK.has(bare(w[0])) ? [c.pop()] : [];
      out.push(c); c = carry;
    }
  });
  return out.map((l, i) => ({l, a: l[0][1], b: Math.min(out[i + 1]?.[0][1] ?? 1e9, l[l.length - 1][2] + 0.5)}));
})();
const Captions = ({T}) => {
  const {width, height} = useVideoConfig();
  const g = EDIT.scenes.find((s) => T >= s.from && T < s.to && s.captions === false);
  const q = LINES.find((x) => T >= x.a && T < x.b);
  const late = q && EDIT.scenes.some((s) => s.captions === false && q.a >= s.from && q.a < s.to); // a line that began under a caption-free scene does not pop up as it ends
  if (!q || g || late || S.captions.show === false) return null;
  const board = EDIT.scenes.find((s) => s.type === 'board' && T >= s.from && T < s.to), split = isSplit(board), tall = height > width;
  // on a board the words turn to the accent colour: along the seam when split, above the board when full
  const C = board ? {...S.captions, size: S.captions.boardSize ?? S.captions.size, color: S.captions.boardColor || S.accent, hitColor: S.captions.boardColor || S.accent, hitBox: null, box: null, shadow: 'none', x: 0, align: 'center', anyY: true, width: split && !tall ? 50 : 100, y: board.captionY ?? (split ? (tall ? 45.6 : 90) : 12)} : S.captions, up = C.upper ? 'uppercase' : 'none';
  const text = q.l.map((w) => w[0]).join(' ');
  const size = Math.min((((!tall && C.wideSize) || C.size) * height) / 1080, (width * 0.86 * (split && !tall ? 0.5 : 1)) / (text.length * (C.upper ? 0.66 : 0.56)));
  return <div style={{position: 'absolute', left: `${C.x ?? 0}%`, width: `${C.width ?? 100}%`, top: `${height > width && !C.anyY ? Math.min(C.y, 60) : (!tall && !board && C.wideY) || C.y}%`, textAlign: C.align || 'center', fontFamily: FONT, fontWeight: C.weight, fontSize: size, lineHeight: 1.1, letterSpacing: '-.02em', textTransform: up, color: C.color, textShadow: C.shadow}}>
    <span style={{display: 'inline-block', padding: C.box ? '.12em .35em' : 0, background: C.box || 'none', borderRadius: '.22em'}}>
      {q.l.map(([w, a], i) => {
        const hit = strong.has(bare(w)), p = C.wordByWord ? inn(T, a - 0.03, 0.12) : inn(T, q.a - 0.03, 0.12);
        return <span key={i} style={{display: 'inline-block', marginRight: i < q.l.length - 1 ? '.25em' : 0, ...enter(p), color: hit ? C.hitColor : undefined, background: hit && C.hitBox ? C.hitBox : undefined, padding: hit && C.hitBox ? '0 .18em' : 0, borderRadius: '.15em'}}>{w}</span>;
      })}
    </span>
  </div>;
};

// ---- graphics, one per idea. Add your own component here for every line that deserves its own picture.
const Panel = ({children, style}) => <div style={{background: S.panel, color: S.ink, borderRadius: S.radius, boxShadow: S.shadow, ...style}}>{children}</div>;
const Big = ({T, s}) => <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: '0 7%'}}>{s.lines.map((l, i) => <div key={i} style={{...enter(inn(T, l.at ?? s.from + i * 0.35)), fontSize: (l.size || 120) * (useVideoConfig().height / 1080), fontWeight: l.heavy ? 800 : 500, color: l.accent ? S.accent : S.ink, letterSpacing: '-.04em', lineHeight: 1.08}}>{l.text}</div>)}</AbsoluteFill>;
const Side = ({T, s}) => { // words beside the face: use with over: true, and move the face away with shots.x or zoom
  const k = useVideoConfig().height / 1080, r = s.side === 'right';
  return <AbsoluteFill style={{background: `linear-gradient(${r ? 270 : 90}deg,rgba(0,0,0,.82) 0%,rgba(0,0,0,.65) 32%,rgba(0,0,0,0) 60%)`, justifyContent: 'center', alignItems: r ? 'flex-end' : 'flex-start', padding: `0 ${90 * k}px`}}>{s.lines.map((l, i) => <div key={i} style={{...enter(inn(T, l.at ?? s.from + i * 0.35)), transformOrigin: r ? '100% 50%' : '0 50%', whiteSpace: 'nowrap', fontSize: (l.size || (l.accent ? 140 : 96)) * k, fontWeight: l.heavy || l.accent ? 800 : 600, color: l.accent ? S.accent : '#fff', letterSpacing: '-.04em', lineHeight: 1.04, textShadow: '0 4px 24px rgba(0,0,0,.6)'}}>{l.text}</div>)}</AbsoluteFill>;
};
const Count = ({T, s}) => {
  const {width, height} = useVideoConfig(), p = OUT(cl((T - (s.at ?? s.from)) / (s.count ?? 1.2))), v = s.start + (s.end - s.start) * p, k = height / 1080;
  const longest = `${s.prefix || ''}${Math.round(Math.max(Math.abs(s.start), Math.abs(s.end))).toLocaleString('en-US')}${s.suffix || ''}`.length, fit = Math.min((s.size || 260) * k, (width * 0.9) / (longest * 0.58)); // never wider than the screen
  return <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}><div style={{fontSize: fit, lineHeight: 1, fontWeight: 800, letterSpacing: '-.06em', color: S.accent, fontVariantNumeric: 'tabular-nums'}}>{s.prefix || ''}{Math.round(v).toLocaleString('en-US')}{s.suffix || ''}</div>{s.label ? <div style={{...enter(inn(T, s.labelAt ?? s.from)), fontSize: (s.labelSize || 64) * k, fontWeight: 700, marginTop: 20 * k, color: S.ink}}>{s.label}</div> : null}{s.source ? <div style={{fontSize: 26, color: S.ink, opacity: 0.55, marginTop: 16}}>Source: {s.source}</div> : null}</AbsoluteFill>;
};
const List = ({T, s}) => { const {width, height} = useVideoConfig(), tall = height > width, f = tall ? width * 0.058 : 58 * (height / 1080); return <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', gap: f * 0.45}}>{s.items.map((it, i) => <Panel key={i} style={{...enter(inn(T, it.at ?? s.from + i * 0.4)), width: tall ? '86%' : '62%', padding: `${f * 0.5}px ${f * 0.75}px`, fontSize: f, fontWeight: 700, borderLeft: `${Math.round(f * 0.2)}px solid ${S.accent}`}}>{it.text}</Panel>)}</AbsoluteFill>; };
const Shot = ({T, s}) => { // screenshot, photo or advert: real pictures only, blurred first with blur.py if they show private details
  const q = (T - s.from) / (s.to - s.from), tall = s.scroll ? {objectFit: 'cover', objectPosition: `50% ${q * 100}%`, height: '100%'} : {maxHeight: '100%'};
  return <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}><div style={{...enter(inn(T, s.from)), height: '78%', maxWidth: '86%', display: 'flex', overflow: 'hidden', borderRadius: S.radius, boxShadow: S.shadow, scale: String(1 + 0.04 * q)}}><Img src={staticFile(s.src)} style={{maxWidth: '100%', ...tall}} /></div>{s.note ? <div style={{position: 'absolute', bottom: '3.5%', fontSize: 26, color: S.ink, opacity: 0.75}}>{s.note}</div> : null}</AbsoluteFill>;
};
const Clip = ({s}) => <AbsoluteFill><OffthreadVideo muted src={staticFile(s.src)} startFrom={0} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>;
// ---- explainer and number graphics. side: 'left' | 'right' with over: true keeps the face in view (tall video: the card sits at chest height, just above the captions; move it with bottom, in percent)
const Place = ({s, children}) => {
  const {width, height} = useVideoConfig(), tall = height > width, k = Math.min(width, height) / 1080;
  const box = !s.side ? {inset: 0, alignItems: 'center'} : tall ? {left: '6%', right: '18%', bottom: `${s.bottom ?? 42}%`, alignItems: 'stretch'} : {[s.side]: '4.5%', width: '34%', top: 0, bottom: 0, alignItems: 'stretch'};
  return <div style={{position: 'absolute', display: 'flex', flexDirection: 'column', justifyContent: 'center', ...box}}>{children(k, s.side ? '100%' : tall ? '76%' : '56%')}</div>;
};
const Head = ({s, k}) => (s.title || s.source ? <div style={{display: 'flex', justifyContent: 'space-between', gap: 24 * k, fontSize: 28 * k, fontWeight: 600, opacity: 0.72, marginBottom: 26 * k}}><span>{s.title}</span><span>{s.source ? `Source: ${s.source}` : ''}</span></div> : null);
const num = (s, v) => `${s.prefix || ''}${v.toLocaleString('en-US', {minimumFractionDigits: s.decimals || 0, maximumFractionDigits: s.decimals || 0})}${s.suffix || ''}`;
const Phrase = ({T, s}) => <Place s={s}>{(k) => { // small slanted lead, then the word that matters, then an optional marker stroke
  const fit = (x, f, w) => Math.min(f * k, w / (x.length * 0.6)), {width, height} = useVideoConfig(), W = width * (!s.side ? 0.84 : height > width ? 0.76 : 0.34);
  const lead = (x, at) => <div style={{...enter(inn(T, at)), fontFamily: S.leadFont || 'Georgia,serif', fontStyle: 'italic', fontWeight: 400, fontSize: fit(x, 74, W * 1.15), lineHeight: 1.15}}>{x}</div>;
  const at = s.at ?? s.from + 0.5, m = OUT(cl((T - at - 0.25) / 0.35));
  return <div style={{color: s.over && !s.onLight ? '#fff' : S.ink, textAlign: s.side ? 'left' : 'center', textShadow: s.over && !s.onLight ? '0 3px 22px rgba(0,0,0,.6)' : 'none'}}>
    {s.lead ? lead(s.lead, s.leadAt ?? s.from) : null}
    <div style={{...enter(inn(T, at)), position: 'relative', display: 'inline-block', fontSize: fit(s.key, s.size || 190, W), fontWeight: 800, letterSpacing: '-.05em', lineHeight: 1.08, whiteSpace: 'nowrap'}}>
      {s.mark ? <div style={{position: 'absolute', left: '-2%', width: `${104 * m}%`, bottom: '.09em', height: '.3em', background: S.marker || S.accent, borderRadius: '.08em', opacity: s.over && !s.onLight ? 0.75 : 1}} /> : null}
      <span style={{position: 'relative'}}>{s.key}</span></div>
    {s.tail ? lead(s.tail, s.tailAt ?? at + 0.5) : null}
  </div>;
}}</Place>;
const Bars = ({T, s}) => <Place s={s}>{(k, w) => { // always from zero, so the lengths stay true
  const top = s.max || Math.max(...s.items.map((b) => b.value));
  return <Panel style={{...enter(inn(T, s.from)), width: w, boxSizing: 'border-box', padding: 44 * k}}><Head s={s} k={k} />{s.items.map((b, i) => {
    const q = OUT(cl((T - (b.at ?? s.from + 0.4 + i * 0.5)) / 0.9));
    return <div key={i} style={{marginTop: i ? 28 * k : 0}}><div style={{display: 'flex', justifyContent: 'space-between', fontSize: 42 * k, fontWeight: 700, marginBottom: 10 * k}}><span>{b.label}</span><span style={{fontVariantNumeric: 'tabular-nums', opacity: cl(q * 4)}}>{num(s, b.value * q)}</span></div><div style={{height: 34 * k, borderRadius: 17 * k, background: S.track || 'rgba(128,128,128,.22)', overflow: 'hidden'}}><div style={{width: `${(100 * b.value * q) / top}%`, height: '100%', borderRadius: 17 * k, background: b.accent === false ? S.ink : S.accent, opacity: b.accent === false ? 0.45 : 1}} /></div></div>;
  })}</Panel>;
}}</Place>;
const Meter = ({T, s}) => <Place s={s}>{(k, w) => { // a share of a whole
  const q = OUT(cl((T - (s.at ?? s.from + 0.2)) / (s.count ?? 1.1))), R = 150, C = 2 * Math.PI * R, share = s.value / (s.of || 100), {width, height} = useVideoConfig(), row = s.side && height > width, D = row ? 230 : 380; // in tall video beside a face: a low, wide card
  return <Panel style={{...enter(inn(T, s.from)), width: w, boxSizing: 'border-box', padding: 44 * k, textAlign: row ? 'left' : 'center'}}><Head s={s} k={k} /><div style={{display: 'flex', flexDirection: row ? 'row' : 'column', alignItems: 'center', gap: (row ? 40 : 22) * k}}><div style={{position: 'relative', flexShrink: 0, width: D * k, height: D * k}}><svg viewBox="0 0 380 380" width="100%" height="100%"><circle cx="190" cy="190" r={R} fill="none" stroke={S.track || 'rgba(128,128,128,.22)'} strokeWidth="36" /><circle cx="190" cy="190" r={R} fill="none" stroke={S.accent} strokeWidth="36" strokeLinecap="round" strokeDasharray={`${C * share * q} ${C}`} opacity={q > 0.002 ? 1 : 0} transform="rotate(-90 190 190)" /></svg><div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: ((Math.min(92, 400 / num(s, s.value).length) * D) / 380) * k, fontWeight: 800, letterSpacing: '-.04em', fontVariantNumeric: 'tabular-nums'}}>{num(s, s.value * q)}</div></div>{s.label ? <div style={{fontSize: 42 * k, fontWeight: 600}}>{s.label}</div> : null}</div></Panel>;
}}</Place>;
const Slider = ({T, s}) => <Place s={s}>{(k, w) => { // from one number to another; the handle and the number move together
  const q = OUT(cl((T - (s.at ?? s.from + 0.3)) / (s.count ?? 1.3))), lo = s.min ?? 0, hi = s.max ?? Math.max(s.start, s.end) * 1.15, v = s.start + (s.end - s.start) * q, x = (100 * (v - lo)) / (hi - lo);
  return <Panel style={{...enter(inn(T, s.from)), width: w, boxSizing: 'border-box', padding: 48 * k}}><Head s={s} k={k} /><div style={{fontSize: Math.min(170, 900 / Math.max(num(s, s.end).length, num(s, s.start).length)) * k, fontWeight: 800, letterSpacing: '-.05em', lineHeight: 1, fontVariantNumeric: 'tabular-nums'}}>{num(s, v)}</div>{s.label ? <div style={{fontSize: 42 * k, fontWeight: 600, marginTop: 12 * k, opacity: 0.8}}>{s.label}</div> : null}<div style={{position: 'relative', height: 20 * k, borderRadius: 10 * k, margin: `${46 * k}px ${22 * k}px ${16 * k}px`, background: S.track || 'rgba(128,128,128,.22)'}}><div style={{width: `${x}%`, height: '100%', borderRadius: 10 * k, background: S.accent}} /><div style={{position: 'absolute', left: `${x}%`, top: '50%', width: 52 * k, height: 52 * k, marginLeft: -26 * k, marginTop: -26 * k, borderRadius: '50%', background: '#fff', border: `${9 * k}px solid ${S.accent}`, boxSizing: 'border-box', boxShadow: '0 6px 18px rgba(0,0,0,.35)'}} /></div></Panel>;
}}</Place>;
const KIND = {big: Big, side: Side, count: Count, list: List, image: Shot, clip: Clip, phrase: Phrase, bars: Bars, meter: Meter, slider: Slider, board: Board, stage: Stage};

const Scene = ({T, s}) => {
  const K = KIND[s.type], W = S.motion.wipe, a = OUT(cl((T - s.from) / W)), z = OUT(cl((T - s.to + W) / W));
  const move = s.from <= 0 && T < W ? 0 : 100 * (1 - a), split = isSplit(s), cover = s.over || split ? 'transparent' : S.sceneBg;
  return <AbsoluteFill style={{background: cover, fontFamily: FONT, opacity: s.over ? Math.min(s.from > 0 ? a : 1, 1 - z) : 1, transform: s.over || split || S.motion.cut === 'hard' ? 'none' : `translateX(${move - 100 * z}%)`, overflow: 'hidden'}}><K T={T} s={s} /></AbsoluteFill>;
};
const Edit = () => {
  const T = useT(), split = EDIT.scenes.find((s) => isSplit(s) && T >= s.from && T < s.to);
  return <AbsoluteFill style={{background: S.bg}}><Face T={T} split={split} />{EDIT.scenes.filter((s) => T >= s.from && T < s.to).map((s, i) => <Scene key={s.from + s.type + i} T={T} s={s} />)}<Captions T={T} /></AbsoluteFill>;
};
registerRoot(() => <Composition id="Edit" component={Edit} width={EDIT.width} height={EDIT.height} fps={EDIT.fps} durationInFrames={Math.round(EDIT.duration * EDIT.fps)} />);
