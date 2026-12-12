from injector import inject
from pathlib import Path
from pathlib import Path
import os, sys

def detect(file):
    magic = Path(file).read_bytes()[:4]
    if magic[:2] == b'MZ': return 1
    if magic == b'\x7fELF': return 2
    if magic in (b'\xfe\xed\xfa\xce', b'\xce\xfa\xed\xfe',
                 b'\xfe\xed\xfa\xcf', b'\xcf\xfa\xed\xfe',
                 b'\xca\xfe\xba\xbe', b'\xca\xfe\xba\xbf'):
        return 3
def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} [source program] [target program]")
        return 1

    source, target = sys.argv[1:]

    if not (os.path.isfile(source) and os.path.isfile(target)):
        print("One of the files doesn't exist.")
        return 1

    detected_source = detect(source)
    if detected_source != detect(target):
        print("File signatures don't match")
        return 1
        
    try:
        inject(source, target,input("(Y/n) Clone target's properties? ").lower()=='y' if os.name=='nt' else False)
        print('injected')
    except Exception as error:
        print('-\n' + str(error) + '\n-')
        return 1

    return 0

if __name__ == '__main__':
    sys.exit(main())
