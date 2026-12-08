from resources.injector import *
from resources.properties_manager import *
from resources.get_help import *

from tkinter import Tk, filedialog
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
            print(get_help('inject'))
        else:
            injected_file = get_manual_path('Injected file', '.exe') if command[1] == '?' else command[1]
            target_file = get_manual_path('Target file', '.exe') if command[3] == '?' else command[3]
            if os.path.isfile(injected_file) and os.path.isfile(target_file):
                properties = input('(Y/n) Do you want to clone all original file\'s properties? ').lower() == 'y'
                try:
                    inject(injected_file, target_file, properties)
                except Exception as error:
                    print('-\n' + str(error) + '\n-')

            else:
                print('One of provided files does not exist.')

    elif command[0] == 'clear':
        print(end='\033[2J\033[H')
