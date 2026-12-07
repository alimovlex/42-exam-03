#!/usr/bin/env python3
import subprocess

def anagram(s1: str, s2: str) -> bool:

    file_name = "anagram.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    stdout = subprocess.call([executable, s1, s2])
    return stdout == 1


if __name__ == "__main__":
    print(anagram("listen", "silent"))  # Output: True
    print(anagram("Triangle", "Integral"))  # Output: True
    print(anagram("Dormitory", "Dirty Room"))  # Output: True
    print(anagram("hello", "world"))  # Output: False
    print(anagram("", ""))  # Output: True
    print(anagram("abc", "abcc"))  # Output: False
