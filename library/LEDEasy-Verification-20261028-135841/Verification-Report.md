# Existing LEDEasy files ? application verification

Verified on 28 October 2026 (Asia/Calcutta). This is a fresh verification of the existing files, not a recreation. Both were opened through LEDEasy's logo menu ? Open using their full existing paths. The application's About dialog shows **LEDEasy 6.8.8 (2020/08/08)**. The verification used process7024, advanced-edition window68762. Other open instances were not closed or saved.

| Test | Deepak-Fixed.yme | Deepak-Scroll.yme |
|---|---|---|
| Open existing file in LEDEasy6.8.8; no load error observed | PASS | PASS |
| Sculpt W96 ? H16; total1536; ports1/2 each768, ports3/4 empty | PASS | PASS |
| Visual mapping: separate top/bottom eight-row serpentine sections | PASS | PASS |
| Open Design and run native Play | PASS | PASS |
| Complete text readable, including apostrophe and final p | PASS | PASS |
| Fixed text remains stationary | PASS | NOT TESTED |
| Right-to-left movement | NOT TESTED | PASS |
| No unintended vertical clipping, missing letters or visibly displaced pixels in inspected positions | PASS | PASS |
| Real-time smoothness / display frame pacing | NOT TESTED | NOT TESTED |
| Exhaustive saved per-pixel address audit / hardware mapping | NOT TESTED | NOT TESTED |
| Capture screenshots directly from LEDEasy | PASS | PASS |
| Existing source unchanged, SHA256 before/after | PASS | PASS |

NOT TESTED in the two mode-specific rows means the behaviour does not apply to that file. No project-content FAIL was found in the performed tests. PASS applies to the stated scope, not hardware compatibility or an exhaustive native-container audit.

## Exact tests and observations

**Fixed:** Selected the existing `LEDEasy-Name-Prototype-20261028/Deepak-Fixed.yme` in the native Open dialog. Sculpt loaded without an error dialog and showed96?16,1536 pixels,768+768. Design showed100 frames and playback speed25. The starting viewport was displaced/zoomed and a floating effect-controls panel obscured part of it; Home reset the view, and the panel was closed without confirming an effect. These were view-only actions, not edits or saves. Played the clear Design view for over five seconds, across its nominal four-second loop; captured three playing screenshots. All three96?16 sampled screen patterns were identical, nonblack,254 lit pixels. Lettering bounds were columns4?89 and rows4?14 (one-based), leaving margins. The complete name is visibly readable.

**Scroll:** Selected the existing `LEDEasy-Name-Prototype-20261028/Deepak-Scroll.yme` in the native Open dialog. Sculpt loaded without an error dialog and showed the same96?16 mapping and1536/768+768 counts. Design showed220 frames and speed25. Ran native Design playback while capturing80 unmodified full-window screenshots over18.78 seconds, about two nominal cycles. Captured and inspected additional native seek positions25,50,75,95,96,97,120,145,170,195,218. Adjacent95?96 and96?97 samples shift exactly one column LEFT with zero retained-cell mismatches; larger25-frame shifts25?50,50?75,120?145,145?170,170?195 also match exactly. Early/middle samples reveal `Deepak's`, later samples reveal `AI Workshop`. The name is longer than the matrix width, so partial words at the left/right entry and exit are expected scrolling behaviour. No unintended top/bottom clipping or missing letter was seen in these inspected positions. Screen-cell results are in pixel-check-results.json.

**Smoothness limit:** Actual playback was run, but the screenshot capture rate is much lower than25fps. Screenshots and seek comparisons establish direction and regular spatial steps; they do not establish human-perceived smoothness or absence of presentation stutter. That test is NOT TESTED. To complete it, observe the live view continuously or record it at sufficient frame rate and assess pacing. No speed or effect change was implemented.

**Mapping limit:** Native Sculpt counts and visible geometry were checked independently for each open file. No proprietary address table was decoded or downstream channel/hardware test performed. The earlier derived review CSV was not treated as fresh native per-pixel assignment proof.

## Direct application screenshots

- [LEDEasy About/version](evidence/version.png)
- Fixed: [existing path in Open](evidence/fixed-open-path.png), [Sculpt](evidence/fixed-sculpt.png), [playing A](evidence/fixed-clean-play-1.png), [playing B](evidence/fixed-clean-play-2.png), [playing C](evidence/fixed-clean-play-3.png).
- Scroll: [existing path in Open](evidence/scroll-open-path.png), [Sculpt](evidence/scroll-sculpt.png), [native live capture sample](evidence/scroll-live/025.png), [name/apostrophe at95](evidence/scroll-seek-95.png), [later text at145](evidence/scroll-seek-145.png). All80 live screenshots and their timestamps remain in evidence/scroll-live/.

Every PNG in this verification folder is a direct screen capture of LEDEasy. No independently drawn animation, synthesized lettering or generated preview image was used. JSON contains numerical screen-image analysis only. Earlier `Observed-Scroll-Text.png`, `Observed-Fixed-Text.png` and `observed-text-strip.svg` in the original prototype folder are derived visualizations assembled from prior sampled cells; they are **not application screenshots** and were not used as fresh playback evidence here. Earlier genuine application screenshots were also not substituted for the fresh captures.

## Preservation

Both source files match their before-test hashes exactly:

- Fixed: `C09C61D220604556767D2CFB79A9ECA7C3B302E820E0D14FE6C8D64CA0EC58C0`
- Scroll: `DFA5D1572AD738DB747C1FD3586FA45F32EFCEE5B9F151C6E156D231D5A17B09`

AGENTS.md, PROJECT_CONTEXT.md, TASKS.md and LEDEasy.ini also match their pre-test hashes. Existing documentation was deliberately not updated because this request prohibits modifying existing files. Evidence/report/helper files were created only as new files. No project was recreated, no Save/effect-confirm command was issued, and no controller output was generated. Output-tab playback and physical hardware compatibility were not retested in this verification.
