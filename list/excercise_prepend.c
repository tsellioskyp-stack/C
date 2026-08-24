#include <stdio.h>
#include <stdlib.h>

typedef struct node
{
    int number;
    struct node *next;
} node;

void main(void)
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
    //deleting the first node
    node *deleter = NULL;
    deleter = prepend;    //1st element of list
    deleter->next = prepend->next; //2nd element of list, too keep its address
    prepend = deleter->next;    //bridged the list
    //I can now safely delete:
    free(deleter);

    //Freeing the memory of prepend:
    for (node *ptr = prepend; ptr != NULL;)
    {   
        node *n = ptr->next;
        free(ptr);
        ptr = n;
    }

    //Appending. We need a temp for appending
    node *append = NULL;
    node *temp = append;        //append
                                // ↓
                                //[1] → [2] → [3] → [4] → [5] → NULL
    for (int i = 0; i < 6; i++)
    {   
        if (append == NULL)
        {
            node *n = malloc(sizeof(node));
            if (n == NULL)
            {
                return 1;
            }
            append = n;
            temp = n;
            n->number = i;
            n->next = NULL;
        }
        else
        {
            //We wont touch append here
            node *n = malloc(sizeof(node));
            if (n == NULL)
            {
                return 1;
            }
            n->number = i;
            n->next = NULL;
            temp->next = n; //temp was pointing to the previous node, so:
            temp = n;       //Moving temp to point to new node
        }
    }
    //Deleting first element
    //Same as prepend

    //Freeing memory 
    for (node *ptr = append; ptr != NULL;)
    {
        node *n = ptr->next;
        free(ptr);
        ptr = n;
    }
}
