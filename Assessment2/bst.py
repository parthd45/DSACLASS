# Hospital Patient Token Management - BST

class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None


class BST:
    def __init__(self):
        self.root=None

    # Insert token numbers
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
            return

        temp=self.root
        while True:
            if new_node.data<temp.data:
                if temp.left is None:
                    temp.left=new_node
                    return
                else:
                    temp=temp.left
            elif new_node.data>temp.data:
                if temp.right is None:
                    temp.right=new_node
                    return
                else:
                    temp=temp.right
            else:
                print("Duplicate Token")
                return

    # Search token number
    def search(self,val):
        temp=self.root
        while temp is not None:
            if temp.data==val:
                print("Token Found")
                return
            elif temp.data>val:
                temp=temp.left
            else:
                temp=temp.right
        print("Token Not Found")

    # Inorder: Left, Root, Right
    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)

# Preorder: Root, Left, Right
    def preorder(self,temp):
        if temp is not None:
            print(temp.data,end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)

# Postorder: Left, Right, Root
    def postorder(self,temp):
        if temp is not None:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data,end=" ")

    # Find smallest token
    def minimum(self):
        temp=self.root
        if temp is None:
            return None
        while temp.left is not None:
            temp=temp.left
        return temp.data

    # Find largest token
    def max(self):
        temp=self.root
        if temp is None:
            return None
        while temp.right is not None:
            temp=temp.right
        return temp.data

    # Count total nodes
    def count(self,temp):
        if temp is None:
            return 0
        return 1+self.count(temp.left)+self.count(temp.right)

    # Count leaf nodes
    def leaf_count(self,temp):
        if temp is None:
            return 0
        if temp.left is None and temp.right is None:
            return 1
        return self.leaf_count(temp.left)+self.leaf_count(temp.right)

    # Count non-leaf nodes
    def nonleaf_count(self,temp):
        return self.count(temp)-self.leaf_count(temp)

    # Find successor (used when the node has two children)
    def get_successor(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp

    # Delete token number
    def delete(self,temp,val):
        if temp is None:
            return None

        if val<temp.data:
            temp.left=self.delete(temp.left,val)
        elif val>temp.data:
            temp.right=self.delete(temp.right,val)
        else:
            # Case 1: Leaf node
            if temp.left is None and temp.right is None:
                return None
            # Case 2: Only right child
            elif temp.left is None:
                return temp.right
            # Case 3: Only left child
            elif temp.right is None:
                return temp.left
            # Case 4: Both children
            else:
                successor=self.get_successor(temp)
                temp.data=successor.data
                temp.right=self.delete(temp.right,successor.data)
        return temp


# Main program
b=BST()
token=[30,40,50,60,10,20,24,15]
for i in token:
    b.insert(Node(i))
b.search(50)
print("\nSorted")
b.inorder(b.root)
print("\nPreorder")
b.preorder(b.root)
print("\nPostOrder")
b.postorder(b.root)
print("Minimum:",b.minimum())
print("Maximum:",b.max())
print("\nTotal Node",b.count(b.root))
print("\nLeaf Node",b.leaf_count(b.root))
print("\nNon leaf Node",b.nonleaf_count(b.root))
b.root=b.delete(b.root,10)
print("\nAfter Deletion:",b.inorder(b.root))