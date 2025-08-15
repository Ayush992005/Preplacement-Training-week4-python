class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.last = None

    def insert(self, data):
        new_node = Node(data)
        if not self.last:
            new_node.next = new_node
            self.last = new_node
        else:
            new_node.next = self.last.next
            self.last.next = new_node
            self.last = new_node

    def __str__(self):
        if not self.last:
            return "Empty"
        res = []
        cur = self.last.next
        while True:
            res.append(str(cur.data))
            cur = cur.next
            if cur == self.last.next:
                break
        return " -> ".join(res) + " -> (back to head)"

cll = CircularLinkedList()
for x in [1, 2, 3]:
    cll.insert(x)
print(cll)
