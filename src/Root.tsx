import React from 'react';
import {Composition} from 'remotion';
import {Ch3} from './Ch3';
import {Ch3_3D} from './Ch3_3D';
import {Lemon} from './Lemon';
import lemon from './data/chlemon.json';
import ch3 from './data/ch3.json';
import {H, W} from './theme';

export const Root: React.FC = () => (
  <>
    <Composition id="Ch3" component={Ch3} width={W} height={H} fps={30} durationInFrames={ch3.durationInFrames} />
    <Composition id="Ch3-3D" component={Ch3_3D} width={W} height={H} fps={30} durationInFrames={ch3.durationInFrames} />
    <Composition id="Lemon" component={Lemon} width={W} height={H} fps={30} durationInFrames={lemon.durationInFrames} />
  </>
);
