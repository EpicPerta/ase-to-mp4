import json
from pathlib import Path
import tkinter as tk
from tkinter import filedialog




def requestAsepriteWindow() -> Path:
  root = tk.Tk()
  root.withdraw() 
  root.attributes("-topmost", True)  

  path_str = filedialog.askopenfilename(
      title="Select Aseprite executable",
      filetypes=[("Aseprite executable", "*.exe"), ("All files", "*.*")],
  )
  root.destroy()

  if not path_str:
    raise FileNotFoundError("An Aseprite executable was not found.")

  return Path(path_str)



#Tries to gather Path if it exists from the config.json
#If it was not found or it is unable to access it will invoke requestAsepriteWindow()
def getAsepritePath(config_path) -> Path:

    #Attempt to get it from config.json
  if config_path.exists():
    try:
      data = json.loads(config_path.read_text(encoding="utf-8"))
      savedPath = Path(data.get("aseprite_path", ""))
      if savedPath.is_file():
        return savedPath
    except Exception:
      pass

      #Request for executable to the user
  selected = requestAsepriteWindow()
  config_path.write_text(
      json.dumps({"aseprite_path": str(selected)}, indent=2),
      encoding="utf-8",
  )
  return selected