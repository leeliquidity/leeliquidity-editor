// Data-driven edit: edit.json says WHAT happens and when, style.json says how it LOOKS, words.json has the timed words.
// Keep all three separate: the same edit can then be shown in several styles by swapping style.json only.
import React from 'react';
import {registerRoot, Composition, AbsoluteFill, OffthreadVideo, Img, staticFile, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender} from 'remotion';
import EDIT from './edit.json';
import S from './style.json';
import WORDS from './words.json';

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
const Face = ({T}) => {
  const L = EDIT.shots?.length ? EDIT.shots : [{from: 0, zoom: 1, x: 50, y: 35}];
  let i = 0;
  while (i < L.length - 1 && T >= L[i + 1].from) i++;
  const s = L[i], end = L[i + 1]?.from ?? EDIT.duration;
  const z = (s.zoom ?? 1) + S.motion.push * cl((T - s.from) / Math.max(1.5, end - s.from));
  return <AbsoluteFill style={{overflow: 'hidden', background: S.bg}}>{EDIT.video ? <OffthreadVideo muted src={staticFile(EDIT.video)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${s.x ?? 50}% ${s.y ?? 35}%`, transform: `scale(${z})`, transformOrigin: `${s.x ?? 50}% ${s.y ?? 35}%`, filter: S.grade}} /> : null}</AbsoluteFill>;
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
  const C = S.captions, up = C.upper ? 'uppercase' : 'none';
  const text = q.l.map((w) => w[0]).join(' ');
  const size = Math.min((C.size * height) / 1080, (width * 0.86) / (text.length * (C.upper ? 0.66 : 0.56)));
  return <div style={{position: 'absolute', left: `${C.x ?? 0}%`, width: `${C.width ?? 100}%`, top: `${height > width && !C.anyY ? Math.min(C.y, 60) : C.y}%`, textAlign: C.align || 'center', fontFamily: FONT, fontWeight: C.weight, fontSize: size, lineHeight: 1.1, letterSpacing: '-.02em', textTransform: up, color: C.color, textShadow: C.shadow}}>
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
const KIND = {big: Big, side: Side, count: Count, list: List, image: Shot, clip: Clip};

const Scene = ({T, s}) => {
  const K = KIND[s.type], W = S.motion.wipe, a = OUT(cl((T - s.from) / W)), z = OUT(cl((T - s.to + W) / W));
  const move = s.from <= 0 && T < W ? 0 : 100 * (1 - a), cover = s.over ? 'transparent' : S.sceneBg;
  return <AbsoluteFill style={{background: cover, fontFamily: FONT, opacity: s.over ? Math.min(s.from > 0 ? a : 1, 1 - z) : 1, transform: s.over || S.motion.cut === 'hard' ? 'none' : `translateX(${move - 100 * z}%)`, overflow: 'hidden'}}><K T={T} s={s} /></AbsoluteFill>;
};
const Edit = () => {
  const T = useT();
  return <AbsoluteFill style={{background: S.bg}}><Face T={T} />{EDIT.scenes.filter((s) => T >= s.from && T < s.to).map((s, i) => <Scene key={s.from + s.type + i} T={T} s={s} />)}<Captions T={T} /></AbsoluteFill>;
};
registerRoot(() => <Composition id="Edit" component={Edit} width={EDIT.width} height={EDIT.height} fps={EDIT.fps} durationInFrames={Math.round(EDIT.duration * EDIT.fps)} />);
