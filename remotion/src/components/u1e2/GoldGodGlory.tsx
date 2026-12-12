import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

// GoldGodGlory: The three motives
export const GoldGodGlory: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const motives = [
    { word: 'GOLD', color: '#E8B34B', desc: 'Spices, silk, Ottoman tolls' },
    { word: 'GOD', color: '#6496FF', desc: 'Reconquista ends 1492, new souls' },
    { word: 'GLORY', color: '#FF6B6B', desc: "Portugal's rich — rivals notice" },
  ];
  
  const titleImpact = useImpact(frame, fps, 20);
  
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#FFF', fontSize: 40, fontWeight: 700, letterSpacing: '0.2em', marginBottom: 60, opacity: titleImpact.opacity }}>
        WHY SAIL WEST?
      </div>
      <div style={{ display: 'flex', gap: 50 }}>
        {motives.map((m, i) => {
          const s = useStagger(i, frame, fps, 20, 50);
          return (
            <div key={i} style={{
              width: 450, padding: 50, border: `4px solid ${m.color}`, borderRadius: 20,
              backgroundColor: `${m.color}11`, textAlign: 'center',
              opacity: s.opacity, transform: `translateY(${s.y}px) scale(${s.scale})`,
            }}>
              <div style={{ color: m.color, fontSize: 64, fontWeight: 900 }}>{m.word}</div>
              <div style={{ color: '#FFF', fontSize: 28, marginTop: 20 }}>{m.desc}</div>
            </div>
          );
        })}
      </div>
      <div style={{ color: '#888', fontSize: 30, marginTop: 60, fontStyle: 'italic', opacity: useImpact(frame, fps, durationInFrames * 0.7).opacity }}>
        The Spanish business plan.
      </div>
    </div>
  );
};
