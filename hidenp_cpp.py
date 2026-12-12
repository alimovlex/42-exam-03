#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code="""
#include <iostream>

int ft_hidenp(std::string &s1, std::string &s2)
{
    auto it_s1 = s1.begin(), it_s2 = s2.begin();

    while (it_s2 != s2.end() && it_s1 != s1.end())
    {
        if (*it_s1 == *it_s2)
            it_s1++;
        it_s2++;
    }

    // Check if s1's iterator reached the end
    if (it_s1 == s1.end())
        return 1;
    else
        return 0;
}

int main(int argc, char **argv)
{
    if (argc != 3)
        return 0;
    else
    {
        std::string s1 = *++argv;
        std::string s2 = *++argv;
        int status = ft_hidenp(s1, s2);
        return status;
    }
    return 0;
}
"""

def hidenp(small: str, big: str) -> bool:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, file_name])
    result = subprocess.run([executable, small, big])
    returncode = result.returncode
    return returncode == 1


if __name__ == "__main__":
    print(hidenp("abc", "a1b2c3"))  # Output: True
    print(hidenp("ace", "abcde"))  # Output: True
    print(hidenp("aec", "abcde"))  # Output: False
    print(hidenp("", "abc"))  # Output: True
    print(hidenp("abc", "ab"))  # Output: False
    print(hidenp("aaaa", "aaa"))  # Output: False
    print(hidenp("sing", "subsequence testing"))  # Output: True
