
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

    