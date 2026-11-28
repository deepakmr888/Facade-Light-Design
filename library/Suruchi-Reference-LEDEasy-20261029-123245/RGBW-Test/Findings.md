# Independent white-channel investigation

29 October 2026. Result: **not verified; authorized visual fallback used**.

Opened the existing WRGB practice source without saving over it. Sculpt showed 256 virtual pixels and a WRGB port label. The RRGW submenu displayed WRGB as selected. Thus the port setting exists and persists; it is not independent W authoring evidence.

Inspected Custom RGB / chip-pin settings. The channel choices include R1/G1/B1/W1/Y1 and corresponding entries for further pixels. The dialog was cancelled without saving global definitions. W pin routing is available in the interface; the relationship between that route and authored white data remains unverified.

Inspected the native Design palette and colour picker while the WRGB source was loaded. The picker has Red, Green and Blue numerical fields, plus hue/saturation/luminance; no independent white field was found in that authoring path. Port brightness is a single 0–100 value. No independent-W test data or independently decodable four-channel output was obtained.

The proprietary YME container was inspected read-only at its signature; no invented file structures or claims of decoded channel data were used. Help extraction produced no usable extracted pages, so no manual procedure is asserted from that attempt. No SD/hardware export or physical test was performed.

Genuine UI evidence is under `../Verification/evidence/`: `rgbw-sculpt.png`, `wrgb-options.png`, `custom-rgb.png`, `rgb-only-picker.png` and `port-brightness.png`. The global LEDEasy.col hash matches the pre-task baseline.

This is a bounded failed verification, **not proof of absent RGBW capability**. The user explicitly authorized the visual fallback after such a result. New coordinate/visual diagnostics in this directory are RGB mapping tests and must not be labelled successful W tests.

## Native import corrections learned

The first DXF lead for section 2 touched the preceding section's route, merging all points onto one port. Moving each lead above the global drawing extent resolved this in the native application: 983 + 520 points, both below 1,024.

Repeated media imports do not automatically provide a clean timeline at the first frame. Exploratory mixed timelines were retained as diagnostics; final imports started with a cleared task-created timeline. Final native frame indices are 0–2174 and 0–2173. The calibration uses observed native RGB colours to identify raster rounding per point; a simple constant source-image offset was insufficient. These corrections supersede the earlier incomplete transfer trial only for the newly delivered files, not its historical validation claims.
