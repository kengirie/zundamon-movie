import React from 'react';
import {Composition} from 'remotion';
import {Ch3} from './Ch3';
import ch3 from './data/ch3.json';
import {H, W} from './theme';

export const Root: React.FC = () => (
  <>
    <Composition id="Ch3" component={Ch3} width={W} height={H} fps={30} durationInFrames={ch3.durationInFrames} />
  </>
);
