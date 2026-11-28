# Single1mstrip —10native LEDEasy colour designs

**Completed29October2026 in LEDEasy6.8.8.** Seven individual colour effects and three automatic mixes. **No text.** Each source was saved, unloaded/reopened, played in Design and observed through an automatic restart.

The model is **8×1 =8logical sections**, each representing six physical LEDs:48LEDs in1m. Native Sculpt shows8total, one logical section/port with8pixels and the other three empty. This is a software layout, not a verified controller assignment.

| Design / editable source | Reopen | Design play | 8-section mapping | Loop | Observed full-file cycle |
|---|---|---|---|---|---|
|[01 White chase forward](Individual-Effects/01-White-Chase-Forward.yme)|PASS|PASS|PASS|PASS|6.9s|
|[02 White chase reverse](Individual-Effects/02-White-Chase-Reverse.yme)|PASS|PASS|PASS|PASS|7.0s|
|[03 Cyan comet with fading tail](Individual-Effects/03-Cyan-Comet-Trail.yme)|PASS|PASS|PASS|PASS|7.0s|
|[04 Symmetric centre wave](Individual-Effects/04-Symmetric-Centre-Wave.yme)|PASS|PASS|PASS|PASS|6.9s|
|[05 Rainbow flow](Individual-Effects/05-Rainbow-Flow.yme)|PASS|PASS|PASS|PASS|10.7s|
|[06 Gentle breathing glow](Individual-Effects/06-Gentle-Breathing-Glow.yme)|PASS|PASS|PASS|PASS|14.0s|
|[07 Soft twinkle](Individual-Effects/07-Soft-Twinkle.yme)|PASS|PASS|PASS|PASS|8.6s|
|[08 Corporate Calm mix](Mixed-Shows/08-Mix-Corporate-Calm.yme)|PASS|PASS|PASS|PASS|22.3s|
|[09 Colour Play mix](Mixed-Shows/09-Mix-Colour-Play.yme)|PASS|PASS|PASS|PASS|27.7s|
|[10 All Seven demo mix](Mixed-Shows/10-Mix-All-Seven-Demo.yme)|PASS|PASS|PASS|PASS|33.9s|

The file cycle can contain several repetitions of the underlying moving pattern. Durations above are measured between captured native counter wraps, with screenshot-sampling uncertainty. The preview speed field was10; it is not claimed to be a precise FPS or a controller speed specification.

## What each design does

- **01 White chase forward:** One lit section moves left to right.
- **02 White chase reverse:** One lit section moves right to left.
- **03 Cyan comet with fading tail:** White head, three dimming cyan sections, four dark sections.
- **04 Symmetric centre wave:** Native mirrored-wave motion, coarse eight-section geometry.
- **05 Rainbow flow:** Native49-colour spectrum moves along the strip.
- **06 Gentle breathing glow:** All eight sections share a gradual gray brightness envelope.
- **07 Soft twinkle:** Up to two1-section highlights with native Random/Breath.
- **08 Corporate Calm mix:** Comet, breathing glow and symmetric wave.
- **09 Colour Play mix:** Rainbow, reverse chase and twinkle.
- **10 All Seven demo mix:** Short excerpts of all seven effects, in order.

Mixes are single native YME timelines. Effects switch automatically, with four native dark frames between blocks and before restarting. All effect and transition ranges were observed in uninterrupted recordings; no operator or script switches files during playback. No crossfade is claimed.

## Verified mapping and genuine screenshots

Both chase directions cover all eight displayed positions, one section at a time. The breathing recording illuminates all eight together. The base mapping is reused unchanged, so it was not rebuilt for every effect. Eight-section motion is spatially stepped; the six LEDs within a section are treated as one controllable unit.

- [Reopened Sculpt mapping:8pixels](Verification/evidence/mapping-8x1-reopened.png)
- [Comet Design preview](Verification/evidence/strip-03-frame-16.png)
- [Rainbow Design preview](Verification/evidence/strip-05-frame-16.png)
- [Breathing Design preview](Verification/evidence/strip-06-frame-16.png)
- [All Seven mix preview](Verification/evidence/strip-10-frame-16.png)

Screenshots and live viewport frames are captured directly from LEDEasy. Each live folder has native counter timestamps. JSON measurements are derived checks, not separately generated effect images or invented native file structures. The twinkle is native Random/Breath, not independently simulated particle lifetimes. Physical smoothness, actual colour order and LED brightness remain NOT TESTED.

## How to preview and change them

Open any linked YME in LEDEasy6.8.8, select Design, close a floating palette if needed, press Home and Play. Start with01or02to inspect section order,06for whole-strip uniformity, and10for the complete demo. All files are separate editable sources. See [mapping and editing instructions](Documentation/Mapping-and-Editing.md) for colours, brightness, speed and native mix replacement.

**These are not memory-card controller programs yet.** No hardware connection, controller Output/export, IC/protocol selection or physical power/port configuration was performed. The ST4K template label does not establish compatibility. Confirm the actual controller and strip details before generating programs.

All **165previous YME sources** remain hash-identical, including the larger Ascentech and Deepak projects. Only new isolated project sources and documentation were created. Detailed tests are in `Verification/Individuals-Review.json`, `Mixes-Review.json`, `application-tests.json` and the native action log.
