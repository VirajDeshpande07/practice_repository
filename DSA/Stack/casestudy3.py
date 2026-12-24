#this is stack implementation using linked list. 
'''A hospital maintains a temporary stack of patient records. Whenever a new patient is registered, 
their details are pushed onto the stack. The hospital processes the most recently registered patient first.
Details include pid,pname'''

class Node:
    def __init__(self,pid,pname):
        self.pid = pid
        self.pname = pname
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

        #push patient records
    def push(self,pid,pname):
            new_node = Node(pid,pname)
            new_node.next = self.top
            self.top = new_node
            print("Patient inserted successfully")

    def pop(self):
            if self.top is None:
                print("No records available")
            else:
                print("Processed records: ")
                print("Patient Id: ",self.top.pid)
                print("Patient Name: ",self.top.pname)
                self.top = self.top.next

    def peek(self):          # only display top record without removing it
            if self.top is None:
                print("No records available ")
            else:
                print("Patient ID: ",self.top.pid)
                print("Patient Name: ",self.top.pname)

    def search(self,pid):
            if self.top is None:
                print("No records available to search")
            else:
                temp = self.top
                while temp is not None:
                    if temp.pid == pid:
                        print("Patient record found: ",temp.name)
                        return 
                    temp = temp.next
                else:
                    print("Record not found")

    def display(self):    # display records from top to bottom 
            if self.top is None:
                print("No records available to display ")
            else:
                temp = self.top
                while temp is not None:
                    print("Patient Id: ",temp.pid)
                    print("Patient Name: ",temp.pname)
                    temp = temp.next
    def count(self):
            temp = self.top
            count = 0

            while temp is not None:
              count = count + 1
              temp = temp.next
            print("Total number of records: ",count)

# main program 
s = Stack()
while True:
    print("1. Insert patient records")
    print("2. Delete patient reocrds")
    print("3. Display top record")
    print("4. Search for the record")
    print("5. Display all records ")
    print("6. Count the total records")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        pid = int(input("Enter patient ID: "))
        pname = input("Enter patient name: ")
        s.push(pid,pname)
    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.peek()

    elif choice == 4:
        pid = int(input("Search for the patiend ID: "))
        s.search(pid)
    elif choice == 5:
        s.display()
    elif choice == 6:
        s.count()
        break 
    else:
        print("Invalid Choice. Thank you")
                    
