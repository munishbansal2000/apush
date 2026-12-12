import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

export const EnglandsChallenge: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const titleImpact = useImpact(frame, fps, 20);
  const items = [
    { name: 'DRAKE', desc: 'Raids Spanish treasure, circumnavigates', color: '#E8B34B' },
    { name: 'ROANOKE', desc: 'The lost colony — 1587, vanished', color: '#6496FF' },
    { name: 'ARMADA', desc: '1588 — Spain\'s fleet destroyed', color: '#FF6B6B' },
  ];
  const punch = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 40, fontWeight: 700, letterSpacing: '0.2em', marginBottom: 50, opacity: titleImpact.opacity }}>ENGLAND'S ANSWER</div>
      <div style={{ display: 'flex', gap: 40 }}>
        {items.map((it, i) => {
          const s = useStagger(i, frame, fps, 25, 50);
          return (
            <div key={i} style={{ width: 480, padding: 45, border: `4px solid ${it.color}`, borderRadius: 18, backgroundColor: `${it.color}0D`, textAlign: 'center', opacity: s.opacity, transform: `translateY(${s.y}px)` }}>
              <div style={{ color: it.color, fontSize: 52, fontWeight: 900 }}>{it.name}</div>
              <div style={{ color: '#FFF', fontSize: 27, marginTop: 18 }}>{it.desc}</div>
            </div>
          );
        })}
      </div>
      <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, marginTop: 55, opacity: punch.opacity, transform: `scale(${punch.scale})` }}>
        Sea dogs, lost colonies, and a storm that changed history.
      </div>
    </div>
  );
};
