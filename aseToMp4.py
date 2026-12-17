#
#  Naming convetions:
#  Paths are declared in snake_case
#  Variables are declared in camelCase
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
# 


#PATHS
import sys

#The file in which this script is allocated


#Path getter for the executable 
def get_base_dir() -> Path:
  if getattr(sys, "frozen", False):
    return Path(sys.executable).resolve().parent
  return Path(__file__).resolve().parent

base_dir = get_base_dir()

config_path = base_dir / "config.json"

ffmpeg_path =  base_dir / "bin" / "ffmpeg.exe"

aseprite_path = asePathInput.getAsepritePath(config_path=config_path)




#==========.aseprite to png conversion==========



#Search for .aseprite file in the current directory

#Searchs for the first .aseprite
aseFile = next(base_dir.glob("*.aseprite"), None)

if aseFile is None:
    print("No .aseprite files were found to export")
    
else:
    print(f"{aseFile.name} will be exported to mp4")

##Save frames as png on its own temporary directory

with tempfile.TemporaryDirectory(dir=base_dir) as tmp_dir:
    
    frames_dir = base_dir / tmp_dir
    print("Temporal directory:", frames_dir)


    #Saves asefile to pngs inside the temporary dir
    
    framesDirPath = frames_dir/"{frame000}.png"
    
    factor = input("Insert scale factor: ")
    subprocess.run(
        [str(aseprite_path), "-b", f"{aseFile.name}", "--scale", f"{factor}", "--save-as", str(framesDirPath)]

    )
    
    #Scale each file

    
    
    #Save frames as a list
    framesList = sorted(frames_dir.glob("*.png"))
    
    
    ##====get each frames duration as a list=====
    
    ##Get json from the file
    aseFileJsonPath = frames_dir / f"{aseFile.stem}.json"
    subprocess.run(
        [str(aseprite_path), "-b", str(aseFile), "--data", str(aseFileJsonPath)]

    )

    #Read the json file
    with aseFileJsonPath.open("r", encoding="utf-8") as j:
        aseJson = json.load(j)


    #Get the frames in a list
    itemFramesList = list(aseJson["frames"].values())

    #Create the duration list in seconds from the duration value of each frame 
    durationList = [item["duration"] / 1000 for item in itemFramesList]



    #=====Link each frame name with its duration=== 

    framesDuration = {
        frame.name: duration for frame, duration in zip(framesList, durationList)
    }


    #==============Concat file creation========

    #Declare a new .ffconcat file
    concatPath = frames_dir / f"{aseFile.stem}.ffconcat"
    
    #Open it for writing
    with concatPath.open("w", encoding="utf-8") as concatFile:
        #Write the current ffconcat version first
        concatFile.write("ffconcat version 1.0\n")
        #Write each frame and its duration
        for frame in framesDuration:
            concatFile.write(f"file {frame}\n")
            concatFile.write(f"duration {framesDuration[frame]} \n")
    
        ##Last frame is duplicated with no duration
        lastFrame = next(reversed(framesDuration.keys()))
        
        
        concatFile.write(f"file {lastFrame}\n")

    #==============Final render================

    
    #The main ffmpeg command is executed and the output file is save at the same dir
    subprocess.run(
        [str(ffmpeg_path), "-f", "concat", "-i", str(concatPath), "-vf", "format=yuv420p", "-c:v" ,"libx264" , f"{aseFile.stem}.mp4" , "-y"]
        
    )
    
    print(f"Succesfully created: {aseFile.stem}.mp4")
    print("Developed by EpicPerta to every amazing artist out there !")
