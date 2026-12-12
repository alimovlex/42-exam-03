#include <stdio.h>
#include <ctype.h>

void ft_pattern_tracker(char *str)
{
    int count = 0;

    while (*str && *(str + 1))
    {
        if (isdigit(*str) && *(str + 1) == *str + 1)
            count++;
        str++;
    }

    printf("%d\n", count);
}

int main(int argc, char **argv)
{
    if (argc != 2)
    {
        printf("0\n");
        return 1;
    }
    else
    {
        ft_pattern_tracker(*++argv);
        return (0);
    }
}
