#creation of a node 
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

#creation of linked list
class linkedlist:
    def __init__(self):
        self.head = None
#operation 1 display/traversal
def display(self):
    temp = self.head
    while temp.next is not None:
        print(temp.data,end=" -> ")
        temp = temp.next
    print("none")
#object creation
ll = linkedlist()
