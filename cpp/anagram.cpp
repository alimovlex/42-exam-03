#include <iostream>
#include <string>
#include <array>
#include <cctype>

int ft_anagram(const std::string &s1, const std::string &s2)
{
    // std::array zero-initializes all 26 elements
    std::array<int, 26> counts{};

    // Count character frequencies in the first string
    for (unsigned char c : s1)
        if (std::isalpha(c))
            counts[std::tolower(c) - 'a']++;

    // Decrement character frequencies for the second string
    for (unsigned char c : s2)
        if (std::isalpha(c))
            counts[std::tolower(c) - 'a']--;

    // Verify all frequency counts returned to 0
    for (int count : counts)
        if (count != 0)
            return 0;

    return 1;
}

int main(int argc, char** argv)
{
    if (argc < 3)
        return 0;
    else
    {
        std::string s1 = *++argv;
        std::string s2 = *++argv;
        return ft_anagram(s1, s2);
    }
    return 0;
}
