import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const JointStock: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const steps = [
    { t: 'POOL CASH', d: 'London merchants form the Virginia Company' },
    { t: 'SPLIT RISK', d: 'If it fails, investors lose — not the crown' },
    { t: 'SPLIT PROFIT', d: 'If it strikes rich, they get richer' },
  ];
  const punch = useImpact(frame, fps, durationInFrames * 0.7);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', marginBottom: 15, opacity: title.opacity }}>1607 — HOW DO YOU FUND A COLONY?</div>
      <div style={{ color: '#FFF', fontSize: 64, fontWeight: 900, marginBottom: 50, opacity: title.opacity }}>THE JOINT-STOCK COMPANY</div>
      <div style={{ display: 'flex', gap: 40 }}>
        {steps.map((s, i) => {
          const st = useStagger(i, frame, fps, 22, 60);
          return <div key={i} style={{ width: 440, padding: 40, border: '3px solid #E8B34B', borderRadius: 16, textAlign: 'center', opacity: st.opacity, transform: `translateY(${st.y}px)` }}>
            <div style={{ color: '#E8B34B', fontSize: 40, fontWeight: 800 }}>{s.t}</div>
            <div style={{ color: '#FFF', fontSize: 26, marginTop: 15 }}>{s.d}</div>
          </div>;
        })}
      </div>
      <div style={{ color: '#888', fontSize: 32, marginTop: 50, fontStyle: 'italic', opacity: punch.opacity }}>A startup. With boats.</div>
    </div>
  );
};
