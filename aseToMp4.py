#
# Modules needed:
#
# -To create an .ffconcat file and write in it
from pathlib import Path

# -To prompt the user for aseprite.exe
import asePathInput

# -To execute CLI commands in both aseprite and ffmpeg
import subprocess

# -To save pngs in a temporary dir
import tempfile

# -To extract frame duration
import json

# -For feedback intervals
import time

# PATHS
import sys



# Feedback related methods


def feedbackDots(message, sleeptime=0.25):
    dots = ["   ", ".  ", ".. ", "..."]

    for dot in dots:
        print(f"\r{message}{dot}", flush=True, end="")
        time.sleep(sleeptime)


# Path getter for the executable
def get_base_dir() -> Path:
    if getattr(sys, "frozen", False): #True when the script is running on the compiled version
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


# The path in which this script is allocated
base_dir = get_base_dir()

config_path = base_dir / "config.json"

ffmpeg_path = base_dir / "bin" / "ffmpeg.exe"

aseprite_path = asePathInput.getAsepritePath(config_path=config_path)


# ==========.aseprite to png conversion==========

# Searchs for the first .aseprite or .ase file in the current directory

# Define extensions in an array
extensions = {".ase", ".aseprite"}


aseFile = next(
    (f for f in base_dir.iterdir() if f.is_file() and f.suffix.lower() in extensions),
    None,
)

if aseFile is None:
    print("No .aseprite or .ase files were found to export")
    sys.exit(1)

else:
    print(f"{aseFile.name} will be exported to mp4")

##Save frames as png on its own temporary directory

with tempfile.TemporaryDirectory(dir=base_dir) as tmp_dir:

    frames_dir = base_dir / tmp_dir
    print("Temporal directory:", frames_dir)

    # Saves asefile to pngs inside the temporary dir

    framesDirPath = frames_dir / "{frame000}.png"

    factor = input("Insert scale factor: ")

    ##While Popen runs the exporting, feedback is sent to the user

    args = [
        str(aseprite_path),
        "-b",
        f"{aseFile.name}",
        "--scale",
        f"{factor}",
        "--save-as",
        str(framesDirPath),
    ]
    with subprocess.Popen(args) as framePngProcess:

        def printNewPngs(seenPngs):
            loadedPngs = sorted(
                p
                for p in frames_dir.iterdir()
                if p.is_file() and p.suffix.lower() == ".png"
            )

            for png in loadedPngs:
                if png not in seenPngs:
                    print(f"{png.name} has been loaded", flush=True)
                    seenPngs.append(png)

        seenPngs = []

        # Feedback logic (dots and new frames)

        while framePngProcess.poll() is None:
            printNewPngs(seenPngs)
            if len(seenPngs) == 0:
                feedbackDots("Exporting pngs")
            else:
                feedbackDots("")

        printNewPngs(seenPngs)

    # Save frames as a list
    framesList = sorted(frames_dir.glob("*.png"))

    ##====get each frames duration as a list=====

    ##Get json from the file
    aseFileJsonPath = frames_dir / f"{aseFile.stem}.json"

    args = [str(aseprite_path), "-b", str(aseFile), "--data", str(aseFileJsonPath)]
    with subprocess.Popen(args) as jsonProcess:
        while jsonProcess.poll() is None:
            feedbackDots(f"Loading {aseFile.stem}.json")
        print()

    # Read the json file
    with aseFileJsonPath.open("r", encoding="utf-8") as j:
        aseJson = json.load(j)

    # Get the frames in a list
    itemFramesList = list(aseJson["frames"].values())

    # Create the duration list in seconds from the duration value of each frame
    durationList = [item["duration"] / 1000 for item in itemFramesList]

    # =====Link each frame name with its duration===

    framesDuration = {
        frame.name: duration for frame, duration in zip(framesList, durationList)
    }

    # ==============Concat file creation========
    print("Creating concat file...")
    # Declare a new .ffconcat file
    concatPath = frames_dir / f"{aseFile.stem}.ffconcat"

    # Open it for writing
    with concatPath.open("w", encoding="utf-8") as concatFile:
        # Write the current ffconcat version first
        concatFile.write("ffconcat version 1.0\n")
        # Write each frame and its duration
        for frame in framesDuration:
            concatFile.write(f"file {frame}\n")
            concatFile.write(f"duration {framesDuration[frame]} \n")
            print(
                f"File {frame} was set with duration: {framesDuration[frame]} seconds"
            )

        ##Last frame is duplicated with no duration
        lastFrame = next(reversed(framesDuration.keys()))
        concatFile.write(f"file {lastFrame}\n")

    # ==============Final render================
    # The main ffmpeg command is executed and the output file is save at the same dir
    args = [
        str(ffmpeg_path),
        "-f",
        "concat",
        "-i",
        str(concatPath),
        "-vf",
        "format=yuv420p,pad=width=ceil(iw/2)*2:height=ceil(ih/2)*2:x=0:y=0:color=black@0",
        "-c:v",
        "libx264",
        f"{aseFile.stem}.mp4",
        "-y",
    ]

    print(f"Rendering {aseFile.stem}.mp4")

    try:

        subprocess.run(args, check=True)

        print(f"Succesfully created: {aseFile.stem}.mp4")

        print("Developed by EpicPerta to every amazing artist out there!")

    except:

        print("An error ocurred while exporting, an .mp4 was not created")
