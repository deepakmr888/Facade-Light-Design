from pathlib import Path
import json
r=Path(__file__).parent
data=json.loads((r/'Verification-Data.json').read_text())
experiments=[
 ('01','TEST-01-Automatic-Mixed-Show.yme','test01-final',620,'PASS','Five native frame blocks advance and loop in one file.'),
 ('02A','TEST-02A-Text-With-Ocean-Background.yme','ocean',100,'PARTIAL','Readable text over an eight-step moving dark-blue/cyan band wave; fluid wave motion is not implemented.'),
 ('02B','TEST-02B-Text-With-Sparkle-Background.yme','sparkle',100,'PASS','Dark-blue background with four small changing star patches, authored as frames.'),
 ('02C','TEST-02C-Text-With-Gradient-Background.yme','gradient',100,'PARTIAL','Moving dark blue/purple/cyan colour bands; no continuously interpolated gradient.'),
 ('02D','TEST-02D-Scrolling-Text-With-Ocean-Background.yme','scroll-background',220,'PASS','Existing right-to-left text motion and animated background run together.'),
 ('03','TEST-03-Premium-Combined-Show.yme','premium',620,'PASS','Five phases, with backgrounds, advance and loop automatically. Uses the frame approximations above.')]
report='''# LEDEasy 6.8.8 capability tests

Verified28 October2026. **Both core capabilities work using editable native frame sequences:** automatic multi-effect playback in one YME, and animated non-text pixels while the name stays readable. Independent live layers or retained text objects have not been established. [Current About dialog](evidence-rgb/version-current.png).

## Results and native files

PARTIAL below describes the simplified Ocean/Gradient appearance, not a load or playback failure. Their reopened playback, mapping, text and loop checks were performed successfully.

| Test / editable file | Result | Actual implementation |
|---|---|---|
'''
for code,file,prefix,total,status,note in experiments:report+=f'| [{code}: {file}]({file}) | {status} | {note} |\n'
report+='''
## Mandatory application verification

Every final file was authored through native UI controls, saved, closed by opening another project, then reopened from disk. No loading error was observed. Each was played through its full timeline, including a wrap, without selecting another project or pressing Play again during the recorded run.

| Test | UI author/save | Reopen | Sculpt | Full Design play | Background changes | Text/clipping samples | Automatic changes | Loop |
|---|---|---|---|---|---|---|---|---|
'''
for code,file,prefix,total,status,note in experiments:
 bg='NOT TESTED*' if code=='01' else 'PASS'
 report+=f'| {code} | PASS | PASS | PASS | PASS | {bg} | PASS | PASS | PASS |\n'
report+='''
*Test01 intentionally has a black background; animated background is not applicable to that test.

All Sculpt checks show the reused96x16 matrix,1536 pixels, port1 top8 rows768 and port2 bottom8 rows768; ports3/4 empty. The same two serpentine rectangles were inspected. No matrix was rebuilt or hardware setting changed. This is a native count/geometry check, not a newly decoded exhaustive per-address audit.

The complete fitted name includes the apostrophe and final p. Fixed text keeps its261-pixel glyph mask. Scrolling intentionally shows partial words during entry/exit; the full passage was played. Typewriter's unrevealed letters and blank introduction are intentional. No unintended clipping or missing letters was seen in the inspected samples. Smooth frame presentation at25fps is NOT TESTED.

## Automatic sequencing

Both shows contain620 native frames in **one Scene1**, arranged as100 static,220 scrolling,100 multicolour,100 typewriter,100 pulse. Native Copy/Paste Insert combines the stored frame blocks. Playback crosses the boundaries automatically; this is a genuine single-file frame sequence, not a retained stack of five procedural effect objects or an operating-system file switcher.

Test01 uses the existing cyan/white static, cyan scroll, cyan/magenta/white cycle, pale-white typewriter and cyan pulse. Test03 uses white/ocean, cyan-scroll/ocean, multicolour/dark-blue, typewriter/stars and cyan-pulse/gradient, in that order.

At Design speed25,620/speed gives a nominal24.8s estimate; actual timing was checked through captured counters. Test01 recorded two wraps at28.77s and57.48s into its65s recording, approximately29s per cycle allowing for sampling/counter offsets. Test03 recorded a wrap at28.67s into its45s recording. Do not treat the speed field as a verified25fps or hardware timing specification.

An initial repetition trial inserted an extra frame block. It was corrected, the final Test01 static hold was shortened, and the final620-frame file was saved/reopened/replayed. Earlier trial captures/backups are investigation history, not final validation.

## Text/background independence

| Individual question | Result | Performed test |
|---|---|---|
| Stationary text while background changes | PASS | Ocean/Gradient: all261 foreground pixels exactly unchanged; all1275 non-text pixels illuminated; eight distinct sampled background patterns. |
| Scroll text while background continues | PASS |02D full25s run; samples95/96/97 retain exact one-column leftward foreground-mask shifts while background remains illuminated. |
| Edit foreground colour without changing background | PASS |Saved/reopened `Working-Foreground-Colour-Test.yme`:115 cyan pixels changed to pale white;146 white pixels retained; all1275 background RGBs identical in three paired samples. |
| Change background without rebuilding text | PASS, frame editing |Ocean palette changed to Gradient in native Color Process; all261 letter pixels unchanged at eight sampled positions. This is palette/frame processing, not swapping a live effect layer. |
| Dim background separately from text | PASS, frame editing |Saved/reopened `Working-Background-Dim-Test.yme`: every sampled background RGB halved, all261 letter RGBs unchanged, at three paired positions. |
| Retained independent live foreground/background layers | NOT TESTED |No working layer-object workflow established; delivered files use native baked frames. |
| Retained live text/font object | NOT TESTED |Changing text/font requires native regeneration in the documented workflow. |

The working composition method replaces **only exact black pixels** using native Color Process, with Subarea and frame ranges. Foreground pixels already exist in each stored frame, so they are preserved while different background RGBs are assigned. Stars use four small selected patches per temporal phase, resulting in6-7 illuminated star cells in the inspected samples. This is deterministic frame editing, not a verified live particle engine.

## Native features investigated / unsuccessful trials

| Feature/trial | Status | Observation |
|---|---|---|
| Frame Copy / Paste Insert | PASS |Combines independent frame blocks inside one YME. |
| Repeat time of every frame | PASS with limitation |Inserts repeated frames directly into the current timeline; ordinary Copy/Paste is different. |
| Paste Cover as transparent text compositing | FAIL |The text source's black pixels replaced the background. [Result](evidence-rgb/native-cover-text-result.png). |
| Mask range dialog + subsequent Normal generation | PARTIAL |Mask dialog exists; tested sequence did not retain text in the newly generated preview. Its complete semantics are unresolved; it is not used as proof of layers. [Dialog](evidence-rgb/native-mask-dialog.png), [trial result](evidence-rgb/native-mask-then-design-result.png). |
| Normal native moving palette controls | PARTIAL |Inspected controls and generated a stripe preview in a working copy; motion/save/reopen were not validated for that probe. Not used as a retained background layer. [Controls](evidence-rgb/native-bg-setup.png). |
| Scene menu / Add Scene / Time List | PARTIAL |UI inspected. Time List exposes date/week/time, filenames and brightness; no schedule was saved or executed. Multi-scene auto-play was not established. [Time List](evidence-rgb/native-time-list-add.png). |

No claim is made that LEDEasy globally lacks layering or transparency; those capabilities were not validated by these trials. The native frame fallback works and is the basis of the delivered files.

## Direct screenshots and uninterrupted playback evidence

All linked images originate from actual LEDEasy desktop captures. Some raw Windows captures carried invalid alpha in GUI controls. Opaque RGB viewing copies preserve **every captured RGB value exactly**, checked after PNG encoding; no lettering, colours, positions or UI content were drawn or recreated. Raw originals remain in `evidence/`; viewing copies are in `evidence-rgb/`. [Encoding verification](Screenshot-Encoding-Verification.json).

[Recorded screenshot playback viewer](Playback-Evidence.html) displays actual captures at recorded timestamps. It is evidence playback, not an independent LED animation renderer. Sampling is about2.4 screenshots/second; no full-motion25fps video or frame-pacing certification is claimed.

| Test | Sculpt screenshot | Design examples | Uninterrupted run / observed wraps |
|---|---|---|---|
'''
for code,file,prefix,total,status,note in experiments:
 folder=prefix+'-live';record=data['recordings'][folder];frames={'01':[50,195,355,450,575],'02A':[3,59],'02B':[5,55],'02C':[3,59],'02D':[95,145],'03':[50,245,355,450,518,575]}[code]
 links=', '.join(f'[{fr}](evidence-rgb/{prefix}-frame-{fr}.png)' for fr in frames)
 report+=f'| {code} | [Sculpt](evidence-rgb/{prefix}-sculpt-final.png) | {links} | {record["elapsed_first_to_last_s"]:.1f}s, {len(record["wraps"])} wraps; [timestamps](evidence/{folder}/timestamps.json) |\n'
report+='''
## Editing, preservation and limits

[Editing instructions](Editing-Instructions.md) cover text, font, colours, separate RGB brightness, speed and frame-block durations. Text/font changes require regenerating native lettering and reapplying the frame treatment; they are not one-click live parameters. Ocean and Gradient are stepped band approximations; stars use a short deterministic pattern.

Original six library YMEs and the original Fixed/Scroll match their recorded/backup SHA256 values. AGENTS.md, PROJECT_CONTEXT.md and TASKS.md also remain byte-identical. Preservation results and final YME hashes: [Verification-Data.json](Verification-Data.json). The existing tracking documents were intentionally preserved; this new report and [Continuation notes](Continuation-Notes.md) record the work instead. LEDEasy may update its own recent-file preference automatically; global application preferences are not claimed byte-identical.

No externally rendered animation was imported, no undocumented YME structures were generated, no dependencies were installed, no controller output was exported and no hardware settings or physical connections were changed. The inherited ST4K label is not compatibility evidence. The Ascentech10-metre project was not started.

`Working-*.yme`, baseline revisions and older captures are support/trial records, not additional final shows. UI helpers contain session-specific handles. Pixel analysis and screenshot encoding utilities inspect captured screen data; they do not author native project formats.
'''
(r/'Test-Report.md').write_text(report,encoding='utf-8')
(r/'README.md').write_text("# Deepak's AI Workshop — advanced LEDEasy tests\n\nOpen the six `TEST-*.yme` files in LEDEasy6.8.8. Set Design speed25 to reproduce the tests.\n\n- [Results, native files and screenshots](Test-Report.md)\n- [Timestamped actual screen recordings](Playback-Evidence.html)\n- [Editing instructions](Editing-Instructions.md)\n- [Verification data and preservation hashes](Verification-Data.json)\n\nThese are software-only frame-based prototypes. Ocean/Gradient are stepped approximations. No controller files were exported. Original project files remain unchanged.\n",encoding='utf-8')
(r/'Continuation-Notes.md').write_text("# Continuation notes — 28 October2026\n\nRead Test-Report.md and Editing-Instructions.md before further LEDEasy work. Both single-file automatic playback and animated non-text pixels were verified in native6.8.8 using frame-based methods. Final Test01/Test03 each620frames, speed25, roughly29s observed cycle. Six final TEST YMEs are in this folder. Native font/text objects and live independent layers remain unverified; regenerate lettering and process frames for editing. Original8sources and existing root instructions/context/tasks were preserved and hash-checked. No hardware/controller output or Ascentech implementation. Raw and lossless opaque RGB screen captures retained with exact-RGB encoding verification. Session-specific automation handles must be reviewed before reuse.\n",encoding='utf-8')
print('Report and index written')

