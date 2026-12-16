import React from 'react';
import {AbsoluteFill, interpolate, OffthreadVideo, Sequence, staticFile} from 'remotion';
import {appear, sid, Subtitle, Timeline, useSec, window_} from './common';
import raw from './data/chlemon.json';
import {C, FONT} from './theme';

const tl = raw as Timeline;
const S = (id: string) => sid(tl, id);
const fr = (s: number) => Math.round(s * tl.fps);

// 3Dの背景（Blenderで描画）。tools/blender/lemon.py の SHOTS と同じ区切り。
const SHOTS = [
  {name: 'A', t0: 0, t1: S('lemon-02').start},
  {name: 'B', t0: S('lemon-02').start, t1: S('lemon-03').start},
  {name: 'C', t0: S('lemon-03').start, t1: S('lemon-04').start},
  {name: 'D', t0: S('lemon-04').start, t1: S('lemon-05').start},
  {name: 'E', t0: S('lemon-05').start, t1: tl.total},
];

const BREAKS: Record<string, string[]> = {
  'lemon-04': ['その檸檬の色彩はガチャガチャした色の階調を', 'ひっそりと紡錘形の身体の中へ吸収してしまって、カーンと冴えかえっていた。'],
  'lemon-05': ['もう十分後にはあの丸善が美術の棚を', '中心として大爆発をするのだったらどんなにおもしろいだろう。'],
};

const shadow = '0 2px 18px rgba(8,6,20,0.95), 0 0 6px rgba(8,6,20,0.9)';

/** 冒頭の題と、終わりの出典。 */
const Titles: React.FC = () => {
  const t = useSec();
  const head = window_(t, 0.2, S('lemon-01').start - 0.2, 0.6);
  const foot = appear(t, tl.total - 2.6, 0.6) * (1 - appear(t, tl.total - 0.4, 0.4));
  return (
    <>
      {head > 0.001 && (
        <div style={{position: 'absolute', left: 0, right: 0, top: 120, textAlign: 'center', opacity: head, fontFamily: FONT, color: C.text, textShadow: shadow}}>
          <div style={{fontSize: 96, fontWeight: 700, letterSpacing: 24}}>檸檬</div>
          <div style={{fontSize: 34, marginTop: 10, color: C.purpleSoft, letterSpacing: 6}}>梶井基次郎　1925年</div>
        </div>
      )}
      {foot > 0.001 && (
        <div style={{position: 'absolute', left: 0, right: 0, bottom: 70, textAlign: 'center', opacity: foot, fontFamily: FONT, fontSize: 30, color: C.dim, textShadow: shadow}}>
          原文：青空文庫「檸檬」より抜粋
        </div>
      )}
    </>
  );
};

export const Lemon: React.FC = () => {
  const t = useSec();
  const fadeOut = interpolate(t, [tl.total - 1.4, tl.total - 0.2], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const fadeIn = interpolate(t, [0, 0.8], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: Math.min(fadeIn, fadeOut)}}>
        {SHOTS.map((s) => (
          <Sequence key={s.name} from={fr(s.t0)} durationInFrames={fr(s.t1) - fr(s.t0)}>
            <OffthreadVideo src={staticFile(`shots/lemon_${s.name}.mp4`)} muted style={{width: '100%', height: '100%'}} />
          </Sequence>
        ))}
      </AbsoluteFill>
      <Titles />
      <Subtitle tl={tl} breaks={BREAKS} />
    </AbsoluteFill>
  );
};
