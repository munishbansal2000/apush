import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useParallax } from '../animation/useAnimationControls';

// MaizeDomestication: "They didn't find this crop. They built it."
export const MaizeDomestication: React.FC<{
  bgImage: string;
}> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 60);
  
  // Timeline: teosinte -> maize over thousands of years
  const timelineProgress = interpolate(frame, [30, durationInFrames * 0.6], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  
  const titleImpact = useImpact(frame, fps, 20);
  const reveal1 = useImpact(frame, fps, durationInFrames * 0.35);
  const reveal2 = useImpact(frame, fps, durationInFrames * 0.55);
  const punchline = useImpact(frame, fps, durationInFrames * 0.7);
  
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000' }}>
      <div style={{ position: 'absolute', inset: -100, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.5 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.5)' }} />
      
      <div style={{
        position: 'absolute', top: 70, left: 0, right: 0, textAlign: 'center',
        opacity: titleImpact.opacity, transform: `translateY(${titleImpact.y}px)`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, letterSpacing: '0.2em', textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          MESOAMERICA — THOUSANDS OF YEARS
        </div>
      </div>
      
      {/* Timeline */}
      <div style={{ position: 'absolute', top: '32%', left: '10%', right: '10%' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 30 }}>
          <div style={{ textAlign: 'center', opacity: 0.6 + timelineProgress * 0.4 }}>
            <div style={{ color: '#888', fontSize: 28 }}>Wild grass</div>
            <div style={{ color: '#FFF', fontSize: 48, fontWeight: 700, marginTop: 10 }}>TEOSINTE</div>
          </div>
          <div style={{ flex: 1, height: 6, backgroundColor: '#333', margin: '0 40px', borderRadius: 3, position: 'relative' }}>
            <div style={{
              position: 'absolute', left: 0, top: 0, bottom: 0,
              width: `${timelineProgress * 100}%`,
              background: 'linear-gradient(90deg, #E8B34B, #FFD700)',
              borderRadius: 3,
            }} />
          </div>
          <div style={{ textAlign: 'center', opacity: timelineProgress }}>
            <div style={{ color: '#888', fontSize: 28 }}>Bred crop</div>
            <div style={{ color: '#E8B34B', fontSize: 48, fontWeight: 800, marginTop: 10 }}>MAIZE</div>
          </div>
        </div>
      </div>
      
      <div style={{
        position: 'absolute', top: '55%', left: 0, right: 0, textAlign: 'center',
        opacity: reveal1.opacity, transform: `translateY(${reveal1.y}px)`,
      }}>
        <div style={{ color: '#FFF', fontSize: 40, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          Native farmers bred it over thousands of years
        </div>
      </div>
      
      <div style={{
        position: 'absolute', top: '65%', left: 0, right: 0, textAlign: 'center',
        opacity: reveal2.opacity, transform: `translateY(${reveal2.y}px)`,
      }}>
        <div style={{ color: '#FFF', fontSize: 36, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          It traveled north, century by century
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 80, left: 0, right: 0, textAlign: 'center',
        opacity: punchline.opacity, transform: `scale(${punchline.scale})`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 52, fontWeight: 800, textShadow: '0 0 30px rgba(232,179,75,0.4)' }}>
          No maize, no Cahokia.
        </div>
      </div>
    </div>
  );
};
