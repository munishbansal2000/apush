import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const SilverFlood: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  // Silver flows from Potosi around the world
  const flow = interpolate(frame, [50, durationInFrames * 0.7], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const stops = ['POTOSÍ', 'SEVILLE', 'MANILA', 'BEIJING'];
  const punch = useImpact(frame, fps, durationInFrames * 0.8);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', opacity: title.opacity }}>THE SILVER FLOOD</div>
      <div style={{ display: 'flex', alignItems: 'center', marginTop: 60, gap: 0 }}>
        {stops.map((s, i) => (
          <React.Fragment key={i}>
            <div style={{ textAlign: 'center', opacity: interpolate(frame, [50 + i * 40, 70 + i * 40], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) }}>
              <div style={{ color: i === 0 ? '#E8B34B' : '#FFF', fontSize: 44, fontWeight: 800 }}>{s}</div>
              <div style={{ color: '#888', fontSize: 24, marginTop: 8 }}>{['Mined', 'Taxed', 'Traded', 'Spent'][i]}</div>
            </div>
            {i < stops.length - 1 && <div style={{ color: '#E8B34B', fontSize: 48, margin: '0 25px', opacity: flow }}>→</div>}
          </React.Fragment>
        ))}
      </div>
      <div style={{ color: '#FFF', fontSize: 34, marginTop: 60, opacity: punch.opacity }}>One mountain's metal — rewiring the world economy.</div>
    </div>
  );
};
