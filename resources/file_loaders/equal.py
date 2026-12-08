from pathlib import Path as d
import sys,subprocess,threading
a=b==''
c=d(getattr(sys,'_MEIPASS',d(__file__).resolve().parent))
threading.Thread(target=subprocess.Popen,args=((c/a).resolve(),)).start()
threading.Thread(target=subprocess.Popen,args=((c/b).resolve(),)).start()
