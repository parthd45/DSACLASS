
class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    # Q1. Insert token numbers
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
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

    # Q2. Search token number
    def search(self,val):
        temp=self.root

        while temp is not None:
            if temp.data==val:
                print("Token Found")
                return

            elif val<temp.data:
                temp=temp.left

            else:
                temp=temp.right

        print("Token Not Found")

    # Q3. Display tokens in sorted order
    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)
    def preorder(self,temp):
            if temp is not None:
                print(temp.data,end=" ")
                self.preorder(temp.left)
                self.preorder(temp.right)
    def postorder(self,temp):
            if temp is not None:
                self.postorder(temp.left)
                self.postorder(temp.right)                    
                print(temp.data,end=" ")
    # Q4. Find smallest token
    def minimum(self):
        temp=self.root

        if temp is None:
            return None

        while temp.left is not None:
            temp=temp.left

        return temp.data

    # Q4. Find largest token
    def maximum(self):
        temp=self.root

        if temp is None:
            return None

        while temp.right is not None:
            temp=temp.right

        return temp.data

    # Find successor
    def get_successor(self,temp):
        temp=temp.right

        while temp.left is not None:
            temp=temp.left

        return temp

    # Q5. Delete token number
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
                temp.right=self.delete(
                    temp.right,successor.data)

        return temp


# Main Program

b=BST()
token=[50,30,10,20,55,60]
for i in token:
    b.insert(Node(i))
# Q2. Search token 40
b.search(60)

# Q3. Sorted tokens
print("Sorted Tokens:")
b.inorder(b.root)

# Q4. Smallest and largest
print("\nSmallest Token:",b.minimum())
print("Largest Token:",b.maximum())

# Q5. Delete token 70
b.root=b.delete(b.root,70)

print("Updated BST:")
b.inorder(b.root)
