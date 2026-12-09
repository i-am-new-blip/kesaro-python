import shutil, subprocess, tempfile, os
if os.name=='nt': 
    from props_manager import clone_file_props
from pathlib import Path

def inject(s,t,clone):
    if all(map(Path.is_file,map(Path,(s,t)))):return
        
    with tempfile.TemporaryDirectory() as dir:
        dir=Path(dir)
        
        if clone:clone_file_properties(t,dir)

        with open('placeholder.py') as p, open(dir/'loader.py','w')as l:
            l.write(p.read().replace("a=b=''",f"a,b='a/a','a/b'"))
            
        args = 'pyinstaller -F -w'.split()
        if clone:args.extend(['--version-file',str(dir/'v')])
        subprocess.run(args+['--add-data',f'{s};a/a','--add-data',f'{t};a/b','--icon',t,str(dir/'loader.py')],check=True)
    
    Path("file.spec").unlink(missing_ok=True)
    shutil.rmtree("__pycache__", ignore_errors=True)
    shutil.rmtree("build", ignore_errors=True)
    
    shutil.move(Path('dist')/('loader.exe'if os.name=='nt'else'loader'),Path(t).stem + '_output')
    shutil.rmtree('dist', ignore_errors=True)
    
    print('\x1b[2J\x1b[HBuilding finished.')
