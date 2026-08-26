#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

typedef struct node
{
    int val;
    struct node *next;
    struct node *prev;
} node;

int main(void)
{
    /*
                 FORWARD (next)
                      ───────────────►

start
  │
  ▼
┌─────────┬─────────┬─────────┐
│  prev   │   val   │  next   │
│  NULL   │    0    │─────────┼───────┐
└─────────┴─────────┴─────────┘       │
                                      ▼
                                ┌─────────┬─────────┬─────────┐
                                │  prev   │   val   │  next   │
                                │─────────│    1    │─────────┼───────┐
                                └─────────┴─────────┴─────────┘       │
                                                                      ▼
                                                                ┌─────────┬─────────┬─────────┐
                                                                │  prev   │   val   │  next   │
                                                                │─────────│    2    │  NULL   │
                                                                └─────────┴─────────┴─────────┘
                                                                      ▲
                                                                      │
                                                                     tmp


Simplified:

start                                      tmp
  │                                         │
  ▼                                         ▼
NULL ← [ 0 ] ⇄ [ 1 ] ⇄ [ 2 ] ⇄ [ 3 ] → NULL
       first                         last

       ↑                              ↑
    prev=NULL                     next=NULL
*/
    //Append doubly-linked list
    node *start = NULL;
    node *tmp = start;
    for (int i = 0; i < 6; i++)
    {
        node *n = malloc(sizeof(node));
        if (n == NULL)
        {
            return 1;
        }
        if (tmp == NULL)    //first node
        {
            start = n;
            tmp = n;
            n->val = i;
            n->prev = NULL;
            continue;
        }
        n->val = i;
        n->prev = tmp;
        tmp->next = n;
        tmp = n;    //tmp is now pointing at the end of the list
    }
    tmp->next = NULL;
    //print the nodes one way
    for (node *ptr = start; ptr != NULL;)
    {
        printf("%i\n", ptr->val);
        ptr = ptr->next;
    }

    //print the nodes the other way
    for (node *ptr = tmp; ptr != NULL;)
    {
        printf("%i\n", ptr->val);
        ptr = ptr->prev;
    }

    //Prepend doubly-linked
                                                //prepend
                                                //↓
                                                //[5] → [4] → [3] → [2] → [1] → NULL
    node *prepend = NULL;
    node *end = prepend;
    for (int i = 0; i < 6; i++)
    {
        node *n = malloc(sizeof(node));
        if (n == NULL)
        {
            return 1;
        }
        n->next = prepend;
        n->val = i;
        if (prepend == NULL)
        {
            prepend = n;
            end = n;        //Hold the end of the list
            continue;
        }
        prepend->prev = n;
        prepend = n;
        //end the prepend node with setting NULL to previous
        prepend->prev = NULL;
    }

    //Print one way the list
    for (node *ptr = prepend; ptr != NULL;)
    {
        printf("%i\n", ptr->val);
        ptr = ptr->next;
    }

    //Print backwards the list
    for (node *ptr = end; ptr != NULL;)
    {
        printf("%i\n", ptr->val);
        ptr = ptr->prev;
    }
    return 0;
}