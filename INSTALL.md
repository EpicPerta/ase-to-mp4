## DEPENDENCIES

### FFmpeg
- **Reference version:** `2026-12-10-git-3166f4523b-full_build-www.gyan.dev`
- **Downloads:** [gyan.dev FFmpeg Builds](https://www.gyan.dev/ffmpeg/builds/) or source code at the [official FFmpeg website](https://ffmpeg.org/download.html).
- **Setup:** After downloading, create a `bin` folder in the same directory as `aseToMp4.exe` (or the script) and place `ffmpeg.exe` inside it (`bin/ffmpeg.exe`).

### Aseprite
- **Reference version:** `Aseprite 1.3.18.6-dev` *(suggested version; probably works on newer/latest versions as well)*
- **Get Aseprite:** Follow the [Aseprite build guide](https://github.com/aseprite/aseprite/blob/main/INSTALL.md) or get it on [Steam](https://store.steampowered.com/app/431730/Aseprite/).

## BUILD COMMANDS

``` python -m PyInstaller --onefile --name aseToMp4 aseToMp4.py ```