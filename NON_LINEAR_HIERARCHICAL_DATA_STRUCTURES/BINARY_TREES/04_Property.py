# ---- // | \\  CODE 1  // | \\ ---- #
# FOR INSERT VALUE IN BST

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(value,root=None):
    # Empty spot found: create and return the new node
    if root is None:
        return Node(value)

    # Custom rule: left > parent > right
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)

    return root


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.data] + inorder(root.right)


def preorder(root):
    if root is None:
        return []
    return [root.data] + preorder(root.left) + preorder(root.right)


arr = [3, 2, 1, 5, 6, 4]
root = None

for num in arr:
    root = insert(root, num)

print("Root node:", root.data)
print("Inorder (Left -> Root -> Right):", inorder(root))
print("Preorder (Root -> Left -> Right):", preorder(root))

'''Root node: 3
Inorder (Left -> Root -> Right): [1, 2, 3, 4, 5, 6]
Preorder (Root -> Left -> Right): [3, 2, 1, 5, 4, 6]'''