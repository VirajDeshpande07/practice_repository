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
            print("Processed Records")
            print("Book ID: ",self.top.bid)
            print("Book Name: ",self.top.bname)
            self.top = self.top.next 

    def peek(self):
        if self.top is None:
            print("No records available")
        else:
            print("Book Id: ",self.top.bid)
            print("Book Name: ",self.top.bname)

    def search(self,bid):
        if self.top is None:
            print("No records available")
        else:
            temp = self.top
            while temp is not None:
                if temp.bid == bid:
                    print("Book found: ",temp.bname)
                    return 
                temp = temp.next
            else:
                print("not found")

    def display(self):
        if self.top is None:
            print("no records available")
        else:
            temp = self.top
            while temp is not None:
                print("Book Id: ",temp.bid)
                print("Book Name: ",temp.bname)
                temp = temp.next

    def count(self):
        if self.top is None:
            print("No records available")
        else:
            temp = self.top
            cnt = 0
            while temp is not None:
                cnt = cnt+1
                temp = temp.next
            print("Total records: ",cnt)

# main program 
s = Stack()
while True:
    print("1. Insert book records")
    print("2. Delete book records")
    print("3. Display the recent book")
    print("4. Search for the book")
    print("5. Display all the books")
    print("Count the number of records")

    choice = int(input('Enter your choice'))

    if choice == 1:
        bid = int(input("Enter book id: "))
        bname = input("Enter book name: ")
        s.push(bid,bname)
    elif choice == 2:
        s.pop()
    elif choice == 3:
        s.peek()
    elif choice == 4:
        bid = int(input("enter bid you want to search: "))
        s.search(bid)

    elif choice == 5:
        s.display()

    elif choice == 6:
        s.count()
        break
    else:
        print("invalid choice.")


                