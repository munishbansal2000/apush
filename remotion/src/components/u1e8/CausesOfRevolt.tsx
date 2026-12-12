import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const CausesOfRevolt: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const causes = [
    { t: 'FORCED LABOR', d: 'Encomienda demands break the villages' },
    { t: 'RELIGIOUS WAR', d: 'Kivas destroyed, ceremonies banned' },
    { t: 'DROUGHT', d: 'Famine — the Spanish can\'t feed them either' },
  ];
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#FF6B6B', fontSize: 44, fontWeight: 800, marginBottom: 50, opacity: title.opacity }}>WHY THEY ROSE UP</div>
      <div style={{ display: 'flex', gap: 40 }}>
        {causes.map((c, i) => {
          const s = useStagger(i, frame, fps, 25, 60);
          return <div key={i} style={{ width: 460, padding: 45, border: '4px solid #FF6B6B', borderRadius: 18, textAlign: 'center', opacity: s.opacity, transform: `translateY(${s.y}px)` }}>
            <div style={{ color: '#FF6B6B', fontSize: 40, fontWeight: 800 }}>{c.t}</div>
            <div style={{ color: '#FFF', fontSize: 28, marginTop: 15 }}>{c.d}</div>
          </div>;
        })}
      </div>
    </div>
  );
};
