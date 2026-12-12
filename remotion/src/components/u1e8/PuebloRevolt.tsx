import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useParallax, useCameraShake } from '../animation/useAnimationControls';

export const PuebloRevolt: React.FC<{ bgImage: string }> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 60);
  const title = useImpact(frame, fps, 20);
  const shake = useCameraShake(frame, durationInFrames * 0.4, 12);
  // 1680 - coordinated uprising
  const coordProgress = interpolate(frame, [60, durationInFrames * 0.45], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const expelProgress = interpolate(frame, [durationInFrames * 0.5, durationInFrames * 0.7], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const punch = useImpact(frame, fps, durationInFrames * 0.85);
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000', transform: `translate(${shake.x}px, ${shake.y}px)` }}>
      <div style={{ position: 'absolute', inset: -80, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.55 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.45)' }} />
      <div style={{ position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', opacity: title.opacity }}>
        <div style={{ color: '#E8B34B', fontSize: 72, fontWeight: 900, textShadow: '3px 3px 10px rgba(0,0,0,0.95)' }}>1680</div>
        <div style={{ color: '#FFF', fontSize: 44, fontWeight: 700, marginTop: 10 }}>THE PUEBLO REVOLT</div>
      </div>
      <div style={{ position: 'absolute', top: '40%', left: 0, right: 0, textAlign: 'center', opacity: coordProgress }}>
        <div style={{ color: '#FFF', fontSize: 40 }}>Coordinated across villages — knotted cords as signals</div>
        <div style={{ color: '#E8B34B', fontSize: 36, marginTop: 15, fontWeight: 700 }}>Popé unites the Pueblos</div>
      </div>
      <div style={{ position: 'absolute', top: '58%', left: 0, right: 0, textAlign: 'center', opacity: expelProgress }}>
        <div style={{ color: '#FF6B6B', fontSize: 52, fontWeight: 900 }}>THE SPANISH ARE EXPELLED</div>
        <div style={{ color: '#FFF', fontSize: 32, marginTop: 10 }}>For 12 years, New Mexico is Pueblo again</div>
      </div>
      <div style={{ position: 'absolute', bottom: 70, left: 0, right: 0, textAlign: 'center', opacity: punch.opacity }}>
        <div style={{ color: '#888', fontSize: 30, fontStyle: 'italic' }}>The most successful Native uprising in North American history.</div>
      </div>
    </div>
  );
};
