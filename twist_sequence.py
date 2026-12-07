#!/usr/bin/env python3
import subprocess

def twist_sequence(arr: list[int], k: int) -> list[int]:

    file_name = "twist_sequence.cpp"
    executable = "./a.out"
    compiler = "clang++"

    subprocess.call([compiler, file_name])
    cmd_args = [executable, str(len(arr)), str(k)] + [str(x) for x in arr]
    result = subprocess.run(cmd_args, capture_output=True, text=True)

    stdout = result.stdout.split()
    return [int(x) for x in stdout]


if __name__ == "__main__":
    print(twist_sequence([1, 2, 3, 4, 5], 2))  # Output: [4, 5, 1, 2, 3]
    print(twist_sequence([1, 2, 3], 1))  # Output: [3, 1, 2]
    print(twist_sequence([1, 2, 3, 4], 0))  # Output: [1, 2, 3, 4]
    print(twist_sequence([1, 2, 3], 5))  # Output: [2, 3, 1]
    print(twist_sequence([], 3))  # Output: []
