import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const ExamPredictions: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const q1 = useImpact(frame, fps, 70);
  const q2 = useImpact(frame, fps, durationInFrames * 0.4);
  const q3 = useImpact(frame, fps, durationInFrames * 0.6);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', padding: '0 150px' }}>
      <div style={{ color: '#E8B34B', fontSize: 44, fontWeight: 800, marginBottom: 50, opacity: title.opacity }}>WHAT THE EXAM WANTS</div>
      <div style={{ textAlign: 'left', maxWidth: 1400 }}>
        <div style={{ marginBottom: 35, opacity: q1.opacity }}>
          <div style={{ color: '#6496FF', fontSize: 32, fontWeight: 700 }}>Q1: Compare</div>
          <div style={{ color: '#FFF', fontSize: 34, marginTop: 10 }}>Native adaptations to environment — pick two regions.</div>
        </div>
        <div style={{ marginBottom: 35, opacity: q2.opacity }}>
          <div style={{ color: '#6496FF', fontSize: 32, fontWeight: 700 }}>Q2: Cause & Effect</div>
          <div style={{ color: '#FFF', fontSize: 34, marginTop: 10 }}>How did the Columbian Exchange transform both worlds?</div>
        </div>
        <div style={{ opacity: q3.opacity }}>
          <div style={{ color: '#6496FF', fontSize: 32, fontWeight: 700 }}>Q3: Continuity & Change</div>
          <div style={{ color: '#FFF', fontSize: 34, marginTop: 10 }}>Labor systems from 1492 to 1700 — what changed?</div>
        </div>
      </div>
    </div>
  );
};
