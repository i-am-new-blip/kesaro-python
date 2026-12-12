import shutil, subprocess, tempfile, os
from pathlib import Path
if os.name=='nt': from props_manager import clone_file_props
k=os.pathsep
def inject(s,t,clone):
    if not all(map(Path.is_file,map(Path,(s,t)))):return
    with tempfile.TemporaryDirectory() as dir:
        dir=Path(dir)
        if clone:clone_file_properties(t,dir)
        shutil.copy2('placeholder.py',dir/'loader.py')
        shutil.copy2(s,dir/'a')
        shutil.copy2(t,dir/'b')
        args='pyinstaller -F -w'.split()
        if clone:args.extend(['--version-file',str(dir/'v')])
        subprocess.run(args+['--add-binary',f'{dir/"a"}{k}.','--add-binary',f'{dir/"b"}{k}.','--icon',t,str(dir/'loader.py')],check=True)
    Path("loader.spec").unlink(missing_ok=True)
    shutil.rmtree("__pycache__", ignore_errors=True)
    shutil.rmtree("build", ignore_errors=True)
    shutil.move(Path('dist')/('loader.exe'if os.name=='nt'else'loader'),Path(t).stem + '_output')
    shutil.rmtree('dist', ignore_errors=True)
    print('\x1b[2J\x1b[HBuilding finished.')
