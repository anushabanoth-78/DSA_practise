class Node:
    def __init__(self,data):
        self.data =data
        self.prev=None
        self.next=None
class DD_LL:
    def __init__(self):
        self.head=None

    def display(self):
        if self.head is None:
            print("Empty")
        else:
            temp =self.head
            while temp:
                print(temp.data,end="<-->")
                temp =temp.next
            print("None")
node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)
node1.next=node2

node2.next=node3

node3.prev =node2
node3.next=node4

node4.prev=node3

L=DD_LL()
L.head=node1
L.display()
