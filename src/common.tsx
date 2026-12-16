import React from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT, H, W} from './theme';

export type Sentence = {id: string; text: string; start: number; end: number};
export type Timeline = {chapter: number; fps: number; leadIn: number; total: number; durationInFrames: number; sentences: Sentence[]};

export const useSec = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  return f / fps;
};

const ease = Easing.bezier(0.22, 1, 0.36, 1);
/** t が start に達してから dur 秒で 0→1。 */
export const appear = (t: number, start: number, dur = 0.6) =>
  interpolate(t, [start, start + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
/** start〜end の間だけ 1、前後は dur 秒でフェード。 */
export const window_ = (t: number, start: number, end: number, dur = 0.5) =>
  Math.min(appear(t, start, dur), 1 - appear(t, end, dur));

export const sid = (tl: Timeline, id: string) => {
  const s = tl.sentences.find((x) => x.id === id);
  if (!s) throw new Error('no sentence ' + id);
  return s;
};

export const Background: React.FC = () => {
  const t = useSec();
  const x = 30 + 12 * Math.sin(t / 7);
  const y = 40 + 8 * Math.cos(t / 9);
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at ${x}% ${y}%, ${C.bg2} 0%, ${C.bg} 70%)`}}>
      <svg width={W} height={H} style={{position: 'absolute', opacity: 0.35}}>
        {Array.from({length: 24}).map((_, i) =>
          Array.from({length: 14}).map((__, j) => (
            <circle key={`${i}-${j}`} cx={40 + i * 80} cy={40 + j * 80} r={1.6} fill={C.line} />
          )),
        )}
      </svg>
    </AbsoluteFill>
  );
};

/** 長い文は、真ん中に近い読点で2行に分ける（語の途中で折れないようにする）。 */
export const splitSub = (text: string): string[] => {
  if (text.length <= 34) return [text];
  const half = text.length / 2;
  let best = -1;
  for (let i = 0; i < text.length - 1; i++) {
    if ('、。'.includes(text[i]) && (best < 0 || Math.abs(i + 1 - half) < Math.abs(best - half))) best = i + 1;
  }
  if (best < 0) best = Math.round(half);
  return [text.slice(0, best), text.slice(best)];
};

export const Subtitle: React.FC<{tl: Timeline; breaks?: Record<string, string[]>}> = ({tl, breaks}) => {
  const t = useSec();
  const cur = tl.sentences.find((s) => t >= s.start - 0.05 && t <= s.end + 0.25);
  if (!cur) return null;
  const o = Math.min(appear(t, cur.start - 0.05, 0.2), 1 - appear(t, cur.end + 0.05, 0.2));
  const lines = breaks?.[cur.id] ?? splitSub(cur.text);
  const size = Math.min(44, Math.floor(1640 / Math.max(...lines.map((l) => l.length))));
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 64, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div
        style={{
          maxWidth: 1700, padding: '14px 36px', borderRadius: 14, background: 'rgba(11,10,20,0.72)',
          color: C.text, fontFamily: FONT, fontSize: size, lineHeight: 1.45, textAlign: 'center', fontWeight: 500,
        }}
      >
        {lines.map((l, i) => (
          <div key={i} style={{whiteSpace: 'nowrap'}}>{l}</div>
        ))}
      </div>
    </div>
  );
};

export const ChapterCard: React.FC<{no: number; title: string; sub: string; until: number}> = ({no, title, sub, until}) => {
  const t = useSec();
  const o = window_(t, 0.2, until - 0.3, 0.7);
  if (o <= 0.001) return null;
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: o, fontFamily: FONT, background: 'rgba(11,10,20,0.88)'}}>
      <div style={{color: C.purple, fontSize: 36, letterSpacing: 10, marginBottom: 18}}>第 {no} 章</div>
      <div style={{color: C.text, fontSize: 110, fontWeight: 700, letterSpacing: 6}}>{title}</div>
      <div style={{width: 160 * appear(t, 0.5, 0.8), height: 3, background: C.purple, margin: '28px 0'}} />
      <div style={{color: C.dim, fontSize: 34}}>{sub}</div>
    </AbsoluteFill>
  );
};

// ---- 図形 ----
export const Hex: React.FC<{x: number; y: number; r?: number; o?: number; color?: string; label?: string; glow?: number}> = ({x, y, r = 60, o = 1, color = C.purple, label, glow = 0}) => {
  const pts = Array.from({length: 6}).map((_, i) => {
    const a = (Math.PI / 3) * i + Math.PI / 6;
    return `${r * Math.cos(a)},${r * Math.sin(a)}`;
  }).join(' ');
  return (
    <g transform={`translate(${x},${y})`} opacity={o}>
      {glow > 0 && <polygon points={pts} fill={color} opacity={0.25 * glow} transform="scale(1.5)" />}
      <polygon points={pts} fill="#1A1433" stroke={color} strokeWidth={4} />
      {label && <text textAnchor="middle" y={8} fill={C.text} fontSize={22} fontFamily={FONT}>{label}</text>}
    </g>
  );
};

export const Envelope: React.FC<{x: number; y: number; s?: number; o?: number; seal?: number; rot?: number}> = ({x, y, s = 1, o = 1, seal = 0, rot = 0}) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`} opacity={o}>
    <rect x={-40} y={-28} width={80} height={56} rx={6} fill="#241C45" stroke={C.purpleSoft} strokeWidth={3} />
    <path d="M-40,-28 L0,6 L40,-28" fill="none" stroke={C.purpleSoft} strokeWidth={3} />
    {seal > 0 && <circle cx={0} cy={6} r={11 * seal} fill={C.purple} stroke={C.text} strokeWidth={2} />}
  </g>
);

export const Silhouette: React.FC<{x: number; y: number; s?: number; o?: number; name?: string}> = ({x, y, s = 1, o = 1, name}) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
    <circle cx={0} cy={-62} r={44} fill="#2A2350" stroke={C.line} strokeWidth={3} />
    <path d="M-92,70 C-92,-4 -52,-12 0,-12 C52,-12 92,-4 92,70 Z" fill="#2A2350" stroke={C.line} strokeWidth={3} />
    {name && <text y={130} textAnchor="middle" fill={C.text} fontSize={40} fontFamily={FONT} fontWeight={600}>{name}</text>}
  </g>
);

export const Tag: React.FC<{children: React.ReactNode; o?: number; y?: number}> = ({children, o = 1, y = 0}) => (
  <div style={{opacity: o, transform: `translateY(${y}px)`, fontFamily: FONT, color: C.text, fontSize: 44, fontWeight: 500, textAlign: 'center'}}>{children}</div>
);
