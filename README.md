# Kesaro-python

A script for injecting a executable to any other executable.

# Disclaimer

> Information and code provided on this repository are for educational purposes only. **THIS PROJECT WAS ONLY MADE FOR MAKING A EXECUTABLE RUN THREADLY WITH ANOTHER EXECUTABLE.**
> **THIS WAS NOT MADE FOR MALWARE**

# Installation

For now, this is windows & linux only software. You can install it with:
```
git clone https://github.com/i-am-new-blip/kesaro-python
pip install -r requirements.txt
python main.py
```

# Command

`file SOURCE TARGET` - inject your executable (SOURCE) into any other executable (TARGET)<br />

# Example

### I prepared simple program printing elements from "for" loop for demonstration
It can be whatever payload you want to use. It's best to use executable that is running in background.

<img src="https://user-images.githubusercontent.com/44233157/175880994-af80b20a-bae4-4098-8fed-95e79ff958b7.gif" />

### For my target file, I will use VirtualBox Installer. Sorry Oracle... just for demonstration.
It can be any executable working for Windows.

<img src="https://user-images.githubusercontent.com/44233157/175882173-adf18d54-2422-4009-b823-7e45662ba62f.gif" />

### Injecting payload

Now, showtime. Execute command `inject main.exe > virtualbox.exe` and software will automatically compile files together.

### Output file

I renamed output file to VBox-Setup.exe. Remember, if Windows will throw you errors on file execution, just rename it. Look, both files are executed together (packed in VBox-Setup.exe).

<img src="https://user-images.githubusercontent.com/44233157/175884323-39a8f440-596c-4e99-887c-65b4716efc0d.gif" />

All properties were also cloned.

<img src="https://user-images.githubusercontent.com/44233157/175885091-6985fe6f-06e4-41a4-b267-f0ca30f9364b.JPG" />

# ToDo
❌ software compatibility with linux (**In the work**)      
❌ Command Line Interface  
❌ Preset maker for injecting Python source code directly to target file  
