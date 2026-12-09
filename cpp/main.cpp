
#include <iostream>
#include <vector>
#include <string>

int main(int argc, char **argv)
{
    std::vector<std::string> args{};
    while(*++argv)
        args.push_back(*argv);
    for (auto &str: args)
        std::cout << " " << str;
    return 0;
}
