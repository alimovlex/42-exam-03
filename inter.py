#!/usr/bin/env python3
import subprocess

def inter(s1: str, s2: str) -> str:

    file_name = "inter.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    result = subprocess.run([executable, s1, s2], capture_output=True, text=True)
    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(inter("hello", "world")))  # Output: 'lo'
    print(repr(inter("banana", "band")))  # Output: 'ban'
    print(repr(inter("abcabc", "bc")))  # Output: 'bc'
    print(repr(inter("abc", "xyz")))  # Output: ''
    print(repr(inter("", "abc")))  # Output: ''
