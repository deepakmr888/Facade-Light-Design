# Project-001 · RSAOMI presentation

Regenerates the 56-second 1920 × 1080 client video with the continuous façade orbit, one RGBW washer row per wall face, fixed pier accents and the floating **Lenspoint India Pvt. Ltd.** watermark. The reconstruction is illustrative. The final MP4 is generated locally.

## Generate on another Windows machine

Use Python 3.11 or newer and a current Chrome or Edge browser with WebGL and MP4 recording support. Sign in to GitHub with an account that can access the private repository. In PowerShell, run:

```powershell
git clone https://github.com/deepakmr888/Facade-Light-Design.git
cd Facade-Light-Design
py .\projects\Project-001\generate.py
```

The launcher opens the local render URL in the default browser. Keep that tab visible for about a minute until the terminal confirms that the files were saved. If Chrome or Edge is a different browser, run with `--no-browser` and paste the printed URL into it. You can also pass `--browser "C:\path\to\msedge.exe"`. Use `--output .\another-output-folder` to generate a second copy.

The default destination is `projects/Project-001/output/`, which Git ignores. It contains:

| File | Contents |
|---|---|
| `RSAOMI Tricolour Orbit - Single Row.mp4` | Watermarked client presentation |
| `Washer Cue Map.json` | Logical IDs and face order for 166 washers |
| `RGBW Cue Frames.csv` | 20 Hz logical RGBW data for the same cues |

The project reproduces the scene, timing and camera path. Encoded frame timing and MP4 bytes can vary with the browser and machine. If capture rejects a low frame count, keep the browser tab visible, enable hardware acceleration and retry. Opening `Tricolour Preview.html` directly provides an interactive preview without writing output files.

## Source and lighting workflow

- `Tricolour Scene.js` holds the geometry, camera orbit, full-bar RGBW cues and watermark. `Tricolour Preview.html` provides the player and view controls.
- `references/` contains the numbered original photographs and the dimension sketch. These informed the geometry and lighting look. The model and renderer are self-contained.
- This 3D presentation was generated in the browser. MADRIX and LEDEasy are both unnecessary for regenerating it. The repository's [native LEDEasy workflow](../../README.md) is separate and remains the only supported lighting-application route in this repository.
- The RGBW files are a logical design handoff. Confirm the physical fixture order, single-row housing fit and controller personality before building a native LEDEasy programme for the installation.
