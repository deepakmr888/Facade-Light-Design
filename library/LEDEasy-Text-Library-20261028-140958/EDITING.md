# Editing the library in LEDEasy 6.8.8

Use the six files in `programs/`. Save a new version before editing. The original `Deepak-Fixed.yme` and `Deepak-Scroll.yme` are outside this library and remain unchanged.

## Text and font

The YME programs contain native editable frames. A retained live text object has **not** been verified. To change the name/font, regenerate lettering through **Design → Effect Text**; do not expect editing a JSON file to change a saved YME.

The fitted library template uses `Deepak's AI Workshop`, Arial9, normal, W/H75%, spacing0, red source lettering, Step1, position0. The original scrolling program uses its existing Arial9/W/H100% pass. All reuse the original96×16 mapping.

For new fitted lettering:

1. Open `00-Final-Template.yme` and Save File under a new name. Leave Sculpt unchanged.
2. In Design, delete the working copy's existing **frames**, using explicit start/end values and leaving Space Frame Numbers unchecked.
3. Open Effect Text, enter the complete name and font settings, and check the last letter and apostrophe before pressing Add. Generate on an empty timeline to avoid combining old/new lettering.
4. Find a frame containing the entire name with margins. Adjust font size or W/H if necessary; keep96×16 unchanged.
5. In native Frame Copy, explicitly set start=end to that fitted frame, enable Repeat Time of Every Frame and set the desired hold length. Remove the entry/exit source frames with Frame Delete, retaining the repeated block. The dialogs reuse settings, so check all ranges and checkboxes.
6. Save, reopen and inspect Design playback. Confirm the whole name and punctuation, including the final `p` descender.

The typewriter uses character boundaries specific to this text/font. Changing the name/font requires recalibrating those reveal boundaries; it is not an automatic generic typing engine.

## Colours, speed and brightness

**Colours:** LEDEasy logo menu → Color Process → Color Process tab supports exact colour replacement over a frame range. Subarea limits processing to selected portions of the text. Replacement preserves the existing glyph shape and black background. Choose the actual current source colour when recolouring a finished program.

**Speed:** The bottom Design speed control is25 in these projects. Lower values give slower preview playback. Nominal duration is frame count divided by speed; measured display pacing and controller timing are not established by that calculation.

**Brightness:** Fade and pulse were authored with explicit RGB levels in native frame ranges. Start from the red fitted template when rebuilding their envelopes. A separate Color Brightness tab also exists, but its complete editing/save behaviour was not part of the library validation. RGB levels describe software values, not measured physical brightness.

**Reusability:** `build_library.py` records the tested native authoring schedules and uses only Windows UI operations to drive LEDEasy. It does not generate images or parse/write YME structures. These automation helpers contain session-specific process/window handles; do not rerun them after restarting applications without reviewing those handles. The saved YME designs themselves can be opened normally.

No controller export, chip selection or hardware change is needed to edit or preview these programs. The default virtual ST4K label is not proof of hardware compatibility.
