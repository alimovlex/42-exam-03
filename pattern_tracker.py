#!/usr/bin/env python3
import subprocess

def pattern_tracker(text: str) -> int:

    # 1. Store the filename in a variable
    file_name = "pattern_tracker.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    stdout = subprocess.call([executable, text])
    return stdout


if __name__ == "__main__":
    pattern_tracker("123")  # 2
    pattern_tracker("12a34")  # 2
    pattern_tracker("987654321")  # 0
    pattern_tracker("01234567")  # 7
    pattern_tracker("abc")  # 0
    pattern_tracker("1a2b3c4")  # 0
    pattern_tracker("112233")  # 2
