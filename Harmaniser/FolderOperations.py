import os
import sys
import shutil
from pathlib import Path


class FolderOperations:
    def __init__(self,folder_path):
        self.folder_path = folder_path
        self.os = sys.platform
        self.contents = []

    
    def return_contents(self):
        path = Path(self.folder_path)
        items = path.iterdir()
        return items
    
    def organise_folder(self, folder_ref : dict):
        for key, value in folder_ref.items(): # for each 
            if key == "folder":
                print(f"Skipping folders: {value}")
                continue
            if key.startswith('.'):
                print(f"Skipping files without extension: {value}")
                continue
            else:
                mkdir_path = os.path.join(self.folder_path, key)
                if not os.path.exists(mkdir_path):
                    try:
                        print(f"Creating directory: {mkdir_path}")
                        os.mkdir(mkdir_path)
                    except OSError:
                        print(f"Error creating directory: {mkdir_path}")
                for item in value:
                    item_path = os.path.join(self.folder_path, item)
                    if os.path.exists(item_path):
                        shutil.move(item_path, mkdir_path)
        return self.folder_path
            
      


        



