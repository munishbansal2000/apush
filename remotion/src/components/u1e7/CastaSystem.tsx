import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const CastaSystem: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const castas = [
    { n: 'PENINSULARES', d: 'Born in Spain', c: '#E8B34B' },
    { n: 'CRIOLLOS', d: 'Spanish blood, born in Americas', c: '#D4A574' },
    { n: 'MESTIZOS', d: 'Spanish + Indigenous', c: '#A0826D' },
    { n: 'MULATTOS', d: 'Spanish + African', c: '#8B6F47' },
  ];
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 44, fontWeight: 800, opacity: title.opacity }}>THE CASTA SYSTEM</div>
      <div style={{ color: '#888', fontSize: 28, marginTop: 10, fontStyle: 'italic', opacity: title.opacity }}>Custom + law — race as hierarchy</div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 18, marginTop: 45 }}>
        {castas.map((c, i) => {
          const s = useStagger(i, frame, fps, 20, 60);
          return <div key={i} style={{ width: 850, padding: '22px 40px', border: `3px solid ${c.c}`, borderRadius: 12, display: 'flex', alignItems: 'center', gap: 25, opacity: s.opacity, transform: `translateX(${s.y}px)` }}>
            <div style={{ color: c.c, fontSize: 36, fontWeight: 800, minWidth: 280 }}>{c.n}</div>
            <div style={{ color: '#FFF', fontSize: 28 }}>{c.d}</div>
          </div>;
        })}
      </div>
    </div>
  );
};
