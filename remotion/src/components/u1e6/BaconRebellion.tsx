import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const BaconRebellion: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  // 1676 - poor whites and Black laborers unite, then the elite divides them
  const uniteProgress = interpolate(frame, [60, durationInFrames * 0.4], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const divideProgress = interpolate(frame, [durationInFrames * 0.5, durationInFrames * 0.75], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const punch = useImpact(frame, fps, durationInFrames * 0.85);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, opacity: title.opacity }}>1676 — BACON'S REBELLION</div>
      <div style={{ display: 'flex', gap: 60, marginTop: 50, opacity: uniteProgress }}>
        <div style={{ color: '#FFF', fontSize: 40, padding: '25px 45px', border: '3px solid #FFF', borderRadius: 14 }}>Poor whites</div>
        <div style={{ color: '#E8B34B', fontSize: 48, alignSelf: 'center' }}>+</div>
        <div style={{ color: '#FFF', fontSize: 40, padding: '25px 45px', border: '3px solid #FFF', borderRadius: 14 }}>Black laborers</div>
      </div>
      <div style={{ color: '#FF6B6B', fontSize: 36, marginTop: 40, fontWeight: 700, opacity: divideProgress }}>
        Unite against the elite — then get divided by race.
      </div>
      <div style={{ color: '#FFF', fontSize: 32, marginTop: 30, opacity: punch.opacity, maxWidth: 1100, textAlign: 'center' }}>
        The answer: make slavery hereditary, racial, permanent.
      </div>
    </div>
  );
};
