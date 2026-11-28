# Editing the advanced LEDEasy tests

Use LEDEasy 6.8.8 and Save As to a new filename before changes. Leave Sculpt and hardware settings unchanged.

## Automatic switching

The working show is a **single Scene1 containing a continuous native frame timeline**. Different frame blocks contain the different animations. Play advances across those blocks and wraps at the end. No Windows script switches project files during playback.

Use native **Copy** with explicit start/end and **Repeat time of every frame unchecked** to copy an existing block. Open the destination, choose **Paste > Insert > Original direction**, enter the insertion frame and confirm. Cover replaces destination frames rather than appending a phase. Dialog values persist: check every range, repeat count and mode.

The checked **Repeat time of every frame** operation inserts repeated frames directly into the current timeline. It is not interchangeable with ordinary Copy followed by Paste. For a longer static hold, open a static-only experimental copy first and repeat a fitted frame; this prevents accidentally repeating a frame from another phase.

Durations depend on both frame count and Design speed. At speed25 the TEST-01 block counts are100 static,220 scrolling,100 multicolour,100 typewriter,100 pulse =620 frames, nominal24.8s (approximately25s). Recorded application playback is slower than the nominal calculation; consult the measured evidence. To change a phase duration, insert/delete frames within its block and recheck all following boundaries and the wrap. Avoid trimming the beginning/end of a scroll pass if it would omit letters.

## Foreground/background compositing

These experiments use **native frame-based colour selection**, not retained independent layer objects. The source text's pixels already exist in the native timeline. Logo menu > Color Process > Color Process tab replaces **exact black (0,0,0)** with dark RGB values over explicit frame ranges. Subarea limits each operation to a rectangular band or small star position. Only matching black pixels change; the brighter text pixels stay intact. This also works with scrolling or revealing text, because each source frame already contains that frame's foreground shape.

Ocean uses four24-column vertical bands and eight temporal positions over100 frames. The palette is (0,2,10), (0,4,18), (0,8,27), (0,16,37), (0,28,45), (0,20,40), (0,10,29), (0,4,18). Each temporal position lasts12 or13 frames. The band colours advance around that palette. The result is a stepped moving-band wave approximation. Gradient uses the same frame structure with dark blue/purple/cyan values, not a continuously evaluated gradient shader. Stars use a very dark (0,2,9) fill and four changing small star positions per25-frame phase. These are manual frame treatments authored through native controls, not externally rendered animations or a verified live particle layer.

## Colours and separate brightness

**Text colour:** disable Subarea, select the actual current bright text colour as the Color Process source, enter a new bright RGB target and choose the full desired frame range. The foreground-edit diagnostic changes cyan(0,235,255) to(220,245,255), preserving background values. White is a separate source colour if you want to change it too.

**Background palette:** choose each dark background RGB as a source and recolour it over all relevant frames. Ocean-to-Gradient was performed this way without regenerating the text. This edits baked frame colours; it does not swap a live background preset.

**Background brightness:** replace each background palette colour with a lower RGB value, keeping foreground source colours out of those replacements. The dim diagnostic halves the Ocean RGB levels while preserving text values. This is separate software colour-value editing, not an independently verified layer opacity or physical luminance control.

**Text brightness:** similarly replace only the bright foreground RGBs. A pulse contains many distinct foreground levels, so editing its envelope requires processing those levels/ranges. Avoid making a foreground colour equal to a background source colour, or later exact-colour operations will no longer distinguish them.

Always reset Subarea between different selections. Reopen the saved result and inspect both a bright and dark phase. Native Color Brightness also exists, but its selective-layer behaviour was not used as proof here.

## Text and font

The sources are editable native frames. A retained live text/font object has not been demonstrated. To change the name or font, regenerate lettering with **Design > Effect Text** in a new copy, then reapply the selected frame treatment and background colour operations.

The fitted static lettering is `Deepak's AI Workshop`, Arial9 normal, W/H75%, spacing0. The existing scroll uses its original Arial9/W/H100% pass. Check the apostrophe, final p, full scrolling passage and vertical margins after regeneration. Typewriter reveal boundaries are specific to the existing font/text and must be recalibrated for a different name. Do not assume a finished combined show has a one-click text parameter that updates every phase automatically.

## Limits and safety

Do not use Output, export an IC/controller file, or change controller/network settings for these edits. The inherited ST4K label is a virtual application label, not compatibility evidence. The mapping remains96x16,1536 pixels with two768-pixel logical sections. Helpers in this folder automate native controls only and contain session-specific window handles; do not rerun after restarting the application without checking them. They do not generate YME structures or render animation images.

Set Design speed to25 when reproducing the recorded tests. Independent persistence of that preview-speed control in each YME was not tested; the file alone is not a certified wall-clock timing specification.

