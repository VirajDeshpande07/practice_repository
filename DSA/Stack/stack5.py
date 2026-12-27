'''Case Study: Restaurant Order Processing System
A restaurant maintains a stack of customer orders waiting to be processed. Whenever a new order is received, 
its details are pushed onto the stack. The chef processes the most recently received order first.

Each order contains:
- order_id
- customer_name
- food_item
- quantity
Operations to implement
1. Push: Add a new customer order to the stack.
2. Pop: Remove and process the most recently received order.
3. Peek: Display the latest order without removing it.
4. Search: Search for an order using its Order ID.
5. Display: Display all orders from top to bottom.
6. Count: Count the total number of pending orders in the stack.'''

class Node:
    def __init__(self,oid,cname,food_item,qnty):
        self.oid = oid
        self.cname = cname
        self.food_item = food_item
        self.qnty = qnty
        self.next = None
class Stack:
    def __init__(self):
        self.top = None

    def push(self,oid,cname,foor_item,qnty):
        new_node = Node(oid,cname,foor_item,qnty)
        new_node.next = self.top
        self.top = new_node
        print("\nCustomer added successfully")

    def pop(self):
        if self.top is None:
            print("No records available")
        else:
            print("Removed recent records")
            print("Order id: ",self.top.oid)
            print("Customer name: ",self.top.cname)
            self.top = self.top.next

    def peek(self):
        if self.top is None:
            print("No records")
        else:
            print("Order id: ",self.top.oid)
            print("Customer name: ",self.top.cname)
            print("Food Item: ",self.top.food_item)
            print("Quantity: ",self.top.qnty)

    def search(self,oid):
        if self.top is None:
            print("No records available for searching")
        else:
            temp = self.top
            while temp is not None:
                if temp.oid == oid:
                    print("Order found: ",temp.oid)
                    return 
                temp = temp.next 
            else:
                print("Not found")

    def display(self): 
        if self.top is None:
            print("No reocrds available to display")
        else:
            temp = self.top 
            while temp is not None:
                print("Order Id: ",temp.oid)
                print("Customer Name:",temp.cname)
                print("Food item: ",temp.food_item)
                print("Quantity: ",temp.qnty)
                temp = temp.next

    def count(self):
        temp = self.top
        cnt = 0
        while temp is not None:
            cnt = cnt+1
            temp = temp.next
        print("Total Records: ",cnt)

s = Stack()
while True:
    print("1.Insert Order Recordds")
    print("2.Delete Order Records")
    print("3 Find latest record inserted")
    print("4.Search for the Order ID")
    print("5.Display all the records")
    print("6.Count the total number of pending records in the stack")

    choice = int(input("Enter your choice number: "))
    if choice == 1: 
        oid = int(input("\nEnter order id: "))
        cname = input("\nEnter customer name: ")
        food_item = input("\nEnter food item: ")
        qnty = int(input("\nEnter quantity: "))
        s.push(oid,cname,food_item,qnty)
    elif choice == 2:
        s.pop()
    elif choice == 3:
        s.peek()
    elif choice == 4:
        oid = int(input("\nEnter order id to search: "))
        s.search(oid)
    elif choice == 5:
        s.display()
    elif choice == 6:
        s.count()
        break
    else:
        print("Invalid Option")