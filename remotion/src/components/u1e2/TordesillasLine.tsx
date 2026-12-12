import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useParallax } from '../animation/useAnimationControls';

// TordesillasLine: The Pope divides the world
export const TordesillasLine: React.FC<{
  bgImage: string;
}> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 50);
  const titleImpact = useImpact(frame, fps, 20);
  
  // The line draws itself
  const lineProgress = interpolate(frame, [60, durationInFrames * 0.5], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  
  const portugalReveal = useImpact(frame, fps, durationInFrames * 0.55);
  const spainReveal = useImpact(frame, fps, durationInFrames * 0.65);
  const ctx = useImpact(frame, fps, durationInFrames * 0.8);
  
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000' }}>
      <div style={{ position: 'absolute', inset: -80, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.6 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.4)' }} />
      
      <div style={{
        position: 'absolute', top: 50, left: 0, right: 0, textAlign: 'center', zIndex: 10,
        opacity: titleImpact.opacity, transform: `translateY(${titleImpact.y}px)`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, letterSpacing: '0.15em', textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          1494 — THE POPE DIVIDES THE WORLD
        </div>
      </div>
      
      {/* The line */}
      <div style={{ position: 'absolute', top: '30%', bottom: '25%', left: '50%', width: 8, transform: 'translateX(-50%)' }}>
        <div style={{
          width: '100%', height: `${lineProgress * 100}%`,
          background: 'linear-gradient(to bottom, #E8B34B, #FFD700)',
          boxShadow: '0 0 30px rgba(232,179,75,0.8)',
        }} />
      </div>
      
      {/* Portugal - left */}
      <div style={{
        position: 'absolute', top: '35%', left: '8%', width: '35%',
        opacity: portugalReveal.opacity, transform: `translateX(${portugalReveal.y}px)`,
      }}>
        <div style={{ color: '#6496FF', fontSize: 52, fontWeight: 800, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          PORTUGAL
        </div>
        <div style={{ color: '#FFF', fontSize: 30, marginTop: 15, textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
          East of the line: Brazil, Africa, Asia
        </div>
      </div>
      
      {/* Spain - right */}
      <div style={{
        position: 'absolute', top: '35%', right: '8%', width: '35%', textAlign: 'right',
        opacity: spainReveal.opacity, transform: `translateX(${-spainReveal.y}px)`,
      }}>
        <div style={{ color: '#FF6B6B', fontSize: 52, fontWeight: 800, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          SPAIN
        </div>
        <div style={{ color: '#FFF', fontSize: 30, marginTop: 15, textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
          West of the line: most of the Americas
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 70, left: 0, right: 0, textAlign: 'center',
        opacity: ctx.opacity, transform: `translateY(${ctx.y}px)`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          Two crowns. One line. Half the world each.
        </div>
      </div>
    </div>
  );
};
