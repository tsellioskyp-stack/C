#include <stdio.h>
#include <stdlib.h>

typedef struct node
{
    int number;
    struct node *next;
} node;

void main(void)
{
    node *n = malloc(sizeof(node));
    n->number = 0;
    n->next = NULL;
    node *tmp;
    tmp = n;
    n->next = tmp->next;
    for (int i = 0; i < 4; i++)
    {
        node *ptr = malloc(sizeof(node));
        ptr->number = i + 1;
        tmp->next = ptr;
        tmp = ptr;

    }
    //print the linked list
    for (node *k = n; k->next != NULL; k = k->next)
    {
        printf("%i", k->number);
    }
}