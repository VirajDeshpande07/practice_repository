'''
Case Study: Library Book Return Management System
A library maintains a temporary stack of returned books. Whenever a student returns a book, its details are pushed onto the stack. The librarian processes the most recently returned book first.

Each book contains:
- book_id
- book_name
Implement a Stack using a Linked List to perform the following operations:
Operations to implement
1. Push: Insert a new returned book into the stack.
2. Pop: Remove and process the most recently returned book.
3. Peek: Display the topmost book without removing it.
4. Search: Search for a book using its Book ID.
5. Display: Display all books from top to bottom.
6. Count: Count the total number of books in the stack.
'''
class Node:
    def __init__(self,bid,bname):
        self.bid = bid
        self.bname = bname
        self.next = None

class Stack:
    def __init__(self):
        self.top = None    # ensures stack is empty

    def push(self,bid,bname):
        new_node = Node(bid,bname)
        new_node.next = self.top
        self.top = new_node
        print("Book record inserted successfully")

    def pop(self):
        if self.top is None:
            print("No records available for delete")
        else:
            self.top = self.top.next 
