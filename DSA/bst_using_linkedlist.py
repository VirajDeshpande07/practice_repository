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
  def insert(self,newnode):
    if self.root is None:
        self.root = newnode
    else:
        temp = self.root
        while True:
            if newnode.data < temp.data:
                if temp.left is None:
                    temp.left = newnode
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = newnode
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
        else:
            return 1 + self.count(rt.left) + self.count(rt.right)

  def minmax(self,rt):
       temp = rt
       while temp.left:
           temp = temp.left
       print("Minimum : ",temp.data)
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
b1.insert(Node(10))
b1.insert(Node(35))
b1.insert(Node(43))
b1.insert(Node(20))
b1.insert(Node(9))

print("\n Inorder: ")
b1.inorder(b1.root)

print("\n Preorder: ")
b1.preorder(b1.root)

print("\n Postorder: ")
b1.postorder(b1.root)

print("Count: ",b1.count(b1.root))

b1.minmax(b1.root)

key = int(input("Enter key to search: "))
if b1.search(key):
    print("Found")
else:
    print("not found")
