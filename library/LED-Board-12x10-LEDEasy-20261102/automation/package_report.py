from pathlib import Path
import json,shutil,hashlib
R=Path(__file__).resolve().parents[1]
data=[]
for p in sorted((R/'evidence').glob('0*-validation.json')):data.append(json.loads(p.read_text()))
assert len(data)==9
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="1080" viewBox="0 0 1140 1080"><rect width="1140" height="1080" fill="#101827"/><g font-family="Arial" fill="white"><text x="35" y="35" font-size="24">Your 12 × 10 board: nine native LEDEasy designs</text><text x="35" y="64" font-size="15">Static samples from reopened native Design previews. Existing top-right serpentine route retained.</text>']
for i,d in enumerate(data):
 x=35+i%3*375;y=110+i//3*320
 pix=d['samples'][2]['pixels']
 svg.append(f'<text x="{x}" y="{y}" font-size="16">{i+1:02}. {d["label"][:35]}</text>')
 for j,(r,g,b) in enumerate(pix):svg.append(f'<rect x="{x+(j%12)*24}" y="{y+18+(j//12)*24}" width="22" height="22" fill="rgb({r},{g},{b})"/>')
 svg.append(f'<text x="{x}" y="{y+285}" fill="#a8bacd" font-size="13">Observed native frame {d["samples"][2]["displayed"]}</text>')
svg.append('</g></svg>');(R/'Preview-Contact-Sheet.svg').write_text(''.join(svg),encoding='utf-8')
source=R.parent/'Controller and LED Specs/Analysis-20261102'
for name in ['Wiring-Map.svg','Provisional-12x10-Mapping.csv']:shutil.copy2(source/name,R/name)
text='# Nine designs for your existing LED board\n\nCreated **2 November 2026 in LEDEasy 6.8.8**, confirmed in its About dialog. Eight colour effects and one scrolling-text example, all native editable YME files.\n\n[Preview all nine](Preview-Contact-Sheet.svg) · [Editing guide](Editing-Guide.md) · [Numbered wiring map](Wiring-Map.svg)\n\n'
text+='**Software layout: 12 columns × 10 rows, 120 logical nodes, top-right start, horizontal return/serpentine.** Native Sculpt displays120points on one virtual port. This matches the supplied arrows and stated count; physical grouping/count and controller terminal remain provisional. Each source preserves this same map.\n\n'
text+='| Editable design | Appearance | Design / mapping evidence | Reopen / loop |\n|---|---|---|---|\n'
notes=['One white column moves right across all ten rows.','One cyan column moves left across all ten rows.','Two blue/cyan rows travel downward.','A yellow/gold row travels upward; this uses the native yellow palette.','A moving diagonal spectrum across the whole image.','White head followed by three dimmer cyan columns.','Native mirrored cyan/blue wave pattern; a coarse approximation, not a sine wave.','Uniform white/gray brightness envelope across all120cells.','Red HELLO scrolls left; only part of the word fits at once.']
for i,(d,note) in enumerate(zip(data,notes)):
 stem=Path(d['file']).stem
 text+=f'|[{i+1:02}. {d["label"]}]({d["file"]})|{note}|[Design](evidence/{stem}-design.png) / [Sculpt](evidence/{stem}-sculpt.png) / [Output still](evidence/{stem}-output.png)|Passed / observed|\n'
text+='''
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
'''
(R/'README.md').write_text(text,encoding='utf-8')
with (R/'Editing-Guide.md').open('a',encoding='utf-8') as f:f.write('\nThe delivered text example uses **Arial7, HELLO, red, left, W/H100%, Space0, Position0, Step1, Repeat1**. It generates42native frames. Reopened samples preserve seven lit rows and vertical margins.\n')
recipe={'text':'HELLO','font':'Arial','size':7,'form':'normal','width_height_percent':100,'space':0,'direction':'left','position':0,'step':1,'repeat':1,'colour':'red','native_frames':42,'preview_speed':10}
(R/'Text-Recipe.json').write_text(json.dumps(recipe,indent=2))
print('Packaged nine native sources, preview sheet, editing guide and evidence links.')
