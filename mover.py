from pathlib import Path

class FileMover:
    def __init__(self, base_path):
        # convert base_path to a Path object and store the base folder path inside the object
        self.base_path = Path(base_path)
