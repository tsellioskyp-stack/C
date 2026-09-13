#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int length = 1;
    int index = 0;
    char *string = malloc(sizeof(char));
    if (string == NULL)
    {
        return 1;
    }
    char c;
    c = getchar();
    while (c != '\n' && c != EOF)
    {
        *(string + index) = c;
        index++;
        length++;
        char *temp = realloc(string, length * sizeof(char));
        if (temp == NULL)
        {
            return 1;
        }
        string = temp;
        c = getchar();
    }
    *(string + index) = '\0';
    printf("%s\n", string);
}