#!/usr/bin/env python3
import subprocess

def echo_validator(text: str) -> bool:

    file_name = "echo_validator.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    stdout = subprocess.call([executable, text])
    return stdout == 1


if __name__ == "__main__":
    print(echo_validator("racecar"))  # True
    print(echo_validator("A man a plan a canal Panama"))  # True
    print(echo_validator("race a car"))  # False
    print(echo_validator("Was it a car or a cat I saw"))  # True
    print(echo_validator("hello"))  # False
    print(echo_validator("Madam Im Adam"))  # True
    print(echo_validator(""))  # False
