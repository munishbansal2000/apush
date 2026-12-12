import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useCameraShake } from '../animation/useAnimationControls';

// WrongMath: Columbus's 3,000 miles vs reality 10,000 miles
export const WrongMath: React.FC<{
  bgImage: string;
}> = ({ bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  const titleImpact = useImpact(frame, fps, 20);
  
  // His math vs reality - side by side
  const leftReveal = useImpact(frame, fps, 60);
  const vsReveal = useImpact(frame, fps, durationInFrames * 0.4);
  const rightReveal = useImpact(frame, fps, durationInFrames * 0.5);
  const punchline = useImpact(frame, fps, durationInFrames * 0.75);
  
  const shake = useCameraShake(frame, durationInFrames * 0.5, 10);
  
  return (
    <div style={{
      width: '100%', height: '100%', position: 'relative', overflow: 'hidden', backgroundColor: '#0B0E14',
      transform: `translate(${shake.x}px, ${shake.y}px)`,
    }}>
      <div style={{
        position: 'absolute', top: 50, left: 0, right: 0, textAlign: 'center',
        opacity: titleImpact.opacity, transform: `translateY(${titleImpact.y}px)`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, letterSpacing: '0.15em' }}>
          COLUMBUS'S GAMBLE
        </div>
      </div>
      
      <div style={{ position: 'absolute', top: '25%', left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 60 }}>
        {/* His math */}
        <div style={{
          flex: 1, maxWidth: 700, padding: 50, marginLeft: 80,
          border: '4px solid #6496FF', borderRadius: 16, backgroundColor: 'rgba(100,150,255,0.08)',
          opacity: leftReveal.opacity, transform: `translateY(${leftReveal.y}px) scale(${leftReveal.scale})`,
        }}>
          <div style={{ color: '#6496FF', fontSize: 32, fontWeight: 700, marginBottom: 20 }}>HIS MATH</div>
          <div style={{ color: '#FFF', fontSize: 72, fontWeight: 900 }}>3,000</div>
          <div style={{ color: '#AAA', fontSize: 28, marginTop: 10 }}>miles west of the Canaries to Asia</div>
        </div>
        
        {/* VS */}
        <div style={{
          display: 'flex', alignItems: 'center',
          opacity: vsReveal.opacity, transform: `scale(${vsReveal.scale})`,
        }}>
          <div style={{ color: '#FF6B6B', fontSize: 64, fontWeight: 900 }}>VS</div>
        </div>
        
        {/* Reality */}
        <div style={{
          flex: 1, maxWidth: 700, padding: 50, marginRight: 80,
          border: '4px solid #FF6B6B', borderRadius: 16, backgroundColor: 'rgba(255,107,107,0.08)',
          opacity: rightReveal.opacity, transform: `translateY(${rightReveal.y}px) scale(${rightReveal.scale})`,
        }}>
          <div style={{ color: '#FF6B6B', fontSize: 32, fontWeight: 700, marginBottom: 20 }}>REALITY</div>
          <div style={{ color: '#FFF', fontSize: 72, fontWeight: 900 }}>10,000</div>
          <div style={{ color: '#AAA', fontSize: 28, marginTop: 10 }}>miles — and a continent in the way</div>
        </div>
      </div>
      
      <div style={{
        position: 'absolute', bottom: 80, left: 0, right: 0, textAlign: 'center',
        opacity: punchline.opacity, transform: `scale(${punchline.scale})`,
      }}>
        <div style={{ color: '#E8B34B', fontSize: 44, fontWeight: 800 }}>
          Wrong map. New world.
        </div>
      </div>
    </div>
  );
};
