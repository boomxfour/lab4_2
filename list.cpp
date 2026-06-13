#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *prev, *next;
} Node;

typedef struct {
    Node *head, *tail;
    int size;
} List;

List L;

void init(List *L) {
    L->head = L->tail = NULL;
    L->size = 0;
}

void clear(List *L) {
    Node *p = L->head, *n;
    while (p) {
        n = p->next;
        free(p);
        p = n;
    }
    init(L);
}

void push(List *L, int v) {
    Node *p = (Node*)malloc(sizeof(Node));
    p->value = v;
    p->next = NULL;
    p->prev = L->tail;

    if (L->tail)
        L->tail->next = p;
    else
        L->head = p;

    L->tail = p;
    L->size++;
}

Node* getNode(List *L, int index) {
    if (index < 0 || index >= L->size)
        return NULL;

    Node *p;
    if (index < L->size / 2) {
        p = L->head;
        for (int i = 0; i < index; i++)
            p = p->next;
    } else {
        p = L->tail;
        for (int i = L->size - 1; i > index; i--)
            p = p->prev;
    }
    return p;
}

int insertAt(List *L, int index, int value) {
    if (index < 0 || index > L->size)
        return 0;

    if (index == L->size) {
        push(L, value);
        return 1;
    }

    Node *nextNode = getNode(L, index);
    if (!nextNode) return 0;

    Node *p = (Node*)malloc(sizeof(Node));
    p->value = value;

    p->prev = nextNode->prev;
    p->next = nextNode;

    if (nextNode->prev)
        nextNode->prev->next = p;
    else
        L->head = p;

    nextNode->prev = p;
    L->size++;

    return 1;
}

int removeAt(List *L, int index) {
    Node *p = getNode(L, index);
    if (!p) return 0;

    if (p->prev)
        p->prev->next = p->next;
    else
        L->head = p->next;

    if (p->next)
        p->next->prev = p->prev;
    else
        L->tail = p->prev;

    free(p);
    L->size--;
    return 1;
}

int get(List *L, int index, int *res) {
    Node *p = getNode(L, index);
    if (!p) return 0;

    *res = p->value;
    return 1;
}

extern "C" {

__declspec(dllexport) void initList() {
    init(&L);
}

__declspec(dllexport) void pushBack(int value) {
    push(&L, value);
}

__declspec(dllexport) int insertAtIndex(int index, int value) {
    return insertAt(&L, index, value);
}

__declspec(dllexport) int removeAtIndex(int index) {
    return removeAt(&L, index);
}

__declspec(dllexport) int getValue(int index, int *res) {
    return get(&L, index, res);
}

__declspec(dllexport) int getSize() {
    return L.size;
}

__declspec(dllexport) void clearList() {
    clear(&L);
}

}