#!/usr/bin/env python3
import subprocess

def string_permutation_checker(s1: str, s2: str) -> bool:

    file_name = "string_permutation_checker.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    stdout = subprocess.call([executable, s1, s2])
    return stdout == 1


if __name__ == "__main__":
    print(string_permutation_checker("abc", "bca"))  # Output: True
    print(string_permutation_checker("abc", "def"))  # Output: False
    print(string_permutation_checker("listen", "silent"))  # Output: True
    print(string_permutation_checker("hello", "bello"))  # Output: False
    print(string_permutation_checker("", ""))  # Output: True
    print(string_permutation_checker("a", ""))  # Output: False
    print(string_permutation_checker("Abc", "abc"))  # Output: False
    print(string_permutation_checker("a gentleman", "elegant man"))  # Output: True
