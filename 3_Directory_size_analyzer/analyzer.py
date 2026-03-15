from pathlib import Path
import argparse


def get_folder_size(path):
    total = 0 
    for file in path.rglob("*"):
        if file.is_file():
            total += file.stat().st_size
    
    return total

def format_size(size):
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024

def analyze(root):
    folders = []
    files = []

    print(f"\nAnalyzing: {root}\n")

    for item in root.iterdir():
        if item.is_dir():
            size = get_folder_size(item)
            folders.append((item.name, size))
        
        elif item.is_file():
            size = item.stat().st_size
            files.append((item.name, size))

    folders.sort(key=lambda x: x[1], reverse=True)
    files.sort(key=lambda x: x[1], reverse=True)

    print("Folders")
    print("----------------")
    for name, size in folders:
        print(f"{name:<15} {format_size(size)}")

    print("\nFiles")
    print("----------------")
    for name, size in files:
        print(f"{name:<15} {format_size(size)}")

def main():
    # # Parser to take in argument from cmd
    # parser = argparse.ArgumentParser(description="Directory size analyzer")
    # parser.add_argument("path", help="Path to directory to analyze", default=".")
    
    # cmd_args = parser.parse_args()
    # root = Path(cmd_args.path)
    print("---Directory size analyzer---")
    root = Path(input("Directory path: "))
    
    analyze(root)
    
    input("\nAnalyze is complete, please press ENTER to exit ")

if __name__ == "__main__":
    main()