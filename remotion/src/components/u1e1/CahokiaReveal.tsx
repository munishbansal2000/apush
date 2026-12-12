import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useCameraShake, useParallax, useTypewriter } from '../animation/useAnimationControls';

// CahokiaReveal: The city that rivaled London
export const CahokiaReveal: React.FC<{
  bgImage: string;
}> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const bgParallax = useParallax(frame, durationInFrames, 0.2, 70);
  const titleImpact = useImpact(frame, fps, 20);
  const shake = useCameraShake(frame, 20, 8);
  
  // Stats count up
  const popProgress = interpolate(frame, [60, durationInFrames * 0.4], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  const population = Math.floor(10000 + popProgress * 10000);
  
  const ctx1 = useImpact(frame, fps, durationInFrames * 0.55);
  const ctx2 = useImpact(frame, fps, durationInFrames * 0.7);
  
  return (
    <div style={{
      width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000',
      transform: `translate(${shake.x}px, ${shake.y}px)`,
    }}>
      <div style={{ position: 'absolute', inset: -100, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.8 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, rgba(0,0,0,0.4), rgba(0,0,0,0.2) 40%, rgba(0,0,0,0.8))' }} />
      
      <div style={{
        position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center',
        opacity: titleImpact.opacity, transform: `translateY(${titleImpact.y}px) scale(${titleImpact.scale})`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, letterSpacing: '0.25em', textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          AROUND 1100 — THE MISSISSIPPI
        </div>
        <div style={{ color: '#FFF', fontSize: 72, fontWeight: 800, marginTop: 20, textShadow: '3px 3px 10px rgba(0,0,0,0.95)' }}>
          CAHOKIA
        </div>
      </div>
      
      <div style={{ position: 'absolute', top: '38%', left: 0, right: 0, textAlign: 'center' }}>
        <div style={{ color: '#E8B34B', fontSize: 120, fontWeight: 900, textShadow: '0 0 40px rgba(232,179,75,0.5)' }}>
          {population.toLocaleString()}
        </div>
        <div style={{ color: '#FFF', fontSize: 32, marginTop: 10, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          people — rivaled medieval London
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 140, left: 0, right: 0, textAlign: 'center',
        color: '#FFF', fontSize: 32, textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
        opacity: ctx1.opacity, transform: `translateY(${ctx1.y}px)`,
      }}>
        Monk's Mound: 100 feet tall, built basketful by basketful
      </div>
      <div style={{
        position: 'absolute', bottom: 85, left: 0, right: 0, textAlign: 'center',
        color: '#E8B34B', fontSize: 32, fontWeight: 700, textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
        opacity: ctx2.opacity, transform: `translateY(${ctx2.y}px)`,
      }}>
        No wheels. No horses. No written language.
      </div>
    </div>
  );
};
