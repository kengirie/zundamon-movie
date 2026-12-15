import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, staticFile} from 'remotion';
import {appear, ChapterCard, sid, Subtitle, Timeline, useSec, window_} from './common';
import raw from './data/ch3.json';
import {C, FONT, MONO} from './theme';

const tl = raw as Timeline;
const S = (id: string) => sid(tl, id);
const FPS = tl.fps;
const fr = (s: number) => Math.round(s * FPS);

// 3Dの背景（Blenderで描画した断片）。tools/blender/ch3.py の SHOTS と同じ区切り。
const SHOTS: {name: string; t0: number; t1: number}[] = [
  {name: 'A', t0: 0, t1: S('3-02').start},
  {name: 'B', t0: S('3-02').start, t1: S('3-05').start},
  {name: 'C', t0: S('3-05').start, t1: S('3-07').start},
  {name: 'D', t0: S('3-07').start, t1: S('3-10').start},
  {name: 'E', t0: S('3-10').start, t1: S('3-12').start},
  {name: 'F', t0: S('3-12').start, t1: S('3-16').start},
  {name: 'G', t0: S('3-16').start, t1: S('3-17').start},
  {name: 'H', t0: S('3-17').start, t1: tl.total},
];

/** 画面の上や横に出す、くっきりした日本語のラベル。 */
const Label: React.FC<{from: string; to: string; style?: React.CSSProperties; children: React.ReactNode; mono?: boolean; size?: number; color?: string}> = ({from, to, style, children, mono, size = 54, color = C.text}) => {
  const t = useSec();
  const o = window_(t, S(from).start - 0.1, S(to).end + 0.2, 0.5);
  if (o <= 0.001) return null;
  return (
    <div style={{position: 'absolute', opacity: o, transform: `translateY(${(1 - o) * 14}px)`, fontFamily: mono ? MONO : FONT,
      fontSize: size, fontWeight: 600, color, textAlign: 'center', textShadow: '0 2px 18px rgba(8,6,20,0.95), 0 0 6px rgba(8,6,20,0.9)', ...style}}>
      {children}
    </div>
  );
};
const top: React.CSSProperties = {left: 0, right: 0, top: 70};

const Overlays: React.FC = () => (
  <>
    <Label from="3-01" to="3-01" style={top} size={84}>2020年11月7日</Label>
    <Label from="3-02" to="3-02" style={top}>ソースコードを共有するサイト「GitHub」</Label>
    <Label from="3-03" to="3-03" style={{...top, color: C.purpleSoft}} mono size={50}>basic server relay code</Label>
    <Label from="3-04" to="3-04" style={top}>リレーの基本のコード</Label>
    <Label from="3-05" to="3-05" style={top} size={72}>fiatjaf</Label>
    <Label from="3-06" to="3-06" style={top} size={46}>本名ではなく、ネット上の名前だとされる</Label>
    <Label from="3-07" to="3-07" style={top}>11月9日　README（考え方の説明）が加わる</Label>
    <Label from="3-08" to="3-08" style={top}>11月16日　NIP-01（基本のプロトコル）</Label>
    <Label from="3-09" to="3-09" style={top}>同じ日に、名前が「nostr」に決まる</Label>
    <Label from="3-10" to="3-10" style={{...top, color: C.purpleSoft}} mono size={44}>Notes and Other Stuff Transmitted by Relays</Label>
    <Label from="3-11" to="3-11" style={top} size={48}>リレーによって運ばれる、ノートとそのほかのもの</Label>
    <Label from="3-12" to="3-12" style={top} size={46}>検閲に強い、世界規模のSNS（READMEの説明）</Label>
    <Label from="3-13" to="3-13" style={top}>中央のサーバーに頼らない</Label>
    <Label from="3-14" to="3-14" style={top}>署名があるので、改ざんできない</Label>
    <Label from="3-15" to="3-15" style={top}>リレーは、誰でも運営できる</Label>
    <Label from="3-16" to="3-16" style={top} size={48}>Twitterへの不満への応え、ともいわれる</Label>
    <Label from="3-17" to="3-17" style={top} size={60}>注目したいのは、ライセンス</Label>
    <Label from="3-18" to="3-19" style={{...top, color: C.purpleSoft}} mono size={84}>Public domain</Label>
    <Label from="3-19" to="3-19" style={{...top, top: 190}} size={48}>誰も権利を主張しない、という宣言</Label>
  </>
);

export const Ch3_3D: React.FC = () => (
  <AbsoluteFill style={{background: C.bg}}>
    {SHOTS.map((s) => (
      <Sequence key={s.name} from={fr(s.t0)} durationInFrames={fr(s.t1) - fr(s.t0)}>
        <OffthreadVideo src={staticFile(`shots/ch3_${s.name}.mp4`)} muted style={{width: '100%', height: '100%'}} />
      </Sequence>
    ))}
    <ChapterCard no={3} title="誕生" sub="2020年11月、最初のコード" until={S('3-01').start - 0.3} />
    <Overlays />
    <Subtitle tl={tl} />
  </AbsoluteFill>
);
