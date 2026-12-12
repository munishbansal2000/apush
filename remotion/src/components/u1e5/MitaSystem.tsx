import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const MitaSystem: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  // 1 in 7 rotation
  const facts = [
    { n: '1-in-7', d: 'Adult men drafted in rotation' },
    { n: '1570s', d: 'Toledo reorganizes the Inca system' },
    { n: 'MERCURY', d: 'Poisonous refining — the real killer' },
  ];
  const punch = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#FF6B6B', fontSize: 52, fontWeight: 900, opacity: title.opacity }}>THE MITA</div>
      <div style={{ color: '#888', fontSize: 28, marginTop: 10, fontStyle: 'italic', opacity: title.opacity }}>Not slavery — a draft. Just as deadly.</div>
      <div style={{ display: 'flex', gap: 40, marginTop: 50 }}>
        {facts.map((f, i) => {
          const s = useStagger(i, frame, fps, 22, 60);
          return <div key={i} style={{ width: 420, padding: 40, border: '3px solid #FF6B6B', borderRadius: 16, textAlign: 'center', opacity: s.opacity, transform: `translateY(${s.y}px)` }}>
            <div style={{ color: '#FF6B6B', fontSize: 48, fontWeight: 800 }}>{f.n}</div>
            <div style={{ color: '#FFF', fontSize: 26, marginTop: 12 }}>{f.d}</div>
          </div>;
        })}
      </div>
      <div style={{ color: '#E8B34B', fontSize: 34, marginTop: 50, fontWeight: 700, opacity: punch.opacity }}>The silver had a human price.</div>
    </div>
  );
};
