import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const KeyComparisons: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const pairs = [
    { a: 'Iroquois', b: 'Pueblo', d: 'Confederacy vs villages' },
    { a: 'Spain', b: 'England', d: 'Conquest vs colonies' },
    { a: 'Encomienda', b: 'Slavery', d: 'Labor evolves' },
  ];
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 44, fontWeight: 800, marginBottom: 50, opacity: title.opacity }}>THREE COMPARISONS TO KNOW</div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 30 }}>
        {pairs.map((p, i) => {
          const s = useStagger(i, frame, fps, 25, 60);
          return <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 30, opacity: s.opacity, transform: `translateX(${s.y}px)` }}>
            <div style={{ color: '#6496FF', fontSize: 40, fontWeight: 800, minWidth: 280, textAlign: 'right' }}>{p.a}</div>
            <div style={{ color: '#E8B34B', fontSize: 36 }}>vs</div>
            <div style={{ color: '#FF6B6B', fontSize: 40, fontWeight: 800, minWidth: 280 }}>{p.b}</div>
            <div style={{ color: '#AAA', fontSize: 28, fontStyle: 'italic', marginLeft: 20 }}>{p.d}</div>
          </div>;
        })}
      </div>
    </div>
  );
};
