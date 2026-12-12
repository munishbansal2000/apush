import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const HouseOfBurgesses: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const date = useImpact(frame, fps, 60);
  const ctx1 = useImpact(frame, fps, durationInFrames * 0.45);
  const ctx2 = useImpact(frame, fps, durationInFrames * 0.65);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, letterSpacing: '0.2em', opacity: title.opacity }}>FIRST IN THE AMERICAS</div>
      <div style={{ color: '#FFF', fontSize: 88, fontWeight: 900, marginTop: 20, opacity: date.opacity, transform: `scale(${date.scale})` }}>1619</div>
      <div style={{ color: '#E8B34B', fontSize: 56, fontWeight: 800, marginTop: 15, opacity: date.opacity }}>HOUSE OF BURGESSES</div>
      <div style={{ color: '#FFF', fontSize: 34, marginTop: 40, opacity: ctx1.opacity }}>An elected assembly — in a colony owned by a company</div>
      <div style={{ color: '#888', fontSize: 30, marginTop: 20, fontStyle: 'italic', opacity: ctx2.opacity }}>Self-government starts as a business decision.</div>
    </div>
  );
};
