
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
        else:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode

    # Insert at end
    def insert_end(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = newnode
            newnode.prev = temp

    # Delete from beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next

            if self.head is not None:
                self.head.prev = None

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.prev.next = None

    # Display list
    def display(self):
        if self.head is None:
            print("List is empty")
        else:
            temp = self.head

            while temp is not None:
                print(temp.data, end=" <-> ")
                temp = temp.next

            print("None")


# Main program
dll = DoublyLinkedList()

dll.insert_beginning(20)
dll.insert_beginning(10)
dll.insert_end(30)
dll.insert_end(40)

print("Doubly Linked List:")
dll.display()

dll.delete_beginning()
print("After deleting beginning:")
dll.display()

dll.delete_end()
print("After deleting end:")
dll.display()
