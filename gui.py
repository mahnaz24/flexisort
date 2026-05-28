import tkinter as tk
from tkinter import filedialog
from scanner import scan_folder
from mover import FileMover
from organizer import get_file_extension , categorize_file

class FlexiSortApp:
    def __init__(self,root):
        self.root = root
        self.root.title("FlexiSort - Smart File Organizer")
        self.root.geometry("700x500")
        self.create_widgets()

    def create_widgets(self):
       
        # create  frame for header
        header_frame =tk.Frame(self.root, bg="#eaf2ff")
        header_frame.pack(fill=tk.X)
        # create  frame for image
        image_frame = tk.Frame(header_frame, bg="#eaf2ff")
        image_frame.pack(side=tk.LEFT, pady=(0,10), padx=(10,10))

        # create  frame for text
        text_frame = tk.Frame(header_frame, bg="#eaf2ff")
        text_frame.pack(side=tk.LEFT)
         # create control frame for buttons
        control_frame = tk.Frame(self.root)
        control_frame.pack()

        # create image object
        self.logo_image = tk.PhotoImage(file="logo.png")  # Load your logo image here
        self.logo_image = self.logo_image.subsample(16, 16)  # Resize the image to fit the header
        self.label_image = tk.Label(image_frame, image=self.logo_image, bg="#eaf2ff")
        self.label_image.pack(anchor=tk.W, side=tk.LEFT)

        # create  label widget in the main window
        self.label_app_name = tk.Label(text_frame, text = "FlexiSort",fg="darkblue",  bg="#eaf2ff",justify="left",font=("Arial", 20, "bold"))
        self.label_app_name.pack(anchor=tk.W)

        self.label_subtitle = tk.Label(text_frame, text = "Smart File Organizer",fg="blue", bg="#eaf2ff",justify="left",font=("Arial", 12, "italic"))
        self.label_subtitle.pack(anchor=tk.W)

        self.label_description = tk.Label(text_frame, text ="Select a folder to organize your files automatically.", bg="#eaf2ff",fg="#333333",justify="left" ,font=("Arial", 10))
        self.label_description.pack(anchor=tk.W)

        # create button to select folder
        self.button_select_folder = tk.Button(control_frame, text="📁 Select Folder", bg="LightSkyBlue", fg="white", font=("Arial", 12,"bold"), width=30 ,cursor="hand2", command=self.select_folder)
        self.button_select_folder.pack(pady=(10,20))

        #create a frame to display the selected dolder path
        self.folder_info_frame = tk.Frame(self.root)
        self.folder_info_frame.pack(fill=tk.X, padx=30, pady=(0,10))
        #crate a label for the selected folder title
        label_folder_title = tk.Label(self.folder_info_frame, text="Selected Folder:", font=("Arial",10, "bold"))
        label_folder_title.pack(anchor="w", padx=(5,0), pady=(10,0))

        # create a dynamic label to display the selected folder path
        self.label_folder_path = tk.Label(self.folder_info_frame, text="", font=("Arial", 10), bg="#ecfdf5", fg="darkgreen" ,width=60,anchor="w",bd=1, relief="sunken",height=2)
        self.label_folder_path.pack(fill=tk.X,padx=5, pady=(10,0))

        # create actions frame
        self.actions_frame = tk.Frame(self.root)
        self.actions_frame.pack()
        # create button to start organizing files
        self.button_organize_files = tk.Button(self.actions_frame, text="📁 Organize Files", bg="#10b981", fg="white", font=("Arial", 12,"bold"), width=30 ,cursor="hand2", command=self.organize_files)
        self.button_organize_files.pack(pady=(10,20))

        # create frame for display results
        self.results_frame = tk.Frame(self.root, bd=1, relief="sunken")
        self.results_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=(5,10))

        # Create a label for the results section title
        label_results_title = tk.Label(self.results_frame, text="Results", font=("Arial", 10, "bold"))
        label_results_title.pack(anchor="w", padx=(5,0), pady=(10,10))

        # Create a text box to show operation results
        self.text_results = tk.Text(self.results_frame, font=("Arial", 10), width=60, bd=1, relief="raised")
        self.text_results.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0,10))
    
    def select_folder(self):
        # This method will be called when the "Select Folder" button is clicked
        path = filedialog.askdirectory(
            title="Select a Folder",
            mustexist=True  # Ensure selected folder already exists
        )
        if path:
            self.selected_folder = path
            self.label_folder_path.config(text=path)
    
    def organize_files(self):
        # This method will be called when the organize button is clicked
        #  check if a folder has been selected
        if not hasattr(self, 'selected_folder'):
            # delete previous results if any
            self.text_results.delete("1.0", tk.END)
            # insert message to select a folder first
            self.text_results.insert(tk.END, "Please select a folder first.\n")
            return
        self.text_results.delete("1.0", tk.END)  # Clear previous results
         # scan files from the selected folder
        files = scan_folder(self.selected_folder)

        # create a FileMover object for the selected folder
        file_mover = FileMover(self.selected_folder)

        #
        for file in files:
            # get extension of the file
            extension = get_file_extension(file)
            # categorize the file based on its extention
            category = categorize_file(extension)
            # move the file to the category folder
            file_mover.move_file(file, category)
            # insert success message
            self.text_results.insert(tk.END, f"Moved '{file}' to '{category}' folder.\n")







root = tk.Tk() # Create the main Tkinter window object
app = FlexiSortApp(root) # Create the application object and connect it to the main window
root.mainloop() # Start the Tkinter event loop and keep the window open