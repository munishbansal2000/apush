import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const LaborLadder: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const systems = [
    { n: 'ENCOMIENDA', d: 'Labor granted to colonists', c: '#888' },
    { n: 'INDENTURE', d: '7 years for a ticket', c: '#6496FF' },
    { n: 'SLAVERY', d: 'Hereditary, racial, permanent', c: '#FF6B6B' },
  ];
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', marginBottom: 50, opacity: title.opacity }}>WHO WORKS? THREE ANSWERS</div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 25 }}>
        {systems.map((s, i) => {
          const st = useStagger(i, frame, fps, 25, 60);
          return <div key={i} style={{ width: 900, padding: '30px 50px', border: `4px solid ${s.c}`, borderRadius: 16, display: 'flex', alignItems: 'center', gap: 30, opacity: st.opacity, transform: `translateX(${st.y}px)` }}>
            <div style={{ color: s.c, fontSize: 44, fontWeight: 900, minWidth: 320 }}>{s.n}</div>
            <div style={{ color: '#FFF', fontSize: 30 }}>{s.d}</div>
          </div>;
        })}
      </div>
    </div>
  );
};
