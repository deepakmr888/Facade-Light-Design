# LEDEasy DAT export and T-8000ACC compatibility â€” 9 November 2026

**Confirmed by a real native export:** the installed LEDEasy can generate `.dat` controller data and a companion `.cfg` configuration file. **Not established:** that this particular T-8000ACC firmware accepts the LEDEasy DAT/CFG format.

## Native application evidence

Preserved the previous LEDEasy session as Session-Before-Inspection.yme, made a hash-verified copy of the earlier ASCENTECH native Animation.yme, and opened only that copy. In Output â†’ SD data output, selected WS â†’ WS2811 for this isolated export, kept RGB, and saved to this workspace's Native-Export folder. No physical card was selected or accessed. The native Save As filter reads `SD file(*.dat)`. The app displayed `save SD card data OK.`

| Native output | Bytes | SHA256 |
|---|---:|---|
| Native-Export/YM/YMZ1.dat | 1,228,800 | 780ac7438999822e321977b449b5688646eeffa479b58721e08fc6e842508fce |
| Native-Export/YM/YMZ1.cfg | 12,230 | 5383380c7fe713e76e71a5c1b77872e6acbb87c3a8be318c5e285cdd5535919c |

Screenshots and control snapshots are in evidence/. The DAT starts with zero bytes, while the verified original14 LED file starts with `rzbv001` and has a different file structure. This demonstrates that renaming the DAT does not produce the known LED format; it does not prove the firmware cannot support a second format.

After export, saved the inspection copy separately as Inspection-After-Export.yme and restored the prior session. Existing native design and controller program files were not overwritten. The installed-help decompile attempt returned no files; no claims about extracted help content are made. Installed UI/resource evidence and the actual export provide the software confirmation instead.

## Controller evidence and limits

The user's original card library contained96numbered `.led` programs. The [T-8000 operating manual](https://www.superlightingled.com/PDF/T-8000_user_manual.pdf), page7, specifies `.led` and matching-controller export. The [T-8000AC instruction sheet](https://ledcorner.ae/wp-content/uploads/2025/04/Programmable-LED-Controller-T-8000AC.pdf), page2, also specifies `.led`. These describe related T-8000 variants, not a manufacturer-certified specification for this exact AC220V unit/firmware; they support the documented format but cannot prove that another format is impossible.

No authoritative documentation or known-working DAT sample for this exact controller was located. Third-party descriptions and software download listings were not treated as technical proof. Supporting WS2811 output is separate from supporting a particular SD-file format. A terminal marked DAT means signal/data, not a filename-extension requirement.

**Conclusion:** LEDEasy DAT generation is now directly demonstrated. Direct playback of that DAT/CFG pair by the owner's T-8000ACC remains unverified. The sample files are offline inspection artifacts, not recommended hardware-ready replacements. Existing Daily LED Text export is unchanged; no DAT-to-LED conversion or app feature was added in this investigation. No card formatting/writes, hardware connection, firmware/SET/wiring changes or dependency installation occurred.

## Owner-authorized card copy — 9 November 2026

Owner reports card successfully formatted and explicitly requests copying the native DAT for a controller test. Re-enumerated D: as FAT/removable/operationalOK with1,006,354,432usable bytes, USBdisk1/serial121220160204, physicalsize1,006,632,960bytes. Root contained only System Volume Information. No additional format or cleanup was performed.

Copied the original native files unchanged to **D:\YMZ1.dat** and **D:\YMZ1.cfg**, preserving their native names. Used new-file creation, write-through and explicit flush, then verified both destination SHA256hashes against source/recorded export hashes. DAT1,228,800bytes and CFG12,230bytes readback match. Evidence evidence/copied-to-D.json.

This checks the copied files, not the health of the entire previously failing card. No .led rename/conversion or firmware/SET/wiring change. T-8000ACC interpretation of these DAT/CFG files and expected naming/layout is unverified; this is the owner's requested compatibility experiment. Native source is the earlier red ASCENTECH scroll. Safely eject from Windows and switch controller power off before inserting/removing its card; preserve working1903for comparison. Physical playback result pending.

## Physical result reported by owner — 9 November 2026

Owner confirms the exported DAT/CFG files are not supported by the tested controller; only .led is supported. The card-copy compatibility test is therefore FAILED/UNSUPPORTED on this unit. This supersedes the pending playback result above. Continue with .led for this controller. LEDEasy's ability to generate DAT/CFG is still confirmed; compatibility with this unit is not. No further DAT experiment or rename is proposed. Files remain preserved as evidence; no deletion or card modification performed when recording this result.
