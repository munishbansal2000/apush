import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const SpanishReturn: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const r1692 = useImpact(frame, fps, 70);
  const change1 = useImpact(frame, fps, durationInFrames * 0.45);
  const change2 = useImpact(frame, fps, durationInFrames * 0.6);
  const punch = useImpact(frame, fps, durationInFrames * 0.8);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 72, fontWeight: 900, opacity: title.opacity }}>1692</div>
      <div style={{ color: '#FFF', fontSize: 44, fontWeight: 700, marginTop: 10, opacity: title.opacity }}>THE SPANISH RETURN</div>
      <div style={{ color: '#FFF', fontSize: 36, marginTop: 45, opacity: r1692.opacity }}>But something changed.</div>
      <div style={{ marginTop: 35, textAlign: 'center' }}>
        <div style={{ color: '#6496FF', fontSize: 34, opacity: change1.opacity }}>✓ Less forced labor</div>
        <div style={{ color: '#6496FF', fontSize: 34, marginTop: 15, opacity: change2.opacity }}>✓ More religious tolerance</div>
      </div>
      <div style={{ color: '#E8B34B', fontSize: 36, fontWeight: 700, marginTop: 50, opacity: punch.opacity, maxWidth: 1100, textAlign: 'center' }}>
        The revolt failed — and worked.
      </div>
    </div>
  );
};
