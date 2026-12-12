import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useCameraShake, useParallax, useTypewriter } from '../animation/useAnimationControls';

export const ProvisoDetonation: React.FC<{
  quote: string;
  attribution: string;
  bgImage: string;
}> = ({ quote, attribution, bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  // IMPACT: Text slams in at frame 30
  const impact = useImpact(frame, fps, 30);
  
  // CAMERA SHAKE: Triggers when text slams
  const shake = useCameraShake(frame, 30, 10);
  
  // PARALLAX: Background drifts slowly
  const bgParallax = useParallax(frame, durationInFrames, 0.2, 60);
  
  // TYPEWRITER: After impact, text types with punctuation pauses
  const typedText = useTypewriter(quote, frame, 45, 2.0);
  
  // Shockwave expands from impact point
  const shockProgress = interpolate(frame, [35, durationInFrames * 0.7], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  
  // Context lines with impact (not fade)
  const ctx1 = useImpact(frame, fps, durationInFrames * 0.55);
  const ctx2 = useImpact(frame, fps, durationInFrames * 0.65);
  
  return (
    <div style={{
      width: '100%', height: '100%', position: 'relative',
      overflow: 'hidden', backgroundColor: '#000',
      // Camera shake applied to entire scene
      transform: `translate(${shake.x}px, ${shake.y}px)`,
    }}>
      {/* Background with parallax */}
      <div style={{
        position: 'absolute', inset: -100, // Extra for parallax movement
        transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)`,
      }}>
        <Img
          src={staticFile(bgImage)}
          style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.85 }}
        />
      </div>
      <div style={{
        position: 'absolute', inset: 0,
        background: 'linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.1) 40%, rgba(0,0,0,0.75) 100%)',
      }} />
      
      {/* Shockwave rings - scale with impact */}
      {[0, 1, 2].map((i) => {
        const rp = Math.max(0, Math.min(1, shockProgress - i * 0.12));
        if (rp <= 0 || rp >= 1) return null;
        return (
          <div key={i} style={{
            position: 'absolute', left: '50%', top: '42%',
            width: 80 + rp * 1500, height: (80 + rp * 1500) * 0.25,
            border: `${4 - rp * 2}px solid #E8B34B`,
            borderRadius: '50%',
            opacity: (1 - rp) * 0.8,
            transform: 'translate(-50%, -50%)',
          }} />
        );
      })}
      
      {/* Kicker with impact */}
      <div style={{
        position: 'absolute', top: 50, left: 0, right: 0, textAlign: 'center',
        color: '#E8B34B', fontSize: 34, fontWeight: 700, letterSpacing: '0.25em',
        textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
        opacity: impact.opacity,
        transform: `translateY(${impact.y}px) scale(${impact.scale})`,
      }}>
        AUGUST 1846 — THE MEXICAN WAR
      </div>
      
      {/* Quote with impact + typewriter */}
      <div style={{
        position: 'absolute', top: '26%', left: 0, right: 0,
        display: 'flex', justifyContent: 'center', padding: '0 120px',
        opacity: impact.opacity,
        transform: `translateY(${impact.y * 0.5}px) scale(${impact.scale})`,
      }}>
        <div style={{ display: 'flex', alignItems: 'flex-start', maxWidth: 1400 }}>
          <div style={{
            width: 10, backgroundColor: '#E8B34B', marginRight: 35,
            alignSelf: 'stretch', minHeight: 140,
            // Gold bar also impacts
            transform: `scaleY(${impact.opacity})`,
            transformOrigin: 'top',
          }} />
          <div style={{
            color: '#FFF', fontSize: 58, lineHeight: 1.45,
            fontFamily: 'Georgia, serif',
            textShadow: '3px 3px 10px rgba(0,0,0,0.95)',
          }}>
            {typedText}
          </div>
        </div>
      </div>
      
      {/* Attribution */}
      <div style={{
        position: 'absolute', top: '60%', left: 0, right: 0, textAlign: 'center',
        color: '#E8B34B', fontSize: 30, fontStyle: 'italic',
        textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
        opacity: interpolate(frame, [90, 100], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
      }}>
        {attribution}
      </div>
      
      {/* Context with IMPACT (not fade) */}
      <div style={{
        position: 'absolute', bottom: 140, left: 0, right: 0, textAlign: 'center',
        color: '#FFF', fontSize: 32,
        textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
        opacity: ctx1.opacity,
        transform: `translateY(${ctx1.y}px) scale(${ctx1.scale})`,
      }}>
        Congressman David Wilmot attaches a rider to a war funding bill
      </div>
      
      <div style={{
        position: 'absolute', bottom: 85, left: 0, right: 0, textAlign: 'center',
        color: '#E8B34B', fontSize: 32, fontWeight: 600,
        textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
        opacity: ctx2.opacity,
        transform: `translateY(${ctx2.y}px) scale(${ctx2.scale})`,
      }}>
        Two sentences that will detonate American politics
      </div>
    </div>
  );
};
