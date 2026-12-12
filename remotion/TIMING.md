# U5-E1 Remotion Timing Manifest

## Critical: Durations must match TTS audio

The Remotion compositions are pre-rendered offline. Their durations MUST match
the TTS audio durations for the corresponding scenes, or the video/audio will
go out of sync.

## Current estimates (UPDATE AFTER TTS RENDER)

These are based on ~11.1s per turn average (578s / 52 turns).
After you render TTS on Windows, run the timing extraction and update these.

| Scene | Component | Turns | Est. Duration | Frames (30fps) |
|-------|-----------|-------|---------------|----------------|
| scene-01 | ProvisoDetonation | 0-2 | 22.2s | 666 |
| scene-04 | PyramidBuild | 9-10 | 22.2s | 666 |
| scene-06 | SenateScale | 15-17 | 22.2s | 666 |
| scene-11 | TenPercent | 34-36 | 22.2s | 666 |

## How to update after TTS render

1. Render TTS audio for U5-E1 on Windows
2. Run timing extraction (Vosk or similar) to get per-turn durations
3. Calculate scene durations: sum of turn durations in each scene's turn range
4. Update `src/Root.tsx`:
   - Change SCENE_XX_DUR to `Math.round(actualSeconds * 30)`
5. Re-render the 4 compositions
6. The animations scale automatically (they use durationInFrames proportionally)

## Animation timing notes

All 4 components use `durationInFrames` for their internal timing:
- Text reveals: first 35% of duration
- Shockwaves/impacts: 35-70% of duration  
- Context lines: 55-75% of duration
- Background parallax: full duration

This means they adapt to any duration — but the COMPOSITION duration
must match the TTS, or you'll have dead air or cut-off audio.
