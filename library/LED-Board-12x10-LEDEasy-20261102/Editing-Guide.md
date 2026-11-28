# Editing the board designs

These are separate native LEDEasy `.yme` sources, using the provisional **12 by 10 / 120 logical node** board. Keep each LED's direction unchanged. Mapping-only source: `Board-12x10-Base.yme`.

The software uses one **virtual port 1** to hold the complete chain. That is a preview allocation, not a claim about the physical controller terminal currently in use. Actual T-8000ACC port/profile/export will be reconciled when existing card programs are available.

## Open and play

1. Open a file under `programs` in LEDEasy using its menu Open.
2. Choose **Design**, press **Home** if the image needs fitting, then press the bottom Play button.
3. All these designs are intended to repeat automatically. The saved preview speed is 10; this is a software preview setting, not a controller S-code.
4. Choose **Sculpt** to inspect the 120-node top-right-start row-serpentine layout. Choose **Output** for the mapped dot preview, then its orange Play button. The larger arrow button opens SD export; it is not needed for this task.

## Change a colour flow

Save to a new filename before editing. In **Design E → Normal**, build a palette and select an action:

- `moving`, direction right/left: motion across physical columns.
- `moving`, direction down/up: motion across physical rows.
- Diagonal direction: motion combines both screen axes.
- `Symmetry`: LEDEasy's native mirrored colour pattern; the coarse matrix does not create a continuous sine wave.
- `gradual`: change colour/brightness over time.

Use **Step 1**, horizontal block 1 and vertical block 1 for one-node steps. A palette of white followed by eleven black entries creates a narrow moving column on a twelve-column image; black entries are spatial gaps, not twelve independently exported programs. The cyan comet uses white plus three dimmer cyan entries and eight black entries. The waterfall uses two coloured entries plus eight dark ones.

These effects were generated as 120 native frames, then the first 24 were trimmed to remove the initial entry period, leaving **96 frames**. These 96-frame files contain multiple pattern cycles, not necessarily one seamless fundamental period. In particular, ten-row and 49-colour effects may jump phase at file restart. No seamless-loop claim is made.

To replace rather than append, use the **Cover** editing mode with a suitable frame range or start from the separate mapping-only source and regenerate. Colours and effects are editable native frames. Do not assume that a saved YME retains a live effect object that can be changed with a single parameter.

## Text

The board has only twelve logical columns. Use a small, simple font and scroll a longer message; a complete long name cannot be fixed on twelve columns. Text is generated with native **Effect Text**, then saved as frames. Changing wording/font requires regeneration and another clipping/readability check. The text recipe and resulting verification are recorded separately in the results report.

## Preserve for later controller comparison

Keep the YME source, exact pixel order and a record of the generated effect settings. An SD-card program may contain rendered frames without the original editable text/effect settings, so matching it later may require reconstructing the appearance. Do not rename YME/VID/DAT files into LED files. No controller-ready export has been produced here.

The delivered text example uses **Arial7, HELLO, red, left, W/H100%, Space0, Position0, Step1, Repeat1**. It generates42native frames. Reopened samples preserve seven lit rows and vertical margins.
