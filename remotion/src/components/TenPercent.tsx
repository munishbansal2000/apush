import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { useImpact, usePulse } from '../animation/useAnimationControls';
import { Img, staticFile } from 'remotion';

export const TenPercent: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  // Count up with impact on each number
  const countProgress = interpolate(frame, [20, durationInFrames * 0.35], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  const pct = Math.floor(10 * countProgress);
  
  // Bar fills with spring (not linear)
  const barProgress = interpolate(frame, [30, durationInFrames * 0.4], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  const barEased = 1 - Math.pow(1 - barProgress, 3); // Ease out cubic
  
  // Pulse on the 10% when it hits
  const pulse = usePulse(frame, fps, 72);
  const isComplete = pct >= 10;
  
  // Impact text
  const line1 = useImpact(frame, fps, durationInFrames * 0.5);
  const line2 = useImpact(frame, fps, durationInFrames * 0.6);
  const line3 = useImpact(frame, fps, durationInFrames * 0.7);
  
  return (
    <div style={{
      width: '100%', height: '100%', backgroundColor: '#0B0E14',
      display: 'flex', flexDirection: 'column', padding: '60px 90px',
    }}>
      <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', marginBottom: 30 }}>
        ELECTION OF 1848
      </div>
      
      {/* Big number with pulse when complete */}
      <div style={{
        color: '#E8B34B', fontSize: 200, fontWeight: 900, lineHeight: 1,
        transform: `scale(${isComplete ? pulse : 0.8 + countProgress * 0.2})`,
        textShadow: '0 0 60px rgba(232,179,75,0.4)',
      }}>
        {pct}%
      </div>
      
      {/* Bar */}
      <div style={{ width: '100%', height: 40, marginTop: 40, backgroundColor: '#282828', borderRadius: 20, overflow: 'hidden' }}>
        <div style={{
          width: `${barEased * 10}%`, height: '100%',
          background: 'linear-gradient(90deg, #E8B34B, #FFD700)',
          borderRadius: 20,
          boxShadow: '0 0 20px rgba(232,179,75,0.5)',
        }} />
      </div>
      <div style={{ color: '#888', fontSize: 24, marginTop: 15 }}>
        Free Soil Party popular vote
      </div>
      
      {/* Candidates: Van Buren (Free Soil) vs Taylor (Whig winner) */}
      <div style={{ display: 'flex', gap: 40, marginTop: 30, alignItems: 'center' }}>
        <div style={{ textAlign: 'center', opacity: line1.opacity }}>
          <Img src={staticFile('martin-van-buren.jpg')} style={{ width: 120, height: 150, objectFit: 'cover', borderRadius: 8, border: '3px solid #E8B34B' }} />
          <div style={{ color: '#E8B34B', fontSize: 20, marginTop: 8 }}>Van Buren</div>
          <div style={{ color: '#888', fontSize: 18 }}>Free Soil 10%</div>
        </div>
        <div style={{ color: '#FFF', fontSize: 36 }}>vs</div>
        <div style={{ textAlign: 'center', opacity: line2.opacity }}>
          <Img src={staticFile('zachary-taylor.jpg')} style={{ width: 120, height: 150, objectFit: 'cover', borderRadius: 8, border: '3px solid #6496FF' }} />
          <div style={{ color: '#6496FF', fontSize: 20, marginTop: 8 }}>Taylor</div>
          <div style={{ color: '#888', fontSize: 18 }}>Whig Winner</div>
        </div>
      </div>
      
      {/* Impact lines */}
      <div style={{ marginTop: 50 }}>
        <div style={{ color: '#FAF6EC', fontSize: 38, marginBottom: 18, opacity: line1.opacity, transform: `translateY(${line1.y}px)` }}>
          Free Soil: anti-expansion, not abolition.
        </div>
        <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, marginBottom: 18, opacity: line2.opacity, transform: `translateY(${line2.y}px)` }}>
          10% was enough to swing New York.
        </div>
        <div style={{ color: '#E8B34B', fontSize: 38, fontWeight: 700, opacity: line3.opacity, transform: `translateY(${line3.y}px)` }}>
          Enough to elect a president.
        </div>
      </div>
    </div>
  );
};
