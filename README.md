# Kesaro-python

A script for injecting an executable to other executable.

# Disclaimer

> Information and code provided on this repository are for educational purposes only. **THIS PROJECT WAS ONLY MADE FOR MAKING A EXECUTABLE RUN THREADLY WITH ANOTHER EXECUTABLE.**
> **THIS WAS NOT MADE FOR MALWARE**

> Executables that're gonna be joined need to be from the same os it is ran (macho with macho only on macos, elf with elf only on linux & PE with PE only on windows)

# Installation

For now, this is windows, linux & macos (untested) only software. You can install it with:
```
git clone https://github.com/i-am-new-blip/kesaro-python
cd kesaro-python
pip install -r requirements.txt
```

# Command

`python3 main.py SOURCE TARGET` - inject your executable (SOURCE) into any other executable (TARGET)<br />
> executables must be from same platform it is being run, macos only injects macho into macho (is that the correct name?), etc

# Example

### I prepared simple program printing elements from "for" loop for demonstration
It can be whatever payload you want to use. It's best to use executable that is running in background.

<img src="https://user-images.githubusercontent.com/44233157/175880994-af80b20a-bae4-4098-8fed-95e79ff958b7.gif" />

### For my target file, I will use VirtualBox Installer. Sorry Oracle... just for demonstration.
It can be any executable working for Windows.

<img src="https://user-images.githubusercontent.com/44233157/175882173-adf18d54-2422-4009-b823-7e45662ba62f.gif" />

### Injecting payload

Now, showtime. Execute command `python3 main.py main.exe virtualbox.exe` and software will automatically join files together.

### Output file

I renamed output file to VBox-Setup.exe. Remember, if Windows will throw you errors on file execution, just rename it. Look, both files are executed together (packed in VBox-Setup.exe).

<img src="https://user-images.githubusercontent.com/44233157/175884323-39a8f440-596c-4e99-887c-65b4716efc0d.gif" />

All properties were also cloned.

<img src="https://user-images.githubusercontent.com/44233157/175885091-6985fe6f-06e4-41a4-b267-f0ca30f9364b.JPG" />

# ToDo
- [x] Command Line Interface
- [ ] Improve documentation
- [ ] Test Linux compatibility
- [ ] Test macOS compatibility
