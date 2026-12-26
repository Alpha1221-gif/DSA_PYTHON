# ---- // | \\  CODE 1  // | \\ ---- #
'''HEIGHT OF TREE'''

def find_height(root):
    # Base case: an empty tree has height 0
    if root is None:
        return 0
    
    # Recursively find the height of the left and right subtrees
    left_height = find_height(root.left)
    right_height = find_height(root.right)
    
    # Height of current node is 1 + the taller of its two subtrees
    return 1 + max(left_height, right_height)


# ---- // | \\  CODE 2  // | \\ ---- #
'''COUNT OF NODES IN TREE'''

def count_nodes(root):
    # Base case: an empty spot has 0 nodes
    if root is None:
        return 0
    
    # Total nodes = 1 (current node) + nodes on left + nodes on right
    return 1 + count_nodes(root.left) + count_nodes(root.right)

# ---- // | \\  CODE 3  // | \\ ---- #
'''SUM OF NODES IN TREE'''

def sum_of_nodes(root):
    # Base case: an empty spot adds 0 to the sum
    if root is None:
        return 0
    
    # Total sum = current node's data + sum of left subtree + sum of right subtree
    return root.data + sum_of_nodes(root.left) + sum_of_nodes(root.right)

# ---- // | \\  CODE 4  // | \\ ---- #

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add_children(self, left_val=None, right_val=None):
        if left_val is not None:
            self.left = Node(left_val)
        if right_val is not None:
            self.right = Node(right_val)

def find_height(root):
    if root is None:
        return 0
    return 1 + max(find_height(root.left), find_height(root.right))

def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

def sum_of_nodes(root):
    # Base case: an empty spot adds 0 to the sum
    if root is None:
        return 0
    
    # Total sum = current node's data + sum of left subtree + sum of right subtree
    return root.data + sum_of_nodes(root.left) + sum_of_nodes(root.right)

# --- Build the Binary Tree ---
root = Node(1)
root.add_children(2, 3)            # Level 2
root.left.add_children(4, 5)       # Level 3
root.right.add_children(None, 6)   # Level 3
root.left.left.add_children(7)     # Level 4

# --- Print results ---
print("Height of the tree:", find_height(root))
print("Total number of nodes:", count_nodes(root))
print("Sum of all nodes:", sum_of_nodes(root))

'''Height of the tree: 4
Total number of nodes: 7
Sum of all nodes: 28'''