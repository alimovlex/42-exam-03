#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cctype>

int vowel_count(const std::string& str)
{
    int counter = 0;
    const std::string vowels = "aeiou";
    for (auto chr : str)
    {
        char lower = std::tolower(chr);
	if (vowels.find(lower) != std::string::npos)
		counter++;
	/*
        switch (lower)
        {
            case 'a':
            case 'e':
            case 'i':
            case 'o':
            case 'u':
                counter++;
            default:
                break;
        }
	*/
    }
    return counter;
}

bool cryptic_less(const std::string& a, const std::string& b)
{
    // 1. shorter length first
    if (a.size() != b.size())
        return a.size() < b.size();

    // 2. case-insensitive lexicographical order
    for (size_t i = 0; i < a.size(); ++i) {
        char ca = static_cast<char>(std::tolower(static_cast<unsigned char>(a[i])));
        char cb = static_cast<char>(std::tolower(static_cast<unsigned char>(b[i])));
        if (ca != cb)
            return ca < cb;
    }

    // 3. fewer vowels first
    return vowel_count(a) < vowel_count(b);
}

int main(int argc, char** argv)
{
    if (argc < 2)
    	return -1;
    else
    {
    std::vector<std::string> args {};
    while(*++argv)
        args.push_back(*argv);

    std::stable_sort(args.begin(), args.end(), cryptic_less);

    for (std::string &str: args)
        std::cout << str << std::endl;
    }
    return 0;
}
"""

def cryptic_sorter(strings: list[str]) -> list[str]:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-Wno-deprecated-declarations"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, file_name, flags])
    result = subprocess.run([executable] + strings, capture_output=True, text=True)
    stdout = result.stdout
    return stdout.splitlines()


if __name__ == "__main__":
    print(cryptic_sorter(["apple", "cat", "banana", "dog", "elephant"]))
    print(cryptic_sorter(["aaa", "bbb", "AAA", "BBB"]))
    print(cryptic_sorter(["hello", "world", "hi", "test"]))
