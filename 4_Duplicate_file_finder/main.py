import hashlib
from pathlib import Path


def file_hash(path):
    with open(path, 'rb') as f:
        data = f.read()
    return hashlib.md5(data).hexdigest()

def main():
    root = Path(input("Folder path: "))
    
    files = []

    for item in root.rglob("*"):
        if item.is_file():
            files.append(item)

    duplicates = {}

    for item in files:
        h = file_hash(item)
        duplicates.setdefault(h, []).append(item)
    
    for _, files in duplicates.items():
        if len(files) > 1:
            print("\n Duplicates: ")

            for f in files: 
                print(f)
    
    input("\nAnalyze is complete, please press ENTER to exit ")

if __name__ == "__main__":
    main()