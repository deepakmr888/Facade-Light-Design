# Nine designs for your existing LED board

Created **2 November 2026 in LEDEasy 6.8.8**, confirmed in its About dialog. Eight colour effects and one scrolling-text example, all native editable YME files.

[Preview all nine](Preview-Contact-Sheet.svg) · [Editing guide](Editing-Guide.md) · [Numbered wiring map](Wiring-Map.svg)

**Software layout: 12 columns × 10 rows, 120 logical nodes, top-right start, horizontal return/serpentine.** Native Sculpt displays120points on one virtual port. This matches the supplied arrows and stated count; physical grouping/count and controller terminal remain provisional. Each source preserves this same map.

| Editable design | Appearance | Design / mapping evidence | Reopen / loop |
|---|---|---|---|
|[01. White columns moving right](programs/01-White-Columns-Right.yme)|One white column moves right across all ten rows.|[Design](evidence/01-White-Columns-Right-design.png) / [Sculpt](evidence/01-White-Columns-Right-sculpt.png) / [Output still](evidence/01-White-Columns-Right-output.png)|Passed / observed|
|[02. Cyan columns moving left](programs/02-Cyan-Columns-Left.yme)|One cyan column moves left across all ten rows.|[Design](evidence/02-Cyan-Columns-Left-design.png) / [Sculpt](evidence/02-Cyan-Columns-Left-sculpt.png) / [Output still](evidence/02-Cyan-Columns-Left-output.png)|Passed / observed|
|[03. Blue/cyan falling rows](programs/03-Blue-Waterfall-Down.yme)|Two blue/cyan rows travel downward.|[Design](evidence/03-Blue-Waterfall-Down-design.png) / [Sculpt](evidence/03-Blue-Waterfall-Down-sculpt.png) / [Output still](evidence/03-Blue-Waterfall-Down-output.png)|Passed / observed|
|[04. Gold rows moving up](programs/04-Gold-Rows-Up.yme)|A yellow/gold row travels upward; this uses the native yellow palette.|[Design](evidence/04-Gold-Rows-Up-design.png) / [Sculpt](evidence/04-Gold-Rows-Up-sculpt.png) / [Output still](evidence/04-Gold-Rows-Up-output.png)|Passed / observed|
|[05. Diagonal rainbow](programs/05-Diagonal-Rainbow.yme)|A moving diagonal spectrum across the whole image.|[Design](evidence/05-Diagonal-Rainbow-design.png) / [Sculpt](evidence/05-Diagonal-Rainbow-sculpt.png) / [Output still](evidence/05-Diagonal-Rainbow-output.png)|Passed / observed|
|[06. Cyan comet and fading tail](programs/06-Cyan-Comet.yme)|White head followed by three dimmer cyan columns.|[Design](evidence/06-Cyan-Comet-design.png) / [Sculpt](evidence/06-Cyan-Comet-sculpt.png) / [Output still](evidence/06-Cyan-Comet-output.png)|Passed / observed|
|[07. Symmetric colour waves](programs/07-Symmetric-Waves.yme)|Native mirrored cyan/blue wave pattern; a coarse approximation, not a sine wave.|[Design](evidence/07-Symmetric-Waves-design.png) / [Sculpt](evidence/07-Symmetric-Waves-sculpt.png) / [Output still](evidence/07-Symmetric-Waves-output.png)|Passed / observed|
|[08. Gentle white breathing](programs/08-Gentle-Breathing.yme)|Uniform white/gray brightness envelope across all120cells.|[Design](evidence/08-Gentle-Breathing-design.png) / [Sculpt](evidence/08-Gentle-Breathing-sculpt.png) / [Output still](evidence/08-Gentle-Breathing-output.png)|Passed / observed|
|[09. HELLO scrolling left, native Arial7](programs/09-HELLO-Scroll-Left.yme)|Red HELLO scrolls left; only part of the word fits at once.|[Design](evidence/09-HELLO-Scroll-Left-design.png) / [Sculpt](evidence/09-HELLO-Scroll-Left-sculpt.png) / [Output still](evidence/09-HELLO-Scroll-Left-output.png)|Passed / observed|

## What was checked

- Every YME was saved, unloaded by opening the separate mapping source, reopened from disk, and played in native Design through an automatic restart. Four accepted frame positions per file were sampled from the actual screen; patterns change. Native Sculpt and mapped Output stills were captured for each source.
- Rightward/leftward column samples exactly match their expected logical positions and cover all ten rows; waterfall and rising-row samples occupy complete rows. Breathing samples are uniform across all120cells.
- Colour files contain96native frames. At saved preview speed10, the first restart was observed approximately10.4seconds after starting near the first frame. The text has42frames and its first restart was observed at about4.5seconds. These are observed software preview timings, not exact FPS or physical controller timing.
- Native `HELLO`: Arial7, normal, W/H100%, space0, red, left, position0, Step1, Repeat1. Seven overlapping screen windows at frames1/7/13/19/25/31/37 agree exactly with a six-column leftward shift every six frames. The reconstructed full word is readable as HELLO; lit rows are1–7 zero-based, leaving top and bottom margins. [Observed complete text](evidence/Observed-HELLO-Text.svg) · [Recipe screenshot](evidence/text-recipe.png).
- Actual mapped **Output animation** was additionally played for the text: [sample A](evidence/text-output-playing-A.png) and [sample B](evidence/text-output-playing-B.png) show different letters/frame numbers. Other Output evidence is still-frame inspection, not a full animation audit.
-223prior protected files, including earlier native sources, AGENTS and xLights files in the fresh manifest, remain hash-identical. PROJECT_CONTEXT/TASKS are separately backed up and appended. Global LEDEasy.col is unchanged; LEDEasy.ini recent-file preferences may update during native saves. No prior project was replaced.

## How to use these now

Open a YME from `programs` in LEDEasy, select Design and press the bottom Play button. Use the separate files to compare appearances. The mapping-only base is also included. LEDEasy is left playing the new text example.

The diagrams use square logical cells. Your physical multi-LED sections can be much wider than the row spacing, so text may appear stretched on the actual board. This software preview does not establish physical readability.

## Limits and next stage

These are **design sources for preview/editing**, not verified T-8000ACC SD programs. One virtual port1 holds the chain; the actual photographed controller port and compatible exporter will be reconciled later. No hardware connection, controller setting, SD/card access, export, firmware change or dependency installation occurred. Colour order, timing, grouping and electrical suitability remain untested physically.

The eight colour effects were trimmed from120 to96frames. Some pattern periods do not divide96, so automatic restart can change phase; seamless loops are not claimed. Text has a deliberate blank entry/exit. Saved YME contains editable frames; persistent live effect/text objects are not assumed. Regenerate wording/font changes with Effect Text and check margins again.

When existing card programs are supplied, compare their file format, exporter/controller profile, pixel count, port allocation, colour order and observed animation against these editable sources. The supplied programs may be compiled frame data rather than editable authoring projects; their original creative settings may need reconstruction.

Evidence: [validation summary](evidence/final-validation.json), per-file validation JSON/screenshots, [text translation audit](evidence/text-translation-check.json), native-actions.jsonl and session-specific helpers in automation/. Startup no-Flash notice was dismissed without installing anything. Early exploratory screenshots and the initial pre-trim first-effect backup are retained; the final files listed above are the delivery set.
