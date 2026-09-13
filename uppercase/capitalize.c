#include <stdio.h>
#include <string.h>
#include <cs50.h>
#include <ctype.h>
#include <stdlib.h>

int main(void)
{
    char *s = get_string("Give word:\n");
    if (s == NULL)
    {
        return 1;
    }
    char *out = malloc(strlen(s) + 1);
    for (int i = 0, n = strlen(s); i < n; i++)
    {
        *(out + i) = toupper(*(s + i));
    }
    *(out + strlen(s)) = '\0';
    printf("%s\n", out);
    free(out);
    return 0;
}