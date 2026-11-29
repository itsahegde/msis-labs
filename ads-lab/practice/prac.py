class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Q:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def isempty(self):
        return self.size == 0
    
    def enq(self, val):
        node = Node(val)
        if self.isempty():
            self.head = node
            self.tail = node
            self.size+=1
            return
        self.tail.next = node
        self.tail = node
        self.size+=1

    def deq(self):
        if self.isempty():
            return
        val = self.head.val
        self.head = self.head.next
        self.size-=1
        if self.isempty():
            self.head, self.tail = None, None
        return val
    