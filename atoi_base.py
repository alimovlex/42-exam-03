#!/usr/bin/env python3
import subprocess

def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    file_name = "atoi_base.cpp"
    compiler = "clang++"
    executable = "./a.out"

    subprocess.call([compiler, file_name])
    result = subprocess.run([executable, number, str(from_base), str(to_base)], capture_output=True, text=True)
    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(number_base_converter("1010", 2, 10))  # Expected: "10"
    print(number_base_converter("FF", 16, 10))  # Expected: "255"
    print(number_base_converter("255", 10, 16))  # Expected: "FF"
    print(number_base_converter("123", 10, 2))  # Expected: "1111011"
    print(number_base_converter("Z", 36, 10))  # Expected: "35"
    print(number_base_converter("35", 10, 36))  # Expected: "Z"
    print(number_base_converter("123", 1, 10))  # Expected: "ERROR"
    print(number_base_converter("G", 16, 10))  # Expected: "ERROR"
    print(
        number_base_converter("  \t-1010", 2, 10)
    )  # Expected: "-10" (Testing the atoi_base robustness!)
