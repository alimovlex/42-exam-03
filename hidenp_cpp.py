#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <algorithm>
#include <string>

int ft_hidenp(const std::string &s1, const std::string &s2)
{
    auto it_s2 = s2.begin();

    for (auto it_s1 = s1.begin(); it_s1 != s1.end(); ++it_s1)
    {
        auto found = std::find(it_s2, s2.end(), *it_s1);
        if (found == s2.end())
            return 0;
        found++;
        it_s2 = found;
    }

    return 1;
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
