from scanner import scan_folder
from organizer import get_file_extension , categorize_file

path = "C:/Users/mahna/Downloads/2 Schuljahr/Python/Test_FlexiSort"
files = scan_folder(path)
print(files)

for file in files:
    ext = get_file_extension(file)
    category = categorize_file(ext)
    print(ext)
    print(category)