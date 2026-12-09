from injector import inject
import os, sys

def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} input.exe output.exe")
        return 1

    source, target = sys.argv[1:]

    if not (os.path.isfile(source) and os.path.isfile(target)):
        print("One of the files doesn't exist.")
        return 1
        
    try:
        inject(source, target, input("(Y/n) Clone all target file's properties? ").lower() == 'y')
    except Exception as error:
        print('-\n' + str(error) + '\n-')
        return 1

    return 0

if __name__ == '__main__':
    sys.exit(main())
