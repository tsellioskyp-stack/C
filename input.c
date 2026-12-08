#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

int main(void)
{
    char *text = malloc(sizeof(char));
    if (text == NULL)
    {
        return 1;
    }
    int len = 0;
    int index = 0;
    int c = getchar();
    while (c != '\n' && c != EOF)
    {
        if (isalnum(c))
        {
            text[index] = c;
            len++;
            index++;
            char *temp = realloc(text, (len + 1) * sizeof(char));
            if (temp == NULL)
            {
                free(text);
                return 1;
            }
            text = temp;
        }
        c = getchar();
    }
    *(text + index) = '\0';
    printf("%s", text);
    free(text);
}