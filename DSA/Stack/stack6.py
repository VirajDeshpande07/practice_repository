''' 
Case Study: Railway Parcel Management System (Stack Using Linked List)
A railway parcel department maintains a stack of parcels waiting for dispatch.
Whenever a new parcel arrives, its details are pushed onto the stack. The department processes the most recently received parcel first, following the LIFO (Last In, First Out) principle.
Each parcel contains:
parcel_id
sender_name
destination
weight
Implement a Stack using a Linked List to perform the following operations:
Operations to implement
Push: Insert a new parcel into the stack.
Pop: Remove and dispatch the most recently added parcel.
Peek: Display the topmost parcel without removing it.
Search: Search for a parcel using its Parcel ID.
Display: Display all parcels from top to bottom.
Count: Count the total number of parcels in the stack.
'''
class Node:
    def __init__(self,pid,sender_name,destination,weight):
        self.pid = pid
        self.sender_name = sender_name
        self.destination = destination
        self.weight = weight
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self,pid,sender_name,destination,weight):
        newnode = Node(pid,sender_name,destination,weight)
        newnode.next = self.top
        self.top = newnode
        print("Record inserted successfully")

    def pop(self):
        if self.top is None:
            print("No records avl")
        else:
            print("Parcel Id: ",self.top.pid)
            print("Sender Name: ",self.top.sender_name)
            self.top = self.top.next
            print("Record deleted successfully")

    def peek(self):
        if self.top is None:
            print("No records avl")
        else:
            print("Parcel Id: ",self.top.pid)
            print("Sender name: ",self.top.sender_name)
            print("Destination: ",self.top.destination)
            print("Weight: ",self.top.weight)
    def search(self,pid):
        if self.top is None:
            print("No records avl")
        else:
            temp = self.top
            while temp is not None:
                if temp.pid == pid:
                    print("Record found",temp.pid)
                    return 
                temp = temp.next
            else:
                print("Not found")

    def display(self):
        if self.top is None:
            print("No records avl to display")
        else:
            temp = self.top
            while temp is not None:
                print("Parcel Id: ",temp.pid)
                print("Sender Name: ",temp.sender_name)
                print("Destination: ",temp.destination)
                print("Weight: ",temp.weight)
                temp = temp.next

    def count(self):
       temp = self.top
       cnt = 0
       while temp is not None:
           cnt+=1
           temp = temp.next
       print("Total count: ",cnt)

s = Stack()
while True:
        print("1.Insert Order Recordds")
        print("2.Delete Order Records")
        print("3 Find latest record inserted")
        print("4.Search for the Order ID")
        print("5.Display all the records")
        print("6.Count the total number of pending records in the stack")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            pid = int(input("Enter parcel id: "))
            sender_name = input("Enter sender name: ")
            desitnation = input("ENter destination: ")
            weight = float(input("Enter weight: "))
            s.push(pid,sender_name,desitnation,weight)

        if choice == 2:
            s.pop()

        if choice == 3:
            s.peek()

        if choice == 4:
            pid = int(input("Enter parcel id to search: "))
            s.search(pid)

        if choice == 5:
            s.display()

        if choice == 6:
            s.count
            break
        else:
            print("Invalid choice")          
            