#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = """
#include <cctype>
#include <iostream>
#include <string>
#include <algorithm>

void ft_string_sculptor(std::string str)
{
    int letters = 0;

	std::for_each(str.begin(), str.end(), [&letters](char &ch)
	{
        const unsigned char uc = ch;
        if (std::isalpha(uc))
        {
            if (letters % 2)
                ch = std::toupper(uc);
            else
                ch = std::tolower(uc);
            letters++;
        }
    });
    std::cout << str;
}

int main(int argc, char **argv)
{
    if (argc != 2)
        return 0;
    else
    {
        std::string str = *++argv;
        ft_string_sculptor(str);
        return 0;
    }
}

"""

def string_sculptor(text: str) -> str:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, file_name])
    result = subprocess.run([executable, text], capture_output=True, text=True)
    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(string_sculptor("hello")))  # Output: 'hElLo'
    print(repr(string_sculptor("Hello World")))  # Output: 'hElLo wOrLd'
    print(repr(string_sculptor("abc123def")))  # Output: 'aBc123DeF'
    print(repr(string_sculptor("Python3.9!")))  # Output: 'pYtHoN3.9!'
    print(repr(string_sculptor("")))  # Output: ''
