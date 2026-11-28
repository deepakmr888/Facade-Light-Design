# Single strip: mapping and editing

One1mstrip has8controllable sections of6physical LEDs:48physical LEDs total. The native software model is **8columns ×1row =8logical pixels**, not48independently controlled pixels. Native Sculpt Add >one-way(row), top-left,8×1created one logical section; reopened Sculpt shows8total, port1=8and ports2–4=0. Duplicate options are unchecked.

| Logical section, left to right | Physical LED group | Nominal strip span |
|---|---|---|
|1|1–6|0–12.5cm|
|2|7–12|12.5–25cm|
|3|13–18|25–37.5cm|
|4|19–24|37.5–50cm|
|5|25–30|50–62.5cm|
|6|31–36|62.5–75cm|
|7|37–42|75–87.5cm|
|8|43–48|87.5–100cm|

Physical grouping/spans are derived from the user's specification, not an electrical address export. Actual connector end and wiring direction remain unverified. Serpentine is unnecessary for one row. The ST4K template label and logical port1do not prove physical compatibility or output capacity.

The forward/reverse chase recordings must each cover all8positions with exactly one lit section. The breathing-glow recording checks that all8sections illuminate together at a common colour. Mapping coverage is checked once and inherited unchanged by all designs.

## Editing

Use Save As to a new project. These are native editable frame sequences, not verified live parameter objects.

- **Colours/brightness:** use a dimmer native Design E palette and regenerate the block, or Color Process to replace an exact RGB over an explicit frame range. Native gradual colours create the breathing envelope. Software RGB levels are not calibrated physical brightness or power settings.
- **Motion:** Design E >Normal supports the used moving left/right, Symmetry, gradual and Random modes. The comet uses an8-entry palette: white, three decreasing cyan levels, four black entries. The sparse twinkle uses native Random width1/height1, block count2, Steps4and Breath checked.
- **Speed:** the preview field was set to10for this small strip. Verify its visible setting and measure playback after changing it; it is not a verified controller FPS value. Speed changes may affect the application preview globally. No existing YME source was overwritten.
- **Duration/mixes:** Copy an explicit native frame range with Repeat Time of Every Frame unchecked, then Paste Insert >Original direction. Four dark native frames separate blocks in the mixes. Recalculate following ranges after replacing a block, and verify a complete automatic restart.
- **Geometry:** all designs reuse the8×1base. A future mapping change needs a separate copy and fresh coverage checks. No text is included.

## What you can test now

Open the YME in LEDEasy6.8.8, select Design, close the floating effect palette if it obscures the preview, press Home and Play. Watch the eight sections and automatic restart. The small strip is displayed at a native80-pixel-per-section preview scale; screenshots are direct captures, not independent renderings.

**These YME files are source projects for software preview, not memory-card controller programs.** Controller model, strip IC/protocol, RGB/RGBW, electrical requirements and physical port setup remain unverified. No controller output or hardware connection has been made. After preview approval and hardware confirmation, a separate native Output/export task can generate the supported programs.
