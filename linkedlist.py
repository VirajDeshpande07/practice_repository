
# Creation of a node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Creation of linked list
class linkedlist:
    def __init__(self):
        self.head = None

    # Operation 1: Display  Traversal
    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Operation 2: Insert at beginning
    def insertatbegin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Operation 3: Insert at end
    def insertatend(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node


# Object creation
ll = linkedlist()

# Function calls
ll.insertatend(10)
ll.insertatend(20)
ll.insertatend(30)
ll.insertatend(40)

print("Original Linked List:")
ll.display()

print("Insert at beginning:")
ll.insertatbegin(5)
ll.display()
