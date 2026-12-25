# 🐍🌳 Binary Search Tree (BST) in Python

## 📌 What is a Binary Search Tree?

A **Binary Search Tree (BST)** is a node-based binary tree where every node stores a value and has at most two children: `left` and `right`. It follows one strict ordering rule at every node:

* **Left subtree:** Contains only values **smaller** than the node's value.
* **Right subtree:** Contains only values **greater** than the node's value.
* **Subtree rule:** Both the left and right subtrees must also be valid Binary Search Trees.

```text
        50
       /  \
     30    70
    /  \  /  \
   20  40 60  80
```

> 📝 This implementation ignores duplicate values so every key in the tree stays unique.

---

## ⚙️ How It Operates

Every lookup, insert, or delete starts at the `root` and compares the target value with the current node's value:

1. If the target is **smaller**, move to `current.left`.
2. If the target is **greater**, move to `current.right`.
3. If the target **matches** (or hits `None` when inserting), stop and perform the operation.

Because each step skips one entire subtree, balanced trees run fast. If you insert values in already-sorted order (`10, 20, 30, 40`), the tree leans to one side like a linked list and slows down.

---

## 🛠️ Core Operations

* **Insert (`insert`)** ➕ — Walks down the tree using the BST rule and attaches a new `Node` at the first empty `left` or `right` spot.
* **Search (`search`)** 🔍 — Compares the target against each visited node and returns `True` if found or `False` if it reaches `None`.
* **Delete (`delete`)** ❌ — Removes a value while keeping the BST rule intact across three cases:
  1. **Leaf node (0 children):** Remove the node by returning `None`.
  2. **One child:** Replace the node with its single child.
  3. **Two children:** Copy the **inorder successor** (smallest value in the right subtree) into the node, then delete that successor from the right subtree.
* **Find Minimum (`find_min`)** ⬇️ — Follows `left` pointers until `current.left` is `None`.
* **Traversals** 🔄 — Visits every node in a fixed order:
  * **Inorder (`Left → Root → Right`):** Produces values in **sorted ascending order**.
  * **Preorder (`Root → Left → Right`):** Visits the parent before its children (useful for copying a tree).
  * **Postorder (`Left → Right → Root`):** Visits children before the parent (useful for deleting a tree bottom-up).
  * **Level-Order (BFS):** Visits nodes level by level from top to bottom using a queue.

---

## 💻 Python Implementation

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
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return Node(value)

        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)

        return node

    def search(self, value):
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            if value < current.value:
                current = current.left
            else:
                current = current.right
        return False

    def find_min(self, node=None):
        current = self.root if node is None else node
        if current is None:
            return None
        while current.left is not None:
            current = current.left
        return current

    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, node, value):
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete(node.left, value)
        elif value > node.value:
            node.right = self._delete(node.right, value)
        else:
            # Case 1 & Case 2: 0 or 1 child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Case 3: 2 children (replace with inorder successor)
            successor = self.find_min(node.right)
            node.value = successor.value
            node.right = self._delete(node.right, successor.value)

        return node

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.value)
            self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is not None:
            result.append(node.value)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is not None:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.value)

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
    bst = BinarySearchTree()
    for num in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(num)

    print("Search 40:", bst.search(40))        # True
    print("Search 99:", bst.search(99))        # False
    print("Min value:", bst.find_min().value)  # 20
    print("Inorder:", bst.inorder())           # [20, 30, 40, 50, 60, 70, 80]
    print("Preorder:", bst.preorder())         # [50, 30, 20, 40, 70, 60, 80]
    print("Postorder:", bst.postorder())       # [20, 40, 30, 60, 80, 70, 50]
    print("Level-order:", bst.level_order())   # [50, 30, 70, 20, 40, 60, 80]

    bst.delete(50)
    print("After deleting 50 (inorder):", bst.inorder())  # [20, 30, 40, 60, 70, 80]
```

---

## ⏱️ Time and Space Complexity

Here, `n` is the number of nodes and `h` is the height of the tree (`h = O(log n)` when balanced, `h = O(n)` when skewed).

| Operation | Average Time (Balanced) | Worst Time (Skewed) | Auxiliary Space (This Code) |
| :--- | :--- | :--- | :--- |
| **Insert** ➕ | `O(log n)` | `O(n)` | `O(h)` recursion stack |
| **Search** 🔍 | `O(log n)` | `O(n)` | `O(1)` iterative |
| **Delete** ❌ | `O(log n)` | `O(n)` | `O(h)` recursion stack |
| **Find Min** ⬇️ | `O(log n)` | `O(n)` | `O(1)` iterative |
| **DFS Traversals** (In/Pre/Post) 🔄 | `O(n)` | `O(n)` | `O(n)` output + `O(h)` stack |
| **Level-Order Traversal** (BFS) 🔄 | `O(n)` | `O(n)` | `O(n)` output and queue |

* **Total tree storage:** `O(n)` to store `n` nodes.

---

## 🚀 Common Use Cases

* Keeping dynamic data in **sorted order** while still supporting fast inserts and deletes.
* Running **range queries** (finding all values between `low` and `high`) without scanning unrelated branches.
* Serving as the foundation for self-balancing trees such as **AVL Trees** and **Red-Black Trees**.

---
🚀 **Happy Coding!** Feel free to clone this repository and practice these methods.


## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
