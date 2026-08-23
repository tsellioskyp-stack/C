#include <stdio.h>
#include <stdlib.h>

typedef struct node
{
    int number;
    struct node *next;
} node;

void main(void)
{
    node *list = NULL;
    for (int i = 0; i < 4; i++)
    {
        node *ptr = malloc(sizeof(node));
        if (ptr == NULL)
        {
            return 1;
        }
        ptr->number = i + 1;
        ptr->next = list;
        list = ptr;
        
    }
}