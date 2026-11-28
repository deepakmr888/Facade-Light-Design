# Suruchi office — LEDEasy reference recreation

Two separate native LEDEasy projects recreate the architectural accent lighting on the video's two elevations. These are the **authorized visual fallback**; independent RGBW output was not established.

| Open in LEDEasy | Architectural lighting | Native timeline | Virtual samples |
|---|---|---|---|
| [01-Suruchi-Vertical-Elevation.yme](01-Suruchi-Vertical-Elevation.yme) | Repeated segmented verticals, sloping edge, roof and roof return; travelling colour/white patterns | 2,175 frames, source 0–86.96 seconds | 1,503; sections 983 + 520 |
| [02-Suruchi-Balcony-Elevation.yme](02-Suruchi-Balcony-Elevation.yme) | Two balcony rectangles, roof cap, seven lower vertical accents and visible side-slope sections | 2,174 frames, source 90–176.92 seconds | 923; one section |

Use **LEDEasy logo → Open**, choose a YME, then **Design → Home → Play**. The Output tab has its own preview Play button. Sources were saved and reopened in the application. Keep the supplied grid sizes: **152×137** for the first elevation and **182×127** for the second. Importing another drawing can replace the mapping; open the complete YME to review these designs.

The native sources contain editable colour frames and virtual mapping. Individual frame colours can be changed with LEDEasy's native tools. They are not persistent procedural effect layers; substantial changes to timing or lighting paths should regenerate the matching media using the retained scripts. Original source RGB and per-frame video timestamps are retained for that purpose.

## What matches, and what remains approximate

The designs use RGB samples taken from the actual reference animation along image-traced architectural light paths. They do not reuse the older MADRIX Design B animation. Advertising/media content is omitted as requested. The camera-change interval between the two selected clips is excluded. Architectural ambient lighting, interior windows, planting and soffit illumination in the reference are not claimed as newly designed or mapped physical wash fixtures.

This is a visual recreation from compressed footage, not the original animation programming. Colour sampling takes the brightest pixel in a 3×3 source neighbourhood; the source is sampled at 25 frames/second without motion interpolation. Reflections/compression and foreground occlusion can affect values. Flag-obscured samples are withheld. Image tracing and a four-image-pixel grid limit placement precision; the drawing's physical scale remains unresolved.

Native mapping was checked using a coordinate-colour calibration saved and reopened in LEDEasy. Calibration identified 1,503/923 visible virtual points. Native raster rounding shares cells for 10/14 points respectively: 1,493/909 distinct colour cells. Shared cells use the brighter observed sample. This disclosed quantization prevents a claim of pixel-perfect reproduction. Counts are software samples, not purchased fixtures or physical LED quantities.

The source files are sampled at 25 fps, but the application's preview speed and Output preview timing are separate. Native preview playback should not be described as an exact wall-clock copy of the video. Source decoding retained one initial 40 ms hold in the first clip; other sampled timestamps are within one 30 fps source-frame interval. Exact observed timestamps are retained in the frame-time audits. No controller-ready export or hardware test was performed.

## RGBW result

WRGB remains a selectable port option, and the Custom RGB pin dialog lists W channels. The inspected effect colour picker offers RGB values; no independently authored W data was established. This does **not** prove that the software can never support RGBW. It means independent W authoring/output did not pass this investigation. Your follow-up authorized proceeding with the visual option if this could not be resolved, so these deliverables use RGB visual values and make no four-channel output claim. See [RGBW-Test/Findings.md](RGBW-Test/Findings.md).

## Evidence and preservation

- Genuine native captures: [vertical Design](Verification/evidence/vertical-reopened-40s.png), [vertical mapping](Verification/evidence/vertical-reopened-mapping.png), [balcony Design](Verification/evidence/balcony-reopened-160s.png), [balcony mapped preview](Verification/evidence/balcony-reopened-output.png).
- [Native validation](evidence/native-validation.json): saved/reopened frame comparisons and observed restart checks; consult its actual results rather than assuming every frame was inspected.
- [Source and preservation checks](evidence/source-preservation-validation.json): all **201 earlier native YME files** retain their baseline hashes; global LEDEasy colour definitions remain unchanged. Recent-file preferences may change automatically during native saves.
- `reference-layouts.json` and the two `*-Pixel-Map.csv` files document image-traced paths and virtual ordering. These labels are the external editing schedule, not a claim that named native effect groups exist.
- `evidence/calibration-01-mapping.json` and `calibration-02-mapping.json` record observed native raster coordinates. `*-Calibrated.avi` files are supporting import media, not additional native projects.

Existing xLights/MADRIX projects and backups were not edited. No installation, firmware, physical controller changes or hardware connections were made. Preliminary trials remain under `RGBW-Test` and `evidence`; open the two YME files listed above for the delivered design.

Final sampled readback: all 1,493 distinct first-elevation cells matched at two native seeks, and all 909 second-elevation cells matched at six seeks. Native seek N corresponds to source frame N−1 in these comparisons. Both near-end restart checks passed. These are sampled screen-readback checks, not an exhaustive decode of proprietary YME output. The first probe's incorrect grid-boundary detection was corrected and its excluded results were retained separately.
