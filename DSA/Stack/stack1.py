# introduction to stack : it is a linear data structure that follows LIFO(last in first out)
#basic program for stack 
stack = []

#pushing elements in the stack 
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)

#pop element (removes the top)
stack.pop()
print(stack)

#peek
print(stack[-1])

#is empty 
if len(stack) == 0:
    print("stack is empty ")
else:
    print("Stack is not empty")

print(stack)