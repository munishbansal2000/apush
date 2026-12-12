import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { useImpact } from '../animation/useAnimationControls';

export const ValladolidDebate: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const title = useImpact(frame, fps, 20);
  const sepulveda = useImpact(frame, fps, 70);
  const lascasas = useImpact(frame, fps, durationInFrames * 0.4);
  const punch = useImpact(frame, fps, durationInFrames * 0.75);
  return (
    <div style={{ width: '100%', height: '100%', backgroundColor: '#0B0E14', position: 'relative' }}>
      <div style={{ position: 'absolute', top: 50, left: 0, right: 0, textAlign: 'center', opacity: title.opacity }}>
        <div style={{ color: '#E8B34B', fontSize: 40, fontWeight: 700, letterSpacing: '0.15em' }}>1550 — VALLADOLID, SPAIN</div>
        <div style={{ color: '#FFF', fontSize: 32, marginTop: 10, fontStyle: 'italic' }}>The first human rights debate in European history</div>
      </div>
      <div style={{ position: 'absolute', top: '30%', left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 80 }}>
        <div style={{ width: 650, padding: 45, border: '4px solid #FF6B6B', borderRadius: 18, opacity: sepulveda.opacity, transform: `translateY(${sepulveda.y}px)` }}>
          <div style={{ color: '#FF6B6B', fontSize: 44, fontWeight: 800 }}>SEPÚLVEDA</div>
          <div style={{ color: '#FFF', fontSize: 30, marginTop: 15 }}>"Natural slaves" — Aristotle justifies conquest</div>
        </div>
        <div style={{ width: 650, padding: 45, border: '4px solid #6496FF', borderRadius: 18, opacity: lascasas.opacity, transform: `translateY(${lascasas.y}px)` }}>
          <div style={{ color: '#6496FF', fontSize: 44, fontWeight: 800 }}>LAS CASAS</div>
          <div style={{ color: '#FFF', fontSize: 30, marginTop: 15 }}>Fully human — conquest is unjust</div>
        </div>
      </div>
      <div style={{ position: 'absolute', bottom: 80, left: 0, right: 0, textAlign: 'center', opacity: punch.opacity }}>
        <div style={{ color: '#888', fontSize: 32, fontStyle: 'italic' }}>No winner declared. The conquest continued anyway.</div>
      </div>
    </div>
  );
};
