import tkinter as tk

class FlexiSortApp:
    def __init__(self,root):
        self.root = root
        self.root.title("FlexiSort")
        self.root.geometry("400x300")

    def create_widgets(self):
        # create  label widget in the main window
        self.label_title = tk.Label(self.root, text = "Welcome to FlexiSort!", font=("Arial", 16))
        self.label_title.pack()

    def run_app(self):
        root = tk.TK() # Create the main Tkinter window object
        app = FlexiSortApp(root) # Create the application object and connect it to the main window
        root.mainloop() # Start the Tkinter event loop and keep the window open