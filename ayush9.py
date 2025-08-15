class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def get_count(head):
    count = 0
    while head:
        count += 1
        head = head.next
    return count

def get_intersection(d, head1, head2):
    for _ in range(d):
        head1 = head1.next
    while head1 and head2:
        if head1 == head2:
            return head1.data
        head1 = head1.next
        head2 = head2.next
    return None

def find_intersection(head1, head2):
    c1 = get_count(head1)
    c2 = get_count(head2)
    if c1 > c2:
        return get_intersection(c1 - c2, head1, head2)
    else:
        return get_intersection(c2 - c1, head2, head1)

shared = Node(15)
shared.next = Node(30)

head1 = Node(10)
head1.next = Node(20)
head1.next.next = shared

head2 = Node(3)
head2.next = shared

print("Intersection at:", find_intersection(head1, head2))
