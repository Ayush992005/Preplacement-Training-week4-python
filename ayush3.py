class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new
        new.prev = cur

    def reverse(self):
        cur = self.head
        temp = None
        while cur:
            temp = cur.prev
            cur.prev = cur.next
            cur.next = temp
            cur = cur.prev
        if temp:
            self.head = temp.prev

    def __str__(self):
        res = []
        cur = self.head
        while cur:
            res.append(str(cur.data))
            cur = cur.next
        return " <-> ".join(res) or "Empty"

dll = DoublyLinkedList()
for x in [1, 2, 3]:
    dll.insert_at_end(x)
print("Original:", dll)
dll.reverse()
print("Reversed:", dll)
