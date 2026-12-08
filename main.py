from resources.injector import *
from resources.file_manager import *
from resources.properties_manager import *
from resources.get_help import *

while True:
    command = input('\n > ').strip()
    command = command.split()

    if command[0] == 'inject':
        if len(command) != 4:
            print(get_help('inject'))
        else:
            injected_file = get_manual_path('Injected file', '.exe') if command[1] == '?' else command[1]
            target_file = get_manual_path('Target file', '.exe') if command[3] == '?' else command[3]
            if os.path.isfile(injected_file) and os.path.isfile(target_file):
                properties = True if input('(Y/n) Do you want to clone all original file\'s properties? ').lower() == 'y' else False
                try:
                    inject(injected_file, target_file, properties)
                except Exception as error:
                    print('-\n' + str(error) + '\n-')

            else:
                print('One of provided files does not exist.')

    elif command[0] == 'clear':
        print(end='\033[2J\033[H')
