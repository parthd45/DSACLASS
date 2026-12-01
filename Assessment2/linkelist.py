
class Node:
    def __init__(self,val):
        self.val=val
        self.next=None


class Linklist:
    def __init__(self):
        self.head=None

    # 1. Insert at end
    def append(self,val):
        new_node=Node(val)

        if self.head is None:
            self.head=new_node
        else:
            current=self.head

            while current.next is not None:
                current=current.next

            current.next=new_node

    # 2. Traversal
    def traversal(self):
        if self.head is None:
            print("Linked List is Empty")
        else:
            current=self.head

            while current is not None:
                print(current.val,end=" ")
                current=current.next

            print()

    # 3. Insert at beginning
    def insert_begin(self,val):
        new_node=Node(val)
        new_node.next=self.head
        self.head=new_node

    # 4. Insert at specific position
    def insert_at(self,val,pos):
        new_node=Node(val)

        if pos<0:
            print("Invalid Position")
            return

        if pos==0:
            new_node.next=self.head
            self.head=new_node
        else:
            current=self.head
            prev_node=None
            count=0

            while current is not None and count<pos:
                prev_node=current
                current=current.next
                count+=1

            if count!=pos:
                print("Invalid Position")
                return

            prev_node.next=new_node
            new_node.next=current

    # 5. Delete node by value
    def delete_node(self,val):
        temp=self.head

        if temp is None:
            print("Linked List is Empty")
            return

        # Delete first node
        if temp.val==val:
            self.head=temp.next
            return

        # Delete any other node
        found=False
        prev=None

        while temp is not None:
            if temp.val==val:
                found=True
                break

            prev=temp
            temp=temp.next

        if found:
            prev.next=temp.next
        else:
            print("Node Not Found")

    # 6. Searching
    def search(self,val):
        current=self.head

        while current is not None:
            if current.val==val:
                print("Node Found")
                return

            current=current.next

        print("Node Not Found")

    # 7. Count total nodes
    def count(self):
        current=self.head
        count=0

        while current is not None:
            count+=1
            current=current.next

        return count

    # 8. Reverse linked list
    def reverse(self):
        current=self.head
        prev=None

        while current is not None:
            next_node=current.next
            current.next=prev
            prev=current
            current=next_node

        self.head=prev

    # 9. Delete at beginning
    def delete_begin(self):
        if self.head is None:
            print("Linked List is Empty")
        else:
            self.head=self.head.next

    # 10. Delete at end
    def delete_end(self):
        if self.head is None:
            print("Linked List is Empty")

        elif self.head.next is None:
            self.head=None

        else:
            current=self.head

            while current.next.next is not None:
                current=current.next

            current.next=None


# =====================================
# MAIN PROGRAM
# =====================================

l=Linklist()

# Insert at end
l.append(10)
l.append(20)
l.append(30)

print("Linked List:")
l.traversal()

# Insert at beginning
l.insert_begin(29)

print("After Inserting at Beginning:")
l.traversal()

# Insert at specific position
l.insert_at(233,2)

print("After Inserting at Position 2:")
l.traversal()

# Search node
l.search(20)

# Count nodes
print("Total Nodes:",l.count())

# Delete specific node
l.delete_node(233)

print("After Deleting 233:")
l.traversal()

# Reverse Linked List
l.reverse()

print("Reversed Linked List:")
l.traversal()

# Delete first node
l.delete_begin()

print("After Deleting First Node:")
l.traversal()

# Delete last node
l.delete_end()

print("After Deleting Last Node:")
l.traversal()
