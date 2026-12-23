"""
Sorter: A utility script to sort files by creation date, organize directories, and create ZIP archives.
"""

import shutil
from pathlib import Path
from datetime import datetime

def sort_by_creation_date(target_directory: str):
    base_dir = Path(target_directory)
    for file_path in base_dir.iterdir():
        if file_path.is_file():
            creation_time = file_path.stat().st_ctime
            date_folder_name = datetime.fromtimestamp(creation_time).strftime("%Y-%m")
            
            target_folder = base_dir / date_folder_name
            target_folder.mkdir(exist_ok=True)
            
            destination = target_folder / file_path.name
            shutil.move(str(file_path), str(destination))
            print(f"Sorted: {file_path.name} -> {date_folder_name}/")

if __name__ == "__main__":
    print("Sorter utility ready.")
