#This is stack implementation using a list. 
# Case Study: Undo Operation in a Text Editor Using Stack
# Problem Statement:

# You are developing a simple text editor. Whenever a user performs an action, such as typing a word, the action is stored in a Stack.

# The editor allows users to undo their most recent actions using the LIFO principle.
class Stack:
    def __init__(self):
        self.text=[]

    def push(self,text):
        self.text.append(text)
        print("Text appended successfully")

    def pop(self):
        if len(self.text)==0:
            print("No text available to delete")
        else:
            remove = self.text.pop()
            print("Text removed: ",remove)
    def display(self):
        if len(self.text)==0:
            print("No text available to display")
        else:
            print("Text")
            for i in range(len(self.text)-1,-1,-1):
                print(self.text[i])

    def search(self,text):
        if text in self.text:
            print("Text found")
        else:
            print("Text not found")
    def count(self):
        print("Total texts : ", len(self.text))
s = Stack()
while True:
    print("1.Enter a text")
    print("2.Remove the text")
    print("3.Display the texts")
    print("4.Search the text")
    print("5.Total texts")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        text = input("Insert a text: ")
        s.push(text)
    elif choice == 2:
        s.pop()
    elif choice == 3:
        s.display()
    elif choice == 4:
       text=input("Enter text you want to search: ")
       s.search(text)
    elif choice == 5:
        print("Total number of texts: ")
        s.count()
        break
    else:
        print("Invalid choice")