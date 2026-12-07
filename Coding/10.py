class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
def split_circular_list(head):
    if head is None:
        return None, None
    if head.next == head:
        return head, None
    slow = head
    fast = head
    while fast.next != head and fast.next.next != head:
        slow = slow.next
        fast = fast.next.next
    if fast.next.next == head:
        fast = fast.next
    head2 = slow.next
    slow.next = head
    fast.next = head2
    return head, head2
def display(head):
    if head is None:
        print("Empty List")
        return
    current = head
    while True:
        print(current.data, end=" → ")
        current = current.next
        if current == head:
            break
    print("None")
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
head.next.next.next.next = Node(50)
head.next.next.next.next.next = head
print("Original Circular Linked List:")
display(head)
head1, head2 = split_circular_list(head)
print("\nFirst Half:")
display(head1)
print("\nSecond Half:")
display(head2)