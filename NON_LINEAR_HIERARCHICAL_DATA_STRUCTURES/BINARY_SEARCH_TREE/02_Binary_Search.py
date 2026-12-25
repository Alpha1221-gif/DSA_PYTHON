# ---- // | \\  CODE 1  // | \\ ---- #
# FOR INSERT VALUE IN BST

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root,value):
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
    root = insert(root,num)

print("Root node:", root.data)
print("Inorder (Left -> Root -> Right):", inorder(root))
print("Preorder (Root -> Left -> Right):", preorder(root))

'''Root node: 3
Inorder (Left -> Root -> Right): [1, 2, 3, 4, 5, 6]
Preorder (Root -> Left -> Right): [3, 2, 1, 5, 4, 6]'''

# ---- // | \\  CODE 2  // | \\ ---- #
# FOR SEARCH VALUE IN BST

class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root

# Search function using BST properties
def search(root, target):
    # Base case 1: Reached an empty spot (not found)
    if root is None:
        return False
    
    # Base case 2: Found the target value
    if root.data == target:
        return True
    
    # BST Property: Go left if smaller, go right if larger
    if target < root.data:
        return search(root.left, target)
    else:
        return search(root.right, target)

# --- Example Usage ---
arr = [3, 2, 1, 5, 6, 4]
root = None

for num in arr:
    root = insert(root, num)

print("Is 4 in the BST?", search(root, 4))   # Output: True
print("Is 10 in the BST?", search(root, 10)) # Output: False


# ---- // | \\  CODE 3  // | \\ ---- #
# FOR DELETE VALUE IN BST


class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root

def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.data] + inorder(root.right)

# Helper function to find the smallest node in a subtree
def find_min(curr):
    while curr.left is not None:
        curr = curr.left
    return curr

# Delete function split into 3 sub-parts
def delete(root, key):
    # Base case: tree is empty or key not found
    if root is None:
        return None

    # Step 1: Search for the node to delete
    if key < root.data:
        root.left = delete(root.left, key)
    elif key > root.data:
        root.right = delete(root.right, key)
    else:
        # Node found! Now handle the 3 cases:

        # Case 1: Zero children (leaf node)
        if root.left is None and root.right is None:
            return None

        # Case 2: One child
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left

        # Case 3: Two children
        else:
            # Find the smallest value in the right subtree (inorder successor)
            successor = find_min(root.right)
            # Copy its value to the current node
            root.data = successor.data
            # Delete the duplicate successor node from the right subtree
            root.right = delete(root.right, successor.data)

    return root

# --- Example Usage ---
arr = [3, 2, 1, 5, 6, 4]
root = None
for num in arr:
    root = insert(root, num)

print("Original BST:", inorder(root))

# Test Case 1: Delete 1 (zero children)
root = delete(root, 1)
print("After deleting 1 (0 children):", inorder(root))

# Test Case 2: Delete 2 (one child - wait, 1 is gone so 2 now has 0; let's re-insert 1 to test 1 child)
root = insert(root, 1)
root = delete(root, 2)
print("After deleting 2 (1 child):", inorder(root))

# Test Case 3: Delete 5 (two children: 4 and 6)
root = delete(root, 5)
print("After deleting 5 (2 children):", inorder(root))

'''Original BST: [1, 2, 3, 4, 5, 6]
After deleting 1 (0 children): [2, 3, 4, 5, 6]
After deleting 2 (1 child): [1, 3, 4, 5, 6]
After deleting 5 (2 children): [1, 3, 4, 6]'''