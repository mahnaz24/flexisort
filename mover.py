from pathlib import Path
import shutil

class FileMover:
    def __init__(self, base_path):
        # store base folder path as a Path object
        self.base_path = Path(base_path)
        
    def move_file(self, file_name, category):
        source_file_path = self.base_path / file_name
        # defining the destination folder path
        target_folder_path = self.base_path / category
        if not target_folder_path.exists():
            target_folder_path.mkdir() # create the target folder if it doesn't exist
        target_file_path = target_folder_path / file_name

        shutil.move(source_file_path , target_file_path)

