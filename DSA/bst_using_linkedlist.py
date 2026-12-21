#BST using Linked List- Insert, Delete, Inorder, Preorder, Postorder, Count, Findminmax, Search
class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None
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
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return 
                    temp = temp.right 
    def inorder(self,rt):        # left -> root -> right
        if rt is None:
            return 
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):       # root -> left -> right 
        if rt is None:
            return 
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self,rt):       # left -> right -> root
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")

    def search(self,key):
        temp = self.root
        while temp:
            if temp.data==key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False

    def minmax(self,rt):
        temp = rt
        while temp.left:
            temp = temp.left
        print("Minimum value: ",temp.data)
        temp = rt
        while temp.right:
            temp = temp.right
        print("Maximum value: ",temp.data)

b1 = BST()
b1.insert(Node(100))
b1.insert(Node(20))
b1.insert(Node(30))
b1.insert(Node(60))
b1.insert(Node(120))
b1.insert(Node(40))
b1.insert(Node(70))
b1.insert(Node(50))
print("\n Inorder")
b1.inorder(b1.root)
print("\n Preorder")
b1.preorder(b1.root)
print("\npostorder")
b1.postorder(b1.root)
print("\n find min and max")
b1.minmax(b1.root)
print(b1.search(50))
print(b1.search(130))
