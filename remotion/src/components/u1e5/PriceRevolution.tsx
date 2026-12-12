import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const PriceRevolution: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  // Prices rise as silver floods in
  const rise = interpolate(frame, [50, durationInFrames * 0.7], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const priceLevel = 100 + rise * 400; // 100 -> 500
  const punch = useImpact(frame, fps, durationInFrames * 0.8);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', opacity: title.opacity }}>THE PRICE REVOLUTION</div>
      <div style={{ color: '#FFF', fontSize: 130, fontWeight: 900, marginTop: 30 }}>{Math.floor(priceLevel)}%</div>
      <div style={{ color: '#888', fontSize: 30, marginTop: 10 }}>Price level — 1500 to 1650</div>
      <div style={{ width: 800, height: 20, backgroundColor: '#222', borderRadius: 10, marginTop: 40, overflow: 'hidden' }}>
        <div style={{ width: `${rise * 100}%`, height: '100%', background: 'linear-gradient(90deg, #E8B34B, #FF6B6B)', borderRadius: 10 }} />
      </div>
      <div style={{ color: '#FFF', fontSize: 34, marginTop: 50, opacity: punch.opacity }}>Too much silver. Prices explode. Europe's first inflation crisis.</div>
    </div>
  );
};
