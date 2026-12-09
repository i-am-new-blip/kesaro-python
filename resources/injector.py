from resources.properties_manager import clone_file_properties
from pathlib import Path
import shutil, subprocess, tempfile

def inject(s,t,clone):
    if all(map(Path.is_file,map(Path,(s,t)))):return
        
    with tempfile.TemporaryDirectory() as dir:
        dir=Path(dir)
        
        if clone:clone_file_properties(t,dir)
            
        with open('resources/placeholder.py') as p, open(dir/'l.py','w')as l:
            l.write(p.read().replace("a=b=''",f"a,b='a/a.exe','a/b.exe'"))
            
        args = 'pyinstaller -F -w'.split()
        if clone: args.extend(['--version-file',str(dir/'v')])
        subprocess.run(args+['--add-data',f'{s};a/a.exe','--add-data',f'{t};a/b.exe','--icon',t,str(dir/'l.py')],check=True)
    
    Path("file.spec").unlink(missing_ok=True)
    shutil.rmtree("__pycache__", ignore_errors=True)
    shutil.rmtree("build", ignore_errors=True)
    
    shutil.move(Path('dist')/'file_loader.exe',Path(t).stem + '_output.exe')
    shutil.rmtree('dist', ignore_errors=True)
    
    print('\x1b[2J\x1b[HBuilding finished.')
