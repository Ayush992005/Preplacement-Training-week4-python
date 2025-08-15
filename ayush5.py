class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def create_cll(n):
    last = None
    for i in range(1, n+1):
        new_node = Node(i)
        if not last:
            new_node.next = new_node
            last = new_node
        else:
            new_node.next = last.next
            last.next = new_node
            last = new_node
    return last

def josephus(n, k):
    last = create_cll(n)
    cur = last.next
    prev = last
    while cur.next != cur:
        for _ in range(k-1):
            prev = cur
            cur = cur.next
        prev.next = cur.next
        cur = cur.next
    return cur.data

print("Survivor:", josephus(7, 3)) 
