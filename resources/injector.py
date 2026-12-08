from resources.properties_manager import *
from resources.file_manager import *
from pathlib import Path
import shutil, subprocess, os

def inject(file_to_inject, target_file, clone_properties):
    shutil.rmtree('cached_files', ignore_errors=True)
    shutil.rmtree('temporary_files', ignore_errors=True)
    os.mkdir('cached_files')
    os.mkdir('temporary_files')

    if clone_properties:
        clone_file_properties(target_file)

    if os.path.isfile(file_to_inject) and os.path.isfile(target_file):
        shutil.copy2(file_to_inject, 'cached_files/inject.exe')
        shutil.copy2(target_file, 'cached_files/target.exe')

        with open('resources/file_loaders/placeholder.py') as placeholder, open('temporary_files/file_loader.py', 'w') as loader:
            loader.write(placeholder.read().replace("a=b=''","a,b='cached_files/inject.exe','cached_files/target.exe'"))

        args = ['pyinstaller', '-F', '-w']
        if clone_properties: args.extend(['--version-file', "temporary_files/version.txt"])
        subprocess.run(args + ['--add-data', 'cached_files/inject.exe;cached_files', '--add-data', 'cached_files/target.exe;cached_files', '--icon', 
                               'cached_files/target.exe', 'temporary_files/file_loader.py']
                      ,check=True)

        Path("file.spec").unlink(missing_ok=True)
        shutil.rmtree("__pycache__", ignore_errors=True)
        shutil.rmtree("build", ignore_errors=True)
        shutil.rmtree("cached_files", ignore_errors=True)
        shutil.rmtree("temporary_files", ignore_errors=True)
        
        shutil.move(os.path.join('dist','file_loader.exe'),f'{Path(target_file).stem}_output.exe')
        shutil.rmtree('dist', ignore_errors=True)
        
        print('\x1b[2J\x1b[HFile building finished.')
