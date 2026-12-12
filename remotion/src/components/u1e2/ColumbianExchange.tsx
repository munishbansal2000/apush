import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

// ColumbianExchange: Two-way flow
export const ColumbianExchange: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const titleImpact = useImpact(frame, fps, 20);
  
  // Arrows flow
  const flowProgress = interpolate(frame, [50, durationInFrames * 0.6], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  
  const eastbound = ['Maize', 'Potatoes', 'Tomatoes'];
  const westbound = ['Wheat', 'Sugarcane', 'Horses', 'Smallpox'];
  
  const diseaseImpact = useImpact(frame, fps, durationInFrames * 0.7);
  
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', position: 'relative', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', top: 50, left: 0, right: 0, textAlign: 'center', opacity: titleImpact.opacity }}>
        <div style={{ color: '#E8B34B', fontSize: 40, fontWeight: 700, letterSpacing: '0.15em' }}>THE COLUMBIAN EXCHANGE</div>
        <div style={{ color: '#888', fontSize: 26, marginTop: 10, fontStyle: 'italic' }}>Named by Alfred Crosby, 1972</div>
      </div>
      
      <div style={{ position: 'absolute', top: '28%', left: 0, right: 0, display: 'flex', justifyContent: 'space-around', padding: '0 100px' }}>
        <div>
          <div style={{ color: '#6496FF', fontSize: 36, fontWeight: 700, marginBottom: 25, textAlign: 'center' }}>EASTBOUND →</div>
          {eastbound.map((item, i) => (
            <div key={i} style={{
              color: '#FFF', fontSize: 32, marginBottom: 15, padding: '12px 25px',
              backgroundColor: 'rgba(100,150,255,0.1)', borderRadius: 10, border: '2px solid rgba(100,150,255,0.3)',
              opacity: interpolate(frame, [60 + i * 20, 80 + i * 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
            }}>{item}</div>
          ))}
        </div>
        <div>
          <div style={{ color: '#FF6B6B', fontSize: 36, fontWeight: 700, marginBottom: 25, textAlign: 'center' }}>← WESTBOUND</div>
          {westbound.map((item, i) => {
            const isDisease = item === 'Smallpox';
            return (
              <div key={i} style={{
                color: isDisease ? '#FF6B6B' : '#FFF', fontSize: 32, marginBottom: 15, padding: '12px 25px',
                backgroundColor: isDisease ? 'rgba(255,107,107,0.15)' : 'rgba(255,107,107,0.08)',
                borderRadius: 10, border: `2px solid ${isDisease ? '#FF6B6B' : 'rgba(255,107,107,0.3)'}`,
                fontWeight: isDisease ? 700 : 400,
                opacity: interpolate(frame, [60 + i * 20, 80 + i * 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
              }}>{item}</div>
            );
          })}
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 80, left: 0, right: 0, textAlign: 'center',
        opacity: diseaseImpact.opacity, transform: `scale(${diseaseImpact.scale})`,
      }}>
        <div style={{ color: '#FF6B6B', fontSize: 40, fontWeight: 800 }}>
          8 or 9 out of 10 — in the hardest-hit places.
        </div>
      </div>
    </div>
  );
};
