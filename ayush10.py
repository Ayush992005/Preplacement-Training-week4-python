class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.child = None

def flatten(head):
    if not head:
        return head
    tail = head
    while tail.next:
        tail = tail.next
    cur = head
    while cur != tail:
        if cur.child:
            tail.next = cur.child
            temp = cur.child
            while temp.next:
                temp = temp.next
            tail = temp
        cur = cur.next
    return head

def print_list(head):
    cur = head
    while cur:
        print(cur.data, end=" -> ")
        cur = cur.next
    print("None")

head = Node(1)
head.next = Node(2)
head.next.child = Node(3)

head = flatten(head)
print_list(head)
