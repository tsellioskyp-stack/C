#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

typedef struct node
{
    int number;
    struct node *next;
} node;

bool find(node *n, int x)
{
    for (node *ptr = n; ptr != NULL; ptr = ptr->next)
    {
        if (ptr->number == x)
        {
            return true;
        }
        
    }
    return false;
}

bool free_memory(node *n)
{
    node *tmp = NULL;
    for (node *ptr = n; ptr != NULL;)
    {
        tmp = ptr->next;
        free(ptr);
        ptr = tmp;
    }
    return true;
}

int main(void)
{
    node *prepend = NULL; //This will be our start of our list. We do not need temp for prepending
    for (int i = 0; i < 6; i++)
    {                                           //prepend
                                                //↓
                                                //[5] → [4] → [3] → [2] → [1] → NULL
        node *ptr = malloc(sizeof(node));
        if (ptr == NULL)
        {
            return 1;
        }
        ptr->number = i;
        ptr->next = prepend;  //Point the next field of ptr, to where start is pointing now, meaning NULL
        prepend = ptr;
    }

    if (find(prepend, 8))
    {
        printf("Found!\n");
    }
    else
    {
        printf("Not found!\n");
    }

    if (free_memory(prepend))
    {
        printf("Freed!\n");
        return 0;
    }
    else
    {
        printf("Not freed!\n");
        return 1;
    }
}