import React from 'react';
import { Composition } from 'remotion';
import { ProvisoDetonation } from './components/ProvisoDetonation';
import { PyramidBuild } from './components/PyramidBuild';
import { SenateScale } from './components/SenateScale';
import { TenPercent } from './components/TenPercent';
// U1-E1 flagship components
import { CahokiaReveal } from './components/u1e1/CahokiaReveal';
import { MaizeDomestication } from './components/u1e1/MaizeDomestication';
import { IroquoisVsPueblo } from './components/u1e1/IroquoisVsPueblo';
import { PristineMyth } from './components/u1e1/PristineMyth';
// U1-E2 flagship components
import { WrongMath } from './components/u1e2/WrongMath';
import { TordesillasLine } from './components/u1e2/TordesillasLine';
import { GoldGodGlory } from './components/u1e2/GoldGodGlory';
import { ColumbianExchange } from './components/u1e2/ColumbianExchange';
// U1-E3 flagship components
import { PotosiSilver } from './components/u1e3/PotosiSilver';
import { BlackLegend } from './components/u1e3/BlackLegend';
import { EnglandsChallenge } from './components/u1e3/EnglandsChallenge';
// U1-E4 flagship components
import { JointStock } from './components/u1e4/JointStock';
import { TobaccoSaves } from './components/u1e4/TobaccoSaves';
import { HouseOfBurgesses } from './components/u1e4/HouseOfBurgesses';
// U1-E5 flagship components
import { SilverFlood } from './components/u1e5/SilverFlood';
import { MitaSystem } from './components/u1e5/MitaSystem';
import { PriceRevolution } from './components/u1e5/PriceRevolution';
// U1-E6 flagship components
import { LaborLadder } from './components/u1e6/LaborLadder';
import { BaconRebellion } from './components/u1e6/BaconRebellion';
import { ServitudeToSlavery } from './components/u1e6/ServitudeToSlavery';
// U1-E7 flagship components
import { ValladolidDebate } from './components/u1e7/ValladolidDebate';
import { CastaSystem } from './components/u1e7/CastaSystem';
import { NewLaws } from './components/u1e7/NewLaws';
// U1-E8 flagship components
import { PuebloRevolt } from './components/u1e8/PuebloRevolt';
import { CausesOfRevolt } from './components/u1e8/CausesOfRevolt';
import { SpanishReturn } from './components/u1e8/SpanishReturn';
// U1-E9 flagship components
import { Unit1Timeline } from './components/u1e9/Unit1Timeline';
import { KeyComparisons } from './components/u1e9/KeyComparisons';
import { ExamPredictions } from './components/u1e9/ExamPredictions';

// Durations MUST match TTS turn timings from scene_plan.json
// scene-01: turns 0-2 (~22s) | scene-04: turns 9-10 (~22s)
// scene-06: turns 15-17 (~22s) | scene-11: turns 34-36 (~22s)
// These are estimates — update after TTS render with real timings.json

const FPS = 30;
const SCENE_01_DUR = 842; // 28.1s real TTS
const SCENE_04_DUR = 1196; // 39.9s real TTS
const SCENE_06_DUR = 907; // 30.3s real TTS
const SCENE_11_DUR = 1067; // 35.6s real TTS

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="ProvisoDetonation"
        component={ProvisoDetonation}
        durationInFrames={SCENE_01_DUR}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={{
          quote: '"Neither slavery nor involuntary servitude shall ever exist in any part of such territory..."',
          attribution: '— The Wilmot Proviso, August 1846',
          bgImage: 'mexican-war.jpg',
        }}
      />
      <Composition
        id="PyramidBuild"
        component={PyramidBuild}
        durationInFrames={SCENE_04_DUR}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={{
          layers: [
            { number: '2,000', label: 'planter families at the top' },
            { number: '75%', label: 'yeoman farmers' },
            { number: '—', label: 'poor whites' },
            { number: '2.8M', label: 'enslaved Black people at the base' },
          ],
          bgImage: 'cotton-field.jpg',
        }}
      />
      <Composition
        id="SenateScale"
        component={SenateScale}
        durationInFrames={SCENE_06_DUR}
        fps={FPS}
        width={1920}
        height={1080}
      />
      <Composition
        id="TenPercent"
        component={TenPercent}
        durationInFrames={SCENE_11_DUR}
        fps={FPS}
        width={1920}
        height={1080}
      />
      {/* U1-E1: Native Societies flagship moments */}
      <Composition
        id="U1E1_CahokiaReveal"
        component={CahokiaReveal}
        durationInFrames={Math.round(33 * FPS)}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={{ bgImage: 'u1-e1/cahokia-monks-mound.jpg' }}
      />
      <Composition
        id="U1E1_MaizeDomestication"
        component={MaizeDomestication}
        durationInFrames={Math.round(33 * FPS)}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={{ bgImage: 'u1-e1/debry-maize-planting.jpg' }}
      />
      <Composition
        id="U1E1_IroquoisVsPueblo"
        component={IroquoisVsPueblo}
        durationInFrames={Math.round(44 * FPS)}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={{
          iroquoisImage: 'u1-e1/six-nations-chiefs-1871.jpg',
          puebloImage: 'u1-e1/taos-pueblo.jpg',
        }}
      />
      <Composition
        id="U1E1_PristineMyth"
        component={PristineMyth}
        durationInFrames={Math.round(44 * FPS)}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={{ bgImage: 'u1-e1/catlin-prairie-meadows-burning.jpg' }}
      />
      {/* U1-E2: Wrong Map, New World */}
      <Composition id="U1E2_WrongMath" component={WrongMath} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ bgImage: 'u1-e2/portolan-chart.jpg' }} />
      <Composition id="U1E2_TordesillasLine" component={TordesillasLine} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ bgImage: 'u1-e2/cantino-planisphere.jpg' }} />
      <Composition id="U1E2_GoldGodGlory" component={GoldGodGlory} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E2_ColumbianExchange" component={ColumbianExchange} durationInFrames={Math.round(35 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E3: Empire and Envy */}
      <Composition id="U1E3_PotosiSilver" component={PotosiSilver} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ bgImage: 'u1-e3/potosi.jpg' }} />
      <Composition id="U1E3_BlackLegend" component={BlackLegend} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ bgImage: 'u1-e3/debry-engraving.jpg' }} />
      <Composition id="U1E3_EnglandsChallenge" component={EnglandsChallenge} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E4: Planting, Not Raiding */}
      <Composition id="U1E4_JointStock" component={JointStock} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E4_TobaccoSaves" component={TobaccoSaves} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ bgImage: 'u1-e4/tobacco-field.jpg' }} />
      <Composition id="U1E4_HouseOfBurgesses" component={HouseOfBurgesses} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E5: Silver Empire */}
      <Composition id="U1E5_SilverFlood" component={SilverFlood} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E5_MitaSystem" component={MitaSystem} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E5_PriceRevolution" component={PriceRevolution} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E6: Labor Systems */}
      <Composition id="U1E6_LaborLadder" component={LaborLadder} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E6_BaconRebellion" component={BaconRebellion} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E6_ServitudeToSlavery" component={ServitudeToSlavery} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E7: Valladolid Debate */}
      <Composition id="U1E7_ValladolidDebate" component={ValladolidDebate} durationInFrames={Math.round(35 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E7_CastaSystem" component={CastaSystem} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E7_NewLaws" component={NewLaws} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E8: Pueblo Revolt */}
      <Composition id="U1E8_PuebloRevolt" component={PuebloRevolt} durationInFrames={Math.round(35 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ bgImage: 'u1-e8/taos-pueblo.jpg' }} />
      <Composition id="U1E8_CausesOfRevolt" component={CausesOfRevolt} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E8_SpanishReturn" component={SpanishReturn} durationInFrames={Math.round(25 * FPS)} fps={FPS} width={1920} height={1080} />
      {/* U1-E9: Cram Session */}
      <Composition id="U1E9_Unit1Timeline" component={Unit1Timeline} durationInFrames={Math.round(40 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E9_KeyComparisons" component={KeyComparisons} durationInFrames={Math.round(30 * FPS)} fps={FPS} width={1920} height={1080} />
      <Composition id="U1E9_ExamPredictions" component={ExamPredictions} durationInFrames={Math.round(35 * FPS)} fps={FPS} width={1920} height={1080} />
    </>
  );
};
