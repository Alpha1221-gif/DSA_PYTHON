# 🐍🌳 Trees in Python

A **tree** is a non-linear, hierarchical data structure made of **nodes** connected by **edges**. Unlike arrays, linked lists, stacks, or queues—which store data in a single line—a tree branches out from one top node called the **root**.

---

## 🧩 Core Terms

* **🌱 Root:** The topmost node in the tree (it has no parent).
* **👨‍👧 Parent & Child:** A node directly above another is the parent; the node below it is the child.
* **🍃 Leaf:** A node with no children.
* **🔗 Edge:** The link connecting a parent node to a child node.
* **📏 Height:** The number of edges on the longest path from a node down to a leaf.
* **🔍 Binary Tree:** A tree where each node has at most two children (`left` and `right`).
* **⚖️ Binary Search Tree (BST):** A binary tree where every value in the `left` subtree is smaller than the node, and every value in the `right` subtree is larger.

```text
        50          <-- Root
       /  \
     30    70       <-- Internal Nodes
    /  \   / \
   20  40 60  80    <-- Leaf Nodes
```

---

## 💻 Python Implementation (Binary Search Tree & Traversals)

```python
from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return

        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
            else:
                return

    def search(self, target):
        current = self.root
        while current is not None:
            if target == current.value:
                return True
            if target < current.value:
                current = current.left
            else:
                current = current.right
        return False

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


if __name__ == "__main__":
    tree = BinarySearchTree()
    for num in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(num)

    print("Search 40:", tree.search(40))
    print("Search 99:", tree.search(99))
    print("Inorder (sorted):", tree.inorder(tree.root))
    print("Preorder:", tree.preorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))
    print("Level-order (BFS):", tree.level_order())
```

### ▶️ Expected Output

```text
Search 40: True
Search 99: False
Inorder (sorted): [20, 30, 40, 50, 60, 70, 80]
Preorder: [50, 30, 20, 40, 70, 60, 80]
Postorder: [20, 40, 30, 60, 80, 70, 50]
Level-order (BFS): [50, 30, 70, 20, 40, 60, 80]
```

---

## ⏱️ Time and Space Complexity

For a Binary Search Tree with `n` nodes and height `h` (`h = log n` when balanced, `h = n` when skewed like a linked list):

| Operation | Average Time (Balanced) | Worst Time (Skewed) | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Search** | `O(log n)` | `O(n)` | `O(1)` iterative |
| **Insert** | `O(log n)` | `O(n)` | `O(1)` iterative |
| **Delete** | `O(log n)` | `O(n)` | `O(h)` recursive |
| **DFS Traversal (In / Pre / Post)** | `O(n)` | `O(n)` | `O(h)` call stack |
| **BFS Traversal (Level-order)** | `O(n)` | `O(n)` | `O(w)` queue (`w` = max width) |

* Storing the full tree itself takes **`O(n)`** space.

---

## 🌍 Where Trees Are Used

* **📁 File Systems:** Folders and subfolders on Windows, macOS, and Linux form a tree starting from the root directory.
* **🌐 Web Pages (DOM):** Browsers parse HTML into a tree of elements so CSS and JavaScript can find and update tags quickly.
* **🗄️ Databases:** B-trees and B+ trees index rows so lookups and range queries stay fast on large tables.
* **⌨️ Autocomplete & Spell Check:** Tries (prefix trees) store words character by character for instant prefix matching.
* **🧭 Routing & Game AI:** Decision trees and game trees evaluate possible choices step by step.
* **🗜️ Data Compression:** Huffman coding trees assign shorter bit codes to frequent characters.

---
🚀 **Happy Coding!** Feel free to clone this repository and practice these methods.


## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
