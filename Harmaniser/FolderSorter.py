
class FolderSorter:
    def __init__(self, folder_contents : list):
        self.folder_contents = folder_contents

    def sort_by_extension(self):
            folder_ref = {"folder": []}
            for item in self.folder_contents:
                if item.is_file() and not item.name.startswith('.'):
                    ext = item.suffix[1:].lower()
                    if ext not in folder_ref:
                        folder_ref[ext] = []
                    folder_ref[ext].append(item.name)
                else:
                    folder_ref["folder"].append(item.name)

                
            return folder_ref
