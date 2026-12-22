# ---- // | \\  CODE 1  // | \\ ---- #

from collections import deque

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def set_children(self, left_val=None, right_val=None):
        """Helper method to easily add left and right child values at once."""
        if left_val is not None:
            self.left = Node(left_val)
        if right_val is not None:
            self.right = Node(right_val)


# ---------------------------------------------------------
# LEVEL-ORDER TRAVERSAL: Top to Bottom, Left to Right
# ---------------------------------------------------------
def print_levelorder(root):
    # Base case: if the tree is empty, do nothing
    if root is None:
        return

    # Create a queue and start with the root node
    queue = deque([root])

    # Keep going as long as there are nodes waiting in the queue
    while queue:
        # Remove and get the front node from the queue
        current = queue.popleft()
        print(current.value, end=" ")

        # Add the left child to the back of the queue (if it exists)
        if current.left is not None:
            queue.append(current.left)

        # Add the right child to the back of the queue (if it exists)
        if current.right is not None:
            queue.append(current.right)


# ---------------------------------------------------------
# BUILDING THE TREE
#         1          <-- Level 0
#        / \
#       2   3        <-- Level 1
#      /     \
#     4       5      <-- Level 2
# ---------------------------------------------------------
root = Node(1)
root.set_children(2, 3)
root.left.set_children(4)
root.right.set_children(None, 5)


# ---------------------------------------------------------
# RUNNING LEVEL-ORDER TRAVERSAL
# ---------------------------------------------------------
print("Level-order (Top -> Bottom, Left -> Right): ", end="")
print_levelorder(root)
print()


# ---- // | \\  CODE 2 // | \\ ---- #
from collections import deque


class Node:

  def __init__(self, value):
    self.value = value
    self.left = None
    self.right = None

  def set_children(self, left_val=None, right_val=None):
    """Helper method to easily add left and right child values at once."""
    if left_val is not None:
      self.left = Node(left_val)
    if right_val is not None:
      self.right = Node(right_val)


# ---------------------------------------------------------
# LEVEL-ORDER TRAVERSAL: One Level Per Line
# ---------------------------------------------------------
def print_levelorder(root):
  if root is None:
    return

  queue = deque([root])

  while queue:
    # 1. Count how many nodes are on the current level
    level_size = len(queue)

    # 2. Process ONLY the nodes for this level
    for _ in range(level_size):
      current = queue.popleft()
      print(current.value, end=" ")

      if current.left is not None:
        queue.append(current.left)
      if current.right is not None:
        queue.append(current.right)

    # 3. Move to a new line after finishing the level
    print()


# --- Example Usage ---
root = Node(1)
root.set_children(2, 3)
root.left.set_children(4, 5)
root.right.set_children(None, 6)

print_levelorder(root)

'''Level-order (Top -> Bottom, Left -> Right): 1 2 3 4 5 
1 
2 3 
4 5 6 '''