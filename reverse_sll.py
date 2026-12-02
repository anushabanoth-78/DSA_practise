class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)
node1.next=node2
node2.next=node3
node3.next=node4
node4.next=None
head=node1
prev=None
current=head
while current is not None:

    next_node = current.next
    current.next = prev
    prev = current
    current = next_node

# Step 6: Update head
head = prev


# Step 7: Print the reversed linked list
current = head

while current is not None:
    print(current.data, end=" -> ")
    current = current.next

print("None")
