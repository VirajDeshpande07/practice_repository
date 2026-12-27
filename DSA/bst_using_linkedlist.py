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
        print(rt.data,end=" ")
        self.preorder(rt.left)
        self.preorder(rt.right)

    def postorder(self,rt):
        self.postorder(rt.left)
        self.postorder(rt.right)
        print(rt.data,end=" ")
        
       