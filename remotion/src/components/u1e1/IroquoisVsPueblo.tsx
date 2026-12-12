import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useStagger } from '../animation/useAnimationControls';

// IroquoisVsPueblo: Confederacy vs village councils
export const IroquoisVsPueblo: React.FC<{
  iroquoisImage: string;
  puebloImage: string;
}> = ({ iroquoisImage, puebloImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const titleImpact = useImpact(frame, fps, 20);
  
  // Split screen reveal
  const splitProgress = interpolate(frame, [40, 90], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  
  const leftStagger = useStagger(0, frame, fps, 15, 100);
  const rightStagger = useStagger(1, frame, fps, 15, 120);
  
  const punchline = useImpact(frame, fps, durationInFrames * 0.7);
  
  return (
    <div style={{ width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#0B0E14' }}>
      <div style={{
        position: 'absolute', top: 50, left: 0, right: 0, textAlign: 'center', zIndex: 10,
        opacity: titleImpact.opacity, transform: `translateY(${titleImpact.y}px)`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, letterSpacing: '0.15em', textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          TWO GOVERNMENTS, ONE PROBLEM
        </div>
      </div>
      
      {/* Split screen */}
      <div style={{ position: 'absolute', top: 140, bottom: 140, left: 0, right: 0, display: 'flex' }}>
        {/* Iroquois - left */}
        <div style={{
          flex: 1, position: 'relative', overflow: 'hidden',
          opacity: leftStagger.opacity,
          transform: `translateX(${(1 - splitProgress) * -100}px)`,
          borderRight: '4px solid #E8B34B',
        }}>
          <Img src={staticFile(iroquoisImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.7 }} />
          <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(to top, rgba(0,0,0,0.85), transparent 60%)' }} />
          <div style={{ position: 'absolute', bottom: 30, left: 30, right: 30 }}>
            <div style={{ color: '#6496FF', fontSize: 44, fontWeight: 800, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
              IROQUOIS
            </div>
            <div style={{ color: '#FFF', fontSize: 28, marginTop: 10, textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
              Five nations, Great Law of Peace
            </div>
            <div style={{ color: '#FFF', fontSize: 26, marginTop: 8, textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
              Grand Council — everyone must agree
            </div>
            <div style={{ color: '#AAA', fontSize: 24, marginTop: 8, fontStyle: 'italic' }}>
              Clans choose leaders through mother's line
            </div>
          </div>
        </div>
        
        {/* Pueblo - right */}
        <div style={{
          flex: 1, position: 'relative', overflow: 'hidden',
          opacity: rightStagger.opacity,
          transform: `translateX(${(1 - splitProgress) * 100}px)`,
        }}>
          <Img src={staticFile(puebloImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.7 }} />
          <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(to top, rgba(0,0,0,0.85), transparent 60%)' }} />
          <div style={{ position: 'absolute', bottom: 30, left: 30, right: 30 }}>
            <div style={{ color: '#FF6B6B', fontSize: 44, fontWeight: 800, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
              PUEBLO
            </div>
            <div style={{ color: '#FFF', fontSize: 28, marginTop: 10, textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
              Village-based, each town runs itself
            </div>
            <div style={{ color: '#FFF', fontSize: 26, marginTop: 8, textShadow: '1px 1px 3px rgba(0,0,0,0.9)' }}>
              Tied by trade and ceremony
            </div>
            <div style={{ color: '#AAA', fontSize: 24, marginTop: 8, fontStyle: 'italic' }}>
              Kiva at the center of it all
            </div>
          </div>
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 40, left: 0, right: 0, textAlign: 'center',
        opacity: punchline.opacity, transform: `scale(${punchline.scale})`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          Different land, different problems — different governments.
        </div>
      </div>
    </div>
  );
};
