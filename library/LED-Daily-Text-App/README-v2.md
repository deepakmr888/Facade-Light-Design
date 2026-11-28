# Daily LED Text — updated controls and patterns

Double-click **Start Daily Text App.cmd**. The app keeps your existing **12×10 / 120-node top-right serpentine** layout.

1. Enter your message, up to120 English letters, digits and punctuation. Lettering uses clear5×7 capitals.
2. Select **Running pattern**. The live preview changes immediately; Generate applies the selection to the saved animation.
3. Click **Text colour…** for the standard Windows colour window: basic/custom colours, spectrum and RGB values.
4. Choose a background: **Animated with pattern**, **Solid colour**, or **Black**. **Background tint…** opens the same colour window. Tint influences an animated palette; Solid uses the exact selected RGB colour.
5. Drag the **Speed** slider to any integer from **5 to30**. Arrow keys move it one step when focused. The live preview responds without generating a file.
6. Click **Generate & play in LEDEasy** to create a separate saved design. Let authoring finish without using LEDEasy's controls. Output folders retain every earlier generation.

## Running patterns

| Pattern | Text movement | Animated background |
|---|---|---|
| Scroll left | Message moves right-to-left | Ocean colour drift |
| Scroll right | Message moves left-to-right | Warm sunset drift |
| Bounce | Message pans across, then returns | Symmetric twin glow |
| Wave glide | Leftward movement with a small vertical wave | Green/blue aurora |
| Step & pause | Advances and pauses at character intervals | Breathing colour glow |
| Typewriter | Reveals two-character pages, then holds | Changing colour tiles |

Long messages scroll or page through the small twelve-column window. All patterns keep the LED wiring order unchanged. Text and background animate **together**, rather than playing a separate introductory scene.

## Why the old dropdown appeared unchanged

Version1's **Show before your text** added a separate effect before the message only in the generated LEDEasy file. Its miniature preview always showed left-scrolling text and ignored the intro selection. The updated **Running pattern** replaces that control and drives the actual message animation and its coordinated background in both places. Earlier files with intros are preserved.

## Preview and saved output

The app and generated design now use the same120-pixel frames. It builds a standard uncompressed RGB AVI, imports it with LEDEasy's supported video workflow into the existing map, saves/reopens a native YME and compares actual screen pixels against the preview frames. No proprietary YME structure is invented. AVI and settings remain with each result for review.

This changes the font from the earlier native Arial example to a consistent5×7 pixel font. Generated YME contains editable frames; change the text through this app to regenerate it. No persistent live text object in LEDEasy is assumed.

The current LEDEasy session is saved to **Session-Before-Generation.yme** before the template is opened. Failed attempts keep diagnostic evidence and are not marked ready. The software mapping uses one virtual port; physical port/protocol allocation remains unverified.

## Controller stage and requirements

**Controller-card export is still pending your sample programs.** This app creates LEDEasy sources and previews; it does not send data to the physical LEDs or access/format an SD card. A compatible T-8000ACC card program and physical test are still needed. Actual node grouping, colour order, power distribution and physical readability remain outside these software checks.

Requires the installed LEDEasy6.8.8, the sibling `LED-Board-12x10-LEDEasy-20261102` mapping folder and this computer's existing Python/Tk. No extra packages were installed. The native authoring bridge is validated at1920×1080/100% display scale and sets a known LEDEasy window size. Both apps must use the same administrator level. If LEDEasy is elevated, run this launcher as administrator, or reopen LEDEasy normally.

Speed is a software preview/animation setting, not a physical controller S-code or a guaranteed measured frame rate. Non-Latin scripts and emoji are not supported in this version. Some animation phases can change at automatic restart; no seamless-loop claim is made.

[Version2 validation](evidence/V2-Validation-Report.md) · [Six-pattern sample sheet](evidence/V2-Pattern-Samples.svg)
