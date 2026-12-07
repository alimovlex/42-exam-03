#!/usr/bin/env python3
import subprocess

def bracket_validator(s: str) -> bool:
    # Run the C program, pass the string as a single argument
    file_name = "bracket_validator.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    stdout = subprocess.call([executable, s])
    # Exit code 0 => valid, non‑zero => invalid
    return stdout == 0


if __name__ == "__main__":
    print(bracket_validator("()"))  # True
    print(bracket_validator("()[]{}"))  # True
    print(bracket_validator("(]"))  # False
    print(bracket_validator("([)]"))  # False
    print(bracket_validator("{[]}"))  # True
    print(bracket_validator("hello(world)"))  # True
    print(bracket_validator("((())"))  # False
    print(bracket_validator(""))  # True
