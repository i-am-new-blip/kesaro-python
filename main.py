from resources.injector import inject
from tkinter import Tk, filedialog
import os

def get_manual_path(message, extension):
    root = Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    open_dir = filedialog.askopenfilename(filetypes=[(message, extension)])
    root.destroy()
    return open_dir

while True:
    command = input('\n > ').strip().split()

    if command[0] == 'inject':
        if len(command) != 4:
            print("""Usage: inject payload.exe target.exe
[WARNING] Keep in mind that the payload.exe and target.exe can have any name but they can't be spaced and they should be in this folder""")
        else:
            injected_file = get_manual_path('Injected file', '.exe') if command[1] == '?' else command[1]
            target_file = get_manual_path('Target file', '.exe') if command[2] == '?' else command[3]
            if os.path.isfile(injected_file) and os.path.isfile(target_file):
                properties = input('(Y/n) Do you want to clone all original file\'s properties? ').lower() == 'y'
                try:
                    inject(injected_file, target_file, properties)
                except Exception as error:
                    print('-\n' + str(error) + '\n-')

            else:
                print('One of the files doesn't exist.')
