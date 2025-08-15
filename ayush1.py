class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        self.head = new_node

    def __str__(self):
        nodes = []
        cur = self.head
        while cur:
            nodes.append(str(cur.data))
            cur = cur.next
        return " <-> ".join(nodes) + " -> None"

# Example usage:
dll = DoublyLinkedList()
dll.insert_at_beginning(3)
dll.insert_at_beginning(5)
dll.insert_at_beginning(7)
print(dll)  
