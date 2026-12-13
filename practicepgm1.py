# ================= LINKED LIST =================

class Node:
    def __init__(self, pid, name):
        self.pid = pid
        self.name = name
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert Patient
    def append(self, pid, name):
        newnode = Node(pid, name)

        if self.head is None:
            self.head = newnode
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = newnode

    # Display Patients
    def display(self):
        temp = self.head

        if temp is None:
            print("No patients available")
            return

        while temp:
            print(temp.pid, temp.name)
            temp = temp.next

    # Search Patient
    def search(self, pid):
        temp = self.head

        while temp:
            if temp.pid == pid:
                return temp

            temp = temp.next

        return None

    # Delete Patient
    def delete(self, pid):
        temp = self.head
        prev = None

        while temp:

            if temp.pid == pid:

                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                return temp

            prev = temp
            temp = temp.next

        return None

    # Count Patients
    def count(self):
        temp = self.head
        count = 0

        while temp:
            count += 1
            temp = temp.next

        print("Total Patients:", count)


# ================= STACK =================

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, patient):
        self.stack.append(patient)

    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Last Discharged:", self.stack[-1])

    def display(self):
        if len(self.stack) == 0:
            print("No discharged patients")
        else:
            for patient in reversed(self.stack):
                print(patient)


# ================= QUEUE =================

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, patient):
        self.queue.append(patient)

    def dequeue(self):
        if len(self.queue) == 0:
            return None
        else:
            return self.queue.pop(0)

    def front(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Next Patient:", self.queue[0])

    def display(self):
        if len(self.queue) == 0:
            print("No waiting patients")
        else:
            for patient in self.queue:
                print(patient)


# ================= BST =================

class TreeNode:
    def __init__(self, pid):
        self.pid = pid
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert Node
    def insert(self, root, pid):

        if root is None:
            return TreeNode(pid)

        if pid < root.pid:
            root.left = self.insert(root.left, pid)

        elif pid > root.pid:
            root.right = self.insert(root.right, pid)

        return root

    # Search Node
    def search(self, root, pid):

        if root is None:
            return False

        if root.pid == pid:
            return True

        if pid < root.pid:
            return self.search(root.left, pid)

        else:
            return self.search(root.right, pid)

    # Inorder Traversal
    def inorder(self, root):

        if root:
            self.inorder(root.left)
            print(root.pid, end=" ")
            self.inorder(root.right)

    # Preorder Traversal
    def preorder(self, root):

        if root:
            print(root.pid, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # Postorder Traversal
    def postorder(self, root):

        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.pid, end=" ")

    # Minimum Value
    def minimum(self, root):

        if root is None:
            return None

        while root.left:
            root = root.left

        return root.pid

    # Maximum Value
    def maximum(self, root):

        if root is None:
            return None

        while root.right:
            root = root.right

        return root.pid

    # Count Nodes
    def count(self, root):

        if root is None:
            return 0

        return 1 + self.count(root.left) + self.count(root.right)

    # Count Leaf Nodes
    def leaf_count(self, root):

        if root is None:
            return 0

        if root.left is None and root.right is None:
            return 1

        return self.leaf_count(root.left) + self.leaf_count(root.right)

    # Delete Node
    def delete(self, root, pid):

        if root is None:
            return root

        if pid < root.pid:
            root.left = self.delete(root.left, pid)

        elif pid > root.pid:
            root.right = self.delete(root.right, pid)

        else:

            # No Child or Only Right Child
            if root.left is None:
                return root.right

            # Only Left Child
            if root.right is None:
                return root.left

            # Two Children
            successor = self.minimum(root.right)

            root.pid = successor

            root.right = self.delete(root.right, successor)

        return root


# ================= OBJECT CREATION =================

ll = LinkedList()
s = Stack()
q = Queue()
bst = BST()


# ================= MAIN PROGRAM =================

while True:

    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")

    print("1. Register Patient")
    print("2. Display All Patients")
    print("3. Search Patient")
    print("4. Treat Next Patient")
    print("5. Discharge Patient")
    print("6. Display Waiting Queue")
    print("7. Display Discharged Patients")
    print("8. Last Discharged Patient")
    print("9. Next Waiting Patient")
    print("10. Count Patients")
    print("11. BST Inorder Traversal")
    print("12. BST Preorder Traversal")
    print("13. BST Postorder Traversal")
    print("14. Minimum Patient ID")
    print("15. Maximum Patient ID")
    print("16. Count BST Nodes")
    print("17. Count Leaf Nodes")
    print("18. Exit")

    try:

        ch = int(input("Enter choice: "))

        if ch == 1:

            pid = int(input("Enter Patient ID: "))

            if bst.search(bst.root, pid):
                print("Patient ID already exists")
                continue

            name = input("Enter Patient Name: ")

            ll.append(pid, name)

            q.enqueue((pid, name))

            bst.root = bst.insert(bst.root, pid)

            print("Patient registered successfully")

        elif ch == 2:

            ll.display()

        elif ch == 3:

            pid = int(input("Enter Patient ID: "))

            if bst.search(bst.root, pid):

                patient = ll.search(pid)

                print("Patient ID:", patient.pid)
                print("Patient Name:", patient.name)

            else:
                print("Patient not found")

        elif ch == 4:

            patient = q.dequeue()

            if patient is None:
                print("No waiting patients")
            else:
                print("Treatment Completed:", patient)

        elif ch == 5:

            pid = int(input("Enter Patient ID: "))

            patient = ll.delete(pid)

            if patient is None:

                print("Patient not found")

            else:

                s.push((patient.pid, patient.name))

                bst.root = bst.delete(bst.root, pid)

                # Remove from waiting queue if present
                for item in q.queue:
                    if item[0] == pid:
                        q.queue.remove(item)
                        break

                print("Patient discharged successfully")

        elif ch == 6:

            q.display()

        elif ch == 7:

            s.display()

        elif ch == 8:

            s.peek()

        elif ch == 9:

            q.front()

        elif ch == 10:

            ll.count()

        elif ch == 11:

            print("Inorder:")
            bst.inorder(bst.root)
            print()

        elif ch == 12:

            print("Preorder:")
            bst.preorder(bst.root)
            print()

        elif ch == 13:

            print("Postorder:")
            bst.postorder(bst.root)
            print()

        elif ch == 14:

            print("Minimum ID:", bst.minimum(bst.root))

        elif ch == 15:

            print("Maximum ID:", bst.maximum(bst.root))

        elif ch == 16:

            print("Total Nodes:", bst.count(bst.root))

        elif ch == 17:

            print("Leaf Nodes:", bst.leaf_count(bst.root))

        elif ch == 18:

            print("Thank You!")
            break

        else:

            print("Invalid choice")

    except ValueError:

        print("Please enter valid input")