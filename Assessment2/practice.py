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
        print("Node not found")
l=LinkList()
l.insert_begin(29)
l.append(10)
l.append(20)
l.append(30)
l.insert_at(233,2)

print("Before Deletion:")
l.traversal()

l.delete_node(233)

print("\nAfter Deletion:")
l.traversal()        