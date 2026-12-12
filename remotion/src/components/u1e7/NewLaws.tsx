import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const NewLaws: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const law = useImpact(frame, fps, 70);
  const result = useImpact(frame, fps, durationInFrames * 0.5);
  const punch = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 40, fontWeight: 700, opacity: title.opacity }}>1542 — THE NEW LAWS</div>
      <div style={{ maxWidth: 1100, padding: 50, border: '4px solid #6496FF', borderRadius: 18, marginTop: 40, textAlign: 'center', opacity: law.opacity, transform: `scale(${law.scale})` }}>
        <div style={{ color: '#FFF', fontSize: 42, fontWeight: 700 }}>Encomiendas cannot be inherited.</div>
        <div style={{ color: '#AAA', fontSize: 30, marginTop: 15 }}>Las Casas wins on paper.</div>
      </div>
      <div style={{ color: '#FF6B6B', fontSize: 44, fontWeight: 800, marginTop: 50, opacity: result.opacity }}>THE COLONISTS REVOLT.</div>
      <div style={{ color: '#888', fontSize: 32, marginTop: 20, fontStyle: 'italic', opacity: punch.opacity }}>The laws are revoked. The debate changed nothing on the ground.</div>
    </div>
  );
};
