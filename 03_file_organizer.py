"""Intermediate Python project: Organize a folder by file extension.
Run: python 03_file_organizer.py
Enter a folder path when prompted. A dry-run preview is shown first.
"""
from pathlib import Path
import shutil

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi"},
    "Audio": {".mp3", ".wav", ".aac", ".flac"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c"},
}

def category_for(file_path):
    for category, extensions in CATEGORIES.items():
        if file_path.suffix.lower() in extensions:
            return category
    return "Other"

def unique_destination(path):
    """Avoid overwriting an existing file by adding a number to its name."""
    if not path.exists():
        return path
    counter = 1
    while True:
        candidate = path.with_name(f"{path.stem}_{counter}{path.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1

def organize(folder):
    files = [p for p in folder.iterdir() if p.is_file()]
    if not files:
        print("No files found in this folder.")
        return

    plan = [(source, folder / category_for(source) / source.name) for source in files]
    print("\nFiles to be moved:")
    for source, destination in plan:
        print(f"{source.name}  ->  {destination.parent.name}/")

    confirm = input("\nProceed? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled. No files were moved.")
        return

    moved = 0
    for source, destination in plan:
        destination.parent.mkdir(exist_ok=True)
        destination = unique_destination(destination)
        shutil.move(str(source), str(destination))
        moved += 1
    print(f"Done. Organized {moved} file(s).")

def main():
    raw_path = input("Enter folder path to organize: ").strip().strip('"')
    folder = Path(raw_path).expanduser()
    if not folder.exists() or not folder.is_dir():
        print("That folder does not exist. Please check the path.")
        return
    organize(folder)

if __name__ == "__main__":
    main()
