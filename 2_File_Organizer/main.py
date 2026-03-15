from pathlib import Path
import shutil
# insert origin path
ORIGIN_FILE_PATH = Path("")
# insert destination path
DESTINATION_PATH = Path("")

FILE_TYPES = {
      "Images": [".png", ".jpg", ".jpeg", ".gif"],
      "Documents": [".pdf", ".docx", ".txt"],
      "Models": [".stl", ".obj"],
      "Videos": [".mp4", ".mkv"],
}

def move(file,category):
      destination = DESTINATION_PATH / category
      destination.mkdir(exist_ok=True)
      shutil.move(file, destination / file.name)

def main():
      for file in ORIGIN_FILE_PATH.iterdir():
            ext = file.suffix.lower()

            for category, extention in FILE_TYPES.items():
                  if ext in extention:
                        print(file.name, "->", category)
                        move(file,category) 
      print("Done")


if __name__ == "__main__":
    main()  