# Deepak's AI Workshop — LEDEasy prototype

Software-only prototype, 28 October 2026. Authored and saved by **LEDEasy 6.8.8** exclusively. The About dialog confirms that version; Windows executable metadata uses a different number.

## Open and preview

- [Deepak-Scroll.yme](Deepak-Scroll.yme): right-to-left red name, Arial 9, normal, W/H 100%, spacing 0, Step 1, Repeat Count 1, playback speed 25. Native timeline label: 220 frames, approximately 8.8 seconds.
- [Deepak-Fixed.yme](Deepak-Fixed.yme): the complete name on one line, Arial 9, W/H 70%, red. Native frame-copy repetition holds the fitted text for 100 frames, approximately four seconds, repeating steadily.

Both files contain the **same 96-column × 16-row matrix**. They are separate editable versions for the two display modes, not two physical matrices. Open through the LEDEasy logo menu → Open, choose Design, and press its bottom Play button. Output → Play previews the mapped points. Both saved sources were reopened and previewed in Design and Output.

If the view is initially blank, allow time for repainting and select a middle frame or press Play. Reopening centered this prototype's mapping and resolved the initial black Output view. Initial black screenshots in evidence are investigation history, not the final result. A scrolling frame intentionally shows only the part of the text currently crossing the matrix.

## Mapping

Sculpt's native **Module Set** supports the required split. Each module is 96 wide × 8 high, zero H/V spacing, top-left start, **return(row)** serpentine. The first was placed at column 1/row 1 on logical port 1; the second at column 1/row 9 on logical port 2. Each section begins left-to-right; alternate rows reverse. Port 3/4 are empty. The virtual port limit remains 1024.

| Section | Rows, numbered from top | Pixels | Local order |
|---|---:|---:|---|
| Logical port 1 | 1–8 | 768 | 1–768 |
| Logical port 2 | 9–16 | 768 | 1–768 |

Reopened Sculpt shows W96/H16, total1536 and 768+768, with distinct top/bottom serpentine rectangles covering all rows. Duplicate-circle/line options were unchecked. The [review CSV](Logical-Mapping-Review.csv), derived from these module settings, independently covers all1536 cells exactly once with no missing or duplicate cells. It is a **review table, not a native export or controller configuration**. Proprietary mapping bytes were not reverse-engineered.

The application labels its default virtual tree ST4K. That label establishes no actual ST4K compatibility, physical port capacity, chip type or wiring approval.

## Screenshots

- [Sculpt mapping](evidence/Sculpt-Mapping-Final.png)
- [Fixed Design preview](evidence/Design-Fixed-Final.png)
- [Scrolling Design preview](evidence/Design-Scroll-Reopened-96.png), [later position](evidence/Design-Scroll-Reopened-126.png)
- [Fixed Output playback](evidence/Output-Fixed-Reopened.png), [scrolling Output playback](evidence/Output-Scroll-Reopened.png)
- [Version dialog](evidence/LEDEasy-Version.png)
- [Entire observed scrolling text](evidence/Observed-Scroll-Text.png): assembled from the actual preview's rightmost pixel column as it advances, for checking spelling. This evidence strip is not an additional effect or exported show.

## Change it later

Save a new version first. In Design → **Effect Text**, enter the new text, choose Font, Size, Form, W/H and Space, then use Color to choose a colour. [Text-Recipe.json](Text-Recipe.json) records the current settings. Use direction **left** for right-to-left movement; Position moves the text vertically. Keep the apostrophe in `Deepak's` and leave room for the `p` descenders.

The bottom Design **speed** control changes playback rate: lower is slower. Step controls displacement per generated frame; retain 1 for smooth one-pixel steps. Repeat Count creates more passes. A font or text-length change can change the generated duration; preview the full cycle again.

These YME sources contain native editable frames. Live text-object retention is not assumed: changing text/font normally means regenerating it with Effect Text, using Cover for replacement or a new scene/version to avoid accidentally appending effects.

For the fixed mode, use W/H70% as the starting point. Generate the text, find a frame containing the entire name, then use native Frame Copy/repetition and trim the entry/exit animation with Frame Delete. This prototype retains100 identical fitted frames. The observed fixed lettering occupies columns4–89 and rows4–14 (one-based), leaving margins on every side. Longer text needs a smaller font, more compression or a revised layout; do not accept clipped letters.

## Validation and limits

219 accepted native scroll seek positions were sampled: every adjacent pair shifts exactly one column left, and lit rows remain3–13 zero-based, preserving top/bottom margins. The complete observed strip reads the exact name. Attempts to seek219/220 were rejected by the numeric field (219 became21); these raw captures are retained and excluded explicitly. The final accepted seek is at the tail exit; playback loops through the blank entry. This is screen-based validation, not decoding every stored frame.

99 accepted fixed positions0–98 have one identical nonblack pattern; reopened playback was also checked across the loop. Both Output previews show actual mapped text. [Full validation record](evidence/final-validation.json).

Nine prior LEDEasy project/backup files match their previously recorded hashes. The scrolling source also matches its verified backup made before fixed-effect work. Existing xLights/MADRIX projects were not opened or edited. LEDEasy automatically updated its existing INI recent-file preference when saving; global preferences are therefore not claimed byte-identical. Project tracking documents were updated as required.

No additional dependencies, physical hardware connection, SD/controller export, firmware work or controller-ready files. Native YME files were saved through LEDEasy; no undocumented project formats were invented. Physical dimensions, pixel pitch, viewing-distance readability and hardware compatibility remain unverified.
