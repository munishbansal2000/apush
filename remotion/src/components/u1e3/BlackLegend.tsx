import React from 'react';
import { useCurrentFrame, useVideoConfig, Img, staticFile } from 'remotion';
import { useImpact, useParallax } from '../animation/useAnimationControls';

export const BlackLegend: React.FC<{ bgImage: string }> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 50);
  const titleImpact = useImpact(frame, fps, 20);
  const r1 = useImpact(frame, fps, durationInFrames * 0.35);
  const r2 = useImpact(frame, fps, durationInFrames * 0.55);
  const r3 = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000' }}>
      <div style={{ position: 'absolute', inset: -80, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.5, filter: 'sepia(0.4)' }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(20,0,0,0.5)' }} />
      <div style={{ position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', opacity: titleImpact.opacity }}>
        <div style={{ color: '#FF6B6B', fontSize: 56, fontWeight: 900, textShadow: '3px 3px 10px rgba(0,0,0,0.95)' }}>THE BLACK LEGEND</div>
        <div style={{ color: '#AAA', fontSize: 28, marginTop: 10, fontStyle: 'italic' }}>Theodore de Bry's engravings — Flemish, Protestant, anti-Spanish</div>
      </div>
      <div style={{ position: 'absolute', top: '38%', left: 0, right: 0, textAlign: 'center' }}>
        <div style={{ opacity: r1.opacity, marginBottom: 25 }}>
          <div style={{ color: '#FFF', fontSize: 38, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>Exaggerated? Yes.</div>
        </div>
        <div style={{ opacity: r2.opacity, marginBottom: 25 }}>
          <div style={{ color: '#FFF', fontSize: 38, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>Invented? No.</div>
        </div>
        <div style={{ opacity: r3.opacity }}>
          <div style={{ color: '#FF6B6B', fontSize: 42, fontWeight: 700 }}>England used it as a weapon.</div>
        </div>
      </div>
    </div>
  );
};
