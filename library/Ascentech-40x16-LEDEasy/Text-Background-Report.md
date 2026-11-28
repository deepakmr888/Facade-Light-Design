# Text with changing backgrounds —29October2026

**Three additional editable LEDEasy6.8.8 designs** use the exact wording **Ascentech Lightening Solution** on the verified40×16/640-pixel matrix. All were authored through native Color Process and native frame copying, saved, unloaded/reopened and played. The original scrolling source and all68pre-addition source files remain hash-identical.

| Design / native source | Reopen | Design play | Text / mapping | Background changes | Loop | Recorded cycle |
|---|---|---|---|---|---|---|
|[Ocean bands behind white text](Individual-Effects/22-Scrolling-Text-Ocean-Bands.yme)|PASS|PASS|PASS|PASS|PASS|9.7s|
|[Coordinated foreground/background colours](Individual-Effects/23-Scrolling-Text-Coordinated-Colours.yme)|PASS|PASS|PASS|PASS|PASS|9.6s|
|[Gentle cyan text/background pulse](Individual-Effects/24-Scrolling-Text-Gentle-Pulse.yme)|PASS|PASS|PASS|PASS|PASS|9.5s|

**[Automatic text/background sampler](Mixed-Shows/Ascentech-Text-Background-Show-01.yme) —PASS**,615native frames, three automatic205-frame design blocks, observed cycle **28.9s** between recorded restarts. This is one YME timeline, with no operator switching or external video.

## What changes

- **Ocean:** four10-column bands shift through eight dark blue/cyan colour phases while white text scrolls left. This is a stepped travelling-band approximation.
- **Coordinated colours:** bright white/cyan/gold/magenta text and complementary dim whole-matrix backgrounds change at the same eight frame-range boundaries.
- **Gentle pulse:** cyan text varies from(0,170,190)to(0,235,255)and its dark blue background changes with the same eight-step envelope. Letters remain bright throughout.

These changes share the text animation's native timeline. They are baked, editable frame colours—not retained live layers, text-reactive logic, fluid simulation or continuous per-frame crossfades. Scrolling positions and the complete205-frame source were preserved.

## Checks and direct screenshots

For each saved file, the bright foreground mask at native frames40,100and160matches the verified original text exactly. Backgrounds stay at RGB channel values≤45; foreground channels reach at least190in those samples. This is a software colour-value check, not a calibrated physical contrast test. Live recordings show multiple background colours, foreground colour variation where intended, and at least two automatic restarts. The sampler's three sampled blocks match the corresponding saved designs exactly.

- [Ocean native Design screenshot](Verification/evidence/text-bg-22-frame-100.png)
- [Coordinated-colour native Design screenshot](Verification/evidence/text-bg-23-frame-100.png)
- [Pulse native Design screenshot](Verification/evidence/text-bg-24-frame-100.png)
- [Current LEDEasy6.8.8 About screenshot](Verification/evidence/version-resumed-20261029.png)

Live captures and native counter timestamps are under `Verification/evidence/text-bg-22-live`, `text-bg-23-live`, `text-bg-24-live` and `text-bg-show-live`. These are direct LEDEasy screenshots. A preliminary editor-window capture taken before refocusing the resumed application was excluded and moved to `Verification/baseline/Non-LEDEasy-Editor-Resume-20261029.png`; it is not application evidence.

## Editing and limits

Save As a new copy. To recolour letters, Color Process replaces the actual bright foreground RGB over the intended frame range. To change a background, replace the relevant dark RGB over its range/Subarea, keeping text colours out of the source selection. Ocean uses four10-column Subareas; the other two use the full matrix. The eight temporal ranges are `floor(p×205/8)+1`through`floor((p+1)×205/8)`for p0–7. Change timing by editing native frame ranges/repetitions or the playback speed, then measure the reopened loop. Change wording/font by regenerating native text frames before recolouring its background. See [Editing Guide](Documentation/Editing-Guide.md).

No original mapping, existing project, hardware setting or controller output was modified. Physical readability, row spacing, actual strip protocol/ports/power and real hardware playback remain NOT TESTED. Native foreground/background phases are fully application-tested; their stepped appearance is an explicit approximation.

Machine-readable tests: `Verification/Text-Background-Review.json`. Earlier20animation designs, scrolling text and four mixed shows remain available in [Results-Report.md](Results-Report.md).

### Native sampler alignment and excluded trials

The first two inserted sampler blocks show a one-frame phase offset relative to the standalone seek index. Sampler frames40and245were checked pixel-for-pixel against standalone frame39; the original third block at sampler450matches standalone frame40. These full-frame comparisons passed. The offset is recorded rather than assuming identical seek indices.

Initial resumed captures with the Design palette obscuring the viewport were excluded and archived in Verification/baseline/Obscured-Text-Trials-20261029. The same saved sources were retested with the palette closed and playback paused before seek checks. No source rebuilding was needed.
