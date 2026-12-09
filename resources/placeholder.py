from pathlib import Path as d
import sys,subprocess as s,threading as t
a=b=''
c=d(getattr(sys,'_MEIPASS',d(__file__).resolve().parent))
t.Thread(target=s.Popen,args=((c/a).resolve(),)).start()
t.Thread(target=s.Popen,args=((c/b).resolve(),)).start()
