#!/usr/bin/env python3
import subprocess
import os
import pathlib

c_code = r"""
#include <stdio.h>

int main(int argc, char **argv)
{
    while(*++argv)
        printf("%s\n", *argv);
    return 0;
}
"""

file_name = "main.c"
compiler = "clang "
executable = "./a.out "
argv = "1 2 3 4 5 6"

pathlib.Path(file_name).write_text(c_code)
os.system(compiler + file_name)
a_out = subprocess.getoutput(executable + argv)
print(a_out.split())

# subprocess.run(["bash", "-c", "cat > main.c"], input=c_file, text=True)
#with open("main.c", "w") as file:
#    file.write(c_file)
#subprocess.run(["clang", "main.c"])
#a_out = subprocess.run(["./a.out", "1", "-1", "42", "1 -1 0 42"])
