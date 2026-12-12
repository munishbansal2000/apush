import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useParallax } from '../animation/useAnimationControls';

export const PotosiSilver: React.FC<{ bgImage: string }> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 60);
  const titleImpact = useImpact(frame, fps, 20);
  const silverProgress = interpolate(frame, [50, durationInFrames * 0.5], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const ctx1 = useImpact(frame, fps, durationInFrames * 0.6);
  const ctx2 = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000' }}>
      <div style={{ position: 'absolute', inset: -80, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.55 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.45)' }} />
      <div style={{ position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', opacity: titleImpact.opacity }}>
        <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, letterSpacing: '0.2em', textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>1545 — POTOSÍ</div>
        <div style={{ color: '#FFF', fontSize: 56, fontWeight: 800, marginTop: 15, textShadow: '3px 3px 10px rgba(0,0,0,0.95)' }}>THE MOUNTAIN OF SILVER</div>
      </div>
      <div style={{ position: 'absolute', top: '40%', left: 0, right: 0, textAlign: 'center' }}>
        <div style={{ color: '#C0C0C0', fontSize: 110, fontWeight: 900, textShadow: '0 0 40px rgba(192,192,192,0.5)' }}>{Math.floor(silverProgress * 80)}%</div>
        <div style={{ color: '#FFF', fontSize: 32, marginTop: 10 }}>of the world's silver — from Spanish America</div>
      </div>
      <div style={{ position: 'absolute', bottom: 130, left: 0, right: 0, textAlign: 'center', opacity: ctx1.opacity }}>
        <div style={{ color: '#FFF', fontSize: 32, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>The royal fifth: 20% off the top, straight to the crown</div>
      </div>
      <div style={{ position: 'absolute', bottom: 75, left: 0, right: 0, textAlign: 'center', opacity: ctx2.opacity }}>
        <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700 }}>Pieces of eight — pirate treasure was real</div>
      </div>
    </div>
  );
};
