#!/usr/bin/env python3
import subprocess

def hidenp(small: str, big: str) -> bool:

    file_name = "hidenp.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    stdout = subprocess.call([executable, small, big])
    return stdout == 1


if __name__ == "__main__":
    print(hidenp("abc", "a1b2c3"))  # Output: True
    print(hidenp("ace", "abcde"))  # Output: True
    print(hidenp("aec", "abcde"))  # Output: False
    print(hidenp("", "abc"))  # Output: True
    print(hidenp("abc", "ab"))  # Output: False
    print(hidenp("aaaa", "aaa"))  # Output: False
    print(hidenp("sing", "subsequence testing"))  # Output: True
