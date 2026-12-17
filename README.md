## DEVELOPER

**epicperta** on Discord  
You can always contact me if you need any script, bug report, or just to say hi.

- **Date:** 15/12/2026
- **Version:** 1.1

## HOW TO USE

This tool works for both `.aseprite` and `.ase` files.

1. Place your `.aseprite` or `.ase` animation file in the same folder as `aseToMp4.exe`.
2. Run the executable.
3. A console window will open and prompt you to enter a scale factor (only positive values will work).
4. Once finished, you will find `[Your cool animation name].mp4` in the same folder.

## WHAT YOU NEED TO KNOW

- **Automatic file selection:** The script automatically picks the first `.aseprite` or `.ase` file it finds in the folder and exports it.
- **Overwriting output:** Re-exporting an animation to `.mp4` will overwrite an existing `.mp4` with the same name. This behavior is intended—move the previous file elsewhere if you want to keep it.
- **Odd dimensions padding:** If the width or height of your animation is an odd number, extra pixels will be added to the right/bottom so the video encoder can work properly. This is also intended.
