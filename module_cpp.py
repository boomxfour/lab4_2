class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

class List:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

L = List()

def initList():
    global L
    L = List()

def pushBack(value):
    global L
    new = Node(value)
    if L.tail:
        L.tail.next = new
        new.prev = L.tail
    else:
        L.head = new
    L.tail = new
    L.size += 1

def _getNode(index):
    if index < 0 or index >= L.size:
        return None

    if index < L.size // 2:
        p = L.head
        for _ in range(index):
            p = p.next
    else:
        p = L.tail
        for _ in range(L.size - 1, index, -1):
            p = p.prev
    return p

def insertAtIndex(index, value):
    if index < 0 or index > L.size:
        return 0

    if index == L.size:
        pushBack(value)
        return 1

    nextNode = _getNode(index)
    new = Node(value)

    new.prev = nextNode.prev
    new.next = nextNode

    if nextNode.prev:
        nextNode.prev.next = new
    else:
        L.head = new

    nextNode.prev = new
    L.size += 1
    return 1

def removeAtIndex(index):
    node = _getNode(index)
    if not node:
        return 0

    if node.prev:
        node.prev.next = node.next
    else:
        L.head = node.next

    if node.next:
        node.next.prev = node.prev
    else:
        L.tail = node.prev

    L.size -= 1
    return 1

def get(index):
    node = _getNode(index)
    return node.value if node else None

def getSize():
    return L.size

def clearList():
    initList()

def to_list():
    res = []
    p = L.head
    while p:
        res.append(p.value)
        p = p.next
    return res