import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const SenateScale: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  // Scale tips with weight — not linear, accelerates
  const tipProgress = interpolate(frame, 
    [durationInFrames * 0.25, durationInFrames * 0.75],
    [0, 1],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );
  // Ease in (slow start, fast tip) — feels like real weight shifting
  const eased = tipProgress < 0.5 
    ? 2 * tipProgress * tipProgress 
    : 1 - Math.pow(-2 * tipProgress + 2, 2) / 2;
  const tilt = -14 * eased; // degrees
  
  // Context with impact
  const ctx1 = useImpact(frame, fps, durationInFrames * 0.7);
  const ctx2 = useImpact(frame, fps, durationInFrames * 0.8);
  
  const beamLength = 850;
  
  return (
    <div style={{
      width: '100%', height: '100%', backgroundColor: '#0B0E14',
      display: 'flex', flexDirection: 'column', alignItems: 'center',
      padding: '40px 0', position: 'relative',
    }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', marginBottom: 15 }}>
        THE SENATE MATH
      </div>
      
      <div style={{ display: 'flex', gap: 25, alignItems: 'baseline', marginBottom: 30 }}>
        <span style={{ color: '#FAF6EC', fontSize: 52 }}>1 territory =</span>
        <span style={{ color: '#E8B34B', fontSize: 52, fontWeight: 800 }}>2 senators</span>
      </div>
      
      {/* Scale with realistic physics */}
      <div style={{ position: 'relative', width: beamLength + 200, height: 520 }}>
        <div style={{ position: 'absolute', left: '50%', bottom: 0, width: 14, height: 320, backgroundColor: '#E8B34B', transform: 'translateX(-50%)' }} />
        <div style={{ position: 'absolute', left: '50%', bottom: 0, width: 260, height: 14, backgroundColor: '#E8B34B', transform: 'translateX(-50%)' }} />
        
        {/* Beam rotates with eased physics */}
        <div style={{
          position: 'absolute', left: '50%', top: 110,
          width: beamLength, height: 12, backgroundColor: '#E8B34B',
          transform: `translateX(-50%) rotate(${tilt}deg)`,
          transformOrigin: 'center',
          transition: 'none',
        }}>
          {/* South pan */}
          <div style={{ position: 'absolute', left: 0, top: 12, transform: 'translateX(-50%)', display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            <div style={{ width: 4, height: 90, backgroundColor: '#FAF6EC' }} />
            <div style={{ width: 150, height: 45, border: '4px solid #FF6B6B', borderRadius: '0 0 75px 75px', borderTop: 'none' }} />
            <div style={{ color: '#FF6B6B', fontSize: 30, fontWeight: 800, marginTop: 12 }}>SOUTH</div>
            <div style={{ color: '#888', fontSize: 22, marginTop: 5 }}>15 states</div>
          </div>
          
          {/* North pan */}
          <div style={{ position: 'absolute', right: 0, top: 12, transform: 'translateX(50%)', display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            <div style={{ width: 4, height: 90, backgroundColor: '#FAF6EC' }} />
            <div style={{ width: 150, height: 45, border: '4px solid #6496FF', borderRadius: '0 0 75px 75px', borderTop: 'none' }} />
            <div style={{ color: '#6496FF', fontSize: 30, fontWeight: 800, marginTop: 12 }}>NORTH</div>
            <div style={{ color: '#888', fontSize: 22, marginTop: 5 }}>growing...</div>
          </div>
        </div>
        
        <div style={{ position: 'absolute', left: '50%', top: 110, width: 34, height: 34, backgroundColor: '#E8B34B', borderRadius: '50%', transform: 'translate(-50%, -50%)' }} />
      </div>
      
      {/* Context */}
      <div style={{
        position: 'absolute', bottom: 50, textAlign: 'center',
        opacity: ctx1.opacity, transform: `translateY(${ctx1.y}px)`,
      }}>
        <div style={{ color: '#FAF6EC', fontSize: 30 }}>The House is lost. The Senate is the only veto.</div>
        <div style={{ color: '#E8B34B', fontSize: 30, fontWeight: 700, marginTop: 10, opacity: ctx2.opacity }}>
          Lose it, lose everything.
        </div>
      </div>
    </div>
  );
};
