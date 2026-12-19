# 🐍🌳 Binary Tree in Python

A **binary tree** is a hierarchical, non-linear data structure made of **nodes** connected by **edges**, where every node has **at most two children** (`left` and `right`). Unlike a Binary Search Tree, a standard binary tree places **no ordering rule** on node values—new nodes are typically inserted level by level (top to bottom, left to right) using a queue.

## 📌 Key Terms

- **Root**: The topmost node in the binary tree (it has no parent).
- **Parent & Child**: A node directly above another is its **parent**; the nodes directly below are its **left child** and **right child**.
- **Leaf Node**: A node with neither a left nor a right child.
- **Subtree**: Any node together with its left and right descendants.
- **Height**: The number of edges on the longest path from a node down to a leaf.
- **Depth**: The number of edges from the root down to a specific node.

## 💻 Python Implementation (Binary Tree)

```python
from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return

        queue = deque([self.root])
        while queue:
            current = queue.popleft()
            if current.left is None:
                current.left = new_node
                return
            queue.append(current.left)

            if current.right is None:
                current.right = new_node
                return
            queue.append(current.right)

    def search(self, target):
        if self.root is None:
            return False

        queue = deque([self.root])
        while queue:
            current = queue.popleft()
            if current.value == target:
                return True
            if current.left is not None:
                queue.append(current.left)
            if current.right is not None:
                queue.append(current.right)
        return False

    def level_order(self):
        if self.root is None:
            return []

        result = []
        queue = deque([self.root])
        while queue:
            current = queue.popleft()
            result.append(current.value)
            if current.left is not None:
                queue.append(current.left)
            if current.right is not None:
                queue.append(current.right)
        return result

    def inorder(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.inorder(node.left, result)
            result.append(node.value)
            self.inorder(node.right, result)
        return result

    def preorder(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            result.append(node.value)
            self.preorder(node.left, result)
            self.preorder(node.right, result)
        return result

    def postorder(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.postorder(node.left, result)
            self.postorder(node.right, result)
            result.append(node.value)
        return result


if __name__ == "__main__":
    bt = BinaryTree()
    for val in [10, 20, 30, 40, 50, 60]:
        bt.insert(val)

    print("Level-order (BFS):", bt.level_order())
    print("Inorder:          ", bt.inorder(bt.root))
    print("Preorder:         ", bt.preorder(bt.root))
    print("Postorder:        ", bt.postorder(bt.root))
    print("Search 50:        ", bt.search(50))
    print("Search 99:        ", bt.search(99))
```

## ⏱️ Time and Space Complexity

In the table below, `n` is the number of nodes and `h` is the height of the binary tree (`log n` when complete/balanced, up to `n` when skewed).

| Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Insert (Level-order) | `O(n)` | `O(n)` queue |
| Search (BFS / DFS) | `O(n)` | `O(n)` queue / `O(h)` stack |
| Level-order Traversal (BFS) | `O(n)` | `O(n)` queue + output |
| Inorder / Preorder / Postorder (DFS) | `O(n)` | `O(h)` call stack + `O(n)` output |
| Whole Tree Storage | — | `O(n)` |

## 🌍 Where Binary Trees Are Used

- **Expression trees**: Compilers and calculators evaluate math expressions by putting operators in parent nodes and operands in leaves.
- **Data compression**: Huffman coding builds a binary tree to assign shorter bit codes to frequent characters in formats like ZIP and JPEG.
- **Priority queues & heaps**: Binary heaps (complete binary trees) power task schedulers and shortest-path algorithms like Dijkstra's.
- **Decision trees**: Machine learning models and rule engines branch on yes/no conditions at each node.
- **Spatial partitioning**: Binary Space Partitioning (BSP) trees organize 2D and 3D scenes for rendering and collision detection in games.
- **Foundation for specialized trees**: Binary Search Trees (BSTs), AVL trees, and Red-Black trees all build directly on the binary tree structure.
---
🚀 **Happy Coding!** Feel free to clone this repository and practice these methods.


## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
