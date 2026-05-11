from FolderOperations import FolderOperations
from FolderSorter import FolderSorter
import argparse

class Harmaniser:


    def __init__(self, folder_path: str):
        self.folder_path = folder_path
    
    def organise(self):

        folder_operations = FolderOperations(self.folder_path)
        contents = folder_operations.return_contents()
        folder_sorter = FolderSorter(contents)
        
        folder_ref = folder_sorter.sort_by_extension()
        print(f"Folder reference: {folder_ref}")    

        return folder_operations.organise_folder(folder_ref)
    


parser = argparse.ArgumentParser(description = "Organise files in a folder by their extensions.")
parser.add_argument("--folder_path", type =str, help ="/Users/krashagigupta/Downloads for example in macOS")
hm = Harmaniser(parser.parse_args().folder_path)
#usage: python Harmaniser.py --folder_path /Users/krashagigupta/Downloads
print(hm.organise())
