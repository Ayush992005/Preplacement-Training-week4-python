class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def is_circular(head):
    if not head:
        return True
    cur = head.next
    while cur and cur != head:
        cur = cur.next
    return cur == head

head = Node(1)
head.next = Node(2)
head.next.next = head  
print("Is circular?", is_circular(head))

head.next.next = None 
print("Is circular?", is_circular(head))
