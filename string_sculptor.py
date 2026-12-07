#!/usr/bin/env python3
import subprocess

def string_sculptor(text: str) -> str:

    file_name = "string_sculptor.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    result = subprocess.run([executable, text], capture_output=True, text=True)
    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(string_sculptor("hello")))  # Output: 'hElLo'
    print(repr(string_sculptor("Hello World")))  # Output: 'hElLo wOrLd'
    print(repr(string_sculptor("abc123def")))  # Output: 'aBc123DeF'
    print(repr(string_sculptor("Python3.9!")))  # Output: 'pYtHoN3.9!'
    print(repr(string_sculptor("")))  # Output: ''
