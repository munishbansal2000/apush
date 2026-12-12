import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useCameraShake, useParallax } from '../animation/useAnimationControls';

// PristineMyth: "post-apocalypse calling it Eden"
export const PristineMyth: React.FC<{
  bgImage: string;
}> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const bgParallax = useParallax(frame, durationInFrames, 0.2, 80);
  
  // The myth shatters
  const mythProgress = interpolate(frame, [20, 80], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  const shatterShake = useCameraShake(frame, 80, 14);
  
  const mythText = "PRISTINE WILDERNESS";
  const visibleMyth = mythText.slice(0, Math.floor(mythText.length * (1 - mythProgress)));
  
  const reality1 = useImpact(frame, fps, 100);
  const reality2 = useImpact(frame, fps, durationInFrames * 0.4);
  const reality3 = useImpact(frame, fps, durationInFrames * 0.55);
  const punchline = useImpact(frame, fps, durationInFrames * 0.75);
  
  return (
    <div style={{
      width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#000',
      transform: `translate(${shatterShake.x}px, ${shatterShake.y}px)`,
    }}>
      <div style={{ position: 'absolute', inset: -100, transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)` }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.6 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.45)' }} />
      
      {/* The myth - then it shatters */}
      <div style={{
        position: 'absolute', top: '18%', left: 0, right: 0, textAlign: 'center',
        opacity: 1 - mythProgress,
        transform: `scale(${1 + mythProgress * 0.3})`,
      }}>
        <div style={{
          color: '#FFF', fontSize: 64, fontWeight: 300, letterSpacing: '0.1em',
          textShadow: '2px 2px 8px rgba(0,0,0,0.9)',
          textDecoration: mythProgress > 0.5 ? 'line-through' : 'none',
          textDecorationColor: '#FF6B6B',
          textDecorationThickness: 6,
        }}>
          {visibleMyth}
        </div>
        <div style={{ color: '#AAA', fontSize: 28, marginTop: 15, fontStyle: 'italic', opacity: 1 - mythProgress }}>
          What Europeans thought they saw
        </div>
      </div>
      
      {/* The reality */}
      <div style={{ position: 'absolute', top: '38%', left: 0, right: 0, textAlign: 'center' }}>
        <div style={{ opacity: reality1.opacity, transform: `translateY(${reality1.y}px)`, marginBottom: 20 }}>
          <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
            Controlled burns. Cleared forests. Fish traps.
          </div>
        </div>
        <div style={{ opacity: reality2.opacity, transform: `translateY(${reality2.y}px)`, marginBottom: 20 }}>
          <div style={{ color: '#FFF', fontSize: 36, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
            A landscape people had worked for centuries
          </div>
        </div>
        <div style={{ opacity: reality3.opacity, transform: `translateY(${reality3.y}px)` }}>
          <div style={{ color: '#AAA', fontSize: 30, fontStyle: 'italic', textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
            — William Cronon, <span style={{ fontStyle: 'normal' }}>Changes in the Land</span>
          </div>
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 70, left: 0, right: 0, textAlign: 'center',
        opacity: punchline.opacity, transform: `scale(${punchline.scale})`,
      }}>
        <div style={{ color: '#FF6B6B', fontSize: 44, fontWeight: 800, textShadow: '0 0 30px rgba(255,107,107,0.4)' }}>
          A post-apocalypse — called Eden.
        </div>
      </div>
    </div>
  );
};
