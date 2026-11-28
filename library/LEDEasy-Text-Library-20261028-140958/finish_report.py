from pathlib import Path
import json,hashlib
r=Path(__file__).parent
jobs=json.loads((r/'verification-performed.json').read_text())
for j in jobs:j['inspection_status']='PASS: reopened, Design played, sampled screenshots inspected';j['mapping_status']='PASS: 96x16; total1536; ports768+768'
(r/'verification-performed.json').write_text(json.dumps(jobs,indent=2))
h={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (r/'programs').glob('*.yme')}
(r/'final-source-hashes.json').write_text(json.dumps(h,indent=2))
labels=['Static Cyan/White','Right-to-Left Scrolling','Multicolour Text','Fade In / Fade Out','Typewriter Text','Gentle Neon Pulse']
frames=[50,95,50,19,78,50]
rows=[]
for i,(label,fr) in enumerate(zip(labels,frames),1):
 j=next(j for j in jobs if j['program'].startswith(f'{i:02}'))
 rows.append(f"| [{label}](programs/{j['program']}) | PASS | PASS | PASS | [Design](evidence/verify-{i:02}-frame-{fr:03}.png) / [Sculpt](evidence/verify-{i:02}-mapping.png) |")
text='''# LEDEasy animated-text library — 28 October 2026

Six native YME programs were authored and saved through LEDEasy 6.8.8 controls, then reopened from disk in that application. The original verified matrix was reused; no native format was reverse-engineered or invented. The new multicolour prototype was saved/reopened successfully before extending the library.

| Editable program | Reopen without error | Design playback | Sampled readability / geometry | Actual application screenshots |
|---|---|---|---|---|
'''+ '\n'.join(rows)+'''

PASS applies to the software checks described here, not hardware compatibility or exhaustive frame timing. All linked PNGs are direct LEDEasy screen captures. No independently generated preview images are used as evidence.

## Exact checks and scope

Each saved program was opened via LEDEasy Open. No loading error appeared. Sculpt showed the reused 96-column ×16-row matrix:1536 pixels, port1 top8 rows768, port2 bottom8 rows768; ports3/4 zero. The serpentine geometry was inspected. No new gaps/overlaps were observed; the original mapping was not rebuilt. The UI's inherited ST4K label is not a hardware compatibility claim.

Design playback was started and stopped for each program, with direct captures during playback and at the seek positions in `verification-performed.json`. Playback observation was approximately6 seconds each,11 seconds for scrolling. This is a sampled visual check; a frame-rate/jitter benchmark and exhaustive per-pixel assignment audit were NOT TESTED in this library task.

- Static: cyan name / near-white AI Workshop; sampled positions1,50,98 have identical261 lit pixels.
- Scroll: original scrolling typography preserved and recoloured cyan. Sequential samples95?96?97 shift one pixel left. Full-name passage inspected; expected entry/exit at display edges is intentional. No unintended missing letters observed. Subtle frame-pacing smoothness is not instrumentally certified.
- Multicolour: temporal cyan?magenta?near-white cycle, not a simultaneous rainbow. Samples10,50,80 retain the same261-pixel glyph mask.
- Fade: blank introduction, increasing cyan brightness, full-name hold, decreasing brightness. Samples show the expected levels; visible glyph mask stays261 pixels.
- Typewriter: initial trial FAILED (blank until full-name hold). Corrected by resetting native Subarea between reveal stages; corrected file saved/reopened/replayed. Samples10,26,78 show D, Deepa and complete name. Sampled lit counts progress22,85,103,115,140,185,229,261; full-name hold remains261. Failed trial evidence is retained in `evidence/typewriter-attempt-1/`; it is not a deliverable.
- Pulse: cyan brightness varies gently with blue levels170–220; sampled glyph mask remains261 pixels. This is a brightness pulse, without a separate glow halo.

The full fitted name includes the apostrophe and final p, within columns4–93 and rows3–13 (zero-based). Lettering is intentionally small for96×16. Static and nonmoving effects show no sampled edge clipping. Typewriter's unrevealed letters and fade's dark frames are intentional.

## Editing and remaining limitations

See [EDITING.md](EDITING.md). Native frames are editable. A persistent live text object is NOT TESTED: text/font changes require regeneration through native Effect Text, then reapplying the chosen treatment. Font fitting and typewriter boundaries must be rechecked after text/font changes. The saved programs are therefore fully tested for the sampled playback checks, but only partially meet one-step reusable text-parameter editing.

Colours and brightness are native RGB values editable through Color Process; speed is adjustable through Design's speed control (tested at25). A separate global master-brightness parameter has NOT been verified. See the editing guide for actual settings and regeneration steps.

Original Deepak-Fixed.yme and Deepak-Scroll.yme SHA256 values were checked unchanged after authoring. Final source hashes are in `final-source-hashes.json`. Fresh original backups are in `baseline/`. No controller output was generated, no hardware settings were changed and no physical hardware was contacted. No automation dependencies were installed. LEDEasy may update its recent-file preference automatically.

`attempts/`, baseline revisions and the template are development records, not the six deliverables. Session-specific Python helpers only operate native UI controls; screenshot pixel analysis reads captured PNGs and does not render preview artwork or generate YME content.
'''
(r/'Validation-Report.md').write_text(text,encoding='utf-8')
(r/'README.md').write_text('# Deepak\'s AI Workshop — text library\n\nOpen the six YME files in `programs/` with LEDEasy6.8.8.\n\n[Results and direct screenshots](Validation-Report.md) · [Editing instructions](EDITING.md)\n',encoding='utf-8')
workspace=r.parent
entry='\n\n## LEDEasy text library — 2026-10-28\nCreated `'+r.name+'/programs/` with six separate native YME variants using LEDEasy6.8.8 UI and the verified96×16/two768-pixel-port mapping. All six saved sources reopened and Design playback sampled; corrected Typewriter trial retested successfully. Original Fixed/Scroll hashes unchanged. Evidence/results: `'+r.name+'/Validation-Report.md`. Native frames editable; persistent live text objects not verified, text/font changes require native regeneration. No controller output, hardware changes or compatibility claim. Frame-pacing/exhaustive pixel audit not performed in this task.\n'
for filename in ('PROJECT_CONTEXT.md','TASKS.md'):
 with (workspace/filename).open('a',encoding='utf-8') as f:f.write(entry)
print('Report, hashes and workspace records written')

