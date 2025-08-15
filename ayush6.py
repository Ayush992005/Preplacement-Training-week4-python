class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.last = None

    def sorted_insert(self, data):
        new_node = Node(data)
        if not self.last:
            new_node.next = new_node
            self.last = new_node
            return

        cur = self.last.next
        if data <= cur.data:
            new_node.next = cur
            self.last.next = new_node
            return

        while cur != self.last and cur.next.data < data:
            cur = cur.next

        new_node.next = cur.next
        cur.next = new_node

        if cur == self.last and data > self.last.data:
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
for x in [3, 1, 2, 5]:
    cll.sorted_insert(x)
print(cll)
