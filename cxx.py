#!/usr/bin/env python3
import subprocess
import os
import pathlib

c_code = r"""
#include <iostream>
#include <vector>
#include <string>

int main(int argc, char **argv)
{
    std::vector<std::string> args{};
    while(*++argv)
        args.push_back(*argv);
    for (auto &str: args)
        std::cout << " " << str;
    return 0;
}
"""

file_name = "main.cpp"
compiler = "clang++ "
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
