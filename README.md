# LEDEasy Facade Designer

Generate RGB facade patterns from a recipe and an existing pixel layout. The Python launcher prepares an AVI and drives LEDEasy's native video import, Save As and reopen controls to create an editable YME. LEDEasy is the only lighting application used in this workflow.

## Windows setup

Install 64-bit Python 3.11 and Git for Windows if you are cloning. Use LEDEasy 6.8.8 in its English advanced edition at 1920 x 1080 and 100% Windows display scaling. Run the terminal and LEDEasy at the same privilege level. The launcher uses the default installation path, or the path in `LEDEASY_EXE`. The USB tools pack contains a setup guide and a copy of the tested LEDEasy application files.

For the Suruchi vertical elevation, run from the repository root in PowerShell:

```powershell
python .\generate.py .\pattern.json --example vertical
```

Use `--example balcony` for the other Suruchi elevation. Keep the desktop available until generation finishes. Each result gets its own folder under `outputs`. It contains the recipe, source layout copy, import AVI, native `Design.yme` and previous-session recovery YME. Open `Design.yme` in advanced edition and review the animation in Output.

## Design your own facade

1. Build your pixel map in LEDEasy Sculpt and save it as a YME. Use its Design grid width and height.
2. Copy and edit `pattern.json`. Each step accepts `frames`, a six-digit RGB `color` and optional `background`. Directions are `fill`, `right`, `left`, `up` and `down`. Generation uses 25 fps.
3. Run `python .\generate.py .\my-pattern.json --layout ".\my-facade.yme" --size 202 183` with your own grid dimensions. The generator replaces the timeline in a copy.
4. Review mapping, direction, color and timing in LEDEasy. For a compatible target, use Output > SD data output, choose the actual controller and LED IC settings, and save to a local folder for review before putting a program on a card.

If the LEDEasy screen differs from the tested build, add `--prepare-only`. Open the generated `Layout.yme` copy, clear the existing animation frames, and import `Pattern.avi` under Design > Video at the printed size and frame range. Use full-frame stretch and nearest-pixel sampling with pixel filtering disabled. Save to a new YME.

## Saved designs and scripts

- [Project-001 RSAOMI client presentation](projects/Project-001/README.md) contains the single-row façade model, source references and a local MP4 regeneration command.

- The latest Suruchi designs are in [the correction library](library/Suruchi-Reference-Correction-20261029-191134). Start with `01-Suruchi-Vertical-R2.yme` and `02-Suruchi-Balcony-Final.yme`. The source maps, effect recipe, motion models and earlier versions are included.
- [The native library](library) also includes saved board, strip, text, practice and RGBW YME projects. Subfolder scripts are original project source. Some historical scripts expect prior capture files, a specific desktop session, or original external references. Use the root generator as the supported entry point.
- The tested native export route produces DAT/CFG for a compatible controller. The existing T-8000ACC unit in the project rejected this format and uses LED files. Confirm your target before commissioning. The root generator creates RGB animation frames. Independent white-channel programming and hardware playback require separate validation.
