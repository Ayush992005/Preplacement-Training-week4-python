class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
class DoublyLinkedList:
    def __init__(self):
        self.head = None
    def delete(self, key):
        cur = self.head
        while cur:
            if cur.data == key:
                if cur.prev:
                    cur.prev.next = cur.next
                else:
                    self.head = cur.next
                if cur.next:
                    cur.next.prev = cur.prev
                return  
            cur = cur.next
    def insert_at_end(self, data): 
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node
        new_node.prev = cur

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
print("Before:", dll)
dll.delete(2)
print("After deleting 2:", dll)
dll.delete(1)
print("After deleting 1:", dll)
