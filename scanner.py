import os # os module to interact with the operating system

def scan_folder(path):
    files_list = []
    # list only files in the path
    all_items = os.listdir(path)

    for item in all_items:
        if os.path.isfile(os.path.join(path, item)):
            files_list.append(item)
    # return the list of files
    return files_list