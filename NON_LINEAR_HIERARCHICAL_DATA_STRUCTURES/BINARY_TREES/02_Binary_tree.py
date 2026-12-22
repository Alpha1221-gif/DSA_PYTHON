# ---- // | \\  CODE  // | \\ ---- #


class Node:
    def __init__(self, value):
        # Store the data of the node
        self.value = value
        # Initially, a new node has no children
        self.left = None
        self.right = None

    def set_children(self, left_val=None, right_val=None):
        """
        Helper method to easily add left and right child values at once.
        Using None as default lets you skip either side if needed.
        """
        if left_val is not None:
            self.left = Node(left_val)
        if right_val is not None:
            self.right = Node(right_val)


# ---------------------------------------------------------
# 1. IN-ORDER TRAVERSAL: Left -> Root -> Right
# ---------------------------------------------------------
def print_inorder(node):
    # Base case: stop when reaching an empty branch
    if node is None:
        return
    print_inorder(node.left)        # Step 1: Visit left child
    print(node.value, end=" ")      # Step 2: Print current node (Root)
    print_inorder(node.right)       # Step 3: Visit right child


# ---------------------------------------------------------
# 2. PRE-ORDER TRAVERSAL: Root -> Left -> Right
# ---------------------------------------------------------
def print_preorder(node):
    if node is None:
        return
    print(node.value, end=" ")      # Step 1: Print current node (Root)
    print_preorder(node.left)       # Step 2: Visit left child
    print_preorder(node.right)      # Step 3: Visit right child


# ---------------------------------------------------------
# 3. POST-ORDER TRAVERSAL: Left -> Right -> Root
# ---------------------------------------------------------
def print_postorder(node):
    if node is None:
        return
    print_postorder(node.left)      # Step 1: Visit left child
    print_postorder(node.right)     # Step 2: Visit right child
    print(node.value, end=" ")      # Step 3: Print current node (Root)


# ---------------------------------------------------------
# BUILDING THE TREE
# Structure created:
#         1
#        / \
#       2   3
#      /     \
#     4       5
# ---------------------------------------------------------
root = Node(1)                      # Create the top (root) node
root.set_children(2, 3)             # Set Left = 2, Right = 3
root.left.set_children(4)           # Set Left = 4 for node 2 (Right stays None)
root.right.set_children(None, 5)    # Set Right = 5 for node 3 (Left stays None)


# ---------------------------------------------------------
# RUNNING ALL THREE TRAVERSALS
# ---------------------------------------------------------
print("In-order (Left -> Root -> Right):  ", end="")
print_inorder(root)
print()  # Moves to a new line

print("Pre-order (Root -> Left -> Right): ", end="")
print_preorder(root)
print()  # Moves to a new line

print("Post-order (Left -> Right -> Root):", end="")
print_postorder(root)
print()  # Moves to a new line

'''In-order (Left -> Root -> Right):  4 2 1 3 5 
Pre-order (Root -> Left -> Right): 1 2 4 3 5 
Post-order (Left -> Right -> Root):4 2 5 3 1'''
