import { useCurrentFrame, interpolate, spring } from 'remotion';

/**
 * Real animation controls for APUSH motion graphics.
 * Not slide++ — these are physics-based, choreographed, cinematic.
 */

// Impact: Element slams in with overshoot, then settles
// Use for: Text that hits, numbers that land, reveals with weight
export const useImpact = (frame: number, fps: number, delay: number = 0) => {
  const s = spring({
    frame: frame - delay,
    fps,
    config: { damping: 8, stiffness: 300, mass: 0.8 }, // Punchy, not soft
  });
  const clamped = Math.max(0, Math.min(1, s));
  return {
    scale: 0.6 + clamped * 0.4,
    opacity: clamped,
    // Overshoot creates the "slam" feel
    y: (1 - clamped) * 100,
  };
};

// Camera shake: Subtle handheld feel on impact moments
export const useCameraShake = (frame: number, triggerFrame: number, intensity: number = 8) => {
  if (frame < triggerFrame) return { x: 0, y: 0 };
  const t = frame - triggerFrame;
  const decay = Math.exp(-t / 12); // Decays over ~12 frames
  // Pseudo-random but deterministic
  const x = Math.sin(t * 1.7) * intensity * decay;
  const y = Math.cos(t * 2.3) * intensity * decay;
  return { x, y };
};

// Parallax layers: Foreground/mid/background move at different rates
// depth: 0 (background) to 1 (foreground)
export const useParallax = (frame: number, totalFrames: number, depth: number, maxShift: number = 100) => {
  const progress = frame / totalFrames;
  // Background moves slow, foreground moves fast
  const shift = (progress - 0.5) * maxShift * (0.3 + depth * 0.7);
  return { x: shift, y: shift * 0.5 };
};

// Typewriter with variable speed (pauses on punctuation)
export const useTypewriter = (text: string, frame: number, startFrame: number, charsPerFrame: number = 1.5) => {
  const words = text.split(' ');
  let charCount = 0;
  const result: string[] = [];
  
  for (let i = 0; i < words.length; i++) {
    const word = words[i];
    // Pause longer after periods, commas
    const pause = word.endsWith('.') ? 8 : word.endsWith(',') ? 4 : 0;
    const wordStart = startFrame + charCount / charsPerFrame;
    const wordEnd = wordStart + word.length / charsPerFrame + pause;
    
    if (frame >= wordStart) {
      const charsToShow = Math.min(
        word.length,
        Math.floor((frame - wordStart) * charsPerFrame)
      );
      result.push(word.slice(0, charsToShow));
    }
    charCount += word.length + 1; // +1 for space
  }
  
  return result.join(' ');
};

// Stagger: Elements cascade in with spring physics
export const useStagger = (
  index: number,
  frame: number,
  fps: number,
  staggerDelay: number = 8,
  baseDelay: number = 0
) => {
  const s = spring({
    frame: frame - baseDelay - index * staggerDelay,
    fps,
    config: { damping: 12, stiffness: 200 },
  });
  const clamped = Math.max(0, Math.min(1, s));
  return {
    opacity: clamped,
    y: (1 - clamped) * 60,
    scale: 0.9 + clamped * 0.1,
  };
};

// Pulse: Rhythmic scale for emphasis (heartbeat, etc.)
export const usePulse = (frame: number, fps: number, bpm: number = 60) => {
  const beatsPerFrame = bpm / 60 / fps;
  const phase = (frame * beatsPerFrame) % 1;
  // Sharp attack, smooth decay
  const pulse = phase < 0.15 ? 1 - phase / 0.15 : 0;
  return 1 + pulse * 0.08;
};

// Reveal mask: Wipe reveal with feathered edge
export const useWipeReveal = (frame: number, startFrame: number, duration: number) => {
  const progress = interpolate(frame, [startFrame, startFrame + duration], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return {
    clipPath: `inset(0 ${100 - progress * 100}% 0 0)`,
    progress,
  };
};

// 3D tilt: Perspective transform for depth
export const useTilt3D = (frame: number, totalFrames: number, maxTilt: number = 8) => {
  const progress = frame / totalFrames;
  const tiltX = Math.sin(progress * Math.PI * 2) * maxTilt * 0.3;
  const tiltY = (progress - 0.5) * maxTilt;
  return {
    transform: `perspective(1200px) rotateX(${tiltX}deg) rotateY(${tiltY}deg)`,
  };
};
