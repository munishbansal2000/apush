import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const Unit1Timeline: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const events = [
    { y: '1100', e: 'Cahokia peaks' },
    { y: '1492', e: 'Columbus lands' },
    { y: '1494', e: 'Tordesillas' },
    { y: '1519', e: 'Cortés lands' },
    { y: '1545', e: 'Potosí silver' },
    { y: '1607', e: 'Jamestown' },
    { y: '1619', e: 'Burgesses + first Africans' },
    { y: '1680', e: 'Pueblo Revolt' },
  ];
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 48, fontWeight: 800, marginBottom: 40, opacity: title.opacity }}>UNIT 1 — THE TIMELINE</div>
      <div style={{ display: 'flex', gap: 18, flexWrap: 'wrap', justifyContent: 'center', maxWidth: 1700 }}>
        {events.map((ev, i) => {
          const s = useStagger(i, frame, fps, 12, 50);
          return <div key={i} style={{ width: 190, padding: '20px 15px', border: '3px solid #E8B34B', borderRadius: 12, textAlign: 'center', opacity: s.opacity, transform: `translateY(${s.y}px)` }}>
            <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 800 }}>{ev.y}</div>
            <div style={{ color: '#FFF', fontSize: 22, marginTop: 8 }}>{ev.e}</div>
          </div>;
        })}
      </div>
    </div>
  );
};
