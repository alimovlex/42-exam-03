#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code= r"""
#include <algorithm>
#include <cctype>
#include <functional>
#include <iostream>
#include <string>

char ft_shift_char(unsigned char c, int shift)
{
    if (std::isupper(c))
        return 'A' + (c - 'A' + shift) % 26;
    if (std::islower(c))
        return 'a' + (c - 'a' + shift) % 26;
    return c;
}

void ft_whisper_cipher(std::string &str, int &shift)
{
    shift = (shift % 26 + 26) % 26; // also handles negative shifts

    std::transform(str.begin(), str.end(), str.begin(),
                   std::bind(ft_shift_char, std::placeholders::_1, shift));

    std::cout << str;
}

int main(int argc, char **argv)
{
    if (argc < 3)
        return 0;
    else
    {
        std::string str = *++argv;
        int number = std::stoi(*++argv);
        ft_whisper_cipher(str, number);
        return 0;
    }
}
"""

def whisper_cipher(text: str, shift: int) -> str:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"

    pathlib.Path(file_name).write_text(cpp_code);
    subprocess.call([compiler, file_name])
    result = subprocess.run(
        [executable, text, str(shift)], capture_output=True, text=True
    )

    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(whisper_cipher("hello", 3)))  # Output: 'khoor'
    print(repr(whisper_cipher("Hello World!", 1)))  # Output: 'Ifmmp Xpsme!'
    print(repr(whisper_cipher("xyz", 3)))  # Output: 'abc'
    print(repr(whisper_cipher("ABC123def", 5)))  # Output: 'FGH123ijk'
    print(repr(whisper_cipher("", 10)))  # Output: ''
    print(repr(whisper_cipher("abc", -3)))  # Output: 'xyz'
