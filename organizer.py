import os

# Determine the file type based on the file extension
def get_file_extension(filename):
    _, ext = os.path.splitext(filename)
    ext = ext.lower()  # Convert extension to lowercase for uniformity
    return ext
# Determine the category of the file based on its extension
def categorize_file(ext):
    # Define lists of extensions for different categories
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
    document_extensions = ['.pdf', '.doc', '.docx', '.txt', '.xlsx']
    audio_extensions = ['.mp3', '.wav', '.aac', '.flac']
    video_extensions = ['.mp4', '.avi', '.mkv', '.mov']
    #  check if extension belongs to image types
    if ext in image_extensions:
        return 'Images'
    # check if extension belongs to document types
    elif ext in document_extensions:
        return 'Documents'
    elif ext in audio_extensions:
        return 'Audio'
    elif ext in video_extensions:
        return 'Videos'
    else:
        return 'Others'