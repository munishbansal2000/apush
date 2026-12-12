import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, Img, staticFile } from 'remotion';
import { useImpact, useCameraShake, useParallax, useStagger } from '../animation/useAnimationControls';

export const PyramidBuild: React.FC<{
  layers: Array<{ number: string; label: string }>;
  bgImage: string;
}> = ({ layers, bgImage }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  
  // Background parallax
  const bgParallax = useParallax(frame, durationInFrames, 0.15, 80);
  
  // Camera shake when base layer slams (last layer)
  const baseAppearFrame = ((layers.length - 1) / layers.length) * durationInFrames * 0.6;
  const shake = useCameraShake(frame, baseAppearFrame, 12);
  
  return (
    <div style={{
      width: '100%', height: '100%', position: 'relative',
      overflow: 'hidden', backgroundColor: '#000',
      transform: `translate(${shake.x}px, ${shake.y}px)`,
    }}>
      <div style={{
        position: 'absolute', inset: -100,
        transform: `translate(${bgParallax.x}px, ${bgParallax.y}px)`,
      }}>
        <Img src={staticFile(bgImage)} style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.4 }} />
      </div>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.55)' }} />
      
      <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', padding: '50px 0' }}>
        <div style={{ color: '#E8B34B', fontSize: 42, fontWeight: 700, letterSpacing: '0.15em', marginBottom: 50, textShadow: '2px 2px 6px rgba(0,0,0,0.9)' }}>
          THE COTTON KINGDOM — 1840
        </div>
        
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18, width: '100%' }}>
          {layers.map((layer, i) => {
            // Each layer impacts in with stagger
            const stagger = useStagger(i, frame, fps, 25, 30);
            const isBase = i === layers.length - 1;
            const width = 340 + (i + 1) * 170;
            
            if (frame < 30 + i * 25) return null;
            
            return (
              <div key={i} style={{
                width, padding: '22px 35px',
                border: `4px solid ${isBase ? '#E8B34B' : 'rgba(255,255,255,0.35)'}`,
                borderRadius: 14,
                backgroundColor: isBase ? 'rgba(232, 179, 75, 0.12)' : 'rgba(0,0,0,0.55)',
                display: 'flex', alignItems: 'center', gap: 25,
                opacity: stagger.opacity,
                transform: `translateY(${stagger.y}px) scale(${stagger.scale})`,
                // Base layer gets extra impact
                boxShadow: isBase ? '0 0 40px rgba(232,179,75,0.3)' : 'none',
              }}>
                <div style={{ color: isBase ? '#E8B34B' : '#FFF', fontSize: 46, fontWeight: 800, minWidth: 150, textShadow: '2px 2px 4px rgba(0,0,0,0.8)' }}>
                  {layer.number}
                </div>
                <div style={{ color: '#FFF', fontSize: 30, textShadow: '1px 1px 3px rgba(0,0,0,0.8)' }}>
                  {layer.label}
                </div>
              </div>
            );
          })}
        </div>
        
        {/* Impact text for base */}
        <div style={{
          position: 'absolute', bottom: 70,
          color: '#E8B34B', fontSize: 34, fontWeight: 700, textAlign: 'center',
          textShadow: '2px 2px 6px rgba(0,0,0,0.9)',
          ...(() => {
            const imp = useImpact(frame, fps, durationInFrames * 0.65);
            return { opacity: imp.opacity, transform: `translateY(${imp.y}px) scale(${imp.scale})` };
          })(),
        }}>
          The base is 2.8 million enslaved people.
        </div>
      </div>
    </div>
  );
};
