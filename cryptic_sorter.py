#!/usr/bin/env python3
import subprocess

def cryptic_sorter(strings: list[str]) -> list[str]:
    if not strings:
        return []

    file_name = "cryptic_sorter.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    result = subprocess.run([executable] + strings, capture_output=True, text=True)
    output_lines = result.stdout.split("\n")

    if output_lines and output_lines[-1] == "":
        output_lines.pop()  # Removes trailing blank line caused by final \n

    return output_lines


if __name__ == "__main__":
    print(cryptic_sorter(["apple", "cat", "banana", "dog", "elephant"]))
    print(cryptic_sorter(["aaa", "bbb", "AAA", "BBB"]))
    print(cryptic_sorter(["hello", "world", "hi", "test"]))
