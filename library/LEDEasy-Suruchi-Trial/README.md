# Suruchi transfer trial in LEDEasy

Prepared and tested on 2026-10-27. This is an incomplete application transfer experiment, not a validated replacement for the MADRIX project.

## Open these files

- `Suruchi-Staggered-Cascade.yme`: four-second staggered cascade, 432 practice pixels; source has 100 frames at 25 fps and LEDEasy displays last index 99.
- `Suruchi-Design-B-32s.yme`: full Design B, 1,969 practice pixels; 800 source frames at 25 fps and LEDEasy displays last index 799. Reopened and verified: 146 x 161 grid, port 1 = 992 samples, port 2 = 977, ports 3/4 empty. This project is left open.

Use the LEDEasy logo menu > Open. Ctrl+O did not reliably open the dialog in these sessions.

## What was transferred

Actual previously recorded MADRIX sample values drive the video atlases. The short test uses the approved nine vertical sections. The full test uses Design B's 31 selected concept zones, including positions already labelled CONCEPT ONLY in the original package. No new facade positions were invented or approved.

The full sequence contains the original reveal, horizontal flow, staggered cascade, travelling colour, coordinated sweep and white finale. Timing holds the latest complete recorded snapshot at each 25 fps output frame, with no temporal interpolation. The full clip excludes the pre-cycle duplicate finale just as the delivered Suruchi renderer does; the first retained observation at 416 ms is held backwards to time zero. This is less smooth than the interpolated presentation MP4.

The video is an effects-only **pixel atlas**, not a full-building video. It uses the original MADRIX matrix coordinates, with a one-cell top/left margin needed by LEDEasy's DXF import. See the CSVs for the relationship to original facade image coordinates. Virtual routing is sorted by column to prevent DXF lines from crossing other sample centres. This changes only this trial's virtual ordering; original source identities/coordinates/files are preserved.

## Verified and incomplete

Verified: AVI source decoding and moving cascade in LEDEasy's Video Import preview; 432-sample DXF import; full 1,969-sample DXF import with valid 992/977 port totals; full native save/reopen with mapping and timeline count retained. Independently parsed and checked every frame of both uncompressed AVI files (900 total), including frame checksums, unique mapped cells and black inactive cells.

**Stored mapped playback is not verified.** Output remains black at both early and bright late source positions. Source video and capture previews show motion, but this is not proof that the saved project's Output renderer works. Reopened Design can also remain black. A diagnostic VID export uses the same YMEZ container signature and did not provide independently interpretable channel bytes. Do not treat native frame counts alone as proof of successful playback.

**Independent W is not retained.** To use supported video import, RGBW was converted to RGB using `min(255, round(RGB + W * [240,250,255]/255))`. The trial uses RGB media, not independently authored W or verified four-channel output. Selecting WRGB afterwards would not prove independent W control.

No physical hardware was connected, no SD hardware export was performed, and no dependencies were installed. Existing lighting projects were not edited. Prior LEDEasy YME hashes match the baseline manifest.

## Files and evidence

Use only `*-Import.dxf` when repeating DXF imports. They use LEDEasy-shipped DXF sections, fixed-width group-code fields, lead-in lines and controller/port MTEXT labels verified in the installed application. Other DXFs are diagnostic earlier attempts, not the final import recipe. Importing DXF replaces the current virtual mapping; use a separate trial project.

The matching `.avi` files are uncompressed 24-bit RGB at 25 fps, exactly 50 x 161 (cascade) and 146 x 161 (full). Use equal source/grid dimensions and normal scaling; no resampling is needed. Use Cover mode when replacing an existing trial timeline to avoid appending duplicate frames.

`evidence/full-reopened-mapping.png` and `full-reopened-timeline.png` document save/reopen. `video-live.png` and `capture-live.png` show actual source/capture motion in the app. `output-drag.png` records the unresolved black Output result at frame 781. File and source checks are in `evidence/`.

`scripts/prepare.py`, `compatible-dxf.py` and `validate.py` reproduce and inspect the prepared media. Original MADRIX captures and design files remain authoritative. The project-local MADRIX skill and targeted mapping reference entries 30/31 were consulted as navigation only; no new MADRIX procedures or tutorial transcripts are claimed.
