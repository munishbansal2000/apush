import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const ServitudeToSlavery: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const before = useImpact(frame, fps, 80);
  const arrow = useImpact(frame, fps, durationInFrames * 0.45);
  const after = useImpact(frame, fps, durationInFrames * 0.55);
  const punch = useImpact(frame, fps, durationInFrames * 0.8);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ color: '#E8B34B', fontSize: 40, fontWeight: 700, letterSpacing: '0.15em', opacity: title.opacity }}>THE SHIFT</div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 50, marginTop: 50 }}>
        <div style={{ textAlign: 'center', opacity: before.opacity }}>
          <div style={{ color: '#6496FF', fontSize: 48, fontWeight: 800 }}>SERVITUDE</div>
          <div style={{ color: '#AAA', fontSize: 28, marginTop: 12 }}>Temporary</div>
          <div style={{ color: '#AAA', fontSize: 28 }}>Not hereditary</div>
          <div style={{ color: '#AAA', fontSize: 28 }}>Not racial</div>
        </div>
        <div style={{ color: '#E8B34B', fontSize: 72, opacity: arrow.opacity }}>→</div>
        <div style={{ textAlign: 'center', opacity: after.opacity }}>
          <div style={{ color: '#FF6B6B', fontSize: 48, fontWeight: 900 }}>SLAVERY</div>
          <div style={{ color: '#FFF', fontSize: 28, marginTop: 12 }}>Permanent</div>
          <div style={{ color: '#FFF', fontSize: 28 }}>Hereditary</div>
          <div style={{ color: '#FFF', fontSize: 28 }}>Racial</div>
        </div>
      </div>
      <div style={{ color: '#FF6B6B', fontSize: 38, fontWeight: 700, marginTop: 60, opacity: punch.opacity }}>
        By 1700, the line is drawn in law.
      </div>
    </div>
  );
};
