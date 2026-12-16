# Offline portal and floodlight programs

Copy or clone the repository onto the Windows PC before it goes offline. Install Python 3.10 or newer. The portal and DAT generator use Python's standard library and run offline without LEDEasy or an agent.

Double-click **Start-Portal.bat** in the repository folder. Keep both server windows open. Browse to the designer at <http://127.0.0.1:8765/> or the three-slot LAN test page at <http://127.0.0.1:8766/>.

## Export a built-in program

1. Under **Saved designs**, choose a program from **Built-in floodlight programs** and click **Open design**.
2. Click **Download DAT for all slots**. The filename field is filled with the program name.
3. Save the download. The bundled controller profile maps physical slots 1, 2, and 3 to DAT rows 5, 6, and 7.

To make a variant, open a built-in program, edit it, and use **Save design** with a name of your choice. **Saved program animation** keeps the original color sequence on its slot. Select another effect to replace the sequence. The portal stores custom designs and drafts in the browser profile on each PC.

## Regenerate all 37 DAT files

Open PowerShell in the repository folder and run:

```powershell
py -3 .\floodlight_programs.py
```

Use `python .\floodlight_programs.py` if that is how Python is installed. The files go to `outputs\Three-Slot-Floodlight-Programs`. Pass `--output "C:\path\to\folder"` to choose another folder.

The recipes live in `floodlight_programs.py` and travel with the source. Generated DAT files stay in the local output folder. Keep the controller's original `YMZ1.cfg` with the SD-card backup for copying to the card alongside the DAT files.

For optional hardware playback, connect the PC and controller over LAN, then use **Connect to controller** in the designer. A local LAN works without internet access.
