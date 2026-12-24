# 1. Book Ticket (PUSH): Insert a new ticket ID into the stack whenever a ticket is booked.
# 2. Display Booked Tickets: Display all booked ticket IDs.
# 3. Cancel Ticket (POP): Cancel the most recently booked ticket first.
# 4. Display Cancelled Ticket: Display the ticket ID that was cancelled.
# 5. Search Ticket: Search whether a particular ticket ID exists in the stack.
# 6. Total Booked Tickets: Display the total number of currently booked tickets.

class Stack:
    def __init__(self):
        self.tickets=[]

        #push : book a ticket 
    def push(self,ticket_id):
        self.tickets.append(ticket_id)
        print("ticket id booked successfully!")

        #pop:cancel the ticket recently booked
    def pop(self):
        if len(self.tickets) == 0:
            print("No tickets available for cancellation")
        else:
            cancelled = self.tickets.pop()
            print("Cancelled ticket book: ",cancelled)

        #display the booked tickets
    def display(self):
        if len(self.tickets) == 0:
            print("No tickets available")
        else:
            print("Booked tickets: ")
            for i in range(len(self.tickets)-1,-1,-1):
                print(self.tickets(i))

        #search for the ticket
    def search(self,ticket_id):
        if ticket_id in self.tickets:
            print("Ticket id found")
        else:
            print("Ticket id not found ")

#main program 
s = Stack()           