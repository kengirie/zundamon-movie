import React from 'react';
import {AbsoluteFill} from 'remotion';
import {appear, Background, ChapterCard, Envelope, Hex, Silhouette, sid, Subtitle, Timeline, useSec, window_} from './common';
import raw from './data/ch3.json';
import {C, FONT, MONO, H, W} from './theme';

const tl = raw as Timeline;
const S = (id: string) => sid(tl, id);

const T = (props: React.SVGProps<SVGTextElement> & {x: number; y: number; size?: number; color?: string; weight?: number; mono?: boolean; o?: number}) => {
  const {x, y, size = 40, color = C.text, weight = 500, mono, o = 1, children, ...rest} = props;
  return (
    <text x={x} y={y} fontSize={size} fill={color} fontWeight={weight} fontFamily={mono ? MONO : FONT} textAnchor="middle" opacity={o} {...rest}>
      {children}
    </text>
  );
};

// ---------- シーン1：カレンダー ----------
const Calendar: React.FC<{t: number; hi: number}> = ({t, hi}) => {
  const days = ['日', '月', '火', '水', '木', '金', '土'];
  const cw = 130, ch = 96, x0 = W / 2 - cw * 3.5, y0 = 300;
  return (
    <g>
      <T x={W / 2} y={190} size={60} weight={700}>2020年 11月</T>
      {days.map((d, i) => (
        <T key={d} x={x0 + cw * (i + 0.5)} y={y0 - 24} size={28} color={C.dim}>{d}</T>
      ))}
      {Array.from({length: 30}).map((_, i) => {
        const d = i + 1, col = i % 7, row = Math.floor(i / 7);
        const cx = x0 + cw * (col + 0.5), cy = y0 + ch * (row + 0.5);
        const on = d === 7 ? hi : 0;
        return (
          <g key={d}>
            <rect x={cx - cw / 2 + 6} y={cy - ch / 2 + 6} width={cw - 12} height={ch - 12} rx={12}
              fill={on > 0 ? C.purple : '#16122A'} opacity={on > 0 ? 0.35 + 0.65 * on : 1} stroke={on > 0 ? C.purpleSoft : C.line} strokeWidth={on > 0 ? 4 : 1.5} />
            <T x={cx} y={cy + 13} size={on > 0 ? 40 + 8 * on : 36} color={on > 0 ? '#fff' : C.dim} weight={on > 0 ? 700 : 400}>{d}</T>
          </g>
        );
      })}
    </g>
  );
};

// ---------- 画面の組み立て ----------
export const Ch3: React.FC = () => {
  const t = useSec();
  const lead = tl.leadIn;

  const s1 = [S('3-01').start - 0.4, S('3-02').start];
  const s2 = [S('3-02').start, S('3-05').start];
  const s3 = [S('3-05').start, S('3-07').start];
  const s4 = [S('3-07').start, S('3-10').start];
  const s5 = [S('3-10').start, S('3-12').start];
  const s6 = [S('3-12').start, S('3-16').start];
  const s7 = [S('3-16').start, S('3-17').start];
  const s8 = [S('3-17').start, tl.total];
  const v = (r: number[]) => Math.min(appear(t, r[0], 0.4), 1 - appear(t, r[1] - 0.3, 0.3));
  const hubY = 420;

  return (
    <AbsoluteFill>
      <Background />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute'}}>
        {/* S1 カレンダー */}
        {v(s1) > 0.001 && (
          <g opacity={v(s1)}>
            <Calendar t={t} hi={appear(t, S('3-01').start + 0.2, 0.9)} />
          </g>
        )}

        {/* S2 最初のコード */}
        {v(s2) > 0.001 && (
          <g opacity={v(s2)}>
            <T x={W / 2} y={150} size={44} o={appear(t, S('3-02').start + 0.2)}>GitHub ＝ ソースコードを共有するサイト</T>
            <g opacity={appear(t, S('3-02').start + 0.6)} transform="translate(560,230)">
              <rect width={800} height={330} rx={16} fill="#120F24" stroke={C.line} strokeWidth={2} />
              {[0.8, 0.55, 0.7, 0.35, 0.62, 0.45, 0.78, 0.3].map((w, i) => (
                <rect key={i} x={40 + (i % 3) * 30} y={36 + i * 36} width={560 * w} height={14} rx={7} fill={i % 3 === 0 ? C.purpleDeep : C.line} />
              ))}
            </g>
            <g opacity={appear(t, S('3-03').start + 0.1)} transform="translate(360,640)">
              <rect width={1200} height={90} rx={14} fill="#1A1433" stroke={C.purple} strokeWidth={3} />
              <text x={34} y={58} fontSize={32} fill={C.purpleSoft} fontFamily={MONO}>2020-11-07</text>
              <text x={290} y={58} fontSize={34} fill={C.text} fontFamily={MONO}>basic server relay code.</text>
            </g>
            <T x={W / 2} y={790} size={30} color={C.dim} o={appear(t, S('3-03').start + 0.8)}>最初のコミット ＝ 変更の記録</T>
            <Hex x={1560} y={400} r={80} o={appear(t, S('3-04').start)} glow={appear(t, S('3-04').start, 1)} label="リレー" />
          </g>
        )}

        {/* S3 作者 */}
        {v(s3) > 0.001 && (
          <g opacity={v(s3)}>
            <Silhouette x={W / 2} y={380} s={1.6} name="fiatjaf" />
            <T x={W / 2} y={690} size={36} color={C.dim} o={appear(t, S('3-06').start)}>ネット上の名前（仮名）とされる</T>
          </g>
        )}

        {/* S4 11月の三つの日付 */}
        {v(s4) > 0.001 && (() => {
          const px = (d: number) => ({7: 380, 9: 960, 16: 1540} as Record<number, number>)[d];
          const pts = [
            {d: 7, a: S('3-03').start, lab: '11/7', cap: '最初のコード', at: 0},
            {d: 9, a: S('3-07').start + 0.3, lab: '11/9', cap: 'README ＝ 考え方の説明書', at: 1},
            {d: 16, a: S('3-08').start, lab: '11/16', cap: 'NIP-01 ＝ 基本の仕様', at: 2},
          ];
          return (
            <g opacity={v(s4)}>
              <line x1={px(7)} x2={px(16)} y1={440} y2={440} stroke={C.line} strokeWidth={4} />
              <line x1={px(7)} x2={px(7) + (px(16) - px(7)) * appear(t, S('3-07').start, S('3-08').end - S('3-07').start)} y1={440} y2={440} stroke={C.purple} strokeWidth={4} />
              {pts.map((p) => (
                <g key={p.d} opacity={appear(t, p.d === 7 ? s4[0] : p.a, 0.6)}>
                  <circle cx={px(p.d)} cy={440} r={16} fill={C.purple} stroke={C.text} strokeWidth={3} />
                  <T x={px(p.d)} y={380} size={44} weight={700}>{p.lab}</T>
                  <T x={px(p.d)} y={520} size={32} color={C.purpleSoft}>{p.cap}</T>
                </g>
              ))}
              <g opacity={appear(t, S('3-09').start, 0.6)}>
                <T x={px(16)} y={610} size={34} color={C.dim}>同じ日に、名前が決まる</T>
                <T x={px(16)} y={700} size={80} weight={700} color={C.purple} mono>nostr</T>
              </g>
            </g>
          );
        })()}

        {/* S5 名前の意味 */}
        {v(s5) > 0.001 && (
          <g opacity={v(s5)}>
            {['N', 'O', 'S', 'T', 'R'].map((ch, i) => (
              <g key={ch}>
                <T x={W / 2 - 520 + i * 260} y={300} size={150} weight={700} color={C.purple} o={appear(t, S('3-10').start + 0.15 + i * 0.35)}>{ch}</T>
              </g>
            ))}
            <T x={W / 2} y={380} size={36} color={C.dim} o={appear(t, S('3-10').start + 0.4)}>Notes and Other Stuff Transmitted by Relays</T>
            {[0, 1, 2].map((i) => <Hex key={i} x={W / 2 - 360 + i * 360} y={600} r={58} o={appear(t, S('3-11').start + 0.1)} />)}
            {(() => {
              const k = Math.min(1, Math.max(0, (t - S('3-11').start - 0.4) / 2.6));
              const x = W / 2 - 360 + 720 * k;
              return <Envelope x={x} y={600 - 80 * Math.sin(k * Math.PI * 2)} s={0.9} o={appear(t, S('3-11').start + 0.3)} seal={1} />;
            })()}
            <T x={W / 2} y={760} size={34} color={C.purpleSoft} o={appear(t, S('3-11').start + 0.5)}>リレーによって運ばれる、ノートとそのほかのもの</T>
          </g>
        )}

        {/* S6 README の三つの特徴 */}
        {v(s6) > 0.001 && (
          <g opacity={v(s6)}>
            <T x={W / 2} y={150} size={34} color={C.dim}>README（原文）より</T>
            <T x={W / 2} y={225} size={50} weight={600} mono>"simplest open protocol" / "censorship-resistant"</T>
            {[
              {id: '3-13', cap: '中央のサーバーに頼らない'},
              {id: '3-14', cap: '鍵と署名で、改ざんできない'},
              {id: '3-15', cap: 'リレーは、誰でも運営できる'},
            ].map((c, i) => {
              const cx = 380 + i * 580, a = appear(t, S(c.id).start, 0.7);
              
              return (
                <g key={c.id}>
                  <rect x={cx - 250} y={330} width={500} height={420} rx={22} fill="#16122A" stroke={C.line} strokeWidth={2} opacity={0.35 + 0.65 * a} />
                  <g opacity={a} transform={`translate(0,${(1 - a) * 30})`}>
                  {i === 0 && (
                    <g>
                      <rect x={cx - 60} y={430} width={120} height={120} rx={14} fill="none" stroke={C.dim} strokeWidth={4} />
                      <line x1={cx - 80} y1={410} x2={cx + 80} y2={570} stroke={C.warn} strokeWidth={8} strokeLinecap="round" />
                      <line x1={cx + 80} y1={410} x2={cx - 80} y2={570} stroke={C.warn} strokeWidth={8} strokeLinecap="round" />
                    </g>
                  )}
                  {i === 1 && <Envelope x={cx} y={490} s={1.7} seal={appear(t, S(c.id).start + 0.7, 0.5)} />}
                  {i === 2 && [-110, 0, 110].map((dx, k) => <Hex key={k} x={cx + dx} y={490 + (k === 1 ? -36 : 30)} r={44} o={appear(t, S(c.id).start + 0.3 + k * 0.35)} />)}
                  <T x={cx} y={690} size={34}>{c.cap}</T>
                  </g>
                </g>
              );
            })}
          </g>
        )}

        {/* S7 動機（控えめ） */}
        {v(s7) > 0.001 && (
          <g opacity={v(s7)}>
            <T x={W / 2} y={420} size={46}>Twitter への不満への応え</T>
            <T x={W / 2} y={490} size={36} color={C.dim}>（とされる）</T>
            <T x={W / 2} y={620} size={28} color={C.dim}>出典：Wikipedia「Nostr」</T>
          </g>
        )}

        {/* S8 ライセンス */}
        {v(s8) > 0.001 && (
          <g opacity={v(s8)}>
            <T x={W / 2} y={230} size={40} color={C.dim} o={appear(t, S('3-17').start + 0.2)}>ライセンス ＝ 使い方の許可のルール</T>
            <T x={W / 2} y={420} size={130} weight={700} mono color={C.purpleSoft} o={appear(t, S('3-18').start + 0.1, 0.9)}>Public domain</T>
            <T x={W / 2} y={560} size={56} weight={600} o={appear(t, S('3-19').start + 0.9, 0.9)}>誰のものでもない</T>
            <Hex x={W / 2} y={720} r={70} glow={appear(t, S('3-19').start + 1.2, 1.2)} o={appear(t, S('3-19').start + 1.2, 0.8)} />
          </g>
        )}
      </svg>
      <ChapterCard no={3} title="誕生" sub="2020年11月" until={lead} />
      <Subtitle tl={tl} />
    </AbsoluteFill>
  );
};
