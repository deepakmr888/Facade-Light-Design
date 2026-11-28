# Phase1 — native mapping verification

PASS,28 October2026. The saved `Base-Mapping/Ascentech-40x4-Base.yme` was reopened in LEDEasy6.8.8. Sculpt shows W40/H4, total160, four virtual logical port sections40 each. Each row is a separate left-to-right40-pixel run; physical controller allocation is not established.

| Performed test | Result | Evidence |
|---|---|---|
| Native geometry created, saved and reopened | PASS |`Verification/evidence/mapping-final-reopened.png` |
| Exactly40columns,4rows,160logicalpixels | PASS |Native Sculpt and the160-cell diagnostic coverage |
| Four independent complete rows | PASS |`map-rows-frame-10/30/50/70.png`: exactly40 lit cells in the requested row only |
| All four rows simultaneously | PASS |`map-rows-frame-90.png`:160lit cells |
| Single moving pixel across all40 columns | PASS |274 actual live viewport screenshots; exactly one lit pixel in row1 in every sample; all40 column positions observed |
| Twenty8-pixel groups in correct row/strip order | PASS |20native seek samples at5,15,...195; each requested group alone has exactly8 lit cells |
| No missing/overlapping expected positions | PASS, software scope |20disjoint group masks cover160unique logical cells, each once; Sculpt counts/geometry agree |
| Saved diagnostic files reopen, play and loop | PASS |Uninterrupted recordings for all3 diagnostics; counters wrap without manual input |
| Actual controller,IC,power,RGBW or physical wiring | NOT TESTED |No controller output or physical connection |

The schedule `Documentation/Logical-Pixel-and-Strip-Schedule.csv` is derived from the observed native authoring geometry and the user's strip specification. It is not a decoded proprietary address table or hardware file. Each software pixel represents six physical LEDs controlled as one section:20strips x8sections=160logical pixels,20x48=960physical LEDs. Row spacing remains undefined.

Native recipe: New40x4; select logical port1; Sculpt Add dropdown > one-way(row); Ctrl-click row1's first grid point; in LineSizeFrm choose40x1, top-left, mirrors off; confirm. Repeat on logical ports2/3/4 at rows2/3/4. Module Set was inspected, but this native Add rectangle workflow is the verified method used in the final mapping. Serpentine is unnecessary for four separate left-to-right logical row sections. These virtual sections do not approve actual controller-port allocation.

Earlier placement trials produced0or1pixel and were not passed. The corrected map replaced only this task's trial source, with native-save backups retained. A first moving test filled a row rather than clearing behind the point; a black-padded native palette corrected it, then the corrected saved file was reopened and tested. Native direction changes reset suggested frame counts, so duration is set last and the resulting count is checked.

Detailed numerical results: `Verification/Phase-1-Gate.json`. Direct captures are in `Verification/evidence/`; the high-rate moving recording is a direct crop of the LEDEasy viewport, with full-window captures before/after and native counter timestamps. No independently rendered animation was imported.
