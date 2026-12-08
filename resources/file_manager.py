from shutil import copy2
from tkinter import Tk, filedialog

def generate_file_loader():
    with open('resources/file_loaders/equal.py') as equal, open('temporary_files/file_loader.py', 'w') as file_loader:
        file_loader.write(equal.read().replace("a=b=''","a,b='cached_files/inject.exe','cached_files/target.exe'"))

def get_manual_path(message, extension):
    root = Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    open_dir = filedialog.askopenfilename(filetypes=[(message, extension)])
    root.destroy()
    return open_dir
