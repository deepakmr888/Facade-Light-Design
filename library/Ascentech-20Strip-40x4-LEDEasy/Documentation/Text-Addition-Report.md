# Added company-name trial — 28 October 2026

Requested exact wording: **Ascentech Lightening Solution**. This text had not been included in the original architectural effects. It was entered in LEDEasy 6.8.8's native Effect Text dialog and added to a separate source:

`Individual-Effects/21-Ascentech-Text-4Row-Experimental.yme`

| Actual test | Status | Result |
|---|---|---|
| Exact text entered in native tool | PASS | Settings screenshot records the exact wording, Arial, size4, W/H100%, space0, normal, direction left |
| Native save and reopen | PASS | Corrected108-frame source unloaded, then reopened from disk without an observed load error |
| Existing40x4 mapping retained | PASS | Reopened Sculpt screenshot; Design W40/H4 |
| Design playback and automatic restart | PASS |13-second uninterrupted recording; counter wraps at4.627s and9.638s, approximately5.01s between recorded restarts |
| Readable complete company name | FAIL | Four-row raster is severely compressed/clipped and the lettering is not reliably readable |
| Inclusion in mixed shows | NOT TESTED | Experimental text has not been inserted into any mixed show |
| Physical readability or controller output | NOT TESTED | Software-only trial |

Direct LEDEasy evidence: `Verification/evidence/text-ascentech-settings-4row.png`, `text-ascentech-4row-corrected-sculpt.png`, `text-ascentech-4row-corrected-frame-10.png` through the other sampled positions, and `text-ascentech-4row-corrected-live/` with native counter timestamps. These are actual application screenshots, not separately rendered text previews.39distinct live viewport patterns were captured. Timing has screenshot-sampling uncertainty and is not a precise FPS claim.

An earlier trial had220leading blank frames before the native108-frame text block. Those leading frames were removed, the corrected file saved and reopened, and playback tested again. The first trial's backup and captures are retained; the corrected evidence is identified explicitly.

Recommended fix: test a separate taller software-only matrix for a readable name banner, while retaining this40x4 installation for architectural colour effects. A taller software matrix does not prove the proposed20-strip physical layout can display that banner. No taller mapping has been created or existing mapping modified for this request. The user has been asked whether to retain the experimental four-row trial or create a separate taller text layout.

Native YME frames are editable; persistent live text objects are not verified. To change the wording/font later, regenerate the text block using the native Effect Text tool. Do not regard the trial as a passed readable text design.

The larger architectural library remains in progress: Phases1–3 passed; the extended library and three premium shows are not yet complete. The latest rainbow-template experiment failed its palette-count assertion (193rather than49); no failed trial has been marked passed. Existing Deepak projects remain separate.
