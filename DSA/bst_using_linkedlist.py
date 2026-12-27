#BST using Linked List : Insert, Inorder, Preorder,Postorder,Count,Findminmax,Search
class Node:
    def __init__(self,value):
        self.data = value
        self.left = None
        self.right = None

class BST:
    cnt = 0
    def __init__(self):
        self.root = None

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return 
                    temp = temp.right
    def inorder(self,rt):
        if rt is None:
            return 
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return 
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return 
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")

    def count(self,rt):
        if rt is None:
            return 0
        return 1 + self.count(rt.left) + self.count(rt.right)
    def minmax(self,rt):
        temp = rt
        while temp.left:
            temp = temp.left
        print("Minimum: ",temp.data)
        temp = rt
        while temp.right:
            temp = temp.right 
        print("Maximum: ",temp.data)

    def search(self,key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False

b1 = BST()
b1.insert(Node(20))
b1.insert(Node(30))
b1.insert(Node(25))
b1.insert(Node(35))
b1.insert(Node(10))

print("\n Inorder: ")
b1.inorder(b1.root)

print("\n Preorder")
b1.preorder(b1.root)

print("\n Postorder")
b1.postorder(b1.root)

print("\n Count: ")
print(b1.count(b1.root))

print("\n Find min and max: ")
b1.minmax(b1.root)

key = int(input("Enter node to search: "))
if b1.search(key):
    print("found: ",key)
else:
    print("Not found")