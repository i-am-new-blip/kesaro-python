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
> executables must be from same platform it is being run, macos only injects macho into macho, etc

# Example

### I used Linux's builtin pwd (/usr/bin/pwd)
It can be whatever payload you want to use.

```
❯ pwd
/home/davi/python/kesaro-python
```

### For my target file, I will use uname (/usr/bin/uname).
It can be any executable (as long is same format as payload)

```
❯ uname -a
Linux fedora 7.2.11-300.fc45.x86_64 #1 SMP PREEMPT_DYNAMIC Thu Oct 15 17:29:26 UTC 2026 x86_64 GNU/Linux
```

### Injecting payload

Now, showtime. Execute command `python main.py /usr/bin/pwd /usr/bin/uname` and software will automatically join files together.

### Output file

I renamed output file to `mishigan`. Look, both files are executed together (packed in `mishigan`).

```
❯ ./mishigan 
/home/davi/python/kesaro-python  
Linux
```

All properties are cloned on windows as on here VV

<img src="https://user-images.githubusercontent.com/44233157/175885091-6985fe6f-06e4-41a4-b267-f0ca30f9364b.JPG" />

# ToDo
- [x] Command Line Interface
- [x] Test Linux compatibility
- [x] Improve documentation
- [ ] Test macOS compatibility
