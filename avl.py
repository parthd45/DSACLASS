class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1


def height(root):
    if root is None:
        return 0
    return root.height


def balance(root):
    return height(root.left) - height(root.right)


def right_rotate(y):
    x = y.left
    y.left = x.right
    x.right = y

    y.height = 1 + max(height(y.left), height(y.right))
    x.height = 1 + max(height(x.left), height(x.right))

    return x


def left_rotate(x):
    y = x.right
    x.right = y.left
    y.left = x

    x.height = 1 + max(height(x.left), height(x.right))
    y.height = 1 + max(height(y.left), height(y.right))

    return y


def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    else:
        return root

    root.height = 1 + max(height(root.left), height(root.right))

    b = balance(root)

    # LL Rotation
    if b > 1 and data < root.left.data:
        return right_rotate(root)

    # RR Rotation
    if b < -1 and data > root.right.data:
        return left_rotate(root)

    # LR Rotation
    if b > 1 and data > root.left.data:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # RL Rotation
    if b < -1 and data < root.right.data:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def preorder(root):
    if root is not None:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


root = None
n = int(input("Enter number of nodes: "))

for i in range(n):
    data = int(input("Enter element: "))
    root = insert(root, data)

print("Preorder Traversal:")
preorder(root)