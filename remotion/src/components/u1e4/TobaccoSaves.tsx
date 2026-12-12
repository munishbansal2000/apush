import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useParallax } from '../animation/useAnimationControls';

export const TobaccoSaves: React.FC<{ bgImage: string }> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 60);
  const title = useImpact(frame, fps, 20);
  const growth = interpolate(frame, [60, durationInFrames * 0.6], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const punch = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000' }}>
      <div style={{ position: 'absolute', inset: -80, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.5 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.5)' }} />
      <div style={{ position: 'absolute', top: 70, left: 0, right: 0, textAlign: 'center', opacity: title.opacity }}>
        <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, letterSpacing: '0.2em' }}>JOHN ROLFE — 1610s</div>
        <div style={{ color: '#FFF', fontSize: 68, fontWeight: 900, marginTop: 10 }}>TOBACCO</div>
      </div>
      <div style={{ position: 'absolute', top: '42%', left: 0, right: 0, textAlign: 'center' }}>
        <div style={{ color: '#7CB342', fontSize: 100, fontWeight: 900 }}>{Math.floor(growth * 100)}%</div>
        <div style={{ color: '#FFF', fontSize: 30, marginTop: 10 }}>of Virginia's exports — the cash crop that saved Jamestown</div>
      </div>
      <div style={{ position: 'absolute', bottom: 80, left: 0, right: 0, textAlign: 'center', opacity: punch.opacity, transform: `scale(${punch.scale})` }}>
        <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 800 }}>The colony that almost died — bought its life with leaves.</div>
      </div>
    </div>
  );
};
