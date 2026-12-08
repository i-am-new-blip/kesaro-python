from resources.injector import inject
import os, sys

while True:
    command = input('\n > ').strip().split()

    if command[0] == 'inject':
        if len(command) != 3:
            print("Usage: inject payload.exe target.exe\n[WARNING] Keep in mind that the payload.exe and target.exe can have any name but they can't be spaced and they should be in this folder")
        else:
            injected_file, target_file = command[1:]
            if os.path.isfile(injected_file) and os.path.isfile(target_file):
                try:
                    inject(injected_file, target_file, input("(Y/n) Clone all target file's properties? ").lower() == 'y')
                except Exception as error:
                    print('-\n' + str(error) + '\n-')

            else:
                print('One of the files doesn't exist.')
