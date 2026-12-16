# LEDEasy Facade Designer

Generate RGB facade patterns from a recipe and an existing pixel layout. The Python launcher prepares an AVI and drives LEDEasy's native video import, Save As and reopen controls to create an editable YME. LEDEasy is the only lighting application used in this workflow.

## Browser slot designer

See [Offline portal and floodlight programs](OFFLINE-PORTAL.md) for the Windows launcher, the 37 built-in designs, and batch regeneration.

Run `python .\designer.py` and open <http://127.0.0.1:8765>. Select a controller slot, enter its light and pixel counts, and choose a pattern or copy one from another slot. Copied custom colors transfer by slot pixel address, while the destination keeps its own wiring.

Select individual pixels or whole lights across slots and apply a color with the picker or six-digit RGB hex field. Use **Static** for address checks, or select chase, fade or random blink. Hover over a pixel for its slot address and, for DMX, its channel range. **Play demo** loops the eight-second program.

The current draft survives refresh. Enter a **Design name** and select **Save design** to keep a named copy. Choose a saved design and select **Open design** to edit it. Save under the same name to update it, or enter a new name to keep both versions. Drafts and saved designs are stored in the browser profile at the designer's local address.

**Export for LEDEasy** downloads a DXF layout, an eight-second RGB AVI, a CSV pixel map and import instructions. Import the layout and video in LEDEasy, check the port mapping, then save the editable YME and use the native Output controls for your controller. The RGBW map lists four channels per pixel. The imported video carries RGB data.

**Download slot DAT** uses the fixed 20 fps controller format from the Project-002 isolated tests and saves `42.dat` directly. It appears for slot 1 in DMX RGBW mode and for slot 3 with either the single four-pixel rigid washer or the single 30-pixel flexible washer at address 1. RGB colors use the same byte order and pixel direction as the previous tests, with the dedicated W channel set to zero. Keep the working card CFG and driver settings and connect only the exported slot for playback. Independent multi-slot playback still requires the physical slot-to-DAT-row mapping.

**Download DAT for all slots** uses the filename entered in the designer and places each slot's pixels in its own DAT row. Without a profile, it assumes slot 1 uses row 1, slot 2 uses row 2, and so on. A fixed mapping can be saved in `controller-rows.json` beside `designer.py`. Its keys are physical slot numbers as strings and its values are verified one-based DAT row numbers from 1 to 16. If a profile is present, it must include a distinct row for each configured slot. In the existing slot 3 setup, four-pixel lights use the rigid washer's reversed pixel order and 30-pixel lights use the flexible washer's BGRW byte order.

The [DAT row check](http://127.0.0.1:8765/dat-row-check) downloads `43.dat`. At 20 fps, it starts with two seconds lit and two seconds dark. Then each row lights for two seconds followed by one second dark. Note which physical slot lights at each row start. Row 1 starts at 0:04, row 2 at 0:07, and row 16 at 0:49.

This controller's saved profile maps slots 1, 2 and 3 to DAT rows 5, 6 and 7. If a design includes an unmapped slot, **Download mapped slots only** exports the confirmed slots and leaves the saved design unchanged. **Download slot 4 test** mirrors that slot's own pattern across all DAT rows for an isolated playback test.

Open **Controller row mapping** to save confirmed rows for any physical slot once. Future designs reuse that profile. Each light also has a **DAT wiring** setting, so the rigid washer's reversed RGBW order or flexible washer's BGRW order can follow the fixture when it moves to a different slot. Existing designs keep their previous defaults until you select a wiring option.

The current port 4 routes to row 8 starting at byte 513. Both installed one-pixel DMX RGBW fixtures respond to the first four-byte group there, so that two-light setup at start channel 1 requires identical output on both lights. Independent effects require a separate fixture address and a playback check.

For the grouped one-pixel floodlights, select **Floodlight group (full row)** under **DAT output** on each slot. Assign the same color to every light on that slot. This repeats the RGBW value across its entire mapped DAT row, matching the working floodlight programs. Each slot can use a different group color. Select **Static** for a steady output.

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
