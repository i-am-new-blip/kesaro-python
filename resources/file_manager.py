from tkinter import Tk, filedialog
def get_manual_path(message, extension):
    root = Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    open_dir = filedialog.askopenfilename(filetypes=[(message, extension)])
    root.destroy()
    return open_dir
